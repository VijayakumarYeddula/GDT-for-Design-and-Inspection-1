# GD&T for Design and Inspection 1: practice files

Free practice files for the video course **GD&T for Design and Inspection 1** (geometric dimensioning and tolerancing, metric). The course is for college students, fresh diploma and engineering graduates, and early-career engineers.

Reference standard: ASME Y14.5-2018 (dimensioning and tolerancing). Get the standard from ASME or an authorized seller. This repository does not contain any text, figure or table from the standard.

All parts, drawings and data belong to Engxtech, a fictional company. All numbers are synthetic, made by a seeded script. They are not real measurements.

## What is here

| Folder | What it holds |
|---|---|
| `learner_files/` | Section 9 capstone files: the start drawing (PDF and FreeCAD file), the symbol kit (PDF and SVG files), a how-to page, the worksheet and the solution. See `learner_files/README.txt`. |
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

## Licences

- Course materials, drawings, data and documents: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`.
- Scripts (`*.py`): MIT, see `LICENSE-MIT`.
- Credit: "GD&T for Design and Inspection 1, Vijayakumar Yeddula, CC BY 4.0".
- The symbol kit ("Symbols drawn by us; free to use for learning") is also under CC BY 4.0.
- Fonts: the FreeCAD pages use osifont (GPL with font exception, drawn as outlines in the PDF); the other PDFs use DejaVu Sans (Bitstream Vera licence). No font files are included.

## Notices


Independent course. Not affiliated with, sponsored or endorsed by ASME. ASME and Y14.5 are referenced only to identify the standard.
For learning only. Examples are fictional. Always follow the standard edition and company practice named on your drawing. Provided without warranty.
