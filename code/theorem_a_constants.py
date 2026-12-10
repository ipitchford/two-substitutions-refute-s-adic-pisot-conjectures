#!/usr/bin/env python3
"""Exact rational checks of every numerical inequality used in the proof of Theorem A
(runs 60*8^j and 100*8^j). Inputs are the rational bounds on A0, B0, C0, F0 that
check.py certifies; this script re-derives the remaining inequalities with fractions.
Only finite statements are checked; the analytic argument is in the paper."""
from fractions import Fraction as Fr

def check(ok, name):
    if not ok:
        raise SystemExit("FAIL " + name)
    print("PASS", name)

# certified by check.py (strict): lower and upper bounds
A0 = (Fr('3.238'), Fr('3.239')); B0 = (Fr('0.882'), Fr('0.883'))
C0 = (Fr('1.913'), Fr('1.915')); F0 = (Fr('4.416'), Fr('4.417'))
a = (A0[0] - 5*C0[1]/3, A0[1] - 5*C0[0]/3)          # a = A0 - 5 C0 / 3
g = (5*F0[0]/3 - 8*B0[1], 5*F0[1]/3 - 8*B0[0])      # g = 5 F0 / 3 - 8 B0
E_LOW = Fr('2.718')                                  # e > 2.718
T0 = 60
lam_max = max(A0[1], B0[1], C0[1], F0[1])            # every |log eigenvalue| < 4.417

check(T0 % 6 == 0, "T0 divisible by 6, so T/2 and 5T/3 are integers at every stage")
check(a[0] > 0 and g[0] > 0, "a > 0 and g > 0")
# copies: |s_j|,|t_j| <= lam_max * j <= T_j/100 for j >= 1 (T_j = 60*8^j)
# 4.417 j <= 0.6 * 8^j holds at j = 1 (4.417 <= 4.8) and the right side grows faster afterwards
check(all(lam_max*j <= Fr(T0*8**j, 100) for j in range(1, 60)),
      "copy log-multipliers at most T_j/100 for 1 <= j < 60 (and beyond, as 8^j outgrows j)")
# stage-to-stage ratios: exponents 8a - .01 and g - .01 exceed .28
check(8*a[0] - Fr('.01') > Fr('.28') and g[0] - Fr('.01') > Fr('.28'), "ratio exponents exceed .28 after copies")
# relative mesh errors, j >= 1 (copy allowance .01 T): margins
mx = min(C0[0]/2 - 8*a[1], A0[0]/2 - 9*a[1]) - Fr('.01')
my = min(B0[0]/2 - g[1], 7*F0[0]/6 - g[1]) - Fr('.01')
check(mx > Fr('.53') and my > Fr('.125'), "x margin > .53 and y margin > .125 for j >= 1")
# 704 e^{-.125 T} < 1/4 for T >= 480: e^{60} > 2816
check(E_LOW**60 > 4*704, "j >= 1: relative errors 704 exp(-.125 T) < 1/4 since T >= 480")
# j = 0, no copy: need 704 exp(-60 (B0/2 - g)) < 1/4 and 704 exp(-60 (C0/2 - 8a)) < 1/4
y0 = 60*min(B0[0]/2 - g[1], 7*F0[0]/6 - g[1]); x0 = 60*min(C0[0]/2 - 8*a[1], A0[0]/2 - 9*a[1])
check(y0 > 8 and x0 > 8 and E_LOW**8 > 4*704, "j = 0: both relative errors < 1/4 (exponents exceed 8, e^8 > 2816)")
# area of rectangle X0 Y0 / 4 = exp(60 (B0 - a)) / 4 against covolume bounds 32 (plane) and 72 (box)
ar = 60*(B0[0] - a[1])
check(ar > 49 and E_LOW**49 > 4*72, "coordinate area exp(60(B0-a))/4 exceeds 72 > 32")
print("T0 =", T0, "  60(B0-a) >", float(ar), "  stage-0 eta exponent 60(B0/2-g) >", float(y0))
