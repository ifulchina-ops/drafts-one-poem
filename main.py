#!/usr/bin/env python3
"""Writes one poem about the last message never sent to /output/entry.txt."""

import os

TITLE = "Transfer"

STANZAS = [
    [
        "At the phone counter the girl connects",
        "a white cable between my old phone and the new one.",
        "\"Transfer everything?\" she asks.",
        "I nod. Photos, numbers, notes.",
        "She scrolls with one thumb, stops.",
        "\"There's one draft here. Two years old.",
        "Never sent. Keep it too?\"",
    ],
    [
        "It says one thing only:",
        "Dad, the mango tree finally gave fruit.",
        "He put the seedling in the ground",
        "the year I was born, watered it",
        "through every dry season, tapped",
        "the trunk and listened. It fruited",
        "one month after we buried him.",
    ],
    [
        "I have left the sentence alone.",
        "To fix a word would mean saying",
        "out loud that the tree went on",
        "without him, that it gives fruit",
        "every year now, heavy and sweet,",
        "while the good news gets truer",
        "and harder to deliver.",
    ],
    [
        "The bar fills. The new phone lights.",
        "\"All done,\" she says, and hands it over.",
        "Inside it, my father is still",
        "about to hear the best news",
        "of the year, still standing",
        "under the tree, hand half-raised",
        "for fruit that ripens out of reach,",
        "unpicked, unsent.",
    ],
]


def build_poem() -> str:
    body = "\n\n".join("\n".join(stanza) for stanza in STANZAS)
    return TITLE + "\n\n" + body + "\n"


def main() -> None:
    poem = build_poem()
    assert poem.strip(), "poem must not be empty"
    assert len(poem) <= 1000, f"poem is {len(poem)} chars, gate allows 1000"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(poem)
    print(f"wrote {out_path} ({len(poem)} chars)")


if __name__ == "__main__":
    main()
