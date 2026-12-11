import numpy as np
from scipy.spatial import cKDTree
rng=np.random.default_rng(5)
N=10; F=8.0; dt=0.01
def f(x): return (np.roll(x,-1)-np.roll(x,2))*np.roll(x,1)-x+F
def rk4(x):
    k1=f(x);k2=f(x+0.5*dt*k1);k3=f(x+0.5*dt*k2);k4=f(x+dt*k3)
    return x+dt/6*(k1+2*k2+2*k3+k4)
x=F*np.ones(N)+0.01*rng.standard_normal(N)
for _ in range(5000): x=rk4(x)
stride=10   # sample every 0.1 time units
L=70000
X=np.empty((L,N))
for t in range(L):
    for _ in range(stride): x=rk4(x)
    X[t]=x
X=(X-X.mean(0))/X.std(0)
np.save('X.npy',X)
print('done',X.shape, X.std(0)[:3])
