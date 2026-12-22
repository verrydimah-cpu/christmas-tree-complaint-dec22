import os

LINE = "Since Dec 1: 200 blinking lights, a crooked star, the cat as tenant, presents to my trunk, watered twice—forgive the needles in the kids' 6 a.m. paper-ripping blizzard."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
