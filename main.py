"""Baccarat Rouge 540-inspired home recipe (original blend, public notes)."""

import os

RECIPE = """AMBER GLASS — original Baccarat Rouge 540-inspired blend, 30 ml
Need: perfumer's alcohol, 30 ml amber spray bottle, beaker, pipettes,
gloves; fragrance accords from a perfume-supply shop: saffron, jasmine,
amberwood, ambroxan, fir balsam, cedarwood, oakmoss, ethyl maltol.
Concentrate (drops): ambroxan 40, amberwood 30, saffron 14, jasmine 12,
ethyl maltol 10 (pre-dissolved 10% in alcohol), fir balsam 6, cedarwood 5,
oakmoss 3. Order: dissolve ethyl maltol first, add ambroxan and amberwood,
then fir, cedar, oakmoss, and saffron and jasmine last so the bright top
survives. Stir gently; rest 48 hours.
Dilute 6 ml concentrate + 24 ml alcohol (20% parfum). Macerate 3-4 weeks
in a dark drawer, shaking every few days: sharp and medicinal becomes
warm, sweet, airy. Wear 2 sprays max — ambroxan blooms in heat. Store cool,
dark, away from flame; patch-test first. Inspired by public notes only."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"{len(RECIPE)} characters")


if __name__ == "__main__":
    main()
