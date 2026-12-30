"""Build the shareable Colab cell directly from reviewed source files."""
import ast, hashlib, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
NAME = "Ada-video"
MODULES = ("coord", "account", "ledger", "device", "meaning", "run_video")
INTRO = '''#@title What did the first two images leave available? · Ada · 4 × 4 films
# Select a GPU and run this single cell. Approve the Drive mount to save.
# Finite study. It ends when all 16,384 middle images have been checked.
# Stop and run the same cell to resume. Use one writer per folder.
# The earlier evolving-groups survey is separate. Do not replace an active runtime.
# Live results and examples are in MyDrive/Fable-Video/<run>/Ada-video-live.json.
# Only this study folder is written. No links, credentials or earlier files needed.
# If missing, the cell installs CuPy for the Colab runtime's CUDA version.
# Every 64 middle images are checked against the separate CPU enumeration.
# Target interval or eight checked pieces, whichever comes first, plus the first piece.
# A device call or Drive write may extend the interval.
RUN_NAME = "four-by-four" #@param {type:"string"}
CHECKPOINT_SECONDS = 30 #@param {type:"number"}
'''


def notebook():
    chunks = []
    for module in MODULES:
        lines = (HERE/(module+'.py')).read_text().splitlines()
        chunks.append('# '+module+'\n'+'\n'.join(s for s in lines if not s.endswith('# standalone')))
    chunks.append("VIDEO_CUDA = r'''\n"+(HERE/'engine.cu').read_text()+"'''")
    chunks.append("VIDEO_CPU = "+(HERE/'fixture.json').read_text().strip())
    body = '\n\n\n'.join(chunks)
    identity = hashlib.sha256(body.encode('utf-8')).hexdigest()
    source = (INTRO+'\n'+body+'\n\nVIDEO_ID = '+repr(identity)+'\n\n'
              'if __name__ == "__main__":\n'
              '    VIDEO_RETURN = video_colab(VIDEO_CUDA, VIDEO_CPU, VIDEO_ID, RUN_NAME, CHECKPOINT_SECONDS)\n')
    ast.parse(source, feature_version=(3,10))
    nb = dict(nbformat=4, nbformat_minor=5,
              metadata=dict(accelerator='GPU',colab=dict(name=NAME+'.ipynb',provenance=[]),
                            kernelspec=dict(name='python3',display_name='Python 3'),
                            language_info=dict(name='python')),
              cells=[dict(id='ada-video',cell_type='code',execution_count=None,
                          metadata=dict(id='ada-video'),outputs=[],source=source.splitlines(True))])
    return source, nb


if __name__ == "__main__":
    cell, data = notebook()
    (HERE/(NAME+'.py')).write_text(cell)
    (HERE/(NAME+'.ipynb')).write_text(json.dumps(data,indent=1,ensure_ascii=False)+'\n')
    print(len(cell),"characters in one cell")
