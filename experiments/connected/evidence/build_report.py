"""Optional typesetting only. The scientific replay does not use ReportLab.
python3 build_report.py --output reading.pdf
Debian Noto fonts or pass --fonts to the Noto TrueType directory."""
from pathlib import Path
import re,sys,argparse
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor,white
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

src=Path(__file__).resolve().parent/'Report.md'
ap=argparse.ArgumentParser()
ap.add_argument('--output',type=Path,required=True)
ap.add_argument('--fonts',type=Path,default=Path('/usr/share/fonts/truetype/noto'))
opt=ap.parse_args()
for face,file in [('Sans','NotoSans-Regular'),('Bold','NotoSans-Bold'),
                  ('Serif','NotoSerif-Regular'),('Title','NotoSerif-Bold'),('Mono','NotoSansMono-Regular')]:
    fm.registerFont(TTFont(face,str(opt.fonts/(file+'.ttf'))))
W,H=A4
m=47
wide=W-2*m
ink=HexColor('#152F35')
sea=HexColor('#07594F')
heat=HexColor('#A44829')
sub=HexColor('#465E60')
pale=HexColor('#EDF5F1')
band=HexColor('#F3F5F3')
rule=HexColor('#C8D7D5')
sand=HexColor('#FDF0E4')
tables={1:[.20,.22,.27,.31],2:[.27,.21,.24,.28],3:[.42,.58],4:[.20,.30,.25,.25],
        5:[.18,.41,.41],6:[.26,.25,.49],7:[.24,.39,.37],8:[.54,.23,.23],10:[1/3]*3,11:[.26,.24,.5],12:[.45,.28,.27]}
labels=['Two occasions','Formation and use','Continuity','Sensing','Joint possibilities',
        'A delayed reading','A retained sample','Feedback','Parts and uses','Unlimited depth','Recovery','Earlier influence',
        'A construction','The next inquiry','Proof of the counts']
doc=canvas.Canvas(str(opt.output),pagesize=A4,pageCompression=1,invariant=1)
doc.setTitle('What has to stay connected?')
doc.setAuthor('Computational Semantics and Fable Inquiry')
doc.setSubject('Sensing, observing, perceiving and the conditions of a later use')

def box(x,y,w,h,col):
    doc.setFillColor(col)
    doc.rect(x,y,w,h,fill=1,stroke=0)

def words(x,y,s,f='Sans',size=10,col=ink,right=False):
    doc.setFillColor(col)
    doc.setFont(f,size)
    draw=doc.drawRightString if right else doc.drawString
    draw(x,y,s)

def layout(s,w,f,size,lead,col):
    style=ParagraphStyle('copy',fontName=f,fontSize=size,leading=lead,textColor=col,
                        allowWidows=0,allowOrphans=0,splitLongWords=0)
    b=Paragraph(escape(s),style)
    b.wrap(w,900)
    return b

def prose(s,w=wide,font='Sans',size=11.6,leading=16.7,color=ink):
    return layout(s,w,font,size,leading,color)

def drawtable(t,y,n,z,paint):
    widths=[a*wide for a in tables[n]]
    for k,row in enumerate(t):
        cells=[c.strip() for c in row.strip('|').split('|')]
        if set(cells)=={'---'}: continue
        assert len(cells)==len(widths)
        boxes=[]
        for j,(s,w) in enumerate(zip(cells,widths)):
            numeric=re.fullmatch('[01abABpq]+',s)
            f='Bold' if k==0 else 'Mono' if numeric else 'Sans'
            if k!=0 and n==1 and j==3: f='Bold'
            size=(9.1 if k==0 else 10.55 if not numeric else 12.35)*z
            color=white if not k else sea if f=='Bold' else ink
            b=prose(s,w-15,f,size,size*1.34,color)
            boxes.append(b)
        h=max(b.height for b in boxes)+10*z
        if paint:
            box(m,y-h,wide,h,sea if not k else band if k%2==0 else pale)
            x=m
            for j,(b,w) in enumerate(zip(boxes,widths)):
                b.drawOn(doc,x+7.5,y-(h+b.height)/2+1)
                x+=w
        y-=h
    return y

def sequence(items,n,top,z,paint):
    y=top
    for item in items:
        q=item.splitlines()
        if item.startswith('|'):
            y=drawtable(q,y-2,n,z,paint)-13*z
            continue
        x=m
        if item.startswith('## '):
            y-=4*z
            p=prose(item[3:],wide,'Bold',12.5*z,16.2*z,sea)
            post=5.5*z
        elif item.startswith('*'):
            p=prose(item.strip('*'),wide,'Serif',14.15*z,20.0*z,sea)
            post=14*z
        elif item.startswith('> '):
            p=prose(item[2:],wide-31,'Serif',11.8*z,16.85*z,ink)
            y-=2*z
            if paint:
                box(m,y-p.height-22*z,wide,p.height+22*z,sand)
                box(m,y-p.height-22*z,3,p.height+22*z,heat)
            x+=15
            y-=10*z
            post=13*z
        else:
            assert len(q)==1
            p=prose(item,wide,'Sans',11.15*z,15.75*z,ink)
            post=9.5*z
        if paint:p.drawOn(doc,x,y-p.height)
        y-=p.height+post
    return y

def page(s,n):
    lines=s.strip().split('\n\n')
    title=lines.pop(0)
    foot=lines.pop().strip('_')
    assert foot.startswith(('Evidence','Reading'))
    doc.bookmarkPage('p'+str(n))
    doc.addOutlineEntry(title,'p'+str(n),0,False)
    box(m,H-39,17,3,heat)
    words(m+24,H-41,'FABLE INQUIRY', 'Bold',9.2,sea)
    words(W-m,H-41,labels[n-1].upper(),'Bold',9,sub,True)
    size=29 if n==1 else 25.5
    while fm.stringWidth(title,'Title',size)>wide:
        size-=.25
    assert size>=20
    words(m,H-86,title,'Title',size,ink)
    top=H-104
    source=prose(foot,wide,'Sans',8.65,12.15,sub)
    limit=58+source.height+13
    for i in range(109,85,-1):
        z=i/100
        if sequence(lines,n,top,z,False)>=limit:break
    base=sequence(lines,n,top,z,True)
    print(n,z,round(size,1),'space',round(base-limit,1),title)
    assert base>=limit,n
    source.drawOn(doc,m,58)
    box(m,47,wide,.6,rule)
    words(m,29,'COMPUTATIONAL SEMANTICS   /   28 DEC 2026','Bold',8.0,sub)
    words(W-m,29,f'{n:02d}    /    {len(labels)}','Bold',9.0,sea,True)
    doc.showPage()

content=src.read_text(encoding='utf-8').strip()
parts=re.split(r'^# ',content,flags=re.M)[1:]
assert len(parts)==len(labels)
for j,chunk in enumerate(parts,1):
    page(chunk,j)
doc.save()
