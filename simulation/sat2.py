import numpy as np, json
from scipy.special import gammaln
rng=np.random.default_rng(7)
T=250; Nmax=100000; chunk=10000; reps=100
cks=np.array([1,2,5,10,30,100,300,1000,3000,10000,30000,100000])
ds=[2,4,8,12]
def Echi(d): return np.exp(0.5*np.log(2)+gammaln((d+1)/2)-gammaln(d/2))
res={}
for d in ds:
    S=np.zeros((reps,len(cks))); C=np.zeros((reps,len(cks)))
    for r in range(reps):
        F=rng.standard_normal((T,d))
        sr=[];ca=[]
        for _ in range(Nmax//chunk):
            W=rng.standard_normal((d,chunk)); W/=np.linalg.norm(W,axis=0)
            X=F@W
            sr.append(X.mean(0)/X.std(0)*np.sqrt(T))
            Cum=np.cumsum(X,0)
            peak=np.maximum(np.maximum.accumulate(Cum,0),0)
            mdd=(peak-Cum).max(0)
            ca.append(Cum[-1]/np.maximum(mdd,1e-12))
        sr=np.concatenate(sr); ca=np.concatenate(ca)
        rs=np.maximum.accumulate(sr); rc=np.maximum.accumulate(ca)
        S[r]=rs[cks-1]; C[r]=rc[cks-1]
    res[d]=dict(sr=S.mean(0),sr_se=S.std(0)/np.sqrt(reps),cal=C.mean(0),cal_se=C.std(0)/np.sqrt(reps),Echi=Echi(d))
    print('d',d,'E chi_d',round(Echi(d),3),'sqrt(d)',round(d**.5,3))
    print(' N   ',list(cks))
    print(' SR  ',[round(v,2) for v in res[d]['sr']])
    print(' Cal ',[round(v,2) for v in res[d]['cal']])
import pickle; pickle.dump((cks,res),open('res2.pkl','wb'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(11,4.2))
for d in ds:
    l,=ax[0].plot(cks,res[d]['sr'],marker='o',ms=3,label=f'd={d}')
    ax[0].axhline(res[d]['Echi'],ls=':',lw=1,color=l.get_color())
    ax[1].plot(cks,res[d]['cal'],marker='o',ms=3,label=f'd={d}')
ax[0].plot(cks,np.sqrt(2*np.log(np.maximum(cks,2))),'k--',lw=1,label=r'$\sqrt{2\ln N}$')
ax[0].set_title('Best in-sample Sharpe x sqrt(T); dotted = E|g| (N=infinity)')
ax[1].set_title('Best in-sample return / max drawdown')
for a in ax: a.set_xscale('log'); a.set_xlabel('N strategies tried'); a.legend()
plt.tight_layout(); plt.savefig('saturation2.png',dpi=130)
