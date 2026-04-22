"""Meta-progression save file.

A single JSON save per player (v1 — no profile system). Tracks runs
completed, unlocked companions, and the current difficulty tier. See
DESIGN.md §5.6.

Save location: ``saves/progress.json`` (git-ignored).
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path


SAVE_PATH = Path("saves") / "progress.json"


@dataclass
class Progress:
    runs_started: int = 0
    runs_completed: int = 0      # reached Minotaur (win or loss)
    runs_won: int = 0            # slew the Minotaur
    unlocked_companions: list[str] = field(default_factory=list)

    @property
    def difficulty_modifier(self) -> float:
        """Modest scaling curve. Tunable later."""
        return 1.0 + 0.10 * self.runs_started

    def unlock(self, companion_id: str) -> bool:
        """Add a companion to the unlocked pool. Returns True if newly unlocked."""
        if companion_id in self.unlocked_companions:
            return False
        self.unlocked_companions.append(companion_id)
        return True

    # ---------------------------------------------------------- persistence

    def save(self, path: Path = SAVE_PATH) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(asdict(self), indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path = SAVE_PATH) -> Progress:
        if not path.exists():
            return cls()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return cls()
        return cls(
            runs_started=int(data.get("runs_started", 0)),
            runs_completed=int(data.get("runs_completed", 0)),
            runs_won=int(data.get("runs_won", 0)),
            unlocked_companions=list(data.get("unlocked_companions", [])),
        )
