import os

TEXT = """Good Girl, Inspired (10g concentrate)
Weigh on a 0.01g scale into clean glass: vanilla 2.0g, tuberose 2.0g, jasmine sambac 1.6g, tonka bean 1.4g, coffee 1.2g, almond 1.0g, cacao 0.8g. Use skin-safe cosmetic fragrance oils/absolutes, never food flavourings.
1. Add vanilla, tonka bean and cacao first; stir with a clean glass rod until even. Add tuberose and jasmine sambac, then almond and coffee. Stir 2 minutes; no heating.
2. Cap tightly. Macerate 7 days in a dark, cool cupboard, shaking gently once daily.
3. Add 40.0g perfumer's alcohol, shake, then cure 14 more days dark and cool (3 weeks total). Shake every few days; coffee softens into floral heart and sweet base.
4. Pour through a clean coffee filter into a labelled spray bottle; rest 48 hours.
Safety: patch test one drop inside elbow, wait 24 hours; do not use if itching, redness or burning occurs. Avoid eyes, broken/irritated skin and ingestion. Alcohol is flammable: keep from flames, heat and children."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
