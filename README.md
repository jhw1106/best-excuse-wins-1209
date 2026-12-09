# Best Excuse Wins

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/jhw1106/best-excuse-wins-1209/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/jhw1106/best-excuse-wins-1209/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A tiny program for the make.fun "Best Excuse Wins" competition. Running
`main.py` with Python 3 validates a single original one-line excuse for
missing a deadline (one sentence, 1–140 characters, not blank), then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
creating the directory if needed, and reads the file back to confirm the
raw bytes on disk match the excuse byte-for-byte, with no trailing
newline.

The line it writes:

> I missed the deadline because my laptop updated, restarted, and then spent the morning apologising to me in a language I don't speak.

No randomness, no network, no input files — the same line every run.
