"""Build the offline activity paper and display its four worked histories."""
import argparse
from html import escape
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_repeat import ROOT, CSS, build_edition

HOME = ROOT / 'reports/which-activity'
HEADING = 'Which activity should stop?'
CHAPTERS = {
    HOME/'README.md': ('account', HEADING),
    ROOT/'papers/stopping-without-the-setting.md': ('square', 'The mechanism and the limits on later contact'),
    ROOT/'papers/what-survives-a-wrong-stop.md': ('survives', 'What survives when every stop is wrong?'),
    ROOT/'papers/how-much-of-the-route.md': ('route', 'When can two routes be left alike?'),
    ROOT/'papers/what-the-gate-receives.md': ('gate', 'Commands, timing and the receiving gate'),
    ROOT/'agenda/which-activity.md': ('question', 'What did the earlier question miss?'),
}
STYLES = CSS + """
.plate .small{font-size:.87em;line-height:1.45;color:#3c5650}
#row:checked~.cv,#column:checked~.rv,#reverse:checked~.original,
#reverse:not(:checked)~.reversed{display:none}
.case{border-top:1px solid #c1dace;margin-top:.75em;padding-top:.3em}
.case p{margin:.5em 0}
.stages{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.9rem}
.stages>div{min-width:0}
.stages .stage{display:flex;align-items:flex-end;min-height:2.7em;
 font-size:.88rem;line-height:1.22;font-weight:600;margin:.3em 0 .5em}
.square{display:grid;grid-template-columns:1fr 1fr;background:#e1e8e3;gap:3px;
 padding:3px;border-radius:.5rem}
.square span{display:flex;justify-content:center;gap:.45em;align-items:baseline;
 padding:.75rem .1rem .7rem;background:#fff;color:#3c534f;border-radius:.26rem;line-height:1}
.square b{font-size:1.16em}
.square small{font-size:.75em;white-space:nowrap;color:inherit}
.square .marked{background:#21584f;color:white}
.bars{display:flex;flex-wrap:wrap;gap:.35rem;margin:.85rem 0}
.bars span{display:block;font-size:.89em;padding:.35rem .6rem;background:#e0ebe6;border-radius:.2rem}
.case .effect{font-size:1.05em;font-weight:680;color:#863713}
.case details,.revisit details{padding-top:.3em}
.case details p,.revisit details p{font-size:.95em}
.case .switch{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.5em}
.case .switch span{border-bottom:1px solid #b8d6cb;padding:.3em .25em}
#reverse+label{font-size:.88em}
@media(max-width:510px){.stages{gap:.35rem}.stages .stage{font-size:.78rem;min-height:2.8em}
.square span{gap:.22em;font-size:.91em;padding:.7rem .06rem}.plate input{width:.91em;height:.91em}
.plate label{padding:.55em .18em}.case .switch{grid-template-columns:1fr 1fr;gap:.25em;font-size:.92em}}
@media(max-width:330px){.square span{align-items:center;flex-direction:column}
.plate label{font-size:.8em}.stages .stage{font-size:.69rem}}
"""


def square(title, bits):
    assert len(bits)==4 and all(bit in '01' for bit in bits)
    cells = ''.join('<span class="'+('marked' if bit=='1' else 'unmarked')+'">'
                    '<small>'+site+'</small><b>'+bit+'</b></span>'
                    for site,bit in zip('ABCD', bits, strict=True))
    return ('<div><div class="stage">'+escape(title)+'</div>'
            '<div class="square">'+cells+'</div></div>')


def case(style, settings, stages, pulses, route, stop, earlier):
    panels = ''.join(square(label, bits) for label,bits in stages)
    settings = ''.join('<span>'+site+' · '+word+'</span>'
                       for site,word in zip('ABCD',settings.split(),strict=True))
    return f"""<div class="case {style}">
<p class="small">Earlier settings, visible to us</p><div class="switch">{settings}</div>
<div class="stages">{panels}</div>
<p class="small">The stopping part receives only these readings</p>
<div class="bars"><span>Start · odd overall, even below, even on right</span>
<span>{pulses}</span><span>Finish · even below, odd on right</span></div>
<p>{route}</p><p class="effect">Stop {stop}.</p>
<details><summary>What did {stop} actually register?</summary>
<p>{earlier}. Reverse the settings and the marks above. Watch what changes and what stays the same at the stopping part.</p></details>
</div>"""


def figure():
    # These are the four printed histories. No model, random input or replay.
    upper = (('At the start','1010'),('Swap C, D','1001'),('Swap B, D','1100'))
    lower = (('At the start','0101'),('Swap C, D','0110'),('Swap B, D','0011'))
    other = (('At the start','1001'),('Swap B, D','1100'),('Swap C, D','1100'))
    inverse = (('At the start','0110'),('Swap B, D','0011'),('Swap C, D','0011'))
    orig = 'Different Same Same Same'
    rev = 'Same Different Different Different'
    rc = ('Row then column','Rows → Diagonals → Columns. A was paired with C.','C')
    cr = ('Column then row','Rows → Rows → Diagonals. A was paired with D.','D')
    return ("""<fieldset class="plate">
<legend>Compare the two orders</legend>
<p class="small">Letters label fixed positions. The ones are shaded. Each square shows the second readings in their positions at that stage.</p>
<input id="row" type="radio" name="case" checked><label for="row">Row first</label>
<input id="column" type="radio" name="case"><label for="column">Column first</label><br>
<input id="reverse" type="checkbox"><label for="reverse">Reverse all settings and marks</label>"""
            +case('rv original',orig, upper, *rc, 'Same')
            +case('cv original',orig, other, *cr, 'Same')
            +case('rv reversed',rev, lower, *rc, 'Different')
            +case('cv reversed',rev, inverse, *cr, 'Different')
            +'</fieldset>')


REVISIT = """<aside class="plate revisit">
<p class="who">C can no longer be inspected.</p>
<p>The lower row contained an even number of Different settings. D now gives Different.</p>
<details><summary>Which path had C set?</summary>
<p>Different. With two places, an even number of Different settings means both places agreed. If the surviving record had said odd, C would have set Same.</p>
<p>If D has changed since that earlier record, the very same operation can now misdirect service.</p></details></aside>"""


def build():
    figures = [('<p>In both histories below',figure()),
               ('<p>What happened at C had',REVISIT)]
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
