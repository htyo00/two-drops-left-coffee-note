import os

NOTE = (
    "So thoughtful to leave two drops: one to prove coffee existed here, "
    "one to share with the ants. A fresh pot next time would be lovely. :)"
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
