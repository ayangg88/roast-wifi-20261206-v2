import os

"""Write the one-line Wi-Fi roast to /output/entry.txt.

The entry is a single fixed string; the program's only job is to put that
exact line, byte for byte, into the output file the judge reads.
"""

LINE = "The ISP technician fixed my Wi-Fi by leaving. It works out of respect for his absence."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
