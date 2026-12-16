# NEE51-2. The two-extreme martingale with effective opposite prices

This is an ordinary stopped martingale estimate. Its application to actual N418 contacts and fractional pressure moments is separate in NEE51-3. The estimate is independent of the clocks of other positions and needs one continued high coordinate only. It includes a penalty for attaining a lower signed record **after** the other sign has already reached a higher maximum.

Fix $P>2$ and put $c=P-1$, $\beta=1/c$. Let $z$ be an ordinary continuous real local martingale, with allowance for earlier killing. Initialize at any $r>0$ with $|z_0|\le r$, and form
\[
 R(t)=\max(r,\sup_{s\le t}|z(s)|),\qquad
 U_\pm(t)=\max\left(r,\sup_{s\le t}\frac{P(\pm z(s))-R(s)}{P-1}\right).
\]
Then $U_\pm\le R$, and at least one equals $R$. Starting from an observed new record of the positive sign, keep that sign active up to the first time $z=-R$, then keep the negative sign active up to $z=R$, and so on. One can start in either orientation at the first hit of $|z|=r$. In the active orientation use $y=\pm z$ and $x=U_{\rm opposite}/R$. At an orientation change both $U$'s equal $R$. At all times $x=\min(U_+,U_-)/R$. Suppose a retained path through reaching $R=l>r$ requires $x\ge\beta$, or more generally $x\ge\beta'$ with $0<\beta'\le\beta$. For $q>0$ put
\[
 I(q,P,\beta')=
 q\int_{\beta'}^1 u^{q-1}
            \left(\frac{P+1+(P-1)u}{2P u}\right)^{P/(P+1)}du .       \tag{1}
\]
If $I(q,P,\beta')<1$, the probability of that retained event is at most
\[
                          C(q,P,\beta')(r/l)^q.                     \tag{2}
\]
All estimates apply conditionally at an ordinary restart. No survival is presumed. The event may have other restrictions ignored by (2).

## 1. Exact martingale and stopping

Set
\[
 g(u)=u^{q-1}\left(\frac{P+1+(P-1)u}{2P u}\right)^{P/(P+1)},
 \quad f(x)=1/q-\int_x^1 g(u)\,du,\quad a(x)=q f(x)-xg(x).
\]
Writing $w(x)=(1+(P-1)x)/P$, direct differentiation gives
\[
 f'=g,\quad a(1)=0,\quad a'(x)=g(x)/(1+w(x)).
\]
In an active interval the quantity
\[
               V=R^q\bigl[f(x)+(y/R-1)a(x)\bigr]                   \tag{3}
\]
has differential $R^{q-1}a(x)\,dy$. Indeed the variation in $R$ at a new absolute maximum has coefficient proportional to $q f-x f'-a=0$ there, because $y=R$ on that support. The coefficient of the opposite $U$ increment is proportional to $f'-(1+w(x))a'=0$ there, since $y/R=-w(x)$ at each such increase. The $y$ dependence is affine. At orientation changes $a(1)=0$ gives agreement independently of orientation. On ordinary compact intervals there are only finitely many changes by continuity and $r>0$. Before the first hit of $|z|=r$, $V=r^q/q$. Thus these formulas define a single continuous local martingale. On the region $x\ge\beta'$ we have $a\le0$ and $V\ge f(\beta') R^q$, and $f(\beta')>0$ by hypothesis. Use a slightly smaller positive lower cutoff if equalities at the barrier are allowed, then stop on loss of the enlarged condition, earlier killing, or the proposed larger record. Localization and Fatou prove (2).

The exponent calculation is sharp for this scalar survival rule with strict barrier. If $I(q,P,\beta')=1$, stop ordinary real Brownian motion at $x=\beta'$ or $R=l$. Hitting the former from above requires $y=R$ by continuity and the supports of the two variations, so $V=0$ there. At first reaching $R=l$ the value is at most $l^q/q$ for $y=R$. At simultaneous contact use the zero value. The stopped process is bounded and stops a.s. by the ordinary exit of $[-l,l]$. Consequently the survival probability is at least $(r/l)^q$ in this scalar experiment. For example at $q=1$ this rules out a uniform exponent strictly larger than one from this survival condition alone at the critical barrier.

## 2. The simpler rule and a variable price

Without charging the absolute record at the time of the signed excursion, the earlier budget would be $U_\pm=\max(r,\sup(\pm z))$. The identical derivation uses $w(x)=x$. At $q=1$ one can double the normalization and write
\[
        V=A+B+z\log(B/A),\qquad A=U_+,\quad B=U_-,
\]
which is positive and comparable with the larger record as long as $\beta'+1+\log\beta'>0$ and the ratio is at least $\beta'$. Here $dV=\log(B/A)\,dz$ directly. This simpler criterion gives the threshold $\beta'>0.27846\ldots$ from the positive root of the equality. The better criterion (1) keeps the chronology in the record costs.

More generally let $w$ be any continuous strictly increasing function of the normalized opposite budget with $0<w(x)\le1$, $w(1)=1$, on the range tested. Suppose the budget grows only when $y=-Rw(x)$, cannot increase $x$ above one and resets to full at each switch. This includes defining the opposite budget by the supremum of $R\,w^{-1}(-y/R)$ on the portions where the inverse is defined, seeded initially at $r$. The exact replacement in (1) and (3) uses
\[
 g(u)= u^{q-1}\exp\!\left(\int_u^1\frac{dt}{t(1+w(t))}\right).
\]
Indeed $a'=g/(1+w)$. Larger $w$ weakens access and monotonically decreases this integral test. A lower bound valid for the necessary cost of attaining each normalized credit may be used by enlarging the accessible budgets. In applying such a bound to genuine motions one needs the credit to be valid at the record times only, since between successive absolute records $x$ cannot decrease.

## 3. One explicit sufficient price at $q=1$

For $P=14/3$ and $\beta=3/11$, $I(1,P,\beta)<1$. The integrand decreases, so the following rational upper sum is a small reproducible certificate. At $N=256$ use the left endpoints $u_j=(3N+8j)/(11N)$, $0\le j<N$. Round each value up to a multiple of $10^{-6}$ by integer comparison. The sum of the integer numerators is $351751229$, giving upper bound $8\cdot351751229/(11\cdot256\cdot10^6)<1$.

```python
N = 256
total = 0
for j in range(N):
    a = 3*N + 8*j
    C, D = 187*N + 11*a, 28*a
    lo, hi = 0, 4000000
    assert hi**17 * D**14 >= 10**102 * C**14
    while hi-lo > 1:
        m = (hi + lo)//2
        if m**17 * D**14 >= 10**102 * C**14:
            hi = m
        else:
            lo = m
    total += hi
assert total == 351751229
assert 8*total < 11*N*10**6
```

Hence the test allows a slightly smaller ratio than $3/11$ and a slightly larger exponent than one simultaneously. The numerical value is only a sufficient bound. The integral criterion itself avoids numerical choices. For each fixed finite $P>2$ one has $I(q,P,1/(P-1))\to0$ as $q\downarrow0$, giving a positive (possibly small) exponent.
