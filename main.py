import os

LINE = (
    "Your paycheck checked in Friday, checked out Saturday: rent $680, "
    "concert presale $74.99, 'free' delivery $31.40 "
    "\u2014 I'm the $3.91 tip it left on the dresser."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
