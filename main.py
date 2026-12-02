import os

ENTRY_TEXT = "Buffalo chicken, but make it a kilo: mix 240g strong bread flour, 130g Greek yogurt, 50g water, 5g yeast, 5g salt and 10g olive oil; rest 20 minutes, then stretch on an oiled tray. Blend 120g cottage cheese with 30g buffalo hot sauce, spread it edge to edge, and scatter 180g mozzarella, 200g shredded cooked chicken breast, 20g Parmesan and 10g spring onion. Bake at your oven's hottest for 12 minutes until the rim chars and the cheese bubbles. Exactly 1,000g and about 170g protein: spicy, creamy, and gone in minutes."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
