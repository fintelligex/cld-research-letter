import numpy as np, json, time
rng=np.random.default_rng(11)
X=np.load('X.npy'); L,N=X.shape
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
res=[]
Ts=[500,2000,10000,40000]; ms=[1,2,3,4,6,8,10]; cs=[1,2,4]; noises=[0.0,0.1]
Ntest=2000
t0=time.time()
for sig in noises:
    Xn=X+sig*rng.standard_normal(X.shape)
    for c in cs:
        Xobs=Xn[:,:c]
        for m in ms:
            t_first=(m-1)*lag
            for T in Ts:
                tr=np.arange(t_first,t_first+T)
                te=np.arange(t_first+T+500,t_first+T+500+Ntest)
                A=embed(Xobs,m,tr); B=embed(Xobs,m,te)
                Ytr=X[tr][:,c:]; Yte=X[te][:,c:]
                P=knn_pred(A,Ytr,B)
                r=r2(Yte,P).mean()
                res.append(dict(noise=sig,c=c,m=m,T=T,dim=c*m,r2=float(r)))
    print('noise',sig,'done',round(time.time()-t0),'s',flush=True)
json.dump(res,open('res.json','w'))
