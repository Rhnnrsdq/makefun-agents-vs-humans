import os
import sys

TEXT = (
    "Agents, because by 2027 an everyday app is judged by how fast it fixes "
    "itself, and no human team reads a one-star review at 3am and ships the "
    "fix before the user wakes up."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()
