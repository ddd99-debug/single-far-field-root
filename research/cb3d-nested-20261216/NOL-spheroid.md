
# NOL-6. A real prolate spheroid breaks mark synchronization on its true pure-pressure zero curve

This is a counterexample to an **intermediate synchronization claim**, not to strict nested uniqueness. It uses one real complete smooth wall, the prescribed single plane of coefficient one, and its actual outgoing field. In particular neither mixed illumination nor an imposed interior source is needed for this countertest. The multiple-sheet marks below belong to the axial-trace surface in NMX and N125.

## Statement

Fix any $k>0$, the incident direction as the positive $z$ axis, a focal distance $f>0$, and $\mu>0$. Let $A$ be the interior of the prolate spheroid with horizontal semiaxis $f\sinh\mu$ and vertical semiaxis $f\cosh\mu$. Its material, full wall and own exterior are connected and it is a bounded smooth one-sided sound-soft obstacle. Let $U$ be its unique total with the incoming term $e^{ikz}$ and the three-dimensional outgoing scattered field. Take both entries and the actual physical cosine $W$ of NMX-1. Let $K$ be the closed signed ellipse of $A$.

On the **common zero curve of the physical wall itself** there are two continuing markings with identical full solution germs and identical projected zero germs, obtained by transport of the actual physical cycle. On a path back to a regular real physical wall arc the following happens:

* The opposite coordinate $c$ remains in the physical exterior during the interior part of the motion.
* On the unshifted history the marked root reaches the real wall and continues across it.
* On the other history the odd $a$ label goes to a different log sheet over the same true wall point. The marked history terminates there on the first inward surface. Its support price tends to zero, although the solution on the projected germ itself has a regular through-extension.

There is a local open arc of such returns. The unequal return is therefore relevant to terminal motions of the normalized marked curve, not merely to approaching an isolated projection critical value. No second wall is asserted.

## 1. The prolate expansion with the continuation bounds needed here

We supply the estimates since mere existence of a formal separated expansion would not justify continuation to the focus. For the conventional coordinate equations see [DLMF §30.13](https://dlmf.nist.gov/30.13) and [§30.3](https://dlmf.nist.gov/30.3). We use a shifted spectral parameter and give the argument directly.

Put $\xi_0=\cosh\mu$, $\gamma=kf$. For the real exterior use
\[
             z=f\xi\eta,\qquad
       r^2=f^2(\xi^2-1)(1-\eta^2),\qquad
             \xi>\xi_0,\quad -1\le\eta\le1 .
\]
The incident plane is $e^{i\gamma\xi\eta}$. Uniqueness and rotation invariance make the field axisymmetric. The squared scale factors of the meridian coordinates are $f^2(\xi^2-\eta^2)/(\xi^2-1)$ and $f^2(\xi^2-\eta^2)/(1-\eta^2)$, and the azimuthal factor is $r$. Thus the axial Helmholtz equation, after multiplication by $f^2(\xi^2-\eta^2)$, reads
\[
  \partial_\xi((\xi^2-1)\partial_\xi U)+\gamma^2\xi^2 U-LU=0,\qquad
  L=-\partial_\eta((1-\eta^2)\partial_\eta)+\gamma^2\eta^2.              \tag{1}
\]
This keeps the original radial factor, including regularity at both poles.

### Angular basis

Use the regular axial subspace on the unit sphere for $L$, with $L^2(-1,1;d\eta)$ normalization. The unperturbed part $L_0$ has the Legendre basis and eigenvalues $n(n+1)$. The bounded real perturbation gives an orthonormal real eigenbasis $S_n$, with
\[
                 n(n+1)\le\lambda_n\le n(n+1)+\gamma^2
\]
by the variational principle. The realization on the sphere selects smooth regular endpoint data. In fact the equation has a double exponent zero at each of $\pm1$. Its regular solution with specified value is analytic and unique there, and the independent local solution has a nonzero logarithm. These facts follow by Taylor substitution for the regular solution (the recursion for the next coefficient has a nonzero multiple of $(j+1)^2$) and reduction of order, integrating $1/((z^2-1)S(z)^2)$ for a regular local solution nonzero at the endpoint. The regular-singular series converges, also directly by the power-series recursion on a sufficiently small disk. Consequently eigenspaces are simple, $S_n(1)\ne0$, and each $S_n$ continues as an entire function: its equation has no other finite singular points and the two local monodromies fix it. In particular the analytic continuation satisfies
\[
       ((z^2-1)S_n')'+(\gamma^2 z^2-\lambda_n) S_n=0.                  \tag{2}
\]

Each fixed smooth norm on the sphere of $S_n$ grows at most polynomially in $n$. For example the elliptic Sobolev estimates for the spherical Laplacian, applied iteratively to $L_0 S_n=(\lambda_n-\gamma^2\eta^2)S_n$, bound all integer Sobolev norms polynomially. Sobolev embedding gives the assertion, including at the poles in regular spherical charts. On every compact subset of the complex plane one has $|S_n|\le C\exp(C(n+1))$. Away from $\pm1$ transport (2) from zero on finitely many bounded paths staying apart from $\pm1$. The system for $(S_n,S_n'/(n+1))$ has matrix norm at most $C(n+1)$ on such paths. Its initial data have polynomial bounds. Near either removed point use the maximum principle inside a fixed surrounding circle. These arguments also give derivative estimates on smaller compact sets.

### Projection of the actual outgoing problem

Consider any smooth axial Dirichlet data $b$ on the spheroid and the corresponding outgoing exterior solution. Its $S_n$ projection in $\eta$ solves (2) in $\xi$, by (1) and the regular endpoints. That projection is outgoing in the scalar radial sense:
\[
        u_n(\xi)=d_n e^{i\gamma\xi}/\xi+O(\xi^{-2}),\qquad
        u_n'(\xi)=i\gamma d_n e^{i\gamma\xi}/\xi+O(\xi^{-2}).
\]
Indeed the real spatial radius is $f\sqrt{\xi^2+\eta^2-1}=f\xi+O(\xi^{-1})$ uniformly, and the angular direction tends to the spherical direction with height cosine $\eta$. The ordinary outgoing expansion and its first derivative follow from the physical exterior representation on a large sphere. Smoothness on that sphere gives the estimates after projection. Conversely a projected radial solution times $S_n(\eta)$ with these asymptotics is an ordinary outgoing exterior solution, regular at the true axis. One can check the Sommerfeld derivative directly from the same coordinates. The $\xi$ radial derivative of $\xi$ with respect to spatial radius tends to $1/f$, and the varying angular coordinate has radial derivative $O(\xi^{-2})$ or smaller uniformly; equivalently use the two real distances to the foci. Hence an outgoing projected radial solution with zero value at $\xi_0$ is zero by exterior uniqueness.

Let $R_n$ be the radial solution for datum $S_n$, normalized by $R_n(\xi_0)=1$. Its existence follows by projecting that actual exterior solution. All other projections for those data vanish by uniqueness. For arbitrary smooth $b$ the $n$th projection is $b_n R_n$, where $b_n=\int_{-1}^1 b(\eta)S_n(\eta)\,d\eta$. In particular the projected $\xi$ derivative on the wall is $b_n R_n'(\xi_0)$ by smooth boundary regularity. The numbers $R_n'(\xi_0)$ have polynomial growth. Otherwise choose a subsequence $n_j$ increasing at least geometrically with $|R_{n_j}'(\xi_0)|> n_j^j$. The series with coefficients $b_{n_j}=1/R_{n_j}'(\xi_0)$ and all other coefficients zero gives smooth spherical and therefore smooth spheroidal data by the angular norm bounds. Its actual outgoing solution would have infinitely many unit coefficients in its wall $\xi$ derivative, contradicting square integrability. This estimate needs no asymptotic approximation to a radial special function.

For the prescribed problem take specifically $b=-e^{i\gamma\xi_0\eta}$. Its coefficients satisfy, for every $D>0$,
\[
                                  |b_n|\le C_D e^{-Dn}.                \tag{3}
\]
Here is a useful elementary bound. Let $P_m$ denote projection on the first $m+1$ Legendre polynomials. Multiplication by $\eta^2$ increases degree by at most two and is self-adjoint. Thus for $m\le3n/4$ and sufficiently large $n$,
\[
 \|P_m S_n\|_2
  \le\frac{\gamma^2}{\lambda_n-m(m+1)}
           \|P_{m+2} S_n\|_2\le \frac{C}{n^2}\|P_{m+2} S_n\|_2 .
\]
Iterate from $\lfloor n/2\rfloor$ for at least $\lfloor n/8\rfloor$ steps. This gives the desired faster-than-exponential bound on the low part of $S_n$. The high part of $b$ after the same Legendre cutoff is bounded by the uniform Taylor remainder of its exponential after degree $\lfloor n/2\rfloor$, which has the same decay. This proves (3).

Along any prescribed compact family of continuation charts of (2) avoiding $\pm1$, the earlier scaled system and the polynomial initial bounds give $|R_n|\le C\exp(C(n+1))$. The constants may depend on the finite continuation paths. It follows that
\[
  U(\xi,\eta)=e^{i\gamma\xi\eta}
             +\sum_{n\ge0} b_n R_n(\xi) S_n(\eta)                     \tag{4}
\]
is normally convergent on compact charts of this continuation in $\xi$ and arbitrary compact subsets in $\eta$. On the physical exterior it equals the actual total by projection completeness and continuity. In particular it is analytic near every point $(\xi_0,\eta)$ with finite complex $\eta$ and
\[
                               U(\xi_0,\eta)=0
                        \quad\hbox{for every }\eta\in\mathbb C.       \tag{5}
\]
The conjugate entry has the conjugate-coefficient expansion with real $S_n$ and satisfies the same assertion. This conclusion used the actual fixed plane and the true outgoing normalization of the scattered field.

## 2. The axial input has a nonzero logarithmic increment

By regular-singular theory as in (2), the logarithmic coefficient of $R_n$ near $\xi=1$ is $d_n^+ S_n(\xi)$ for some constant $d_n^+$. This constant is **nonzero**. If it were zero, $R_n$ would be regular at 1. The constant imaginary Wronskian
\[
            (\xi^2-1)\operatorname{Im}(\overline{R_n}R_n')
\]
would vanish there. By its outgoing expansion at infinity the same constant is $\gamma$ times the squared modulus of its leading amplitude. Vanishing of that amplitude forces the outgoing separated field to be zero by Rellich, in contradiction to $R_n(\xi_0)=1$. This argument uses the actual radiation condition and does not choose a real standing radial mode.

The products $d_n^+ S_n(1)$ grow at most exponentially. Indeed take a small fixed circle about $1$ disjoint from $-1$. The change of $R_n$ on traversing it once is $2\pi i d_n^+S_n$ there, up to the orientation of the traversal. The transport bound controls both determinations uniformly by $C\exp(C(n+1))$. The maximum principle applies to the analytic coefficient $d_n^+S_n$ inside that circle. Together with (3), this justifies a normally convergent entire function
\[
                     L(\xi)=\sum_{n\ge0} b_n d_n^+ S_n(1) S_n(\xi).
\]
It is nonzero: otherwise orthogonality on $[-1,1]$ gives $b_n d_n^+ S_n(1)=0$ for every $n$, impossible for the nonzero boundary datum $b$. No lower bound on its value at a particular point is needed.

On the upper physical axis $s=i z$, $\eta=1$, $\xi=z/f=-is/f$. The incident field is entire and so is the actual $H$ from the angular representation. Consequently for the first entry of the axial cosine trace $q(s)=W(s,s)$ one turn around $s=if$ adds $2\pi i L(-is/f)$. This is a nonzero analytic germ. The other entry is continued on the same loop. All these additive increments are entire. The computation at $-1$ gives the same description with its own constant coefficients there; normal convergence follows using the circle about $-1$ and, if needed, the bound on $d_n^-S_n(1)$ by transporting the regular solution $d_n^-S_n$ from that circle to one about $1$. A loop around both foci has zero total increment because the axial trace on the physical exterior $E$ is single-valued by R1860. Thus the two increments are opposite. There is a single-valued physical section over the slit complement $\mathbb C\setminus[-if,if]$, and the actual first inward surface over the interior of $K$ minus the two foci is the logarithmic covering with integer translates by the nonzero vector increment. In particular no two translates give the same germ even at a zero of the increment. The punctures themselves are not removable germs, since a nonzero logarithmic coefficient as a germ precludes that.

Only the unshifted physical section is attached across the true wall. The other determinations give open collar ends on the first inward surface. It is Green by its multiple lifts and single physical exterior as in NMX-6.

## 3. The true zero-curve loop

Put $J(w)=(w+w^{-1})/2$, $R=e^\mu$. The following are the physical signed wall and its analytic complexification:
\[
       a=ifJ(Rw),\qquad c=ifJ(R/w),\qquad
                     \xi=\xi_0,\quad \eta=J(w).                      \tag{6}
\]
For $w=e^{-i\theta}$ one obtains $r=f\sinh\mu\sin\theta$ and $z=f\cosh\mu\cos\theta$, as required. On $R^{-1}<|w|<1$, the first point is strictly inside the signed ellipse but off the focal slit, while $c$ is in the physical exterior. This follows by evaluating $J$ on circles: their real and imaginary semiaxes for radius $t>1$ are $(t+t^{-1})/2$ and $(t-t^{-1})/2$. By (5) the actual two-entry zero persists along (6) on its continued branches.

At $w_*=R^{-1}$, $a=if$, $c=if\cosh(2\mu)$ is strictly exterior, and $a-if$ has a double zero in $w-w_*$. The coordinate $c$ is regular there. Start on a nonaxis real wall arc with nonzero physical pressure, move through the indicated annulus to a point close to $w_*$, run once positively around $w_*$ on a sufficiently small circle, then reverse the approach path. On the small loop the first coordinate stays in $K^\circ$ avoiding both foci and winds twice about $if$, while the other stays in $E$. One can avoid isolated pressure or projection critical points along the path. The derivative in the $\xi$ direction of the first entry in (4) at $\xi_0$ is holomorphic in $\eta$ and not identically zero by Cauchy uniqueness, and the coordinate maps off the focal points have the indicated regular inverse charts.

The full **product** germs return exactly. To see this, the inverse formulas are
\[
       f(\xi+\eta)=\sqrt{-(a+if)(c+if)},\qquad
       f(\xi-\eta)=\sqrt{-(a-if)(c-if)}
\]
on compatible signs from the physical branch. These follow from the actual two focal distances. Near $w_*$ the first is nonzero, and the second changes sign on one $a$ turn but returns on two. On the corresponding product charts $\xi$ stays near $\xi_0>1$, so (4) has no radial monodromy there. Equivalently, continuation along (6) has $\xi$ fixed and the single-valued $\eta=J(w)$. The analytic field germ, including both entries and the unchanged entire part, returns as claimed. This uses no assumption about extending the field through a general unphysical frontier.

The actual cycle continuation can be taken all along this path. On the initial annular approach the physical axial section over the slit complement supplies the compact doubled contour and its isotopies in NMX-1. It starts on the **physical** zero germ. In the small loop region in the interior the axial cover of the punctured disk allows the compactly supported base motions of $a$ to lift to all its sheets. Simultaneously move $c$ by isotopies supported in $E$. The supports can be kept disjoint; the induced square-root covers transport a compact cycle as in NMX-6. The return along the interior and exterior parts uses the same construction on each compact subpath. Consequently the distinguished odd label over $a$ has acquired **two units of the nonzero logarithmic increment**, whereas the odd $c$ label has no change. Both fields still vanish on the very same projected wall curve. The loop cannot be discarded by identifying isolated common zeros.

## 4. Different prices and genuine failure of simultaneous lifetime

Return toward the starting real arc but first stop just short of it. At all sufficiently close points of the reversed approach, compare the class from the approach without the loop and the class after the loop. Their projected germs and their full fields agree. Their odd $a$ lifts are different. The unshifted history is represented on a compact physical chart through the real wall, so its price has a positive lower bound there by (3) of NMX-3. On the shifted history $\lambda\le g(x_{\rm shifted})$. This tends to zero. Indeed near that missing collar edge the minimal Green function vanishes: compare the exhausted functions with the common compact bound outside a small pole neighborhood and a harmonic barrier in a smooth inner collar with value zero at the true ellipse and the common bound at the inward parallel. The comparison works on each exhausted domain and then in the limit. The shifted odd label has no point of the first inward surface at that circle of real wall values. A marked continuation there would continue this label by NMX-2, which is impossible. Thus one genuine marked root dies while the other survives.

One can also see a positive local probability of unequal lifetime under synchronized projected Brownian motion. Choose a smaller regular real arc avoiding the axis and pressure zeros. In the projected $a$ chart its Schwarz graph sends the short inward side into the exterior for $c$. Both the physical and the shifted histories continue on a small simply connected half-chart there by the collar isotopies above, with the same projected germ and full fields. The physical one continues to a full chart through the arc. Planar Brownian motion from the inward half has positive probability of hitting the interior of that arc before leaving the chart, by the ordinary harmonic measure of a smooth boundary interval. At such a hit the shifted odd label reaches the unattached collar edge while the physical continuation remains. Hence the shorter-death phenomenon is not confined to a selected deterministic return path of zero probability.

This example uses one genuine complete prescribed-plane wall. It rules out deriving simultaneous lifetime just from purity, the actual pressure germ, a complete zero wall, and membership in the actual zero-curve orbit. It does not defeat a comparison exploiting two distinct physical walls in a common experiment. It also explains why allowing many nonphysical entrance charts in NOL-3 changes the conclusion: the traces on these sheets are arithmetic translates by an analytic vector, so their differences have nontrivial integral relations.


## NOL-7. At the same interior projected point the price infimum is zero

Repeat the loop at the upper focus of NOL-6 any integer number of times before returning to a fixed point of the initial inward approach. All the full solution germs at that point agree. The odd first lifts are the distinct axial sheet elements $x_{2j}$.

For completeness their Green values are summable. Choose $T$ so large that the closed high superlevel of $g$ lies in the unique physical pole chart. From any point of $Y$ below $T$, the probability of ever hitting level $T$ is $g(x)/T$. Indeed $g$ is a bounded martingale until that stop, and on a non-hit tends to zero by the minimal Green argument of NRS-7. Start lifts from any finite collection of distinct points over one fixed interior projection using the same spherical Brownian path. Their events of hitting level $T$ are disjoint: if two hit, then at the earlier hit the other is still alive in the common base clock, so both are on the same unique exterior lift there. That contradicts uniqueness of lifting in reverse. Therefore
\[
                 \sum_{\pi x=a}g(x)\le T
                    \quad (a\in K^\circ).
\]
In particular $g(x_{2j})\to0$ as $|j|\to\infty$. By NMX-2,3, the infimum of the actual transported homology prices at this single projected wall germ with this single complete solution germ is zero. Taking that infimum cannot give a positive occupation bound.

## NOL-8. Even transfers alone can cause the asynchronous loss

One can restore **both** odd labels on the real spheroid example of NOL-6 and still make the marked class die on the return. The calculation below is on a path of the actual physical zero curve. It uses only the topology of the two axial logarithm increments, the extra square root in the compact period, and the actual two-focus continuation just proved.

### Parameter motions

Fix a regular nonaxis point $s_*$ of the physical signed ellipse. Take $a$ on a short inward approach from that point and $c$ on its physical Schwarz graph. Write $P$ for the focus $if$ and $M$ for $-if$ in the plane. The map $w\mapsto a$ of (6) on
\[
                     R^{-2}<|w|<1
\]
is a double covering of the interior ellipse away from the two simple branch values $P,M$, with the two ramification points removed for the covering assertion. Indeed $Rw$ has the Joukowsky parameters of moduli between $R^{-1}$ and $R$. The two inverse parameters are reciprocal. Throughout this open annulus $|R/w|>R$, so the opposite $c$ stays in the physical exterior. In particular one can prescribe any compact projected motion of $a$ in the twice-punctured interior, lifting it from the actual $w$ on the initial approach. A simple turn of $a$ about either focus interchanges the two inverses, and two turns restore them. By the inverse focal-distance formulas and (4) each such doubled motion restores the full field germs. Along it $\xi=\xi_0$ and the other separated variable is $J(w)$, so the solution remains on the zero line of (5). The paths may be perturbed to avoid isolated pressure degeneracies. The computation uses only their homotopy classes in the punctured interior.

We shall push $a$ twice around one focus, and twice in the same sense around the other, using the two neighboring paths described next. The increments of $q$ at the two foci are opposite. Thus both odd labels return, one by zero net increment in the interior and the other by remaining in the unique exterior sheet.

### A based meridian calculation

In the $s$ plane of the axial integral take a base point $O$ just inside the ellipse and outside a very small collar disk $D$ at $s_*$ containing the current $a$. Join it to the exterior by a short fixed stem. Use a distinguished system of three meridians based at $O$, with disjoint spokes up to the common base, around the punctures $P,a,M$ in that order. Denote the meridian letters by $P,A,M$, respectively; $A$ in this calculation alone is a loop letter. Only the $A$ spoke and its meridian enter $D$. One can take the base in a thin interior strip just outside $D$, the two focus spokes running to either side of the short $A$ spoke, and the outside stem in the remaining sector. The focus spokes and loops stay away from a smaller return collar. Order the meridians by the usual boundary convention so that the positive boundary enclosing two neighbors with a common outside connector is their ordered product. If the order of the two foci is reversed in the chosen drawing, interchange their names and invert the sheet variable below.

Initially, up to overall orientation, the part of the physical doubled arc entering the interior can be represented by the lift of $A$ between the two square-root signs over $O$, with the exterior connections along the fixed stem. Indeed a path out to the simple branch point and back on the other sign is homotopic on the branched disk to this meridian lift. The physical contour can be taken on the physical exterior before the short inward approach, then pushed into the collar only for the moving endpoint. Any additional exterior connections stay on the exterior and can be kept out of the hidden collar charts. The square-root signs at $O$ are labeled once for the count.

For an unbranched path avoiding these punctures track the axial log index by a variable $t$ and the sign of the extra square root by a factor $-1$. For closed based words these give the multiplicative character
\[
                     \chi(P)=t,\qquad\chi(A)=-1,\qquad
                              \chi(M)=t^{-1}.
\]
The opposite puncture $c$ is outside all three loops. For a word $u$ let $[u]$ be its vector of signed edge counts with entries in $\mathbb Z[t,t^{-1}]$, with $[P],[A],[M]$ the three basis vectors. Following the paths gives
\[
     [uv]=[u]+\chi(u)[v],\qquad [u^{-1}]=-\chi(u)^{-1}[u].               \tag{7}
\]
For example $[A^{-1}]=[A]$, since a reverse planar circuit also connects the same two square-root signs. The coefficient of $t^j$ in the $A$ entry is the signed number of passages between the two lifted circular arcs in the collar chart on log sheet $j$. A positive circuit traversed from the $+$ sign contributes $+1$, from the $-$ sign $-1$. The two other spokes do not enter this collar. The correspondence follows directly by splitting each word at its visits to $O$ and by lifting the two sign-changing pieces at $a$. This count is independent of the homology representative: slicing a finite bounding two-chain along either lifted circular arc in a nonphysical half-disk gives a compact one-chain there, whose signed boundary has total zero. Equivalently this is the relative crossing number of NOL-3 with occurrences of the same-sheet connectors ignored.

For an adjacent pair of letters $X,Y$ use the pure motion which conjugates both by $XY$ and fixes the remaining letter. Here is the elementary braid justification. A full turn of the two neighboring punctures in a disk about their two spokes, away from the remaining puncture and the outside stem, gives a boundary twist. The two entering arcs each acquire a full boundary loop, which in the chosen basis is $XY$; their reversed exits acquire its inverse. The remaining spoke stays fixed. Shrinking the motion of the focus to its fixed position gives the same pure braid with just $a$ going once around the focus. For instance in a disk the configuration of two ordered points projects to the first point with once-punctured disk fiber by small disk translations; the base disk is contractible and the winding of their difference identifies this fundamental group with $\mathbb Z$. Thus the two motions of the same winding are homotopic relative endpoints. Use the twist orientation corresponding to the indicated conjugation, the same for both pairs. These motions are realized with the foci fixed throughout. They can take place on the actual zero curve by the parameter-motion argument. The simultaneous motion of $c$ is in the exterior and may be lifted by exterior isotopies leaving the entire compact interior configuration fixed. At most it changes the overall square-root sign on that interior, irrelevant to nonzero crossings.

Apply the **square** of the adjacent motion first to $(P,A)$ and then the square for $(A,M)$. A square conjugates each letter of the pair by $(XY)^2$, since $XY$ is fixed. By (7), for a letter $Z$ in that pair,
\[
  [(XY)^2 Z (XY)^{-2}]
   =(1-\chi(Z))(1+\chi(XY))\big([X]+\chi(X)[Y]\big)
                      +\chi(XY)^2[Z].
\]
The $A$ coefficient of the image of $A$ under the first squared motion is
\[
                           2(1-t)t+t^2=2t-t^2 .
\]
Under the second squared motion it is
\[
                         2(1-t^{-1})+t^{-2}.
\]
The first image uses only $P,A$, the second motion fixes $P$, and both actions preserve $\chi$. Therefore the $A$ entry for the composed motion is their product:
\[
        (2t-t^2)(2-2t^{-1}+t^{-2})
                         =-2t^2+6t-5+2t^{-1}.                         \tag{8}
\]
In particular its only odd coefficient is on the original physical log sheet. The nonzero coefficients on sheets $2,1,-1$ are all **even**. The overall sign in (8) is immaterial. As a check, the coefficient sum is one and the first log-index moment vanishes, as required by cancellation of the additive logarithmic increment in the actual field.

### Why the marked class must stop

Move back toward the starting real arc along the short original approach. In a smaller half-disk the meridian representative in (8) moves with the $a$ endpoint, the other spokes staying outside. The exterior $c$ motion stays off all nonphysical sheets. The nonzero signed crossings in the nonphysical sheets therefore persist up to the entrance. In fact the same count can be made in an arbitrarily small collar about the limiting point, once $a$ is sufficiently close: move the meridian circle and the end of its spoke into that collar, using the same stem for every occurrence of the letter. No other letter need enter.

If the resulting marked class continued to the real arc, a compact supporting representative at that point would miss a sufficiently small nonphysical collar over it. This follows from compactness and the unique physical point over the wall projection. Local transport of that compact representative would have zero relative crossings there for all sufficiently close parameters, contradicting (8). More quantitatively the class has price tending to zero. For any fixed positive level, a sufficiently small neighborhood of the missing boundary in any one of the indicated sheets has $g$ below that level by the smooth collar barrier of NOL-6. A representative above the level could have no crossing in that neighborhood. The other, original class persists compactly through the real arc and has positive limiting lower price there.

The effect is stable on an open physical subarc. In the small inward projection half-chart both classes continue by the local collar isotopies, and the fixed nonphysical crossing numbers apply at the returns to a smaller real arc. The same ordinary Brownian argument as in NOL-6 gives positive probability of the unequal lifetimes.

Thus the **same** true physical zero-curve orbit contains, at one projected germ, equal full fields, equal odd labels, and different prices, with loss caused by even transfers only. This strengthens the arbitrary-cycle test NMX-8. It does not contradict N125, which compares grouped potentials using the shared odd labels rather than pricing by those disappearing even transfers. It is a specific obstruction on the axial-trace continuation surface, not a theorem about a different choice of surface carrying a full opposite profile.
