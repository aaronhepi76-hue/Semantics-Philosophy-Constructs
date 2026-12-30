"""Build a single offline reader from the scalar replays and the research note."""
import html
import re
from substitute import *

REPORT=HERE.parents[2]/'reports'/'four-adas'
CASES=((14958,16),(8258,7),(19147,14))


def projected(life):
    return dict(s=[bits(z.s) for z in life.states],p=[bits(z.p) for z in life.states],
                r=[bits(z.r) for z in life.states],inputs=[bits(u) for u in life.incoming],
                act=life.act)


def trace(k,t):
    sim=CopyRing(k,True)
    pair=originals(sim)
    assert t in differing(pair[0].inputs(),pair[1].inputs())
    result=dict(k=k,t=t,marks=bits(pair[0].marks),histories=[])
    for h in pair:
        x=free(sim,h,t)
        d=list(h.inputs())
        d[t]^=1
        y=play(sim,h,d)
        assert play(sim,h,x.inputs())==x
        result['histories'].append([projected(row) for row in (h,x,y)])
    return result


def inline(s):
    s=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',s)
    return re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',html.escape(s))


def article():
    parts=[]
    blocks=(REPORT/'what-reached-the-others.md').read_text().strip().split('\n\n')
    for section in blocks[2:]:
        if section.startswith('## '):
            parts.append('<h2>'+inline(section[3:])+'</h2>')
        elif section.startswith('|'):
            rows=section.splitlines()
            parts.append('<div class="overflow"><table>')
            for i,row in enumerate(rows):
                if i==1:continue
                tag='th' if i==0 else 'td'
                cells=['<'+tag+'>'+inline(s.strip())+'</'+tag+'>' for s in row.strip('|').split('|')]
                parts.append('<tr>'+''.join(cells)+'</tr>')
            parts.append('</table></div>')
        else:
            s=re.sub(r'\s*\[[^\]]+\]\([^)]*\)(?: · \[[^\]]+\]\([^)]*\))*$','',section)
            parts.append('<p>'+inline(s)+'</p>')
    return '\n'.join(parts)


def build():
    base=(HERE/'reader-template.html').read_text()
    d=json.dumps([trace(*item) for item in CASES],separators=(',',':'))
    return base.replace('<!--ARTICLE-->',article()).replace('/*TRACES*/null',d)


if __name__=='__main__':
    print(build(),end='')
