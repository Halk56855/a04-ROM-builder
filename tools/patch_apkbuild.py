#!/usr/bin/env python3
from pathlib import Path
import re
import sys


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: patch_apkbuild.py <path/to/APKBUILD>", file=sys.stderr)
        return 1

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"APKBUILD not found: {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    if "android-tools" in text:
        print("android-tools already present in APKBUILD.")
        return 0

    pattern = re.compile(r"(depends=\(\s*)([^)]*?)(\s*\))", flags=re.DOTALL)
    match = pattern.search(text)
    if match:
        updated = (
            text[: match.start()]
            + f"{match.group(1)}{match.group(2)} android-tools{match.group(3)}"
            + text[match.end() :]
        )
    else:
        updated = 'depends="android-tools"\n' + text

    path.write_text(updated, encoding="utf-8")
    print(f"Updated {path} with android-tools.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
