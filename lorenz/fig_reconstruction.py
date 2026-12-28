# Figure 1: reconstruction of the Lorenz (1963) system from a single observable.
# (a) the trajectory in the three variables of the system;
# (b) the trajectory reconstructed from the first variable alone, using delayed values with tau = 0.15.
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def f(t, s, sig=10.0, rho=28.0, beta=8/3):
    x, y, z = s
    return [sig*(y - x), x*(rho - z) - y, x*y - beta*z]

dt = 0.005; T = 60.0; burn = 20.0            # time step, length shown, transient dropped
t = np.arange(0, T + burn, dt)
sol = solve_ivp(f, (0, T + burn), [1.0, 1.0, 1.0], t_eval=t, rtol=1e-9, atol=1e-9)
x, y, z = sol.y[:, int(burn/dt):]

tau = 0.15; n = int(round(tau/dt))            # delay, as in the benchmark of Section 3
a, b, c = x[2*n:], x[n:-n], x[:-2*n]          # x(t), x(t - tau), x(t - 2 tau)

plt.rcParams.update({'font.size': 7, 'axes.linewidth': 0.6, 'font.family': 'DejaVu Sans'})
fig = plt.figure(figsize=(4.72, 2.25)); col = '#1f77b4'
ax = fig.add_subplot(1, 2, 1, projection='3d'); ax.plot(x, y, z, lw=0.35, color=col)
ax.set_xlabel('$x$', labelpad=-10); ax.set_ylabel('$y$', labelpad=-10); ax.set_zlabel('$z$', labelpad=-10)
ax2 = fig.add_subplot(1, 2, 2, projection='3d'); ax2.plot(a, b, c, lw=0.35, color=col)
ax2.set_xlabel(r'$x(t)$', labelpad=-10); ax2.set_ylabel(r'$x(t-\tau)$', labelpad=-10); ax2.set_zlabel(r'$x(t-2\tau)$', labelpad=-12)
for A, (el, az) in ((ax, (18, -60)), (ax2, (22, -50))):
    A.view_init(el, az); A.set_xticklabels([]); A.set_yticklabels([]); A.set_zticklabels([])
    A.tick_params(length=0, pad=-4)
    for p in (A.xaxis, A.yaxis, A.zaxis):
        p.pane.set_alpha(0.0); p._axinfo['grid']['linewidth'] = 0.3
fig.subplots_adjust(left=0.0, right=0.93, bottom=0.04, top=1.0, wspace=0.16)
fig.text(0.03, 0.93, '(a)', fontweight='bold', fontsize=7); fig.text(0.52, 0.93, '(b)', fontweight='bold', fontsize=7)
fig.savefig('fig_reconstruction.pdf'); fig.savefig('fig_reconstruction.png', dpi=600)
fig.savefig('fig_reconstruction.tiff', dpi=1200, pil_kwargs={'compression': 'tiff_lzw'})
print('ok')
