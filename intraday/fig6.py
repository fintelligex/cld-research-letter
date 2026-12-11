import csv, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':8,'axes.linewidth':0.6,'font.family':'DejaVu Sans'})
cm=1/2.54
def save(fig,name):
    fig.savefig(name+'.pdf'); fig.savefig(name+'.eps'); fig.savefig(name+'.png',dpi=600)
    fig.savefig(name+'.tiff',dpi=1200,pil_kwargs={'compression':'tiff_lzw'})
R=list(csv.reader(open('table_D_median.csv'))); hdr=R[0][1:]; rows=R[1:]
mat=[r[0] for r in rows]; V=np.array([[float(x) for x in r[1:]] for r in rows])
lab=[r'$k<-0.10$',r'$-0.10$ to $-0.05$',r'$-0.05$ to $0$',r'$0$ to $0.05$',r'$0.05$ to $0.10$',r'$k>0.10$']
sty=[('-','o'),('--','s'),('-','^'),('--','v'),(':','D'),('-.','x')]
fig,ax=plt.subplots(figsize=(12*cm,6.2*cm)); x=np.arange(len(mat))
for j in range(6):
    ax.plot(x,V[:,j],ls=sty[j][0],marker=sty[j][1],color='k' if j%2==0 else '0.35',lw=1.0,ms=3.2,label=lab[j])
ax.set_yscale('log'); ax.set_xticks(x); ax.set_xticklabels([m.replace('up to','$\\leq$') for m in mat],fontsize=7)
ax.set_yticks([0.05,0.1,0.2,0.5,1,2]); ax.set_yticklabels(['0.05','0.1','0.2','0.5','1','2']); ax.minorticks_off()
ax.set_xlabel('Days to expiry'); ax.set_ylabel('Median quote width (volatility points)')
ax.spines[['top','right']].set_visible(False); ax.tick_params(width=0.6,length=2.5)
ax.legend(frameon=False,fontsize=6.5,title=r'Log-moneyness $k$',title_fontsize=6.5,loc='upper right',ncol=2)
plt.tight_layout(); save(fig,'fig6_width'); plt.close(fig)
