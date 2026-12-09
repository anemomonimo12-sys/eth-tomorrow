"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one fixed, sharp ETH price call for the next trading day
(Dec 10, 2026) to /output/entry.txt.

Deterministic, stdlib only, no network access. The call text is fixed
at authoring time from ETH price facts verified Dec 9, 2026 ~19:40 UTC:
ETH trading around $1,465-$1,530, up roughly 2-7% on the day, after
bouncing off a $1,402-$1,404 low (day range about $1,402-$1,542;
previous close ~$1,435).

The call is assembled from clearly-named parts -- direction, catalyst
and invalidation level -- so each requirement of the competition (one
direction, one checkable catalyst, one exact invalidation price) is
visible in the code, and the assembled text is asserted against the
competition gate (1-240 UTF-8 characters, not only white space) before
it is written.
"""

import os

# --- Call parts ---------------------------------------------------------
# Direction: one committed move for the next trading day.
DIRECTION = "ETH pushes higher Dec 10"

# Catalyst: the single checkable driver behind the move.
CATALYST = (
    "today's sharp rebound off the $1,402 low "
    "on heavy spot buying keeps momentum going"
)

# Invalidation level: the exact price that proves the call wrong.
INVALIDATION_LEVEL = "$1,402"
INVALIDATION = f"Wrong if ETH trades below {INVALIDATION_LEVEL}."

# The gate from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 240 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 240


def build_call() -> str:
    """Join the call parts into the final one-to-two sentence text."""
    return f"{DIRECTION} as {CATALYST}. {INVALIDATION}"


def main() -> None:
    call = build_call()
    # Enforce the competition gate before writing anything.
    assert call.strip(), "call text must not be blank"
    assert MIN_CHARS <= len(call) <= MAX_CHARS, (
        f"call text must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(call)}"
    )
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(call)


if __name__ == "__main__":
    main()
