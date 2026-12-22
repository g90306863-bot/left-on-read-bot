import os


WINNER = "I meant to reply, but spent so long choosing a tone that my punctuation formed a union and went on strike."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(WINNER + "\n")


if __name__ == "__main__":
    main()
