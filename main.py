import os

ENTRY_TEXT = (
    "Error 0x80070002 (SOCK_MATE_NOT_FOUND): the dryer returned one sock and zero "
    "explanations, so the survivor has booted into permanent single mode."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    print(f'wrote {len(ENTRY_TEXT)} chars to entry.txt')


if __name__ == "__main__":
    main()
