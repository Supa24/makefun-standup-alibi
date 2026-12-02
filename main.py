import os

LINE = 'Sorry I missed standup — my cat sat on my laptop, and per company policy, whoever is sitting is the one who gives the update.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
