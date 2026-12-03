import os

# Resep terpilih: satu wajan, hangat dan gurih, dengan langkah jelas — jumlah dan waktu yang tepat.
ENTRY = """One-Pan Cheesy Egg Toast — The 8-Minute Dorm Hero

Serves 1 • 10 minutes • ~29 g protein

Ingredients:
- 2 large eggs
- 2 slices bread
- 30 g grated cheddar
- 100 g frozen spinach
- 1 tsp butter or oil
- Salt, pepper, chilli flakes

Steps:
1. Heat butter in a pan on medium heat; add spinach and cook 2 minutes until soft.
2. Push spinach aside, crack in both eggs, season with salt and pepper.
3. Lay bread on top of the eggs, press down, cook 2 minutes.
4. Flip the whole stack, sprinkle cheddar over the spinach, fold bread over.
5. Cook 1 more minute until cheese melts and yolks are just set. Eat hot."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
