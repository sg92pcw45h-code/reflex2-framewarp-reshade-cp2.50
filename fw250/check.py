"""Read a local ReShade log. Never upload data or print unfiltered lines."""
import argparse
import hashlib
from pathlib import Path
import re

GAME = "d36e74c47592e9c656ae250078cb40b2be63c782af5bfbeff2280d43e653fab4"
ADDON = "ea8177607a2739780dfd8255d8084b64e0cd764c74b7acecfa31c274f533e368"
HOOKS = {"camera": "D2A1EC", "look": "648844", "planes": "4240DC"}


def inspect(lines):
    found = set()
    fallback = warped = False
    for line in lines:
        if "[Frame Warp]" not in line:
            continue
        if "now passes through the add-on" in line:
            for label, offset in HOOKS.items():
                if "+0x" + offset + ")" in line:
                    found.add(label)
        fallback |= "camera tracking unavailable" in line
        warped |= bool(re.search(r"\bwarped [1-9]\d*\b", line))
    return found, fallback, warped


def matches(path, expected):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest() == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="Fresh single-session ReShade.log")
    parser.add_argument("--exe", type=Path)
    parser.add_argument("--addon", type=Path)
    args = parser.parse_args()
    passed = True
    for label, path, expected in (("Game", args.exe, GAME), ("Add-on", args.addon, ADDON)):
        if path:
            ok = matches(path, expected)
            print(label, "matches" if ok else "UNKNOWN BUILD")
            passed &= ok
    with args.log.open(encoding="utf-8-sig", errors="replace") as f:
        found, fallback, warped = inspect(f)
    for label in HOOKS:
        print(label, "found" if label in found else "missing")
    print("First-person fallback observed", fallback)
    print("Nonzero warped frames observed", warped)
    return 0 if passed and len(found) == len(HOOKS) and warped else 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as err:
        raise SystemExit(err.strerror)
