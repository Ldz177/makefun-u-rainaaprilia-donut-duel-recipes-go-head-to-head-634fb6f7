"""Donut Duel entry: writes the final recipe text to entry.txt.

Deterministic: no randomness, no network, no model calls, no input.
Output path: $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt.
The entry text is 857 characters (863 bytes UTF-8), inside the 1-1000 gate,
and was picked from 20 candidate recipes by pairwise scoring (see
candidates.md): brown butter in both dough and glaze, real vanilla pod,
exact amounts, timed steps, 175°C fry with a pale-ring cue.
"""

import os

ENTRY = (
    "Brown-Butter Vanilla Bean Donuts (makes 12). "
    "Dough: 320g bread flour, 7g instant yeast, 50g sugar, 6g salt, "
    "120ml whole milk (40°C), 1 large egg, 40g brown butter (melted, cooled), "
    "1 tsp vanilla extract. "
    "Glaze: 120g icing sugar, 30g brown butter, 2 tbsp milk, "
    "seeds of 1 vanilla pod, pinch of salt. "
    "Warm the milk, stir in the yeast and 1 tsp sugar, rest 5 min until foamy. "
    "Mix flour, sugar and salt; add the milk, egg, vanilla and brown butter. "
    "Knead 8 min until smooth and elastic. "
    "Cover and rise 60–75 min until doubled. "
    "Roll 1.2cm thick, cut 8cm rings with 3cm holes. "
    "Rest 30 min until puffy. "
    "Fry 3 at a time in 1L oil at 175°C, 60 sec per side, "
    "until golden with a pale ring. "
    "Drain 2 min on a rack. "
    "Whisk the glaze smooth; dip the tops while warm, set 10 min. "
    "Crisp outside, pillowy inside, nutty vanilla in every bite — "
    "the classic ring, done properly."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
