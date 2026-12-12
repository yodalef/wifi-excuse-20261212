"""Emit the router's apology as a single line."""

import os
from pathlib import Path

# The blinking box gets to plead its own case here.
# Behind-the-TV placement was not the router's idea, for the record.
router_plea = (
    "I didn't drop you, I took a breath: stuffed behind the TV, "
    "blinking green for 23 devices, while the neighbour's microwave "
    "shouts over me like it pays rent."
)
ceiling = 200


def deliver() -> None:
    if not 1 <= len(router_plea) <= ceiling:
        raise ValueError(f"plea is {len(router_plea)} characters, ceiling is {ceiling}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(router_plea, encoding="utf-8")


if __name__ == "__main__":
    deliver()
