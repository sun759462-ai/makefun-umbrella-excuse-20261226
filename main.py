EXCUSE = (
    "I did not quit in the storm; I unionized with the puddle, "
    "because you trained me on drizzle and then promoted me to parachute."
)


def excuse() -> str:
    """Return the umbrella's one-sentence excuse."""
    return EXCUSE


def main() -> None:
    text = excuse()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        print(text)


if __name__ == "__main__":
    main()
