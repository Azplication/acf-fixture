# Tags on notes

*   **Author:** the fixture Author
*   **Status:** Approved
*   **Brief:** [`docs/program/egm/concepts_brief.md`](../program/egm/concepts_brief.md)

## Overview

A user can attach tags to a note and list only the notes that carry a tag. Tags live with the note in the same JSON file.

## Goals

1.  **A note can carry tags.** `add` takes optional tags, and `list` can filter by one tag.
    *   **Measure:** `tests/test_tags.py` passes, and CUJ 1 passes in the verification skill.

## Non-Goals

*   Renaming or deleting tags.
*   Searching note text.

## Critical User Journeys (CUJs)

### CUJ 1: Tag a note and list notes by tag

1.  The user adds "buy milk" with the tags `home` and `errand`, and adds "call Ana" with no tag.
2.  The user lists notes with the tag `home`.
3.  Only "buy milk" is listed, with its tags.

## Technical Plan

*   `src/notes/tags.py` holds `normalize(tags) -> tuple[str, ...]`: it trims each tag, drops empty ones and duplicates, and keeps the first-seen order.
*   `Note` gains `tags: tuple[str, ...] = ()`. A file written before this change still loads, with no tags.
*   `NoteStore.add(text, tags=())` stores `normalize(tags)`. `NoteStore.list(tag=None)` returns the notes that carry `tag`, or every note.
*   The CLI takes `add <text> [--tag T]...` and `list [--tag T]`.

## Enforced by

| Id | Goal | Rule | Rung | Check | Status |
|---|---|---|---|---|---|
| T1 | 1 | `list` with a tag returns only the notes that carry it | 4 | `tests/test_tags.py` | planned (Phase 1) |

## Detailed Implementation Plan

### Phase 1: Tags

| Path | Op | What and why |
|---|---|---|
| `src/notes/tags.py` | Create | `normalize(tags)`. |
| `tests/test_tags.py` | Create | Normalizing, filtering by tag, and loading a file with no tags. |
| `src/notes/store.py` | Modify | `Note.tags`, `add(text, tags)`, `list(tag)` and the CLI flags. |
| `README.md` | Modify | Shows `--tag`. |

```acf-scope
version: 1
create:
  - {path: src/notes/tags.py, why: "tag normalization"}
  - {path: tests/test_tags.py, why: "tag tests"}
modify:
  - {path: src/notes/store.py, why: "tags on Note, add and list"}
  - {path: README.md, why: "document --tag"}
```
