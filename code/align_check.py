import sys, os, csv, numpy as np, pretty_midi
sys.path.insert(0,'publish-staging/code')
from analysis import align
from scipy import stats
DATA='data'
score=pretty_midi.PrettyMIDI(os.path.join(DATA,'score-ballade1.mid'))
snotes=sorted([n for i in score.instruments for n in i.notes], key=lambda n:(n.start,n.pitch))
db=np.array(score.get_downbeats(),float)
smeas=np.searchsorted(db,np.array([n.start for n in snotes]),side='right')
spitch=np.array([n.pitch for n in snotes]); NM=len(db)
score_per_meas=np.bincount(smeas,minlength=NM+1)[1:NM+1]
rows=[r for r in csv.DictReader(open(os.path.join(DATA,'maestro-v3.0.0.csv'),encoding='utf-8')) if r['canonical_title'].startswith('Ballade No. 1')]
match_rates=[]
for r in rows:
    pm=pretty_midi.PrettyMIDI(os.path.join(DATA,'maestro-midi/maestro-v3.0.0',r['midi_filename']))
    pnotes=sorted([n for i in pm.instruments for n in i.notes], key=lambda n:(n.start,n.pitch))
    mapping=align(pnotes,spitch)
    matched_score=np.zeros(len(snotes),bool); matched_score[mapping[mapping>=0]]=True
    per=np.array([matched_score[smeas==m].mean() if (smeas==m).sum() else np.nan for m in range(1,NM+1)])
    match_rates.append(per)
mr=np.nanmean(match_rates,axis=0)[:258]
D=np.load('data/meas_dur_v2.npy'); dur_cv=D[:,:258].std(0)/D[:,:258].mean(0)
print(f"corr(match_rate, durCV)={stats.spearmanr(mr,dur_cv).statistic:.3f}")
hot=[5,64,102,202,252]
for m in hot: print(f"m{m}: match_rate={mr[m-1]:.3f} durCV={dur_cv[m-1]:.3f}")
print(f"mean match rate overall={mr.mean():.3f}; hotspot mean={np.mean([mr[m-1] for m in hot]):.3f}")
np.save('data/match_rate.npy',mr)
