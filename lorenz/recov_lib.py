import numpy as np, json, time
rng=np.random.default_rng(11)
lag=2
def embed(Xobs,m,idx):
    # idx: array of time indices (>= (m-1)*lag)
    cols=[Xobs[idx-j*lag] for j in range(m)]
    return np.hstack(cols)
def knn_pred(A,Y,B,k=8,chunk=400):
    a2=(A**2).sum(1)
    out=np.empty((B.shape[0],Y.shape[1]))
    for s in range(0,B.shape[0],chunk):
        b=B[s:s+chunk]
        d=(b**2).sum(1)[:,None]+a2[None,:]-2*b@A.T
        nn=np.argpartition(d,k,axis=1)[:,:k]
        out[s:s+chunk]=Y[nn].mean(1)
    return out
def r2(Y,P): return 1-((Y-P)**2).sum(0)/((Y-Y.mean(0))**2).sum(0)
