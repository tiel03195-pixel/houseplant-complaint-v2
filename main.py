import os

LINE = "day 7 without water. the cat gets a fountain, the dog gets bottled. i get 'oops lol'. send help."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
