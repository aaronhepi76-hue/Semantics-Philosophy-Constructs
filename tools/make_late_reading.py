"""Typeset the timing study, following the design of make_illusions.py, using ReportLab and Noto. No network access."""
import html
from pathlib import Path
import re
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1] / "reports/late-reading"
FONT = Path("/usr/share/fonts/truetype/noto")
for name in ("Sans", "Serif"):
    for style in ("Regular", "Bold"):
        pdfmetrics.registerFont(TTFont(name+style, FONT / f"Noto{name}-{style}.ttf"))
    pdfmetrics.registerFontFamily(name+"Regular", normal=name+"Regular", bold=name+"Bold")
INK, TEAL, DARK, MUTED, LIGHT, SEA, RUST = [
    colors.HexColor("#"+c) for c in ("132731", "006969", "113843","425963","F4F7F7","E4F3F0","994725")]
WIDTH, HEIGHT = A4
X = 46
W = WIDTH - 2*X
sections = ["TWO OPENINGS", "PREDICTION", "ORIGINAL RECORDS",
            "A LIMIT ON ACCESS", "PAIRING", "A COMMON AGE",
            "CHANGING THE GAP", "PINKER", "THEORY"]

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'\[(.*?)\]\((https://[^)]+)\)', r'<link href="\2" color="#006969"><u>\1</u></link>', s)


def text(s, face, size, color=INK, space=1.36):
    st = ParagraphStyle("paper",fontName=face, fontSize=size,leading=size*space,
                        textColor=color, splitLongWords=0, spaceAfter=0)
    return Paragraph(inline(s), st)


def table(block, scale):
    records = [[x.strip() for x in row.split('|')[1:-1]] for row in block.splitlines()]
    data = records[:1]+records[2:]
    widths = {
        'Tick': [.105,.542,.353],
        'Pulse takes': [.18,.32,.50],
        'Change in case 0589': [.393,.276,.331],
        'Outside history': [.416,.282,.302],
        'Earlier examples': [.342,.178,.178,.147,.155],
        'Example': [.147,.169,.338,.346],
        'Journey': [.17,.275,.307,.248],
    }[data[0][0]]
    assert abs(sum(widths)-1)<.0001 and all(len(r)==len(widths) for r in data)
    elements = []
    for i, record in enumerate(data):
        el = [text(c, "SansBold" if i == 0 or j == 0 else "SansRegular",
                   (9.7 if not i else 10.4)*scale, colors.white if not i else INK, 1.24)
              for j,c in enumerate(record)]
        elements.append(el)
    obj = Table(elements, colWidths=[w*W for w in widths])
    obj.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),DARK),
                             ("ROWBACKGROUNDS",(0,1),(-1,-1),[LIGHT,SEA]),
                             ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                             ("LEFTPADDING",(0,0),(-1,-1),7.5),
                             ("RIGHTPADDING",(0,0),(-1,-1),5),
                             ("TOPPADDING",(0,0),(-1,-1),5.6*scale),
                             ("BOTTOMPADDING",(0,0),(-1,-1),5.6*scale)]))
    return obj


def layout(body, size):
    pieces = []
    for part in body.strip().split("\n\n"):
        s = part.strip()
        if not s:
            continue
        if s.startswith("### "):
            pieces.append(("h",text(s[4:],"SansBold",size+1.35,TEAL,1.22)))
        elif s.startswith("Note | "):
            pieces.append(("note",text(s[7:],"SansRegular",9.05,MUTED,1.31)))
        elif s.startswith("> "):
            pieces.append(("quote",text(s[2:],"SerifBold",size-.12,DARK,1.37)))
        elif s.startswith("| "):
            pieces.append(("table", table(s, min(1.05,size/11.5))))
        elif s.startswith("1. "):
            for row in s.splitlines():
                pieces.append((row[0], text(row[3:], "SansRegular",size-.2,INK,1.33)))
        else:
            pieces.append(("paragraph",text(s,"SerifRegular",size,INK,1.4)))
    built = []
    for tag, obj in pieces:
        offset = 15 if tag == "quote" else 23 if tag.isnumeric() else 0
        width = W-2*offset if tag == "quote" else W-offset
        h = obj.wrap(width,HEIGHT)[1]
        pad = 10 if tag=="quote" else 0
        pre = {"h":4, "quote":1, "table":1, "note":1}.get(tag,0)
        post = 5 if tag.isnumeric() or tag=="h" else 9
        built.append((tag, obj, offset, h, pad, pre, post))
    return built, sum(h+2*pad+pre+post for _,_,_,h,pad,pre,post in built)-built[-1][-1]


def generate():
    copy = (ROOT / "README.md").read_text(encoding="utf8").strip()
    title = copy.splitlines()[0][2:]
    pages = re.split(r"\n## ",copy)[1:]
    assert len(pages)==len(sections)
    pdf = canvas.Canvas(str(ROOT / "Which-opening.pdf"), pagesize=A4,
                        pageCompression=1, invariant=1)
    pdf.setTitle(title)
    pdf.setAuthor("Computational Semantics and Fable Inquiry")
    pdf.setSubject("When a correct reading is used for the wrong sampling occasion")
    def label(x,y,words,face="SansBold",size=9.2,color=DARK,right=False):
        pdf.setFillColor(color)
        pdf.setFont(face,size)
        method = pdf.drawRightString if right else pdf.drawString
        method(x,y,words)
    for ix, section in enumerate(pages):
        number = ix+1
        heading, body = section.split("\n",1)
        pdf.bookmarkPage(str(number))
        pdf.addOutlineEntry(heading,str(number))
        label(X,HEIGHT-36,"FABLE INQUIRY",color=TEAL)
        label(WIDTH-X,HEIGHT-36,f"{number:02d}    /    {sections[ix]}",color=MUTED,right=True)
        pdf.setFillColor(DARK)
        pdf.rect(X,HEIGHT-48,W,1.1,stroke=0,fill=1)
        pdf.setFillColor(TEAL)
        pdf.rect(X,HEIGHT-48,54,3.0,stroke=0,fill=1)
        est = pdfmetrics.stringWidth(heading, "SerifBold", 24)
        label(X,HEIGHT-88,heading,"SerifBold",min(24,24*W/est))
        top = HEIGHT-109
        available = top-64
        for step in range(31):
            size = 13.3 - step*.08
            blocks, used = layout(body,size)
            if used <= available:
                break
        if used>available or size<9.7:
            raise ValueError((heading, used, size))
        print(number, heading, "body",round(size,2),"space left",round(available-used,2))
        extra = min(3.25, (available-used)/max(1,len(blocks)-1))
        y = top
        for tag,obj,left,h,pad,pre,post in blocks:
            y -= pre
            if tag == "quote":
                pdf.setFillColor(SEA)
                pdf.rect(X,y-h-2*pad,W,h+2*pad,fill=1,stroke=0)
                pdf.setFillColor(TEAL)
                pdf.rect(X,y-h-2*pad,3,h+2*pad,fill=1,stroke=0)
            if tag.isnumeric():
                label(X+2,y-size+1,tag,"SansBold",size,TEAL)
            obj.drawOn(pdf,X+left,y-pad-h)
            y -= h+2*pad+post+extra
        pdf.setStrokeColor(colors.HexColor("#B5C8C8"))
        pdf.setLineWidth(.55)
        pdf.line(X,46,WIDTH-X,46)
        label(X,27,title,"SansRegular",9.4,MUTED)
        label(WIDTH-X,27,f"28 DEC 2026     /     {number} of {len(pages)}","SansBold",8.6,TEAL,True)
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    generate()
