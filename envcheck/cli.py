from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_env_keys(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            values[key] = val
    return values


def validate_env(example_path: Path, env_path: Path, allow_empty: bool = False) -> list[str]:
    if not example_path.exists():
        return [f"Missing example file: {example_path}"]
    if not env_path.exists():
        return [f"Missing env file: {env_path}"]

    expected = parse_env_keys(example_path)
    actual = parse_env_keys(env_path)

    problems: list[str] = []
    for key in expected:
        if key not in actual:
            problems.append(f"Missing key: {key}")
        elif not allow_empty and actual[key] == "":
            problems.append(f"Empty value for key: {key}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check .env against .env.example")
    parser.add_argument("--example", default=".env.example", help="Path to template file")
    parser.add_argument("--env", default=".env", help="Path to env file")
    parser.add_argument("--allow-empty", action="store_true", help="Allow empty values")
    args = parser.parse_args(argv)

    problems = validate_env(
        Path(args.example),
        Path(args.env),
        allow_empty=args.allow_empty,
    )
    if problems:
        for p in problems:
            print(f"[envcheck] {p}", file=sys.stderr)
        return 1

    print("[envcheck] OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
