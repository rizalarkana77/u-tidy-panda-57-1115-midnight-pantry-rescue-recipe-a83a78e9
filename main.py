#!/usr/bin/env python3
"""Write the midnight pantry rescue recipe card to /output/entry.txt."""
import os

CARD = """MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA & EGG RICE (1 serving, 12 min)

INGREDIENTS
- 150 g leftover cooked rice (or 75 g dry + 110 ml water)
- 120 g canned chickpeas, drained, liquid saved
- 1 egg; 1 tbsp oil; 1 tsp soy sauce; 1 tsp vinegar; 1 tsp sugar
- 1/2 tsp smoked paprika; 1/4 tsp each cumin, garlic powder,
  chilli flakes and salt

METHOD
1. Pat chickpeas dry. Fry in oil, medium-high, 5 min, shaking
   twice, till edges crisp. Add spices + salt for last 30 sec.
2. Push aside; add rice + 2 tbsp chickpea liquid. Press flat,
   leave 2 min for a crust, then toss 1 min.
3. Stir in soy, vinegar, sugar. Taste: it should be salty-tangy.
4. Fry egg in same pan 2 min, white set, yolk runny. Lay on top;
   the yolk is your sauce.

PRO TIP: Dry chickpeas and an undisturbed rice crust are the
whole trick — wet chickpeas steam, early stirring kills crunch.
Swap chickpeas for 120 g canned beans or frozen peas if needed.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)

if __name__ == "__main__":
    main()
