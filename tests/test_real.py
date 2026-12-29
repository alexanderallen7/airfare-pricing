"""The same look-ahead check as test_ahead.py, on the real tables. Skipped where they are not downloaded."""
import numpy as np
import pytest

from fares import ahead as A
from fares import cli, config
from fares import models as Q
from tests.made_up import scramble_after

pytestmark = [pytest.mark.data, pytest.mark.skipif(not (config.TABLES / "fares").exists(), reason="needs the downloaded files")]


def test_nothing_after_the_cutoff_reaches_a_real_forecast():
    known, month = cli.known(), 202605
    a, b = Q.walk(known, [month]), Q.walk(scramble_after(known, month), [month])
    assert len(a) == len(b) > 9000
    assert np.array_equal(a[list(Q.METHODS)].to_numpy(float), b[list(Q.METHODS)].to_numpy(float), equal_nan=True)
    assert not np.allclose(a.actual, b.actual, equal_nan=True)
