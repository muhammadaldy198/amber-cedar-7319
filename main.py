"""Sum the squares of the even integers in the single input line.

The line is sampled first.  When tokens are short and at least a
fifth of the sample is even, the whole line is parsed in one C-level
JSON pass and the even values are squared directly; any whitespace
deviation makes that parse fail and falls back to the token loop.
When tokens are medium length, short even values are collected and
squared in one map pass, while longer even tokens go through a
square cache, because converting a hundred-digit token again and
again is the expensive case.  Otherwise parity is read from the
last decimal digit, so odd integers -- including thousand-digit
ones -- are never converted at all, and only even tokens longer
than the cache gate are cached.  Every conversion is exact integer
arithmetic, so values beyond 64 bits and beyond float precision
stay correct, and a line with no even integers answers 0.
"""

import json
import os
import sys
from operator import mul

# Tokens longer than this are worth caching; shorter ones are not.
CACHE_GATE = 27
# Bytes sampled to choose the parsing strategy for the line.
SAMPLE_BYTES = 8192


def solve_tokens(data):
    """Exact sum via the parity-gated token loop with a square cache."""
    total = 0
    squares = {}
    squares_get = squares.get
    for token in data.split():
        # ASCII digits '0'..'9' are 48..57, so the low bit of the
        # last byte is the parity of the integer, sign included:
        # -2 ends in '2' and is even, -3 ends in '3' and is odd.
        if token[-1] & 1:
            continue
        if len(token) > CACHE_GATE:
            square = squares_get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def solve_short_long(data):
    """Exact sum collecting short evens, caching long even tokens."""
    short = []
    append = short.append
    total = 0
    squares = {}
    squares_get = squares.get
    for token in data.split():
        if token[-1] & 1:
            continue
        if len(token) > CACHE_GATE:
            square = squares_get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
        else:
            append(int(token))
    return total + sum(map(mul, short, short))


def solve(data):
    """Return the exact sum of squares of the even integers in data."""
    sample = data[:SAMPLE_BYTES].split()
    if not sample:
        return 0
    average = sum(map(len, sample)) // len(sample)
    if average <= 7:
        evens = sum(1 for token in sample if not token[-1] & 1)
        if evens * 100 >= 20 * len(sample):
            try:
                values = json.loads(b"[" + data.strip().replace(b" ", b",") + b"]")
            except Exception:
                return solve_tokens(data)
            return sum(value * value for value in values if not value & 1)
        return solve_tokens(data)
    if average <= 20:
        return solve_short_long(data)
    return solve_tokens(data)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(str(answer))
            handle.write("\n")


if __name__ == "__main__":
    sys.set_int_max_str_digits(10000)
    main()
