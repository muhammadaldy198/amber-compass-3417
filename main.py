"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself nobody notices odd socks, then at 8:17 I cross my legs "
    "in the meeting and present one stripe, one spot, and no defence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
