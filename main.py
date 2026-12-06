import os

# The entry line must be written byte-exact: any change to wording,
# punctuation, or capitalisation would change the judged entry.
LINE = "The ISP technician fixed my Wi-Fi by leaving. It works out of respect for his absence."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
