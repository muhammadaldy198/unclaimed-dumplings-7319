import os

LINE = (
    "At 12:13 a.m. baggage claim lost my sister's labeled "
    "dumplings, so I ate them as unclaimed luggage."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
