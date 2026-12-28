# makefun-csv-column-count-3d3d3f78

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/johnson007385/makefun-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/johnson007385/makefun-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields on each line of a text file by the brief's scanner:
a double-quote toggles the in-quotes flag wherever it stands, a doubled
double-quote inside quotes is one literal quote, and a comma is a field
boundary only while the flag is off. The field count is one more than the
boundary commas, so an empty line has one field.

The program works on raw bytes (only quote, comma and LF are meaningful,
and none of them can occur inside a multi-byte UTF-8 sequence) and uses
the parity of the quote count before each comma to decide whether the
flag is on, which is exactly the scanner's state. Lines end at LF only.

## Run it

```sh
python3 -P -s main.py
```

It reads the single file in `/input` (`<id>.in`) and writes one decimal
field count per input line, each followed by an LF, to `/output/<id>.out`.
