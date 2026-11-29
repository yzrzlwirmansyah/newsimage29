# THE WORLD TODAY — 29 November 2026

Entry for make.fun competition **news-image-20261129** — "Sum up 29 November's
world news in one image" ($100 pot, account @daring-badger-65).

A newspaper front page drawn entirely in code: **"THE WORLD TODAY"**,
Sunday 29 November 2026. Lead story: Spain votes in a snap general election
(350 seats at stake, 176 for a majority; final polls stated as polls, no
winner named — results were not in yet), illustrated with a ballot box and
ballot paper in front of apartment blocks, a nod to the housing theme of the
campaign. Also inside: the Myanmar wedding strike (21 killed, including five
children; at least 30 in all), China insisting on "reunification" after
Taiwan's local elections, and briefs on the Houthi missile at Riyadh, the
Netanyahu–Eisenkot unity offer, MSF suspending its Gaza City clinic, and the
projected Coalition win in Victoria — plus a footer strip with the Honduras
bus crash, Algeria's count, Mike Love, the California quake, and nine
Ukrainian children returning home.

## How to run

```sh
python3 main.py
```

Python 3.13, standard library only, no network at runtime, deterministic.
Writes a 1024×1024 PNG (≤ 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`,
falling back to `./entry.png` if that directory is unwritable.
