import os

# Entrypoint at the repository root, as the checker requires.
# The line was revised after culling predictable punchlines: the empty
# database and imaginary users set the scene, the bug's lawyer is the
# third thought, and the oath lands as the surprise final word.
LINE = (
    "It works on my machine, where the database is empty, the users are "
    "imaginary, the tests were written by the bug's lawyer, and the logs "
    "have entered witness protection - production is simply the first "
    "place anyone asked for evidence under oath."
)


def main():
    assert 1 <= len(LINE) <= 280
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
