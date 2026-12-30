"""Reproduce the insertion theorems with or without the masked station experiments.
Only the Python standard library is required.
"""
import argparse
from ten_flips import calendars,responses,loadmaps,upper,lower,geometry,NIGHT,CAL,POINT
import ten_normal,ten_regions,ten_pack,ten_questions,ten_chrono

def run(skip_masks=False):
    p=calendars()
    ten_questions.verify(p)
    responses(p)
    loadmaps(p)
    upper(p)
    lower(p)
    geometry(p,NIGHT,12,15)
    geometry(p,POINT,6,5)
    geometry(p,CAL,12,19)
    ten_pack.packed(p)
    ten_regions.classify(p)
    ten_chrono.verify(p)
    if not skip_masks:ten_normal.test(p)
    print('Insertion comparisons verified.' if skip_masks else 'Insertion and displacement comparisons verified.')

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--skip-masks',action='store_true')
    run(a.parse_args().skip_masks)
