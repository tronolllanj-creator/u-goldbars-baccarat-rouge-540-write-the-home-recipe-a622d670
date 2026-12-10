# Baccarat Rouge 540 inspired accord recipe generator
import os

recipe_text = """BR540 ACCORD (30ml, 20% EDP)
MATERIALS:
- Saffron tinct (10%): 0.5g
- Jasmine grandiflorum absolute: 0.2g
- Ambroxan (Amberwood): 1.8g
- Ambergris accord: 0.6g
- Fir balsam absolute: 0.4g
- Cedarwood virginian: 0.5g
- Perfumer's Alcohol (Ethanol 95%): 21.0g
- Distilled Water: 5.0g

PROCESS:
1. Pipette Ambroxan, ambergris, fir, cedar, and jasmine into a glass beaker.
2. Add saffron tincture. Swirl gently until fully dissolved.
3. Pour in perfumer's alcohol and distilled water, then blend on medium speed until the liquid becomes fully homogenous and clear. Stir for 2 mins.
4. Seal the bottle tightly and macerate in a cool, dark place for 21 days, swirling gently once a week. Chill thoroughly and filter if needed.

SAFETY:
- Wear gloves. Do a 24-hr patch test before wearing.
- High ethanol content: Keep away from open flames and heat. Mix in a well-ventilated room.
- Store away from direct sunlight."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe_text)

if __name__ == "__main__":
    main()
