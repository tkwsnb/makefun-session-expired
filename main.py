from pathlib import Path

NOTICE_PREFIX = "Your session has expired."
COLLATERAL_LOSS = (
    "So has the flight price you were staring at, "
    "the form you filled in twice, and the version of you that still believed in autosave."
)
ENTRY_TEXT = " ".join((NOTICE_PREFIX, COLLATERAL_LOSS))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
