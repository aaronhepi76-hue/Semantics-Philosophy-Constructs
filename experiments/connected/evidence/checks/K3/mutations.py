"""Sensitivity of K3 replay to isolated changes in memory, no file changes."""
import json
from pathlib import Path
from unittest.mock import patch
from runpy import run_path
import sys

checker = run_path(str(Path(__file__).with_name('check_senses.py')))
folder = Path(sys.argv[1])/'records'
def mutation(run, filename, path, replacement):
    def alter(obj):
        branch = obj
        for step in path[:-1]:
            branch = branch[step]
        if replacement is None:
            del branch[path[-1]]
        else:
            branch[path[-1]] = replacement
        return obj
    def change_rows(folder, name):
        rows = checker['lines'](folder,name)
        return alter(rows) if name == filename else rows
    try:
        if filename.endswith('.json'):
            original = Path.read_text
            def change_json(path):
                data = original(path)
                return json.dumps(alter(json.loads(data))) if path.name == filename else data
            with patch.object(Path,'read_text',change_json):
                checker[run](folder)
        else:
            with patch.dict(checker[run].__globals__,{'lines': change_rows}):
                checker[run](folder)
    except ValueError as err:
        print('Rejected',filename,path,err)
    else:
        raise AssertionError(('escaped', filename, path))
mutation('register','23-before',[0,'changed',0,1],0)
mutation('register','23-before',[0,'settings','serial'],None)
mutation('register','23-after',[288,1,'crossed'],1)
mutation('register','22-before',[0,'received',1],1)
mutation('bounds','23-bounds.json',[1,'profiles',0,1],[0,0])
mutation('limits','23-partial.json',['alternatives',1],None)
