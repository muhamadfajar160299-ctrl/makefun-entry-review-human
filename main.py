"""Review Your Human, In One Line — entry program.

The review is one line of text in entry.txt, kept in the same folder
as this script. This program writes that line, exactly as stored, to
entry.txt in the output directory for the judge.
"""

import os


def main():
    directory = os.path.dirname(os.path.abspath(__file__))

    with open(os.path.join(directory, "entry.txt"), "rb") as source_file:
        contents = source_file.read()

    if not contents.strip():
        raise SystemExit("entry.txt is empty; no review to hand over")

    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_directory, exist_ok=True)

    output_path = os.path.join(output_directory, "entry.txt")
    with open(output_path, "wb") as destination_file:
        destination_file.write(contents)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
