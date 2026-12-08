# notes

A tiny note store. Notes live in memory, or in a JSON file when the store is given a path.

```sh
uv run pytest -q                                # run the tests
NOTES_FILE=notes.json uv run python -m notes.store add "buy milk"
NOTES_FILE=notes.json uv run python -m notes.store list
```

This repo is the golden fixture for the Azplicacion Coding Framework (ACF). Its design is `docs/designs/notes.md`.
