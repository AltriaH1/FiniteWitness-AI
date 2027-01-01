"""Second route from direct angular momentum matrices. NumPy only.

This is numerical testing, not part of the proof. It does not use the
scaled block formulas, normalized central binomial ratios or Schur tests.
"""
import numpy as np
import sys
import csv


def physical(N):
    z=np.arange(1,N+1)
    off=np.diag(np.sqrt(z*(N+1-z)),1)
    vals,V=np.linalg.eigh(off+off.T)
    assert np.max(abs(vals-np.arange(-N,N+1,2)))<2e-9
    return (V*np.sign(np.rint(vals)))@V.T


def measure(S,K):
    # The average kills entries whose distance is not a multiple of K.
    # Diagonalize the surviving small Hermitian submatrices directly.
    w=[]
    for r in range(K):
        if r+K>=len(S):continue
        w.append(float(np.linalg.eigvalsh(S[r::K,r::K])[-1]))
    return max(w,default=0.)


def sweep(Ks,Ns,save):
    seen={k:{}for k in Ks}
    for N in sorted(Ns):
        S=physical(N)
        for k in Ks:
            if k<=N:seen[k][N]=measure(S,k)
    rows=[]
    for k in Ks:
        sample=seen[k]
        first,second=sorted(sample,key=lambda n:-sample[n])[:2]
        a,b=sample[3*k],sample[k+2]
        assert first==k and second==(3*k if k<=87 else k+2)
        assert sample[k]>max(a,b)>0
        rows.append([k,len(sample),first,second,(1+sample[k])/2,(1+a)/2,(1+b)/2,max(a,b)/sample[k]])
        if k in (3,5,7,83,85,87,89,91,93,97,157):
            print('K=%d, N=%d, runner N=%d, p(3K)=%.11f p(K+2)=%.11f ratio %.10f'
                  %(k,first,second,(1+a)/2,(1+b)/2,rows[-1][-1]),flush=True)
    if save:
        with open('Spin-direct.csv','w',encoding='utf8',newline='')as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow('K dimensions first_N second_N first_score triple_score adjacent_score relative_second'.split())
            for *head,a,b,c,r in rows:
                w.writerow([*head,*[format(t,'.11f')for t in (a,b,c,r)]])
    print('tested',sum(len(t)for t in seen.values()),'pairs')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    Ks=range(3,158,2)
    Ns=range(3,481)
    sweep(Ks,Ns,'--save'in sys.argv)
