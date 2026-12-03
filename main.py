#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to MAKEFUN_OUTPUT_DIR (stdlib only)."""
import os, shutil, sys

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or (sys.argv[1] if len(sys.argv) > 1 else ".")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(src, os.path.join(out, "entry.png"))

if __name__ == "__main__":
    main()
