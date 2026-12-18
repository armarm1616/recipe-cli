import logging
import sys

import pytest

from main import main


@pytest.fixture(autouse=True)
def isolated_run(tmp_path, monkeypatch):
    """Каждый тест работает в своей временной папке, лог не попадает в data/."""
    monkeypatch.chdir(tmp_path)
    yield
    logger = logging.getLogger("recipecli")
    for handler in list(logger.handlers):
        handler.close()
        logger.removeHandler(handler)

def run_main(monkeypatch, *args: str) -> int:
    monkeypatch.setattr(sys, "argv", ["main.py", *args])
    return main()

def test_main_returns_0_and_writes_result_file(tmp_path, monkeypatch) -> None:
    source = tmp_path / "in.txt"
    source.write_text("potato\ncarrot", encoding="utf-8")
    output = tmp_path / "out.txt"

    code = run_main(monkeypatch, "-i", str(source), "-o", str(output), "--thickness", "5")

    assert code == 0
    assert output.read_text(encoding="utf-8") == "potato_sliced_5mm\ncarrot_sliced_5mm"


def test_main_returns_1_for_missing_input_file(tmp_path, monkeypatch) -> None:
    code = run_main(monkeypatch, "-i", str(tmp_path / "missing.txt"))

    assert code == 1

def test_main_returns_3_for_invalid_file_format(tmp_path, monkeypatch) -> None:
    bad_file = tmp_path / "bad.txt"
    bad_file.write_bytes(b"\xff\xfe\xfa")

    code = run_main(monkeypatch, "-i", str(bad_file))

    assert code == 3

def test_main_returns_1_when_input_is_directory(tmp_path, monkeypatch) -> None:
    code = run_main(monkeypatch, "-i", str(tmp_path))

    assert code == 1

def test_main_analyze_mode_returns_0(tmp_path, monkeypatch) -> None:
    source = tmp_path / "in.txt"
    source.write_text("potato\ncarrot", encoding="utf-8")

    code = run_main(monkeypatch, "-i", str(source), "-m", "analyze", "--sauce", "tomato")

    assert code == 0


def test_main_returns_2_when_output_file_is_not_writable(tmp_path, monkeypatch) -> None:
    source = tmp_path / "in.txt"
    source.write_text("potato", encoding="utf-8")

    def deny_write(path, ingredients) -> None:
        raise PermissionError("denied")

    monkeypatch.setattr("main.write_ingredients", deny_write)

    code = run_main(monkeypatch, "-i", str(source), "--thickness", "5")

    assert code == 2


def test_main_returns_0_for_empty_input_file(tmp_path, monkeypatch) -> None:
    source = tmp_path / "empty.txt"
    source.write_text("", encoding="utf-8")

    code = run_main(monkeypatch, "-i", str(source), "-o", str(tmp_path / "out.txt"))

    assert code == 0

