"""A note store kept in memory, or in a JSON file when given a path."""

from __future__ import annotations

import json
import os
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Note:
    id: int
    text: str


class NoteStore:
    def __init__(self, path: Path | None = None):
        self._path = path
        self._notes: list[Note] = []
        if path is not None and path.exists():
            self._notes = [Note(**n) for n in json.loads(path.read_text())]

    def add(self, text: str) -> Note:
        text = text.strip()
        if not text:
            raise ValueError("a note needs text")
        note = Note(id=len(self._notes) + 1, text=text)
        self._notes.append(note)
        if self._path is not None:
            self._path.write_text(json.dumps([asdict(n) for n in self._notes], indent=2) + "\n")
        return note

    def list(self) -> list[Note]:
        return list(self._notes)


def main(argv: list[str]) -> int:
    """`python -m notes.store add <text>` or `python -m notes.store list`, on $NOTES_FILE."""
    store = NoteStore(Path(os.environ.get("NOTES_FILE", "notes.json")))
    if len(argv) == 2 and argv[0] == "add":
        note = store.add(argv[1])
        print(f"{note.id}\t{note.text}")
        return 0
    if argv == ["list"]:
        for note in store.list():
            print(f"{note.id}\t{note.text}")
        return 0
    print("usage: python -m notes.store add <text> | list", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
