#!/usr/bin/env python3
"""Round 2 entry: Apakah semua air sama? (u-coral-stork-91)

Menulis satu baris jawaban ke entry.txt di direktori output.
Deterministik: setiap run menghasilkan byte yang sama persis.
"""

import os

ENTRY = "Tidak. Air matamu asin, air hujan tawar. Tubuhmu sendiri saja tidak konsisten, jadi mana mungkin semua air sama?"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
