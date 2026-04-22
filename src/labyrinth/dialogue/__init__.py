"""Dialogue system — JSON-driven NPC conversations.

STUB. See DESIGN.md §5.4. Dialogue trees live in ``data/dialogue/<npc_id>.json``
with portraits in ``assets/portraits/<npc_id>.png``.

Schema sketch::

    {
      "npc_id": "the-lamplighter",
      "portrait": "lamplighter.png",
      "nodes": {
        "start": {
          "text": "You've come far, warrior. Farther than most.",
          "choices": [
            {"text": "Who are you?", "next": "who"},
            {"text": "Leave.", "next": null}
          ]
        },
        ...
      }
    }
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class DialogueChoice:
    text: str
    next: str | None


@dataclass
class DialogueNode:
    text: str
    choices: list[DialogueChoice]


@dataclass
class DialogueTree:
    npc_id: str
    portrait: str
    nodes: dict[str, DialogueNode]

    @classmethod
    def load(cls, path: Path) -> DialogueTree:
        data = json.loads(path.read_text(encoding="utf-8"))
        nodes = {
            key: DialogueNode(
                text=node["text"],
                choices=[
                    DialogueChoice(text=c["text"], next=c.get("next"))
                    for c in node.get("choices", [])
                ],
            )
            for key, node in data["nodes"].items()
        }
        return cls(
            npc_id=data["npc_id"],
            portrait=data.get("portrait", ""),
            nodes=nodes,
        )


# TODO: walker/driver that tracks current node, handles "next is null" (end),
# and dispatches choice input from the DialogueState.
