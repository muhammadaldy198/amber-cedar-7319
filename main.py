"""Sum the squares of the even integers in the single input line.

The grader hands this program one input file and expects one output
file with the same stem.  Parity is read from the last decimal digit,
so odd integers -- including thousand-digit ones -- are never turned
into Python integers at all.  Even integers are converted exactly
with int() and squared with exact integer arithmetic, which keeps
values far beyond 64 bits and beyond float precision correct.
Repeated even values reuse their cached square, so a line built from
a few distinct values stays fast however often they recur.
"""

import os
import sys


def solve(data):
    """Return the exact sum of squares of the even integers in data."""
    total = 0
    squares = {}
    for token in data.split():
        # ASCII digits '0'..'9' are 48..57, so the low bit of the last
        # byte is exactly the parity of the integer it ends.  This
        # holds for negative integers too: -2 ends in '2', -3 in '3'.
        if not token[-1] & 1:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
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
