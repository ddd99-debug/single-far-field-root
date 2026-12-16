# NBR43-1. Marked predecessors have positive reverse price without a through relation

Use the genuine one-sheet Green setting of N260, NRS-7, NRS-8 and N285. Here $D=\mathbb C\setminus L$ with $L$ a nondegenerate full continuum. In the physical signed coordinate convention the weighted two-entry trace $F(s)$ at a fixed remote anchor is the one in NBC41-01. It has sign determinations only. The actual mixed coefficient is
\[
                   V(x,t)=(k^2+(x-t)^{-2})/4.
\]
Consider genuine joint terminal edges $(x,y)$ on the reduced charged normalization as in N285. Suppose $x_*\in L\cap K^\circ$, $y_*\in L$, $x_*\ne y_*$. Assume that **at $x$ there is an actual ordinary mark** $d$ on the common future, with $d_*\in D$ finite. Require the separated regular charts, physical independence and finite-clock hypotheses in N285, NSC22-01, NBC41-01. A finite trace limit in the $y$ coordinate is also assumed. This last condition follows from the mark and the edge on the actual events of N285.

**Claim.** The reverse price $r_y$ of NGP40-01 is positive almost surely on these events. In particular when the input is an active marked vertex and the output is joint in the expanding collar, both prices are positive, and $g(y)/g(x)$ has a finite limit at least $\lambda$. No mark is required at $y$. There is no derivative bound in a physical coordinate chart across the singular endpoints.

The point is to isolate each given incoming lift by its terminal state. An infinite collection of different lifts need not have a common time of definition before their limiting end. Neither uniform exhaustion of all possible states by compact sets nor continuation of all limit states is used.

## 1. Inverse equations driven by the output

Work on sufficiently short terminal segments, with countably many choices of ordinary restart charts. Write $A=F(x)$, $B=F(y)$ with their fixed determinations. Include the states $M_x,M_y$ on buffered evaluation disks as in NSC22-01. For $M_x$ use both the ordinary and the joint evaluation neighborhoods, with a common opposite anchor. Fixed compact changes of anchor, all fixed analytic pieces and the full prescribed half-sum are included in the regular terms. Equation (1) in NBC41-01 and the ordinary equation take the form
\[
 A+M_x(x,d)+H_0(x,d)=0,\qquad
 A+M_x(x,y)+\sigma(B+M_y(y,x))+H_1(x,y)=0.                  \tag{1}
\]
Here $\sigma\ne0$ is fixed. The equations $dM_x=K_x(\cdot\,;x)A\,dx$ and $dM_y=K_y(\cdot\,;y)B\,dy$ mean differentiation at independent evaluation arguments. Sign, kernel and regular chart choices are made by ordinary analytic continuation, before passing to terminal states. In particular these data, apart from the current finite states and analytic memories, have a countable set of choices. As usual, one can center within rational disks by absorbing compact integrals starting at a fixed interior anchor into the memory values.

Denote the ordinary weighted field by $W$ and put $p=W_t(x,d)$, $p_2=W_{tt}(x,d)$. Then $\det(p,p_2)\not\equiv0$ as a germ. This follows by $dp=p_2\,dd$ at a zero, Cauchy uniqueness and the independence of the actual two fields with opposite plane asymptotics, as in N161. The first differential in (1) reads
\[
 dA=-Q\,dx-p\,dd.
\]
The second after substitution reads
\[
                 C\,dx-p\,dd=-\sigma\,dB-E\,dy.                     \tag{2}
\]
All $Q,C,E$ are analytic state expressions including the incremental kernels. In particular
\[
 C=I A+\partial_x\left[M_x(x,y)-M_x(x,d)+
          \sigma M_y(y,x)+H_1(x,y)-H_0(x,d)\right],\qquad
 I=J_x(y)-J_x(d),\qquad
 J_x(t)=\tfrac14[k^2(t-T)+(x-t)^{-1}-(x-T)^{-1}],
\]
where the partial derivative freezes the memory functions. Along the true germs
\[
                    dC=R\,dx-I p\,dd,\qquad dp=p_2\,dd .            \tag{3}
\]
Indeed the $dy$ coefficient in $dC$ is the mixed partial of the joint field at zero. The ordinary mixed partial at zero similarly cancels all explicit $dd$ contributions except that in $I\,dA$. There is no $dB$ term in $dC$ since $B$ occurs in this expression only through the increment of $M_y$.

The following covers singular two-by-two matrices in (2) even with no mark at $y$.

* If $[C,-p]$ is invertible as a germ, simply invert it.
* If $C$ is a nonzero germ collinear with $p$, differentiate $\det(C,p)=0$ using (3). The coefficient of $dd$ is $\det(C,p_2)\ne0$ as a germ, hence $dd=h\,dx$ with $h$ analytic on the pivot chart. If $C=0$ as a germ but $I\ne0$, the differentiated identity $dC=0$ likewise gives $dd=h\,dx$. In both cases $C-hp$ is nonzero as a vector germ. It is the true joint first partial at the root, since $d$ is the actual ordinary argument over $x$. Were that partial identically zero, nonconstant projections and the joint root would force the other partial to vanish too, contrary to Cauchy uniqueness. Take one nonzero component of (2) to solve for $dx$.
* If $C=I=0$ as germs, then $y\ne d$ and
\[
              y=x+\frac1{k^2(x-d)},\qquad
              dy=(1-h)dx+h\,dd,\qquad h=\frac1{k^2(x-d)^2}.
\]
Here $1-h$ is not identically zero. Otherwise the ordinary argument $d=x+\mathrm{const}$ extends through $x_*$ and the ordinary equation continues $F(x)$ by the regular Volterra equation, forbidden in the interior of the material by NRS-4 and NRS-7. First solve for $dd$ by (2), then for $dx$.

All denominator choices stay nonzero at the terminal state almost surely by the holomorphic-clock pivot argument of N161. Memory convergence on smaller buffered charts follows from N285 and NBC41-02. Include $x,d,A,M_x,y,B,M_y$ in the state $U$, using separable Bergman spaces on the fixed disks, with interior evaluation and its required derivatives bounded. Thus on an open state neighborhood containing the terminal state the lift follows
\[
              dU=b(U)\,dG,\qquad G=(y,B_1,B_2).                     \tag{4}
\]
The state vector fields are analytic there and have bounded derivatives to any prescribed finite order on a sufficiently small ball. Equation (4) is first a path equation on ordinary holomorphic charts. Choosing the appropriate case of (2) is part of the countable partition. No converse assertion that arbitrary solutions are genuine field solutions is required.

## 2. Uniform local continuation along the true output path

We give details since treating the path as having bounded variation, or applying a uniform Brownian estimate to random inward continuations without justification, could lose zero-price lifts.

On a pole Brownian path in $y$ with $B$ tending to a finite limit, the three complex coordinates of $G$ are conformal local martingales with finite final clocks, after an ordinary restart and choice of signs. This uses the fact that a complex Brownian motion cannot stay bounded for infinite running time. In the sum of their clocks as parameter, on terminal intervals there are almost surely uniform estimates for some $1/3<\alpha<\beta<1/2$,
\[
 |\delta G_{s,t}|\le K|t-s|^\beta,\qquad
 |\mathbb G_{s,t}|\le K|t-s|^{2\beta},\qquad
 \mathbb G_{s,t}=\int_s^t (G-G_s)\otimes dG.                         \tag{5}
\]
Indeed stop at finite clock cutoffs and use the martingale moment inequality on each dyadic interval. The $p$th moments are bounded by $C_p|t-s|^{p/2}$ for the first increment, and $C_p|t-s|^p$ for the second by one more application to the integral. Choose $p$ large, use Markov and summability over all dyadic intervals, then concatenate them using
\[
 \mathbb G_{s,t}=\mathbb G_{s,u}+\mathbb G_{u,t}
                   +\delta G_{s,u}\otimes\delta G_{u,t}.
\]
A dyadic partition of an arbitrary interval uses at most two of each size, so the geometric sums give (5). On an ordinary chart these integrals are exactly analytic primitive differences by holomorphic Itô, since the holomorphic quadratic covariations vanish. Thus (5) provides fixed path data also for continuations that are **not** adapted. Reversal uses the opposite first increment and second increment $\delta G\otimes\delta G-\mathbb G$. It has the same bounds. Only the finitely many determinations of the common anchored $B$ are needed.

For the same enhanced path, local solutions of (4) continued in ordinary $y$ charts in either time direction have a uniform short-time estimate while staying in a small state ball. In detail put $b_2(U)[v,w]=Db(U)[b(U)v]w$. On any compact ordinary path segment the remainder
\[
 R_{s,t}=\delta U_{s,t}-b(U_s)\delta G_{s,t}-b_2(U_s)\mathbb G_{s,t}
\]
is $O(|t-s|^{3\beta})$ locally, by Taylor expansion in $y$, including for Banach-valued solutions. The constant in this local observation may depend on the ordinary segment. We claim a common $|R_{s,t}|\le M |t-s|^{3\alpha}$ for $|t-s|\le h_0$, with $M,h_0$ depending only on the ball, the coefficient bounds and (5). Bisect at $u$. With the claimed bound on both halves and $M h_0^\alpha\le1$, the first half has $\delta U=O(|t-s|^\alpha)$ and $\delta U-b(U_s)\delta G=O(|t-s|^{2\alpha})$ with common constants independent of $M$. The cross terms in $R_{s,t}-R_{s,u}-R_{u,t}$ are
\[
 [b(U_u)-b(U_s)-Db(U_s)[b(U_s)\delta G_{s,u}]]\delta G_{u,t}
    +[b_2(U_u)-b_2(U_s)]\mathbb G_{u,t}.
\]
Their sum is bounded by $C|t-s|^{3\alpha}$. Choose $M(1-2^{1-3\alpha})>C$ and then $h_0$ small. Induct from sufficiently fine subdivisions on each compact ordinary segment, using $\beta>\alpha$. This proves the common estimate and in particular $|\delta U|\le C' |t-s|^\alpha$. It gives short uniform continuation while the driving path remains ordinary. Indeed before any exit the estimate keeps solutions in a strictly smaller ball if started close to its center and followed for a sufficiently short interval. At any earlier ordinary stopping time the state is Cauchy and the usual holomorphic ODE in the local ordinary variable $y$ continues it.

There is also continuous dependence at a common endpoint. On an ordinary interval start two states at distance $\epsilon>0$ and include $(\widetilde U-U)/\epsilon$ as an extra variable. Its vector field is the integral of $Db$ on the joining segment applied to that variable. On a ball of radius $2$ in the added variable this system has uniform analytic derivative bounds independent of small $\epsilon$. The estimate just proved keeps its norm below $2$ on a common smaller interval. The zero-distance case follows by ordinary uniqueness. Thus the terminal comparison follows by starting at ordinary times arbitrarily close to the terminal end, using the finite state limits. All these deterministic estimates hold for any starting states on the given enhanced path.

## 3. Each incumbent lift is isolated

Fix an output pole path satisfying these assertions. Compare a particular actual incoming marked lift with others on the same $y$ germ, with the same equation choices and terminal states approaching that of the incumbent. Choose consistent signs of $B$ on this common germ, by a countable chart and either sign. If necessary compare values of $B$ on a fixed terminal chart to determine the sign. Nonzero germ entries have nonzero terminal limits almost surely by the pivot argument. The result is the same enhanced path for all lifts on their common intervals.

Take a sufficiently short final interval for the incumbent, whose left endpoint is an ordinary $y_0$ with both projections regular on that branch. On every sufficiently close competing lift choose the starting comparison time so late that it is on its own germ and the two states differ there by at most the distance of their terminal states plus an arbitrarily small error. The uniform continuation of §2 brings every such solution back to $y_0$ with states tending to the incumbent there. The smaller state ball can keep $x$ in a disk compactly inside $K^\circ$, $d$ in its ordinary disk in $D$, and $x,y$ separated. All choices are made on this one realized path. The time for which each competing lift was originally defined need not be bounded below.

These continuations remain genuine. Until meeting $L$ the analytic identities continue from their actual germs by uniqueness, including $A=F(x)$ for the corresponding continuation. A meeting of $L$ at an ordinary $y$ is impossible, even if $x'(y)$ vanishes there. Indeed the continued solution is holomorphic in a $y$ disk at such a first meeting. The nonconstant map $y\mapsto x$ has finite local degree there. On a sufficiently small punctured $x$ disk about the contact all inverse elements of this local map can be lifted along paths, starting just before contact. The function $A(y)$ therefore continues the actual trace along every such path. As the disk lies in $K^\circ$, the mixed Goursat continuation to the exterior opposite profile at the fixed anchor, exactly as in NBC41-01 §2, puts every such path in $D$. This would isolate a point of the nondegenerate continuum $L$, impossible. This reasoning uses the one-sheet maximal inward profile and need not hold for an artificial cut or a stop at the material rim.

At $y_0$ the nearby joint values now lie on the genuine reduced one-dimensional analytic set. The incumbent is locally an isolated inverse graph over $y$ there. Choose $y_0$ off the countable exceptional projection values of the normalization, intersections and ramification. The ordinary continued analytic graph belongs to the same charged component as its initial germ, by analytic continuation, without switching branches at intersections. Consequently all sufficiently close competitors have the identical joint graph germ there. Their terminal lifts coincide by uniqueness on the shared path. No lower bound on the radius of the incumbent's ordinary disk uniform over all incumbents has been assumed. This proves isolation in terminal state space **at every retained lift**, without analyzing accumulation at states that are not retained lifts.

## 4. From isolation to price

For clarity, one may use tails carrying a choice of a genuine ordinary companion and then forget the companion. Such choices come from the countable inverse-chart lists over the input germ. For each of the countable restart, sign, kernel and pivot choices use a countable base in the separable state space. For each basic open set, take the terminal test that a lift admits a state there with those choices. These are measurable tail tests by the same inverse chart enumeration and continuations as in NGP40-01 §2, taking existence on a sufficiently late interval and limits of the analytic states. If a chosen initial convention for an anchored sign is needed, allow both choices and include that value of $B$ in the test. Refine each test by requiring that the corresponding list over the output path have exactly one **joint** lift germ with that test, ignoring multiplicity of companions or chart presentations. This last condition is itself a tail test. By §3 this countable union covers every retained lift over almost every output path. Null exceptions in the genuine path hypotheses, in state pivots or in (5) may be discarded by the occupation comparison of NGP40-01 §2, also for zero-price lifts. The ordinary companion is a genuine common-future branch with the finite list of N285 in the application.

Each refined test has finite lists over the output. Hence the zero-price contribution vanishes by NGP40-01 (3) and its finite-list extension. This proves the claim. In the expanding collar the active input list is finite as well, so $r_x,r_y>0$ and
\[
                  \lim g(y)/g(x)=r_x/r_y\ \ge\lambda
\]
on the stated joint edges.

## Limits

This gives a reverse-price theorem for genuine marked inputs. It makes no assertion that such edges are through-analytic in physical coordinates, or that marks at some later or earlier vertices can be substituted for a mark at the input. In particular $d\ge2$ does not ensure that all inputs are marked. The determinant and continuation used in this lemma do not by themselves distinguish every mixed illumination. They neither violate R998 nor prove uniqueness for the original physical problem.
