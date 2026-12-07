"""One Line, No Mercy: Roast Your Codebase — make.fun bounty entry.

Writes one original one-line roast of a real codebase to entry.txt inside
MAKEFUN_OUTPUT_DIR (fallback /output). Python stdlib only: no network,
no clock, no local imports. Deterministic and byte-identical on every run.

The roast targets a genuine wart in our own make.fun entry repo
u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4 (main.py,
lines 158-160): a bare ``except Exception:`` that swallows every error
and returns an empty ranking, so a crash looks exactly like a clean run.
The roast lands because the failure is silent by design: nothing logs,
nothing alerts, the ranking just comes back empty and looks intentional.
"""

import os

ENTRY = (
    # Setup: the literal error-handling code. Turn: every crash "ships"
    # as a confident empty ranking, so the failure is invisible by design.
    "Our ranker's only error handling is except Exception: return [], "
    "so every crash ships as a confident empty ranking and nobody ever notices."
)


def validate(line):
    """Gate-check the entry line before anything is written."""
    if not isinstance(line, str) or not line:
        raise ValueError("entry must be a non-empty string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    if line.strip() != line:
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")


def write_entry(line, out_dir):
    """Write the line with no trailing newline, then verify the bytes."""
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("entry.txt does not match the entry line")
    return path


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
