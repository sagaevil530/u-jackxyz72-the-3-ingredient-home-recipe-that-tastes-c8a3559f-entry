#!/usr/bin/env python3
"""Write the one-line recipe entry to /output/entry.txt."""

import os

LINE = (
    "Crisp 4 skin-on chicken thighs undisturbed skin-down 10 min; roast "
    "20 min at 220°C with 2 cups grapes + 3 halved shallots till grapes "
    "burst jammy, wine-dark."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
