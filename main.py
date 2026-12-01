import os

PITCH = (
    "Meet the Kilo Slice: a 1 kg pizza with about 190 g protein that tastes like Friday night. "
    "Mix 280 g strong flour, 25 g vital wheat gluten, 90 g Greek yogurt, yeast and warm water for a 400 g dough (64 g protein), rest 30 minutes, then stretch thin. "
    "Add 120 g garlicky tomato passata, then scatter 200 g mozzarella, 50 g parmesan (66 g), 150 g paprika chicken and 80 g turkey pepperoni (64 g). "
    "12 minutes at 250C gives a blistered rim, bubbling cheese and crisp pepperoni cups. "
    "Eight slices, about 24 g protein each. Supermarket ingredients, one bowl, a home oven. Bake it tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
