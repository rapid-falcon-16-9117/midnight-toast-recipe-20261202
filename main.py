"""Midnight Soy-Honey Butter Toast.

Writes the final recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Python 3.13, standard library only.
"""

import os

RECIPE = """Midnight Soy-Honey Butter Toast

Toast 1 thick slice of white bread until deep golden and crisp at the edges. Melt 1 tbsp salted butter for 20 seconds, then stir in 1 tsp soy sauce and 1 tsp runny honey until glossy. Spoon it all over the hot toast so it sinks into the crumb and the edges turn sticky-sweet. Finish with 1 pinch of chilli flakes. No pan, no fuss, two minutes flat - salty, buttery, faintly smoky, and gone in four bites."""


def main() -> None:
    # Gate self-check: entry must be UTF-8 text of 1 to 600 characters,
    # not only white space. Fail loudly rather than write an invalid entry.
    if not (1 <= len(RECIPE) <= 600):
        raise SystemExit(
            f"recipe is {len(RECIPE)} chars, must be 1-600"
        )
    if not RECIPE.strip():
        raise SystemExit("recipe is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
