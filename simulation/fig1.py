import pickle, numpy as np, csv
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
cks,res=pickle.load(open('res2.pkl','rb'))
ds=[2,4,8,12]
ceil={2:1.262,4:1.904,8:2.786,12:3.486}
# csv outputs
with open('out/fig1_curves.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['d','N','sharpe_mean','sharpe_se','calmar_mean','calmar_se'])
    for d in ds:
        for i,N in enumerate(cks):
            w.writerow([d,int(N),round(res[d]['sr'][i],4),round(res[d]['sr_se'][i],4),round(res[d]['cal'][i],4),round(res[d]['cal_se'][i],4)])
with open('out/table2.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['d','best_sharpe_at_100000','best_se','ceiling','calmar_at_100000'])
    for d in ds: w.writerow([d,round(res[d]['sr'][-1],2),round(res[d]['sr_se'][-1],3),ceil[d],round(res[d]['cal'][-1],2)])
plt.rcParams.update({'font.size':8,'axes.linewidth':0.6,'font.family':'DejaVu Sans'})
cm=1/2.54
fig,ax=plt.subplots(1,2,figsize=(12*cm,5.8*cm))
col={2:'#0072B2',4:'#D55E00',8:'#009E73',12:'#6A3D9A'}
mk={2:'o',4:'s',8:'^',12:'D'}
for d in ds:
    ax[0].plot(cks,res[d]['sr'],color=col[d],marker=mk[d],ms=2.6,lw=1.1,zorder=3)
    ax[0].axhline(ceil[d],color=col[d],ls=':',lw=0.9,zorder=2)
    ax[0].text(1.25e5,res[d]['sr'][-1],f'd = {d}',color='k',va='center',ha='left',fontsize=7)
    ax[1].plot(cks,res[d]['cal'],color=col[d],marker=mk[d],ms=2.6,lw=1.1,zorder=3)
    ax[1].text(1.25e5,res[d]['cal'][-1],f'd = {d}',color='k',va='center',ha='left',fontsize=7)
x=np.logspace(np.log10(2),5,200)
ax[0].plot(x,np.sqrt(2*np.log(np.maximum(x,2))),'k--',lw=0.9,zorder=1)
ax[0].plot([],[],'k:',lw=0.9,label='ceiling $E[S_d]$')
ax[0].plot([],[],'k--',lw=0.9,label=r'$\sqrt{2\ln N}$')
ax[0].legend(frameon=False,loc='lower right',fontsize=7,bbox_to_anchor=(1.0,0.02),handlelength=1.8)
ax[0].set_ylim(0,4.0)
ax[0].set_ylabel(r'Best Sharpe ratio $\times\sqrt{T}$')
ax[1].set_ylabel('Best return / maximum drawdown')
ax[1].set_ylim(0,10.5)
for a,lab in zip(ax,['(a)','(b)']):
    a.set_xscale('log'); a.set_xlim(1,1e5); a.set_xlabel('Strategies tried, $N$')
    a.spines[['top','right']].set_visible(False); a.tick_params(width=0.6,length=2.5)
    a.text(-0.02,1.04,lab,transform=a.transAxes,fontsize=8,fontweight='bold',va='bottom',ha='right')
    a.set_xticks([1,10,100,1e3,1e4,1e5])
    a.margins(x=0.02)
plt.tight_layout(w_pad=2.2)
fig.savefig('out/fig1_saturation.pdf'); fig.savefig('out/fig1_saturation.png',dpi=600)
fig.savefig('out/fig1_saturation.tiff',dpi=1200,pil_kwargs={'compression':'tiff_lzw'})
fig.savefig('out/fig1_saturation.eps')
print('ok')
