# NGF51-01. A common-driver test for a two-step loss and tangency of regular identities

In the one-sheet expanding collar consider an actual unpriced path of length two from a genuine mark. Write the physical arguments
\[
                         A\;-\;a\;-\;u\;-\;c
\]
with $A$ ordinary, $a,u,c$ low in that order, and $s_u/s_c\to0$. Use NPR47-04, NCC48-03–04, NBS46-5–6 and N390. The three zero equations are written
\[
             W(a,A)=0,\qquad Q(a,u)=0,\qquad Z(u,c)=0
\]
with equal incidence coefficients in $a$ on the first two and in $u$ on the last two, and coefficient one on the common two-entry intrinsic $G(c)$ in the last. This choice of signs changes the sign of the marked column in some earlier conventions. It is possible by successive nonzero constant rescaling on a path. Set
\[
 \begin{split}
     p&=W_A,\quad P=Z_c=G'(c)+E,\qquad p_2=W_{AA},\\
     C&=Q_a-W_a,\qquad D=Q_u-Z_u .
 \end{split}
\]
All columns except the possibly singular $P$ are regular, meaning analytic functions of the buffered finite-clock state with finite limits on the actual motion. In particular $E$ is regular. Use a fixed regular choice of evaluations and determinations. The actual equations give
\[
             C\,da+D\,du=p\,dA+P\,dc,\qquad dp=p_2\,dA.             \tag{1}
\]
The contact is simple and
\[
      [p,P]\ne0,\qquad[p,C]\ne0,\qquad[p,D]\ne0,\qquad[p,p_2]\ne0     \tag{2}
\]
as germs, by NCC48-04 and N161, where brackets denote determinants. Nonzero **regular** pivots may be used at terminal states almost surely. We do not use $P$ as a terminal pivot.

## 1. Common drivers

The following argument will also be used with common scalar or vector quantities in addition to $(c,G)$. They must be single-valued *germs on the given common final projected path*, holomorphic in $c$ on its ordinary segments, independently of the candidate lift being tested, and must have finite total quadratic clock on a tail. We use only quantities specified uniquely on that path by shortening-invariant tests, realized on some finite supporting diagram as regular evaluations, with countably many chart choices. Thus their lifts and any needed finite diagram can be tested by the countable ordinary restarts of N361. The terminal tests involving such quantities are allowed to require existence of a representative finite supporting diagram. They count the projected inverse edge only once. On all ordinary final intervals where two representatives are present they give the same values by identity. For a single fixed path one can fix one such representative after imposing the common almost sure estimates, working on its final interval.

**Test.** No positive projected event of this loss can be restricted to a regular analytic system solving for all $da,du,dA$ in those common drivers, with uniform bounded analytic coefficients after the countable buffer restrictions.

Here and below the system can also include the regular memories and independent evaluations. Their analytic equations follow by NSC22-01. Eliminate the free inputs at $a$ and $u$ using $W=Z=0$ (the latter uses the current $G$), so no singular unknown derivative is added. The proof is included since isolation only over the **direct** neighbor of a mark would not suffice. For a common disk path at $c$, restrict to a regular ball in separable state space. All lifts solving the same system and ending in the smaller ball exist on a common final interval, first as analytic solutions, by the pathwise rough estimates of NBS46-5 §2. This uses the same driver controls at a common ordinary time and rational restarts on finite lifted diagrams, also for a representative of an additional common driver. The finite clock of such a regular representative follows by the actual analytic state equations and the individual finite clocks on supporting diagrams, or by bounded holomorphic martingale localization. All stated estimates are pathwise after these countably many tests.

To justify the continuation in the physical domain, at a possible first backward failure the analytic ODE in the common $c$ driver gives solutions on a fixed ordinary disk there, as in NBS46-5 §3. Both $a(c)$ and $u(c)$ are nonconstant, agreeing with actual lifts on an open germ. Contact of either with the omitted continuum $L$ has a nonpolar portion in such a disk, so Brownian motion from a genuine start has positive probability of first contact before leaving it. The two discrete derivative-zero sets can be discarded; the driver, all coefficient functions and the chosen solution continue on that disk. Until contact the continued zeros are genuine by analytic identity. If only $u$ contacts $L$, the ordinary $a,c$ give two ordinary opposites, impossible by NRS-2–4. If $a$ contacts $L$, even simultaneously with $u$, its projection is locally invertible there and the ordinary mark $A$ is holomorphic through the hit as a function of $a$. The genuine input $F_a$ extends there by the ordinary marked equation $W(a,A(a))=0$: solve for $F_a$, then the independent memories by their regular Volterra ODE, as in NDT44-01 §1. This contradicts the physical first-inward nonextension at a positive set of these hits (equivalently apply NRS-4 on the indicated physical projection). All contact tests may be made from ordinary germs on countable subdisks; no Brownian trial is conditioned to end at a prescribed missing point. Thus no such contact occurs.

As in N390 §1, the divided-difference system for two solutions gives uniform backward stability in a common small time. At one fixed ordinary time in this interval the discrete genuine inverse fiber over $c$ isolates the limiting $u$ on its own regular type. Avoid the countable crossing or critical values of the common projection. Convergence of states at the terminal time would give convergence at that ordinary time and therefore eventual equality of the inverse edge. Hence every such inverse edge can be isolated among these tests by a terminal state ball. Tests using a countable basis and at most one such edge are shortening-invariant. By NGP40-01 §2 and NBS46-6 §1 the actual inverse list for any such test cannot be nonempty on positive projected measure, since every candidate has zero compact-source price over $c$. This proves the test. We use isolation of realized germs only, with no compactness hypothesis on a family of all inverse histories.

## 2. Rank one and a free direction

Suppose $D=\alpha C$ as a germ. The nonzero regular $\alpha$ is recovered using the two pivots in (2). At first one can use the same quotient on neighboring states, without requiring the vector equality off the genuine locus. By (1), $dA$ and $da+\alpha du$ are regular combinations of $dc,dG$. Eliminate $F_a,F_u$ as above. For regular scalar evaluations $f$ the actual differential is
\[
          df=Xf\,du+Y(\chi)f\,dc,\qquad \chi=G'(c),                 \tag{3}
\]
where $X$ has $du=1$, $da=-\alpha$, $dc=dA=dG=0$, and $Y(\chi)$ uses $du=0$, $dc=1$, $dG=\chi$ and solves (1) with those values. In particular $Y$ is affine in the two entries of $\chi$. Both are regular vector fields for fixed values of the parameter. Additional common drivers may be held fixed for $X$, and their differentials added to (3). The actual identities and fields are holomorphic, without a bilinear Itô correction.

For any countable family of regular scalar tests considered below, on the event under discussion
\[
             f=0\text{ as a germ}\quad\Longrightarrow\quad
                  X^l f=0\text{ as germs for every } l\ge1 .       \tag{4}
\]
Indeed if $Xf\ne0$ as a germ, the terminal pivot rule applies to it; (3) solves for $du$ in the common drivers, contradicting §1. Iterate over the countable tests. This also applies to identities involving any of the common drivers specified there, when $X$ holds them fixed. In applying the pivot rule their evaluation is on a finite supporting diagram with the candidate. The countable tests concern formulas fixed in advance, not arbitrary scalar functions chosen after seeing the endpoint.

## 3. A regular horizontal direction along the vertical curve

Let $F=[C,D]$. Then $X^lF=0$ for every $l\ge0$, and
\[
                     Y(\chi) X^l F=0\qquad(l\ge0)                  \tag{5}
\]
at the actual germs. The point of the next construction is that $\chi=G'$ itself need not be a regular common driver. On a common projected final $c$ path consider the affine scalar rows in the two unknowns $\chi$ given by (5), for all realized candidate germs of this type satisfying these identities. Use the same determination for $G$ as in NPR47-05. All equations are consistent as ordinary germs. The rank is at most two. Solve a maximal independent selection, by a fixed choice of pivot columns, with remaining free entries set to constants from a countable dense list. The resulting $\chi^0$ is common to all candidates on the path. More precisely the maximal rank, pivot-column and consistency tests are made in the field of ordinary germs by the countable joint-lift tests of N361. Any representatives for the chosen independent rows, with the same free constants and pivot columns, give the same ordinary function wherever jointly continued. Rational formulas on the supporting at most two candidate histories have nonzero regular pivot and thus finite limits and finite total quadratic clock a.s. The rank-zero case uses just constants. These are exactly common drivers of §1, with a countable number of possible choices of rank, pivot columns and constants. The family used for the selection in (5) is specified **before** adjoining any such driver: require rank one, (2), and the countably many identities $X^lF=0$ on actual germs; (5) then follows. Determinants, consistency and existence of any finite witnesses are shortening-invariant, as are comparisons between representatives.

For the particular candidate choose free constants so
\[
       P^0=\chi^0+E,\qquad [p,P^0]\ne0,\qquad
         v=Y(\chi^0)A\ne0                                           \tag{6}
\]
as germs. Both nonvanish for the actual $\chi$ at generic ordinary points, by simplicity and nonconstancy of the mark, so this choice is possible by density. Impose (4) with this new common driver on $Y(\chi^0)X^lF$, which vanish by selection. We get
\[
               X^k\big(Y(\chi^0)X^l F\big)=0
                                    \qquad(k,l\ge0).                 \tag{7}
\]

Take an ordinary base point of the actual member away from these excluded pivots. Follow the local complex flow of $X$, writing $a=f(s)$, $u=s$. Both $A$ and $c$ are fixed and $f'=-\alpha\ne0$. This synthetic local flow has $F=0$ by (4), and the zero equations $W,Z,Q$ persist by elimination and (1). Moreover one can perturb the state infinitesimally at **any** point of that flow by $Y(\chi^0)$ and propagate the variation by the linearized $X$-flow. Throughout, all three zeros then persist to first order. In detail (7) says at every new base that the horizontal differential of every $X^l F$ vanishes, by its analytic $X$ Taylor series. The variation of $F$ stays zero on the continued flow by differentiating its Taylor series in the starting state. Thus the residual $D-\alpha C$ also stays zero to first order. The ordinary exterior equations $W=Z=0$ are imposed algebraically, their variations included. Equation (1) at the initial point imposes vanishing first variation of $Q$ there. The differentiated zero equality thereafter follows by the differential of $Q$ along the $X$-flow, using $D-\alpha C=0$ to first order. These are statements about analytic variations only, not about physical deformation of the obstacle or a free prescribed continuation through $L$.

Along this flow $p$ is constant by the mixed equation at the mark. Also $P^0$ is constant: $X E=0$ is the mixed equation $Z_{uc}=V Z$ at $Z=0$ with coefficient one on $G'$ independent of $u$. This statement applies in the synthetic system with the independent input at the fixed $c$ and its fixed primitive constants. The transfer under horizontal perturbation is examined in NGF51-02.
