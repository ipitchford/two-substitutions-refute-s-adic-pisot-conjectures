#!/usr/bin/env python3
"""Read a single elementary symbol of the schedule of Theorem B (Section 5) using integer arithmetic.

Examples
    python3 directive.py
    python3 directive.py 0 2783233287360900895548463274489795
    python3 directive.py --stage 2

All indices are zero-based. The negative past ends in e at -1.
The saved certificate gives ell and the numerator of Q. Recompute it using
python3 check.py and compare to check-output.txt before relying on the data.
"""
import argparse
from math import isqrt
from pathlib import Path
from check import p, q, r, s, k

def parameters():
    data = Path(__file__).with_name("check-output.txt").read_text()
    pairs = {a: int(b) for line in data.splitlines() if " = " in line
             for a, b in [line.split(" = ")] if a in ("k", "ell", "Q_numerator")}
    if pairs["k"] != k:
        raise ValueError("mismatched certificate denominator")
    return pairs["ell"], pairs["Q_numerator"]

ell, Qnum = parameters()
# A grouped word is (d^a e^b)^n.
WORDS = ((p,q,k), (r,s,ell))

def stages(num=Qnum, den=k, words=WORDS):
    lens = tuple((a+b)*n for a,b,n in words)
    first, j, top, bot, start = [], 0, 1, 1, 0
    while True:
        N = top // bot
        # Maintain the prefix of grouped letters. At most ceil(sqrt(j+1))
        # are needed for the next stage. Extend lazily to avoid losing
        # the information on earlier stages when a longer copy is needed.
        need = isqrt(j)
        if need > len(first):
            first = prefix(need, num, den)
        back = first[:need]
        e_start = start + N*lens[0]
        copy_start = e_start + N*lens[1]
        end = copy_start + sum(lens[a] for a in back)
        yield j, N, start, e_start, copy_start, end, back
        start, j, top, bot = end, j+1, top*num, bot*den

def prefix(count, num, den):
    # Stores the requested number of grouped symbols, not elementary ones.
    a, j, top, bot = [], 0, 1, 1
    while len(a) < count:
        n = top // bot
        for i in (0,1):
            a.extend([i] * min(n, count - len(a)))
        a += a[:min(isqrt(j), count-len(a))]
        j, top, bot = j+1, top*num, bot*den
    return a

def at(index, num=Qnum, den=k, words=WORDS):
    if index < 0:
        return "de"[index % 2]
    for _, _, lo, mid, hi, stop, back in stages(num, den, words):
        if index >= stop:
            continue
        if index < mid:
            t, offset = 0, index-lo
        elif index < hi:
            t, offset = 1, index-mid
        else:
            offset = index-hi
            for t in back:
                a,b,n = words[t]
                if offset < (a+b)*n:
                    break
                offset -= (a+b)*n
        a,b,_ = words[t]
        return 'd' if offset % (a+b) < a else 'e'

def verify():
    # Control by literal expansion of a reduced problem, including noninteger
    # growth, repeated prefixes, and distinct lengths of the two grouped words.
    for num,den in ((3,2),(2,1)):
        words = ((2,3,2),(3,1,3))
        u, v = ('ddeee'*2, 'ddde'*3)
        seq = ''
        for j in range(8):
            n = num**j // den**j
            seq += 'A'*n + 'B'*n
            seq += seq[:isqrt(j)]
        literal = ''.join(u if a=='A' else v for a in seq)
        for i,c in enumerate(literal):
            if at(i,num,den,words)!=c:
                raise ValueError((i,c))
        print('PASS literal control', num,den, 'positions', len(literal))
    for j,N,lo,mid,hi,end,back in stages():
        if j>6:
            break
        if not (N == Qnum**j // k**j and
                at(lo) == 'd' and at(lo+p-1) == 'd' and
                at(lo+p) == 'e' and at(mid-1) == 'e' and
                at(mid) == 'd' and at(mid+r) == 'e' and at(hi-1) == 'e' and
                at(end-1) == 'e' and at(end) == 'd'):
            raise ValueError(('boundary',j))
        if back and not all(at(hi+i)==at(i) for i in [0,p-1,p,(p+q)*k-1,end-hi-1]):
            raise ValueError(('copy',j))
    if ''.join(at(i) for i in range(-6,0)) != 'dedede':
        raise ValueError('past')
    print('PASS main schedule, stage boundaries 0 to 6, copies, past')

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--stage',type=int)
    ap.add_argument('index',nargs='*',type=int)
    args=ap.parse_args()
    if args.stage is None and not args.index:
        verify()
    if args.stage is not None:
        if args.stage<0:
            ap.error('stage must be nonnegative')
        for j,N,lo,mid,hi,end,back in stages():
            if j==args.stage:
                for name,value in zip(('stage','N','start','second_run','copy','end_exclusive','grouped_prefix'),
                    (j,N,lo,mid,hi,end,''.join('DE'[a] for a in back))):
                    print(name,value)
                break
    for i in args.index:
        print(i,at(i))
