# malez

malez is a small Python tool for width check on CSV files: it reads input, reports what it finds, and exits with a clear status code.

malez: compact csv utility for width check (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/malez/releases)
- [Wiki](https://github.com/fehoz/malez/wiki)

## Usage

```sh
python -m malez input.csv
```

Or from code:

```python
from main import run

status = run(["--fix", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: numeric-looking IDs lose leading zeros when opened in spreadsheets, and RFC 4180 is followed loosely; quoted newlines inside fields are common.

## Install

```sh
pip install git+https://github.com/fehoz/malez
```

No runtime dependencies. Tested with Python 3.10+.

## Edge cases it handles

- Header names often differ only in case, spaces or punctuation.
- Empty trailing columns change the field count per row.
- Excel adds a BOM and may use semicolons in some locales.
- Mixed line endings appear when files are concatenated.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N rows |
| `--quiet` | print nothing, only set the exit code |
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

It does not try to repair every malformed row; it reports what it cannot handle.

## FAQ

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.


## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Numeric-looking IDs lose leading zeros when opened in spreadsheets. RFC 4180 is followed loosely; quoted newlines inside fields are common. Header names often differ only in case, spaces or punctuation. Empty trailing columns change the field count per row. Excel adds a BOM and may use semicolons in some locales. Mixed line endings appear when files are concatenated.

## Example report

```
malez: row 1: ok - numeric-looking IDs lose leading zeros when opened in spread
malez: row 2: fix - RFC 4180 is followed loosely; quoted newlines inside fields 
malez: row 3: warn - header names often differ only in case, spaces or punctuatio
malez: row 4: fix - empty trailing columns change the field count per row
malez: row 5: ok - Excel adds a BOM and may use semicolons in some locales
malez: row 6: ok - mixed line endings appear when files are concatenated
malez: row 7: warn - numeric-looking IDs lose leading zeros when opened in spread
malez: row 8: fix - RFC 4180 is followed loosely; quoted newlines inside fields 
malez: row 9: warn - header names often differ only in case, spaces or punctuatio
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. There is no configuration file, only flags. The parser never guesses silently; it reports ambiguity.

## Changelog

- unreleased: initial version.
