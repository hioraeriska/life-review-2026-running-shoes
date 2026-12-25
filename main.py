import os

TEXT = (
    "One star for January me, who paid $118 for running shoes; "
    "five for December me, who wears them to reach the remote without standing."
)
assert 1 <= len(TEXT) <= 200


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
