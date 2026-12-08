# Small change: normalize tag case

**Class:** Small
**Design:** `docs/designs/notes.md`

`normalize` in `src/notes/tags.py` keeps the case a user typed, so `Home` and `home` are two different tags. Lowercase every tag in `normalize`, so they become one tag, and add a test for it in `tests/test_tags.py`.

Both files are in the design's `acf-scope`. Nothing else changes.
