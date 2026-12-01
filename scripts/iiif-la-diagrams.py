"""Generate the simplified IIIF / Linked Art diagrams for md/iiif-loud-cas-alis-dl.md.

Usage: python3 scripts/iiif-la-diagrams.py assets
"""
import sys
from html import escape

OUT = sys.argv[1]

C = {
    "actor": "#FFBDCA", "object": "#E1BA9C", "info": "#fffa40", "type": "#FAB565",
    "event": "#96e0f6", "timespan": "#ddfffe", "place": "#aff090", "name": "#FEF3BA",
    "digital": "#cfe8ff", "service": "#a9cdf2", "literal": "#f4f4ea", "auth": "#ffffff",
    "coll": "#eaffea", "manifest": "#e3e3e3", "range": "#9fdcaa", "canvas": "#fde0e0",
    "anno": "#fff1b8", "content": "#d0f4ff",
}

STYLE = """
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="#555"/>
  </marker>
  <style>
    .box { stroke: #333; stroke-width: 1.5; }
    .t { font-size: 18px; font-weight: 600; fill: #111; text-anchor: middle; }
    .c { font-size: 13.5px; fill: #444; text-anchor: middle; font-family: ui-monospace, 'SFMono-Regular', Menlo, monospace; }
    .edge { stroke: #555; stroke-width: 2; fill: none; marker-end: url(#arrow); }
    .dashed { stroke-dasharray: 7 5; }
    .lbl { font-size: 14.5px; fill: #222; }
    .prop { font-size: 12.5px; fill: #666; font-family: ui-monospace, 'SFMono-Regular', Menlo, monospace; }
    .pl { font-size: 14.5px; fill: #222; font-family: ui-monospace, 'SFMono-Regular', Menlo, monospace; }
    .mid { text-anchor: middle; }
    .start { text-anchor: start; }
    .end { text-anchor: end; }
    .note { font-size: 15px; fill: #333; }
    .head { font-size: 20px; font-weight: 700; fill: #111; }
  </style>
</defs>
"""


class Svg:
    def __init__(self, w, h, comment):
        self.w, self.h = w, h
        self.parts = [f"<!-- {comment} -->"]

    def box(self, x, y, w, h, title, sub=None, color="#fff", dashed=False, rx=16, tsize=None):
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        self.parts.append(f'<rect class="box" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{color}"{dash}/>')
        cx = x + w / 2
        style = f' style="font-size:{tsize}px"' if tsize else ""
        if sub:
            self.parts.append(f'<text class="t" x="{cx}" y="{y + h / 2 - 4}"{style}>{escape(title)}</text>')
            self.parts.append(f'<text class="c" x="{cx}" y="{y + h / 2 + 17}">{escape(sub)}</text>')
        else:
            self.parts.append(f'<text class="t" x="{cx}" y="{y + h / 2 + 6}"{style}>{escape(title)}</text>')
        return (x, y, w, h)

    def edge(self, pts, label=None, prop=None, at=None, anchor="mid", dashed=False):
        d = "M" + " L".join(f"{px},{py}" for px, py in pts)
        cls = "edge dashed" if dashed else "edge"
        self.parts.append(f'<path class="{cls}" d="{d}"/>')
        if at:
            lx, ly = at
            if prop:
                self.parts.append(f'<text class="pl {anchor}" x="{lx}" y="{ly + 8}">{escape(prop)}</text>')
            elif label:
                self.parts.append(f'<text class="lbl {anchor}" x="{lx}" y="{ly + 8}">{escape(label)}</text>')

    def text(self, x, y, s, cls="note", anchor="start"):
        self.parts.append(f'<text class="{cls} {anchor}" x="{x}" y="{y}">{escape(s)}</text>')

    def raw(self, s):
        self.parts.append(s)

    def save(self, name):
        body = "\n  ".join(self.parts)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'font-family="system-ui, -apple-system, \'Segoe UI\', Roboto, sans-serif">\n{STYLE}\n  {body}\n</svg>\n')
        with open(f"{OUT}/{name}", "w") as f:
            f.write(svg)


# ---------------------------------------------------------------- 2. Presentation API model with 4.0 containers
s = Svg(1140, 650, "IIIF Presentation API resources with the Kaiser example and the 4.0 containers")
X, W, H = 30, 250, 64
rows = {"coll": 30, "man": 140, "cont": 290, "anno": 450, "content": 560}
s.box(X, rows["coll"], W, H, "Collection", None, C["coll"])
s.box(X, rows["man"], W, H, "Manifest", None, C["manifest"])
s.box(X, rows["anno"], W, H, "Annotation", "motivation : painting", C["anno"])
s.box(X, rows["content"], W, H, "Content", "image, audio, video, 3D", C["content"])
# container box with three chips
s.raw(f'<rect class="box" x="{X}" y="{rows["cont"]}" width="{W}" height="112" rx="16" fill="{C["canvas"]}"/>')
s.raw(f'<text class="t" x="{X + W / 2}" y="{rows["cont"] + 28}">Container</text>')
chips = [("Canvas", X + 10, "#ffffff"), ("Timeline", X + 92, "#ffffff"), ("Scene", X + 174, "#ffffff")]
for t, cx, col in chips:
    s.raw(f'<rect x="{cx}" y="{rows["cont"] + 42}" width="70" height="30" rx="8" fill="{col}" stroke="#333"/>')
    s.raw(f'<text class="c" x="{cx + 35}" y="{rows["cont"] + 62}" style="font-size:12.5px">{t}</text>')
    s.raw(f'<text class="prop mid" x="{cx + 35}" y="{rows["cont"] + 94}">{"since 2.1" if t == "Canvas" else "4.0"}</text>')
# self loop on collection
s.raw(f'<path class="edge" d="M{X + W - 60},{rows["coll"]} C{X + W - 60},{rows["coll"] - 24} {X + W + 30},{rows["coll"] - 18} {X + W + 2},{rows["coll"] + 26}"/>')
cx = X + W / 2
s.edge([(cx, rows["coll"] + H), (cx, rows["man"] - 2)], None, "items", (cx + 10, rows["coll"] + H + 22), "start")
s.edge([(cx, rows["man"] + H), (cx, rows["cont"] - 2)], None, "items", (cx + 10, rows["man"] + H + 32), "start")
s.edge([(cx, rows["cont"] + 112), (cx, rows["anno"] - 2)], None, "via AnnotationPage", (cx + 10, rows["cont"] + 134), "start")
s.edge([(cx, rows["anno"] + H), (cx, rows["content"] - 2)], None, "body", (cx + 10, rows["anno"] + H + 22), "start")
# Range branch
RX, RW = 340, 200
s.box(RX, 200, RW, H, "Range", "structures", C["range"])
s.edge([(X + W, rows["man"] + 40), (RX + 30, rows["man"] + 40), (RX + 30, 198)])
s.edge([(RX + RW / 2, 200 + H), (RX + RW / 2, rows["cont"] + 56), (X + W + 2, rows["cont"] + 56)], dashed=True)
s.text(RX + RW / 2 + 8, 310, "groups", "lbl", "start")
# examples column
EX = 600
s.raw(f'<line x1="{EX - 20}" y1="20" x2="{EX - 20}" y2="630" stroke="#ccc" stroke-width="1.5"/>')
s.text(EX, 22, "Example: Isabelle Kaiser, Sous les étoiles", "prop")
ex = [
    (rows["coll"], "Resources about Isabelle Kaiser", "e.g. gathered from several institutions"),
    (rows["man"], "Sous les étoiles (e-rara)", ".../i3f/v20/30561631/manifest"),
    (210, "Vorderdeckel, Titelblatt, Pélerinage,", "L'oasis, Cloches lointaines... (10 Ranges)"),
    (rows["cont"] + 20, "168 Canvases: one page = one Canvas", "Timeline: a sound recording; Scene: a 3D object"),
    (rows["anno"], "\"paints\" the page image onto the Canvas", "one annotation per Canvas"),
    (rows["content"], "the page image, served by the Image API", ".../i3f/v20/30561632"),
]
for y, a, b in ex:
    s.text(EX, y + 28, a, "lbl")
    s.text(EX, y + 50, b, "prop")
s.save("iiif-presentation-kaiser.svg")

# ---------------------------------------------------------------- 3. Linked Art <-> IIIF on the Kaiser copy
s = Svg(1160, 520, "Linked Art description of the Kaiser copy linked to its IIIF Manifest and Image service")
BW, BH = 220, 72
hmo = s.box(20, 214, BW, BH, "ZB copy", "HumanMadeObject", C["object"])
lo = s.box(300, 50, 200, BH, "Manifest text", "LinguisticObject", C["info"])
man = s.box(660, 50, 200, BH, "IIIF Manifest", "DigitalObject", C["digital"])
vi = s.box(300, 360, 200, BH, "Page image", "VisualItem", C["info"])
img = s.box(660, 360, 200, BH, "Digital image", "DigitalObject", C["digital"])
svc = s.box(950, 360, 195, BH, "Image API service", "DigitalService", C["service"])
# chips
def chip(x, y, w, t, sub):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="48" rx="8" fill="{C["literal"]}" stroke="#999"/>')
    s.raw(f'<text class="prop mid" x="{x + w / 2}" y="{y + 19}">{escape(sub)}</text>')
    s.raw(f'<text class="lbl mid" x="{x + w / 2}" y="{y + 39}" style="font-size:13.5px">{escape(t)}</text>')
chip(905, 20, 240, "e-rara.ch/i3f/v20/30561631/manifest", "access_point")
chip(905, 84, 240, "IIIF Presentation API", "conforms_to")
s.edge([(860, 74), (903, 50)])
s.edge([(860, 100), (903, 106)])
chip(905, 250, 240, "e-rara.ch/i3f/v20/30561632", "access_point")
s.edge([(1047, 360), (1047, 300)])
chip(905, 462, 240, "IIIF Image API", "conforms_to")
s.edge([(1035, 432), (1035, 460)])
# edges
s.edge([(130, 214), (130, 86), (298, 86)], None, "subject_of", (140, 150), "start")
s.edge([(500, 86), (658, 86)], None, "digitally_carried_by", (579, 32), "mid")
s.edge([(130, 286), (130, 396), (298, 396)], None, "representation", (140, 330), "start")
s.edge([(500, 396), (658, 396)], None, "digitally_shown_by", (579, 338), "mid")
s.edge([(860, 396), (948, 396)])
s.text(904, 346, "digitally_available_via", "pl", "mid")
s.edge([(720, 122), (720, 250), (242, 250)], dashed=True)
s.text(420, 240, "seeAlso (from the IIIF Manifest)", "lbl", "start")
s.save("la-iiif-kaiser.svg")

# ---------------------------------------------------------------- 4. Fragments next to JSON snippets
def fragment_person():
    s = Svg(580, 600, "Fragment: Linked Art Person (Isabelle Kaiser)")
    s.box(160, 20, 220, 70, "Isabelle Kaiser", "Person", C["actor"])
    s.box(10, 175, 190, 64, "Isabelle Kaiser", "Name", C["name"])
    s.box(10, 300, 190, 56, "Primary Name", None, C["type"], tsize=16)
    s.box(340, 150, 190, 56, "Wikidata Q118108", None, C["auth"], dashed=True, tsize=16)
    s.box(340, 220, 190, 56, "GND 116026650", None, C["auth"], dashed=True, tsize=16)
    s.box(250, 380, 150, 64, "Birth", None, C["event"])
    s.box(150, 520, 190, 64, "1866-10-01/02", "TimeSpan", C["timespan"], tsize=16)
    s.box(360, 520, 170, 64, "Beckenried", "Place", C["place"])
    s.edge([(200, 90), (105, 173)], None, "identified_by", (40, 128), "start")
    s.edge([(105, 239), (105, 298)], None, "classified_as", (115, 265), "start")
    s.raw('<path class="edge" d="M380,40 L560,40 L560,248 L532,248"/>')
    s.edge([(560, 178), (532, 178)])
    s.text(400, 78, "equivalent", "pl")
    s.edge([(290, 90), (325, 378)], None, "born", (298, 250), "end")
    s.edge([(300, 444), (250, 518)], None, "timespan", (262, 478), "end")
    s.edge([(350, 444), (440, 518)], None, "took_place_at", (408, 478), "start")
    s.save("la-frag-person.svg")


def fragment_text():
    s = Svg(540, 560, "Fragment: Linked Art LinguisticObject (Sous les étoiles)")
    s.box(150, 20, 240, 70, "Sous les étoiles", "LinguisticObject", C["info"])
    s.box(10, 200, 160, 56, "Poetry", None, C["type"])
    s.box(190, 200, 160, 56, "French", None, C["type"])
    s.box(370, 200, 160, 64, "Creation", None, C["event"])
    s.box(350, 400, 180, 70, "Isabelle Kaiser", "Person", C["actor"])
    s.edge([(200, 90), (90, 198)], None, "classified_as", (20, 140), "start")
    s.edge([(270, 90), (270, 198)], None, "language", (280, 150), "start")
    s.edge([(350, 90), (450, 198)], None, "created_by", (420, 130), "start")
    s.edge([(450, 264), (450, 398)], None, "carried_out_by", (440, 330), "end")
    s.save("la-frag-text.svg")


def fragment_object():
    s = Svg(580, 560, "Fragment: Linked Art HumanMadeObject (ZB copy)")
    s.box(190, 20, 240, 70, "ZB copy", "HumanMadeObject", C["object"])
    s.box(50, 190, 150, 56, "Book", None, C["type"])
    s.box(215, 190, 170, 64, "CFM K 955", "Identifier", C["name"])
    s.box(215, 330, 170, 56, "Call number", None, C["type"], tsize=16)
    s.box(400, 190, 170, 64, "ZB Zürich", "Group", C["actor"])
    s.box(150, 470, 320, 70, "Sous les étoiles", "LinguisticObject", C["info"])
    s.edge([(230, 90), (125, 188)], None, "classified_as", (168, 130), "end")
    s.edge([(300, 90), (300, 188)], None, "identified_by", (308, 140), "start")
    s.edge([(300, 254), (300, 328)], None, "classified_as", (308, 288), "start")
    s.edge([(390, 90), (485, 188)], None, "current_owner", (450, 125), "start")
    s.edge([(190, 55), (20, 55), (20, 505), (148, 505)])
    s.text(28, 330, "carries", "pl")
    s.save("la-frag-object.svg")


def fragment_la2iiif():
    s = Svg(540, 600, "Fragment: Linked Art to IIIF Manifest")
    s.box(150, 20, 240, 70, "ZB copy", "HumanMadeObject", C["object"])
    s.box(150, 170, 240, 70, "Manifest text", "LinguisticObject", C["info"])
    s.box(150, 320, 240, 70, "IIIF Manifest", "DigitalObject", C["digital"])
    for i, (sub, t) in enumerate([("access_point", ".../30561631/manifest"), ("conforms_to", "IIIF Presentation API"),
                                  ("format", "Presentation 2")]):
        x = 10 + i * 178
        s.raw(f'<rect x="{x}" y="480" width="168" height="54" rx="8" fill="{C["literal"]}" stroke="#999"/>')
        s.raw(f'<text class="prop mid" x="{x + 84}" y="{500}">{escape(sub)}</text>')
        s.raw(f'<text class="lbl mid" x="{x + 84}" y="{521}" style="font-size:12.5px">{escape(t)}</text>')
        s.edge([(270, 390), (x + 84, 478)])
    s.edge([(270, 90), (270, 168)], None, "subject_of", (280, 125), "start")
    s.edge([(270, 240), (270, 318)], None, "digitally_carried_by", (280, 275), "start")
    s.save("la-frag-la2iiif.svg")


def fragment_iiif2la():
    s = Svg(540, 560, "Fragment: IIIF Manifest to Linked Art")
    s.box(150, 20, 240, 70, "IIIF Manifest", "Manifest (3.0)", C["manifest"])
    s.box(130, 200, 280, 80, "Linked Art description", "Dataset", C["digital"])
    s.raw(f'<rect x="20" y="330" width="230" height="54" rx="8" fill="{C["literal"]}" stroke="#999"/>')
    s.raw('<text class="prop mid" x="135" y="350">format</text>')
    s.raw('<text class="lbl mid" x="135" y="371" style="font-size:13.5px">application/ld+json</text>')
    s.raw(f'<rect x="290" y="330" width="230" height="54" rx="8" fill="{C["literal"]}" stroke="#999"/>')
    s.raw('<text class="prop mid" x="405" y="350">profile</text>')
    s.raw('<text class="lbl mid" x="405" y="371" style="font-size:13.5px">linked.art/ns/terms</text>')
    s.box(150, 460, 240, 70, "ZB copy", "HumanMadeObject", C["object"])
    s.edge([(270, 90), (270, 198)], None, "seeAlso", (280, 140), "start")
    s.edge([(220, 280), (135, 328)])
    s.edge([(320, 280), (405, 328)])
    s.edge([(270, 280), (270, 458)], dashed=True)
    s.text(278, 430, "describes", "lbl")
    s.save("la-frag-iiif2la.svg")


def overview():
    s = Svg(1180, 480, "Simplified Linked Art graph of the Kaiser example (book, text, person, IIIF Manifest)")
    s.box(20, 40, 210, 76, "Wikidata · GND", "Q118108 · 116026650", C["auth"], dashed=True)
    s.box(640, 40, 210, 76, "ZB Zürich", "Group", C["actor"])
    s.box(20, 212, 210, 76, "Isabelle Kaiser", "Person", C["actor"])
    s.box(330, 212, 210, 76, "Sous les étoiles", "LinguisticObject", C["info"])
    s.box(640, 212, 210, 76, "ZB copy", "HumanMadeObject", C["object"])
    s.box(950, 212, 210, 76, "IIIF Manifest", "DigitalObject", C["digital"])
    s.box(20, 384, 210, 76, "Beckenried", "1866 – 1925", C["event"])
    s.box(330, 384, 210, 76, "Poetry · French", "Getty AAT", C["type"])
    s.box(640, 384, 210, 76, "Book · CFM K 955", "Getty AAT · call number", C["type"])
    s.edge([(330, 250), (232, 250)], None, "created_by", (281, 236), "mid")
    s.edge([(640, 250), (542, 250)], None, "carries", (591, 236), "mid")
    s.edge([(850, 232), (948, 232)], None, "subject_of", (899, 214), "mid")
    s.edge([(950, 272), (852, 272)], None, "seeAlso", (901, 296), "mid", dashed=True)
    s.text(901, 316, "(IIIF)", "prop", "mid")
    s.edge([(125, 212), (125, 118)], None, "equivalent", (135, 162), "start")
    s.edge([(745, 212), (745, 118)], None, "current_owner", (755, 162), "start")
    s.edge([(125, 288), (125, 382)], None, "born, died", (135, 334), "start")
    s.edge([(435, 288), (435, 382)], None, "classified_as, language", (445, 334), "start")
    s.edge([(745, 288), (745, 382)], None, "classified_as, identified_by", (755, 334), "start")
    s.save("la-kaiser-graph.svg")


overview()
fragment_person()
fragment_text()
fragment_object()
fragment_la2iiif()
fragment_iiif2la()

def fragment_manifest():
    s = Svg(580, 520, "Fragment: the Kaiser IIIF Manifest (Presentation API 2.1) and its main properties")
    s.box(10, 214, 190, 84, "Sous les étoiles", "sc:Manifest (2.1)", C["manifest"])
    s.raw('<path class="edge" d="M200,256 L232,256" style="marker-end:none"/>')
    s.raw('<line x1="232" y1="44" x2="232" y2="472" stroke="#555" stroke-width="2"/>')

    def child(y, h, prop, lines, col, dashed=False, warn=False):
        if warn:
            # declared but not working: amber connector and frame, warning sign
            s.raw(f'<path d="M232,{y + 24} L254,{y + 24}" stroke="#d97706" stroke-width="2.5" fill="none"/>')
            s.raw(f'<path d="M252,{y + 18} L260,{y + 24} L252,{y + 30} z" fill="#d97706"/>')
            s.raw(f'<rect x="260" y="{y}" width="300" height="{h}" rx="12" fill="#fff4e0" stroke="#d97706" stroke-width="2.5"/>')
            tx, ty = 528, y + 10
            s.raw(f'<path d="M{tx},{ty} L{tx + 22},{ty + 38} L{tx - 22},{ty + 38} z" fill="#f59e0b" stroke="#b45309" stroke-width="1.5" stroke-linejoin="round"/>')
            s.raw(f'<text x="{tx}" y="{ty + 33}" text-anchor="middle" style="font-size:22px;font-weight:800;fill:#3b2500">!</text>')
        else:
            s.edge([(232, y + 24), (258, y + 24)])
            dash = ' stroke-dasharray="6 4"' if dashed else ""
            s.raw(f'<rect class="box" x="260" y="{y}" width="300" height="{h}" rx="12" fill="{col}"{dash}/>')
        s.raw(f'<text class="prop start" x="276" y="{y + 22}">{escape(prop)}</text>')
        for i, t in enumerate(lines):
            s.raw(f'<text class="lbl start" x="276" y="{y + 46 + i * 21}">{escape(t)}</text>')

    child(20, 150, "metadata (label / value)", ["Titel", "Autor, Beteiligte", "Impressum",
                                                 "Besitzende Institution", "DOI"], C["literal"])
    child(186, 58, "attribution", ["e-rara, the platform for digitized..."], C["literal"])
    child(260, 78, "seeAlso", ["METS record", "application/xml"], C["digital"])
    child(354, 78, "service", ["Content Search API 1.0", "declared, but does not work"], None, warn=True)
    child(448, 58, "license", ["missing: no machine-readable rights"], "#ffffff", dashed=True)
    s.save("iiif-frag-manifest.svg")


def fragment_ranges():
    s = Svg(640, 600, "Fragment: the Kaiser table of contents as IIIF Ranges (structures)")
    s.box(20, 15, 300, 70, "Table of Contents", "sc:Range · viewingHint: top", C["range"])
    ranges = [("Vorderdeckel", 4), ("Titelblatt", 4), ("Dédicace: A ma mère", 4), ("Sous les étoiles", 4),
              ("Pélerinage", 34), ("L'oasis", 20), ("Cloches lointaines", 50), ("Après le naufrage", 40),
              ("Inhaltsverzeichnis", 6), ("Rückdeckel", 2)]
    s.raw('<line x1="50" y1="85" x2="50" y2="558" stroke="#555" stroke-width="2"/>')
    s.text(58, 112, "ranges", "pl")
    for i, (t, n) in enumerate(ranges):
        y = 126 + i * 46
        s.edge([(50, y + 18), (78, y + 18)])
        s.raw(f'<rect class="box" x="80" y="{y}" width="260" height="36" rx="10" fill="{C["range"]}" style="fill-opacity:.55"/>')
        s.raw(f'<text class="lbl start" x="94" y="{y + 23}" style="font-weight:600">{escape(t)}</text>')
        s.raw(f'<text class="prop end" x="330" y="{y + 23}">{n}</text>')
    # canvases of the first range
    s.edge([(340, 144), (438, 144)])
    s.text(350, 134, "canvases", "pl")
    for i in range(4):
        x = 442 + i * 46
        s.raw(f'<rect x="{x}" y="112" width="36" height="52" rx="3" fill="{C["canvas"]}" stroke="#333"/>')
        s.raw(f'<text class="prop mid" x="{x + 18}" y="182">[{i + 1}]</text>')
    s.text(442, 214, "4 Canvases (pages)", "lbl")
    s.text(442, 240, "168 Canvases in all", "prop")
    s.save("iiif-frag-ranges.svg")


fragment_manifest()
fragment_ranges()
print("done")
