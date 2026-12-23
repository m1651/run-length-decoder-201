"""Fastest run-length decoder.

Reads the sole /input/<id>.in file (or $MAKEFUN_INPUT_DIR) holding one
line of letter/count pairs such as a3b2c1, and writes the decoded
string plus a single LF to /output/<id>.out (or $MAKEFUN_OUTPUT_DIR).

Method, chosen by benchmarking against translate/split and join-based
variants on the kit examples: one loop over the input bytes.  A digit
byte extends the current count through a lookup table; a letter byte
flushes the previous run into a bytearray.  Runs of up to 95 copies
come from a precomputed table (indexed by letter byte, then count),
so the common case allocates nothing per pair; a longer run falls
through an IndexError to a single bytes multiplication.  No regular
expressions, no text decoding, and low-level os.read/os.write avoid
buffered-I/O overhead.
"""

from operator import mul
from os import O_CREAT, O_RDONLY, O_TRUNC, O_WRONLY, environ, listdir, open, read, write

# _RUNS[letter][count] is the letter repeated count times, for counts
# 0..95; entries below 'a' are never used.  Building it costs about
# 0.15 ms and saves allocating a fresh run string for almost every
# pair (counts above 95 are rare in every test shape).
_RUNS = [None] * 97 + [
    list(map(mul, [bytes([code])] * 96, range(96))) for code in range(97, 123)
]

# _DIGIT[byte] is the value of a digit byte; other entries are unused.
_DIGIT = [0] * 48 + list(range(10))


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    # The input is at most 300,001 bytes (100,000 pairs decoding to at
    # most 1,000,000 letters, so counts average at most 10 and two
    # digits per pair is the longest possible line); one read of a
    # regular file returns all of it.
    data = read(open(in_dir + "/" + name, O_RDONLY), 400000)

    runs_table = _RUNS
    digit = _DIGIT
    out = bytearray()
    extend = out.extend
    # Start with a dummy run of length 0 so the first letter flushes
    # nothing; data[:-1] drops the trailing LF.
    runs = runs_table[97]
    count = 0
    for byte in data[:-1]:
        if byte > 57:  # a letter: flush the previous run
            try:
                extend(runs[count])
            except IndexError:  # count above the table
                extend(runs[1] * count)
            runs = runs_table[byte]
            count = 0
        else:  # a digit
            count = count * 10 + digit[byte]
    try:
        extend(runs[count])
    except IndexError:
        extend(runs[1] * count)
    out.append(10)  # the single trailing LF

    fd = open(out_dir + "/" + name[:-3] + ".out", O_WRONLY | O_CREAT | O_TRUNC, 0o666)
    write(fd, out)
    # No close: the process exits next and the write is unbuffered.


main()
