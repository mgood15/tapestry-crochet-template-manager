from pathlib import Path

from tapestry_manager.cli import get_template_path


def test_argument_path_is_used() -> None:
    path = Path("template_draft.txt")

    assert get_template_path(path) == path


def test_missing_argument_prompts(monkeypatch) -> None:
    monkeypatch.setattr("builtins.input", lambda _: "template_draft.txt")

    assert get_template_path(None) == Path("template_draft.txt")
