import os

_DIGITS_AND_NL = b"0123456789\n"
_LETTERS_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
_MUL = str.__mul__
_JOIN = "".join


def _read_all(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        chunks = []
        while True:
            chunk = os.read(fd, 1 << 20)
            if not chunk:
                break
            chunks.append(chunk)
        if len(chunks) == 1:
            return chunks[0]
        return b"".join(chunks)
    finally:
        os.close(fd)


def _write_all(fd, data):
    view = memoryview(data)
    written = 0
    total = len(data)
    while written < total:
        n = os.write(fd, view[written:])
        written += n


def main():
    name = next(f for f in os.listdir("/input") if f.endswith(".in"))
    data = _read_all("/input/" + name)
    letters = data.translate(None, _DIGITS_AND_NL).decode("ascii")
    counts = data.translate(_LETTERS_TO_SPACE).split()
    out = _JOIN(map(_MUL, letters, map(int, counts))).encode("ascii")

    out_path = "/output/" + name[:-3] + ".out"
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        _write_all(fd, out)
        os.write(fd, b"\n")
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
