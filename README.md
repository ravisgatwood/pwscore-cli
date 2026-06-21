# pwscore-cli

`pwscore` reads one password from standard input and prints a score from 0 to 100. It never writes the password to disk or includes it in the output.

## Quick start

```sh
python -m pwscore.cli --stdin
```

Type or pipe the password, then press Enter:

```sh
printf 'CorrectHorse1!Battery\n' | python -m pwscore.cli --stdin
```

```text
score: 100/100 (excellent)
length: 21
classes: lower, upper, digit, symbol
suggestions:
- keep this password unique to one account
```

For JSON output:

```sh
printf 'abc\n' | python -m pwscore.cli --stdin --json
```

```json
{"classes": ["lower"], "length": 3, "score": 16, "strength": "weak", "suggestions": ["use at least 12 characters", "add an uppercase letter", "add a digit", "add a symbol"]}
```

## Flags

| Flag | Default | Description |
| --- | --- | --- |
| `--stdin` | required | Read one password from standard input. |
| `--json` | off | Print a JSON object instead of the text report. |
| `--min-score N` | `0` | Exit with status 3 when the score is below `N`. |

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Password scored and met `--min-score`. |
| `1` | Standard input was empty after trimming line endings. |
| `2` | Usage error, including a missing `--stdin` flag. |
| `3` | Password scored but fell below `--min-score`. |

## How scoring works

The score combines length points, one point block per character class, and a bonus for longer passwords. Classes are lowercase, uppercase, digit, and symbol. The final value is capped at 100.

Passwords are read with `stream.read()` and only the trailing line ending is removed. The input is not stored in a database, log, or temporary file.

## Tests

```sh
python -m unittest discover -s tests -v
```
