"""Audit of the one-line scratch-state repair after the locked scores."""
from tw_predict import *
from tw_repeat import again
import csv


def main(a):
    z=Path('Tweezer-replay.csv')
    if not z.exists():
        src=Source(a)
        m=train(src.training(f)for f in src.select(DEV))
        run(src,TEST,m,z)
        del m
    pin=Path('Tweezer-unlabelled.csv')
    print('all locked placements unchanged',z.read_bytes()==pin.read_bytes(),flush=True)
    if not Path('Tweezer-relabel.csv').exists():
        again(a,'Tweezer-relabel.csv',True)


if __name__=='__main__':
    main(sys.argv[1])
