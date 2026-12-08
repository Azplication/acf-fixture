# Brief: tags on notes

**Class:** Feature

**Problem.** Notes pile up in one flat list. A user who keeps home errands and work reminders in the same store can't see one group without reading all of them.

**Outcome.** A user tags a note when adding it, and lists only the notes with a given tag.

**Scope.**
*   Tags are short words attached at `add` time. A note may have none.
*   `list` filters by one tag.
*   Tags are saved in the existing JSON file, and files written before tags existed still load.

**Out of scope.** Editing or deleting tags, filtering by several tags, and full-text search.

**Done when.** The tests pass, and the verification skill shows a tagged note listed by its tag while an untagged note is left out.
