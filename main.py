"""Explain a modern job to Grandma in one line, for a make.fun bounty."""
import os

ENTRY = (
    "Grandma, I read the shop receipts all day and tell the boss which "
    "biscuits people actually buy, not the ones he wishes they did."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
