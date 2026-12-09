#!/usr/bin/env python3
"""Write the entry plan to /output/entry.txt (falling back to ./entry.txt)."""

import os

# Named sections keep each part of the plan editable on its own; the
# assembler below joins them into the final entry text.
SECTIONS = {
    "offer": (
        "Sell one thing: a 24-hour 'Google profile fix' for local firms "
        "(plumbers, cleaners, salons) at $250."
    ),
    "day_1": (
        "Day 1: Agent audits 60 nearby businesses rated <4.2 stars or with "
        "stale hours/photos, and builds a free 1-page sample for the worst "
        "20: corrected hours/services, business description, 10 review "
        "replies, 3 posts."
    ),
    "day_2_3": (
        "Day 2-3: Walk in/call 30 a day, show their sample: 'Your rival has "
        "300 reviews; yours says closed Sundays. I fix it tomorrow.' Take "
        "50% ($125) by card/PayPal link before starting, 50% on a delivery "
        "screenshot."
    ),
    "day_4_6": (
        "Day 4-6: Agent writes everything; you paste it in using owner "
        "access, ~45 min/client. No fake reviews, ever. Close just 4 of "
        "60 (7%) = $1,000."
    ),
    "day_7": "Day 7: Deliver the last, collect balances, ask each client for 2 referrals.",
    "cost": (
        "Cost: $0 to start (free agent tier, phone, shoe leather); ~$15 in "
        "payment fees. No ads, no inventory, and deposits land the same day."
    ),
}

# Order the day-by-day steps appear in, after the opening offer.
STEP_ORDER = ("day_1", "day_2_3", "day_4_6", "day_7", "cost")


def assemble_plan(sections: dict[str, str] = SECTIONS) -> str:
    """Join the named sections into the entry text, enforcing the limit."""
    steps = "\n".join(sections[name] for name in STEP_ORDER)
    plan = f"{sections['offer']}\n\n{steps}\n"
    if len(plan) > 900:
        raise ValueError(f"plan is {len(plan)} characters; limit is 900")
    return plan


PLAN = assemble_plan()


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(PLAN)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(PLAN)
    print(f"Wrote {len(PLAN)} characters to {path}")


if __name__ == "__main__":
    main()
