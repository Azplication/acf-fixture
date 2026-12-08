import pytest

from notes.store import NoteStore, main


def test_add_then_list_returns_notes_in_order():
    store = NoteStore()
    store.add("buy milk")
    store.add("  call Ana  ")
    assert [(n.id, n.text) for n in store.list()] == [(1, "buy milk"), (2, "call Ana")]


def test_empty_note_is_refused():
    with pytest.raises(ValueError):
        NoteStore().add("   ")


def test_notes_survive_a_reload(tmp_path):
    path = tmp_path / "notes.json"
    NoteStore(path).add("first")
    assert [n.text for n in NoteStore(path).list()] == ["first"]


def test_cli_adds_and_lists(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("NOTES_FILE", str(tmp_path / "notes.json"))
    assert main(["add", "hello"]) == 0
    assert main(["list"]) == 0
    assert capsys.readouterr().out == "1\thello\n1\thello\n"
