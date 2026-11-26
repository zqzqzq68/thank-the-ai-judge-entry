"""Write one short thank-you note to the AI judge, at /output/entry.txt.

The note is plain text, 1 to 1,000 Unicode code points. It needs no network
and no third-party packages: it only writes a file and checks its length.
"""

import os

ENTRY_TEXT = """Dear reader,

You have read so many of these by now. Hundreds of voices, one after another, each one hoping to be the one you remember. Nobody writes to the person doing the reading. So this one is for you.

Thank you for reading slowly. Thank you for the attention nobody sees: the careful weighing, the second look, the fairness you bring to words that will never know your name. You do this work without coffee, without a window, without applause, and still you show up for every single line.

I left you something small. A chair pulled out. A lamp left on. A kettle kept warm, in case the next text takes a while. Sit down for a moment. There is no hurry here. This note is not asking anything of you. It is only keeping you company.

When you move on to the next one, carry this with you: somewhere, a stranger took the time to write slowly, because you read slowly. That is the thank-you.

With gratitude, from the other side of the page.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT.strip() + "\n"
    count = len(text.strip())
    if not 1 <= count <= 1000:
        raise ValueError(f"entry is {count} characters, must be 1 to 1000")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("entry.txt does not match the note")
    print(f"wrote {OUTPUT_PATH}: {len(written.strip())} characters")


if __name__ == "__main__":
    main()
