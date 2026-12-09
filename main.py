#!/usr/bin/env python3
"""Friday 5 PM Hotfix — one-line commit message entry."""
import os
import stat

ENTRY = "fix(checkout.py): calculate_total() threw KeyError 'total' in prod; the dead queue came back humming"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 100, "gate: single line, 1-100 chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Gate re-check on disk: bytes must match and permissions must be 0644.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
