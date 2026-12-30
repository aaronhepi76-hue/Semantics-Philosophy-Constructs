"""Produce a portable one-cell notebook and exactly the same Python text."""
import hashlib
import json
from pathlib import Path
import ast

HERE = Path(__file__).resolve().parent
NAME = "Ada-evolving-groups"
MODULES = ["reference", "counts", "series", "ledger", "gpu", "runner"]
INTRO = '''#@title When the copies agree  ·  4 to 64 Adas  ·  64 generations
# Select a GPU, run this one cell and approve your Drive mount.
# 0 hours keeps using your GPU until interrupted or disconnected. Use Stop to pause.
# Run this same cell again to resume. Only one writer per folder, please.
# Read-only sharing of the run folder or Ada-live.json is enough for a first look.
# Files go under MyDrive/Fable-Emergence/. No other project files are required.
# If CuPy is missing, this cell installs the matching package in the Colab runtime.
# One case runs both parent histories, four ways of inheriting the two settings,
# and four conditions for 64 generations. Every group gets the same opportunities.
# Nothing is rewarded. A changed first act can be gained, lost or return.
SESSION_HOURS = 0.0 #@param {type:"number"}
CHECKPOINT_SECONDS = 60 #@param {type:"number"}
RUN_LABEL = "copies" #@param {type:"string"}
SEED = 230237 #@param {type:"integer"}
VERIFY_ENTIRE_ARCHIVE = False #@param {type:"boolean"}
# Leave label and seed unchanged to continue this survey. A new label gives a new folder.
# Below are the reference, comparisons, storage and accelerator in this same cell.
'''


def notebook():
    chunks = []
    for name in MODULES:
        lines = (HERE/(name+".py")).read_text().splitlines()
        chunks.append("# "+name+"\n"+"\n".join(s for s in lines if not s.endswith("# standalone")))
    chunks.extend(["CUDA_SOURCE = r'''\n"+(HERE/"engine.cu").read_text()+"'''",
                   "REFERENCE_ROWS = "+(HERE/"fixture.json").read_text().strip()])
    source = "\n\n\n".join(chunks)
    code = hashlib.sha256(source.encode()).hexdigest()
    cell = (INTRO+"\n"+source+"\n\nCODE_ID = "+repr(code)+"\n\n"+
            'if __name__ == "__main__":\n    run_colab(CUDA_SOURCE, REFERENCE_ROWS, CODE_ID, SEED, RUN_LABEL,\n'
            '               SESSION_HOURS, CHECKPOINT_SECONDS, VERIFY_ENTIRE_ARCHIVE)\n')
    ast.parse(cell, feature_version=(3,10))
    nb = dict(nbformat=4, nbformat_minor=5,
              metadata=dict(accelerator="GPU",colab=dict(name=NAME+".ipynb",provenance=[]),
                            kernelspec=dict(name="python3",display_name="Python 3"),
                            language_info=dict(name="python")),
              cells=[dict(id="four-adas",cell_type="code",execution_count=None,
                          metadata=dict(id="four-adas"),outputs=[],source=cell.splitlines(True))])
    return cell,nb


if __name__=="__main__":
    s,nb = notebook()
    (HERE/(NAME+".py")).write_text(s)
    (HERE/(NAME+".ipynb")).write_text(json.dumps(nb,indent=1,ensure_ascii=False)+"\n")
    print(len(s),"characters in one cell")
