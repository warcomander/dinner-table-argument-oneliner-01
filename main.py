"""The Dinner Table Argument Line — one sharp, funny sentence arguing an
unpopular food opinion, the kind a guest blurts out mid-meal."""

import os

LINE = "The best part of the pizza is the crust, and anyone who leaves it on the plate should pay extra for the toppings they actually ate."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
