import json, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':8,'axes.linewidth':0.6,'font.family':'DejaVu Sans'})
cm=1/2.54
def save(fig,name):
    fig.savefig(name+'.pdf'); fig.savefig(name+'.eps'); fig.savefig(name+'.png',dpi=600)
    fig.savefig(name+'.tiff',dpi=1200,pil_kwargs={'compression':'tiff_lzw'})
# ---- spectrum
s=np.array([0.9487,0.0224,0.01472,0.004489,0.00262,0.001446,0.001226,8.311e-4,5.197e-4,4.756e-4,3.346e-4,2.909e-4,2.145e-4,2.020e-4,1.466e-4])
dI=1.339
fig,ax=plt.subplots(figsize=(12*cm,6.0*cm)); k=np.arange(1,16)
ax.plot(k,s,'o',color='k',ms=3.5,label='Variance share of component')
ax.set_yscale('log'); ax.set_xlim(0.5,15.5); ax.set_xlabel('Component'); ax.set_ylabel('Share of variance')
ax.axvline(dI,color='k',ls='--',lw=0.9,label=r'$d_I=%.2f$'%dI); ax.set_xticks(k)
ax2=ax.twinx(); ax2.plot(k,np.cumsum(s),'-',color='0.35',lw=1.1,label='Cumulative share (right axis)')
ax2.set_ylim(0,1.02); ax2.set_ylabel('Cumulative share')
h1,l1=ax.get_legend_handles_labels(); h2,l2=ax2.get_legend_handles_labels()
ax.legend(h1+h2,l1+l2,frameon=False,loc='center right',fontsize=7,bbox_to_anchor=(1.0,0.55))
for a in (ax,ax2): a.spines['top'].set_visible(False); a.tick_params(width=0.6,length=2.5)
plt.tight_layout(); save(fig,'fig3_spectrum'); plt.close(fig)
# ---- by year and size
yr=[(2012,1.683,1.495,1.922),(2013,1.564,1.327,1.875),(2014,1.421,1.303,1.594),(2015,1.272,1.222,1.318),(2016,1.331,1.267,1.432),(2017,1.737,1.508,2.228),(2018,1.310,1.240,1.369),(2019,1.325,1.265,1.418),(2020,1.239,1.133,1.404),(2021,1.220,1.155,1.315),(2022,1.269,1.216,1.331),(2023,1.419,1.329,1.521),(2024,1.211,1.116,1.401),(2025,1.152,1.092,1.284),(2026,1.214,1.146,1.345)]
sz=[(250,1.217,1.146,1.333),(500,1.191,1.135,1.286),(1000,1.245,1.191,1.320),(2000,1.289,1.214,1.366),(3552,1.339,1.274,1.409)]
fig,ax=plt.subplots(1,2,figsize=(12*cm,5.4*cm),gridspec_kw={'width_ratios':[1.3,1]})
y=np.array(yr)
ax[0].errorbar(y[:,0],y[:,1],yerr=[y[:,1]-y[:,2],y[:,3]-y[:,1]],fmt='o',color='k',ms=3,lw=0.8,capsize=1.5)
ax[0].axhline(1.339,color='0.5',ls='--',lw=0.8)
ax[0].set_ylim(1.0,2.35); ax[0].set_xlabel('Calendar year'); ax[0].set_ylabel(r'Effective rank, $d_I$')
ax[0].set_xticks([2012,2016,2020,2024]); 
z=np.array(sz)
ax[1].errorbar(z[:,0],z[:,1],yerr=[z[:,1]-z[:,2],z[:,3]-z[:,1]],fmt='s-',color='k',ms=3,lw=0.8,capsize=1.5)
ax[1].set_xscale('log'); ax[1].set_xticks([250,500,1000,2000,3552]); ax[1].set_xticklabels(['250','500','1,000','2,000','3,552'],fontsize=6.3)
ax[1].set_ylim(1.0,2.35); ax[1].set_xlabel('Most recent days used'); ax[1].minorticks_off()
for a,l in zip(ax,['(a)','(b)']):
    a.spines[['top','right']].set_visible(False); a.tick_params(width=0.6,length=2.5)
    a.text(-0.02,1.04,l,transform=a.transAxes,fontsize=8,fontweight='bold',ha='right',va='bottom')
plt.tight_layout(w_pad=1.5); save(fig,'fig5_stability'); plt.close(fig)
# ---- loadings
A=np.loadtxt('loadings.csv',delimiter=',',skiprows=1)
mats=[30,60,90,120,180,270,360]; cols=plt.cm.Blues(np.linspace(0.35,1.0,7))
fig,ax=plt.subplots(1,3,figsize=(12*cm,4.6*cm),sharex=True)
tit=['PC1 (94.9%)','PC2 (2.2%)','PC3 (1.5%)']
for j in range(3):
    for m,c in zip(mats,cols):
        B=A[A[:,0]==m]; ax[j].plot(B[:,1],B[:,2+j],'-',color=c,lw=1.1)
    ax[j].set_title(tit[j],fontsize=7.5); ax[j].set_xlabel('Log-moneyness, $k$'); ax[j].axhline(0,color='0.7',lw=0.5)
    ax[j].spines[['top','right']].set_visible(False); ax[j].tick_params(width=0.6,length=2.5)
ax[0].set_ylabel('Loading (volatility points)')
# direct labels
for m,c in zip(mats,cols):
    B=A[A[:,0]==m]
    if m in (30,360): ax[0].text(B[0,1]-0.008,B[0,2],f'{m}d',fontsize=6.5,va='center',ha='right',color=c)
ax[0].set_xlim(-0.25,0.13)
ax[1].plot([],[]); 
plt.tight_layout(w_pad=0.8); save(fig,'fig4_loadings'); plt.close(fig)
print('ok')
