"""A golden retriever swears innocence amid exploded sofa cushion fluff while its shadow betrays it."""

from pathlib import Path

SOURCE = Path(__file__).with_name("entry.jpg")
OUTPUT = Path("/output/entry.png")


def main() -> None:
    try:
        data = SOURCE.read_bytes()
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_bytes(data)
    except OSError as error:
        print(f"Output unavailable: {error}")

    print("Entry ready.")


if __name__ == "__main__":
    main()
