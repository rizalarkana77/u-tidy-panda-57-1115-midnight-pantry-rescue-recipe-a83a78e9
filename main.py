#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

Prints one original rescue recipe card built entirely from shelf-stable
pantry staples: ingredients with exact ratios, a step-by-step method,
and one pro tip. No dependencies; just run it.

Usage:
    python3 main.py
"""

CARD = """\
========================================
 MIDNIGHT PANTRY RESCUE: CHICKPEA PAN
 One pan - 15 min - serves 1
========================================
PANTRY RAID (exact ratios)
 240 g canned chickpeas : 2 tbsp oil
 1 tsp paprika : 1/2 tsp garlic powder
 1/2 tsp cumin : 1/4 tsp chili flakes
 3/4 tsp salt : 1 tsp lemon or vinegar
 60 g couscous : 90 ml boiling water
 1 tbsp tahini : 2 tbsp warm water

METHOD
 1. Drain chickpeas; pat dry.
 2. Heat oil, medium-high, 2 min.
 3. One layer; fry untouched 4 min
    until crisp and golden below.
 4. Shake, fry 3 min more. Off heat,
    toss with spices + salt, 30 sec.
 5. Water over couscous, cover 5 min,
    fluff with a fork.
 6. Whisk tahini, water, lemon, pinch
    of salt into a pourable sauce.
 7. On couscous; drizzle, add zest.

PRO TIP
 Dry chickpeas + hot uncrowded pan:
 surface water steams, dry skins fry.
 Season off-heat; paprika scorches.
========================================"""


def main():
    print(CARD)


if __name__ == "__main__":
    main()
