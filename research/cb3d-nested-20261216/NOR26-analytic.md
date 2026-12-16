# NOR26-2. Analytic boundary phases, narrow terminal layers and a quantitative obstruction to decoupling

Work in N183, N185 and NOR26-1. Constants in powers of $n$ can shrink for a fixed finite connected diagram. The disk coordinate $z_i$ of a vertex is taken at the common first stop. Conditional on the past at that stop, continue each nonterminal disk coordinate by a fresh ordinary Brownian motion to the unit circle, independently across these continuations. Write $\zeta_i$ for the resulting angles as points of the unit circle, keeping $\zeta_i=z_i$ if already on it. These continuations are just a probability coupling; they are not additional physical lifts. Each marginal has the ordinary Poisson law from its original disk point, in particular a density $1+O(\ell)$ relative to normalized arclength by N183. This follows by the stopped bounded harmonic martingale identity, without any independence before the stop.

There exist two functions $f_{\sigma,n}$ holomorphic on the disk with supremum at most 1, with
\[
                \sup_{|z|\le C\ell}|f_{\sigma,n}(z)|
                          \le e^{-n/2}                              \tag{1}
\]
for one sufficiently large fixed $C$, such that with probability tending to one:

* All vertices satisfy
\[
                 g_K(x_i)\le C_1 n^{-1-c}\log(1/\ell) .             \tag{2}
\]
* Some common sign $\sigma$ has $|f_{\sigma,n}(\zeta_i)|\ge1-n^{-c}$ at every vertex. At this sign (3) of NOR26-1 holds with the boundary values $f_{\sigma,n}(\zeta_i)$ and the angular differences of $\zeta_i$, with errors $O(n^{-c})$.
* For any one fixed edge $i,j$, the joint law of the two completed angles is at total variation distance tending to one from the product of their marginals. More quantitatively there is an event determined by those two angles with joint probability tending to one and product probability $O(n^{-c})$. Consequently their relative entropy with respect to that product is at least $c'\log n$ for all large $n$, using the convention of infinite relative entropy for a singular law.

## Analytic truncation

By the distortion bounds in N183 choose $r_0=C_0\ell$ with $C_0$ fixed so large that $|\Phi(z)|\le1/2$ for $|z|\ge r_0$. On $|z|=r_0$ there is also a fixed positive lower bound on $|\Phi|$, by the simple-pole expansion and $d\asymp\ell$. Take in this annulus the analytic function
\[
 f^*_{\sigma,n}(z)=e^{-n}A(z)\sqrt{1-\Phi(z)}\,W_\sigma(\Phi(z),1)
\]
of NOR26-1, with the same branches. On the inner circle its modulus is $\le C\ell^{-1/2}e^{-n}\le e^{-3n/4}$ by the fixed compact range and the bound on $A$. The same estimate holds on $|z|=2r_0$ after enlarging $C$. On the outer annulus $1/2<|z|<1$,
\[
              |z|^{1/2}|f^*_{\sigma,n}(z)|\le 1+C e^{-n}.
\]
Indeed the odd part is a half-difference of the two determinations, so for $|\Phi|\le1/4$ this follows directly from $J\le e^n$. This small-modulus condition holds here for large $n$.

Remove the negative Laurent powers using their coefficient bounds on $|z|=r_0$. Their sum on $|z|\ge2r_0$ has modulus $\le Ce^{-3n/4}$. The remaining Taylor series is holomorphic in the disk, and by the maximum principle on circles approaching radius 1 has norm $\le 1+C'e^{-3n/4}$. Normalize by this upper bound to get $f_{\sigma,n}$. This proves (1) with $C=2C_0$ by the maximum principle on $2r_0$. For $|z|\ge1/2$, including the transported radial limits, $f_{\sigma,n}$ differs from the NOR26-1 expression by $O(e^{-n/2})$.

Logarithmic interpolation gives
\[
      \log|f_{\sigma,n}(z)|
          \le -\frac{n\log(1/|z|)}{2\log(1/(2r_0))}
                     \quad (2r_0<|z|<1).
\]
Apply it at the common large sign of NOR26-1 to obtain (2). This also follows directly from the profile estimate with the improved endpoint lower bound.

## Passage to boundary measurements

For a noncontacting endpoint on the event of (2), the conditional probability of a movement larger than $n^{-1/4}$ in angle is bounded by $C n^{1/4}(1-|z_i|)$ by the Poisson kernel. On the same event the selected sign is measurable at the joint stop and
\[
 {\bf E}\bigl[|f_{\sigma,n}(\zeta_i)-f_{\sigma,n}(z_i)|^2
               \mid\text{stopped history}\bigr]
                       \le1-|f_{\sigma,n}(z_i)|^2\le C n^{-c_1}
\]
for some $c_1>0$. Use the Poisson identity for bounded holomorphic functions. A contacting coordinate already has the indicated radial boundary value almost surely. Markov's inequality, the fixed number of vertices and the angular separation $>H=n^{-1/160}$ from NOR26-1 preserve the cyclic choices and the phase formula with a reduced positive exponent. The completion therefore changes none of the conclusions asserted above about this sign.

## Separation of the joint law

For a sign put $P_\sigma(z)=z f_{\sigma,n}(z)^2$. This is a disk map vanishing at zero. For either marginal $\nu_j$ and any unit complex $\alpha$,
\[
  \nu_j\bigl\{\zeta:|P_\sigma(\zeta)-\alpha|<q\bigr\}
                        \le C q,\qquad 0<q<1/4.                      \tag{3}
\]
To prove this use normalized arclength first. The real part of
$(1+(1-q)\bar\alpha P_\sigma)/(1-(1-q)\bar\alpha P_\sigma)$
is positive harmonic with mean one and has boundary value at least $1/(4q)$ on the indicated set. This function is bounded for fixed $q$. The marginal density bound gives (3). No phase of a vanishing profile is used.

By the boundary phase formula, with probability tending to one there is a sign for which
\[
 |P_\sigma(\zeta_i)|\ge 1-q,\qquad
                 |P_\sigma(\zeta_i)+P_\sigma(\zeta_j)|\le q
\]
where $q=n^{-c_2}$ for a sufficiently small fixed $c_2>0$. Under the product law, condition on $\zeta_i$ and apply (3) at $-\alpha=-P_\sigma(\zeta_i)/|P_\sigma(\zeta_i)|$ with radius $2q$. Summing over the two signs gives probability at most $Cq$. This proves the total variation and event bounds. The entropy estimate follows already by the binary partition into that event and its complement, using Jensen's inequality separately on the two pieces.

This excludes any attempt to assign independent terminal angles, even after the independent completions. It does not exclude a singular coupling or a rapidly changing density on the actual lifted meridian. The reasoning uses the same physical puncture assumptions as NOR26-1, and gives no necessary odd return of two real ovals.
