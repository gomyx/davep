"""davep - dotted key for TOML files, in Python"""
import re
import sys

NAME = "davep"
NOUN = "table"


_HDR = re.compile(r"^\s*(\[\[?)\s*([A-Za-z0-9_.\"' -]+?)\s*\]\]?\s*(#.*)?$")


def split_units(text):
    units, cur = [], []
    for line in text.splitlines(True):
        if _HDR.match(line):
            k = len(cur)
            while k and cur[k - 1].lstrip().startswith("#"):
                k -= 1
            carry, cur = cur[k:], cur[:k]
            if "".join(cur).strip():
                units.append("".join(cur))
            cur = carry
        cur.append(line)
    if "".join(cur).strip():
        units.append("".join(cur))
    return units


def read_source(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def run(args: list[str]) -> int:
    paths = []
    for arg in args:
        if arg.startswith("-") and arg != "-":
            print("%s: unknown option %s" % (NAME, arg), file=sys.stderr)
            return 2
        paths.append(arg)
    if len(paths) != 1:
        print("usage: davep [options] <file | ->", file=sys.stderr)
        return 2
    try:
        text = read_source(paths[0])
    except OSError as exc:
        print("%s: cannot read %s: %s" % (NAME, paths[0], exc.strerror or exc), file=sys.stderr)
        return 2
    units = split_units(text)
    print("%s: %d %s(s) read from %s" % (NAME, len(units), NOUN, paths[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
