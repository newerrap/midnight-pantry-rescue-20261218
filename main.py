#!/usr/bin/env python3
"""Write one midnight pantry rescue recipe card to entry.txt."""

import os
from pathlib import Path

CARD = """MIDNIGHT CHILLI-PEANUT NOODLES WITH A JAMMY EGG (serves 1, 12 min)

INGREDIENTS
- 1 egg
- 90 g dried noodles (1 nest)
- 1 1/2 tbsp peanut butter
- 1 tbsp soy sauce
- 1 tsp black vinegar (or rice vinegar)
- 1 tsp honey or sugar
- 1/2 tsp sesame oil
- 1 garlic clove, grated
- 1 tsp chilli flakes
- 1 tbsp neutral oil
- 1 tbsp roasted peanuts, crushed

METHOD
1. Boil water; cook egg 6 1/2 min, then chill in cold water.
2. Cook noodles in the same water 3 min. Save 3 tbsp starchy water; drain.
3. Whisk peanut butter, soy, vinegar, honey, sesame oil and 2 tbsp noodle water until glossy.
4. Heat oil over medium-low; add garlic and chilli, sizzle 45 sec until golden.
5. Toss noodles with sauce and half the chilli oil. Top with halved egg, peanuts, remaining oil.

PRO TIP
Start garlic and chilli in cold oil so they crisp evenly before they can burn. Whisk starchy noodle water into the peanut butter first—it keeps the sauce silky, not grainy."""


def main() -> None:
    assert 600 <= len(CARD) <= 950, f"card length {len(CARD)} outside 600-950"

    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CARD + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
