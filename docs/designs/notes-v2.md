# Search notes by word

*   **Author:** the fixture Author
*   **Status:** Approved
*   **Brief:** none; the release fixture for `acf run plan` (ACF v2 Phase 8), approved by `scripts/fixture-push`

## Overview

A user can find the notes that contain some words, from the command line. The search ignores case and runs in linear time.

## Goals

1.  **A user finds notes by words.** `search` returns the notes that hold every word, ignoring case, in their original order.
    *   **Measure:** `tests/test_search.py` passes.
2.  **The CLI exposes it.** `python -m notes.store search <words>` prints the matching notes.
    *   **Measure:** `tests/test_search.py` runs the CLI and checks its output.

## Non-Goals

*   Ranking results, stemming or fuzzy matches.
*   Searching tags.

## Critical User Journeys (CUJs)

### CUJ 1: Find a note by a word

1.  The user adds "Buy milk" and "call Ana".
2.  The user searches for `milk`.
3.  Only "Buy milk" is printed.

## Technical Plan

*   `src/notes/search.py`: `search(notes, query)` lowercases the query's words and each note's words, builds each note's word set once, and keeps the notes that hold every query word.
*   `src/notes/store.py`: the CLI gains `search <words>`, which prints `id<TAB>text` for each match.
*   The plan lands as two units, one PR each: the search function first, then the CLI.

## Enforced by

| Id | Goal | Rule | Rung | Check | Status |
|---|---|---|---|---|---|
| S1 | 1 | `search` ignores case and keeps the notes' order | 4 | `tests/test_search.py` | planned (Phase 1) |
| S2 | 2 | `search <words>` prints only the matching notes | 4 | `tests/test_search.py` | planned (Phase 2) |

## Detailed Implementation Plan

### Phase 1: The search function

| Path | Op | What and why |
|---|---|---|
| `src/notes/search.py` | Modify | Case-insensitive, linear `search`. |
| `tests/test_search.py` | Create | Matching, case, order, and an empty query. |

### Phase 2: The CLI

| Path | Op | What and why |
|---|---|---|
| `src/notes/store.py` | Modify | The `search <words>` command. |
| `tests/test_search.py` | Create | (Phase 1's file) A CLI test. |
| `README.md` | Modify | Shows `search`. |

```acf-scope
version: 1
create:
  - {path: tests/test_search.py, why: "[P1] search tests; [P2] CLI test"}
modify:
  - {path: src/notes/search.py, why: "[P1] case-insensitive linear search"}
  - {path: src/notes/store.py, why: "[P2] search command"}
  - {path: README.md, why: "[P2] document search"}
```
