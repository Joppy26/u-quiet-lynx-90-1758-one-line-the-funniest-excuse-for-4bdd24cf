# SPDX-License-Identifier: MIT
import os

ENTRY = "Sorry I'm late; I got stuck behind a goose in the parking lot and it walked like it owned the company."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
