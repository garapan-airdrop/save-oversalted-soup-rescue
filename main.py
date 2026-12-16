#!/usr/bin/env python3
"""Print the oversalted-soup rescue plan into the output folder."""

import os
from pathlib import Path

PLAN_LINES = [
    "1. Ladle out one-third of the broth into a jug; keep it for tomorrow's grains, don't bin it.",
    "2. Top the pot back up with unsalted water or stock, plus 2 finely diced potatoes and 1 grated carrot.",
    "3. Simmer 12 minutes, until the potato is tender; taste.",
    "4. Still sharp? Add another 250 ml water and simmer 3 minutes.",
    "5. Off the heat, stir in 1 tablespoon lemon juice or vinegar and 2 tablespoons olive oil or butter; rest 2 minutes.",
    "Why it works: dilution actually lowers the salt concentration; fresh vegetables restore body, while acid and fat soften saltiness on the tongue.",
]


def run() -> None:
    plan = "\n".join(PLAN_LINES)
    # Bounty gate: at most 120 words / 780 characters.
    assert len(plan.split()) <= 120, "rescue plan over the 120-word gate"
    assert len(plan) <= 780, "rescue plan over the 780-char gate"
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(plan + "\n", encoding="utf-8")
    print(plan)


if __name__ == "__main__":
    run()
