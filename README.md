# envcheck

Small Python CLI tool to check that a `.env` file has all keys defined in `.env.example`.

## Usage

```bash
envcheck --example .env.example --env .env
```

Pass `--allow-empty` if blank values are acceptable.

## Tests

```bash
pytest
```
