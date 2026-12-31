"""Build the separate reader for a study of the released Trace. No study runs."""
import argparse
from io import BytesIO
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from base64 import b64encode
from hashlib import sha256
from html import escape, unescape
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_prior_observation import ROOT, render, text_part

H = ROOT / 'reports/breaking-trace'
ART = H / 'reader'
TARGET = ROOT / 'reports/ada-as-a-whole/Trace.html'
FROZEN = '6a26e65a0e34b5d4d249c2d0aa01713804606c28f4ee0283ec271fdcba846169'
PARTS = {
    H/'README.md': ('opening-text', 'What broke?'),
    ROOT/'papers/one-more-group.md': ('path-text', 'One more group'),
    ROOT/'papers/what-protection-costs.md': ('cost-text', 'What protection costs'),
    H/'return.md': ('return-text', 'A change of sensing'),
    H/'one-answer.md': ('answer-text', 'The earlier record'),
    H/'aelyxune.md': ('size-text', 'The size of the search'),
    ROOT/'papers/after-shared-use.md': ('start-text', 'The earlier theory'),
    ROOT/'agenda/what-would-break-trace.md': ('agenda-text', 'What could fail?'),
    H/'replay.md': ('replay-text', 'Check the evidence'),
}
JUMPS = """<div id="opening">
<a href="#pairs">See what happens when both numbers are hidden <span>↓</span></a>
<a href="#path">Follow the two routes to one destination <span>↓</span></a>
<a href="#uses">See why one late reading can need five possible values <span>↓</span></a>
<a href="#recall">Compare two contacts with and without a common pulse <span>↓</span></a>
</div>"""


def release(override):
    if override:
        raw=override.read_bytes()
    else:
        candidates=[ROOT/'Trace-75d2e59.html',TARGET]
        raw=next((f.read_bytes() for f in candidates if f.exists() and sha256(f.read_bytes()).hexdigest()==FROZEN),None)
        if raw is None:
            raw=subprocess.check_output(['git','show','75d2e59:'+TARGET.relative_to(ROOT).as_posix()],cwd=ROOT)
    assert sha256(raw).hexdigest()==FROZEN,'Use --trace with the released reader at 75d2e59'
    return raw


def build(override):
    cards=(ART/'diagrams.html').read_text().split('<!-- divide -->')
    sources={}
    questions={q:q.stem for q in sorted((H/'questions').glob('*.json'))}
    files={'trace':release(override),**{n:f.read_bytes() for f,n in questions.items()}}
    batch=BytesIO()
    with ZipFile(batch,'w') as z:
        for f,n in questions.items():
            z.writestr(ZipInfo(n+'.json',(2026,12,31,0,0,0)),files[n],compress_type=ZIP_DEFLATED)
    files['batch']=batch.getvalue()
    assets={k:b64encode(data).decode('ascii') for k,data in files.items()}
    assert len(questions)==24 and len(cards)==4
    control=json.loads((H/'checks/crosscheck.json').read_bytes())
    assets['steps']=json.dumps(control['same_end'])
    assets['cases']=json.dumps({name: [r.split('\t') for r in json.loads(files['both-'+name])['source'].splitlines()[1:]
                                       if r.split('\t')[1] in {'A1','B1','B2'}]
                              for name in ['ordinary','protected','four','five']})
    for raw in assets.values():
        assert '<' not in raw
    add={
        'opening-text':('Hide the first 24.',cards[0]),
        'path-text':('Four are necessary and this route',cards[1]),
        'cost-text':('All five pairs of answers',cards[2]),
        'return-text':('This is a supplied reference.',cards[3]),
    }
    content=[]
    text=['COMPUTATIONAL SEMANTICS AND FABLE INQUIRY\n31 December 2026 · Theory and examination of Trace']
    text.append('CONTENTS\n'+'\n'.join(f'{j:02d}    {s.read_text().splitlines()[0][2:]}' for j,s in enumerate(PARTS,1)))
    def download(key):
        return '<a href="#downloads" data-file="'+key+'" download="'+{'trace':'Trace-75d2e59.html','batch':'Questions-for-Trace.zip'}.get(key,key+'.json')+'"'
    for order,(src,(tag,label)) in enumerate(PARTS.items(),1):
        md=src.read_text()
        md=re.sub(r'^31 December 2026 · .*\n','',md,flags=re.M)
        title=md.splitlines()[0].removeprefix('# ')
        body=md.split('\n',1)[1].strip()+'\n'
        plain=re.sub(r'\[[^]\n]+\]\(questions/([a-z0-9-]+\.json)\)',r'\1',body)
        plain=re.sub(r'\[([^]\n]+)\]\([^)]+\)',r'\1',plain)
        if tag=='replay-text':
            # Long filenames wrap inside a table and become hard to search.
            def guide_line(match):
                names,section,use=(x.strip() for x in match[0].strip('|').split('|'))
                if names in ('Files','---'):
                    return ''
                return f'**{section}** — {use}\n\n'+'\n'.join('    '+n for n in names.split(', '))+'\n\n'
            plain=plain.replace('The second column below matters.', 'Use the section named for each set of files.')
            plain=re.sub(r'^\|.*\|$',guide_line,plain,flags=re.M)
        text.append(f'{order:02d}    {title.upper()}\n\n'+text_part(plain,tag))
        frag=render(body,'html5',tag)
        def lookup(m):
            v=urlsplit(unescape(m[1]))
            assert not v.scheme and not v.netloc
            file=(src.parent/unquote(v.path)).resolve() if v.path else src
            if file in PARTS:
                assert not v.fragment
                return '<a href="#'+PARTS[file][0]+'"'
            if file in questions:
                return download(questions[file])
            if file==H/'questions' or file==TARGET:
                return '<a href="#downloads"'
            assert file.is_file() and not file.is_symlink()
            path=file.relative_to(ROOT).as_posix()
            assert path.startswith(('reports/','experiments/','tools/','agenda/','memory/','papers/'))
            assert file.suffix in {'.md','.txt','.json','.js','.csv','.py'}
            if path not in sources:
                sources[path]=('src-'+str(len(sources)+1),file.read_text())
            return '<a href="#'+sources[path][0]+'" title="'+escape(path,quote=True)+'"'
        frag=re.sub(r'<a href="([^"]+)"',lookup,frag)
        frag=frag.replace('<table','<div class="tab" tabindex="0" role="region" aria-label="Comparison table"><table').replace('</table>','</table></div>')
        frag=re.sub(r'<colgroup>.*?</colgroup>','',frag,flags=re.S)
        if tag in add:
            mark,card=add[tag]
            assert frag.count('<p>'+mark)==1,(tag,mark)
            frag=frag.replace('<p>'+mark,card+'<p>'+mark)
        if order==1:
            frag=frag.replace('</p>','</p>'+JUMPS,1)
        meta='31 December 2026  /  Research report' if order==1 else f'{order:02d}   /   {label}'
        content.append(f'<section class="chapter" id="{tag}"><div class="colhead"><div class="meta">{meta}</div>'
                       +('' if order==1 else '<a href="#top">Back to start ↑</a>')+
                       f'</div><h1>{escape(title)}</h1>'+frag+'</section>')

    menu=list(PARTS.values())+[('downloads','Files for Trace'),('sources','Source records')]
    links=''.join(('<div class="rule"></div>' if i in (6,9) else '')+
                  f'<a href="#{key}"><b>{i+1:02d}</b><span>{label}</span></a>'
                  for i,(key,label) in enumerate(menu))
    menuitems=''.join(f'<option value="#{k}">{name}</option>' for k,name in menu)
    links_to_questions=''.join(download(k)+' class="button">'+k+'.json</a>' for k in questions.values())
    content.append('<section class="chapter" id="downloads"><div class="meta">10 / Downloads</div>'
                   '<h2>Inspect the cases in Trace</h2><p>Save the original reader and a question below. Open the reader in your browser. Choose <strong>Open</strong> and select the saved question. The guide above tells you which section to use.</p>'
                   '<div class="hero-links">'+download('trace')+' class="button">Save Trace · 75d2e59 ↓</a>'+download('batch')+' class="button">Save all questions · ZIP ↓</a><a class="button" href="#replay-text">Question guide ↑</a></div>'
                   '<p class="note">All 24 questions are stored inside this document. Opening a question replaces the current table in Trace. If a preview disables file saving, use the files in the evidence package.</p>'
                   '<div id="files">'+links_to_questions+'</div></section>')
    content.append('<section class="chapter" id="sources"><div class="meta">11 / Evidence</div><h2>Read the sources</h2>'
                   '<p>These are copies of the cited project files. The programs and historical data are displayed as text. Paths are relative to the project in the evidence package.</p>'
                   +''.join(f'<details id="{key}"><summary>{escape(path)}</summary><pre tabindex="0">{escape(source)}</pre><a href="#sources">Source list ↑</a></details>'
                   for path,(key,source) in sorted(sources.items()))+'</section>')
    text.append('SOURCES IN THE EVIDENCE PACKAGE\n\n'+'\n'.join(sorted(sources.keys()|{q.relative_to(ROOT).as_posix() for q in questions})))
    html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>What broke in Trace? · Fable</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Two procedures, five possible replies and the cost of changing a working arrangement. The evidence and 24 saved questions.">
<style>'''+(ART/'page.css').read_text()+'''</style></head><body id="top">
<header><a href="#top" class="brand">Fable<i>.</i></a><span class="small">Computational Semantics and Fable Inquiry</span>
<select id="mobile" aria-label="Contents">'''+menuitems+'''</select>
<a class="end button" href="#downloads">Trace &amp; files ↓</a></header>
<main><nav aria-label="Contents"><div class="meta">In this report</div>'''+links+'''</nav><article>
<noscript><p>The complete account is below. For the diagrams and downloadable questions use a browser with JavaScript enabled.</p></noscript>
'''+''.join(content)+'''<footer>31 December 2026 · Fable Inquiry  /  <a href="#top">Return to the start ↑</a></footer></article></main>
'''+''.join(f'<script type="application/octet-stream" id="data-{k}">{data}</script>\n' for k,data in assets.items())
    html+='<script>'+(ART/'page.js').read_text()+'</script></body></html>\n'
    ids=re.findall(r' id="([^"]+)"',html)
    links=set(re.findall(r'href="#([^"]+)"',html))
    assert len(set(ids))==len(ids)
    assert links<=set(ids),links-set(ids)
    assert not re.search(r'<[^>]*\ssrc\s*=|href="(?!#)',html,re.I)
    return {H/'Read.html':html,H/'Read.txt':'\n\n'.join(text)+'\n'}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--trace',type=Path,help='Optional path to the reader at 75d2e59')
    args=parser.parse_args()
    for file,data in build(args.trace).items():
        if args.check:
            assert file.read_bytes()==data.encode('utf8'),'Review '+str(file)
        else:
            file.write_bytes(data.encode('utf8'))
        print(file.name,len(data.encode('utf8')),'bytes')
