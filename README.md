# Your Job in 2027: The Sharpest Line

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/laithzz21/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/laithzz21/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287)

## The entry

> By 2027, my job is doing your job; your job is checking I did it, fixing what I broke, and taking the blame in the meeting.

One sentence, one prediction: the agent does the work, and the human's
remaining job is checking it, fixing its mistakes, and owning them in
the meeting. The rendered `entry.txt` is 124 characters including the
single trailing newline, safely inside the 1-140 character gate.

## How `main.py` works

`main.py` uses only the Python standard library and no network. It
holds the line as a constant and validates it before writing anything:
exactly one cleanly spaced line with no padding, tabs, control
characters, quotes, or ellipsis; a single sentence opening with the
2027 landing date and ending in terminal punctuation; a word count in
the sharp-line range; concrete details ("your job", "checking",
"blame") present; and no generic-doom or explainer phrases. The
rendered output (line plus one trailing newline) must be safely
within the character limit.

The output path is resolved in this order:

1. `$MAKEFUN_OUTPUT`, if set (treated as a file path);
2. `/output/entry.txt`, if `/output` exists;
3. `./output/entry.txt` otherwise.

Parent folders of the chosen path are created if needed, and the
program refuses to write if the path is an existing directory. It
writes only to that output path, so it works with the repository
mounted read-only. After writing, it reads the file back, verifies it
matches the validated bytes exactly, confirms one line with one
trailing newline within the 140-character gate, and prints the path,
the character count including the newline, and the SHA-256 of the
output. It exits `0` on success, `1` on a validation or I/O error,
and `2` on unexpected command-line arguments (`--help` prints usage).

## Run it

```sh
python3 main.py
# or, to choose the output file explicitly:
MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
```
