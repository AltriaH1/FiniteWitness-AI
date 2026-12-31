"""Estimate pair evidence. CPU only. The caller supplies site-by-shot matrices."""
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier as Classifier
from tw_pairs import step,labels,square


def examples(items):
    features=[]
    classes=[]
    for x,c in items:
        features.append(step(x))
        classes.append(labels(c))
    return np.vstack(features),np.concatenate(classes)


def fit(X,y,which):
    # Include all nearby examples and a fixed subsample of distant pairs.
    rnd=np.random.default_rng(127)
    mask=(y<=10)|(rnd.random(len(y))<.20)
    if which=='king':
        truth=y<=2
    elif which=='axis':
        truth=y==1
        mask=y<=2
    elif which=='one':
        truth=y==1
    elif which=='two':
        truth=y==2
    elif which=='four':
        truth=y==4
        mask&=y>2
    elif which=='short':
        truth=(y==4)|(y==5)
        mask&=y>2
    else:
        raise ValueError(which)
    m=Classifier(max_iter=100,l2_regularization=1.,learning_rate=.10,
            max_leaf_nodes=23,min_samples_leaf=28,random_state=7,early_stopping=False)
    return m.fit(X[mask],truth[mask])
