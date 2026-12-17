"""One line: a Wi-Fi router finally confesses why it dies every night.

Draft candidates, judged on: a specific time, a grudge only this
router could hold, and deadpan delivery in a single sentence.
"""

CANDIDATES = [
    # Relatable, but "just one episode" is a crowded joke.
    "I drop at 11:47 every night on purpose: that's when you press "
    "play on 'just one episode,' and somebody in this house has to "
    "have boundaries.",
    # The smart-fridge gossip angle; the fridge steals the scene.
    "I don't lose signal at 2 a.m.; I fake my own death so the "
    "smart fridge stops telling me what you ate.",
    # Distinctive: a secret social life with the printer, and the
    # movie talking over it explains the worst-moment timing.
    "I don't die at the movie's climax by accident: 10:42 is when "
    "the printer and I start book club, and your stream has talked "
    "over chapter twelve three nights running.",
]


def main() -> None:
    line = CANDIDATES[-1]
    assert 1 <= len(line) <= 280
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
