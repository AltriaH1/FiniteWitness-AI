"""File-order diagnostics. Retrospective only. Standard library."""
import json
from fractions import Fraction
from math import comb
from pathlib import Path
import argparse
from aq_rare import read, PRIMARY


def main(folder):
    whole = []
    identifiers = set()
    controls = []
    days = {}
    for run in (1,2):
        for j in range(1,9):
            data = read(folder,run,j)
            name = f'run{run}s{j}.json'
            p = folder/name
            if not p.is_file():
                p=folder/('15103785-'+name)
            q = json.loads(p.read_bytes())
            m = q['taskMetadata']
            identifiers.add(m['id'])
            controls.append(q['additionalMetadata']['action']['hamiltonian'])
            days.setdefault(run,set()).add(m['createdAt'][:10])
            assert all(t['shotMetadata']['shotStatus']=='Success' for t in q['measurements'])
            if run==1 and j in PRIMARY:
                whole.append(data)
    assert len(identifiers)==16 and all(c==controls[0]for c in controls)
    print('submission dates',days)
    event_positions = sorted(i+1 for part in whole for i,b in part if not any(b))
    last = max(event_positions)
    p = Fraction(1)
    for part in whole:
        good = sum(i<last for i,_ in part)
        hits = sum(not any(b) for _,b in part)
        p *= Fraction(comb(good,hits),comb(len(part),hits))
    print('one-based positions in six training files',event_positions)
    print('uniform within-file allocation reference only',p,float(p))
    print('Position is not a clock. The event and ordering check are post hoc.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser=argparse.ArgumentParser()
    parser.add_argument('folder',type=Path)
    args=parser.parse_args()
    main(args.folder)
