"""Disagreement-map analysis for Chopin Ballade No.1 Op.23 (MAESTRO v3.0.0).

Pipeline:
1. Banded DTW alignment of each performance's note sequence to the score MIDI
   (Mutopia ChopinFF/O23), cost 0/1 on pitch equality.
2. Robust measure boundaries: monotone interpolation of score downbeat times
   through matched (score-time, performance-time) pairs.
3. Per-measure RELATIVE duration (raw duration / performer median) and
   normalized key velocity (divided by performer median). All disagreement
   statistics are computed on these normalized quantities.
4. Disagreement = inter-performer coefficient of variation (population SD)
   per measure, UNSMOOTHED for inference; 3-measure smoothing only for
   display and peak localization.
5. Inference: circular permutation and within-section permutation reported
   side by side (5000 each); 7/10 subsampling centered CIs (3000);
   max-T FWER control via within-section permutation of per-performer
   log-duration deviations (2000); cluster screening table (Table 4).

Requires: MAESTRO v3.0.0 MIDI archive + maestro-v3.0.0.csv and the Mutopia
score MIDI (score-ballade1.mid) under data/. Dependencies: pretty_midi,
numpy, scipy, matplotlib. Python 3.12. Seed 20261222.
"""
import csv
import json
import os

import numpy as np
import pretty_midi
from scipy import stats

SEED = 20261222
DATA_DIR = "data"
M = 258  # inferential range; measures 259-264 are sparse/extrapolated
SECTIONS = [('引子', 1, 7), ('第一主题', 8, 35), ('过渡', 36, 67), ('第二主题', 68, 93),
            ('展开·主题变形', 94, 125), ('展开·活跃段', 126, 165), ('第二主题再现', 166, 193),
            ('第一主题再现', 194, 207), ('尾声', 208, 258)]
BOUNDS = [8, 36, 68, 94, 126, 166, 194, 208]


def align(pnotes, spitch):
    P = np.array([n.pitch for n in pnotes])
    S = spitch
    n, m = len(P), len(S)
    band = int(0.06 * max(n, m)) + 50
    INF = 1e9
    prev = np.full(m, INF)
    prev[0] = 0 if P[0] == S[0] else 1
    ptrs = []
    for i in range(n):
        lo = max(0, int(i * m / n) - band)
        hi = min(m, int(i * m / n) + band + 1)
        cur = np.full(m, INF)
        ptr = np.full(m, -1, dtype=np.int8)
        for j in range(lo, hi):
            c = 0 if P[i] == S[j] else 1
            best, bp = INF, -1
            if i > 0 and j > 0 and prev[j - 1] + c < best:
                best, bp = prev[j - 1] + c, 0
            if i > 0 and prev[j] + 1 < best:
                best, bp = prev[j] + 1, 1
            if j > lo and cur[j - 1] + 1 < best:
                best, bp = cur[j - 1] + 1, 2
            if i == 0 and j == 0:
                best, bp = c, 0
            cur[j] = best
            ptr[j] = bp
        ptrs.append(ptr)
        prev = cur
    mapping = np.full(n, -1)
    i, j = n - 1, int(np.argmin(prev))
    while i >= 0 and j >= 0:
        bp = ptrs[i][j]
        if bp == 0:
            mapping[i] = j
            i -= 1
            j -= 1
        elif bp == 1:
            i -= 1
        elif bp == 2:
            j -= 1
        else:
            break
    return mapping


def cv(x):
    return np.nanstd(x, axis=0) / np.nanmean(x, axis=0)


def sm3(x):
    y = np.full_like(x, np.nan, dtype=float)
    for i in range(len(x)):
        y[i] = np.nanmean(x[max(0, i - 1):i + 2])
    return y


def main():
    rng = np.random.default_rng(SEED)
    score = pretty_midi.PrettyMIDI(os.path.join(DATA_DIR, "score-ballade1.mid"))
    snotes = sorted([n for inst in score.instruments for n in inst.notes],
                    key=lambda n: (n.start, n.pitch))
    db = np.array(score.get_downbeats(), dtype=float)
    smeas = np.searchsorted(db, np.array([n.start for n in snotes]), side="right")
    spitch = np.array([n.pitch for n in snotes])
    stime = np.array([n.start for n in snotes])
    NM = len(db)
    rows = [r for r in csv.DictReader(open(os.path.join(DATA_DIR, "maestro-v3.0.0.csv"), encoding="utf-8"))
            if r["canonical_title"].startswith("Ballade No. 1")]
    Durs, VelsN = [], []
    for r in rows:
        pm = pretty_midi.PrettyMIDI(os.path.join(DATA_DIR, "maestro-midi/maestro-v3.0.0", r["midi_filename"]))
        pnotes = sorted([n for inst in pm.instruments for n in inst.notes],
                        key=lambda n: (n.start, n.pitch))
        mapping = align(pnotes, spitch)
        matched = mapping >= 0
        xs = stime[mapping[matched]]
        ys = np.array([n.start for n in pnotes])[matched]
        order = np.argsort(xs)
        xs, ys = xs[order], np.maximum.accumulate(ys[order])
        bnd = np.interp(db, xs, ys)
        dur = np.append(np.diff(bnd), np.nan)
        pmeas = np.where(matched, smeas[np.clip(mapping, 0, len(smeas) - 1)], -1)
        vels = np.array([n.velocity for n in pnotes], dtype=float)
        vmed = np.median(vels[matched])
        mvn = np.full(NM, np.nan)
        for mm in range(1, NM + 1):
            sel = pmeas == mm
            if sel.sum() > 0:
                mvn[mm - 1] = (vels[sel] / vmed).mean()
        Durs.append(dur)
        VelsN.append(mvn)

    D = np.array(Durs)
    V = np.array(VelsN)
    Dn = D / np.nanmedian(D, axis=1, keepdims=True)  # relative durations
    dc, vc = cv(Dn[:, :M]), cv(V[:, :M])              # unsmoothed disagreement
    st, sv = sm3(dc), sm3(vc)                         # display series
    dens = np.array([(smeas == m).sum() for m in range(1, NM + 1)], dtype=float)[:M]

    pre = np.zeros(M, bool)
    for b in BOUNDS:
        pre[b - 4:b - 1] = True
    sec_id = np.zeros(M, int)
    for i, (n, a, b) in enumerate(SECTIONS):
        sec_id[a - 1:b] = i

    def bound_circ(prof, mask, n=5000):
        obs = prof[mask].mean() - prof[~mask].mean()
        cnt = 0
        for _ in range(n):
            k = rng.integers(1, M)
            p2 = np.roll(mask, k)
            if prof[p2].mean() - prof[~p2].mean() >= obs:
                cnt += 1
        return float(obs), (cnt + 1) / (n + 1)

    def bound_block(prof, mask=pre, n=5000):
        obs = prof[mask].mean() - prof[~mask].mean()
        cnt = 0
        for _ in range(n):
            p2 = np.zeros(M, bool)
            for s in range(len(SECTIONS)):
                idx = np.where(sec_id == s)[0]
                k = int(mask[idx].sum())
                if k:
                    p2[rng.choice(idx, k, replace=False)] = True
            if prof[p2].mean() - prof[~p2].mean() >= obs:
                cnt += 1
        return float(obs), (cnt + 1) / (n + 1)

    def sub_ci(X, fn, mm=7, B=3000):
        n = X.shape[0]
        th = fn(X)
        vals = np.array([fn(X[rng.choice(n, mm, replace=False)]) for _ in range(B)])
        lo, hi = np.percentile(vals, [2.5, 97.5])
        med = np.median(vals)
        return float(th), [float(th - (hi - med)), float(th + (med - lo))]

    out = {
        'means': {'tempo': float(dc.mean()), 'vel': float(vc.mean())},
        'boundary': {'tempo_block': bound_block(dc), 'tempo_circ': bound_circ(dc, pre),
                     'vel_block': bound_block(vc), 'vel_circ': bound_circ(vc, pre)},
        'sections': {},
    }
    for n, a, b in SECTIONS:
        th, ci = sub_ci(Dn[:, :M], lambda X, a=a, b=b: cv(X)[a - 1:b].mean())
        thv, civ = sub_ci(V[:, :M], lambda X, a=a, b=b: cv(X)[a - 1:b].mean())
        out['sections'][n] = {'tempo_est': th, 'tempo_ci': ci, 'vel_est': thv, 'vel_ci': civ}

    # max-T: within-section permutation of per-performer log deviations
    logD = np.log(Dn[:, :M])
    prof_mean = logD.mean(axis=0)
    dev = logD - prof_mean
    maxima = []
    for _ in range(2000):
        dev2 = dev.copy()
        for s in range(len(SECTIONS)):
            idx = np.where(sec_id == s)[0]
            for i in range(10):
                dev2[i, idx] = rng.permutation(dev[i, idx])
        maxima.append(cv(np.exp(prof_mean + dev2)).max())
    maxima = np.array(maxima)
    out['maxt'] = {'thr95': float(np.percentile(maxima, 95)),
                   'fwer_p': {str(m): float((maxima >= dc[m - 1]).mean())
                              for m in [5, 64, 65, 102, 202, 250, 251, 252]}}

    # cluster screening (Table 4)
    def resid(x):
        X = np.column_stack([np.ones(M), np.log(np.maximum(dens, 1))])
        beta, *_ = np.linalg.lstsq(X, x, rcond=None)
        return x - X @ beta

    rt, rv = resid(dc), resid(vc)
    subsets = {'full': list(range(10)), 'dropP3': [i for i in range(10) if i != 2],
               'y2004': [0, 1, 2], 'y2011': [6, 7, 8]}
    sub_t = {k: sm3(cv(Dn[v][:, :M])) for k, v in subsets.items()}
    sub_v = {k: sm3(cv(V[v][:, :M])) for k, v in subsets.items()}

    def best_rank(series, a, b):
        return int(min((series > series[m - 1]).sum() + 1 for m in range(a, b + 1)))

    def screen(clusters, res, subs):
        res_out = {}
        for nm, a, b in clusters:
            rr = best_rank(res, a, b)
            sr = {k: best_rank(subs[k], a, b) for k in subsets}
            ns = int(min((res > res[m - 1]).sum() + 1 for m in range(a, b + 1) if dens[m - 1] >= 5))
            ok = rr <= 15 and all(sr[k] <= 26 for k in ['dropP3', 'y2004', 'y2011']) and ns <= 15
            res_out[nm] = {'range': [a, b], 'resid_best_rank': rr, 'subset_best_rank': sr,
                           'nonsparse_resid_best_rank': ns, 'pass': bool(ok)}
        return res_out

    out['screening'] = {
        'tempo': screen([('引子收束', 4, 7), ('第二主题前过渡', 63, 65), ('展开蓄势', 101, 103),
                         ('尾声前蓄势', 201, 203), ('尾声末段', 249, 256), ('孤立峰207', 207, 207)], rt, sub_t),
        'vel': screen([('第一主题展开', 28, 33), ('第二主题前', 64, 66), ('第二主题段', 76, 80),
                       ('第二主题后段', 91, 93), ('展开蓄势', 99, 101),
                       ('第二主题再现高潮', 190, 192), ('尾声前蓄势', 199, 201)], rv, sub_v),
    }

    json.dump({'cv_tempo': [round(float(v), 4) for v in dc],
               'cv_tempo_smoothed': [round(float(v), 4) for v in st],
               'cv_vel_norm': [round(float(v), 4) for v in vc],
               'cv_vel_smoothed': [round(float(v), 4) for v in sv],
               'density': dens.tolist()},
              open("ballade1-analysis-v2.json", "w"))
    json.dump(out, open("ballade1-results-v9.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
