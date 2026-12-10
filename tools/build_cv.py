# -*- coding: utf-8 -*-
"""Build assets/Zhillan Qisa Zhahiran - CV.pdf.

The CV was originally a one-page Word export (Calibri, US Letter). Editing a
PDF in place is not possible for this kind of change: PDF has no reflow, so
inserting a new role would print on top of whatever already sits there. The
page is rebuilt from the content model below instead, which keeps the original
look (same font, margins, rules and section order) and makes every later edit
a text change rather than a coordinate change.

    python tools/build_cv.py

Prints the page count and how much vertical room is left. If it ever reports a
second page, trim a bullet rather than shrinking the leading.
"""

import os
import pymupdf

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "Zhillan Qisa Zhahiran - CV.pdf")

FONTS = {
    "r": r"C:\Windows\Fonts\calibri.ttf",
    "b": r"C:\Windows\Fonts\calibrib.ttf",
    "i": r"C:\Windows\Fonts\calibrii.ttf",
}

PAGE_W, PAGE_H = 612.0, 792.0
LEFT, RIGHT = 43.2, 570.5

# Header block, measured off the Word original so the rebuild lands on the same
# geometry: photo in the top-left corner, name and contact set left-aligned in
# the column beside it rather than centred on the page.
PHOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cv-portrait.jpg")
PHOTO_RECT = (43.4, 11.35, 90.4, 69.25)
HEADER_X = 92.9
NAME_BASELINE = 38.3
CONTACT_BASELINE = 53.9
CONTACT_LEAD = 10.9
CONTACT_WRAP = 400.0     # the original's header text box, narrower than the page
FIRST_HEADER_BASELINE = 80.7
RULE_X0, RULE_X1 = 41.8, 570.5
BULLET_X, BULLET_TEXT_X = 48.2, 59.0
BODY = 10.0          # body point size
LEAD = 11.7          # baseline-to-baseline within a paragraph
GAP_ENTRY = 1.6      # extra space after each section's last line
GAP_SECTION = 3.5    # extra space before a section header
BOTTOM = 755.0       # last usable baseline (the Word original ended at ~751)

GREY = (0.267, 0.267, 0.267)
BLACK = (0, 0, 0)

# --------------------------------------------------------------- content ----
# A line is either a plain string (regular body text) or a list of
# (text, style) runs, where style is "r", "b" or "i". Runs wrap as one stream,
# so a bold lead-in and the regular text after it share the same paragraph.

NAME = "ZHILLAN QISA ZHAHIRAN"
CONTACT = ("Bandung, Indonesia  |  +62 852-1080-7916  |  zhillanqisa.zhln@gmail.com  |  "
           "linkedin.com/in/zhillanqisa  |  github.com/zhillanqisa  |  LINE: 1303120506")

SECTIONS = [
    ("SUMMARY", [
        ("p", "Undergraduate student in the International Undergraduate Program for Urban and "
              "Regional Planning at Diponegoro University, currently a spatial data analyst intern "
              "processing InSAR data into land subsidence maps for Demak Regency. Experienced in "
              "thematic mapping and demographic projection in QGIS, ArcGIS Pro and AutoCAD, "
              "alongside organizational and event-leadership work. Seeking an Urban Planning or "
              "GIS role applying these skills to real projects."),
    ]),

    ("EDUCATION", [
        ("p", [("Diponegoro University", "b"), (" - Semarang, Indonesia", "r")]),
        ("p", "Urban and Regional Planning, International Undergraduate Program"),
        ("p", "2024 \u2013 Present   |   Expected Graduation: 2027"),
        ("gap", 4),
        ("p", [("UPI Laboratory High School (Labschool)", "b"),
               (" - Bandung, Indonesia  |  Social Science Track", "r")]),
        ("p", "2021 \u2013 2024"),
    ]),

    ("EXPERIENCE", [
        ("p", [("Spatial Data Analyst Intern", "b"),
               (" - Geoloka by Wiratama Geocreative  |  Nov 2026 \u2013 Present", "r")]),
        ("li", "Process InSAR (interferometric SAR) data for Demak Regency, Central Java, to "
               "measure how far the ground has moved over time."),
        ("li", "Produce land subsidence maps covering the Demak area from the processed "
               "interferometry results."),
        ("gap", 4),
        ("p", [("Urban Planning Intern", "b"),
               (" - PT. Dananjaya Design Indonesia  |  2022 \u2013 2024", "r")]),
        ("li", "Produced GIS-based thematic maps in QGIS and ArcGIS Pro for 16 sub-districts in "
               "West Bandung Regency - tourism, cultural, economic and infrastructure themes - for "
               "a government-commissioned tourism village (desa wisata) programme."),
        ("li", "Developed income and population projections across the same 16 sub-districts "
               "from BPS data, using linear and geometric projection methods."),
    ]),

    ("ACADEMIC PROGRAMS", [
        ("p", [("Summer Workshop 2026 \u2014 \u201cCity and Energy: Towards Sustainability, "
                "Resilience, Equity\u201d", "b")]),
        ("p", "Faculty of Engineering, Universitas Diponegoro \u00d7 University of Hawai\u02bbi at "
              "M\u0101noa  |  July 2026"),
        ("li", "International workshop on urban energy, sustainability, resilience and equity: "
               "lectures, field visits, and a final group presentation and exhibition."),
        ("li", "Group project on land subsidence and tidal flooding in Sayung Village, Demak - "
               "a 55-hectare basin subsiding up to 15 cm per year - proposing solar-powered "
               "drainage pumps to sustain habitable land."),
    ]),

    ("LEADERSHIP & ACTIVITIES", [
        ("p", [("PIMNAS 39 (Pekan Ilmiah Mahasiswa Nasional)", "b"),
               (", Diponegoro University", "r")]),
        ("p", "Liaison Officer, VIP  |  November 2026"),
        ("li", "Accompanied and coordinated assigned VIP guests across the event programme."),
        ("gap", 4),
        ("p", [("Association of Planning Engineering Students (HMTP)", "b"),
               (", Diponegoro University", "r")]),
        ("p", "Junior Staff, Training & Development Division (2022 \u2013 2024) - Person in Charge "
              "(PIC), Plano Pustaka Program; Economics & Business Field Intern (2024)"),
        ("li", "PIC of Plano Pustaka, sharing lecture materials and elective-course (MKP) "
               "information with Department students; reached 90% availability of materials shared "
               "by lecturers. Master of Ceremony for the Sosialisasi PKM event (35 participants)."),
        ("gap", 4),
        ("p", [("UKM Homeband DPWK", "b"),
               (", Diponegoro University - Member  |  2022 \u2013 2024", "r")]),
        ("p", [("Labschool Angklung Orchestra (Lachestra)", "b"),
               (", UPI Laboratory High School - Logistics Coordinator  |  2022 \u2013 2024", "r")]),
        ("p", [("Tarchestra", "b"), (" - Project Officer (Apr 2023);  ", "r"),
               ("Peduly Bandung", "b"), (" - Volunteer Member (Apr 2025)", "r")]),
    ]),

    ("AWARDS & COMPETITIONS", [
        ("p", "2nd Place - Provincial Angklung Padaeng Competition (November 2023); 2nd Place - "
              "Angklung Expo (May 2023)"),
        ("p", [("Bronze Medal, Best Video, Best Poster - National Essay Competition, FAPERTA "
                "FAIR 7 (May 2025) - ", "r"),
               ("team essay, \u201cHarmony of Nature and Technology through Sponge Park as a Smart "
                "City Elevator, Realizing Golden Indonesia 2045\u201d", "i")]),
        ("p", [("Bronze Medal - International Essay Competition, ISS Malaysia (October 2025) - ",
                "r"),
               ("team essay, \u201cAquaCycle Indonesia: Empowering Riverside Communities through "
                "Smart River Cleaning Technology and Circular Waste-to-Wealth Economy\u201d", "i")]),
    ]),

    ("SKILLS", [
        ("p", [("GIS & Spatial Analysis: ", "b"),
               ("QGIS, ArcGIS Pro, InSAR processing, Google Earth Engine, Google Earth", "r")]),
        ("p", [("CAD & 3D Design: ", "b"), ("AutoCAD, SketchUp", "r")]),
        ("p", [("Productivity & Creative: ", "b"),
               ("Microsoft Excel, Microsoft Word, Adobe Premiere Pro, Adobe After Effects, Canva, "
                "Obsidian, Notion", "r")]),
    ]),
]


# ---------------------------------------------------------------- engine ----

metrics = {k: pymupdf.Font(fontfile=v) for k, v in FONTS.items()}


def width(text, style, size):
    return metrics[style].text_length(text, size)


def as_runs(line):
    return [(line, "r")] if isinstance(line, str) else list(line)


def wrap(line, size, avail):
    """Greedy wrap across styled runs. Returns a list of lines, each a run list."""
    words = []
    for text, style in as_runs(line):
        parts = text.split(" ")
        for i, w in enumerate(parts):
            words.append((w, style, i < len(parts) - 1))

    out, cur, used = [], [], 0.0
    for w, style, had_space in words:
        if w == "" and not cur:
            continue
        piece = w + (" " if had_space else "")
        if cur and used + width(w, style, size) > avail:
            out.append(cur)
            cur, used = [], 0.0
            if w == "":
                continue
        cur.append((piece, style))
        used += width(piece, style, size)
    if cur:
        out.append(cur)
    return out or [[("", "r")]]


class Sheet(object):
    def __init__(self):
        self.doc = pymupdf.open()
        self.page = None
        self.y = 0.0
        self._new_page()

    def _new_page(self):
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        for key, path in FONTS.items():
            self.page.insert_font(fontname="c" + key, fontfile=path)
        self.y = 38.0

    def text(self, x, y, runs, size, color=BLACK):
        for piece, style in runs:
            if piece.strip():
                self.page.insert_text((x, y), piece, fontname="c" + style,
                                      fontsize=size, color=color)
            x += width(piece, style, size)
        return x

    def centered(self, y, text, style, size, color=BLACK):
        self.text((PAGE_W - width(text, style, size)) / 2.0, y, [(text, style)], size, color)

    def para(self, line, x=LEFT, size=BODY, color=BLACK, lead=LEAD):
        for row in wrap(line, size, RIGHT - x):
            self.text(x, self.y, row, size, color)
            self.y += lead

    def bullet(self, line):
        self.text(BULLET_X, self.y, [("\u2022", "r")], BODY)
        for row in wrap(line, BODY, RIGHT - BULLET_TEXT_X):
            self.text(BULLET_TEXT_X, self.y, row, BODY)
            self.y += LEAD

    def header(self, title):
        self.y += GAP_SECTION
        self.text(LEFT, self.y, [(title, "b")], BODY)
        ry = self.y + 4.4
        self.page.draw_rect(pymupdf.Rect(RULE_X0, ry, RULE_X1, ry + 0.7),
                            color=BLACK, fill=BLACK, width=0)
        self.y += 16.4


def build():
    s = Sheet()

    s.page.insert_image(pymupdf.Rect(*PHOTO_RECT), filename=PHOTO)

    s.y = NAME_BASELINE
    s.text(HEADER_X, s.y, [(NAME, "b")], 16.0)

    s.y = CONTACT_BASELINE
    for row in wrap(CONTACT, 9.0, CONTACT_WRAP):
        s.text(HEADER_X, s.y, [("".join(t for t, _ in row).rstrip(), "r")], 9.0, GREY)
        s.y += CONTACT_LEAD

    # header() adds GAP_SECTION, so back it out to hit the original's baseline.
    s.y = FIRST_HEADER_BASELINE - GAP_SECTION

    for title, blocks in SECTIONS:
        s.header(title)
        for kind, payload in blocks:
            if kind == "p":
                s.para(payload)
            elif kind == "li":
                s.bullet(payload)
            elif kind == "gap":
                s.y += payload
        s.y += GAP_ENTRY

    # Calibri regular, bold and italic are ~4.5 MB of TTF between them, and
    # PyMuPDF embeds each one whole. Subsetting to the glyphs actually used
    # takes the file from ~2.3 MB back down to the size of the Word original.
    s.doc.subset_fonts(verbose=False)

    s.doc.set_metadata({
        "title": "Zhillan Qisa Zhahiran - CV",
        "author": "Zhillan Qisa Zhahiran",
        "subject": "Curriculum Vitae",
        "keywords": "urban planning, GIS, spatial analysis, InSAR, land subsidence",
    })
    s.doc.save(OUT, garbage=4, deflate=True)
    return s.doc.page_count, BOTTOM - s.y


if __name__ == "__main__":
    pages, room = build()
    print("pages: %d" % pages)
    print("room left on last page: %.1f pt (%.1f lines)" % (room, room / LEAD))
    print("written: %s" % OUT)
