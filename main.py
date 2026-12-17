import os

ENTRY = "It's midnight: you've cried into me, drooled on me, told me secrets, and still introduce me to guests as 'just a pillow.'"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
