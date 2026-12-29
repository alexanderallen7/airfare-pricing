"""Proof of when a forecast was made, with OpenTimestamps (docs/plan.md, amendment 22).

A file's SHA-256, mixed with random bytes, goes to public calendar servers. They put it in the Bitcoin blockchain
within a few hours, and the proof next to the file shows the path from one to the other. The file itself is never
sent. A new proof is "pending" until `upgrade` picks up the finished path.
"""
from __future__ import annotations

import io
import os
from pathlib import Path

import requests
from opentimestamps.calendar import RemoteCalendar
from opentimestamps.core.notary import BitcoinBlockHeaderAttestation, PendingAttestation
from opentimestamps.core.op import OpAppend, OpSHA256
from opentimestamps.core.serialize import StreamDeserializationContext, StreamSerializationContext
from opentimestamps.core.timestamp import DetachedTimestampFile

CALENDARS = ("https://a.pool.opentimestamps.org", "https://b.pool.opentimestamps.org", "https://a.pool.eternitywall.com", "https://ots.btc.catallaxy.com")
ENOUGH = 2                                          # servers that have to answer
EXPLORER = "https://blockstream.info/api"


def proof(path: Path) -> Path:
    return Path(str(path) + ".ots")


def _write(path: Path, d: DetachedTimestampFile) -> None:
    b = io.BytesIO()
    d.serialize(StreamSerializationContext(b))
    path.write_bytes(b.getvalue())


def read(path: Path) -> DetachedTimestampFile:
    with open(path, "rb") as f:
        return DetachedTimestampFile.deserialize(StreamDeserializationContext(f))


def stamp(path: Path) -> list[str]:
    """Make a proof for a file. Refuses if it has one, so a date is never pushed later."""
    if proof(path).exists():
        raise FileExistsError(f"{proof(path).name} is there already")
    with open(path, "rb") as f:
        d = DetachedTimestampFile.from_fd(OpSHA256(), f)
    tip = d.timestamp.ops.add(OpAppend(os.urandom(16))).ops.add(OpSHA256())
    answered = []
    for url in CALENDARS:
        try:
            tip.merge(RemoteCalendar(url, user_agent="ots-stamp").submit(tip.msg, timeout=20))
            answered.append(url)
        except Exception as e:                                       # noqa: BLE001  one server being down is expected
            print(f"  {url}: {type(e).__name__}")
    if len(answered) < ENOUGH:
        raise RuntimeError("too few timestamp servers answered")
    _write(proof(path), d)
    return answered


def _tips(t):
    yield t
    for child in t.ops.values():
        yield from _tips(child)


def upgrade(path: Path) -> bool:
    """Fetch the finished path to the blockchain where it's ready. True once the proof reaches a block."""
    d = read(proof(path))
    changed = False
    for t in list(_tips(d.timestamp)):
        for a in list(t.attestations):
            if isinstance(a, PendingAttestation):
                try:
                    more = RemoteCalendar(a.uri, user_agent="ots-stamp").get_timestamp(t.msg, timeout=20)
                except Exception:                                    # noqa: BLE001  not in a block yet
                    continue
                before = len(list(d.timestamp.all_attestations()))
                t.merge(more)
                changed |= len(list(d.timestamp.all_attestations())) > before
    if changed:
        _write(proof(path), d)
    return bool(blocks(path))


def blocks(path: Path) -> list[tuple[int, bytes]]:
    """The blocks a proof leads to: height, and what the block's merkle root has to be."""
    return [(a.height, msg) for msg, a in read(proof(path)).timestamp.all_attestations() if isinstance(a, BitcoinBlockHeaderAttestation)]


def matches(path: Path) -> bool:
    """Whether the proof is for the file as it is now."""
    with open(path, "rb") as f:
        return OpSHA256().hash_fd(f) == read(proof(path)).file_digest


def verify(path: Path) -> list[tuple[int, int]]:
    """Check the proof against the blockchain, as a public explorer shows it. Returns each block's height and time (Unix)."""
    if not matches(path):
        raise ValueError(f"{path} is not the file that was stamped")
    out = []
    for height, root in blocks(path):
        b = requests.get(f"{EXPLORER}/block/{requests.get(f'{EXPLORER}/block-height/{height}', timeout=30).text}", timeout=30).json()
        if bytes.fromhex(b["merkle_root"])[::-1] != root:
            raise ValueError(f"block {height} does not hold this proof")
        out.append((height, b["timestamp"]))
    return out
