import os

SPEND = (
    "I'd buy a proper headstone for my father's grave — the small granite "
    "one is $100 exactly."
)
WHY = "He's had a wooden cross for nine years. It leans a little more every winter."
LINE = SPEND + " " + WHY


def main():
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
