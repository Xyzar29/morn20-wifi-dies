import os

LINE = (
    "My backup plan is to write stern complaint letters to the moon, "
    "the only glowing circle still showing up for work, then deliver "
    "them by throwing paper planes at the window."
)


def main():
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
