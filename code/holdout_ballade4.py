import sys, os, csv, json, numpy as np, pretty_midi
sys.path.insert(0,'publish-staging/code')
from analysis import align
from scipy import stats
rng=np.random.default_rng(20261222)
score=pretty_midi.PrettyMIDI('data/score-ballade4.mid')
snotes=sorted([n for i in score.instruments for n in i.notes], key=lambda n:(n.start,n.pitch))
db=np.array(score.get_downbeats(),float); NM=len(db)
smeas=np.searchsorted(db,np.array([n.start for n in snotes]),side='right')
spitch=np.array([n.pitch for n in snotes]); stime=np.array([n.start for n in snotes])
dens=np.bincount(smeas,minlength=NM+1)[1:NM+1].astype(float)
rows=[r for r in csv.DictReader(open('data/maestro-v3.0.0.csv',encoding='utf-8')) if 'Ballade' in r['canonical_title'] and 'Op. 52' in r['canonical_title']]  # all 8 MAESTRO recordings of Op. 52 (2006-2017)
print('perfs:',len(rows), [r['year'] for r in rows])
Durs,Vels,matchr=[],[],[]
for r in rows:
    pm=pretty_midi.PrettyMIDI(os.path.join('data/maestro-midi/maestro-v3.0.0',r['midi_filename']))
    pnotes=sorted([n for i in pm.instruments for n in i.notes], key=lambda n:(n.start,n.pitch))
    mapping=align(pnotes,spitch); matched=mapping>=0
    matchr.append(matched.mean())
    xs=stime[mapping[matched]]; ys=np.array([n.start for n in pnotes])[matched]
    o=np.argsort(xs); xs,ys=xs[o],np.maximum.accumulate(ys[o])
    bnd=np.interp(db,xs,ys); dur=np.append(np.diff(bnd),np.nan)
    pmeas=np.where(matched,smeas[np.clip(mapping,0,len(smeas)-1)],-1)
    vels=np.array([n.velocity for n in pnotes],float); vmed=np.median(vels[matched])
    mvn=np.full(NM,np.nan)
    for mm in range(1,NM+1):
        sel=pmeas==mm
        if sel.sum()>0: mvn[mm-1]=(vels[sel]/vmed).mean()
    Durs.append(dur); Vels.append(mvn)
D=np.array(Durs); Dn=D/np.nanmedian(D,axis=1,keepdims=True); V=np.array(Vels)
def cv(X): return np.nanstd(X,axis=0)/np.nanmean(X,axis=0)
dur_cv=cv(Dn); vel_cv=cv(V)
ok=~np.isnan(dur_cv)&(dens>0)
print(f"match rates: {[round(float(x),3) for x in matchr]}")
print(f"measures usable: {ok.sum()}/{NM}")
print(f"tempo CV mean={np.nanmean(dur_cv):.3f} vel CV mean={np.nanmean(vel_cv):.3f}")
top=np.argsort(np.where(ok,dur_cv,-1))[-12:]+1
print('top tempo-CV measures:', sorted(top.tolist()))
topv=np.argsort(np.where(ok,vel_cv,-1))[-12:]+1
print('top vel-CV measures:', sorted(topv.tolist()))
print('rho dens-tempo:', stats.spearmanr(dens[ok],dur_cv[ok]).statistic, 'dens-vel:', stats.spearmanr(dens[ok],vel_cv[ok]).statistic)
# clustering: variance of CV profile vs deviation-permutation null
logD=np.log(Dn[:,ok]); prof=np.nanmean(logD,0); dev=logD-prof
obs_var=np.nanvar(dur_cv[ok])
null_vars=[]
for _ in range(500):
    dev2=np.array([rng.permutation(dev[i]) for i in range(dev.shape[0])])
    null_vars.append(np.nanvar(cv(np.exp(prof+dev2))))
print(f"clustering: obs var={obs_var:.5f} null median={np.median(null_vars):.5f} p={(np.array(null_vars)>=obs_var).mean():.4f}")
# boundary-free check: CV in final 15 measures vs rest (coda region of Ballade 4 ~ m.226+)
idx=np.where(ok)[0]
print(f"last-15-measures tempo CV mean={dur_cv[idx[-15:]].mean():.3f} vs rest={dur_cv[idx[:-15]].mean():.3f}")
json.dump({'dur_cv':dur_cv.tolist(),'vel_cv':vel_cv.tolist(),'dens':dens.tolist(),'match':[float(x) for x in matchr]},open('data/holdout-ballade4.json','w'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Noto Sans CJK SC'
fig,ax=plt.subplots(2,1,figsize=(10,4.4),sharex=True)
ax[0].plot(np.arange(1,NM+1),dur_cv,color='#3b6ea5'); ax[0].set_ylabel('速度分歧 CV'); ax[0].set_title('附录图：肖邦《第四叙事曲》分歧地图（8 段演奏，留出验证）',fontsize=10)
ax[1].plot(np.arange(1,NM+1),vel_cv,color='#a53b3b'); ax[1].set_ylabel('力度分歧 CV'); ax[1].set_xlabel('小节')
plt.tight_layout(); plt.savefig('data/figA-holdout-ballade4.png',dpi=200)
print('fig saved')
