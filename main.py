import os

LINE = "Family update, 2:07 a.m.: Bimo's 4th visit — he ate Rani's labelled pudding and blamed the cat, so I dimmed my light to keep his shame private."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
