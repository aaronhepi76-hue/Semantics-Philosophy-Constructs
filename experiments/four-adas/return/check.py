"""Check public counts. --full recomputes the entire fixed CPU panel."""
from substitute import *
import boundary
import quiet
from arithmetic import read, check_counts


def check(full):
    rec,d,contacts=check_counts()
    for k in (14958,19147,8258):
        assert test_key((k,d[k]))[1]==contacts[k]
    assert json.loads(json.dumps(quiet.report()))==read('quiet')
    if full:
        data=compute()
        assert make_record(data)==rec
        assert candidates(data)==d
        assert run(d)==contacts
        assert boundary.report(data)==read('boundary')
    print('CPU panel fully replayed.' if full else 'Saved counts, example substitutions and closure checked.')
    print('GPU comparison with the private archive requires survey.py and the matching pins.')


if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--full']):
        sys.exit('Run python3 -B check.py [--full], with assertions enabled.')
    check(bool(sys.argv[1:]))
