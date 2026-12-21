# A finite weak-sign obstruction for the spherical receiver

This is an author consequence of **edge-limit-collar.md**, **edge-limit-one-path.md** and **edge-limit-real.md**, using the actual complex total throughout and only one real reading. It quantifies the finite test (6) of the prompt by a centered disk made available by the clean analytic spherical collar. It does not assume a centered disk for a general smooth wall.

## 1. Physical and arithmetic parameters

Use the geometry and one-clear-path hypotheses of **edge-limit-real.md**, that is, a fixed positive non-right receiver tilt $\epsilon$, a uniformly clean whole spherical intersection circle, compact positive dimensionless wave numbers and one fixed-width fluid route of bounded length to the enclosing shell. Keep
$$
   \alpha=\pi/2-\epsilon,\quad
   \mathcal M=1+\|U\|_{L^2(G_A\cap B_{R'}(C))},\quad
   h=\Re(\eta\,\partial_x U)|_{x=0},\qquad |\eta|=1 .
$$
The field in the norm is complex. The real analytic $h$ is complexified in real mirror coordinates as in **edge-limit-real.md**. In the notation below $\beta_s>0$ is a sampling exponent, distinct from any meridian angle. Use
$$
 \lambda_i=\frac{\pi}{12(i+1)},\
 e_i=n\cos\lambda_i+n^\perp\sin\lambda_i,\
 \tau(w)=(D+w^{1/\beta_s})^{-1},\qquad
 i(j)=v_2(j),\quad
 X_j^-=P+\tau(2j)e_{i(j)},\quad
 X_j^+=P+\tau(2j+1)e_{i(j)} ,
$$
where $D>0$, and for the schedule of the prompt one can take $\beta_s=3$. All statements about $j$ apply to sufficiently large $j$, so the intervals are visible in the clean collar. No behavior at the finitely many early indices is needed. Define
$$
             d_j=\sqrt{\big(h(X_j^-)h(X_j^+)\big)_+}.
$$
Thus $d_j=0$ includes every exact endpoint equality and every weak sign pass, also when the zero moves within the interval.

Define a nondecreasing cost function for integer $l\ge1$ by
$$
 \mathscr D(l)=
 \begin{cases}
 l,&\alpha/\pi\in\mathbb Q,\\
 l+\displaystyle\sum_{k=1}^l\log |\cos(k\alpha)|^{-1},
                                &\alpha/\pi\notin\mathbb Q.
 \end{cases}                                                       \tag{S1}
$$
The rational case uses the spherical curvature resonance argument in the companion notes. In the irrational case the estimate keeps the actual small divisors. For rational angles and Diophantine irrational angles, $\mathscr D(l)\le C l$; the latter fact is proved below. No bound of this form is assumed for arbitrary Liouville angles.

Here are the main conclusions.

* For each sufficiently large integer $l$, put $m=\lceil C_1\mathscr D(l)\rceil$ with a fixed sufficiently large constant. Either $\mathcal M\ge c_1 e^{c_2 l}$ or some **one** direction $0\le i<m$ has at most $C_2 m$ weak sign passes among **all** its scheduled indices $j\ge m^{C_3}$. There is also a weighted restriction (S6) covering smaller indices.
* For the same direction and any large dyadic block $J\le j<2J$, $J\ge m^{C_3}$, at most $C_2 m$ of its scheduled indices can have
$$
                          d_j\le e^{-C_4 m\log J}.                 \tag{S2}
$$
The constants are fixed by the geometry, frequency range, tilt and schedule. The direction can depend on the body and on $l$ but not on $J$.
* Consequently if $\mathscr D(l)\le C l$, simultaneous weak signs through $N$ force $\mathcal M\ge c N^a$ for some $a>0$. More precisely, for any fixed $0<\delta<1$, on each large block $[J,2J)$ either $\mathcal M\ge c_\delta J^{a_\delta}$ or at least $c_\delta J^{1-\delta}$ indices have
$$
                      d_j> e^{-C_\delta(\log J)^2}.               \tag{S3}
$$
For **every** fixed tilt, including arbitrary irrational angles, any fixed bound on $\mathcal M$ yields a fixed finite direction list and, in one of its directions, at most a fixed number of exact weak passes on the whole tail, with at least $cJ$ indices satisfying $d_j>J^{-C}$ on each large block. For these last bounds the constants depend on the given bound on $\mathcal M$.
* If the schedule can be chosen freely subject to the same first $m$ directions, a block with $C_2m$ or more successes in each direction at sufficiently large separated indices already incurs the exponential cost just stated, after increasing the count constant strictly. In particular $O(m^2)$ well-distributed exact weak-sign tests can enforce an $e^{c m}$ field cost at rational or Diophantine angles. This is a lower bound on the cost of passing the tests, not a construction attaining that cost.

## 2. A lower bound on a finite Taylor coefficient

First we prove the implication, for large $l$ and $m$ as above,
$$
 \max_{i<m,\ 0\le k<m}|[t^k]\,h(P+t e_i)|
       \le \mathcal M e^{-C_5 m\log(e+m)}
     \quad\Longrightarrow\quad
                      \mathcal M\ge c_1 e^{c_2 l}.                 \tag{S4}
$$
Indeed, in the two Cartesian mirror variables write the degree-$k$ Taylor part of $h$ as a binary form. Its restriction at direction $e_i$ is $(\cos\lambda_i)^k$ times a polynomial $p_k(\tan\lambda_i)$ of degree at most $k$, whose coefficients are precisely those of the form. The slopes have bounded size and mutual spacing at least $c/m^2$ among the first $m$ directions. Lagrange interpolation using the first $k+1$ nodes therefore costs at most $\exp(C m\log(e+m))$ for the sum of absolute coefficients, including the cosine factors. This estimate follows directly by multiplying the linear factors, bounding each difference from below and summing $k+1$ terms.

The fixed one-sided collar estimate gives a complex bound $C\mathcal M$ on a fixed neighborhood of $P$ and all along the circle. Under the left side of (S4), choose $C_5$ large enough to absorb the preceding interpolation. On a fixed smaller complex bidisk about $P$ the first $m$ homogeneous terms together with the ordinary Taylor tail are bounded by $C\mathcal M e^{-a m}$ for some fixed $a>0$. The disk propagation in §2 of **edge-limit-collar.md** therefore gives the bound $C\mathcal M e^{-a' m}$ on the single reading in a smaller complex strip around the whole seam. In applying that argument one simply starts from the small bidisk bound instead of deriving it from an exact zero jet.

For a rational even denominator the remainder of **edge-limit-one-path.md**, §§2–5 and **edge-limit-real.md** uses only this smallness on the reading, with analytic bound $C\mathcal M$ on the true field. It gives $\mathcal M\ge c e^{c' m}$, hence the right side of (S4).

If the angle is irrational or the rational denominator is odd, no even harmonic resonance occurs. For completeness use the radial basis and weights of §§3–4 of **edge-limit-one-path.md** through meridian degree $l$ and $|j|\le l$. The odd estimate there is $e^{Cl}\mathcal M e^{-a'm}$ after dividing by the weights. For the even part substitute $a_k=|\cos(k\alpha)|^{-1}$ in (J) of that note, with $a_0=1$, and use the nonresonant cosine division at every degree. Dividing by the partial product as in (J), then restoring the weights and converting back once, bounds all coefficients of degrees through $l$ by
$$
                  C\mathcal M\,\exp(C\mathscr D(l)-a'm).
$$
For the rational odd denominator the cosines are bounded away from zero by periodicity. Choose $C_1$ sufficiently large. The ordinary analytic Taylor and angular tails on a smaller collar now give $\|\Re(\eta U)\|\le C\mathcal M e^{-c l}$ there, including a fixed fluid ball at the start of the path. Apply §§2–3 of **edge-limit-real.md** with $Q=1$ and the large parameter $l$ in place of the number of rays. This proves (S4) for these angles too.

For the Diophantine assertion suppose $\|h_0\alpha/\pi\|_{\mathbb Z}\ge c h_0^{-\nu}$ for integers $h_0\ge1$, where the norm denotes distance to the nearest integer. If $|\cos(k\alpha)|\le e^{-u}$ then $k\alpha/\pi$ is within $C e^{-u}$ of a half-integer. The condition at $2k$ gives $u\le C+\nu\log l$ when $k\le l$. Any two such indices are separated by at least $c'e^{u/\nu}$ by applying the condition to their difference. Therefore at most $1+C l e^{-u/\nu}$ indices contribute at that threshold. Integrating in $u\ge0$ up to the stated cutoff proves $\mathscr D(l)=O(l)$.

## 3. A physical disk version of the finite product test

Suppose $\mathcal M<c_1 e^{c_2 l}$. Select $i<m$ and $k<m$ by the strict reverse of the left side of (S4). Write $f(t)=h(P+t e_i)$, holomorphic with bound $C_0\mathcal M$ on a fixed closed disk of radius $R_0\in(0,1)$ by the clean spherical collar. By the Cauchy coefficient inequality, for $0<r<R_0/8$,
$$
      \max_{|t|\le r}|f(t)|
               \ge \mathcal M e^{-C_5 m\log(e+m)} r^{m-1}.         \tag{S5}
$$
For every selected exact weak pass there is a zero $t_j$ in its interval by the intermediate value theorem. Distinct intervals give distinct zeros. Take any finite collection in the selected direction with $\tau(2j)\le R_0/8$. The centered disk Blaschke factor has modulus
$$
             \frac{R_0|t-t_j|}{|R_0^2-t_j t|}
                 \le \frac{2(r+\tau(2j))}{R_0}
                             \qquad (|t|\le r).
$$
Its modulus is one on the boundary. Divide by all these factors and apply the maximum principle. Comparing with (S5) yields
$$
 \sum_j \log\frac{R_0}{2(r+\tau(2j))}
       \ \le\ C_5 m\log(e+m)+(m-1)\log(1/r)+\log C_0 .           \tag{S6}
$$
This is the promised physical constraint, including the complete field estimate which supplies (S5). In particular take $r=m^{-1}$ and $j\ge m^{C_3}$ for sufficiently large fixed $C_3$. Each such index contributes at least $\frac12\log m$ for large $m$, giving $O(m)$ successes over the entire tail. The result applies to any finite subset and therefore to their union. No linearized shape derivative is estimated by this argument, so it makes no claim of a gain in the derivative after division by a common Blaschke product.

## 4. Small positive products and separated points

Suppose $s$ indices in a block $J\le j<2J$ in the same direction satisfy $d_j\le d_*$, with $J\ge m^{C_3}$. Each interval supplies $t_j$ with $|f(t_j)|\le d_*$: take an actual zero for a weak pass, and otherwise the smaller absolute endpoint. The nodes satisfy
$$
     0<t_j\le C J^{-1/\beta_s},\qquad
        |t_j-t_{j'}|\ge c J^{-1-1/\beta_s}\quad(j\ne j').
$$
Indeed the intervals in $w$ are separated by at least one unit, and $|\tau'(w)|$ has the indicated lower bound throughout the block. These estimates also apply to arbitrary reassignment of the indices among the same directions.

Put $r=J^{-1/\beta_s}$. The polynomial interpolation formula with contour remainder on $|t|=R_0$ gives
$$
       \max_{|t|\le r}|f(t)|
             \le d_*\,s (C J)^s
                     + C\mathcal M(C J^{-1/\beta_s})^s .          \tag{S7}
$$
For the Lagrange terms each linear numerator is bounded by $C r$ and each denominator below by $c r/J$. In the remainder each ratio to a contour factor is bounded by $C r$, and the outer Cauchy kernel is uniformly bounded. No assumption of a stable numerical inversion is used.

Take $s=\lceil C_6 m\rceil$ with $C_6$ a large fixed constant. The second term of (S7) is less than one third of the right side of (S5) for $J\ge m^{C_3}$ by enlarging $C_6,C_3$ if necessary. Indeed its log ratio is at most $C s+C_5m\log(e+m)-(s-m+1)\log J/\beta_s$. Next take $d_*=\exp(-C_4 m\log J)$ with $C_4$ sufficiently large. The first term is also less than one third by the same comparison and $\mathcal M\ge1$. This contradiction proves the second assertion of §1, after choosing $C_2$ to cover both counts. If there are more than $s$ such indices, apply the argument to any $s$ of them.

## 5. Consequences for the prescribed schedule

There are at least $J/2^{i+1}-2$ indices of valuation $i$ in $[J,2J)$. For $\mathscr D(l)\le C l$ take $l=\lfloor c_\delta'\log J\rfloor$ with $c_\delta'>0$ sufficiently small that $2^m\le J^\delta$. If the exponential field alternative does not hold, the selected direction has at least $J^{1-\delta}-2$ scheduled indices, of which at most $C_2m$ can meet (S2). This gives (S3). Taking a complete block below $N$ proves the stated polynomial cost for the exact tests. For any fixed angle with a prescribed uniform bound on $\mathcal M$, take a fixed $l$ large enough to rule out the field alternative and then keep $m$ fixed. This proves the assertions with linear counts and fixed polynomial margins on each large block. All conclusions allow dropping any fixed initial segment of indices.

For a general irrational angle the same calculation gives an explicit increasing but possibly slower bound: use the largest $l$ with $2^{\lceil C_1\mathscr D(l)\rceil}\le J^\delta$ for large $J$. This $l$ tends to infinity, and the field alternative is then $c_1 e^{c_2 l}$. One must not silently replace this by a power of $J$ for an unrestricted Liouville angle.

These estimates require a fixed positive tilt, fixed geometry of the clean spherical collar and a uniformly clear path. They neither decide the general mirror problem nor rule out radii, angles, collars, access paths or actual field norms degenerating with the schedule.
