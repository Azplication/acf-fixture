# Refactor: one place writes the JSON file

**Class:** refactor

Move the JSON writing in `NoteStore.add` (`src/notes/store.py`) into a private `_save` method, with no change in behavior.
