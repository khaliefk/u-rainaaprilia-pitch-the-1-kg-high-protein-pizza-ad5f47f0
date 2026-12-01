import os

PITCH = (
    "Meet the Kilo Slice: 1 kg pizza, 192 g protein, still tastes like Friday night. "
    "Mix 190 g strong flour, 40 g vital wheat gluten, 90 g 0% Greek yogurt, 71 g warm water, 5 g yeast, 4 g salt in one bowl, knead briefly, rest 30 minutes: 400 g dough (64 g protein). "
    "Stretch thin, spread 120 g garlicky passata (2 g), add 200 g low-moisture mozzarella, 50 g parmesan (62 g), 160 g cooked paprika chicken breast and 70 g turkey pepperoni (64 g). "
    "Bake 12 minutes at 250C: blistered rim, bubbling cheese, crisp pepperoni cups. "
    "Eight 24 g-protein slices. Supermarket ingredients, home oven. Bake it tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
