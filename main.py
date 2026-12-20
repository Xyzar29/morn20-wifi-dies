import os

LINE = (
    "If the Wi-Fi dies, my backup plan is chucking paper-plane complaints "
    "at the window, addressed to the moon: the only glowing circle still "
    "showing up for work, unlike the router."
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
