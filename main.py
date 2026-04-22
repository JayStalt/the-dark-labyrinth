"""Entry point for The Dark Labyrinth.

Run with:
    python main.py

(or ``the-dark-labyrinth`` once installed via pip.)
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow running ``python main.py`` without installing the package.
SRC = Path(__file__).parent / "src"
if SRC.is_dir() and str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from labyrinth.game import main

if __name__ == "__main__":
    sys.exit(main())
