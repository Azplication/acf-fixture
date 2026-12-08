# Add and list notes

The baseline every CUJ builds on. Run it in the CUJ's folder before the CUJ's own steps.

## Steps

```sh
export NOTES_FILE=artifacts/cuj-<n>/notes.json
rm -f "$NOTES_FILE"
uv run python -m notes.store add "buy milk"
uv run python -m notes.store add "call Ana"
uv run python -m notes.store list
```

## Expected

*   Each `add` exits 0 and prints the new note's id, a tab, then its text.
*   `list` exits 0 and prints, in order:

    ```
    1	buy milk
    2	call Ana
    ```

*   `uv run python -m notes.store add "   "` exits non-zero: an empty note is refused.
