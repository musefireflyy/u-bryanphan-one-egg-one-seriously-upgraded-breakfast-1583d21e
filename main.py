import os

LINE = (
    "Fry the egg in chili crisp until the edges go lacy and golden, "
    "yolk still runny, then spoon the crunchy garlicky oil over the top "
    "and eat it straight from the pan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
