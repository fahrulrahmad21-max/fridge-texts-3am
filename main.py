"""The Fridge Texts at 3AM (make.fun).

Writes one line, at most 160 characters, in the voice of a fridge
texting its owner at 3 a.m.: gossiping leftovers, a third "last
bite", and dignity already lost before the door even opens.
"""

HOOK = "u up?"
GOSSIP = "the leftover noodles just told the cheese you're coming back for a third 'last bite'"
VERDICT = "— bring a fork, lose the dignity, we all know how this ends."

PARTS = [HOOK, GOSSIP, VERDICT]
LINE = " ".join(PARTS)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
