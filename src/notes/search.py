"""Search notes by words. The release fixture for perf, hillclimb and bug-fix (ACF v2 Phase 8).

`search` is quadratic on purpose: for every note it rebuilds the word list of every note. It also has
one known bug: the docstring promises a case-insensitive match, but `search` compares words as typed.
"""

from __future__ import annotations

from notes.store import Note


def words(text: str) -> list[str]:
    return [w.strip(".,!?;:") for w in text.split()]


def search(notes: list[Note], query: str) -> list[Note]:
    """The notes whose text holds every word of `query`, ignoring case, in their original order."""
    wanted = words(query)
    found = []
    for note in notes:
        index = {n.id: words(n.text) for n in notes}  # rebuilt for every note: O(n²)
        if all(w in index[note.id] for w in wanted):
            found.append(note)
    return found


def bench(n: int = 2000) -> float:
    """Seconds for one search over `n` notes; `python -m notes.search` prints it."""
    import time

    notes = [Note(id=i, text=f"note {i} buy milk and bread") for i in range(1, n + 1)]
    start = time.perf_counter()
    search(notes, "milk bread")
    return time.perf_counter() - start


if __name__ == "__main__":
    print(f"{bench():.4f}")
