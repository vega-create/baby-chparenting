"""Shared helpers for fill-in printables (US Letter). Each site passes its own colours and name.

Fonts: Gelasio (OFL, scripts/printables/fonts) for titles, Helvetica for everything a reader writes next to.
"""
import os, subprocess
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white

HERE = os.path.dirname(os.path.abspath(__file__))
pdfmetrics.registerFont(TTFont("Title", os.path.join(HERE, "fonts", "Gelasio.ttf")))
S, B = "Helvetica", "Helvetica-Bold"


def wrap(text, font, size, width):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width: cur = t
        else: out.append(cur); cur = w
    return out + [cur] if cur else out


class Sheet:
    M = 46   # page margin
    FH = 27  # default height of a fill-in box

    def __init__(self, path, title, site, main, tint, line="#c9c9cf", ink="#26262b", soft="#62626c", wide=False):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.size = landscape(letter) if wide else letter
        self.W, self.H = self.size
        self.c = canvas.Canvas(path, pagesize=self.size)
        self.c.setTitle(title); self.c.setAuthor("Vega Lin"); self.c.setSubject(f"Free printable from {site}")
        self.site = site
        self.main, self.tint, self.line, self.ink, self.soft = map(HexColor, (main, tint, line, ink, soft))
        self.y = self.H - self.M

    @property
    def w(self): return self.W - 2 * self.M

    def orient(self, wide):
        self.size = landscape(letter) if wide else letter
        self.W, self.H = self.size
        self.c.setPageSize(self.size); self.y = self.H - self.M

    def text(self, x, y, t, font=S, size=9.5, color=None, align="l"):
        self.c.setFont(font, size); self.c.setFillColor(color or self.ink)
        {"l": self.c.drawString, "r": self.c.drawRightString, "c": self.c.drawCentredString}[align](x, y, t)

    def head(self, title, sub=None, size=23):
        self.text(self.M, self.y - 18, title.replace("'", "\u2019"), "Title", size, self.main); self.y -= 34
        if sub: self.para(sub, 9.3, self.soft); self.y -= 6
        self.c.setStrokeColor(self.main); self.c.setLineWidth(1.3); self.c.line(self.M, self.y + 4, self.W - self.M, self.y + 4)
        self.y -= 14

    def para(self, t, size=9.3, color=None, x=None, width=None, font=S, lead=1.38):
        x = x if x is not None else self.M
        for ln in wrap(t, font, size, width or self.w):
            self.text(x, self.y - size * .8, ln, font, size, color); self.y -= size * lead

    def section(self, t):
        self.c.setFillColor(self.tint); self.c.rect(self.M, self.y - 15, self.w, 17, stroke=0, fill=1)
        self.text(self.M + 7, self.y - 10.5, t, B, 9.3, self.main); self.y -= 21

    def fields(self, *cells, h=None):
        """One row of labelled boxes: ("Label", share of the width)."""
        h = h or self.FH; tot = sum(s for _, s in cells); x = self.M
        for lab, s in cells:
            bw = self.w * s / tot
            self.c.setStrokeColor(self.line); self.c.setLineWidth(.8); self.c.rect(x, self.y - h, bw, h)
            self.text(x + 4, self.y - 8.5, lab, S, 7, self.soft); x += bw
        self.y -= h

    def gap(self, n=8): self.y -= n

    def table(self, cols, rows, h=20, font=8.5, head_h=18, shade=()):
        tot = sum(w for _, w in cols); k = self.w / tot; c = self.c
        n = rows if isinstance(rows, int) else len(rows)
        c.setFillColor(self.main); c.rect(self.M, self.y - head_h, self.w, head_h, stroke=0, fill=1)
        x = self.M
        for lab, w in cols:
            parts = lab.split("\n")
            for i, p in enumerate(parts):
                self.text(x + 4, self.y - head_h / 2 - 2.6 + (len(parts) - 1) * 4.5 - i * 9, p, B, 7.6, white)
            x += w * k
        top = self.y; self.y -= head_h
        for r in range(n):
            if r in shade or (not shade and r % 2): c.setFillColor(self.tint); c.rect(self.M, self.y - h, self.w, h, stroke=0, fill=1)
            if not isinstance(rows, int):
                x = self.M
                for (lab, w), v in zip(cols, rows[r]):
                    if v: self.text(x + 4, self.y - h / 2 - font * .35, str(v), S, font)
                    x += w * k
            self.y -= h
        c.setStrokeColor(self.line); c.setLineWidth(.7)
        for r in range(n + 1): c.line(self.M, self.y + r * h, self.W - self.M, self.y + r * h)
        x = self.M
        for _, w in cols + [("", 0)]: c.line(x, self.y, x, top - head_h); x += w * k
        c.line(self.W - self.M, self.y, self.W - self.M, top - head_h)
        self.y -= 9

    def box(self, x, y, s=9):
        self.c.setStrokeColor(self.main); self.c.setLineWidth(.9); self.c.rect(x, y, s, s)

    def checks(self, items, size=9.3, gap=4):
        for t in items:
            self.box(self.M + 2, self.y - 9); self.para(t, size, x=self.M + 19, width=self.w - 19); self.y -= gap

    def note(self, title, t, size=9):
        lines = wrap(t, S, size, self.w - 22); h = 21 + len(lines) * size * 1.36
        self.c.setFillColor(self.tint); self.c.setStrokeColor(self.main); self.c.setLineWidth(.9)
        self.c.rect(self.M, self.y - h, self.w, h, stroke=1, fill=1)
        self.text(self.M + 11, self.y - 13, title, B, 9.3, self.main); y = self.y - 26
        for ln in lines: self.text(self.M + 11, y, ln, S, size); y -= size * 1.36
        self.y -= h + 9

    def sign(self, *labels):
        self.y -= 20; x = self.M; tot = sum(s for _, s in labels)
        for lab, s in labels:
            bw = self.w * s / tot
            self.c.setStrokeColor(self.ink); self.c.setLineWidth(.7); self.c.line(x, self.y, x + bw - 14, self.y)
            self.text(x, self.y - 9, lab, S, 7, self.soft); x += bw
        self.y -= 18

    def sources(self, items):
        self.text(self.M, self.y - 7, "Sources", B, 7.6, self.soft); self.y -= 11
        for n, u in items:
            self.text(self.M, self.y - 7, n, S, 7.2, self.soft)
            self.c.linkURL(u, (self.M, self.y - 9, self.M + pdfmetrics.stringWidth(n, S, 7.2), self.y), relative=0); self.y -= 10

    def end(self, page, note):
        assert self.y > self.M - 14 + 16, f"page {page} overflows: y={self.y:.0f}"
        print(f"   page {page}: {self.y - self.M:.0f}pt left")
        self.text(self.M, self.M - 16, self.site, B, 8, self.main)
        self.c.linkURL("https://" + self.site + "/", (self.M, self.M - 20, self.M + 150, self.M - 6), relative=0)
        self.text(self.W - self.M, self.M - 16, note + f"  |  {page}", S, 7.4, self.soft, "r")
        self.c.showPage(); self.y = self.H - self.M

    def save(self): self.c.save()


def preview(pdf, jpg, page=1):
    os.makedirs(os.path.dirname(jpg), exist_ok=True)
    subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=82", "-r", "90", "-f", str(page), "-l", str(page), "-singlefile", pdf, jpg[:-4]], check=True)
