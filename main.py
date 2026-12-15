#!/usr/bin/env python3
"""Kitchen perfumery inspired-by recipe"""
import os
from pathlib import Path

entry_text = """Sweet Iris Hour - an inspired-by kitchen perfume (original blend, public notes only)

Ingredients (grams):
- Perfumer's alcohol (or high-proof vodka): 42 g
- Distilled water: 6 g
- Blackcurrant bud absolute, 10% dilution: 0.6 g
- Pear accord / pear ester blend: 0.8 g
- Iris butter (orris), 10% dilution: 1.2 g
- Jasmine absolute, 10% dilution: 0.9 g
- Orange blossom absolute, 10% dilution: 0.7 g
- Praline accord (ethyl maltol 10% in alcohol): 1.0 g
- Vanilla extract, alcohol-based: 1.5 g
- Patchouli oil: 0.4 g
- Tonka bean absolute, 10% dilution: 0.6 g

Steps:
1. Weigh the alcohol into a clean glass bottle on a kitchen scale.
2. Add the base first: patchouli, tonka, vanilla, praline. Swirl 30 seconds.
3. Add the heart: iris, jasmine, orange blossom. Swirl again.
4. Add the top: blackcurrant and pear last, so they stay bright.
5. Add the distilled water, cap tightly, shake gently for one minute.
6. Macerate in a dark cupboard for 14 days, shaking once a day.
7. Rest 2 more days untouched, then decant into a spray bottle,
   leaving any sediment behind.

Safety: patch-test one spray on your inner wrist and wait 24 hours
before wearing; stop if it itches or reddens, and keep away from eyes
and broken skin.
"""
assert 'grams' in entry_text, 'must mention grams'
assert 'Macerate' in entry_text, 'must mention Macerate'
assert 'patch-test' in entry_text, 'must mention patch-test'
assert 'blackcurrant' in entry_text, 'must mention blackcurrant'
assert 'iris' in entry_text, 'must mention iris'
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(entry_text, encoding="utf-8")
print(entry_text.splitlines()[0])
# Revised: checked output shape before entry.
