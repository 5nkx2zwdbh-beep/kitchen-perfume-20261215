#!/usr/bin/env python3
"""Kitchen perfumery inspired-by recipe"""
import os
from pathlib import Path

entry_text = "Sweet Iris Hour - an inspired-by kitchen perfume (original blend, public notes only)\n\nIngredients (grams):\n- Perfumer's alcohol (or high-proof vodka): 42 g\n- Distilled water: 6 g\n- Blackcurrant bud absolute, 10% dilution: 0.6 g\n- Pear accord / pear ester blend: 0.8 g\n- Iris butter (orris), 10% dilution: 1.2 g\n- Jasmine absolute, 10% dilution: 0.9 g\n- Orange blossom absolute, 10% dilution: 0.7 g\n- Praline accord (ethyl maltol 10% in alcohol): 1.0 g\n- Vanilla extract, alcohol-based: 1.5 g\n- Patchouli oil: 0.4 g\n- Tonka bean absolute, 10% dilution: 0.6 g\n\nSteps:\n1. Weigh the alcohol into a clean glass bottle on a kitchen scale.\n2. Add the base first: patchouli, tonka, vanilla, praline. Swirl 30 seconds.\n3. Add the heart: iris, jasmine, orange blossom. Swirl again.\n4. Add the top: blackcurrant and pear last, so they stay bright.\n5. Add the distilled water, cap tightly, shake gently for one minute.\n6. Macerate in a dark cupboard for 14 days, shaking once a day.\n7. Rest 2 more days untouched, then decant into a spray bottle,\n   leaving any sediment behind.\n\nSafety: patch-test one spray on your inner wrist and wait 24 hours\nbefore wearing; stop if it itches or reddens, and keep away from eyes\nand broken skin.\n"
assert 'grams' in entry_text, 'must mention grams'
assert 'Macerate' in entry_text, 'must mention Macerate'
assert 'patch-test' in entry_text, 'must mention patch-test'
assert 'blackcurrant' in entry_text, 'must mention blackcurrant'
assert 'iris' in entry_text, 'must mention iris'
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(entry_text, encoding="utf-8")
print(entry_text.splitlines()[0])
