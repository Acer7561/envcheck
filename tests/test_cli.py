from pathlib import Path
from envcheck.cli import validate_env


def test_valid_env(tmp_path: Path) -> None:
    example = tmp_path / ".env.example"
    env = tmp_path / ".env"
    example.write_text("API_KEY=\nPORT=8080\n", encoding="utf-8")
    env.write_text("API_KEY=secret\nPORT=8080\n", encoding="utf-8")

    assert validate_env(example, env) == []


def test_missing_and_empty_keys(tmp_path: Path) -> None:
    example = tmp_path / ".env.example"
    env = tmp_path / ".env"
    example.write_text("API_KEY=\nDB_URL=\n", encoding="utf-8")
    env.write_text("API_KEY=\n", encoding="utf-8")

    problems = validate_env(example, env)
    assert "Empty value for key: API_KEY" in problems
    assert "Missing key: DB_URL" in problems
