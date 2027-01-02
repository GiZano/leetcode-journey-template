import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.fixture
def scaffold(tmp_path):
    source = Path(__file__).resolve().parents[1] / "utils"
    tools = tmp_path / "utils"
    tools.mkdir()
    for path in [source / "scaffold.py", *source.glob("template.*")]:
        shutil.copyfile(path, tools / path.name)

    def run(*args):
        return subprocess.run(
            [sys.executable, str(tools / "scaffold.py"), *args],
            cwd=tools,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )

    return run


@pytest.mark.parametrize("lang", ["py", "cpp", "java"])
def test_scaffold_uses_template_and_fills_header(scaffold, tmp_path, lang):
    result = scaffold("-i", "1", "-t", "Two Sum", "-d", "easy", "-l", lang)
    assert result.returncode == 0, result.stderr
    path = tmp_path / "solutions" / "easy" / f"0001-two-sum.{lang}"
    text = path.read_text(encoding="utf-8")
    assert "Problem: 1. Two Sum" in text
    assert re.search(r"Date: \d{4}-\d{2}-\d{2}", text)
    assert "Time: O(...)" in text


def test_existing_solution_requires_force(scaffold, tmp_path):
    args = ["--id", "42", "--title", "A / B: Test!", "--difficulty", "hard", "--lang", "py"]
    assert scaffold(*args).returncode == 0
    path = tmp_path / "solutions" / "hard" / "0042-a-b-test.py"
    path.write_text("keep me", encoding="utf-8")
    assert scaffold(*args).returncode != 0
    assert path.read_text(encoding="utf-8") == "keep me"
    assert scaffold(*args, "--force").returncode == 0
    assert "Problem: 42. A / B: Test!" in path.read_text(encoding="utf-8")


def test_new_template_is_discovered(scaffold, tmp_path):
    (tmp_path / "utils" / "template.rs").write_text(
        "// Problem: [Number]. [Title]\n// Rust starter\n", encoding="utf-8"
    )
    assert scaffold("-i", "10", "-t", "Test", "-d", "medium", "-l", "rs").returncode == 0
    text = (tmp_path / "solutions/medium/0010-test.rs").read_text(encoding="utf-8")
    assert "// Date:" in text and "// Rust starter" in text


@pytest.mark.parametrize(
    "problem, title, lang",
    [
        ("0", "Test", "py"),
        ("1", "...", "py"),
        ("1", "Test", "../unknown"),
    ],
)
def test_invalid_arguments_leave_no_file(scaffold, tmp_path, problem, title, lang):
    result = scaffold("-i", problem, "-t", title, "-d", "easy", "-l", lang)
    assert result.returncode == 2
    assert not (tmp_path / "solutions").exists()
