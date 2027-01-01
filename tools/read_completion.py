"""Compile the three papers on order and their preceding inquiry. No model runs."""
from pathlib import Path
import argparse
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_activity
from read_repeat import ROOT, build_edition

HOME = ROOT / 'reports/which-completion'
HEADING = 'Can the first comparison leave the whole order behind?'
CHAPTERS = {
    HOME/'README.md': ('account', HEADING),
    ROOT/'papers/first-and-all-the-others.md': ('order','What the complete states preserve'),
    ROOT/'papers/another-contact-with-the-same-place.md': ('probe','What the same sense can reveal'),
    ROOT/'papers/who-has-to-reach-whom.md': ('direct','Which direct connections are needed?'),
    ROOT/'agenda/which-completion.md': ('scope','The starting question and the changes of scope'),
    **read_activity.CHAPTERS,
}
CHAPTERS[read_activity.HOME/'README.md'] = ('activity','Previous study · Which activity should stop?')
STYLES = read_activity.STYLES + """
#abc:checked~.acb,#acb:checked~.abc,#again:checked~.before,
#again:not(:checked)~.after{display:none}
#reveal:not(:checked)~.gridcase .record{visibility:hidden}
#reveal:not(:checked)~.gridcase .record-text{display:none}
.gridcase{margin-top:1em;border-top:1px solid #bdd6cc;padding-top:.65em}
.gridcase .tri{display:grid;grid-template-columns:repeat(3,1fr);gap:.52em}
.tri>div{text-align:center;background:#f0f3ed;padding:.7em .25em;border-radius:.35rem}
.tri>div.single{background:#18564c;color:white}
.place{font-weight:650;font-size:1.1em}
.reading{font-size:1.76em;line-height:1.12;padding-top:.22em;font-weight:bold}
.record{font-size:.83em;margin-top:.56em;display:block}
.record b{font-variant-numeric:tabular-nums}
.first-use{font-weight:650;color:#883414}
.gridcase .phase{font-size:.93em;margin:.2em 0 .7em;font-weight:650}
.plate .help{font-size:.85em;color:#3c5650;line-height:1.5}
@media(max-width:510px){.tri>div{padding:.5em .12em}
 .gridcase .tri{gap:.35em}.record{font-size:.76em}}
"""


def panel(group, caption, words, recipient):
    # Only the four histories printed in the account, indexed by activity.
    tiles = []
    for site,word in zip('ABC',words,strict=True):
        style=' class="single"' if site==recipient else ''
        tiles.append(f'<div{style}><div class="place">{site}</div>'
                     f'<div class="reading">{word[0]}</div>'
                     f'<div class="record">Both <b>{word}</b></div></div>')
    return (f'<div class="gridcase {group}"><div class="phase">{caption}</div>'
            f'<div class="tri">{"".join(tiles)}</div>'
            f'<p class="first-use">The exception is at {recipient}.</p></div>')


def view():
    first = 'First contact'
    later = 'After one ordinary operation'
    return ("""<fieldset class="plate">
<legend>When does the exchange become visible?</legend>
<p class="help">All three start at 00. Choose the order in which they take the results. The large figures show the only bit the later part senses.</p>
<input id="abc" type="radio" name="turns" checked><label for="abc">A → B → C</label>
<input id="acb" type="radio" name="turns"><label for="acb">A → C → B</label><br>
<input id="again" type="checkbox"><label for="again">Apply one ordinary operation</label><br>
<input id="reveal" type="checkbox"><label for="reveal">Show both bits to the reader</label>"""
        + panel('abc before',first,('01','11','10'),'A')
        + panel('acb before',first,('01','10','11'),'A')
        + panel('abc after',later,('10','01','11'),'B')
        + panel('acb after',later,('10','11','01'),'C')
        + '<p class="help">Exchanging B and C leaves the first contact unchanged. Revealing both bits changes only what you can see.</p></fieldset>')


FUTURE = """<aside class="plate revisit">
<p class="who">Two histories, the same readings at every site</p>
<p class="help">Read across for five consecutive contacts in the larger example. Each sequence starts again after its fifth reading.</p>
<div class="bars"><span>A · 0 1 1 1 1</span><span>B · 1 0 1 1 1</span><span>C · 1 1 0 1 1</span></div>
<details><summary>What if A accepts a result, then B?</summary>
<p>Starting the two new operations from the original endpoint, A now gives 1 in the first history and 0 in the second. Its sense has not changed. The new operations bring another part of the memory into contact with it.</p>
<p><a href="#probe-5-can-all-further-readings-miss-something-still-present">See both starting conditions</a></p></details></aside>"""


def build():
    figures = {
        'account':[('<p>The first contact singles out A.', view()),
                   ('<p>In those very histories', FUTURE)],
        'activity':[('<p>In both histories below', read_activity.figure()),
                    ('<p>What happened at C had', read_activity.REVISIT)]
    }
    return build_edition(HOME, CHAPTERS, HEADING, STYLES, figures)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    for file, data in build().items():
        if args.check:
            assert file.read_bytes()==data.encode('utf-8'), 'Review '+str(file)
        else:
            file.write_bytes(data.encode('utf-8'))
        print(file.name,len(data.encode('utf-8')),'bytes')
