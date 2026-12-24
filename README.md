# GD&T for Design and Inspection 1: practice files

Free practice files for the video course **GD&T for Design and Inspection 1** (geometric dimensioning and tolerancing, metric). The course is for college students, fresh diploma and engineering graduates, and early-career engineers.

Reference standard: ASME Y14.5-2018 (dimensioning and tolerancing). Get the standard from ASME or an authorized seller. This repository does not contain any text, figure or table from the standard.

All parts, drawings and data belong to Engxtech, a fictional company. All numbers are synthetic, made by a seeded script. They are not real measurements.

## What is here

| Folder | What it holds |
|---|---|
| `learner_files/` | Section 9 capstone files: the start drawing (PDF and FreeCAD file), the symbol kit (PDF and SVG files), a how-to page, the worksheet and the solution. See `learner_files/README.txt`. |
| `practice/` | Worksheets for the seven hands-on lessons (S02.4, S03.4, S04.6, S05.6, S06.4, S07.6, S08.4) as one PDF, and the S02.4 cases as a spreadsheet (`S02-4_worksheet.csv`). See `practice/README.txt`. |
| `practice_answers/` | The same worksheet pages with the answers. Try the worksheet first. |
| `source/data/` | The 66 synthetic data files (CSV) behind every example in the course, one or more per section (`s01_...` to `s09_...`). |
| `source/` | The scripts that make the data and the example sheet: `gen_examples.py`, `make_facts.py`, `form_fit.py`, plus `Facts_GDT1.md` (every number used on screen) and `EXAMPLES.md`. |
| `shared/family.json` | The part family the data are built from (bracket, housing, flange). |

## Rebuild the data yourself

Python 3 with numpy and scipy:

```
cd source
python3 gen_examples.py
python3 make_facts.py
```

The last line printed is the selfcheck line. A fresh run gives the same files, byte for byte.

## Go further

To see how equipment requirements can be traced through to GD&T callouts, try the free
[VoR-QFD-Taguchi-GD&T Toolkit](https://github.com/VijayakumarYeddula/VOR-QFD-TAGUCHI-GDT-TOOLKIT).
It is a separate Python project that runs on simulated data.

## Licences

- Course materials, drawings, data and documents: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`.
- Scripts (`*.py`): MIT, see `LICENSE-MIT`.
- Credit: "GD&T for Design and Inspection 1, Vijayakumar Yeddula, CC BY 4.0".
- The symbol kit ("Symbols drawn by us; free to use for learning") is also under CC BY 4.0.
- Fonts: the FreeCAD pages use osifont (GPL with font exception, drawn as outlines in the PDF); the other PDFs use DejaVu Sans (Bitstream Vera licence). No font files are included.

## Legal notices

Copyright (c) 2026 Vijayakumar Yeddula. Course materials are under CC BY 4.0 (`LICENSE`); scripts are under MIT (`LICENSE-MIT`). If this README and a licence file differ, the licence file governs.

Independent course. Not affiliated with, sponsored or endorsed by ASME. ASME and Y14.5 are referenced only to identify the standard.
For learning only. Examples are fictional. Always follow the standard edition and company practice named on your drawing. Provided without warranty.

- **Academic lessons only.** These files are teaching examples for learning GD&T. They are not designs, drawings or inspection plans for any real product, and must not be used as one.
- **No liability.** The author accepts no liability of any kind for any use of these files. All files are provided "as is", with no warranty. To the extent the law allows, the author is not liable for any loss or damage that comes from using them. The full terms are in Section 5 of `LICENSE` and in `LICENSE-MIT`.
- **Not professional advice.** Nothing here is engineering, inspection or legal advice for a real part. A real drawing must be checked by a qualified person against the standard edition and company practice named on it. Errors may remain.
- **Fictional parts, synthetic data.** Engxtech and its parts are fictional. Any likeness to a real company, part or drawing is not intended.
- **Own work.** The author made these files himself. They use no drawings, part numbers, data or views of any employer or client, and they do not speak for any employer.
- **Names and marks.** ASME, FreeCAD, Python and other names are marks of their owners. They are used here only to identify the standard or the tool.
- **Other licences.** Nothing here licenses the standard. The FreeCAD and Python programs and the font files are not included, and they keep their own licences.
- **No personal data.** The repository holds no personal data about learners, and the files collect none. Issues are public; do not post personal or confidential information.
- **Corrections and removal requests.** If you find an error, or believe something here uses your rights without permission, open an issue on this repository. The author may review it and may correct or remove material at his discretion. No response time is promised.
