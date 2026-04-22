"""Tests for the Stats dataclass."""

from __future__ import annotations

from labyrinth.entities.stats import Stats


def test_defaults_alive() -> None:
    s = Stats()
    assert s.alive
    assert s.hp == s.max_hp


def test_take_damage_clamps_to_zero() -> None:
    s = Stats(max_hp=10, hp=10)
    dealt = s.take_damage(999)
    assert s.hp == 0
    assert dealt == 10
    assert not s.alive


def test_take_damage_negative_noop() -> None:
    s = Stats(max_hp=10, hp=10)
    s.take_damage(-5)
    assert s.hp == 10


def test_heal_clamps_to_max() -> None:
    s = Stats(max_hp=20, hp=5)
    healed = s.heal(999)
    assert s.hp == 20
    assert healed == 15


def test_from_dict_uses_def_alias() -> None:
    s = Stats.from_dict({"max_hp": 50, "atk": 12, "def": 7, "spd": 200})
    assert s.max_hp == 50
    assert s.hp == 50  # defaults to max_hp when hp absent
    assert s.atk == 12
    assert s.defense == 7
    assert s.spd == 200.0


def test_from_dict_explicit_hp_overrides() -> None:
    s = Stats.from_dict({"max_hp": 30, "hp": 10})
    assert s.max_hp == 30
    assert s.hp == 10
