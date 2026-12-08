# Bug: search misses a word typed in another case

**Class:** bug-fix

Searching for `Milk` misses the note "buy milk", although the docstring of `search` in `src/notes/search.py` promises a case-insensitive match; fix it and add a regression test.
