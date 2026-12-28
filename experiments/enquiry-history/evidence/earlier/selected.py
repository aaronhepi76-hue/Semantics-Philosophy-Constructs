"""Byte identities of selected original archive members. The archives are not needed."""
from pathlib import Path
from hashlib import sha256

ROOT = Path(__file__).resolve().parent
SHA256 = {
    # Ada-small-replay.zip  788c3d17810192b2cae25c9deba126a83e8161cf2c4af84ceb8ab58a73231835
    # Ada-small-replay/composite/candidate.py
    'replay/candidate.py': 'd9640936935808a3a46b8b67e322a4ae765634404804110b5275709918c1d5a9',
    # Ada-small-replay/tests/alternative.py
    'replay/alternative.py': '732e52c55a49a277c909f9009a3add234037aa711a12c83b1ac1c57bb954043d',
    # Ada-small-replay/results/cross-replay.jsonl.gz
    'replay/cross-replay.jsonl.gz': '6475d7bf65481d38526c343d04dd7e017ff694acf9dd0a92dc940f74c8bd2761',
    # Did-another-reading-arrive.zip  44ba4ce610878cfb0f0f9b0d11e5515518ec2f38cba48424b3e1939413dcccd1
    # Did-another-reading-arrive/source/sense.py
    'sense.py': 'e3dc102ad23c10add13317c261960c5f9c79ce05c5dbff7b53885a595ebaa287',
}


def checked(name):
    data = (ROOT / name).read_bytes()
    if sha256(data).hexdigest() != SHA256[name]:
        raise ValueError(f'Selected earlier file differs: {name}')
    return data
