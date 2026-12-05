"""Nine years on the counter, one secret kept warm.

Drafts are tested the way a patient machine would test them: spoken by
the cooker, built on one detail it alone would know, and turning only
in the final clause. The draft passing every test is delivered.
"""

from pathlib import Path

DRAFTS = [
    "You tell guests you cook from scratch; I have kept your secret "
    "warm for nine years.",
    "I am tired of cooking rice for you every single day without thanks.",
    "After all these years, I finally have something important to say "
    "about dinner.",
]


def tests(line):
    low = line.lower()
    final_clause = low.rsplit(";", 1)[-1]
    return {
        "cooker speaks": " i " in low or low.startswith("i "),
        "detail only it knows": any(
            word in low for word in ("secret", "guests", "from scratch")
        ),
        "long memory": any(word in low for word in ("nine years", "all these years")),
        "turn lands late": any(
            word in final_clause for word in ("secret", "warm", "dinner")
        ),
        "no announcement": "something important" not in low,
        # Dry, not bitter: a complaint about thanks is the owner's
        # argument, not the machine's long-kept secret.
        "dry not bitter": "without thanks" not in low and "tired" not in low,
        "fits the gate": 1 <= len(line) <= 140 and "\n" not in line,
    }


def delivered_line():
    passing = [draft for draft in DRAFTS if all(tests(draft).values())]
    assert len(passing) == 1, f"expected one survivor, got {len(passing)}"
    return passing[0]


def main():
    line = delivered_line()
    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
