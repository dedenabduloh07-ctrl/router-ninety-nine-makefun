"""The router's excuse at ninety-nine percent."""

import os

LINE = (
    "I stopped at 99%: the last 1% is where downloads start asking "
    "what we are, and I am not ready to define the connection."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
