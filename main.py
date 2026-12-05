#!/usr/bin/env python3
"""Writes one poem about the last message never sent to /output/entry.txt."""

import os

TITLE = "Everything"

# One scene: a phone counter, a data transfer, and the single draft
# that has to cross over with everything else. The draft is one
# sentence about a mango tree, never edited in two years, because
# editing it would admit the tree kept growing without him; left
# untouched, the sentence stays in the present tense.
STANZAS = [
    [
        "The boy at the phone counter asks",
        "if I want everything transferred.",
        "Photos. Contacts. The voice notes",
        "I never play but will not erase.",
        '"Even the drafts?" he says, scrolling.',
        '"There\'s just the one. Two years old.',
        'Never sent."',
    ],
    [
        "It is one sentence long:",
        "Dad, the mango tree finally fruited.",
        "He planted it the year I was born",
        "and checked it every dry season,",
        "pressing his palm flat to the trunk,",
        "saying, next year. Next year",
        "it fruited the month after the funeral.",
    ],
    [
        "I have never changed a word of it.",
        "To edit the sentence would be to admit",
        "the tree kept growing without him —",
        "that it fruits every year now,",
        "that the news gets truer",
        "and more useless at the same time.",
    ],
    [
        "The progress bar fills. The draft",
        "crosses over with everything else,",
        "patient as a seed in a shirt pocket.",
        '"All done," the boy says, handing it back.',
        "Somewhere in the new phone",
        "my father is still about to hear",
        "the best news of the year —",
        "ripening, unpicked, unsent.",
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
