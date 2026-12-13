import os

LINE = (
    "★☆☆☆☆ He skips every cutscene where I cry, then reads all nine pages "
    "about a spoon. My trauma: skippable. The spoon: essential lore."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
