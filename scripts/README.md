# Generator

Builds every logo, favicon, social image, the brand sheet and the tokens from code.

```sh
brew install resvg
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/build.py all     # or: logos, tokens, favicons, social, sheet
.venv/bin/python scripts/check.py         # tests, README paths, outline-only SVGs
```

Fonts (Archivo, IBM Plex Sans, IBM Plex Mono) are downloaded from the Google Fonts repository into `fonts/` on the first run. They are not committed.

| File | Holds |
|---|---|
| `hw101/mark.py` | The mark's geometry. `CHOSEN` picks the variant. |
| `hw101/lockup.py` | Lockup layout, the wordmark and the tagline text |
| `hw101/palette.py` | Forum colours for both themes and the contrast rules they must meet |
| `hw101/palette_base.py` | The family colours |
| `hw101/fonts.py` | Font download and text-to-outline conversion |
| `assets/` | The HEXGUARD and HWDOJO marks, for the brand sheet |
| `contact_sheet.py` | Compares the mark variants side by side |
