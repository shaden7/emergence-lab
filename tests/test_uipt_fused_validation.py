"""Fused sum-to-one validation and cumulative boundaries: cost-only, byte-identical.

The builders used to validate with a separate ``sum(...) != 1`` pass and the
cache then recomputed the same exact prefix sums. Both now come from one pass
(``_validated_table``). These tests pin that the values, error behaviour and
same-seed samples are unchanged, and that each miss computes the prefix sums once.
"""
from __future__ import annotations

from collections import namedtuple
from fractions import Fraction
from itertools import accumulate

import pytest

from emergence_lab import uipt_peeling as U
from test_uipt_table_cache import _fingerprint

# sha256 sample fingerprints computed on main 727b74f (before this change) with
# tests/test_uipt_table_cache._fingerprint; seeds >= 10**12 are the excluded
# pilot namespace 10**12 + R*10**6 + i.
GOLDEN = [
    (2, 0, "full", "af28b7ea3fecdec7e5814d3d1a0c57edefb5c4400529eb2e0a2eda7e24267952"),
    (2, 1, "full", "2e5d6e2d308d440268203fc39dc4fe049d0ab0f60ac74a705ef2d34cf3cadfa2"),
    (2, 2, "full", "fb464f5c9449e542ec4b010d7d49437530c2725751afdfd53bcd2d450addfd3f"),
    (2, 3, "full", "33871c7ca80ab11fa92e04d8f29e62878bfaecb89b3849a75a624869b4db4da9"),
    (4, 0, "full", "cabab824fdb61ead8b40c467072a4ee416bf70f0b8390f3375dca31e22f439e9"),
    (4, 1, "full", "d1e31911ec4b08383339fa072c3a0902ea5cc2ca11afcead639462a79b183faa"),
    (4, 2, "full", "26cfb65d4c8b76bb0d82c822c7483279c48c75dc40ee5ccd97714db351675e18"),
    (4, 3, "full", "0d31304b45905ed29b3f78961806311b2465579cec68a7266e2215f84455a4cf"),
    (2, 0, "lazy", "d5334472466a123eedb88bbf768c5ac363afa7665ea7a915c8e860af598f1db2"),
    (2, 1, "lazy", "ac6dea1fd39a83c3f7ead80ac248974972976d2f937dca31e6119af63b84c497"),
    (2, 2, "lazy", "9b5225b6a4dc74a95e45908a4df8ebc475474c6df06ca7d2e14266180a8318d6"),
    (2, 3, "lazy", "aabd29d98983e4692f7eea0acabf20ca4fb3b1a7f9d64840c249a7e6a6f04d9a"),
    (4, 0, "lazy", "ca2c3a6e72dee1ddae44d29c5cb8ddc825bf608d0a6169fc260d827f9449f02c"),
    (4, 1, "lazy", "b3f89de387a48c11dae1245592b2d0fab6984beeba78d32c3e324f9a2879d143"),
    (4, 2, "lazy", "85b9040a8ccf228d12a05dea3edc2be5997801fa40fb1c7d824245fbd701fb99"),
    (4, 3, "lazy", "84f90897fe5be500b23e194e8dda3fa66f3fa43125244b077d6a4f4b27751a7c"),
    (8, 10**12 + 8*10**6 + 0, "lazy", "32693081eb7bd37f1154bceb75fddd704b1add407d7a4ba7943e8dd682de43a4"),
    (8, 10**12 + 8*10**6 + 1, "lazy", "1cc781594a795089adf5264843380f82c115e350a97b7bde3f25f917df00c5bd"),
    (8, 10**12 + 8*10**6 + 2, "lazy", "bfede14857535b627cf43c65b8254fa3781de5e271c1b368410c6bfa80453501"),
    (12, 10**12 + 12*10**6 + 0, "lazy", "ef2ed4abb629385d8c0ff554dc83801141f075a42ac3ea6d9c54a852a8b58dab"),
    (12, 10**12 + 12*10**6 + 1, "lazy", "6a885fe0bab2b345b12e83dbb4a44c2d62931a6f9e4d57a1296f5931bac91d43"),
    (12, 10**12 + 12*10**6 + 2, "lazy", "f7d4a106953c63374f63955fa37c4a3b8c4476f07c38857cfc78e266aa8750a2"),
]

_Outcome = namedtuple("_Outcome", "probability")


@pytest.mark.parametrize("radius,seed,fill,digest", GOLDEN)
def test_samples_match_pre_change_fingerprints(radius, seed, fill, digest):
    U.clear_transition_table_cache()
    assert _fingerprint(U.sample_uipt_neighborhood(radius, seed, fill=fill)) == digest


@pytest.mark.parametrize("kind", ["uipt", "free"])
def test_builders_attach_exact_prefix_sums(kind):
    build = getattr(U, f"_build_{kind}_transition_probabilities")
    for m in range(0, 80):
        table = build(m)
        assert isinstance(table, U._ExactTable) and isinstance(table, tuple)
        probabilities = [outcome.probability for outcome in table]
        assert all(isinstance(p, Fraction) and p > 0 for p in probabilities)
        # Independent reference: plain prefix sums, starting from exact zero.
        reference = [Fraction(0), *accumulate(probabilities)]
        assert list(table._cumulative) == reference
        assert table._cumulative[-1] == 1


@pytest.mark.parametrize("kind", ["uipt", "free"])
def test_each_miss_computes_prefix_sums_once(kind, monkeypatch):
    calls = []
    original = U._cumulative_boundaries

    def counting(*args):
        calls.append(len(args[0]))
        return original(*args)

    monkeypatch.setattr(U, "_cumulative_boundaries", counting)
    public = getattr(U, f"{kind}_transition_probabilities")
    U.clear_transition_table_cache()
    for m in (0, 1, 5, 40):
        table = public(m)
        assert public(m) is table
    assert len(calls) == 4
    U.clear_transition_table_cache()


def test_validation_errors_are_unchanged():
    bad = (_Outcome(Fraction(1, 3)), _Outcome(Fraction(1, 3)))
    with pytest.raises(ArithmeticError, match="custom message"):
        U._validated_table(bad, "custom message")
    with pytest.raises(ArithmeticError, match="categorical probabilities do not sum exactly to one"):
        U._cached_table("test-bad", 0, lambda m: bad)


def test_cached_table_still_validates_plain_tuple_builders():
    good = (_Outcome(Fraction(1, 3)), _Outcome(Fraction(2, 3)))
    U.clear_transition_table_cache()
    table = U._cached_table("test-plain", 0, lambda m: good)
    assert tuple(table) == good and table._cumulative == (0, Fraction(1, 3), 1)
    assert U._cached_table("test-plain", 0, lambda m: good) is table
    U.clear_transition_table_cache()
