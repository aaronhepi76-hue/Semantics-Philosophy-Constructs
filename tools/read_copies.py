"""Build the one-file reader for the four-state comparison, using Pandoc 3."""
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT/'reports/four-adas'
CSS = """
  .longread { max-width: 48rem; margin: 3rem auto 1rem; border-top: 2px solid #103e41; padding-top: 1.4rem }
  .longread p, .longread li { font-size: 1.08rem; line-height: 1.62; margin: 1rem 0 }
  .longread h2,.longread h3 { margin: 2.25rem 0 1rem; text-wrap: pretty }
  .longread h3 { font-size: 1.56rem; line-height: 1.18 }
  .longread code { font-family: var(--mono); font-size: .96em; word-spacing: -.19em }
  .longread .scroll { overflow-x: auto; margin: 1.5rem 0; border-bottom: 1px solid #aebfba }
  .longread td, .longread th { font-family: inherit; white-space: normal; vertical-align: middle; min-width: 6.2rem; font-variant-numeric: tabular-nums }
  .longread td:first-child, .longread th:first-child { text-align: left; min-width: 10rem }
  .longread tr:nth-child(2n) { background: #eef0e9 }
  .longread a, .jump { color: #075850; text-underline-offset: .19em; font-weight: 650 }
  .jump { display: inline-block; margin-top: .65rem; font-size: .96rem }
  .longread ol,.longread ul { padding-left: 1.4rem }
  .longread .byline { font-size: .92rem; letter-spacing: .02rem; color: var(--dim) }
  @media(max-width:520px){
    .longread { padding-inline: 4px }
    .longread p, .longread li { font-size: 1rem; line-height: 1.53 }
    .longread td,.longread th { font-size:.86rem; min-width: 4.85rem; padding: .48rem .3rem }
    .longread td:first-child, .longread th:first-child { min-width: 5rem }
    .longread .scroll:first-of-type td, .longread .scroll:first-of-type th { min-width: 4.35rem; overflow-wrap: anywhere }
    .longread code {font-size: .89rem;}
  }
  @media print { .longread h2,.longread h3 {break-after:avoid} .longread tr{break-inside:avoid} .jump{display:none} }
"""


def pandoc(md, fmt):
    return subprocess.run(['pandoc', '-f', 'gfm', '-t', fmt, '--wrap=none',
                           '--columns=93'], input=md, text=True, capture_output=True, check=True).stdout


def main():
    diagram = (HOME/'When-the-copies-agree.html').read_text()
    title, _, overview, _, *body = (HOME/'README.md').read_text().splitlines()
    assert title=='# When the copies agree' and overview.startswith('30 December')
    md = '\n'.join(body)
    # The independent copy has no dependency on adjacent source files.
    md = re.sub(r'\s*\[Computation\]\([^)]+\).*?\n', '\n', md)
    md = re.sub(r'^\[Full calculation\]\([^)]+\).*?$', '', md, flags=re.M)
    md = re.sub(r' \[(?:Detailed record|All individual checks)\]\([^)]+\)', '', md)
    md = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', md)
    txt = pandoc(title+'\n\n30 December 2026\n\n'+md, 'plain')
    (HOME/'Read.txt').write_text(txt)
    html = pandoc(md,'html5')
    html = re.sub(r'<colgroup>.*?</colgroup>','',html,flags=re.S)
    html = html.replace('<table>', '<div class="scroll" tabindex="0"><table>').replace('</table>', '</table></div>')
    report = ('<article class="longread" id="study"><p class="byline">Fable Inquiry · 30 December 2026</p>'
              '<h2>What survives repetition?</h2>'+html+'<p><a href="#top">Return to the example</a></p></article>')
    result = (diagram.replace('<main>', '<main id="top">')
              .replace('</style>',CSS+'</style>')
              .replace('</header>', '<a class="jump" href="#study">Read the study ↓</a></header>',1)
              .replace('</main>',report+'\n</main>'))
    assert result.count('id="study"')==1 and 'href="#study"' in result
    assert not re.findall('(?:src|href)="(?!#)', result)
    (HOME/'Read.html').write_text(result)


if __name__=="__main__":
    main()
