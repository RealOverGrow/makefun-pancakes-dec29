import os

ENTRY = (
    "200g flour:240g buttermilk, 2 tsp baking powder + 1/2 tsp soda, 1 egg, "
    "25g sugar, 30g melted butter, salt; rest 10 min, 180C pan, 80ml scoops, "
    "flip when bubbles stay open, lid 30s, never press."
)

def main():
    assert ENTRY.isascii()
    assert 1 <= len(ENTRY) <= 195, len(ENTRY)  # gate: at most 200 characters
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
