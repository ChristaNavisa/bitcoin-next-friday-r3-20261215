import os

ENTRY = (
    "Bitcoin $50,890 next Friday: miner selling has dried up after the "
    "difficulty drop, removing the steadiest daily supply."
)


def main():
    assert 1 <= len(ENTRY) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
