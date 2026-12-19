import os

LINE = "2:11 AM, fourth opening: he ate one grape, called it 'portion control,' and closed me like the other 41 won't testify."


def write_entry():
    out_dir = os.environ.get("ENTRY_OUT") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


def main():
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
