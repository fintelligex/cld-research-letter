import json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
r96=json.load(open('res.json')); r63=json.load(open('res63.json'))
plt.rcParams.update({'font.size':8,'axes.linewidth':0.6,'font.family':'DejaVu Sans'})
cm=1/2.54
fig,ax=plt.subplots(1,2,figsize=(12*cm,5.8*cm))
# (a) Lorenz-63
for T,ls,mk in [(500,'--','s'),(2000,'-','o')]:
    ms=[r['m'] for r in r63 if r['noise']==0.0 and r['T']==T]
    v=[r['r2'] for r in r63 if r['noise']==0.0 and r['T']==T]
    ax[0].plot(ms,v,ls=ls,marker=mk,ms=3,lw=1.1,color='#0072B2',label=f'$T={T:,}$')
ax[0].set_xlabel('Delays, $m$'); ax[0].set_ylabel(r'Recovery of unobserved variables, $R^2$')
ax[0].set_ylim(0,1.02); ax[0].legend(frameon=False,fontsize=7,loc='lower right')
ax[0].text(0.30,0.42,'3 variables, 1 channel',transform=ax[0].transAxes,fontsize=7,va='top')
# (b) Lorenz-96
col={1:'#D55E00',2:'#009E73',4:'#6A3D9A'}; mk={1:'o',2:'^',4:'D'}
for c in (1,2,4):
    for T,ls in [(2000,'-'),(40000,'--')]:
        pts=[(r['dim'],r['r2']) for r in r96 if r['noise']==0.0 and r['c']==c and r['T']==T]
        ax[1].plot([p[0] for p in pts],[p[1] for p in pts],ls=ls,marker=mk[c],ms=3,lw=1.1,color=col[c])
    ax[1].plot([],[],color=col[c],marker=mk[c],ms=3,lw=1.1,label=f'$c={c}$')
ax[1].plot([],[],'k-',lw=1.1,label='$T=2{,}000$'); ax[1].plot([],[],'k--',lw=1.1,label='$T=40{,}000$')
ax[1].legend(frameon=False,fontsize=6.5,loc='lower right',ncol=2,handlelength=1.6,columnspacing=1.0,bbox_to_anchor=(1.02,-0.02))
ax[1].set_xlabel('Coordinates, $c\\times m$'); ax[1].set_ylim(0,1.02); ax[1].set_xlim(0,42)
ax[1].text(0.04,0.97,'10 variables, $c$ channels',transform=ax[1].transAxes,fontsize=7,va='top')
for a,lab in zip(ax,['(a)','(b)']):
    a.spines[['top','right']].set_visible(False); a.tick_params(width=0.6,length=2.5)
    a.text(-0.02,1.04,lab,transform=a.transAxes,fontsize=8,fontweight='bold',va='bottom',ha='right')
plt.tight_layout(w_pad=2.0)
fig.savefig('fig_takens.pdf'); fig.savefig('fig_takens.eps'); fig.savefig('fig_takens.png',dpi=600)
fig.savefig('fig_takens.tiff',dpi=1200,pil_kwargs={'compression':'tiff_lzw'})
print('ok')
