import os

ENTRY = (
    "woke up. your side of the bed is still warm and the hallway made a "
    "noise. come back and be furniture again."
)
MAX_CHARS = 120


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "must be one line"
    assert text == text.lower(), "cat does not use capital letters"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
