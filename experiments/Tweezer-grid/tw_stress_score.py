"""Post-evaluation sensitivity checks. Reversed row relabelling is
already applied in tw_repeat.py. The 1,000-shot case uses the full-shot fit."""
import sys
from tw_score import *


def check(archive,pin,rerun,relabel):
    s=Source(archive)
    original=read_predictions(s,TEST,pin)
    replay=read_predictions(s,TEST,rerun)
    shuffled=read_predictions(s,TEST,relabel)
    print('same bytes',Path(pin).read_bytes()==Path(rerun).read_bytes())
    for rows,mode in ((original,'position'),(replay,'position'),(replay,'shuffled'),
                      (shuffled,'neworder'),(shuffled,'thousand')):
        a=[]
        for name,r in zip(s.select(TEST),rows,strict=True):
            d=side(name)
            c=target(s,name)
            a.append(quality(decode(r[mode],len(c),d),c,d))
        print(mode,'sites',sum(t['hit']for t in a),
              'perfect',sum(t['exact']for t in a),
              'mean nearest F1',round(np.mean([t['king_F1']for t in a]),6))


if __name__=='__main__':
    check(*sys.argv[1:])
