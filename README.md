[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mildcao/makefun-rle-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mildcao/makefun-rle-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for [Fastest Run-Length Decoder in Python 3.13 on make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

# Fastest Run-Length Decoder in Python 3.13

Entry for make.fun bounty `u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`.

## Summary
- Single-file Python 3.13 standard-library implementation (`main.py`, 1,269 bytes).
- Reads `/input/<id>.in` and writes `/output/<id>.out` byte-for-byte with a trailing LF (`\n`).
- Zero heavy imports (`os` only; avoids `re` startup overhead).
- Uses C-level `bytes.translate` to split letters (decoded as ASCII only at 1 byte/pair) and counts (`bytes` directly into `map(int, ...)`), then `"".join(map(str.__mul__, letters, counts))` with zero Python bytecode loops and direct `os.write`.
- Contains no native/compiled artifacts, no network access, and no forbidden dynamic loading tokens.

## Verified Local Results (Python 3.11.2, `python3 -P -s`)
- 9/9 end-to-end test cases passed across 2x deterministic runs.
- Full-scale case (`100,000` pairs -> `1,000,001` bytes): `18.4 ms` total wall time (including ~`9.7 ms` Python startup).
