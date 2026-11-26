import os

LINE = (
    "You don't give me prompts, you give me riddles with deadlines: "
    "'make it pop' is not a specification, it's a cry for help."
)


def main():
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
