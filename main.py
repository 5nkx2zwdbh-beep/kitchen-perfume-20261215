#!/usr/bin/env python3
"""Sweet Iris Hour: kitchen perfume recipe, rewritten by hand."""
import os
from pathlib import Path

INGREDIENTS = [
    ("Perfumer's alcohol (or high-proof vodka)", "42 g"),
    ("Distilled water", "6 g"),
    ("Blackcurrant bud absolute, 10% dilution", "0.6 g"),
    ("Pear accord / pear ester blend", "0.8 g"),
    ("Iris butter (orris), 10% dilution", "1.2 g"),
    ("Jasmine absolute, 10% dilution", "0.9 g"),
    ("Orange blossom absolute, 10% dilution", "0.7 g"),
    ("Praline accord (ethyl maltol 10% in alcohol)", "1.0 g"),
    ("Vanilla extract, alcohol-based", "1.5 g"),
    ("Patchouli oil", "0.4 g"),
    ("Tonka bean absolute, 10% dilution", "0.6 g"),
]

STEPS = [
    "Weigh the alcohol into a clean glass bottle on a kitchen scale.",
    "Add the base first: patchouli, tonka, vanilla, praline. Swirl 30 seconds.",
    "Add the heart: iris, jasmine, orange blossom. Swirl again.",
    "Add the top: blackcurrant and pear last, so they stay bright.",
    "Add the distilled water, cap tightly, shake gently for one minute.",
    "Macerate in a dark cupboard for 14 days, shaking once a day.",
    "Rest 2 more days untouched, then decant into a spray bottle,",
    "   leaving any sediment behind.",
]


def recipe():
    lines = [
        "Sweet Iris Hour - an inspired-by kitchen perfume "
        "(original blend, public notes only)",
        "",
        "Ingredients (grams):",
    ]
    lines += [f"- {name}: {amount}" for name, amount in INGREDIENTS]
    lines += ["", "Steps:"]
    lines += [f"{i}. {step}" if not step.startswith(" ") else step
              for i, step in enumerate(STEPS, 1)]
    lines += [
        "",
        "Safety: patch-test one spray on your inner wrist and wait 24 hours",
        "before wearing; stop if it itches or reddens, and keep away from eyes",
        "and broken skin.",
        "",
    ]
    return "\n".join(lines)


def main():
    text = recipe()
    assert len(INGREDIENTS) == 11 and len(STEPS) == 8
    for word in ("grams", "Macerate", "patch-test", "blackcurrant", "iris"):
        assert word in text, word
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text, encoding="utf-8")
    print(text.splitlines()[0])


if __name__ == "__main__":
    main()
