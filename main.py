import os

SENTENCE = (
    "Sorry, Dana, after you sold us with the house to Mrs Patel Tuesday "
    "for $214,000, we changed sides and the latch answers to her."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 175
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("answers to her.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
