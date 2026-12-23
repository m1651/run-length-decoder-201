# Fastest Run-Length Decoder in Python 3.13

Decodes one run-length encoded line (letter/count pairs such as
`a3b2c1`) into the expanded string (`aaabbc`), reading the sole
`/input/<id>.in` file and writing `/output/<id>.out` (the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables
override those directories when set).

The decoder avoids regular expressions and text decoding: a single
loop over the input bytes builds each count through a digit lookup
table and flushes each run into a `bytearray`. Runs of up to 95
copies come from a precomputed table, so almost no pair allocates a
new string; longer runs use one bytes multiplication. The answer is
written with a single low-level `os.write` call. This beat
translate/split and join-based variants in local benchmarks on the
kit examples.

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/m1651/run-length-decoder-201/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/m1651/run-length-decoder-201/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
