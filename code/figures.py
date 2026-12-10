#!/usr/bin/env python3
"""Figures (illustration only, floating point; needs numpy and matplotlib).
fig-walk.pdf: the two transverse log-multipliers along the schedule of Theorem A.
fig-subtile.pdf: sampled points of the subtile of letter 0 for a REDUCED schedule (runs 6*8^j, 10*8^j),
with one lattice cell drawn to scale. Neither figure is a proof ingredient."""
import sys, numpy as np, matplotlib
matplotlib.use("Agg"); matplotlib.rcParams["pdf.fonttype"] = 42
import matplotlib.pyplot as plt
outdir = sys.argv[1] if len(sys.argv) > 1 else "."
INK, ACC = "#1B3842", "#8F3947"
D = np.array([[2,3,1],[3,6,4],[1,4,5]]); E = np.array([[5,0,4],[0,9,4],[4,4,5]])
r = np.sort(np.roots([1,-5,6,-1]).real)
w = lambda t: np.array([1, t-1, (t-1)/(t-2)])
W = np.vstack([w(r[0]), w(r[1])])
loglam = {'d': (2*np.log(r[0]), 2*np.log(r[1])), 'e': (6*np.log(1-r[0])-2*np.log(r[0]), 6*np.log(r[1]-1)-2*np.log(r[1]))}
mat = {'d': D, 'e': E}
def schedule(T0, stages):
    seq = []
    for j in range(stages):
        T = T0*8**j
        seq += ['d']*T + ['e']*(5*T//3) + seq[:j]
    return seq
# Figure: log-multiplier walk for Theorem A (stages 0 and 1)
seq = schedule(60, 2)
L = np.zeros((len(seq)+1, 2))
for n, s in enumerate(seq): L[n+1] = L[n] + loglam[s]
fig, ax = plt.subplots(figsize=(7.2, 3.2))
ax.plot(L[:,0], c=ACC, lw=1.4, label=r"$\log x_n$ (multiplier on $\xi$)")
ax.plot(L[:,1], c=INK, lw=1.4, label=r"$\log y_n$ (multiplier on $\eta$)")
ax.axhline(0, c="0.6", lw=0.6)
ax.set_xlabel("number $n$ of rules applied"); ax.set_ylabel("natural logarithm")
ax.legend(fontsize=8, frameon=False); fig.tight_layout(); fig.savefig(f"{outdir}/fig-walk.pdf")
print("walk: peak log y over stage 0 = %.2f, log x at end of stage 0 = %.3f" % (L[:161,1].max(), L[160,0]))
# Figure: reduced-scale subtile sample (invariant measure on addresses, sorted images)
rng = np.random.default_rng(20261210)
def sorted_images(M): return [sum(([i]*M[i][j] for i in range(3)), []) for j in range(3)]
img = {'d': sorted_images(D), 'e': sorted_images(E)}
seq = schedule(6, 3); N = len(seq)
mult = np.exp(np.vstack([np.zeros(2), np.cumsum([loglam[s] for s in seq], axis=0)]))
h = [np.ones(3)]
for s in seq:
    nh = h[-1] @ mat[s]; h.append(nh/nh.max())
u = np.abs(np.linalg.eigh(D)[1][:, -1]); u /= u.sum()
# top type i has probability proportional to h_N(i) u_i, so every full address path
# ending in type i has probability proportional to u_i (the invariant address law)
pt0 = h[N]*u; pt0 /= pt0.sum()
S = 40000; typ = rng.choice(3, size=S, p=pt0); pt = np.zeros((S, 2))
for n in range(N-1, -1, -1):
    s = seq[n]; new = np.empty(S, dtype=int)
    for a_ in range(3):
        word = img[s][a_]; idx = np.where(typ == a_)[0]
        if len(idx) == 0: continue
        wts = np.array([h[n][c] for c in word]); wts /= wts.sum()
        k = rng.choice(len(word), size=len(idx), p=wts)
        pref = np.zeros((len(word), 3))
        for t in range(1, len(word)): pref[t] = pref[t-1]; pref[t, word[t-1]] += 1
        pt[idx] += (pref[k] @ W.T) * mult[n]; new[idx] = np.array(word)[k]
    typ = new
P = pt[typ == 0]
I3 = np.eye(3); l1 = W @ (I3[1]-I3[0]); l2 = W @ (I3[2]-I3[0])
cov = abs(l1[0]*l2[1]-l1[1]*l2[0])
H, _, _ = np.histogram2d(P[:,0], P[:,1], bins=[np.arange(-3,5,1.0), np.arange(0,2400,4.0)])
print("subtile sample: %d points of type 0; occupied 1x4 boxes cover area %d; lattice covolume %.4f" % (len(P), 4*(H>0).sum(), cov))
fig, ax = plt.subplots(1, 2, figsize=(7.2, 3.4))
ax[0].scatter(P[:,0], P[:,1], s=0.3, c=INK, alpha=.5, lw=0)
ax[0].set_xlabel(r"$\xi$-coordinate"); ax[0].set_ylabel(r"$\eta$-coordinate")
ax[0].set_title("sampled points of the subtile of letter 0", fontsize=9)
c = np.median(P, axis=0); sel = (abs(P[:,0]-c[0]) < 6) & (abs(P[:,1]-c[1]) < 12)
ax[1].scatter(P[sel,0], P[sel,1], s=1.2, c=INK, alpha=.6, lw=0)
o = c-(l1+l2)/2; cell = np.array([o, o+l1, o+l1+l2, o+l2, o])
ax[1].plot(cell[:,0], cell[:,1], c=ACC, lw=1.5, label="one lattice cell (area %.2f)" % cov)
ax[1].set_xlim(c[0]-6, c[0]+6); ax[1].set_ylim(c[1]-12, c[1]+12)
ax[1].set_title("detail, same coordinates", fontsize=9); ax[1].legend(fontsize=7, loc="upper right", framealpha=1)
ax[1].set_xlabel(r"$\xi$-coordinate"); fig.tight_layout(); fig.savefig(f"{outdir}/fig-subtile.pdf")
