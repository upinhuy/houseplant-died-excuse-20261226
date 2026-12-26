"""My Houseplant Died, One Sentence: Its Funniest Excuse.

A program that writes exactly one sentence to /output/entry.txt: the
excuse a houseplant would give its owner for dying while the owner was
away on holiday.

The sentence is built from three beats and nothing else:

1. Setup -- the plant overhears the owner packing.
2. The maths -- two weeks away, one watering can, zero neighbours.
3. The punchline -- the plant drinks its last drop, wilts on schedule,
   and leaves behind a corpse with excellent posture.

One sentence, first person, the plant's own wry and petty voice: water,
neglect, and a holiday the plant did the maths on. No stock plant puns,
no pun on dying, no second joke tacked on after the laugh lands.
"""

import os

# Beat 1: the setup -- the plant hears the owner packing for holiday.
SETUP = "I heard the suitcase zip"

# Beat 2: the maths -- what two weeks away actually means for a plant.
MATHS = "did the maths \u2014 two weeks, one watering can, zero neighbours"

# Beat 3: the punchline -- a dignified, on-schedule wilt.
PUNCHLINE = (
    "so I drank my last drop, wilted on schedule, "
    "and left you a corpse with excellent posture."
)


def build_excuse() -> str:
    """Assemble the plant's single-sentence excuse."""
    return f"{SETUP}, {MATHS} \u2014 {PUNCHLINE}"


def check_excuse(sentence: str) -> None:
    """Hold the sentence to the same gate the sealed scorer applies.

    The gate refuses anything that is not UTF-8 text of 1 to 200
    characters, and the judge only ever compares a single clean sentence,
    so a second sentence or a trailing extra line would cost the entry.
    """
    text = sentence.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, gate is 1-200"
    assert text.strip() == text, "excuse carries leading or trailing space"
    assert text.count(".") == 1 and text.endswith("."), "excuse is not one sentence"
    assert "\n" not in text, "excuse spans more than one line"


def main() -> None:
    excuse = build_excuse()
    check_excuse(excuse)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
