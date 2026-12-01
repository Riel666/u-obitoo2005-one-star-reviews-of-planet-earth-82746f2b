"""The funniest one-line 1-star review of Planet Earth, under 160 characters.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "One star. Beautiful views, terrible management: the weather changes hourly, the Wi-Fi dies in the good spots, and nobody has fixed the climate in years."


def main():
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
