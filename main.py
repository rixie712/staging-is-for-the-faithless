import os

# A confession, a regex, and a Friday afternoon.
LINE = (
    "Staging is for the faithless; my thirty-line regex was "
    "divinely inspired, so main received it directly."
)


def entry_line():
    """Return the confession, regex and all."""
    return LINE


def main():
    """Write the force-push excuse where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
