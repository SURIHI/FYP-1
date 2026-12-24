# Chapter 3 figures

## Edit in draw.io (recommended)
Open `Chapter3_Figures.drawio` in https://app.diagrams.net (File > Open from > Device) or in the draw.io desktop app.
The file has one page per figure (tabs at the bottom): Figures 3.1 to 3.8.
Every box, arrow and label can be moved, retyped or recoloured.

To put an edited figure back into the report:
1. Select the page, then File > Export as > PNG.
2. Set Zoom to 300% (or DPI 300), tick "Transparent background" off, and export.
3. In Word, right-click the old figure > Change Picture > From a File, and choose the new PNG.

## Images used in the report
`fig3_1.png` to `fig3_8.png` in this folder are the 300-dpi images currently in the report.

## Source files (how the report images were made)
These are only needed if you want to regenerate the PNGs the same way:
- `f31.dot`, `f33.dot`, `f34.dot`, `f35.dot`: Graphviz files for Figures 3.1, 3.3, 3.4 and 3.5.
  Render with: `dot -Tpng f34.dot -o fig3_4.png`
- `f32.py`, `f36.py`, `f37.py`, `f38.py`: Python (matplotlib) scripts for Figures 3.2, 3.6, 3.7 and 3.8.
  They need `draw.py` in the same folder. Run with: `python3 f36.py`
- `build_drawio.py` (with `drawio.py`): regenerates `Chapter3_Figures.drawio`.

Tools: Graphviz (https://graphviz.org) and Python 3 with matplotlib (`pip install matplotlib`).
