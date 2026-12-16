# NBS46-5. A common final interval for regular marked inverse states

We use the two genuine entries and the one-sheet setting of NBS46-1 with $L\Subset K^\circ$. Work along almost every ordinary disk-pole Brownian terminal path in the $y$ coordinate. Write $c=\psi(y)$, with a finite endpoint on $L$. An inverse under consideration is an actual joint edge with another low argument $a=\psi(x)$ tending to $L$, and an ordinary mark $A$ attached at $a$. The arguments $a,c$ have distinct terminal values, and $A$ ends in $D$. These and all subsequent ordinary-chart null-set assertions are understood simultaneously over the countably many final lift germs of the input path, by NLT43-1 §2 and NLT43-6. For multistep choices one can restart at a rational interior time on each finite normalized germ and apply the same comparison and projected Brownian time change. Distinct physical terminal coordinates for distinct simultaneous germs follow by difference polarity in their finite final clocks, as in N285 §1.

We prove the following local assertion. Fix one regular choice of charts, signs, driver and pivot formulas of the one-mark inverse system below. Restrict to terminal states in a smaller ball with a fixed buffer in that regular state neighborhood. Then **all these inverse lifts on the same $y$ tail are present on a common final interval of positive length**, with their states in the buffered neighborhood. The interval length may depend on the common path and the neighborhood. This assertion does not come from global properness of the active projection and does not assume any ordering of the two Green heights.

## 1. The analytic inverse system used

The identities of NDT44-01 §1 use the finite-clock equations of NSC22-01 and the common weighted meridian potential $h^2+1/(4(a-c)^2)$. At separated terminal arguments the regular prepared profiles on the ordinary segments have the form
\[
      0=F+M(a,A)+R(a,A),\qquad
      0=F+M(a,c)+s(G+N(c,a))+B(a,c),\qquad s\ne0 ,
\]
with $G=G(c)$ at a fixed remote ordinary anchor. The two memory increments are analytic kernels times $F\,da$ and $G\,dc$ respectively on independent evaluation disks. On a finite family of overlapping chart systems take the same anchor $G$ for the $c$ input; an anchor change costs regular memory evaluations and the constant determination signs. These are the usual N161, NSC22-01 and N347 choices on compact paths away from the endpoints and the diagonal. The mark gives a finite $F$ limit, and then $G$ and the memories have finite limits by the two-entry finite-clock elimination in NDT44-01 §1 or N285 §2. These are limits on the **actual** paths. The monotone Green expansion of a finite collar is not used here.

For precision the one-mark inverse system is an analytic system
\[
                   dZ=\sum_{\ell} V_\ell(Z,D)\,dD_\ell,
              \qquad D=(c,G(c)),\qquad Z=(a,A,M,N,\ldots),          \tag{1}
\]
with finite-dimensional driver and the usual Hilbert state of buffered evaluation functions. Its derivation is NDT44-01 §1. Subtract the two differentiated zero equations to cancel $dF$. The two columns of $da,dA$ are $C,-p$, where $p$ is the mark derivative, and $C$ the joint-minus-mark first derivative after cancellation of the free input derivative. With $q$ the second mark derivative and $I=j_a(c)-j_a(A)$, the identities are
\[
    C\,da-p\,dA=-s\,dG-H\,dc,\qquad dp=q\,dA,\qquad
                    dC=L_1\,da-I p\,dA .
\]
The last two use the vanishing mixed derivative at each true zero. The vector coefficients are regular state evaluations. Independence of $p,q$ holds as germs by physical Cauchy uniqueness. If $C,p$ are independent they solve for $da,dA$. If $C$ is a nonzero multiple of $p$, differentiating the determinant gives $dA=f\,da$, and the remaining coefficient $C-pf$ is the nonzero joint partial. If $C=0$ identically but $I$ is not identically zero use $dC=0$ instead. If both vanish identically, $c=a+1/(k^2(a-A))$ gives the additional differential to determine $da$ after $dA$; its $da$ coefficient cannot vanish identically since an affine mark would extend the low trace by its regular Volterra equation. These are exactly the regular pivot tests of that note. No active choice enters them. The nonzero pivots persist at the terminal state almost surely by the countable holomorphic-germ polarity argument of N161. We record only regular open neighborhoods after these choices.

The driver $D$ is a complex holomorphic martingale in the projected $y$ clock, localized in the ordinary charts, and its accumulated quadratic clock is finite on the final segment. For $G$ use its finite limit and the conformal martingale property of each entry. If there are many inverse germs this is still **one** driving path in a fixed choice of $c$ determination. The driver is defined independently of each lift by the physical profile at the fixed anchor. On counts involving several choices, take countably many fixed caps, anchors and sign charts. Complex holomorphic differential identities in these variables have no Itô correction because the mutual complex bilinear brackets of analytic functions of the common complex Brownian coordinate are zero.

## 2. A pathwise uniform increment bound

We include details because a bound in probability for each separate lift would not justify a common interval for infinitely many of them. Work on a fixed buffered state neighborhood where the fields of (1) and their first three derivatives are uniformly bounded, and include $D$ in the state with constant driver fields on its own coordinates. One can work on convex balls in the Hilbert space, using smaller buffers for the evaluations. Denote this enlarged state by $Z$ in this paragraph. Time change by the sum of the real quadratic clocks of the finitely many driver coordinates (or add the disk clock). In this time the trace of the real bracket density is bounded, and the clock to the endpoint is finite. Localize to bounded time intervals. Choose $1/3<\alpha<\alpha'<1/2$. On a common almost sure event the driver and its iterated integrals have bounds
\[
 |D_{st}|\le H |t-s|^\alpha,\qquad
 |\mathbb D_{st}|\le H |t-s|^{2\alpha},\quad
 \mathbb D_{st}^{ij}=\int_s^t(D_r^i-D_s^i)\,dD_r^j,                 \tag{2}
\]
where $D_{st}=D_t-D_s$. These are the same integrals for every solution. The letter $H$ here is a path bound, independent of the individual solutions.

Write $V=(V_j)$ and $B_{ij}=(DV_j)V_i$. For each actual solution on an ordinary chart interval put
\[
               R_{st}=Z_t-Z_s-V(Z_s)D_{st}-B(Z_s)\mathbb D_{st}.
\]
Individually on compact subintervals inside the neighborhood,
$|R_{st}|\le H_Z|t-s|^{3\alpha'}$ almost surely with an initially solution-dependent constant. Here is a verification. Stop the solution in the bounded neighborhood. For a deterministic interval of length $l$ before the stop, the $p$-th moment of the sup increment of $D$ and $Z$ is $O_p(l^{p/2})$ by the martingale maximal inequality with bounded bracket density. Use the stopped driver and the same stopping of the equation. Integrating the first-order difference $V(Z_r)-V(Z_s)$ gives an error of $p$-th moment $O_p(l^p)$. Taylor expansion once more in the integrand and the same inequality give $O_p(l^{3p/2})$ for $R$; the second driver integral has moment $O_p(l^p)$. These Hilbert martingale estimates use the finite number of driver columns and bounded derivatives. Take $p$ large and sum over dyadic intervals to get the corresponding bounds with exponents $\alpha',2\alpha',3\alpha'$. For extension to arbitrary intervals, split into maximal contained dyadic intervals (at most two of each length). The first-order increments sum with geometric tails. The second integral has the additional cross product $D_{su}\otimes D_{ut}$. The error $Z_{st}-V(Z_s)D_{st}$ has cross increment $(V(Z_u)-V(Z_s))D_{ut}$, and hence has exponent $2\alpha'$ by the first increment bounds. Finally
\[
 R_{st}-R_{su}-R_{ut}
   =(V(Z_u)-V(Z_s)-DV(Z_s)V(Z_s)D_{su})D_{ut}
                          +(B(Z_u)-B(Z_s))\mathbb D_{ut}.            \tag{3}
\]
Using the just obtained first-error bound gives exponent $3\alpha'$ after the same dyadic concatenation. In these concatenations the factors for the accumulated prefix are bounded by powers of the full interval length and the dyadic last-piece powers are summable. This proves the individual initial bounds and (2), on all compact ordinary intervals of all possible inverse germs. For this last statement restart on rational times and countably many ordinary chart and continuation choices. Future selection does not enter the moment estimates. Histories on a fixed analytic chart are the prescribed analytic memory determinations, and continuations can be recorded by countable finite chart chains. A solution later followed backwards is on every compact subinterval also an actual forward analytic lift from such restarts.

Upgrade to constants independent of the lift as follows. If $|R_{su}|\le K|u-s|^{3\alpha}$ for intervals of length at most $l$ and $K l^\alpha\le1$, (2) and the defining expansion imply
\[
    |Z_u-Z_s|\le C |u-s|^\alpha,\qquad
    |Z_u-Z_s-V(Z_s)D_{su}|\le C |u-s|^{2\alpha}
\]
there, with $C$ depending only on the common bounds. At a midpoint $u$ of an interval of length at most $2l$, (3) is consequently bounded by $C_1 |t-s|^{3\alpha}$, using Taylor on the state ball. Hence the $R$ bound extends to length $2l$ with constant $2^{1-3\alpha}K+C_1$. First choose $K$ so this is at most $K$, then a small fixed $l_0$ with $K l_0^\alpha\le1$. The individual estimates with $\alpha'>\alpha$ start the doubling on each compact subinterval at an arbitrarily small length. This gives
\[
                         |Z_t-Z_s|\le C' |t-s|^\alpha                \tag{4}
\]
up to length $l_0$, with common constants as long as the solution remains in the neighborhood. One can pass to terminal endpoints by the known finite limits. This is a property of actual trajectories, not a claim of a flat solution on freely prescribed complex controls.

## 3. Backward persistence and the missing continuum

Take the terminal states in the smaller ball. By (4), going backwards over a sufficiently short common final time cannot leave the outer buffered neighborhood. At any interior $y$ time the driver is a holomorphic function on a neighborhood of the current $y$. The inverse system can therefore be solved as an ordinary holomorphic ODE there; its solution agrees with the actual inverse germ when present. This also handles a putative earliest backward stopping time inside the common interval. In detail the state has a limit there by (4). The driver and its derivative are bounded on a smaller ordinary disk about that point, so the local holomorphic Picard solutions starting just above the stop have a common positive radius in that disk. One such solution covers the remaining small path to and past the putative stop, by uniqueness along the terminal subarc. State pivots and buffers are retained. The only potential obstruction is that the resulting holomorphic $a(y)$ meets $L$.

This obstruction is impossible by the argument of NDT44-01 §3, which we spell out to isolate the role of the original assumptions. Shrink the ordinary $y$ disk to keep $c(y)$ in a compact subset of $D$ disjoint from the compact ordinary mark disk for $A$. The function $a(y)$ is nonconstant since it agrees with a genuine projection on an open germ. If it meets $L$, the preimage has a nonpolar compact portion in the disk: the image contains a neighborhood of the point of the nondegenerate continuum, which has a nonpolar portion by the annular loop test, and holomorphic maps preserve polarity locally by ordinary charts and discrete critical points. From a genuine regular point in the disk a Brownian motion therefore has positive probability of a first such hit before exiting the disk. One can use a smaller compact subdisk containing both the start and this nonpolar portion. Up to the first hit the triple continues as the two true zeros by identity in the actual product, with all relevant determinations followed. At the hit the $a$ slot reaches $L$ while having two ordinary compact opposite limits $c,A$ at distinct points. Its physical clock is finite by holomorphicity on a larger disk. NRS-2–4 forbid this with positive probability from any ordinary simultaneous start, by the same common-future projection and interior first-inward maximality used in NUC44-2 §2. An actual active annulus is unnecessary: the two opposite positions stay ordinary and the low point itself meets $L$. Thus no such contact is possible.

This proves common backward persistence. The same argument gives a further fact used in NBS46-6. At **any fixed late ordinary time** all the retained lifts have a common disk in the $c$ coordinate on which their $a(c)$ are holomorphic into $D$ in their bounded physical neighborhoods and their states remain in the regular buffers. Its radius may shrink with this time. Only ordinary analyticity of the driver at that fixed time and the uniform state bounds are needed. The no-contact argument applies on each smaller disk of this construction.
