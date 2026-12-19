import os

LINE = "Family, 2 AM, fourth opening: Bimo ate Rani's labelled pudding and blamed the cat, asleep beside me all night — photo attached; I never blink, Bimo."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
