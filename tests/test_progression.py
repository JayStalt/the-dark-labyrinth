"""Tests for the save file / progress tracking."""

from __future__ import annotations

from pathlib import Path

from labyrinth.progression.save import Progress


def test_default_progress() -> None:
    p = Progress()
    assert p.runs_started == 0
    assert p.unlocked_companions == []
    assert p.difficulty_modifier == 1.0


def test_difficulty_scales_with_runs() -> None:
    p = Progress(runs_started=5)
    assert abs(p.difficulty_modifier - 1.5) < 1e-9


def test_unlock_is_idempotent() -> None:
    p = Progress()
    assert p.unlock("the_lamplighter") is True
    assert p.unlock("the_lamplighter") is False
    assert p.unlocked_companions == ["the_lamplighter"]


def test_save_and_load_roundtrip(tmp_path: Path) -> None:
    path = tmp_path / "progress.json"
    original = Progress(
        runs_started=3,
        runs_completed=2,
        runs_won=1,
        unlocked_companions=["the_lamplighter", "spear_of_ash"],
    )
    original.save(path)

    loaded = Progress.load(path)
    assert loaded.runs_started == 3
    assert loaded.runs_completed == 2
    assert loaded.runs_won == 1
    assert loaded.unlocked_companions == ["the_lamplighter", "spear_of_ash"]


def test_load_missing_file_returns_default(tmp_path: Path) -> None:
    loaded = Progress.load(tmp_path / "does_not_exist.json")
    assert loaded == Progress()


def test_load_corrupt_file_returns_default(tmp_path: Path) -> None:
    path = tmp_path / "progress.json"
    path.write_text("not json at all {{{")
    loaded = Progress.load(path)
    assert loaded == Progress()
