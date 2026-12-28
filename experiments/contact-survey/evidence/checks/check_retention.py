"""Verify the contact follow-up independently of Colab. Writes only in temporary storage."""
from pathlib import Path
import json
import gzip
from tempfile import TemporaryDirectory
import ada_colab as ac
import after_refusal as ar
import groups

records=Path(__file__).resolve().parents[1]/'records'


def compare(actual, filename):
    expected=json.loads((records/filename).read_text())
    ac.insist(ac.serialize(actual)==ac.serialize(expected), 'Mismatch against '+filename)
    print(filename,'matched')


def storage():
    rows=json.loads(gzip.decompress((records/'seven-controls-640.json.gz').read_bytes()))
    with TemporaryDirectory() as tmp:
        book=ac.RecordBook(tmp,'temporary-test',2801)
        for row in rows[:514]:
            book.commit([row],{})
        ac.insist(sorted(len(list(f.iterdir())) for f in book.blocks.iterdir())==[2,512], 'shards')
        fast=ac.RecordBook(tmp,'temporary-test',2801)
        ac.insist(ac.serialize(fast.progress)==ac.serialize(book.progress),'fast restart')
        damaged=book.return_path
        damaged.write_bytes(b'bad')
        try:
            ac.RecordBook(tmp,'temporary-test',2801)
        except RuntimeError as error:
            ac.insist('damaged' in str(error),'summary diagnostic')
        else:
            raise RuntimeError('Accepted a broken summary')
        full=ac.RecordBook(tmp,'temporary-test',2801,True,True)
        ac.insist(damaged.read_bytes()==b'bad' and full.return_path.name=='Visible-batches.json',
                  'damaged file should be preserved')
        ac.insist(ac.serialize(full.progress)==ac.serialize(book.progress),'visible batch totals')
        ac.block_paths(book.blocks)[1].write_bytes(b'bad')
        try:
            ac.RecordBook(tmp,'temporary-test',2801,True,True)
        except RuntimeError as error:
            ac.insist('Changed checkpoint' in str(error),'batch diagnostic')
        else:
            raise RuntimeError('Accepted a damaged early batch')
    print('Local 514-batch recovery and corruption controls passed.')


if __name__ == '__main__':
    compare(dict(seven_and_intervention=ar.controls(),chain=ar.thousand()),'after-examples.json')
    compare(dict(long=groups.check_long(),small=groups.check_every_small(),
                 forced_only=groups.forced_only(),cancellation=groups.cancellation()),'group-checks.json')
    print('Deliberate damage checks use only a new temporary directory.')
    storage()
