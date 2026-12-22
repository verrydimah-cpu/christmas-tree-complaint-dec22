import os

LINE = "I've held your crooked star since Dec 1, gone unwatered, and hosted the cat nightly—so forgive me if 6 a.m. paper-ripping isn't the magic you promised."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
