# davep

davep is a Python utility that inspects TOML files for dotted key issues and returns a precise exit code.

davep - dotted key for TOML files, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Getting it

```sh
pip install git+https://github.com/gomyx/davep
```

Single file, standard library only. Works on Python 3.10 or newer.

## Running it

```sh
python -m davep sample.toml
```

From code:

```python
from main import run

code = run(["--write", "sample.toml"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Flags

| Option | Effect |
|---|---|
| `--limit N` | inspect at most N tables |
| `-` | read from stdin |
| `--fail-fast` | stop at the first finding |
| `--format ndjson` | one JSON object per finding |

## Motivation

Background. Inline tables cannot span multiple lines in TOML 1.0. On top of that, a table cannot be defined twice, even with the same keys.

## What it catches

- Integers are 64-bit, so larger values must be strings.
- Arrays of tables ([[x]]) and plain arrays look similar but behave differently.
- Dotted keys and table headers can define the same table in conflicting ways.

## Questions

**How big can inputs be?**
Inputs are processed table by table, so size is bounded by disk, not memory.

**Will it modify my TOML files?**
No. `--write` creates a separate file and leaves the original alone.

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.


## Helping out

Patches with a fixture are easy to merge.

## Notes on TOML files

Inline tables cannot span multiple lines in TOML 1.0. A table cannot be defined twice, even with the same keys. Integers are 64-bit, so larger values must be strings. Arrays of tables ([[x]]) and plain arrays look similar but behave differently. Dotted keys and table headers can define the same table in conflicting ways. Local date-times carry no offset and are easy to misread as UTC.

## Sample output

```
davep [note] table #1: inline tables cannot span multiple lines in TOML 1.0
davep [pass] table #2: a table cannot be defined twice, even with the same keys
davep [repair] table #3: integers are 64-bit, so larger values must be strings
davep [note] table #4: arrays of tables ([[x]]) and plain arrays look similar but b
davep [repair] table #5: dotted keys and table headers can define the same table in c
davep [note] table #6: local date-times carry no offset and are easy to misread as 
davep [note] table #7: inline tables cannot span multiple lines in TOML 1.0
davep [pass] table #8: a table cannot be defined twice, even with the same keys
davep [note] table #9: integers are 64-bit, so larger values must be strings
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Flags only, no config file. Ambiguity is reported, never guessed. Findings go to stdout, diagnostics to stderr.

## History

- main: work in progress.
