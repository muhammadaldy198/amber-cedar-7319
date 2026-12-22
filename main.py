"""Sum the squares of the even integers in the single input line.

Parity is read from the last decimal digit, so odd integers --
including thousand-digit ones -- are never converted at all.
Short and medium even tokens are converted and squared directly:
up to about twenty-seven digits a dictionary lookup costs more
than the conversion it would save.  Longer even tokens go through a
square cache, because converting a hundred-digit token again and
again is the expensive case, and a line built from a few distinct
huge values then stays fast however often they recur.  Every
conversion is exact integer arithmetic, so values beyond 64 bits
and beyond float precision stay correct.
"""

import os
import sys

# Tokens longer than this are worth caching; shorter ones are not.
CACHE_GATE = 27


def solve(data):
    """Return the exact sum of squares of the even integers in data."""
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
