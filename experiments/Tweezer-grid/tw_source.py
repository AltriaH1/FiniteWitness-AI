"""Reversible blinding of site labels in the published Figure 3 archive.
The permutation is reproducible and intended to remove order cues.
The scorer reads coordinates only after the predictions have been fixed.
Data by Ebadi et al., Zenodo 6462687, CC BY 4.0.
"""
from pathlib import Path
import hashlib,io
import zipfile
import numpy as np

PIN='f0f6ced91ebec12c39a72cee29021ac6c6463c9308d549e580be4193a13a03ee'
DEV=(10,13,15)
TEST=(12,14,17,19)


def side(name):
    return int(name.split('/')[1].split('x')[0])


def idcode(name):
    return hashlib.sha256(('Tweezer labels, 31 Dec 2026/'+name).encode()).hexdigest()


class Source:
    def __init__(self,archive):
        b=Path(archive).read_bytes()
        if hashlib.sha256(b).hexdigest()!=PIN:
            raise ValueError('Incorrect Figure3_and_S15.zip')
        self.data=zipfile.ZipFile(io.BytesIO(b))
        self.names=sorted(f for f in self.data.namelist() if '__MACOSX' not in f
                          and f.endswith('independent_set_sizes.npz'))
        assert len(self.names)==117 and len(set(map(idcode,self.names)))==117
        assert all(side(f) in DEV+TEST for f in self.names)

    def select(self,sizes):
        return [f for f in self.names if side(f) in sizes]

    def ordered(self,name,what):
        # Read array by name. No objects or external paths.
        with np.load(io.BytesIO(self.data.read(name)),allow_pickle=False) as z:
            return [z[key] for key in what]

    @staticmethod
    def order(name,n):
        # Sort a deterministic set of labels unrelated to coordinates or shots.
        return sorted(range(n), key=lambda i:hashlib.sha256(
            (idcode(name)+'/'+str(i)).encode('ascii')).digest())

    def shots(self,name):
        x,=self.ordered(name,['rydberg_populations'])
        assert x.ndim==2 and x.dtype==np.bool_
        return np.ascontiguousarray(x[self.order(name,len(x))])

    def training(self,name):
        if side(name) not in DEV:
            raise ValueError('Reserved geometry')
        x,y=self.ordered(name,['xs','ys'])
        c=np.stack([x-x.min(),y-y.min()],axis=1)
        assert len(np.unique(c,axis=0))==len(c) and c.max()<side(name)
        return self.shots(name),c[self.order(name,len(c))]
