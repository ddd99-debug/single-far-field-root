# NDS. A rank-one equation along the escaping root itself

Assume the single-puncture continuation in NRS-9 and the physical normalizations of R2243. No choice of order or growth type at the puncture is made. In this note \(a=z+i\rho,\ b=z-i\rho\) in one of the signed meridian conventions; interchanging these coordinates changes nothing. They are the two complex heights of N119 and N123. The letter \(t\) below is a **variable first height**, not the radius in R2243. The lifted radius in the pair \((t,b)\) is one determination of \(\sqrt{tb}\). Work over the normalization of the one-dimensional part of the joint zero set on this cover. By R2243,
\[
                     |a|\to\infty \quad\Longrightarrow\quad b\to0      \tag{1}
\]
uniformly on it: the ratio of radial modulus to the larger angular modulus is \(\min(|a|,|b|)\), and bounded angular moduli have bounded radii. This does not assert the converse.

## NDS-03. Removing the opposite-coordinate motion exactly

Fix \(R>4\). Allow \(t\) on a finite part of the universal cover
\[
     \mathcal V=\{\,|t|>R,\ -4\pi<\arg t<4\pi\,\}.
\]
This covers both radial determinations with room to spare. Fix the \(a\) variable at \(|a|>2R+4\), \(|\arg a|<\pi\) on the middle part of this strip, and \(|b|<1\). Other fixed sectors are obtained by moving the argument window. Let \(d_{\mathcal V}\) be the intrinsic distance for the lifted Euclidean length \(|dt|\). One has
\[
 |t-a|\le d_{\mathcal V}(t,a)\le |t|+|a|+C_R
\]
by a path turning at a fixed inner radius, with the first distance taken on the plane. Choose determinations along each root path so the evaluation at \(t=a\) is the actual common zero. For each sign \(\sigma\) define the weighted scattered profile and weighted plane
\[
 G(t,b)=\sqrt{t-b}\,s_\sigma(t,b),\qquad
 P(t,b)=\sqrt{t-b}\,e^{\sigma ik(t+b)/2},\qquad H=G_t .
\]
Use a continuous square root on the strip. The physical three-dimensional axial equation gives
\[
             G_{tb}=VG,\qquad P_{tb}=VP,\qquad
             V(t,b)=-k^2/4+1/[4(t-b)^2].                              \tag{2}
\]
Indeed the unweighted equation is \(4U_{tb}-2(U_t-U_b)/(t-b)+k^2U=0\). Unlike the actual scattered profile, \(V,P\) are analytic up to and across \(b=0\) on this strip. For each fixed nonzero \(b\), the true scattered profile and its derivative are of growth at most \(C_b e^{C_b\sqrt{|t|}}\) there, locally uniformly for \(b\) in compact punctured sets and on both marks. This follows directly from R2243 (N2), since the two reciprocal arguments \(1/b,1/t\) are bounded, the angular polynomial after radial scaling has at most \(n+1\) bounded-exponential terms, and \(|Z_n(k\sqrt{tb})|\le e^{2k\sqrt{|tb|}}\). Derivatives follow by interior Cauchy estimates with a larger window and smaller radius.

Along a holomorphic root trajectory \(G(a,b)=-P(a,b)\), the profile \(H(\cdot,b)\) obeys
\[
 dH=(L(a,b)H-V(\cdot,b)P(a,b))\,db,\qquad
       (L(a,\xi)f)(t)=V(t,\xi)\int_a^t f(s)\,ds .                      \tag{3}
\]
This uses the actual integral of \(H\) along the chosen strip, with no prescribed bound on the length of the root path in \(b\).

For \(\epsilon>0\), let \(\mathcal B_{a,\epsilon}\) be the Banach space of holomorphic functions with norm
\[
                 \|f\|_{a,\epsilon}
                    =\sup_{\mathcal V}e^{-\epsilon d_{\mathcal V}(a,t)}
                             |f(t)|.
\]
All these spaces for fixed \(\epsilon\) have equivalent norms when the center varies. The operator \(L(a,\xi)\) has norm \(\le C/\epsilon\) by integration along paths approaching the intrinsic distance and the bound on \(V\). The strip is simply connected, so the integral is path-independent there. Its \(a\)-derivative acts by \(f\mapsto -V(\cdot,\xi)f(a)\). These are holomorphic operator families locally, by Cauchy estimates for evaluation near the center. At fixed \(a\), solve the ordinary analytic equations in \(|\xi|<1\)
\[
 W_\xi= L(a,\xi)W,\quad W(a,0)=I;\qquad
 \Psi_\xi=L(a,\xi)\Psi-V(\cdot,\xi)P(a,\xi),\quad \Psi(a,0)=0 .
\]
Successive integral iteration gives holomorphic solutions with
\[
 \|W^{\pm1}\|\le e^{C|\xi|/\epsilon},\qquad
 \|\Psi(a,\xi)\|_{a,\epsilon}\le C_\epsilon|\xi|\sqrt{|a|}
                                      e^{-\sigma k\Im a/2}.
\]
For the inverse use \((W^{-1})_\xi=-W^{-1}L\). The functions are consistent for all these weights by uniqueness in the larger space. Define
\[
 Z=W(a,b)^{-1}(H(\cdot,b)-\Psi(a,b)),\qquad
 K(t;a,b)=\int_0^b [W(a,\xi)^{-1}V(\cdot,\xi)](t)\,d\xi .
\]
Then on the actual lifted root the full equation is
\[
             dZ(t)=K(t;a,b)\,[Z(a)+P_t(a,0)]\,da,\qquad
             \|K\|_{a,\epsilon}\le C_\epsilon |b| .                    \tag{4}
\]
In particular it has **no term in \(db\)**, even on paths winding about zero.

To check (4), fix a profile \(Z\) for the moment and set \(\widetilde H=WZ+\Psi\). Evaluation at \(t=a\) gives
\[
 \widetilde H(a)=Z(a)-\int_0^\xi V(a,\eta)P(a,\eta)\,d\eta
                =Z(a)+P_t(a,0)-P_t(a,\xi).
\]
Differentiating the defining equation in the parameter \(a\) with \(Z\) and the evaluation variable \(t\) fixed yields
\[
 (\partial_a\widetilde H)_\xi
     =L\partial_a\widetilde H -V(\cdot,\xi)[Z(a)+P_t(a,0)] .
\]
Its initial value is zero. Variation of constants gives
\(\partial_a\widetilde H=-W K(\cdot;a,\xi)[Z(a)+P_t(a,0)]\).
In \(dH=d(WZ+\Psi)\) the \(db\) terms on the root cancel by (3), proving (4). This argument uses an auxiliary regular parameter \(\xi\) for the analytic coefficients only. It does not extend the actual solution in \(b\) through the puncture.

### Horizontal consequence for rectifiable lifts

If \(a=s+ih\) moves to the right on a fixed horizontal line and has a continuing lifted root for every sufficiently large \(s\), the whole scattered profile on both radial determinations satisfies
\[
 \log^+\sup_{\substack{|t|>R+2\\\text{both radial marks}}}
       e^{-\epsilon |t|}\big(|G(t,b(s))|+|G_t(t,b(s))|\big)=o(s)
                         \qquad(\epsilon>0).                           \tag{5}
\]
Here and below bounds on a two-sheeted quantity mean the absolute values on both marks, so the square-root convention does not matter. To prove this, use any smaller weight \(\eta>0\). Moving the center in (4) adds at most \(\eta\) to the upper logarithmic norm derivative. The coefficient norm is \(O_\eta(|b|)=o(1)\) by (1), and the additive term has norm \(O_{\eta,h}(|b|\sqrt s)\). Gronwall, or a partition using the triangle inequality for the moving norms, gives \(\log^+\|Z\|_{a,\eta}\le\eta s+o(s)\). The bounds on \(W,\Psi\) give the same estimate for \(H\); integration from \(a\), using \(G(a,b)=-P(a,b)\), gives it for \(G\) too. Returning to the fixed weight costs at most \(\eta s+O_{\eta,h,R}(1)\) by the distance inequality. Take \(\eta\downarrow0\) with \(\eta<\epsilon\). The same argument applies along bounded-height paths with arclength \(O(s)\), at real progress comparable to \(s\) along the tail.

## NDS-04. Actual lifts keeping the whole profile estimate in arbitrarily narrow strips

A lift of a particular deterministic horizontal line was not assumed in the problem. Here is a way to obtain the same bound on an actual escaping path, avoiding any assertion about that particular line. Let \(D\) be a component with unbounded \(a\), and put \(v=1+i\lambda\) with \(\lambda\in\mathbb R\). Every horizontal or tilted half-strip of arbitrary positive width about \(a_c(s)=vs+ih\), \(s\) sufficiently large, contains on its tail a continuous path \(a(s)=a_c(s)+O(1)\) lifting to \(D\) for all \(s\) on the tail. The perturbation can be chosen convergent and arbitrarily small. On this lift, simultaneously for both signs and all \(\epsilon>0\),
\[
 \log^+\sup_{\substack{|t|>R+2\\\text{both radial marks}}}
 e^{-\epsilon |t|}\big(|G_\sigma(t,b(s))|+|G_{\sigma,t}(t,b(s))|\big)
                        \le p_\sigma s+o(s),\quad
              p_\sigma=\max(0,-\sigma k\lambda/2).                     \tag{6}
\]
If \(p_\sigma>0\), for every sufficiently small \(\eta>0\) the stronger moving-center estimate holds on a slightly smaller strip:
\[
             \|G_{\sigma,t}\|_{a(s),\eta}
                       =o\big(\sqrt s\, e^{p_\sigma s}\big).           \tag{7}
\]
In (7) the center and the indicated determination are those of the actual continued root, and the distance is intrinsic on the smaller strip. In particular the current root is simple in the first-height variable at fixed \(b\) for all sufficiently large \(s\) if \(\lambda\ne0\).

### Existence of lifts

Work over an exterior region \(|a|>A_0\) so large that \(|b|<1/2\) on all joint points by (1). The projections are nonconstant on \(D\) by R2243 and the absence of vertical components. Start over a noncritical base point and avoid all critical and normalization-singular values, a countable set. Planar Brownian paths lift through every finite time during which their base stays in a compact part of this exterior, almost surely. In fact stop the lift at its first failure. The holomorphic function \(b\) of the lifted motion is a bounded complex local martingale up to that time. Thus it has a limit and finite quadratic variation at a finite terminal time, by the stopped second moment identity and martingale convergence. Its two real coordinates have equal clocks and zero cross variation. A zero limit is impossible, since a planar Brownian motion run to a finite clock and continued beyond that clock does not hit a point. The same holds for a fixed nonzero constant coordinate without using a clock. With \(a,b\) finite and nonzero the covering marks and normalization lie in a compact region near the limiting fiber. A regular inverse chart at a cluster point continues the lift along the tail, a contradiction. Exhaust by compact subregions and finite base times.

One can first reach a regular point in a small disk around any desired large starting location: start from an available regular lift with large \(|a|\), use a Brownian base path staying inside a compact corridor in this exterior and ending in the disk, an event of positive probability. The preceding lifting statement applies there. Now start at \(a_*\) within a small fraction of the desired strip width of \(a_c(s_0)\) and take
\[
        a(s)=a_*+v(s-s_0)+\delta\int_{s_0}^s e^{-(u-s_0)/2}\,dB(u),      \tag{8}
\]
where \(B\) is standard planar Brownian motion. On every finite interval this law is absolutely continuous with respect to the same motion without the deterministic drift, by the deterministic Cameron–Martin shift after a change of time. The latter is time-changed planar Brownian motion, so the preceding almost-sure lifting statement applies up to departure from the exterior region. The stochastic part in (8) has bounded total Brownian clock, and with positive probability stays inside the required remaining width throughout, converging to a finite limit. Work stopped at departure from this tube and on the positive-probability event of never departing. The starting location and radius may be taken so far out that the whole tube on this tail has \(\Re a>2R+4\).

### Control on the moving strip

Equation (4) holds along the lifted motion in the Itô sense because the dependence in every regular inverse chart is holomorphic and \([a,a]=0\). Localizing to compact regular chart pieces first justifies the differential along the whole path by continuation. In particular the possibly rapid variation of \(b\) gives no stochastic term in addition to (4).

Fix a small \(\eta>0\). On the original strip \(\mathcal V\) define a moving Hilbert norm
\[
  \|f\|_s^2=\int_{\mathcal V}|f(t)|^2
                   e^{-2\eta d_{\mathcal V}(a_c(s),t)}\,dA(t)
\]
with Euclidean area on the cover. Evaluation at the actual \(a(s)\) is bounded in this norm uniformly on the stopped tube, by the holomorphic mean inequality on a fixed interior disk and the bounded distance to \(a_c(s)\). Also \(\|K\|_s\le C_\eta |b|\), by the bound of (4) with exponent \(\eta/2\), since there are only finitely many turns and the planar area in a metric ball is at most a constant times its squared radius. All analytic families used above take values locally in this Hilbert space by the strip growth bounds. There is no assumption that indefinite integration is bounded for this Hilbert norm.

For one sign write \(p=p_\sigma,\ Z_1=Z/(\sqrt s\,e^{ps})\) and \(E(s)=\|Z_1\|_s^2\). In the equation for \(Z_1\), the scalar \(P_t(a,0)/(\sqrt s\,e^{ps})\) stays bounded, and the coefficient of \(da\) has Hilbert norm at most \(C_\eta |b|(1+\sqrt E)\) by rank one. The norm weight itself has logarithmic derivative of modulus at most \(2\eta|v|\) almost everywhere. Therefore the real Itô energy inequality is
\[
 \begin{split}
 dE &\le [(2\eta|v|-2p)E+C_\eta |b|(1+E)]\,ds+dM,\\
 d\langle M\rangle_s &\le C_\eta e^{-(s-s_0)}(1+E)^2\,ds .
 \end{split}                                                         \tag{9}
\]
Indeed differentiation of the scalar normalization contributes \((-2p-1/s)E\). The drift in \(a\) is the fixed \(v\), and the quadratic term from (8) is bounded by \(C_\eta e^{-(s-s_0)} |b|^2(1+E)\). These calculations follow by the squared Hilbert norm identity, or integrating the scalar Itô formula in \(t\) after localizing to bounded norm on finite time intervals. The Lipschitz dependence of the weight on the center gives the stated finite-variation bound by integration in \(s\).

Apply the real log formula to \(1+E\). The transformed martingale converges almost surely by (9), while the drift is at most
\[
            (2\eta|v|-2p)\frac{E}{1+E}+C_\eta |b|.
\]
By (1) the final term tends to zero. Thus for \(p=0\),
\(\log(1+E)\le 2\eta|v|s+o(s)\). If \(p>\eta|v|\), the same argument gives \(E\to0\). For the latter assertion, above any fixed positive threshold of \(\log(1+E)\) the drift is eventually strictly negative. Persistence above it is impossible, and after returning below it the vanishing oscillation of the converging martingale on tails prevents a later rise by another fixed threshold.

Restrict to \(|t|>R+1,\ |\arg t|<3\pi\) and use interior unit disks, reduced by a fixed factor if necessary. The mean inequality shows
\(\|Z\|_{a(s),\eta}\le C_\eta\sqrt s\,e^{ps}\sqrt E\)
for the intrinsic norm on this smaller strip. Indeed the restricted distances are no shorter and the two centers are within a bounded distance. The operators \(W,\Psi\) restrict to this strip by uniqueness of their analytic integral formulas and path independence. Their bounds give (7), and the corresponding moving bound for \(p=0\) as in NDS-03. Integration of \(H\) recovers \(G\) using its prescribed value at the root. Converting to the fixed weight \(\epsilon\) with \(\eta<\epsilon\) costs at most \(e^{\eta |v|s+O(1)}\). Take a countable sequence \(\eta\downarrow0\) for both signs on the same probability-one event. This proves (6). For the simplicity assertion, \(P_t(a,b)=(\sigma ik/2+1/(2(a-b)))P(a,b)\) has modulus comparable to \(\sqrt s\,e^{ps}\) for the growing sign, and (7) precludes cancellation in the derivative of the full weighted field.

### Consequences on the complete fiber

On the same \(b=b(s)\), all other joint points with first height \(a'\) on either determination satisfy, for each \(\epsilon>0\) and \(|a'|>R+2\),
\[
                 -\sigma k\Im a'/2
                      \le p_\sigma s+\epsilon |a'|+o(s) .             \tag{10}
\]
This follows from \(|G_\sigma(a',b)|=|P_\sigma(a',b)|\) and (6). In particular for all \(|a'|=O(s)\) their imaginary parts lie in
\[
           [\,\min(0,\lambda)s-o(s),\ \max(0,\lambda)s+o(s)\,] .
\]
For horizontal lifts this says \(|\Im a'|=o(|a'|)\) uniformly for every fixed lower bound \(|a'|\ge c s,\ c>0\), with no upper bound on \(|a'|\). For tilted lifts any roots with \(|a'|/s\to\infty\) also have this near-real property. No earlier empty directional fiber enters these estimates.

## NDS-05. Finite termination of a deterministic N127 lift

Suppose the horizontal lift in N127 starts at sufficiently large positive real part and escapes the projection at a finite height parameter \(a=a_*\) along its straight segment, meaning \(X\to\infty\) and hence \(b=1/X\to0\). Then for each sign the entire continued scattered profile and its first-height derivative have **finite limits in every fixed exponential weight** on the indicated strip, on the transported determination. More precisely the limiting derivative is a profile \(Z_*(t)\), and the limit for \(G\) is
\[
                -P(a_*,0)+\int_{a_*}^t Z_*(u)\,du .
\]
In particular the limiting weighted total vanishes at \(a_*\) and is not identically zero. A nontrivial profile limit need not be its analytic continuation across \(b=0\).

Indeed use (4) on a terminal subsegment with \(|b|<1/2\), no matter how much the opposite coordinate winds. All center norms are uniformly equivalent on that segment. At a projection branch point the differential identity pulls back to the power parameter on the normalization, so its integral holds across the point along the lifted segment. On compact subsegments only finitely many such points occur. Gronwall on the finite length gives boundedness, then \(\|dZ/da\|=O(|b|)\to0\) on the regular pieces and the Cauchy criterion gives a limit. By the estimates for the gauge, \(W\to I,\ \Psi\to0\), and integration on the strip gives the stated limit of \(G\). These assertions hold with arbitrarily small positive weight, so the limiting scattered profile has zero exponential type in the stated bound. It cannot cancel the limiting plane identically, by growth on the imaginary half-ray with the sign making the plane grow.

### Limit of the method

Equations (4)–(10) use the exact actual scattered correction and plane separately. An additional regular Herglotz term changes the driving boundary datum and its derivative, and its first-height exponential growth on the weighted strips cannot be dropped. The NDS-03 normalization does not imply a global unilateral bound on \(a\) at fixed \(b\): (10) leaves first heights tending to infinity nearly parallel to the real axis, including the current horizontal root itself. A finite terminal limit as in NDS-05 also supplies no equality of the limits on different incoming paths to the puncture. Neither the strip estimates nor the earlier directional comparisons prove that such horizontal passages cannot occur for the original two true walls.
