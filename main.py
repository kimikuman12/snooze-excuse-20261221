import os

LINE = "Please, five more minutes — I was just promoted to CEO in my dream, and I can't leave before the board meeting I scheduled to fire you."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
