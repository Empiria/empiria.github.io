"""Outline the wordmark and mark from Times New Roman so they do not depend on fonts installed on the viewer's device.
Run: uv run --with fonttools python tools/outline_logo.py"""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FONT = "/usr/share/fonts/truetype/msttcorefonts/Times_New_Roman.ttf"
root = pathlib.Path(__file__).resolve().parent.parent
font = TTFont(FONT); gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm

def outline(text, x, y, size):
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    s = size / upm
    for ch in text:
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        x += gs[name].width * s
    return pen.getCommands(), x

eps, _ = outline("ε", 0, 50, 100)
rest, end = outline("mpiria", 44, 50, 58)
mark, _ = outline("ε", 6, 49, 100)
word = f'<path fill="currentColor" d="{eps}{rest}"/>'
(root / "layouts/partials/logo.html").write_text(
    f'<svg class="logo" viewBox="0 0 215 72" width="120" height="40" role="img" aria-label="Empiria" xmlns="http://www.w3.org/2000/svg">{word}</svg>\n')
style = "<style>path{fill:#102896}@media (prefers-color-scheme:dark){path{fill:#9FB0FF}}</style>"
(root / "static/img/logo.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 215 72" width="57mm" height="19mm" role="img" aria-label="Empiria">{style}<path d="{eps}{rest}"/></svg>\n')
(root / "static/img/mark.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 57 57" width="15mm" height="15mm" role="img" aria-label="Empiria">{style}<path d="{mark}"/></svg>\n')
print("wordmark ends at x =", round(end, 1))
