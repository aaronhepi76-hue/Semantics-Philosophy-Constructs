"""Build one self-contained, unexecuted, GPU-enabled Colab cell."""
from pathlib import Path
import ast
import hashlib
import json

BASE=Path(__file__).resolve().parent
NAME='Ada-arrivals'
MODULES=('movies','oracle','journal','field_device','check_device','summaries','run_detail')
INTRO='''#@title Which incoming signals change Ada's firing in a detailed movie?
# New recording format. Keep using Ada-detail to continue an earlier run.
# Counts centres with changed arrivals. Separate counts keep just the centres
# whose four brightness categories matched throughout both movies. Individual
# pulse streams are not saved. The original measurements are retained.
# Select a GPU. Run this one cell. Authorise the Drive mount for checkpoints.
# No file is required. The default experiment uses controlled moving textures.
# Optionally put the absolute path to ONE video in VIDEO_FILE. It then uses
# that movie instead. No clip images, file names, or share links are written.
# The study writes numerical results under MyDrive/Fable-Ada-Arrivals only.
# To pause, interrupt. To resume, rerun with the same inputs. One writer only.
# Share Ada-arrivals-live.json for progress or the study folder for verification.
# First save after one panel, then every 32 panels or the target below.
# Calibration, a long panel or a slow write can extend the interval.
# A different movie, survey length, resolution or build starts a separate run.
# Extended is a substantial survey (9,923 controlled panels, 12 fields each).
# Use First look for the 26 initial comparisons. No training or score.
# The cell uses the runtime's CuPy. If missing it installs the matching wheel.
RUN_NAME = "arrival-01" #@param {type:"string"}
RESOLUTION = "HD" #@param ["HD","4K","Small"]
LENGTH = "Extended" #@param ["First look","Study","Extended"]
CHECKPOINT_SECONDS = 30 #@param {type:"number"}
VIDEO_FILE = "" #@param {type:"string"}
FIRST_FRAME = 0 #@param {type:"integer"}
FRAME_COUNT = 96 #@param {type:"integer"}
'''


def notebook():
    parts=[]
    for name in MODULES:
        lines=(BASE/(name+'.py')).read_text().splitlines()
        parts.append('# '+name+'\n'+'\n'.join(line for line in lines if not line.endswith('# standalone')))
    parts.append("DETAIL_SOURCE = r'''"+(BASE/'engine.cu').read_text()+"'''")
    main='''if __name__ == "__main__":
    ADA_RESULTS = detail_colab(DETAIL_SOURCE,DETAIL_VERSION,RUN_NAME,RESOLUTION,LENGTH,
                                VIDEO_FILE,FIRST_FRAME,FRAME_COUNT,CHECKPOINT_SECONDS)
'''
    body='\n\n\n'.join(parts)+'\n\n'
    version=hashlib.sha256((body+main).encode()).hexdigest()
    src=INTRO+'\n'+body+'DETAIL_VERSION = '+repr(version)+'\n\n'+main
    ast.parse(src,feature_version=(3,10))
    metadata=dict(accelerator='GPU',colab=dict(name=NAME+'.ipynb',provenance=[]),
                  kernelspec=dict(name='python3',display_name='Python 3'),
                  language_info=dict(name='python'))
    nb=dict(nbformat=4,nbformat_minor=5,metadata=metadata,cells=[dict(
        id='ada-arrivals',metadata=dict(id='ada-arrivals'),cell_type='code',
        execution_count=None,outputs=[],source=src.splitlines(True))])
    return src,nb


if __name__=='__main__':
    src,nb=notebook()
    (BASE/(NAME+'.ipynb')).write_text(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
    (BASE/(NAME+'.py')).write_text(src)
    print(len(src),'characters in one cell')
