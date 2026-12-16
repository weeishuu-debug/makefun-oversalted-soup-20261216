from pathlib import Path

ENTRY = "Add a splash of acid (lemon juice or vinegar) and bulk it up with unsalted stock and potatoes — acid distracts from salt, volume dilutes it."


def main():
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
