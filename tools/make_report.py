"""Typeset the reading copy from the chapter files. See tools/README.md.

This small renderer accepts only the Markdown conventions used by this
report. It checks the available space on each page before drawing it.
"""
import argparse
import posixpath
import re
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "reports" / "sensing-observing-perceiving"
REPO = "https://github.com/aaronhepi76-hue/Semantics-Philosophy-Constructs"
TITLE = "Sensing, observing and perceiving"
SANS, BOLD = 'NotoSans', 'NotoSansB'
SERIF, HEAVY, ITALIC = 'NotoSerif', 'NotoSerifB', 'NotoSerifI'
W, H = 614, 862
M = 53
COL = W - 2 * M
INK, TEAL, CORAL = '#142D38', '#056960', '#AD4938'
LIGHT, GREY, LINE = '#E9F3F0', '#44606A', '#CDDCD9'
WHITE, AQUA, PEACH = '#FFFFFF', '#86DBCC', '#FFB493'
START, END = H - 79, 96
SUBTITLES = [
    'A report, a subject and a history',
    'Range, feedback and why a contact moved before the next question',
    'A fresh reading, a saved one and the occasion each concerned',
    'Grouping, shared occurrence and the giving of reasons',
    'How an earlier observation supplies a later one with a subject',
    'Acquisition, transfer, reasoning and criticism',
    'What an acquired habit changes in our account of the three roles',
    'What to build first and what the result could establish',
    'A worked check, open claims and a guide to the sources'
]


def register_fonts(folder):
    for family in (SANS, SERIF):
        for role, file in [('', 'Regular'), ('B', 'Bold'), ('I', 'Italic'),
                           ('BI', 'BoldItalic')]:
            font = folder / f'{family}-{file}.ttf'
            pdfmetrics.registerFont(TTFont(family + role, str(font)))
        pdfmetrics.registerFontFamily(family, family, family + 'B',
                                      family + 'I', family + 'BI')


def chapters():
    number = 3
    files = sorted(BASE.glob('0?-*.md')) + [BASE / 'reading-notes.md']
    if len(files) != len(SUBTITLES):
        raise ValueError('Check the chapter list and contents descriptions')
    for path in files:
        intro, *sections = re.split(r'(?m)^## ', path.read_text(encoding='utf8'))
        heading = intro.splitlines()[0].removeprefix('# ')
        pages = []
        for section in sections:
            title, *body, links = section.strip().split('\n\n')
            if ' · [' not in links:
                raise ValueError(f'Missing source links in {title}')
            pages.append((number, title, body, links))
            number += 1
        yield heading, pages


def destination(rel):
    path, _, fragment = rel.partition('#')
    location = posixpath.normpath('reports/sensing-observing-perceiving/' + path)
    if location.startswith('../') or location.startswith('/'):
        raise ValueError(f'Outside this project: {rel}')
    kind = 'tree' if path.endswith('/') else 'blob'
    return f'{REPO}/{kind}/main/' + quote(location) + ('#' + fragment if fragment else '')


def markup(line):
    line = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', escape(line))
    return re.sub(r'\*(.+?)\*', r'<i>\1</i>', line)


def label(c, x, y, s, font=SANS, size=10, color=INK, right=False):
    c.setFillColor(colors.HexColor(color))
    c.setFont(font, size)
    (c.drawRightString if right else c.drawString)(x, y, s)


def rule(c, x, y, x2, y2, color=LINE, width=.7):
    c.setStrokeColor(colors.HexColor(color))
    c.setLineWidth(width)
    c.line(x, y, x2, y2)


def rectangle(c, x, y, w, h, color):
    c.setFillColor(colors.HexColor(color))
    c.rect(x, y, w, h, fill=1, stroke=0)


def paragraph(text, font, size, leading, color=INK):
    style = ParagraphStyle('type', fontName=font, fontSize=size,
                           textColor=colors.HexColor(color), leading=leading,
                           splitLongWords=0, allowWidows=0)
    return Paragraph(text, style)


def table(block, size):
    parts = [[v.strip() for v in line.strip('|').split('|')]
             for line in block.splitlines()]
    del parts[1]
    n = len(parts[0])
    if any(len(r) != n for r in parts):
        raise ValueError('Unequal table rows')
    fs = size * .853
    weights = []
    for i in range(n):
        lengths = [pdfmetrics.stringWidth(row[i], SANS if j else BOLD, fs)
                   for j, row in enumerate(parts)]
        weights.append((max(lengths) + 14)**.74)
    widths = [COL * a / sum(weights) for a in weights]
    # Give narrow columns enough room for a single complete word.
    required = [max(pdfmetrics.stringWidth(w, BOLD, fs)
                    for row in parts for w in row[i].split()) + 17 for i in range(n)]
    if sum(required) > COL:
        raise ValueError('Overlong table cells')
    extra = [max(0, a - b) for a, b in zip(widths, required)]
    if sum(extra):
        widths = [r + e * (COL - sum(required)) / sum(extra)
                  for r, e in zip(required, extra)]
    cells = [[paragraph(markup(v), SANS if j else BOLD, fs, 1.35 * fs,
                        INK if j else WHITE) for v in row]
             for j, row in enumerate(parts)]
    t = Table(cells, colWidths=widths)
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(TEAL)),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1),
         [colors.HexColor('#F3F8F7'), colors.HexColor('#E6F0ED')]),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), .44 * size),
        ('BOTTOMPADDING', (0, 0), (-1, -1), .46 * size),
        ('LINEBELOW', (0, -1), (-1, -1), .65, colors.HexColor(LINE))
    ]))
    return t


def layout(title, body, size, breathing):
    elements = []
    y = START

    def put(obj, indent=0, before=0, after=0, kind=''):
        nonlocal y
        y -= before
        width, height = obj.wrap(COL - indent, H)
        y -= height
        elements.append((obj, indent, y, height, kind))
        y -= after

    gap = size * breathing
    leading = size * (1.34 + .15 * breathing)
    tsize = min(25, size * 2.14)
    # Balance the lines of longer titles.
    if pdfmetrics.stringWidth(title, HEAVY, tsize) > COL:
        options = [(title[:i], title[i+1:]) for i, c in enumerate(title) if c == ' ']
        a, b = min(options, key=lambda lines: max(pdfmetrics.stringWidth(line, HEAVY, tsize)
                                                 for line in lines))
        title = a + '<br/>' + b
    put(paragraph(title, HEAVY, tsize, tsize * 1.22), after=gap + 6)
    for block in body:
        if block.startswith('|'):
            put(table(block, size), before=2, after=gap + 2)
        elif block.startswith('### '):
            put(paragraph(markup(block[4:]), BOLD, size * 1.03, leading, TEAL),
                before=1, after=gap * .46)
        elif block.startswith('> '):
            put(paragraph(markup(block[2:]), ITALIC, size * 1.04, leading + .7, TEAL),
                16, before=2, after=gap + 2, kind='quote')
        elif re.match(r'^(\d+\.|-)\s+', block):
            for line in block.splitlines():
                marker, text = line.split(' ', 1)
                put(paragraph(markup(text), SERIF, size, leading),
                    22, after=.6 * gap, kind=marker)
            y -= .4 * gap
        else:
            put(paragraph(markup(block), SERIF, size, leading), after=gap)
    return elements, elements[-1][2]


def footer(c, number, links):
    name, text = links.split(' · ', 1)
    items = re.findall(r'\[(.*?)\]\((.*?)\)', text)
    if len(items) != text.count(']('):
        raise ValueError('Unrecognised source link')
    rule(c, M, 78, W-M, 78)
    label(c, M, 60, name.strip('*').upper(), BOLD, 8.5, CORAL)
    first = M + max(97, pdfmetrics.stringWidth(name.strip('*').upper(), BOLD, 8.5) + 14)
    x, y = first, 60
    for i, (title, link) in enumerate(items):
        width = pdfmetrics.stringWidth(title, SANS, 9.3)
        if x + width > W - M:
            x, y = first, y - 14
        elif i:
            label(c, x - 12, y, '·', BOLD, 9.3, GREY)
        if y < 44 or x + width > W-M:
            raise ValueError('Too many source lines on ' + str(number))
        label(c, x, y, title, SANS, 9.3, TEAL)
        c.linkURL(destination(link), (x, y-3, x+width, y+9), thickness=0)
        x += width + 20
    label(c, M, 21, 'CONTENTS', BOLD, 8.4, TEAL)
    c.linkAbsolute('', 'contents', (M-2, 17, M+64, 31), thickness=0)
    label(c, M+75, 21, 'COMPUTATIONAL SEMANTICS   /   FABLE INQUIRY', SANS, 8.3, GREY)
    label(c, W-M, 21, f'{number:02}', BOLD, 10.4, INK, True)


def section(c, index, heading, position, count, data):
    number, title, body, links = data
    ref = f'p{number}'
    c.bookmarkPage(ref)
    if not position:
        c.addOutlineEntry(heading, ref, 0, closed=True)
    c.addOutlineEntry(title, ref, 1)
    label(c, M, H-43, f'{index+1:02}' if index < 8 else 'A', BOLD, 11, CORAL)
    label(c, M+29, H-43, heading, BOLD, 10.3, TEAL)
    for i in range(count):
        rectangle(c, W-M-13*(count-i)+2, H-42, 10, 3, TEAL if i <= position else LINE)
    rule(c, M, H-56, W-M, H-56)
    for size in (13.0, 12.8, 12.6, 12.4, 12.2, 12.0, 11.8, 11.6, 11.4, 11.2):
        body_layout, y = layout(title, body, size, .77)
        if y >= END:
            break
    if y < END:
        raise ValueError(f'Page {number} exceeds area by {END-y} points')
    for spacing in (.84, .92, 1.02, 1.13):
        test, bottom = layout(title, body, size, spacing)
        if bottom < END + 4:
            break
        body_layout, y = test, bottom
    for item, indent, baseline, height, kind in body_layout:
        if kind == 'quote':
            rule(c, M+2, baseline+1, M+2, baseline+height-1, CORAL, 2.4)
        elif kind:
            label(c, M+2, baseline+height-size, kind, BOLD, size * .91, CORAL)
        item.drawOn(c, M + indent, baseline)
    footer(c, number, links)
    print(f'{number:2}    {size:4.1f}pt    {y-END:3.0f}pt spare    {title}')
    c.showPage()


def cover(c):
    c.bookmarkPage('cover')
    c.addOutlineEntry('Cover', 'cover', 0)
    rectangle(c, 0, 0, W, H, INK)
    label(c, M, 799, 'COMPUTATIONAL SEMANTICS    /    FABLE INQUIRY', BOLD, 10, AQUA)
    rule(c, M, 781, W-M, 781, '#50727A')
    for i, line in enumerate(('Sensing,', 'observing', 'and perceiving')):
        label(c, M-2, 690-64*i, line, HEAVY, 49, WHITE)
    label(c, M, 496, 'What an observation can be about, how it gets a history,',
          SANS, 14.8, WHITE)
    label(c, M, 472, 'and what Ada would still have to learn', SANS, 14.8, WHITE)
    # The two earlier means in the opening comparison, with a common last reading.
    xs = [M+26, M+178, M+330, W-M-26]
    for j in (1, 2, 3):
        y = 275 + (j-2)*59
        rule(c, M+16, y, W-M, y, '#34545D')
        label(c, M, y-3.7, str(j), BOLD, 10, AQUA)
    for direction, color in ((1, AQUA), (-1, PEACH)):
        path = c.beginPath()
        path.moveTo(xs[0], 275 + direction*59)
        path.curveTo(xs[0]+67, 275+direction*59, xs[1]-60, 275, xs[1], 275)
        c.setStrokeColor(colors.HexColor(color))
        c.setLineWidth(2.2)
        c.drawPath(path)
        c.setFillColor(colors.HexColor(color))
        c.circle(xs[0], 275+direction*59, 5.8, fill=1, stroke=0)
    rule(c, xs[1], 275, xs[-1], 275, WHITE, 2.2)
    for i in range(1, 4):
        c.setFillColor(colors.HexColor(INK))
        c.setStrokeColor(colors.HexColor(WHITE))
        c.setLineWidth(2.3)
        c.circle(xs[i], 275, 5.6, fill=1, stroke=1)
    c.circle(xs[-1], 275, 10.8, fill=0, stroke=1)
    label(c, xs[0]-13, 183, 'EARLIER READINGS', BOLD, 8.8, AQUA)
    label(c, xs[-1]+13, 183, 'NOW', BOLD, 8.8, WHITE, True)
    label(c, M, 133, 'The same 2 can be an increase or a decrease.', ITALIC, 15, WHITE)
    label(c, M, 109, 'Which past belongs to the thing being observed?', ITALIC, 15, WHITE)
    rule(c, M, 79, W-M, 79, '#50727A')
    label(c, M, 48, 'RESEARCH SYNTHESIS    /    EDITION 2    /    27 DECEMBER 2026', BOLD, 9.5, AQUA)
    label(c, W-M, 48, 'CONTENTS    >', BOLD, 9.5, WHITE, True)
    c.linkAbsolute('', 'contents', (W-M-79, 40, W-M+2, 62), thickness=0)
    c.showPage()


def contents(c, chapters):
    c.bookmarkPage('contents')
    c.addOutlineEntry('Contents', 'contents', 0)
    label(c, M, H-46, 'FABLE INQUIRY    /    RESEARCH SYNTHESIS', BOLD, 9.0, TEAL)
    label(c, M-1, 756, 'Where to begin', HEAVY, 31)
    label(c, M, 718, 'Read the argument in order, or go directly to the question you have in mind.',
          SANS, 11.6, GREY)
    label(c, M, 699, 'Each title opens its chapter. Source links are at the foot of each page.',
          SANS, 11.6, GREY)
    pages_by_title = {page[1]: page[0] for _, sections in chapters for page in sections}
    for x, topic, title in (
            (M, 'New in edition 2    /    The experiment', 'Can using a reading change what reaches Ada next?'),
            (M + 287, 'What changes in the theory', 'What changes when a habit affects sensing?')):
        number = pages_by_title[title]
        text = f'{topic}    >    {number}'
        label(c, x, 676, text, BOLD, 10.4, TEAL)
        c.linkAbsolute('', f'p{number}', (x-2, 671, x+pdfmetrics.stringWidth(text, BOLD, 10.4)+2, 688),
                       thickness=0)
    for index, ((heading, pages), subtitle) in enumerate(zip(chapters, SUBTITLES)):
        y = 637 - 61*index
        rule(c, M, y+25, W-M, y+25)
        label(c, M, y, f'{index+1:02}' if index < 8 else 'A', BOLD, 11, CORAL)
        label(c, M+32, y, heading, HEAVY, 14.1)
        label(c, M+32, y-19, subtitle, SANS, 10.25, GREY)
        start = pages[0][0]
        label(c, W-M, y, f'{start:02}', BOLD, 12, TEAL, True)
        c.linkAbsolute('', f'p{start}', (M-1, y-27, W-M, y+20), thickness=0)
    rule(c, M, 113, W-M, 113)
    label(c, M, 81, 'How to read the studies', BOLD, 11.0, TEAL)
    label(c, M, 62, 'Distinguish what was given, what the recipient did before the outcome,', SANS, 10.8)
    label(c, M, 45, 'and what an investigator could infer afterwards.', SANS, 10.8)
    label(c, W-M, 21, '02', BOLD, 10.4, INK, True)
    c.showPage()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fonts', type=Path, default=Path('/usr/share/fonts/truetype/noto'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    register_fonts(args.fonts)
    book = list(chapters())
    c = canvas.Canvas(str(args.output), pagesize=(W, H), pageCompression=1, invariant=1)
    c.setTitle(TITLE)
    c.setAuthor('Computational Semantics and Fable Inquiry')
    c.setSubject('What an observation can be about and how a learner can use it again')
    cover(c)
    contents(c, book)
    for index, (heading, pages) in enumerate(book):
        for position, page in enumerate(pages):
            section(c, index, heading, position, len(pages), page)
    c.save()
    print(f'Created {book[-1][1][-1][0]} pages')


if __name__ == '__main__':
    main()
