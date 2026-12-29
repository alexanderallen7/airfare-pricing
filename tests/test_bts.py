"""The partial-zip reader, on a small zip served the way the real server does it."""
import io
import json
import zipfile

import pytest

from fares import bts, config


class Answer:
    def __init__(self, code, content=b"", headers=None):
        self.status_code, self.content, self.headers = code, content, headers or {}

    def raise_for_status(self):
        assert self.status_code < 400

    def iter_content(self, size):
        for i in range(0, len(self.content), 1000):
            yield self.content[i:i + 1000]

    def close(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *a):
        pass


class Server:
    def __init__(self, blob, ranges=True):
        self.blob, self.sent, self.ranges, self.headers = blob, 0, ranges, {}

    def head(self, url, timeout=None):
        return Answer(200, headers={"Content-Length": str(len(self.blob)), "Last-Modified": "Tue, 15 Dec 2026 11:45:41 GMT"})

    def get(self, url, headers=None, stream=False, timeout=None):
        if not self.ranges:
            return Answer(200, self.blob)
        a, b = map(int, headers["Range"].removeprefix("bytes=").split("-"))
        self.sent += b + 1 - a
        return Answer(206, self.blob[a:b + 1])


NAME = "DB1C.PUBLIC.202609.REL01.15DEC2026.zip"
WANTED = b"PAR1" + bytes(range(256)) * 400 + b"PAR1"


@pytest.fixture
def blob():
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(NAME.replace(".zip", ".asc.zip"), bytes(i * 7919 % 251 for i in range(300_000)))
        z.writestr(NAME.replace(".zip", ".csv.zip"), bytes(i * 104729 % 241 for i in range(300_000)))
        z.writestr(NAME.replace(".zip", ".parquet"), WANTED)
    return b.getvalue()


@pytest.fixture
def folders(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "RAW", tmp_path / "raw")
    monkeypatch.setattr(config, "RELEASES", tmp_path / "releases")
    monkeypatch.setattr(config, "MIN_FREE_GB", 0)
    return tmp_path


def test_names_are_read_and_the_newest_release_wins():
    r = bts.parse_name("https://x/DB1C.PUBLIC.202602.REL12.26OCT2026.zip")
    assert (r.month, r.number, r.date) == (202602, 12, "2026-10-26")
    got = bts.newest(["DB1C.PUBLIC.202602.REL02.02JUN2026.zip", r.file, "DB1C.PUBLIC.202601.REL02.02JUN2026.zip"])
    assert list(got) == [202601, 202602] and got[202602].number == 12
    with pytest.raises(ValueError):
        bts.parse_name("DB1B.PUBLIC.202506.REL01.04SEP2025.zip")


def test_only_the_parquet_is_fetched_and_it_comes_out_whole(blob, folders):
    s, r = Server(blob), bts.parse_name(NAME)
    record = bts.fetch(r, s)
    assert r.path.read_bytes() == WANTED
    packed = next(m for m in bts.directory(blob[-bts.TAIL:], len(blob)) if m.name.endswith(".parquet")).packed
    assert s.sent == min(len(blob), bts.TAIL) + 30 + packed
    assert record["parquet_sha256"] == __import__("hashlib").sha256(WANTED).hexdigest()
    assert json.loads((folders / "releases" / NAME.replace(".zip", ".json")).read_text())["number"] == 1
    before = s.sent
    bts.fetch(r, s)
    assert s.sent == before                                        # a file that is here is not asked for again


def test_a_damaged_file_is_refused(blob, folders):
    m = next(m for m in bts.directory(blob[-bts.TAIL:], len(blob)) if m.name.endswith(".parquet"))
    bad = bts.Member(m.name, m.method, m.crc ^ 1, m.packed, m.size, m.offset)
    start = bts.data_start(blob[m.offset:m.offset + 30], m.offset)
    out = folders / "x.parquet"
    with pytest.raises(RuntimeError, match="damaged"):
        bts.unpack([blob[start:start + m.packed]], bad, out)
    assert not out.exists() and not out.with_suffix(".part").exists()


def test_a_server_that_ignores_ranges_is_refused(blob, folders):
    with pytest.raises(RuntimeError, match="200"):
        bts.fetch(bts.parse_name(NAME), Server(blob, ranges=False))


def test_nothing_is_downloaded_onto_a_full_drive(blob, folders, monkeypatch):
    monkeypatch.setattr(config, "MIN_FREE_GB", 10 ** 9)
    with pytest.raises(RuntimeError, match="free on the drive"):
        bts.fetch(bts.parse_name(NAME), Server(blob))
