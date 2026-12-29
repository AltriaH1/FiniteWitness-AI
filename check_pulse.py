"""Score 926 recorded predictions from the two public J1539 commits.

Run python check_pulse.py in a checkout, or put Pulse-absences.zip next
to this script. You can pass a path to the zip or to the unpacked folder.
Python 3.10+ standard library. No network, extraction or pipeline imports.
For all forecast probabilities, the alternate sky computation and additional
checks, see pulse_recheck.py in the archive.
"""
import csv
import hashlib
import io
import math
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

# The full first forecast includes training rows. We score only the two
# reserved groups. These are the literal table bytes, including the header.
# First lock    7efa856f2c79fbb7c202ac9f8d698772a704bd66
# Transfer lock 33cbcc766f5d8bda479f0e2c5fe71dc66fdbcea8
PINS = {
    "Pulse-forecast": "e105074d2cc07edf9e2134700fbc39a450fb834991eccca7f9b58f501ba6a1f4",
    "Pulse-reveal": "a61f854d9c1a69e7eeb97957d36a2043086b73fc468189186508e4b6076d60ec",
    "Pulse-transfer": "d08bd7c730add5da60b3c09b5d3978903a03205121c7efdda9d9463f3679b446",
    "Transfer-hats": "5d0a648afb26bbaf8a8278a12a553f829c5c7ced3035d28e6a76825a38f1f574",
    "Transfer-later": "3ee4a7d64c6ed0716ffbde2c23656be129b9fb9ab7afb8c795e2a7ab88c0ecb4",
    "Pulse-visible": "48c45b0d362de546dd5c87d086d93c481d930f7a7747c867f51d0989d4a14b55"
}
STEM = 'Pulse-absences'
HERE = Path(__file__).resolve().parent


def records(source, name):
    path = name + '.csv'
    if source.is_dir():
        raw = (source/path).read_bytes()
    else:
        with zipfile.ZipFile(source) as z:
            candidates = [p for p in z.namelist() if p in (STEM+'/'+path, path)]
            if len(candidates) != 1:
                raise ValueError('Expected a single '+path)
            with z.open(candidates[0]) as f:
                raw = f.read(500000)
    if hashlib.sha256(raw).hexdigest() != PINS[name]:
        raise ValueError('Table mismatch for '+name)
    return list(csv.DictReader(io.StringIO(raw.decode('ascii'))))


def outcomes(source, name):
    rows = records(source, name)
    y = {r['expid']: int(r['present']) for r in rows}
    assert len(y) == len(rows) and set(y.values()) == {0, 1}
    return y


def heldout(source):
    y = outcomes(source, 'Pulse-reveal')
    rows = records(source, 'Pulse-forecast')
    design = records(source, 'Pulse-visible')
    nights = defaultdict(set)
    for r, d in zip(rows, design, strict=True):
        assert r['exposure'] == d['expid'] and r['split'] == d['split']
        nights[int(float(d['utc_mid_mjd']))].add(r['split'])
        assert (d['present'] == '-1') == (d['expid'] in y)
    assert len(nights) == 820 and all(len(s) == 1 for s in nights.values())
    assert {r['exposure'] for r in rows if r['split'] != '0'} == set(y)
    for split, n, delta in [('1',572,27.124819), ('2',58,9.872040)]:
        sample = [r for r in rows if r['split'] == split]
        assert len(sample) == n
        def score(column):
            return math.fsum(math.log(float(r[column])) if y[r['exposure']]
                             else math.log1p(-float(r[column])) for r in sample)
        s = score('drift')
        gain = s-score('steady')
        print(f'{n:3d} reserved  drift over flat {s-score("flat"):+.4f}'
              f'  drift over steady {gain:+.4f}')
        assert abs(gain-delta) < 1e-6


def subset(log_weights, bits):
    """Conditional likelihood of this subset given its size.

    The coefficient of x**k in product(1 + weight[i]*x) is the normalizer.
    """
    n, k = len(bits), sum(bits)
    assert len(log_weights) == n
    pos = [x for x, b in zip(log_weights, bits) if b]
    neg = [x for x, b in zip(log_weights, bits) if not b]
    coef = [1.] + [0.]*k
    for a in log_weights:
        for j in range(k,0,-1):
            coef[j] += math.exp(a)*coef[j-1]
    gain = math.fsum(pos) - math.log(coef[k]) + math.log(math.comb(n,k))
    wins = sum((p>q)+0.5*(p==q) for p in pos for q in neg)
    return gain, wins, k*(n-k)


def transfer(source):
    forecasts = records(source, 'Pulse-transfer')
    ids = set()
    for which, expected, target, order in [('hats',275,9.399654,(3668,5112)),
                                            ('later',21,1.398062,(36,51))]:
        y = outcomes(source, 'Transfer-'+which)
        assert len(y) == expected and not ids.intersection(y)
        ids.update(y)
        strata = defaultdict(list)
        for r in forecasts:
            if r['expid'] in y:
                strata[r['group'],r['band']].append(r)
        def evaluate(name):
            results = []
            for g in strata.values():
                results.append(subset([float(r[name]) for r in g],
                                      [y[r['expid']] for r in g]))
            return tuple(map(sum,zip(*results)))
        gain, wins, count = evaluate('missing')
        vs_constant = gain-evaluate('constant')[0]
        vs_annual = gain-evaluate('annual')[0]
        print(f'{expected:3d} {which:5}  missing dates over uniform {gain:+.4f}'
              f'  over steady {vs_constant:+.4f}  over annual {vs_annual:+.4f}')
        print(f'           order {wins:g}/{count} = {wins/count:.4%}')
        assert abs(gain-target)<1e-6 and (wins,count) == order
    assert len(forecasts) == len(ids) == 296 and ids == {r['expid'] for r in forecasts}


def main():
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled')
    if len(sys.argv)>1:
        path = Path(sys.argv[1])
    else:
        paths = [HERE/'preprints'/(STEM+'.zip'), HERE/(STEM+'.zip'), HERE/STEM, HERE]
        path = next((p for p in paths if p.is_file() or (p/'Pulse-forecast.csv').is_file()), None)
        if path is None:
            raise SystemExit('Pass the path to Pulse-absences.zip or its unpacked contents.')
    heldout(path)
    transfer(path)
    print('Both tables checked. Conditional ordering uses pairs within each group and filter.')
    print('These are related exposures of one known source. They are not independent discoveries.')


if __name__ == '__main__':
    main()
