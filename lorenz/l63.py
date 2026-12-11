import numpy as np, json, recov_lib as R
rng=np.random.default_rng(3)
sig_,rho,beta=10.0,28.0,8/3; dt=0.01
def f(v):
    x,y,z=v; return np.array([sig_*(y-x), x*(rho-z)-y, x*y-beta*z])
def rk4(v):
    k1=f(v);k2=f(v+0.5*dt*k1);k3=f(v+0.5*dt*k2);k4=f(v+dt*k3); return v+dt/6*(k1+2*k2+2*k3+k4)
v=np.array([1.,1.,1.])
for _ in range(5000): v=rk4(v)
stride=5; L=30000
X=np.empty((L,3))
for t in range(L):
    for _ in range(stride): v=rk4(v)
    X[t]=v
X=(X-X.mean(0))/X.std(0)
R.lag=3
res=[]
for sg in (0.0,0.1):
    Xn=X+sg*rng.standard_normal(X.shape)
    Xobs=Xn[:,:1]
    for m in [1,2,3,4,5,6,8]:
        t0=(m-1)*R.lag
        for T in [500,2000,10000]:
            tr=np.arange(t0,t0+T); te=np.arange(t0+T+500,t0+T+500+2000)
            A=R.embed(Xobs,m,tr); B=R.embed(Xobs,m,te)
            P=R.knn_pred(A,X[tr][:,1:],B)
            res.append(dict(noise=sg,m=m,T=T,r2=float(R.r2(X[te][:,1:],P).mean())))
json.dump(res,open('res63.json','w'))
for sg in (0.0,0.1):
    for T in (500,2000,10000):
        print(sg,T,' '.join('m%d:%.2f'%(r['m'],r['r2']) for r in res if r['noise']==sg and r['T']==T))
