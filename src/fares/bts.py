"""Fetch the government's ticket files (docs/plan.md, section 3).

Each month is one zip holding the same tickets three times over. Only the Parquet is wanted, so this reads
the zip's directory from its last 64 KB, asks the server for the Parquet's bytes alone and unpacks them as
they arrive. The zip's own checksum says whether the file came through whole.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import shutil
import struct
import zlib
from dataclasses import asdict, dataclass
from pathlib import Path

import requests

from . import config

BASE = "https://ostrapeispubdownloadprod.blob.core.windows.net/ostrapeis-pub-download-prod/ond40/products/db1c_public/"
PAGE = "https://www.bts.gov/topics/airlines-and-airports/origin-and-destination-survey-data-product"
AGENT = {"User-Agent": "airfare-pricing-study/0.1"}
NAME = re.compile(r"DB1C\.PUBLIC\.(\d{6})\.REL(\d+)\.(\d{2}[A-Z]{3}\d{4})\.zip")
TAIL = 65536
CHUNK = 1 << 20
MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")


@dataclass(frozen=True)
class Release:
    month: int                                  # yyyymm
    number: int                                 # REL01 is the first
    date: str                                   # the date in the file's name, yyyy-mm-dd
    file: str

    @property
    def path(self) -> Path:
        return config.RAW / self.file.replace(".zip", ".parquet")


@dataclass(frozen=True)
class Member:
    name: str
    method: int
    crc: int
    packed: int
    size: int
    offset: int                                 # of the local header, not of the data


def parse_name(name: str) -> Release:
    m = NAME.search(name)
    if not m:
        raise ValueError(f"not a DB1C file name: {name}")
    date = dt.datetime.strptime(m[3].title(), "%d%b%Y").date().isoformat()
    return Release(int(m[1]), int(m[2]), date, m[0])


def newest(names) -> dict[int, Release]:
    """The latest release of each month among these file names."""
    out: dict[int, Release] = {}
    for name in names:
        r = parse_name(name)
        if r.month not in out or (r.number, r.date) > (out[r.month].number, out[r.month].date):
            out[r.month] = r
    return dict(sorted(out.items()))


def names(month: int, today: dt.date, days: int = 12, numbers: int = 4) -> list[str]:
    """The names a month's file could have if it was posted in the last few days. The server does not list its files."""
    dates = [today - dt.timedelta(days=i) for i in range(days + 1)]
    return [f"DB1C.PUBLIC.{month}.REL{n:02d}.{d.day:02d}{MONTHS[d.month - 1]}{d.year}.zip" for d in dates for n in range(1, numbers + 1)]


def look(month: int, today: dt.date, days: int = 12, session=None, base: str = BASE) -> list[Release]:
    """Ask the server for each name a month's file could have. Returns the releases that are there, first one first."""
    s = session or requests.Session()
    s.headers.update(AGENT)
    found = []
    for name in names(month, today, days):
        r = s.head(base + name, timeout=60)
        if r.status_code == 200:
            found.append(parse_name(name))
        elif r.status_code != 404:
            raise RuntimeError(f"the server answered {r.status_code} when asked for {name}")
    return sorted(found, key=lambda x: (x.number, x.date))


def directory(tail: bytes, total: int) -> list[Member]:
    """The zip's list of files, read from its last bytes. `total` is the size of the whole zip."""
    end = tail.rfind(b"PK\x05\x06")
    if end < 0:
        raise ValueError("no zip directory in these bytes")
    count, size, start = struct.unpack("<HII", tail[end + 10:end + 20])
    if start == 0xFFFFFFFF or size == 0xFFFFFFFF:
        raise ValueError("this zip needs the large-file format, which this reader does not cover")
    pos = start - (total - len(tail))
    if pos < 0:
        raise ValueError("the zip's directory starts before the bytes that were read")
    out = []
    for _ in range(count):
        if tail[pos:pos + 4] != b"PK\x01\x02":
            raise ValueError("the zip's directory is broken")
        method, = struct.unpack("<H", tail[pos + 10:pos + 12])
        crc, packed, raw, n_name, n_extra, n_note = struct.unpack("<IIIHHH", tail[pos + 16:pos + 34])
        offset, = struct.unpack("<I", tail[pos + 42:pos + 46])
        out.append(Member(tail[pos + 46:pos + 46 + n_name].decode("utf-8"), method, crc, packed, raw, offset))
        pos += 46 + n_name + n_extra + n_note
    return out


def data_start(header: bytes, offset: int) -> int:
    """Where a file's bytes begin, from the 30-byte header in front of them."""
    if header[:4] != b"PK\x03\x04":
        raise ValueError("no file header where the directory says there is one")
    n_name, n_extra = struct.unpack("<HH", header[26:30])
    return offset + 30 + n_name + n_extra


def _part(session, url: str, first: int, last: int, stream: bool = False):
    r = session.get(url, headers={"Range": f"bytes={first}-{last}"}, stream=stream, timeout=120)
    if r.status_code != 206:
        r.close()
        raise RuntimeError(f"the server answered {r.status_code} to a request for part of {url}")
    return r


def unpack(chunks, member: Member, out: Path) -> str:
    """Inflate one file from an iterator of its packed bytes. Returns its SHA-256, or raises if anything is off."""
    worker = zlib.decompressobj(-15) if member.method == 8 else None
    if member.method not in (0, 8):
        raise ValueError(f"packing method {member.method} is not covered")
    sha, crc, size = hashlib.sha256(), 0, 0
    part = out.with_suffix(".part")
    with open(part, "wb") as f:
        def take(b: bytes):
            nonlocal crc, size
            f.write(b)
            sha.update(b)
            crc, size = zlib.crc32(b, crc), size + len(b)
        for chunk in chunks:
            take(worker.decompress(chunk) if worker else chunk)
        if worker:
            take(worker.flush())
    if crc != member.crc or size != member.size:
        part.unlink()
        raise RuntimeError(f"{member.name} came through damaged: {size:,} bytes of {member.size:,}")
    part.replace(out)
    return sha.hexdigest()


def fetch(release: Release, session=None, base: str = BASE) -> dict:
    """Download one month's Parquet unless it is here already, and return its record. A record is written once, and a
    file fetched again has to be the same file."""
    record_path = config.RELEASES / (release.file.replace(".zip", ".json"))
    old = json.loads(record_path.read_text(encoding="utf-8")) if record_path.exists() else None
    if release.path.exists() and old:
        return old
    if shutil.disk_usage(config.ROOT).free < config.MIN_FREE_GB * 1e9:
        raise RuntimeError(f"under {config.MIN_FREE_GB} GB free on the drive, so nothing more is downloaded")
    session = session or requests.Session()
    session.headers.update(AGENT)
    config.RAW.mkdir(parents=True, exist_ok=True)
    url = base + release.file
    head = session.head(url, timeout=60)
    head.raise_for_status()
    total = int(head.headers["Content-Length"])
    members = directory(_part(session, url, max(0, total - TAIL), total - 1).content, total)
    wanted = [m for m in members if m.name.endswith(".parquet")]
    if len(wanted) != 1:
        raise RuntimeError(f"{release.file} holds {len(wanted)} Parquet files")
    m = wanted[0]
    start = data_start(_part(session, url, m.offset, m.offset + 29).content, m.offset)
    with _part(session, url, start, start + m.packed - 1, stream=True) as r:
        sha = unpack(r.iter_content(CHUNK), m, release.path)
    if old:
        if old["parquet_sha256"] != sha:
            release.path.unlink()
            raise RuntimeError(f"{release.file} is not the file it was on {old['downloaded_at'][:10]}")
        return old
    record = {**asdict(release), "url": url, "zip_bytes": total, "server_date": head.headers.get("Last-Modified", ""),
              "parquet_bytes": m.size, "downloaded_bytes": m.packed, "parquet_sha256": sha,
              "downloaded_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    config.save_text(record_path, json.dumps(record, indent=1) + "\n")
    return record
