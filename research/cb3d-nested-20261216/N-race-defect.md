# N245. Removing distant-first competition and locating a compulsory defect

Use N243 in its one-puncture alternative, $n$ in the selected dyadic blocks of NHA37-reverse, $\mathbf E=\mathbf E_{|\sigma|}$ including the bounded mass of the real starts. Write $\langle\cdot\rangle$ for averaging $du\,dv/n^2$ on $[n,2n]^2$ and put
\[
      p_j(y)=-j k\Im y/2+\tfrac12\log n,\qquad u_+=u,\quad u_-=v .
\]
Thus $p_j$ is the distant test and $a_j$ the physical short test.

Stop at the first of the four **short** hits (either sign at either projection), with a safety cutoff at the first of the four distant levels $3n$ (not $u_j$). Call this time $S$. It may be later than $T$ of N243. The motion on the normalization exists to this time by the same two-clock argument. For individual decisions continue the planes independently afterwards. The mismatch probabilities of N243 are unchanged since by $T$ at least one winner is known and the undecided projection has its usual one-coordinate Brownian continuation. We use the genuine joint process to $S$ even after a distant decision. In square averages simultaneous opposite decisions affect no integrals. For a fixed first positive level its first time can be a first negative hit at only one negative level.

At $S$ on a short hit denote the contact by $x$, its sign by $j$, and the other coordinate by $y$, with a fixed tie rule. Define
\[
 H_n=\left\langle \mathbf E\big[
   {\bf1}_{\{S\ {\rm short},\ |y|>1\}}\,(u_j-p_j(y))_+
                                \big]\right\rangle .                 \tag{1}
\]
Let $\beta>0$ be the exponent of NLR37-grid. Let $L_n$ be $n$ times the square-averaged mass of mismatches of the combined winners in N243 where the first decision is short, its other coordinate has modulus $\le1$ and the two coordinates then have distance $<n^{-\beta}$. Then
\[
                L_n+C H_n\ \ge\ c-o(1)                              \tag{2}
\]
for fixed positive constants. In (1) we can require that the other coordinate's past $p_j$ never reached $u_j-r_n$ for any $r_n\ge1$ with $r_nD_{2n}/\log n\to0$, $D_{2n}$ for the common short level. We can also remove $1<|y|\le n^\gamma$ for fixed $\gamma<3/8$.

## 1. Overshoots

We have
\[
 \left\langle\mathbf E\sum_{P=X,Y}\sum_{j=\pm1}
               \sup_{t\le S}(p_j(P_t)-u_j)_+\right\rangle=o(1).
                                                                    \tag{3}
\]
Take $P=Y$. On any positive excess $|Y|\ge c n$ and $X$ is small by R2243. The exact plane at this root gives
\[
        |G_j(Y,X)|=\sqrt{|Y-X|}e^{-jk\Im(Y+X)/2}
                              \ge c' e^{p_j(Y)}.
\]
At $1$ the weighted scattered anchor is bounded by $e^{u_j}+C$ on either mark since $X$ has not gone beyond the short level. Between this test and $Y$ integrate $H_j$ on the cone of NHA37-reverse (2), also at contact by the boundary interpretation of the envelope. With $W=1+\sup_{t\le S}|Y_t|/n$, the positive excess at all such times is bounded by
\[
                  C+C W^{16}+\sup_{t\le S} U_{u_j}(X_t).
\]
The last term has averaged $p$th moment tending to zero for some $p>1$ by NHA37-reverse (3), using only the single-sign envelope. Complete $X$ to its own short contact for that bound. The strip constraint at $3n$ gives an exponential upper tail for $W$ uniformly in the thresholds. Reaching $|Y|\ge c n$ before its $2n$ common short contact has probability $O(D_{2n}/\log n)=o(1)$ by the Green comparison of N183. This proves (3) by uniform integrability. In particular the cutoff has averaged probability $o(1/n)$.

## 2. Distant decisions and a return

Consider a first distant decision of sign $j$ by $Y$ at time $t\le S$. At $t$, $p_j(Y)=u_j$. Until $S$ the signed height is a bounded martingale. Stop it also at its first subsequent fall to $n/2$. The expectation of the positive part of its fall times this first-decision indicator equals that of its rise, bounded in the square average by (3). The fall to $n/2$ thus costs $o(1/n)$ in averaged mass. Otherwise $Y$ remains large, $X$ small by escape, and a mismatch requires $X$ to win with the opposite short sign at $S$ or the cutoff. At that opposite short hit (1) charges at least $c n$ since $p_{-j}=\log n-p_j$. This bounds the distant-first mismatch by $o(1/n)+C H_n/n$. The reversed orientation is identical.

If the first combined decision is short of sign $j$ with $|y|>1$, and $p_j(y)\le n/2$, (1) already charges $\ge n/2$. Otherwise for a mismatch the planar continuation from $y$ must reach $p_j=n/2$ before reaching $p_j=u_j$. Until that fall the coordinate is outside the short disk and cannot reach the opposite line. The gambler's probability is exactly $(u_j-p_j(y))/(u_j-n/2)$ by the linear harmonic coordinate. This costs at most $2 H_n/n$ in square average. It uses the instantaneous height.

## 3. Low decisions away from the diagonal

For a mismatch of this kind with a first $+$ decision by $X$ at $u$, the lagging $Y$ either has $a_+(Y)<u-n^{-\alpha}$ then or has already made a record at least $u-n^{-\alpha}$. The former costs $o(1/n)$ in square average. Indeed for the one-sign short hit use NLR37-grid with earliest combined decision as an additional stop, taking $|x-y|\ge n^{-\beta}$. The grid estimate there holds uniformly for the mesh translated by any amount from 0 to $n^{-\alpha}$, truncated to $[n,2n]$. The proof uses only the spacing, the number of mesh points and the common bounds on the full interval. Integrating the translated sum gives
$\int_n^{2n}\Pr(B_u)\,du=O(n^{-c-\alpha})$ for the bad event of that note, even before imposing the additional stop. The same proof can use the process continued to $S$ since any first combined decision at these levels is no later than the original $T$.

In the latter case the record of $Y$ up to its own first negative decision at $v$ is at least $u-n^{-\alpha}$ and at most $u$. Work on a single path for all levels as in N243. That record depends on $v$ alone. The length in $u$ is at most $n^{-\alpha}$. Interchange signs and orientations for the other cases. These terms are also $o(1/n)$ in averaged mass. Combined with §2 and the lower bound N243 (5), this proves (2).

## 4. Previous crests and moderately sized labels

For either coordinate and either sign, stop first at $p_j=u_j-r_n$ if this is reached by $S$, and again at $S$. With $A$ the event of reaching this level by $S$, optional sampling gives
\[
    \mathbf E{\bf1}_A(u_j-p_j(Y_S))_+
    =r_n\mathbf E{\bf1}_A+\mathbf E{\bf1}_A(p_j(Y_S)-u_j)_+ .
\]
The first term tends to zero by the Green comparison in §1 and the second tends to zero in square average by (3). The unrestricted positive part pays for the subset with the precise desired orientation and short win. Thus we need never charge a later fall on a path with such a previous crest.

At the single-sign short hit of $u_j$, the first estimate in N241 (4) applies in the following version:
\[
       |y|\ge1\ \Longrightarrow\quad n/|y|\le C(1+R_{u_j}),
\]
except for angular mass $O(n^{-8})$. Indeed that proof uses just the contacting sign's anchor attaining its own level, the radial terminal lengths of NHF29-envelope for that one test (as in NHA37-reverse §1), and the plane estimate on $1\le |t|\le c n/(1+R_{u_j})$. The upper earlier length cutoff follows by removing $A>n^8$ using the bounded mean of the integrated squared derivative in NHA37-reverse. All estimates are on the two turns as in N241. The averaged angular moment of $R_{u_j}^{8/5}$ tends to zero along the same selection: include $R_0^2+R_1^{8/5}$ itself in the nonnegative block selection there and use Hölder on $R_0$. A contact contributing to (1) is also a contact of that single sign, with bounded hitting density from the fixed starts. Thus the averaged mass with $1<|y|\le n^\gamma$ is $O(n^{-8})+o(n^{-(1-\gamma)8/5})=o(1/n)$, enough even with the full $O(n)$ possible loss. This proves the claimed removals.

In fact the cutoff exponent here can be any fixed $\gamma<1/2$. In NHF29-envelope §1 replace $8/5$ in the tail estimate on $R_1$ by any fixed $p<2$ sufficiently close to 2. Each summand still has its squared integral bound $C2^{-l}j^{-1/2}$ and a support bound $C2^{-5a/12}$ for subdivision index $a$ in the integrated angular measure $dq/(qD_q)$. Hölder thus gives the $L^p$ bound $C2^{-l/2}j^{-1/4}2^{-(5a/12)(1/p-1/2)}$, summable on these indices and dyadic $j$. Include this additional integrable tail in the block selection. Choose $p(1-\gamma)>1$.

## Open issues

The alternative (2) still allows the small-diagonal competition. It also allows (1) to be supported on a small set of large drawdowns, even when the expectation of the **missing running record** is small. In (1), $S$ can occur after one or both distant records previously won. In particular previous opposite crests have not all been discarded. The argument only concerns the single-puncture alternative. None of its PDE estimates can be transplanted to an added mixed field without controlling that field at the actual complex heights.
