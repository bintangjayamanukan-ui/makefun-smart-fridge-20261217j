#!/usr/bin/env python3
"""Write one smart-fridge family group-chat message as the bounty entry."""

import os
from pathlib import Path

# Written as the fridge itself posting to the family group chat: a timestamped
# "family update" sets the scene, the 'just water' excuse is the relatable lie,
# and the leftover cake's restraining order lands the punchline fast.
ENTRY = (
    "Family update, 2:04 AM: door opened a 4th time for 'just water'—"
    "the leftover cake has filed a restraining order and I am now charging rent."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path.cwd()


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail loudly before writing anything."""
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one trimmed line")
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    # Read back so a silent short write cannot masquerade as success.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != entry:
        raise RuntimeError(f"entry.txt mismatch: wrote {entry!r}, read {written!r}")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
