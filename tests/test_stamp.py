"""The date proofs: each one is for the file beside it, and a changed file fails."""
import pytest

pytest.importorskip("opentimestamps")
from fares import config, saved, stamp  # noqa: E402


def test_every_saved_forecast_has_a_proof_that_matches_it():
    for e in saved.index():
        for name in ("forecast.csv", "record.json"):
            assert stamp.matches(saved.folder(e["name"]) / name), (e["name"], name)


def test_a_changed_file_no_longer_matches_and_a_second_stamp_is_refused(tmp_path):
    source = config.FORECASTS / "2026-10" / "forecast.csv"
    f = tmp_path / "forecast.csv"
    f.write_bytes(source.read_bytes().replace(b"DL", b"AA", 1))
    stamp.proof(f).write_bytes(stamp.proof(source).read_bytes())
    assert not stamp.matches(f)
    with pytest.raises(FileExistsError):
        stamp.stamp(f)
