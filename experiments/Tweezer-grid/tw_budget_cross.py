"""Change only the source of the shortest-path initialization.
Four matched and crossed predictions use the same cached pair logits.
The matched diagonal has already been computed by tw_repeat and tw_budget.
The two new cells are an exploratory diagnostic on previously scored data.
"""
from tw_budget import *
from unittest.mock import patch
import tw_predict


def cross(file,folder,dest):
    start=time.time()
    with Path(dest).open('x',encoding='ascii',newline='')as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow(['id','matched_init','matched_later'])
        for j,(name,perm,x) in enumerate(matrices(Source(file))):
            def field(tag):
                with np.load(Path(folder)/f'B{tag}-{j}.npz',allow_pickle=False)as z:
                    return fields(z,len(x))
            a=field('2000to1000')
            b=field('1000')
            def predict_switch(first,later):
                def switch(_F,d,offset):
                    return initial(first,d,offset)
                with patch.object(tw_predict,'initial',switch):
                    p=solve(later,side(name))
                return encode(p[np.argsort(perm)])
            writer.writerow([idcode(name),predict_switch(b,a),predict_switch(a,b)])
            out.flush()
            if j%5==4:print('done',j+1,round(time.time()-start,1),flush=True)


if __name__=='__main__':
    cross(*sys.argv[1:])
