# Transfer of a common graph constraint through occupied offsets

## Statement

Fix \(k>0\) and a unit direction \(d\). Use a bounded nonempty path connected open material, its entire smooth connected compact one-sided embedded boundary and its own connected exterior, of arbitrary allowed topology. The incident wave is \(e^{ikd\cdot Z}\) with coefficient one. Use the sound-soft Helmholtz total for that incident wave, the Sommerfeld radiation condition on the correction and the convention of outgoing far term \(e^{ikr}F/(4\pi r)\). Use this field and its conjugate, with the third axis along the prescribed direction. Write \(q=y_1+i y_2\), and after choosing an origin put
\[
 Z_1-iZ_2=t^2,\quad Z_3=tu,\quad Z_1+iZ_2=b-u^2,\quad
 T=\epsilon ikt,\qquad\zeta=u/T,\qquad \epsilon=\pm1.
\]
The totals have the form \(e^{\epsilon ikZ_3}-S_\epsilon\) with
\[
 S_\epsilon=\int e^{\epsilon ik r_y}r_y^{-1}d\mu_\epsilon(y),\qquad
 r_y=t\sqrt{b-q-2uy_3/t+(|y|^2-(b-u^2)\bar q)/t^2}.
\]
Here \(4\pi d\mu_+\) is the exterior total conormal into the fluid times area on the complete true wall, and \(\mu_-\) is its conjugate. This is the zero-extension representation.

Assume on an open disk of \(b\ne0\) missing the projection of the closed solid a continuous choice of the leading root over the solid, the corresponding near-one correction, and one common graph for all sufficiently large complex \(t\) on a finite cover,
\[
       u=G(t^{-1/h},b),\qquad G(0,b)^2=b ,
\]
holomorphic through the zero parameter locally over the disk. Use both signs on that same marking. Set
\[
   b=e^z,\quad G(0,b)=e^{z/2}\ \text{initially},\qquad
   ikt e^{z/2}=R v,\qquad u=e^{z/2}Y .
\]
Here \(R\to+\infty\) and \(v\) ranges in a compact annulus in \(\mathbb C^*\).

Use the holomorphic approximations of R2425 with \(D\ge2\), \(0<\delta<1\), and set \(V_\epsilon=e^{\epsilon RvY}-\widetilde S_{\epsilon,R}\). On any fixed compact target of the log plane there are \(e_R\downarrow0\) (or tending to zero), \(c,C>0\) such that for every \(v\), choosing \(\epsilon\) with \(\Re(\epsilon v)\ge0\), one has
\[
   |Y-1|\le C M e_R,\qquad V_\epsilon=0,\qquad
   |V_{-\epsilon}|\le\exp(-cR^{D-1}\log R)
   \tag{B}
\]
for some \(Y\) at every target offset except a set of inner logarithmic capacity at most \(C e^{-c M}\), whenever \(M\ge1\) and \(M e_R\) is sufficiently small. The exception can depend on \(v\). Arbitrary fixed finite turns in the offset and crossings of the material projection are allowed.

There is a sign \(\mu\) for which, on compact products of lifted offsets and \(v\) in \(\Re(\mu v)<0\), outside a set of volume tending to zero, a point in (B) tending to \(Y=1\) is within \(R^{-N}\) of a zero of the correction \(\widetilde S_{\mu,R}\) for every fixed \(N\) and all sufficiently large \(R\). On compact parts of the initial chart the same proximity holds between the actual graph and zeros of the actual correction \(S_\mu\).

## Proof

We use two results on this same marking, with the change of coordinates detailed in the proof of (D). Their full texts are included at the end. The numbering within each appendix is local. R2425 is Appendix I and R2422 is Appendix II.

* R2425, *Sharp estimates for both markings through occupied offsets at every power-small tilt*, approximation part of the statement. Review R2426–27, run `20261213T220109Z_37fab6269996`, SHA-256 `e865b694a75ffd1263b202e963c7cd155565b0ede0aa374e235997d8aa55e49d`. Under the graph hypothesis just stated, there are holomorphic \(\widetilde S_{\epsilon,R}\) on the log cover of \(b\ne0\), \(T\ne0\), \(\zeta\in\mathbb C\). On arbitrary compact parts in log offset with \(R/2\le|T|\le2R,\ |\zeta|\le R^{-\delta}\), allowing any fixed enlargements, the initial chart error is at most \(\exp(-c R^D\log R)\) and throughout the lifted region \(\log|\widetilde S_{\epsilon,R}|\le|\Re(T\sqrt b)|+o(R)\).
* R2422, *A finite axial zero graph with a nonzero limiting center slope requires a full opposite rate*, rate part of the statement and the compactness argument at the start of the proof. Review R2423–24, run `20261213T212711Z_c28f6949e831`, SHA-256 `035bc5a557e0aec2f2079de94460e6c4918fc5e5c77e72f591cb1bb5db10cd27`. Under this hypothesis on the initial disk, \(R^{-1}\log|S_\epsilon|\) has local \(L^1\) limit either \(\Re(\epsilon v)\) or \(|\Re v|\), and at least one sign has the latter limit. The parameter change is given below.

### Transfer by a positive current

A one-sided transfer of simultaneous smallness, using all the multiplicities on a single analytic zero set. This proof uses only elementary one-variable Green functions and positivity of a logarithm current. Its purpose is to avoid multiplying small-set exponents through a long chain of tiny root neighborhoods.

Let z range in a plane disk B and y in a fixed disk centered at 0. Work on neighborhoods of the closures. Suppose F,G are holomorphic, F is not identically zero on any vertical fiber, and on F=0 one has
                    Re y ≤ e
for some e>0. Let σ be a fixed nonnegative smooth probability density compactly supported inside B and K another compact subset of B. Assume that on every fiber above supp σ there is at least one zero y of F with |y|≤e and h(z,y)≥H, where
             h=C−log|G| ≥ 0
on the whole bidisk; h=+∞ at a zero. The constant C can be chosen separately at each stage. If log|G|≡−∞ replace h by a constant at least H. Fix a smooth nonnegative probability density τ supported near K with positive Green potential on B bounded above by M≥1. Then there are constants c,C_1>0 depending only on the fixed disks, σ,K and its chosen compact neighborhood, not on F,G,H,M,τ,e, such that if M e is sufficiently small,
 ∫_B τ(z) Σ_{F(z,y)=0, |y|≤C_1 M e} h(z,y) dA(z) ≥ c H .        (A)
The sum uses the orders on the vertical fiber. This is a mass transfer, with no bound on the degree needed. On the left one may use the same smooth regularization h_δ=C−(1/2)log(|G|²+δ²) if it is nonnegative and has the required lower bound above supp σ. For (A) with h itself one may increase C slightly and pass to the limit, or take 0<δ sufficiently small uniformly at the starting zeros and then increase H to the stated value.

Here is the proof. Write g_σ,g_τ for the Green potentials, normalized by −Δg=the density. They are zero on the boundary, and g_τ has a fixed strictly positive lower bound near supp σ by the explicit disk Green kernel and compact support. The function g_σ is bounded. Fix a sufficiently small c>0. The function φ=g_τ−c g_σ is at least b>0 on supp σ and everywhere ≤M. Set
                w(y)=r/(r+e−y),        r=A M e
with fixed large A. On Re y≤e one has |w|≤1 and Re w≤1. Near |y|≤e we have |1−w|≤2e/r there. Thus
                   ψ=φ(z)−2M(1−Re w)
is at least b/2 at all the starting zeros (A chosen large). On the zero set where ψ>0 one must have Re w>1/2, hence |y|≤3r+e. Take C_1=4A+2. For M e small, this is strictly inside the y disk. The pole is away from the whole zero set.

For completeness take T=i∂∂bar log|F| as a positive distribution on the bidisk. On every fixed compact subset log|F| is locally integrable: at a zero use the one-variable zeros of a fixed small y-circle with F nonzero on it, which stay inside with fixed count for nearby z. Dividing by the monic product of the inside roots leaves factors bounded above and below on a smaller box by the maximum principle (use the boundary with a margin). The integrals of |log|y−y'|| are uniformly bounded. Regularization by (1/2)log(|F|²+ε²) now converges in distributions. Its complex Hessian is positive, so T is a closed positive matrix of measures, supported on F=0. Wedging T with the base area form dA(z) disintegrates as a fixed positive constant times the sum of vertical point masses with their orders against dA(z), by the one-variable logarithm Laplacian and Fubini.

Let χ be a nonnegative smooth convex approximation of the positive part vanishing on (−∞,s], with derivative between zero and one and equal to one on [2s,∞), for a fixed 0<s<b/4. On the zero set χ(ψ) is supported in a compact subset of the bidisk, since φ=0 on ∂B and |y| is small where ψ>0. Extend χ(ψ) smoothly with a cutoff to be compactly supported, unchanged on a neighborhood of this portion of the zero set, vanishing near the remaining parts where its formula vanishes; this avoids the pole. For the smooth superharmonic test h_δ (in the complex Hessian sense), integration by parts using closedness gives
  ∫ h_δ (−i∂∂bar χ(ψ))∧T = ∫ χ(ψ)(−i∂∂bar h_δ)∧T ≥0.
On T, the left integrand is at most h_δ χ'(ψ)(−i∂∂bar ψ)∧T by convexity. The y term is harmonic, so the last expression uses only a fixed positive constant times (τ−cσ) dA(z)∧T. This proves (A) by the vertical disintegration, with χ'=1 at the selected initial zeros. In particular ramification, irreducible components splitting and collisions of sheets require no choice of local branches over the full path. Only the sum over the target fibers incurs a degree cost.

For an unregularized h, if the target integral is finite, use \(C+\varepsilon\) in the regularization, then take \(\delta\downarrow0\) first and \(\varepsilon\downarrow0\) next, using monotone convergence on both sides prior to inserting the bound H. On the compact portions considered, the number of vertical roots is locally uniformly bounded by finite covering with the small circles from the integrability argument. If the target integral is infinite the inequality is immediate.

The start hypothesis in (A) can be weakened to the sum of h at zeros in |y|≤e being at least H on each starting fiber. Indeed χ'=1 on all those zeros, and each contributes with its multiplicity. For a uniformly safe regularization one can use a fixed δ and choose C with one unit of margin. Since (A) uses the sum, there is no need to estimate the splitting of a multiple zero by a worst-case root bound on the starting side.

### Application to the two totals

Fix the nonzero centered graph, b=e^z on its log cover, choosing the additive turn so that e^{z/2}=G(0,b) on an initial b disk. Write v in any compact annulus of C*, R→+∞,
          ikt e^{z/2}=Rv,       u=e^{z/2}Y .
For each signed approximate potential from that theorem put
   V_ε=e^{ε RvY}−S̃_{ε,R}(T=εikt,b,ζ=u/T).
Use any fixed 0<δ<1 and D≥2 in that theorem. The parameters on fixed z compacta and bounded Y have |ζ|=O(R^{-1}) and |T| comparable to R, so its bounds with enlargements apply. For each v choose ε=±1 with Re(εv)≥0, including either at equality. On any fixed compact part of the log cover there is a scale e_R→0, bounded below by a fixed negative power of R, with the following consequence for any compact target K. For every fixed finite M≥1 and every smooth nonnegative probability density τ supported near K with Green potential bounded by M on a fixed larger disk, for every sufficiently large R and every such v, there are z∈supp τ and Y with
   |Y−1|≤C M e_R,     V_ε=0,      |V_{−ε}|≤exp(−c R^{D−1} log R).    (B)
Here c>0 and C do not depend on M or the density. In fact the conclusion holds uniformly if M e_R stays sufficiently small. All lifts, including arbitrary fixed finite turns around zero, are allowed. There is no inference identifying the continued corrections with newly selected real-space layers on a different clear component.

Take a large disk B in z containing the initial disk (shrunk if necessary) and the targets with margins. Use y=εv(Y−1), F=V_ε and G=V_{−ε}. On a fixed large y disk, say |y|≤8, the bound (B) in R2425 gives
  |e^{-ε Rv} S̃_{ε,R}|≤e^{o(R)}
uniformly in these parameters. Thus at a zero of F we have Re y≤e_R for a uniform e_R→0. Increase it to have e_R≥R^{-1/(2h)}, h the graph cover degree. The other sign obeys |G|≤e^{C_0R}. The analytic function f=e^{-ε Rv}F has the form e^{Ry} minus the first normalized correction. On |y|≤8 it is bounded by e^{9R}, and at y=1 has modulus ≥e^R/2 uniformly. In particular, by Jensen's formula on disks about 1, it has at most C_2R zeros in |y−1|≤4, uniformly in z on this disk. No vertical fiber is identically zero.

On an initial compact z subdisk with interior we have, for every v, true common Y_g=1+O(R^{-1/h}), any one of the given branches. At the corresponding y_g, |y_g|≤e_R/2 and
      |f(y_g)|+|G(y_g)|≤exp(−2c_0 R^D log R)
by the error estimates, for a fixed small c_0>0. Dependence on z,v is suppressed. Put H_0=c_0 R^D log R. Factor f in a disk about 1 of radius between 3 and 4 with no zeros on its boundary by the inside Blaschke factors, using that disk. The harmonic logarithm of the zero-free factor is ≤9R, and ≥R−1 at 1. Harnack on the radius-two disk applied to 9R minus that logarithm gives a lower bound −C R there. At y_g the modulus of each Blaschke factor is comparable to |y_g−y_i| with absolute constants, since y_g is in the radius-two disk. Consequently
         Σ_i max(0,−log |y_i−y_g|) ≥2H_0−C R,
including orders and allowing infinity. Truncating each summand at H_0 leaves at least H_0 for large R. Discarding roots with |y_i|>e_R loses O(R log R), hence less than H_0/2. On the remaining roots use the bound |G'|≤e^{C_3R} by Cauchy. With a sufficiently large fixed C_4 the nonnegative smooth test
         h_*= C_4R−(1/2)log(|G|²+exp(−4 H_0))
dominates those truncated summands individually, since |G(y_i)|≤exp(−2H_0)+e^{C_3R}|y_i−y_g|. The argument used only existence of a graph value on each starting fiber. In particular it works when several zeros have split on the approximate equation.

Use (A) in its sum version with any starting probability density σ supported in that initial subdisk and a fixed small y disk, e.g. |y|<1/2. The transmitted sum for h_* is at least a fixed positive multiple of H_0. The number of roots over every target in that disk is ≤C_2R. On at least one such fiber and root, h_*≥c_1 H_0/R, which gives (B) since D≥2 and C_4R is absorbed. For 1<D<2 the transmitted sum conclusion alone applies by this argument, or use a larger cutoff exponent as allowed in R2425. For applications we can and do take D arbitrarily large. All estimates are on neighborhoods of the compact charts; there is no loss per disk traversed in the logarithmic smallness.

In particular for D≥2 the conclusion is simultaneous on a subset meeting every fixed open target disk, with v arbitrary, and one may replace C M e_R by any fixed positive tolerance while retaining the same exponential exponent on the other sign. It holds for sets of target offsets of fixed positive logarithmic capacity in the sense detailed separately. It is the joint constraint on the SAME marking that has moved here. Previously the small PDE residual and the exact sum on opposite markings in R2425 did not alone assert this constraint.

Let T_0 be a fixed compact target in B, and take D≥2. Take M≥1 with M e_R sufficiently small. After increasing the absolute constant in the location bound, for every compact subset E⊂T_0 with NO point satisfying (B),
                 cap_log E ≤ C exp(−c M) .                         (C)
Here logarithmic capacity is exp(−inf energy) with pair kernel log(1/|z−z'|) and probability measures, and all constants have the uniformities of the preceding argument. In particular M=e_R^{-1/2} works and the right side tends to zero. This assertion concerns the lifted offsets in the log plane. It also applies to every compactum of fixed positive capacity, including curves in the lift.

Details. Normalize the energy kernel by using log(L/|z−z'|) with L larger than twice the diameter of B. If a probability on E has energy I<∞, at least half its mass has potential at most 2I. Restrict to this closed set (lower semicontinuity) and renormalize. The new potential is at most 4I on its support. It is at most 4I+log 2 throughout the disk: take a nearest point x of the compact support to z, so |x−w|≤2|z−w| for every w there. The disk Green kernel for −Δ is bounded by a fixed multiple of this normalized logarithmic kernel. Smooth the probability by small radial convolutions of integral one. The potentials of the logarithmic kernel remain bounded by 4I+log 2 by the circle means of log distance, uniformly as the supports approach E. Consequently the smoothed measures have Green potentials ≤C_0(1+I). Apply the preceding argument, then pass to a limit of the obtained points for this fixed R,v using the continuity of the approximate functions. If E is bad, every I therefore satisfies C_0(1+I)>M. The energy definition gives (C). The sets of bad points are relatively open within the fixed target since the root condition is a compact projection at fixed bounds, so compact subsets also suffice for the usual inner capacity version.

More generally v may be any holomorphic function of z staying in a fixed compact annulus with Re(εv)≥0 on the entire test disk B. All estimates and the positive current remain valid, since ε is fixed and y=εv(z)(Y−1) is a holomorphic change. The real part may vanish identically. Thus on any such family the same loss and capacity bound hold, without choosing a branch of the starting graph. With constant v the same parameter R works on the whole angular annulus with ε chosen for v, but no single set of good offsets has been asserted for uncountably many v.

### The reflected sector

Here is a consequence for zeros of one correction itself, as opposed to independent simultaneous cancellation of the two totals. Use the variables z,v,Y and the functions above, with D≥2 and δ fixed. By R2422–24 there is a sign μ with full rate. For that sign,
             (1/R) log|S̃_{μ,R}| → |Re v|                             (D)
in local L¹ on C_z × C*_v × C_Y. In fact R2425 gives the upper bound there and even uniformly for |Y|≤R^α, 0<α<1−δ, on compact (z,v). On the initial lift take \(P=0\), \(w=e_1+i e_2\), \(b=a\) in the conventions of R2422. In detail \(t=\sqrt 2\lambda\), \(Z_3/R=vY/(ik)\) and \(u_{\rm old}=Z_3/\lambda^2\). Consequently \(w\cdot Z=a-Z_3^2/(2\lambda^2)=b-u^2\), \(Z\cdot Z=t^2 b=2\lambda^2 a\) and \(c(a)=\sqrt2 e^{z/2}\). The graph in the other coordinates is \(Z_3=\lambda\sqrt2\,G((\sqrt2\lambda)^{-1/h},a)\). The clear chart for all sufficiently small old tilts and its compatible marking are obtained by shrinking the initial offset disk and using compact separation plus the near-one square root on the source. These are nonsingular holomorphic parameter changes locally. Indeed λ/R=v/(√2 ik√b) and R u_old=(Z/R)/(λ/R)². Hence R2422 gives the asserted limit there for the actual correction. The superexponentially accurate replacement preserves convergence in measure, by first discarding the set where the actual logarithm divided by R is below −1. Use the same compactness and upper representative property of plurisubharmonic logarithms as in the beginning of the proof of R2422. Any subsequential L¹ limit is bounded above by |Re v|, and at each fixed v it is constant in z and Y by Liouville on complex lines (allow the identically −∞ alternative). It agrees with |Re v| on the starting open product as a plurisubharmonic representative. This gives (D) on the full product. Collapse is excluded by the starting convergence.

Consider compact products of lifted offsets and v in the half-plane Re(μv)<0, with distance from its boundary. Outside subsets of (z,v) of volume o(1), there exist both a point Y_* as in (B) with ε=−μ, |Y_*−1|=o(1), and a zero Y_0 of S̃_{μ,R} itself with
                  |Y_*−Y_0| ≤ R^{-N}                                  (E)
for each prescribed N, for all sufficiently large R. In this assertion the good sets can be chosen so (E) holds eventually for every fixed N with the same nearest-zero choice. The same conclusion holds on compact parts of the starting chart with the actual graph point as Y_* and the actual correction in (E).

Indeed take M=e_R^{-1/2} in (C). Bad fibers are measurable, by compact projection on the compact product, and have volume tending to zero. For example a set of area a has normalized area probability of logarithmic energy at most C+log⁺(1/a) by integrating the area bound min(1,πr²/a) over logarithmic radii. Apply (C) to compact subsets and integrate in v. By (D), after another deletion of volume o(1), for each such (z,v) there is Y_c in |Y_c−1|≤1 with log|S̃_{μ,R}(Y_c)|≥R|Re v|−o(R) uniformly, by Markov applied to the integral of the absolute discrepancy over the unit disk. At (B), however, log|S̃_{μ,R}(Y_*)|≤−R|Re v|+o(R). On the starting chart the same estimates hold for the actual correction, directly by the graph, R2422 and R2425.

For each good fiber Jensen at Y_c out to radius R^α/2 shows that the number m of zeros in |Y−Y_c|≤5 is o(R/log R), since the upper bound at the large radius differs from the center lower bound by o(R). Factor in a disk centered at Y_c with radius between 4 and 5 and no boundary zero. After division by the Blaschke factors, the harmonic logarithm is at least R|Re v|−o(R) in |Y−Y_c|≤2, by Harnack on the deficit relative to the upper bound. If all zeros were at distance at least R^{-N} from Y_*, the Blaschke factors there could lose at most m(N log R+O(1))=o(R) in logarithm, impossible since |Re v| is bounded below positively. This proves (E). The uniform o(R/log R) estimate permits the common choice of good sets.

Thus a true reflected sector must have zeros of the physical correction following the moving graph to every algebraic order on almost all scaled fibers of the original chart. They are in general different from the graph point, where the value equals the incident exponential. This is not a conclusion that the axial graph exists for a matched pair or that the continued approximation agrees with values of a physical marking newly selected at other offsets.

### Appendix I. Sharp estimates for both markings through occupied offsets at every power-small tilt

#### Statement

Use a bounded nonempty path connected open solid with connected complete compact smooth one-sided embedded boundary and connected own exterior, of arbitrary topology, at a prescribed real wave number \(k>0\), unit incident direction \(d\) taken as third axis, incident wave \(e^{ik Z_3}\) of coefficient one and outgoing normalization \(e^{ik r}F/(4\pi r)\). Use both physical corrections \(S_\epsilon\), so the total and its conjugate are \(e^{\epsilon ikZ_3}-S_\epsilon\), \(\epsilon=\pm1\). Green's representation after extension by zero gives
\[
 S_\epsilon=\int \frac{e^{\epsilon ik r_y}}{r_y}\,d\mu_\epsilon(y)
\]
with the physical conormal into the fluid times area divided by \(4\pi\) for the plus measure and the conjugate measure for the minus. We use complex bilinear squares. With \(q=y_1+i y_2\) set
\[
 Z_1-iZ_2=t^2,\quad Z_3=tu,\quad Z_1+iZ_2=b-u^2,\qquad
 T=\epsilon ikt,\quad X=T^2,\quad \zeta=u/T,\quad
 r_y=t\sqrt{b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2}.
\]
On an open disk of \(b\ne0\) missing the projection of the closed solid, use a continuous leading square root over the solid, with the consequent near-one correction. Suppose both totals vanish on
\[
 u=G(t^{-1/h},b),\qquad G(0,b)^2=b ,
\]
where \(h\) is a positive integer and \(G\) is holomorphic through parameter zero locally over the disk. Use the same root determination for the signs, all large \(t\) on the cover. This is the nonzero-slope hypothesis after centering. The theorem concerns that hypothesis only.

Write \(\mathcal L\) for the real-line integral
\[
 \mathcal L(b,\zeta)=\int \frac{\cosh\sqrt{-B_y G_y}}{\sqrt{G_y}}\,d\mu_\epsilon(y),
\quad G_y=b-q-2\epsilon ik y_3\zeta-k^2\bar q\zeta^2,\quad B_y=-k^2\bar q .
\]
On the universal cover of \(b\ne0\), every continued coefficient \(L_j=\partial_\zeta^j\mathcal L(b,0)\) satisfies on compact sets
\[
                 |L_j|\le C_\eta^{j+1}(j!)^{1+\eta}
                  \qquad\text{for every }\eta>0.                    \tag{A}
\]
The same estimate holds for the continued integral transform \(K_j\) specified below, on every compact path with its history avoiding \(p=0,b\), and also on the large-\(p\) initial branch. Here \(p\) is an auxiliary offset.

Fix any \(0<\delta<1\) and \(D>1\). For each large real \(R\) there are holomorphic functions \(\widetilde S_{\epsilon,R}\) on the log cover of \(b\ne0\), \(T\ne0\), \(\zeta\in\mathbb C\) (single valued in \(T\)), with the following properties on arbitrary fixed compact subsets in the lifted offset and for
\[
            R/2\le |T|\le 2R,\qquad |\zeta|\le R^{-\delta}.
\]
All estimates permit fixed enlargements in the displayed ranges.

* On compact parts of the initial disk, on its initial lift, the error from the actual \(S_\epsilon\) is at most \(\exp(-c R^D\log R)\) with \(c>0\). This holds for both markings, interchanged by \(T\mapsto-T\) at fixed \(b,\zeta\).
* Throughout the continued range the residual \((\Delta_Z+k^2)\widetilde S_{\epsilon,R}\) has that same bound, with possibly smaller \(c>0\). The sum for opposite markings is exactly the entire physical sine term. One may also differentiate the error and the residual any fixed number of times in spatial coordinates.
* Uniformly throughout that range,
\[
          \log|\widetilde S_{\epsilon,R}|
                    \le |\Re(T\sqrt b)|+o(R).                        \tag{B}
\]
Thus the same estimate holds for the actual marked corrections on the original disk, even on all \(|u|\le C R^{1-\delta}\). The roots of \(b\) in the bound are interchangeable.

This gives control to arbitrary exponential accuracy even on offset paths crossing the projection of the material. We do not assert convergence on any fixed tilt neighborhood after such a crossing. An identity on the graph in the starting disk is not asserted to continue as an exact graph through a singularity. The original uniqueness problem is open.

#### Proof

##### The two continuation inputs

Appendix I below contains the integral identities, continuation arguments and estimates being used. Its \(P\) is now zero. Its equation numbers are local. For each sign, in its notation, write \(C=t\int\cos(k r_y)/r_y\,d\mu_\epsilon\), and let \(B(X,b,\zeta)\) be its entire auxiliary function (4), with coefficients \(B_n\) and \(J_n=4^n(n!)^2B_n\). The pertinent identities, initially on the physical chart, are
\[
 C=\sum_{l\ge0}\frac{1}{l! X^l}\partial_\zeta^{2l}\partial_X^l B,
\qquad K(b,p,\zeta)=\sum_{n\ge0}\frac{J_n(b,\zeta)}{(b-p)^{n+1}},
\qquad \partial_b K=\frac{\partial_b\mathcal L}{b-p}.               \tag{C}
\]
The first is the binomial expansion of (6) in Appendix I. It is normally convergent at large \(|X|\) with a fixed small tilt margin. Write \(K_j=\partial_\zeta^j K(b,p,0)\).

For clarity the inputs from the appendix are these. Each \(L_j\) continues along every offset path missing zero. With \(b\) initially fixed, \(K_j\) continues from infinity along every finite path in \(p\) missing \(0,b\). On such compact chains its derivatives in tilt as indexed by \(j\) have bound \(C_\alpha\alpha^j(j!)^2\) for any fixed \(\alpha>0\), by (17). Around \(p=b\) on a suitable approach the change is \(2\pi i L'_j(p)\), by (16). These inputs do not require exponential type in the transverse argument after continuation.

##### Subharmonic estimates and monodromy

First, on the log cover of \(b\ne0\) each \(L_j\) has compactwise bounds \(C^{j+1}(j!)^2\). This follows from (17) for the two germs in the jump, continued along the path with the initially chosen anchor off the path as in Appendix I, then integration for the derivative. Arbitrary compact sets use finitely many such paths with endpoint neighborhoods. At the initial disk the bound improves to \(C^{j+1}j!\) by the initial tilt margin. In the log coordinate this improvement to every exponent \(1+\eta\) on all compact sets follows even by the three-circles theorem. Take a small closed disk at an initial point, any fixed larger disk with that center, and then an arbitrarily large fixed outer disk. The interpolation weight on the outer exponent 2 tends to zero. This proves (A) and also (A) for \(L'_j\) by Cauchy's estimate.

Fix \(b=b_0\) in the initial disk. On path charts of \(p\ne0,b_0\) consider the decreasing limit of upper regularized tail suprema
\[
       h_*=\lim_{N\to\infty}
                 \left(\sup_{j\ge N}\max\{1,\log|K_j(b_0,p)|/\log(j!)\}\right)^* ,
       \qquad N\ge2 .
\] In detail, the tail suprema are locally uniformly bounded above by (17); their upper regularizations are subharmonic by taking a sequence approaching a supremum and applying the disk submean inequality with the common upper bound. The limit is subharmonic and between 1 and 2. A uniform upper bound on smaller compact sets with any arbitrarily small fixed slack over its supremum then holds for all late terms, by compactness and upper semicontinuity of the decreasing tail envelopes.

This envelope is single valued. Choose a based positive turn about \(b_0\) approached as in (16), using an access path from large \(p\) around the short segment there, and a large circle enclosing both punctures. They can be chosen as generators: use a simple access arc from the large circle to the small one disjoint from the auxiliary short segment except for going around its endpoint, cutting the twice-punctured disk between these two circles. The large circle fixes the initial branch. The other generator changes it by a branch of \(2\pi i L'_j(p)\), of exponent at most \(1+\eta\) for every \(\eta>0\) on every further path. The reverse change is the negative of a continued increment. Consequently each finite word changes the original branch by a finite sum of terms with this same bound. It follows by the triangle inequality in both directions that the envelopes agree on all sheets. The bounded descended function extends subharmonically through the two punctures and is constant by Liouville. It equals 1 near infinity by the initial tilt margin. We have proved the bound (A) for \(K_j\) on its fixed-offset continuation paths.

For moving \(b,p\) we start with \(p\) large and an anchor \(b_0\) in the original disk off the projected \(p\)-path, which is possible for piecewise smooth paths. Transport an arc \(\gamma\) from \(b_0\) to \(b\) with the moving endpoint and puncture, avoiding \(0,p\). Start with a short arc on the initial disk. Then
\[
         K_j(b,p)=K_j(b_0,p)+\int_\gamma \frac{L_j'(v)}{v-p}\,dv       \tag{D}
\]
continues the initial germ by (C). To arrange the arcs one can also take \(b_0\) off the \(b\)-path, then transport by smooth isotopies fixing \(0,b_0\), using disjoint small disks about \(p,b\) with vector fields equal to their velocities near their centers. There is a positive separation on the compact paths. Lengths and log lifts of the arcs stay bounded and they stay uniformly off the punctures. Small local changes use short terminal connectors and leave the remainder off the pole. Cauchy's theorem on the lifted arcs gives compatible holomorphic germs, including joint neighborhoods. This proves (A) for the indicated \(K_j\) with the parameters moving. All continuation statements here use finite, piecewise smooth paths, which also suffice for the monodromy theorem on the open parameter domains.

##### Contours and the range of the estimates

For \(B^{[j]}=\partial_\zeta^j B(X,b,0)\), initially
\[
 B^{[j]}=-\frac1{2\pi i}\oint K_j(b,p)\,I_0(\sqrt{(b-p)X})\,dp,\qquad
 I_0(\sqrt v)=\sum_{n=0}^\infty\frac{v^n}{4^n(n!)^2}.                 \tag{E}
\]
Use a large positive circle. The sign follows since the residue of \(1/(b-p)\) is \(-1\). For any continued offset, the same formula on a sufficiently large contour follows by (D), keeping the entire offset path in the interior. These entire functions of \(X\) on the log cover are well defined by analytic continuation. In fact the contour can be taken arbitrarily close to the segment \([0,b]\), winding once about it. To see this, at the endpoint use the germ of \(K_j\) from large \(p\). This germ continues along all paths in the complement of that segment by (D), and is single valued there since an exterior circle generates the fundamental group and fixes the germ. Homotopic transport over the large outer circle returns the same germ there since the series at infinity is an ordinary power series, also after the offset continuation by (D). This proves the contour deformation. One may use \(p=b v\) with \(v\) on a fixed thin contour about \([0,1]\); compact uniformity follows by taking finitely many offset neighborhoods and compact contour arcs with their continued germs. The path arguments apply for any finite number of turns in the offset.

For any \(\tau>0\) we can take this contour so close to the segment that
\[
         |\Re(T\sqrt{b-p})|\le |\Re(T\sqrt b)|+\tau R
\]
throughout the parameter range in the statement. This follows by uniform continuity up to sign, including at \(p=b\). Differentiating the kernel \(l\) times in \(X\) costs at most
\[
                \frac{(|b-p|/4)^l}{l!}\,e^{|\Re(T\sqrt{b-p})|}.
\]
Indeed after removing the prefactor with its complex power, the series is the average of \(e^{T\sqrt{b-p}\,x}\) with probability density proportional to \((1-x^2)^{l-1/2}\) on \((-1,1)\), by integration of the even powers. Hence, on each such compact family,
\[
 |\partial_X^l B^{[j]}|
     \le C^{j+l+1}(j!)^{1+\eta}(l!)^{-1}
                    \exp\{|\Re(T\sqrt b)|+\tau R\} .                 \tag{F}
\]

Take \(N=\lceil R^D\rceil\) and define
\[
      \widetilde C=\sum_{j,l=0}^N
            \frac{\zeta^j}{j!\,l!\, X^l}\,\partial_X^l B^{[j+2l]} .
\]
With \(0<\eta<\delta/(4(D+1))\), (F) bounds the terms by the displayed exponential in (F) times
\[
   C^{1+j+l} (j!)^\eta(l!)^{2\eta} R^{-\delta j-2l}
       \le C^{1+j+l}R^{-\delta j/2-l} .                              \tag{G}
\]
This uses \((j+2l)!\le C^{j+l}j!(l!)^2\). It also holds for \(j,l\le N+3\) and on fixed enlargements with adjusted constants. Summing and taking \(\tau\) arbitrarily small gives (B) for \(\widetilde C\). On the original chart we have the full convergent expansion by (C), with the stronger initial tilt bounds from the original large contour and \(\eta=0\) in (F), allowing \(e^{C R}\) in place of its exponential. Thus either tail beyond the cut costs at most \(\exp(-c R^D\log R)\), since \(D>1\).

In the entire continued region \(4\partial_X\partial_b B^{[j]}=B^{[j]}\), by the series and \(\partial_b J_n=nJ_{n-1}\). Apply \(4X\partial_X\partial_b-X+X^{-1}\partial_\zeta^2\) to \(\widetilde C\). The differentiated \(B\) part cancels the \(-X\) term. Differentiating \(X^{-l}\) for \(l\ge1\) gives
\[
             -\frac{\zeta^j X^{-l}}{j!(l-1)!}
                            \partial_X^{l-1}B^{[j+2l]} ,
\]
canceled by the term coming from \(j+2,l-1\) in the last derivative. The only errors involve indices \(j\ge N-1\) or \(l\ge N\), counting one possible neighboring index outside the rectangle. By (G) they have the same claimed smallness. The equation here is (11) in Appendix I. More explicitly, for \(\widetilde C/t\) the physical Helmholtz residual equals \(1/(t^3)\) times this transformed residual: \(t^2(\Delta_Z+k^2)\) on a general field gives the operator \(2(T\partial_T+1+u\partial_u)\partial_b+\partial_u^2-T^2\) at fixed \(b,u\), and substituting \(\widetilde C/t\) yields the stated formula. Cauchy on slightly enlarged charts gives the differentiated versions as well. Indeed \(b,\zeta\) are rational in the spatial coordinates with denominator a power of \(Z_1-iZ_2=t^2\), and the square root variable \(t\) has an ordinary local determination. All chain rule losses and reciprocal margins are at most polynomial in \(R\).

##### Restoring the entire part with the sharp bound

Set
\[
  \widetilde S_{\epsilon,R}=\widetilde C/t+
                    \epsilon i\int \frac{\sin(k r_y)}{r_y}\,d\mu_\epsilon(y).
\]
The second term is entire in the spatial coordinates, solves Helmholtz and is unchanged by reversal of \(T\) at fixed \(b,\zeta\); the first term changes sign. This proves the claims about the markings and the errors.

It remains to check (B) for the entire term when \(u\) is large. With \(f_+=F,\ f_-=\bar F\) on the real sphere, it is a constant multiple of
\[
                   \int f_\epsilon(\theta)e^{\epsilon ik Z\cdot\theta}\,d\sigma(\theta).
\]
Indeed \(F(\theta)=-4\pi\int e^{-ik\theta\cdot y}\,d\mu_+(y)\) and the average of a plane over the sphere gives the sine kernel. The two-sign consequence proved in Appendix II is the following estimate on orthonormal harmonic coefficients, degree \(n\), rotation weight \(m\) about the third axis:
\[
               |f_{\epsilon,nm}|\le C_\gamma \gamma^n
                                n!/(n+|m|)!\quad(\gamma>0).           \tag{H}
\]
We also have \(|f_{\epsilon,nm}|\le C^{n+1}/n!\) by Taylor expansion against the compact source and orthogonality to all lower degrees.

Use \(r=t\sqrt b,\ \omega=Z/r,\ \omega^2=1,\ W=\omega_1-i\omega_2=t/\sqrt b\) and \(s=\omega_3=u/\sqrt b\). Thus \(|W|\asymp R,\ |s|\le C R^{1-\delta}\), and \(\omega_1+i\omega_2=(1-s^2)/W\). For any normalized harmonic of weight \(m\) its homogeneous extension at this argument obeys
\[
           |Y_{nm}(\omega)|\le C^{n+1} R^{|m|+(1-\delta)(n-|m|)} .
\]
Its coefficients in the three variables \(\omega_1\pm i\omega_2,\omega_3\) are at most exponential in \(n\) by the real sphere sup bound from the addition formula, polarization of the real homogeneous polynomial and the multinomial formula. In each monomial pair off opposite transverse factors to give \(1-s^2\). The \(|m|\) remaining transverse factors each cost \(O(R)\). This proves the bound also for negative weights.

The sphere integral on a degree \(n\) harmonic equals that same harmonic at \(\omega\) times a scalar. For real \(\omega\), rotational averaging about it gives the zonal harmonic of value \(Y_{nm}(\omega)\) there, so the scalar is the integral of \(e^{\epsilon ikr x}P_n(x)\) against \(2\pi\,dx\) on \([-1,1]\) for the Legendre polynomial \(P_n\) normalized at 1. The formula extends to the complex sphere by analyticity (or by the sphere moment formula on each exponential Taylor coefficient). Its modulus is at most \(4\pi e^{|\Re(T\sqrt b)|}\) since \(|P_n|\le1\) by the addition formula. For \(n>\beta R\) we also have the bound \(4\pi e^{C R}(C R)^n/n!\) by subtracting lower Taylor powers. The expansions converge absolutely at every fixed point by the physical coefficient bound and the harmonic estimate.

For \(n\le\alpha R\), use the physical coefficient bound and the first scalar bound. Apart from the desired exponential the sum costs at most \(\exp(C\alpha\log(C/\alpha)R+o(R))\) for small fixed \(\alpha\). For \(n>\beta R\) use both factorials, giving a tail bounded by a sum of \(e^{CR}(C'R/n)^{2n}\) including polynomial multiplicities by enlarging constants. It is exponentially small for sufficiently large fixed \(\beta\). On \(\alpha R\le n\le \beta R\), use the better of the physical bound and (H). Indeed (H) by itself need not absorb \(R^{(1-\delta)(n-|m|)}\). Use the physical bound if \((n-|m|)\log R\ge A n\), where \(A\) is fixed sufficiently large depending on \(\alpha,\delta\) and the compact set. Otherwise the remaining longitudinal factor is at most \(e^{A n}\) and \(n!R^{|m|}/(n+|m|)!\le\max(1,\alpha^{-1})^n\). Now choose \(\gamma\) sufficiently small in (H). This proves the middle bound with exponential room. Finally let \(\alpha\downarrow0\). We have (B) for the entire part, hence all stated estimates.

The proof uses no additional experimental illumination. The derivative growth bound (A) permits divergent series in tilt after continuation. Limited to a fixed nonshrinking tilt neighborhood, the estimates proved here do not yield a physical field across an occupied offset.

##### Appendix I. Line integral and continuation from one zero graph

The following proof is included in full. Labels here are local to this appendix, including its internal appendix. In the application above \(P=0\), and the graph is already given jointly. The statements allowing weaker pointwise hypotheses will not be needed.

##### A real line integral for the full radial continuation and its axial obstructions

###### Statement

Fix \(k>0\) and a prescribed real unit direction \(d\), and use orthonormal axes with third axis \(d\). The physical experiment on a nonempty bounded connected open sound-soft material with compact connected smooth embedded one-sided complete boundary and connected own exterior has total \(e^{ikd\cdot Z}+s\) with zero trace, satisfying Helmholtz in the entire own exterior. The outgoing field has convention \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\). No genus or joint-exterior restriction is made.

Fix either sign \(\epsilon=\pm1\). On the real exterior and then on specified complex determinations, write the total or its physical conjugate as
\[
     e^{\epsilon ik Z_3}-S,\qquad
     S=\int \frac{e^{\epsilon ik r_y}}{r_y}\,d\mu(y),
          \qquad r_y^2=(Z-y)^2 .
\]
Squares in complex space are bilinear. For the plus sign one may use the actual exterior normal derivative on the wall times area divided by \(4\pi\), normal from material into fluid, and for the minus sign its conjugate. This is Green's formula for the zero extension. One can equally use a compact smooth volume representation in the closed material by extending the correction smoothly inside, applying \(-\Delta-k^2\), and using radiation uniqueness. All the local integral arguments work for finite complex measures of compact support.

Use
\[
 a=Z_1-iZ_2=t^2,\quad Z_3=tu,\quad c=Z_1+iZ_2=b-u^2,\quad
 T=\epsilon ikt,\quad \zeta=u/T,\quad X=T^2,\qquad q=y_1+i y_2 .
\]
Set
\[
 G_y=b-q-2\epsilon ik y_3\zeta-k^2\bar q\zeta^2,\quad
 B_y=-k^2\bar q,\quad H_y=-k^2(|y|^2-b\bar q).
\]
Work initially near a pair \((b_*,\zeta_*)\) where \(G_y\) misses zero on the compact source and has a continuous choice of square root over that source. These are real line parameters in the sense that \(G_y=0\) in real \(y\) specifies a line. Indeed its linear part is a nonzero complex null covector, so its real and imaginary parts have equal nonzero lengths and are orthogonal. Use the determination \(r_y=t\sqrt{G_y+H_y/X}\) from that choice at large \(|t|\), including both \(t\) and \(-t\) at fixed \(\zeta,b\). Write
\[
 \mathcal L(b,\zeta)=
   \int\frac{\cosh\sqrt{-B_yG_y}}{\sqrt{G_y}}\,d\mu(y).                \tag{1}
\]
The numerator uses the entire series in \(-B_yG_y\). In a frame centered on a clear axial line the value at \(b=\zeta=0\) uses precisely the real cylindrical wave
\(\cos(k|q|)/\sqrt{-q}\) on the chosen determination. This is a pairing with the actual source in real space.

**Exact continuation.** Along any finite piecewise smooth path in \(b\) at fixed \(\zeta_*\), (1) continues as a holomorphic germ in both variables if and only if the full marked radial correction continues over that path. Radial continuation means compatible holomorphic determinations for all sufficiently large \(|T|\) in successive base neighborhoods, single valued in \(T\) on each exterior annulus, with compactwise bounds \(C e^{M |T|}\). It is enough for a continued correction to be holomorphic there, with the two markings related by \(T\mapsto-T\) as at the start. The growth bound then also holds. Constants and the lower cutoff may depend on the compact path. We give direct inverse formulas. The continued scalar keeps the part changing sign under reversal of the distance roots, which the entire sine wave alone does not retain.

**Restriction from a zero sheet.** Now use \(\zeta_*=0\), \(b\) in a disk missing the projection by \(q\) of the closed material, and the above physical setup. Suppose, on the chosen determination, for this one sign, a zero graph on a finite cover is given for all large complex \(t\) by
\[
          u=\gamma(t^{-1/h},b),\qquad h\in\mathbb N,\qquad
          g(b)=\gamma(0,b)\ne0,\qquad g(b)^2=b-P,                    \tag{2}
\]
with \(P\) constant. We need only a graph holomorphic through zero in the first variable for each fixed \(b\), allowing the germ and its radius to depend on \(b\). Then **every**
\[
                    \partial_\zeta^j\mathcal L(b,0),\qquad j\ge0,     \tag{3}
\]
continues along every finite piecewise smooth path from the disk in \(\mathbb C\setminus\{P\}\). The same conclusion holds for every fixed Laurent coefficient of the part \(t\int\cos(k r_y)/r_y\,d\mu(y)\) at infinity and each fixed tilt derivative of that coefficient. These are statements on paths, allowing monodromy. Thus a second singular offset even in one such germ prevents the indicated graph. This includes paths out of a bounded complementary component of the projection. The assertion concerns continuation of the initial germs, without identifying them with separately chosen roots at the other end.

There is a further alternative for the whole family. Write
\[
 S(T,b,u)=\sum_{m\in\mathbb Z} c_m(b,u) T^m,\qquad
 \mathcal F(\lambda,b,u)=\sum_{m\ge0}m!\,c_m(b,u)\lambda^{-m-1}.
\]
The first expansion here is at **fixed \(u\)**. For each initial \(b\), the latter transform continues with entire \(u\) along all \(\lambda\)-paths from large modulus avoiding \(0,\pm g(b)\), with local holomorphic parameter margins. If along all those paths the continued transform has locally uniform finite exponential type in \(u\), then the full marked radial correction continues at zero tilt with joint neighborhoods along every offset path avoiding \(P\). Thus any failure of such continuation requires loss of the finite exponential type somewhere, even though all the individual tests (3) continue. Finite type means a bound \(C e^{M|u|}\) locally on the continued charts, with no universal \(C,M\) required.

The last conclusion is conditional on the type bound. Neither convergence of the tilted Taylor series after arbitrary continuation nor the existence of (2) for a competing wall is assumed as a fact about the general problem. This does not resolve the original uniqueness question.

###### Proof

####### The change of radial variable

Write \(D=\partial_\zeta^2\), and in formulas using both \(T\) and \(\zeta\) remember \(u=T\zeta\). Introduce the even function of \(T\)
\[
 C(X,b,\zeta)=t\int\frac{\cos(k r_y)}{r_y}\,d\mu(y)
   =\frac{T}{2\epsilon ik}\big(S(T,b,T\zeta)-S(-T,b,-T\zeta)\big).
\]
The sum instead of the difference gives \(2i\epsilon\int\sin(k r_y)/r_y\,d\mu(y)\) before multiplying by the prefactor. This sum is entire in the physical coordinates and has bounds \(C_K e^{M_K|T|}\) on compact base sets at large \(|T|\), since \(r_y^2=t^2(G_y+H_y/X)\). Thus \(C\) suffices to restore the marked field.

For a complex variable \(Y\), form the entire function
\[
 f(Y,G)=\frac{\cosh\sqrt{YG}}{\sqrt G},\qquad
 B(Y,b,\zeta)=\int f(Y-B_y,G_y)\,d\mu(y)
             =\sum_{n\ge0} B_n(b,\zeta)Y^n .                         \tag{4}
\]
Here entire refers to \(Y\). In the initial charts \(B\) has compactwise bounds \(C_1 e^{C_2\sqrt{|Y|}}\). Directly from the series, \(4 f_{YG}=f\) and \(Y f_Y=G f_G+f/2\). In particular
\[
         B_0=\mathcal L,\quad
         J_n=4^n(n!)^2 B_n,\quad \partial_b J_n=nJ_{n-1}\quad(n\ge1).
                                                                        \tag{5}
\]
On compact base neighborhoods \(|J_n|\le C A^n\), by Cauchy with radius of order \(n^2\).

The following identity is an ordinary convergent expansion in differential operators on the tilt only:
\[
 C(X,b,\zeta)=\sum_{n\ge0}(X+D/X)^n B_n(b,\zeta).                       \tag{6}
\]
To prove it, work with one \(y\) and write \(G=G_y,\ \beta=B_y,\ H=H_y\). We have \(G_{\zeta\zeta}=2\beta\) and \(G_\zeta^2=4(\beta G+H)\). With an independent small parameter \(v\), set
\[
 M(X,v)=f\left(\frac{X-\beta}{1-\beta v},\,G+vH\right).
\]
Then \(M_v=D M_X\). Indeed with arguments \(Y,G'\) on the right, the latter expression is
\((\beta f/2+(\beta G+H)f_{G'})/(1-\beta v)\), which also follows on differentiating in \(v\) by the homogeneity of \(f\). The \(v\)-series at zero is therefore
\(\sum_{l\ge0} v^l D^l\partial_X^l f(X-\beta,G)/l!\).
At \(v=1/X\) this gives \(f(X,G+H/X)\), the integrand of \(C\) with the selected root. Expanding the initial value in \(X\) gives (6). The Taylor radius in \(v\) is bounded below uniformly for each compact base set with a root margin, independently of \(X\).

For clarity on absolute convergence, on a smaller tilt disk with fixed margin \(r\) the term with \(n=m+l\) and \(l\) occurrences of \(D/X\) is bounded by
\[
 C A_1^{m+l}\frac{|X|^{m-l}(2l)!r^{-2l}}{(m+l)!\,m!\,l!}
 \ \le\ C\frac{(A_1|X|)^m}{(m!)^2}
             \left(\frac{4A_1}{r^2|X|}\right)^l .
\]
This gives normal convergence, permits the integrations and rearrangements for large \(|X|\), and yields a bound \(C'e^{C''\sqrt{|X|}}\). It applies unchanged whenever the compactwise geometric bounds on \(J_n\) hold.

Write \(C_m=[X^m]C\), where the Laurent expansion is at fixed tilt. For \(m\ge0\) formula (6) gives
\[
 C_m=\sum_{l\ge0}\binom{m+2l}{l} D^l B_{m+2l},\qquad
 C_{-m}=D^m C_m\quad(m>0).                                           \tag{7}
\]
Its inverse is
\[
 B_n=\sum_{l\ge0}(-1)^l d_{nl} D^l C_{n+2l},\qquad
 d_{00}=1,\qquad d_{nl}=\frac{n+2l}{n+l}\binom{n+l}{l}\quad(n+l>0). \tag{8}
\]
For finite polynomials this follows by writing \(X^m+(D/X)^m\), \(m\ge1\), as a polynomial in \(Y=X+D/X\). Starting with \(2,Y\), the recurrence is \(P_{m+1}=Y P_m-D P_{m-1}\), giving coefficient \((-1)^l d_{m-2l,l}D^l\) of \(Y^{m-2l}\). The constant Laurent term is used just once. For the infinite sums substitute (7) in (8). At total derivative \(D^s\) only \(B_{n+2s}\) enters, with the sum of absolute combinatorial weights at most \(C^{n+s+1}\). Its contribution is bounded by a constant times \(C_3^{n+s+1}(2s)!/((n+2s)!)^2\) after a fixed tilt shrink. This justifies the same algebra. In particular
\[
                  \mathcal L=C_0+2\sum_{l\ge1}(-1)^lD^l C_{2l}.          \tag{9}
\]

####### Exact domains in the offset variable

If \(\mathcal L\) continues on a path with joint neighborhoods, the initial \(J_n\) continue by (5) and ordinary integration along the path. A common smaller tilt disk exists by compactness. More explicitly the generating function \(K\) near large \(|p|\) obeys
\[
 K(b,p,\zeta)=\sum_{n\ge0}\frac{J_n(b,\zeta)}{(b-p)^{n+1}},
       \qquad \partial_b K=\frac{\partial_b\mathcal L(b,\zeta)}{b-p}.   \tag{10}
\]
Differentiation here fixes \(p\). The integral of the right side continues \(K\) uniformly near infinity along any compact path where \(\mathcal L\) continues. The series at infinity in \((b-p)^{-1}\) still starts with order one. Its first coefficient is \(\mathcal L\), by (10) and the initial value. The other coefficients satisfy (5) and have compactwise geometric bounds by Cauchy, also on slightly extended path charts. This gives the assertions about \(J_n\), then (6) restores the required high radial branch.

Conversely with the radial growth bound the \(C_m\) for \(m\ge0\) are bounded by \(C A^m/(m!)^2\) on every compact base set by the large-circle Cauchy estimate. Equation (9) converges normally there after taking a tilt margin, so it continues \(\mathcal L\).

Here is also the growth justification if the marked radial branch initially continues only holomorphically. In the coordinates in the statement the Helmholtz equation for \(C\) reads
\[
              4X C_{Xb}=(X-X^{-1}D)C .                               \tag{11}
\]
For example \(S\) at fixed \(T,b,u\) satisfies
\(2(T\partial_T+1+u\partial_u)\partial_b S+S_{uu}-T^2 S=0\)
by the coordinate change from \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2\). Use \(u=T\zeta\) and multiply by \(T\), then take the even part. For a compact continued path there is a common tilt disk and a common high radial threshold by a finite chain of overlap charts. Take \(X_0\) sufficiently large positive above that threshold. Integrate (11) in \(X\) from \(X_0\) and in \(b\) from the starting point, using the two known traces. Use paths winding a bounded amount on the circle of radius \(X_0\), then moving out radially. With \(L\) their length and \(I=\int |dX|/|X|^2\), we have \(L\le C|X|\) and \(I\le C/X_0\). Use a fixed upper length \(D_0\) for the offset paths including small endpoint extensions. The sum of the two initial traces minus the corner has sup norm along these paths bounded by \(A e^{M\sqrt{|X|}}\) on a slightly smaller tilt disk, by the original radial estimate at the initial offset and compactness at \(X_0\).

The resulting iterated integral series has, relative to this bound, the following majorant for the terms with \(j\) ordinary and \(l\) differentiated integrations:
\[
   \frac{(D_0/4)^{j+l}}{(j+l)!}\frac{L^j I^l}{j!l!}
                           \frac{(2l)!}{r^{2l}},
\]
where \(r\) is a remaining tilt margin. This follows from the ordered integration simplices, summed over all orders of the two types, and Cauchy's estimate on the initial traces. The bound sums to \(O(e^{C\sqrt{|X|}})\) for \(X_0\) sufficiently large, since \((j+l)!\ge j!l!\). The remainders on each finite radial path tend to zero by the very same bounds applied to the continued unknown, which has finite sup on that compact set with the tilt margin. This proves the asserted estimate. It concerns \(C\), and the other part of the correction was already entire with the required bounds. The proof of the exact continuation assertion is complete.

####### Selecting a joint graph

Only the pointwise version of (2) is needed. We allow a different choice of germ at each \(b\), with the fixed positive integer \(h\) and the fixed \(P\) in (2). We do not differentiate pointwise choices. First we prove that **every** relatively compact open subdisk contains a smaller open disk carrying some jointly holomorphic graph with the same square condition. Later we transfer continuation to the entire starting disk.

Put \(w=t^{-1/h}\) and denote the signed total by \(Q(w,b,u)\). On the closure of a still smaller disk of offsets and every fixed bounded \(u\)-disk this is holomorphic with a margin for \(0<|w|<\rho\), by the leading-root formula. Fix a bound \(M\) larger than all \(|b-P|^{1/2}+1\) there and take this domain with \(|u|\le M+1\). If \(Q\) is identically zero there we can simply choose a local square root of \(b-P\) as joint graph. Otherwise it stays nonidentically zero on open subdomains by the identity theorem.

Cover the closed offset disk by the countably many sets of \(b\) admitting a holomorphic graph on \(|w|<s\), bounded by \(M\), satisfying the zero equation off zero and the prescribed square at zero, for \(s\) decreasing to zero below \(\rho\). These sets are closed by Montel's theorem and passage to the limit. Baire's theorem gives an interior offset disk \(B_0\) for a common \(s\). At some \(0<|w_0|<s/6\) and \(b_0\in B_0\) the function \(Q(w_0,b_0,\cdot)\) is not identically zero. Choose a circle in \(u\) of radius between \(M\) and \(M+1\) missing its zeros. The enclosed roots, with multiplicities, form the roots of a monic polynomial holomorphic in \((w,b)\) locally, by contour integration of the power sums using \(Q_u/Q\) and Newton's identities. Perturb \((w_0,b_0)\) within this neighborhood to a point of maximal number of distinct enclosed roots, still obeying the strict inequalities. On shrinking to a product disk, these distinct roots are finitely many holomorphic functions. Indeed each separate small root circle keeps its multiplicity and cannot split by maximality, so its enclosed root is the power sum of degree one divided by the multiplicity. Use \(w_0,b_0\) henceforth for the perturbed point.

Each admissible graph near \(w_0\) is one of these functions. On a closed smaller \(b\)-disk the set admitting a graph coinciding with a particular function there as a \(w\)-germ is closed, again by normal families and the identity theorem on the common small \(w\)-disk. Some one function works throughout a nonempty open disk of \(b\)'s. Its Taylor coefficients in \(w-w_0\) are holomorphic in \(b\), and bounded by \(M(2/s)^j\) at degree \(j\), by the individual bounded extensions on \(|w|<s\). Their normally convergent series on \(|w-w_0|<s/2\) gives the required joint extension through zero. It has the required square at zero since each individual extension is unique for that germ.

On each selected joint graph the appendix proves the stated continuation of \(\mathcal F\). To see why this suffices at an arbitrary starting offset \(b_*\), take its prescribed path at \(p=b_*-\lambda^2\), starting sufficiently far out, avoiding \(P,b_*\). Choose a small disk about \(b_*\) with closure in the starting region and disjoint from the compact \(p\)-path. The initial transform is available over the whole disk at the initial \(p\) with the chosen square root. Choose a joint-graph subdisk inside it by the preceding argument. At one offset there, the same \(p\)-path lifts via \(\lambda=\sqrt{b-p}\) to a path avoiding zero and both roots of \(b-P\). Thus the transform continues there with entire transverse dependence. The second continuation fact for (5) of the appendix transfers that continuation back to \(b_*\) with a margin, since the equation and its initial data do not involve the chosen graph. This proves the required assertion for all initial offsets. In particular none of the derivatives of the graph used in the appendix are applied to arbitrary pointwise selections.

####### The transform information supplied by a graph

Assume (2). For each initial \(b\), the germ \(\mathcal F\) at large \(\lambda\) continues with entire \(u\) along every finite piecewise smooth path avoiding \(0,\pm g(b)\), including an open margin in \(b\) and near the path. The proof of this input is included in the appendix. It is the part of the earlier axial graph argument that uses one actual sign and does not pass to the entire sine wave.

We will recover the individual tilt derivatives in (10) directly from that transform. This step keeps the selected determination even on a trapped chart. Write \(z=(b-p)^{-1}=\lambda^{-2}\) and
\[
 A_j(z,u)=\sum_{m\ge1}(2m-1)!\,c_{2m-1-j}(b,u) z^m .
\]
For fixed \(j\), this germ continues from small \(z\) along paths avoiding \(0,1/(b-P)\), with entire \(u\). Indeed use the even part in \(\lambda\) of \((-\partial_\lambda)^j\mathcal F\) and add the missing finite polynomial from \(2m-1-j<0\). The coefficients of negative index are entire in \(u\) by the original large-circle formula. The starting \(z\)-disk can be chosen independent of every fixed bound on \(u\), by the exponential estimate at fixed \(u\) in the appendix. Both lifts in \(\lambda\) continue on the indicated paths.

At \(\zeta=0\), by coefficient extraction on a sufficiently large common circle,
\[
        \partial_\zeta^j C_m(b,0)=(\epsilon ik)^{-1}
                              \partial_u^j c_{2m-1-j}(b,0).         \tag{12}
\]
Denote by \(A_{jl}\) the function obtained by removing the terms of degrees at most \(l\) of \(A_j\) and dividing by \(z^l\). On positive degree series introduce the multiplier
\[
      M_l z^n =\frac{n!}{\Gamma(n+l+1/2)}z^n .
\]
In particular \(M_0=(z\partial_z+1/2)M_1\). The inverse (8) and (12) give the following identity of germs:
\[
\begin{split}
 \partial_\zeta^j K(b,p,0)
   ={}& z\,\partial_\zeta^j\mathcal L(b,0)\\
      &+\frac{2\sqrt{\pi}\,z}{\epsilon ik}
        \sum_{l\ge0}\frac{(-1)^l}{4^l l!}(z\partial_z+2l)
                 M_l\!\left[\partial_u^{2l+j} A_{jl}(z,0)\right].   \tag{13}
\end{split}
\]
Indeed for \(n\ge1\) the coefficient multiplying \(\partial_u^{2l+j}c_{2n+2l-1-j}\) apart from the common sign and scale uses
\[
 \frac{4^n(n!)^2 d_{nl}}{(2n+2l-1)!}
          =\frac{2\sqrt\pi(n+2l)n!}{4^l l!\,\Gamma(n+l+1/2)} .
\]
Here and below an evaluation at zero after a derivative in an argument means to take that derivative first.

For \(l\ge1\) the beta integral gives
\[
 M_l H(z)=\frac{1}{\Gamma(l-1/2)}
      \int_0^z (1-w/z)^{l-3/2} H(w)\,\frac{dw}{z}.                   \tag{14}
\]
On compact continuation paths starting at a nonzero small \(z\) and avoiding the two points indicated above, this integral continues by moving the integration arc along with its endpoint. We give details to account for paths with self-intersections. Start with a short straight segment from zero. Transport its terminal point along the path by a smooth spatial vector field equal to the path velocity in a small disk about that point and zero away from a slightly larger disk disjoint from the forbidden points. Integrate piece by piece in path time. The finite length and positive minimum distances give bounded spatial derivatives integrated in time. The resulting maps and their inverses are uniformly Lipschitz, and their images of the segment are simple arcs fixing the start. Local variations of the endpoint use a fixed initial subarc with a terminal straight connector inside a small disk free of earlier pieces. Branches of the power and determinations of the germs are transported from the starting segment. These formulas are holomorphic locally by the integral on the fixed part and a linear parameter on the terminal segment, and agree on overlaps by deformation, since the endpoint exponent is greater than \(-1\). They implement continuation also for repeated traversals. The arcs have bounded lengths, and distance to the terminal point controls the singular integrable factor of order at worst \(-1/2\) by the inverse Lipschitz bound. The compact families involved lie in finitely many local continuation charts of the input germs. To see this for the variable arcs, lift the paths from the initial point along each arc, subdividing any single arc into finitely many overlapping disks of its continuation. The same disks work on nearby arcs by continuity, giving the finite covering in the path parameter. The initial segment near zero stays fixed.

For every fixed \(R>0\) on this family, with small endpoint margins,
\[
           \sup_{|u|\le R}|A_{jl}(w,u)|\le C_{j,R} A^{l+1},          \tag{15}
\]
where \(A\) is independent of \(R\) and \(l\). Use Cauchy's estimate in a fixed small starting disk for the divided Taylor tail near zero. Elsewhere divide the continued function minus its initial polynomial by \(w^l\), using a uniform lower bound for \(|w|\) there. The radius used for the initial Taylor coefficients is independent of \(R\). Equation (14) costs at most \(C^{l+1}/\Gamma(l-1/2)\) times the bound on the arcs, and the extra \(z\)-derivatives are harmless by Cauchy on slightly larger terminal charts. The \(l=0\) case follows from \(M_1\). Thus for \(l\ge1\) the absolute bounds in (13), up to a constant depending on \(j,R\), are
\[
          \frac{C^{l+1}(1+l)(2l+j)!}{4^l l!\,\Gamma(l-1/2)\,R^{2l+j}}.
\]
For each fixed \(j\) they sum on taking \(R\) large, by the factorial ratio or the ratio test. This proves normal convergence, both initially and along every such continued path. In particular the left side of (13) continues in \(p\) away from \(b,P\), with entire path histories allowed. We used \(\mathcal L\) here only at the initial \(b\).

####### Extracting the actual offset obstruction

Choose two distinct nearby points \(b_0,b_1\) in the original disk. Put \(L_j(b)=\partial_\zeta^j\mathcal L(b,0)\) initially there. By (10), for large \(p\)
\[
 \partial_\zeta^j K(b_1,p,0)-\partial_\zeta^j K(b_0,p,0)
                =\int_{b_0}^{b_1}\frac{L_j'(v)}{v-p}\,dv .             \tag{16}
\]
Take a path from infinity to a small punctured neighborhood of \(b_0\) avoiding \(P\) and the straight segment of integration. On winding once positively about \(b_0\) in this neighborhood the first term on the left has no change by (13) since \(b_0\ne b_1,P\). On the right the change is \(-2\pi i L_j'(p)\), as follows by subtracting \(L_j'(p)\) in the numerator and integrating the constant part. Therefore the change of the **second** \(K\) germ without its preceding minus sign is \(2\pi i L_j'(p)\). Both the before and after germs of this term continue along every path avoiding \(b_0,P\). No assumption of a finite singular part or a single-valued continuation at \(P\) is needed.

For a given piecewise smooth offset path avoiding \(P\), choose \(b_0\) in the original disk off that path, possible by its zero area. Start the jump identity near \(b_0\), then join to the start of the path inside the original disk avoiding \(b_0\). The difference therefore continues \(L_j'\) along the whole path in question. Integrating with its original constant gives (3). Formula (10) or (5) with each fixed tilt derivative now continues all the \(J_n\) with bounds \(C_j A^n\), with \(A\) independent of \(j\) on each compact path by using one fixed large \(p\)-circle in (10).

####### Uniform bounds for summing the Laurent coefficients

We give the dependence on \(j\) explicitly, because unsummed derivative continuation need not mean joint holomorphy. On every compact chart chain used in (13), for any \(\eta>0\) there are constants such that
\[
    |\partial_\zeta^j K(b,p,0)|\le C_\eta\,\eta^j(j!)^2.                \tag{17}
\]
If the entire dependence of the continued \(\mathcal F\) has locally uniform finite exponential type, the right side can be replaced by \(C^{j+1}j!\).

To see this split \(A_j\) into the part from differentiation of \(\mathcal F\) and the finite polynomial from negative \(c\) indices. For the first part the constant \(C_{j,R}\) in (15) can be taken to be \(C_R C^{j+1}j!\) by Cauchy in \(\lambda\) on the compact continuation charts, including a fixed initial circle. Indeed all radii in \(\lambda\) are independent of \(R\) because of joint entire dependence on \(u\) there. Derivation in \(u\) costs at most \((2l+j)! R^{-2l-j}\). Use \((2l+j)!\le 2^{2l+j}(2l)!\,j!\) and take \(R\) arbitrarily large in the summation following (15). This gives (17). In the finite-type case we can instead take \(C_R=C e^{CR}\), and the \(u\)-derivative cost including this factor is at most \(C_1^{2l+j+1}\) by taking radius \(1+2l+j\). This gives the stronger estimate.

For the polynomial, only \(l<m\) and \(2m\le j\) occur. For these terms the initial integral and Cauchy on \(|T|=K_0 j,\ |u|\le j\), where \(K_0\) is a sufficiently large fixed constant, give
\[
 (2m-1)!\,|\partial_u^{2l+j} c_{2m-1-j}(b,0)|
 \le C^{j+1} (2m-1)!(2l+j)!\,j^{1-2m-2l}
 \le C_1^{j+1} j! .
\]
Indeed \(u/T\) stays in the initial small tilt disk, and the field bound there is \(e^{O(j)}\). For the last inequality bound \((2m-1)!\le j^{2m-1}\) and \((2l+j)!/j!\le(2j)^{2l}\). The finitely many powers and multiplicities on any compact \(z\)-set cost at most a further exponential in \(j\). The same estimates for (14) and (13) now give the stronger bound for this part even without the type assumption. The initial \(z L_j(b)\) already obeys the stronger bound.

Taking the jump and integrating in (16) retains these estimates for \(L_j\) along the offset path. In making these estimates all the paths, lifts and small chart margins can be chosen independently of \(j\). This follows directly from (13) on the fixed paths of the two germs, using arbitrarily large \(R\) on those same charts. The same bounds then hold for the continuing \(\partial_\zeta^j J_n(b,0)\) with an additional factor \(C_2^{n+1}\), by (10) and the initial Cauchy bounds for \(K\) near infinity. Thus for each fixed \(j,m\), \(m\ge0\), (7) continues \(\partial_\zeta^j C_m(b,0)\) by a normally convergent series: the \(l\)-th bound uses \(\eta^{2l+j}((2l+j)!)^2/((m+2l)!)^2\) times at most a geometric factor in \(l\) independent of \(\eta\), and \(\eta\) can be sufficiently small. Negative indices follow from the second identity in (7).

Finally the stronger bound \(C^{j+1}j!\), when available, gives joint holomorphic continuation of (1) on a tilt disk by its Taylor series along the offset path. The exact continuation result above applies. This proves the claims subject only to the following included transform argument.

###### Appendix. Continuation of the fixed-height transform from a graph

This part reproduces the needed local argument from the earlier work on one measured axis (R2324), with the projected center left at \(P\). Numbering and symbols in the appendix are local. Its \(F\) is \(\mathcal F\) above, not the measured pattern. Its \(p=b-\lambda^2\) is an offset, and the incident function on the graph is exactly \(\exp(T\gamma)\) in its rescaled variable. The determination used in this appendix has \(r_y^2/t^2=b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2\), in agreement with the main proof. The formula for \(G\) in the graph notation of the earlier proof means the original graph function in (2), unrelated to \(G_y\). The appendix is entirely about one sign.

Throughout this appendix work on one selected graph holomorphic jointly in the cover parameter and offset on a product neighborhood through zero, as proved in the main text. We denote this choice by \(G\) before rescaling.

####### Transformation of the equation

For either sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
\[
                     |S|\le C_R e^{M|T|}\quad (|u|\le R)
\]
there with the **same** \(M\) for all finite \(R\) since the leading root does not depend on \(u\). All expansions below are at complex infinity in a full annulus. Write
\[
 S=\sum_{n\in\mathbb Z} c_n(b,u)T^n,\qquad
 F(\lambda,b,u)=\sum_{n\ge0} n!\,c_n(b,u)\lambda^{-n-1}.
\]
The coefficients are entire in \(u\) by the contour formula using successively larger circles, and \(F\) is holomorphic for \(|\lambda|>M+1\), entire in \(u\) there. Indeed choose radii \(n/M\) at large \(n\) with \(M>0\), and use Stirling's bound. Negative coefficients satisfy \(|c_{-n}|\le C_R A_R^n\) on compact sets by one fixed circle.

The equation \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2=0\), applied to the potential, gives
\[
             2(T\partial_T+1+u\partial_u)\partial_b S
                    +\partial_u^2 S-T^2 S=0 .
\]
For example \(2t^2\partial_a=t\partial_t-u\partial_u-2u^2\partial_b\) at fixed \(c,Z_3\) and \(t\partial_{Z_3}=\partial_u+2u\partial_b\) at fixed \(a,c\). On transforming this equation the operator on \(F\) is
\[
           -2\lambda\partial_\lambda\partial_b
            +2u\partial_u\partial_b+\partial_u^2-\partial_\lambda^2 .
\]
Its right side is \(c_{-1}/\lambda^2+c_{-2}/\lambda\), since these two terms also enter the nonnegative powers of \(T^2 S\). Set
\[
       p=b-\lambda^2,\qquad r=u/\lambda,\qquad
       H(p,b,r)=\lambda F(\lambda,b,u),\quad E=r\partial_r .
\]
All continuations use the continuously chosen \(\lambda\ne0\). Direct differentiation gives
\[
 4(b-p)H_{pb}+(2+4E)H_b+
        \frac{\partial_r^2-(E+1)(E+2)}{b-p}H=J,                        \tag{5}
\]
with \(J=\lambda(c_{-1}/\lambda^2+c_{-2}/\lambda)\) evaluated at \(u=\lambda r\). For example before multiplication by \(\lambda\), in \((\lambda,p,r)\) coordinates the operator is \((2\lambda\partial_\lambda+2)\partial_p-(\partial_\lambda-r\partial_r/\lambda)^2+\lambda^{-2}\partial_r^2\). In particular (5) has only the mixed second derivative in the two variables \(p,b\), and has polynomial coefficients of degree at most the order of differentiation in \(r\).


####### A calculus on finite covers

For any Laurent germ \(L\) with the same type of bounds as \(S\) write \(L_m^*=\mathcal B[T^{-m}L]\), \(m\ge0\), where \(\mathcal B\) is the nonnegative coefficient transform above. With \(\ell_n=[T^n]L\), we have
\[
    \partial_\lambda L_m^*=-L_{m-1}^*+\ell_{m-1}/\lambda\quad (m\ge1).
\]
The last term accounts for the deleted constant coefficient. From a sufficiently large starting value of \(\lambda\), all \(L_m^*\) continue along every finite piecewise smooth continuation path for \(L_0^*\) off zero. On compact charts along the path with the corresponding parameter neighborhoods they satisfy
\[
                            |L_m^*|\le C A^m/m!.
\]
Indeed at the start use \(|\ell_j|\le C D^j/j!\) for \(j\ge0\), \(|\lambda|>D\), and \(n!/(n+m)!\le1/m!\) in the series. On the path, integrate the recurrence and sum using the binomial theorem, since \(j\) ordered integrations cost at most length to the power \(j\) divided by \(j!\). This also applies to the residues since \(|\ell_{l-1}|\le C D^{l-1}/(l-1)!\) and their contributions use \(m-l+1\) integrations for \(1\le l\le m\). In particular, restarting at \(\lambda_0\) anywhere on the path, the only part depending on the new values of \(L_0^*\) for \(m\ge1\) is
\[
       \frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                          (\lambda-\mu)^{m-1} L_0^*(\mu)\,d\mu.       \tag{6}
\]
Here \(b,u\) are fixed and the starting point can depend holomorphically on \(b\). The known terms use only residues and earlier initial values multiplied by the corresponding divided powers. These estimates are locally uniform, also for any fixed finite number of derivatives on smaller charts.

Split any germ on the \(h\)-fold cover into
\[
                       \sum_{j=0}^{h-1} T^{-j/h} L_j(T)
\]
with integer Laurent germs \(L_j\), using the finite root-of-unity projection. For \(S\) only component zero is needed. Set
\[
 \eta(T,b)=\gamma(T^{-1/h},b)-g(b),\quad
 W(T,b,u)=S(T,b,u+\eta(T,b)).
\]
Both \(W\) and its components have the required bounds on every fixed \(u\)-disk, with a possible fixed increase of \(M\). Write \(F^j=\mathcal B[W_j]\). A continuation of \(F\) gives one of all \(F^j\), and conversely a continuation of the full vector gives one of \(F\), locally along paths off \(\lambda=0\) on common parameter neighborhoods. Indeed expand the shift in divided \(u\)-derivatives. In a given component each term uses
\[
                \frac{a(b)}{l!}\partial_u^l L_m^* ,
    \qquad l\le hm+h-1,\qquad |a|\le C^{m+1},
\]
because \(\eta\) starts at degree one in \(T^{-1/h}\), its powers have geometric coefficient bounds, and the input index lies in \(0,\ldots,h-1\). The transformation can be done termwise first at large \(\lambda\) by expanding at large \(T\) on circles and using the factorial estimates just proved for the resulting series. On continuation use the same factorial estimates, with Cauchy's bound for the divided derivatives on a **fixed** smaller \(u\)-disk. The inverse is given by replacing \(\eta\) with \(-\eta\) and retaining component zero. These assertions use ordinary analytic identity along the paths. They do not estimate a variable number of derivatives as a bounded operator on a disk without shrinking it. When a path and its small base neighborhoods have all \(u\)-values available, the statements hold on every compact \(u\)-set. For local continuation the inverse construction is needed only with the paths at fixed \(b,u\) for (6), including a small open margin around them.

####### Singularity of the known trace

The value of \(W\) at \(u=g(b)\) is exactly
\[
                   e^{Tg(b)}\,e^{T\eta(T,b)}.                                      \tag{7}
\]
The components of the second factor have subexponential growth, since \(T\eta=O(|T|^{1-1/h})\) (bounded when \(h=1\)). Write one component as \(L^++L^-\) in nonnegative and negative powers of \(T\). The nonnegative part is entire of exponential type zero by Laurent splitting at a large circle. Thus
\[
          \mathcal B[e^{Tg}L^+](\lambda)
                   =(\mathcal B L^+)(\lambda-g).
\]
This follows directly from the binomial series at infinity. The right side is holomorphic off \(g\) and cannot be holomorphic through \(g\) unless \(L^+\) is identically zero. The transform of \(e^{Tg} L^-\) is a sum with geometrically bounded coefficients of the primitives (6) and known terms for \(L=e^{Tg}\), \(m\ge1\), \(L_0^*=1/(\lambda-g)\). It continues along every path off \(0,g\). When \(g\ne0\) it grows at most logarithmically on a full slit neighborhood of \(g\) on any such branch. In fact use paths ending by one radial approach and a bounded angular turn there. The integral of \(1/|\mu-g|\) along these paths is \(O(1+|\log|\lambda-g||)\); bounded lengths give summability by the factorial kernels, and the initial and residue terms are regular there. These assertions hold with locally holomorphic dependence on \(b\) along paths avoiding the two exceptional values.

####### Continuing all transverse values

We give two continuation facts for (5) to make the size of the domains in the proof precise.

First, whenever we have continued \(H\) locally along a path with a connected open set of \(r\)-values in successive overlapping charts, we still have an entire function of \(r\) on each resulting base neighborhood, shrinking it if needed. Here we start with an entire function of \(r\) on a nonempty open base. To see this on a new polydisk take the Taylor coefficients in \(r\) at a fixed point of the \(r\)-disk. On compact base subsets their moduli are bounded by \(C^{n+1}\), and on an initial smaller base ball the \(n\)-th roots tend uniformly to zero by Cauchy on arbitrarily large circles. This property propagates through overlapping base balls by the three-circles inequality on complex rays from a center, then taking the supremum. The series thus gives a joint entire extension in the \(r\)-variable. Identity on overlaps and (5) persist. This argument is for continuations in charts, with possible monodromy along paths retained.

Second, suppose \(p\) moves along a finite piecewise smooth path disjoint from the closure of a small disk \(B\) in the \(b\)-plane, the initial datum along \(p=p_i\) is known throughout this disk, and continuation has taken place along a prefix of the path at one \(b=b_0\in B\) with entire dependence in \(r\). Then it is available on that prefix throughout \(B\), with the same dependence. To prove this it suffices to work over compact subpaths with analytic neighborhoods and smaller concentric disks containing \(b_0\). Solve (5) by integrating in \(p\) from \(p_i\) and in \(b\) from \(b_0\), prescribing the two known traces, which agree at their intersection. Use a thin chain of parameter neighborhoods with the chosen path history if the path self-intersects. After division by \(4(b-p)\), the term involving \(H_b\) is integrated by parts in \(b\), leaving a single integral in \(p\) with an operator of degree at most one in \(E\) evaluated at the current \(b\), known terms from \(b_0\), and double integrals having \(r\)-order at most two. There is no unknown \(b\)- or \(p\)-derivative left.

Here are convergence details. Use coefficient norm \(\sum |a_j|R^j\) in \(r\) at any fixed \(R\ge1\). Each integral operator preserves the space of polynomials of degree at most \(n\). On these polynomials the respective norm bounds on the integrands are \(C(n+1)\) and \(C(n+1)^2\). For \(l\) single and \(m\) double integrations, the nested simplices contribute at most
\[
                 \frac{L^{l+m} D_B^m}{(l+m)!\,m!},
\]
where \(L\) bounds lengths along the path including small neighborhoods and \(D_B\) bounds the straight segments from \(b_0\). There are at most \(2^{l+m}\) orders. The sum of these estimates with the operator bounds is at most \(C'\exp(C'(n+1))\), using \((l+m)!\ge l!\,m!\). Expand the known data including integrated \(J\) and traces by monomials. Their coefficient norms decrease faster than each geometric rate on compact base sets. Thus the iterations converge normally with all finite \(R\), giving the asserted solution by holomorphic integration. This solution agrees with the old germs by uniqueness near the initial corner: the equation and the two traces prescribe the Taylor coefficients recursively in total \(p,b\) order, as functions of \(r\). Equality continues along the prefix. In particular the radius in \(b\) does not have to shrink when the available prefix increases toward a possible obstruction.

####### Continuing in the \(p\)-direction from the trace

Fix any \(b_0\) in the offset disk and write \(g_0=g(b_0)\). Take any finite piecewise smooth path of \(\lambda\) from a sufficiently large point, with
\[
                          \lambda\notin\{0,g_0,-g_0\}.               \tag{8}
\]
In particular \(2\lambda^2g'(b_0)-g_0=(\lambda^2-b_0+P)/g_0\ne0\) on the whole path. Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
\[
             r=\frac{g(b)}{\sqrt{b-p}},\qquad b=B_*(p,r)
\]
locally near the path over \(b_0\). The inverse exists by the nonvanishing just imposed.

We show that \(H\) continues along the whole path, including its endpoint. Suppose the first obstruction is at such a point, where the vector of transformed traces continues locally at \(b_0\) by the path. On every compact prefix up to there, that vector is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The shift calculus then also supplies all \(F^j\) with their primitives up to this restart point, locally uniformly on every compact \(u\)-set. The domains of all these known data can be kept fixed even if their norms grow.

####### Local crossing with the shifted equation

Write \(D_T=T\partial_T\). Instead of applying a possibly high order trace operator to the unknown in a shrinking neighborhood, use the shifted equation itself. It reads
\[
 2(D_T+1+u\partial_u+B_1\partial_u)
                      (\partial_b-\eta_b\partial_u)W
        +\partial_u^2W-T^2W=0,\qquad B_1=\eta-D_T\eta .                \tag{9}
\]
Relative to the original operator, the new terms are
\[
 2 B_1 W_{ub}-2\eta_b D_T W_u
      -2(D_T\eta_b+\eta_b)W_u-2\eta_b(u+B_1)W_{uu}.
\]
Their coefficients start in strictly positive degree in \(T^{-1/h}\) and are holomorphic there with geometric bounds. In the component equations for \(W_j\) the original operator contributes also \(-2(j/h)\partial_b W_j\) from \(D_T\). This is only first order.

Use the transforms \(F^j\) and \(H^j=\lambda F^j\), with \(p,b,r\) as before. In a new term of positive degree \(l\), input component \(i\) gives output \(j\) with \(i+l=hm+j\). Use the \(m\)-th primitive of \(F^i\) including residues, as in (6). The transformations of the derivatives \(\partial_b,\partial_u\) at fixed \(\lambda\) are by differentiation, and that of \(T^{-m}D_T W_i\) is \((-\lambda\partial_\lambda-1+m)(W_i)_m^*\). A factor \(T^{-i/h}\) differentiated in \(D_T W_u\) gives an additional scalar \(-i/h\) in this formula, with \(i\) here the integer index. Consequently:

* For \(m=0\) all additional second derivatives outside the original operator involve **strictly lower** input index \(i<j\). They use at most one \(p\)-derivative since the pairs are \(\partial_u\partial_b,\partial_u\partial_\lambda,\partial_u^2\).
* For \(m\ge1\) the corresponding terms are operators of order at most two on (6) plus known terms. In coordinates \(p,b,r\) they involve at most one \(p\)-derivative. All coefficients on fixed local charts are bounded by \(C^{m+1}\), absorbing the factor \(m\), and there are boundedly many terms per \(m\) for fixed \(h\).

The original principal part is (5) componentwise, including known Laurent residues computed from each \(W_j\). All the transformation identities hold at large \(\lambda\) and then on the available prefix by the factorial bound and analytic identity.

To cross the putative obstruction, use
\[
 x=p-p_0,\quad z=b-B_*(p,r),\quad y=r-r_0,\qquad
 r_0=g_0/\sqrt{b_0-p_0}.
\]
Write \(h_j(x,z,y)=H^j(p,b,r)\), reserving \(h\) without an index for the ramification degree. We have \(\partial_b=\partial_z\) at fixed \(p,r\), \(\partial_p=\partial_x-(\partial_pB_*)\partial_z\) at fixed \(b,r\), and the old \(\partial_r\) uses only \(\partial_z,\partial_y\). After division by \(4(b-p)\), the left side to solve for is \(\partial_x\partial_z h_j\). Its right side has the following terms:

1. known functions, and order at most two operators in \(z,y\) on \(h_j\), together with possible first derivatives in \(x\) from the component shift \(-2(j/h)\partial_b\) in the old \(\lambda,b,u\) variables;
2. order at most two operators with at most one \(x\)-derivative on lower indices;
3. the preceding \(m\ge1\) terms with (6), again with at most one \(x\)-derivative.

The data on \(x=0\) are known by the restart, and those on \(z=0\) are exactly \(\lambda\) times the transformed traces of the exponential, since \(u=g(b)\) there. They agree at the corner. Integrate this equation on straight segments in \(x,z\) from zero, adding the two data and subtracting their corner.

For details of convergence, use
\[
        \delta=\rho-N|x|-|z|-|y|,\qquad
        \|f\|=\sup_{\delta>0}\delta|f(x,z,y)|
\]
on the holomorphic functions of finite norm, a Banach space. Take small fixed \(\rho\le1\) with a margin in all known charts, then large \(N\). Cauchy's estimates give \(C\|f\|\delta^{-3}\) for up to two \(z,y\) derivatives, \(CN\|f\|\delta^{-2}\) for one \(x\)-derivative alone and \(CN\|f\|\delta^{-3}\) for one \(x\)-derivative with one \(z,y\) derivative. Double integration of a bound \(\delta^{-3}\) costs at most \(1/(2N\delta)\), since the margin at earlier points increases by \(N\) times the remaining \(x\)-length plus the remaining \(z\)-length. Since \(\delta^{-2}\le\rho\delta^{-3}\), the terms of type 1 on the unknown have norm at most \(C/N+C\rho\), and type 2 has norm bounded independently of \(N\). The constants do not increase on shrinking \(\rho\) in a fixed larger coefficient chart.

For type 3 consider the unknown primitive (6) itself as a function on the diamond. At fixed \(b,u\) integrate over \(p'=p_0+\theta x\), \(0\le\theta\le1\), using \(\mu=\sqrt{b-p'}\). Then \(r'=u/\mu,\ z'=b-B_*(p',r')\) satisfy
\[
       |z'-z|+|r'-r|\le C l,\qquad
       |\lambda-\mu|\le C l,\quad |d\mu|\le C |x|\,d\theta,\qquad
       l=(1-\theta)|x| .
\]
Thus the earlier margin is at least \(\delta+(N-C)l\). The primitive, including the factor \(1/\mu\) for \(F^i\), has norm at most
\[
                  C^{m+1}(\rho/N)^m\|h_i\|/m!.
\]
It is holomorphic there by path integration. Cauchy's bounds applied **to this primitive** and the same double integration therefore make the sum of all type 3 operator norms \(O(\rho/N)\). The known parts and their derivatives converge normally on the chart with margin by the estimates for the history in (6).

Use the vector norm \(\max_j \sigma^j\|h_j\|\), with fixed \(0<\sigma<1\) small so that all type 2 terms together have norm below \(1/4\) by strict triangularity. Then shrink \(\rho\) and increase \(N\) so types 1 and 3 together have norm below \(1/2\), allowing the fixed factor \(\sigma^{1-h}\) for the latter. The integral equation is a contraction with known part of finite norm. The solution agrees with the old germs on a smaller diamond by the same uniqueness there. All chosen domain sizes depend on coefficient bounds and available domains, independently of the sizes of the known data.

On a smaller diamond the inverse shift now continues \(F\): for nearby endpoints keep \(b,u\) fixed along the last portion of (6), with the preceding margin estimate and then a fixed small \(u\)-disk for Cauchy bounds on compact subdiamonds. Earlier paths have entire \(u\) available. Thus the factorial estimates in the shift calculus apply. The equation for \(H\) in (5) is preserved by identity. Its continuation has all \(r\)-values by the first continuation fact, and the full disk \(B\) by the second. Taking \(p_0\) close enough before the putative obstruction crosses it, since \(r=g_0/\sqrt{b_0-p}\) varies continuously and the sizes of the diamonds are uniform. This contradiction proves continuation along the entire path.

##### Appendix II. Angular coefficients for the entire term

Here \(P=0,\ g^2=b\), and \(f=F\) denotes the far pattern; the transform of any field is its nonnegative factorial transform as in Appendix I. The equation (5) and its second continuation fact cited below are those in the internal appendix to Appendix I. The path condition (8) there excludes \(0,\pm g\) in the \(\lambda\) variable. Coordinates (1) here mean \(Z_1-iZ_2=t^2,\ Z_1+iZ_2=b-u^2,\ Z_3=tu\) and (2) is the distance formula of the main statement. The estimate (M) proved at the end is (H) above for the plus sign; conjugation exchanges the weights and gives the minus sign. The conormal formula uses the same outgoing normalization as in the main statement.

###### Passing through the projection with the entire part

The argument so far was local in the offset plane. The same exterior datum supplies an entire term, and for this term we can transfer the continuation to the center of the projection test regardless of its position in the solid.

For each sign let
\[
       \mathcal E_\epsilon(Z)=
             \int_{S^2} f_\epsilon(\omega)e^{\epsilon ik Z\cdot\omega}
                         \,d\omega,\quad f_+=f,\quad f_-=\bar f .
\]
The two values of \(S\) at \((T,b,u)\) and \((-T,b,-u)\) sum to a nonzero constant times \(\mathcal E_\epsilon\) in the coordinates (1). Indeed these arguments give the identical target with opposite root by (2); the summed kernels are a constant times \(\sin(kr_q)/r_q\). Use
\(\int_{S^2}e^{\epsilon ik(Z-q)\cdot\omega}\,d\omega=4\pi\sin(kr_q)/(kr_q)\), valid also at zero by the entire series, and the far-field representation of the fixed source. For the negative sign this gives precisely the conjugate pattern with the negative phase. Thus the transform \(F_{\mathcal E}\) of the entire term has the same path continuation just proved: the second summand uses \(-F(-\lambda,b,-u)\), and (8) is invariant under reversal. In particular its \(H_{\mathcal E}=\lambda F_{\mathcal E}\) continues with entire \(r\) at every step.

There is a separate initial chart at large \(\lambda\) for \(\mathcal E_\epsilon\), over **any** given bounded disk of offsets, with all finite \(u\). Indeed the source kernel \(\sin(kr_q)/r_q\) is entire with modulus at most \(C e^{k|r_q|}\); on this disk \(|r_q|\le C_0 |t|+C_R\) when \(|u|\le R\), by the squared formula (2) without any choice of root. Thus \(C_0\) can be independent of \(R\). Its Laurent series has no negative powers of \(T\) since the target (1) is polynomial in \(t\) at fixed \(b,u\). Therefore (5) holds with \(J=0\) over this whole initial chart.

We claim that at \(b=0\) the initial germ \(F_{\mathcal E}(\lambda,0,u)\) extends as a single-valued function to every \(\lambda\ne0\), with entire \(u\). To see this, take any radial segment down to a nonzero radius in the \(\lambda\)-plane at \(b=0\), starting sufficiently far out. Its induced \(p=-\lambda^2\) path is a radial segment missing zero. Choose \(b_0\) in a fixed smaller offset disk of the graph off the ray of this segment. Join \(b_0\) to zero by a path missing the segment, for example the straight segment. The initial \(p_i\) can be taken so large that \(H_{\mathcal E}\) is available over a disk containing this joining path with margin, using the square root \(\sqrt{b-p_i}\) fixed by the original starting value. At \(b=b_0\) lift the \(p\)-path by \(\lambda=\sqrt{b_0-p}\). The lift satisfies (8), since \(p\) is neither zero nor \(b_0\). Thus we have continuation at \(b_0\) along the whole \(p\)-path. Cover the joining path by finitely many successive overlapping offset disks missing the compact \(p\)-path, with their initial data at \(p_i\) in the initial chart just described. Apply the second continuation fact for (5) successively, starting each time at an available point of overlap. The roots used along this transfer agree on the path rectangle by continuous choice from its initial edge. This proves continuation at zero offset along the desired radial segment. One may use a fixed sufficiently large outer radius for all directions by using the same bounded initial offset disk.

These radial continuations glue. For any closed annulus inside the punctured plane up to that outer circle, each radial continuation works on an open angular interval around its ray by compactness of the segment and analytic neighborhoods. Shrink these intervals to obtain sectors over the whole radial range. On each component of any overlap the determinations agree by identity from the outer collar. This proves the claim, locally uniformly in \(u\), and no assumption about the monodromy of \(F\) for the original source is used.

Since the coefficient transform of the entire term is holomorphic off zero, Cauchy integration on any circle \(|\lambda|=\delta'>0\) gives \(|[T^j]\mathcal E_\epsilon|\le C_{R,\delta'}(\delta')^j/j!\) at \(b=0,\ |u|\le R\). Consequently for **both** signs
\[
     |\mathcal E_\epsilon(Z(t,u))|\le C_{R,\eta}e^{\eta |t|},
     \qquad Z(t,u)=\tfrac12(t^2-u^2,i(t^2+u^2),2tu),
     \quad |u|\le R,\quad \eta>0 .                                    \tag{10}
\]

###### The measured coefficients and uniqueness of the axis

Let \(P_{nj}(\omega)\) be the coefficient of \(t^j u^{2n-j}\) in \((Z(t,u)\cdot\omega)^n\), for \(0\le j\le 2n\). Each is a homogeneous harmonic polynomial of degree \(n\) in the angular argument, since \(Z^2=0\). Its azimuthal weight is \(j-n\), directly from
\[
 Z(t,u)\cdot\omega=\tfrac12(t^2(\omega_1+i\omega_2)
                      -u^2(\omega_1-i\omega_2)+2tu\omega_3).
\]
Their squared sphere norms are
\[
    \|P_{nj}\|_2^2=\frac{4\pi n!}{2^n(2n+1)!!}\binom{2n}{j}.
\]
Indeed different weights are orthogonal, and integrating \(|Z\cdot\omega|^{2n}\) pairs only \(Z\) with \(\bar Z\) because \(Z^2=0\). The sphere moment of \(2n\) linear factors is \(4\pi/(2n+1)!!\) times the sum over pairings, by polarizing the elementary integral of a single linear form to power \(2n\). Use \(Z\cdot\bar Z=(|t|^2+|u|^2)^2/2\) and compare coefficients. Thus these give the normalized spherical harmonics up to scalar and phase, with reciprocal norms at most \(C^{n+1}\).

In the Taylor series of the field in (10) the coefficient at this bidegree is \((\epsilon ik)^n\int f_\epsilon P_{nj}/n!\). Take \(j=n+|m|\). The two signs give both required absolute harmonic coefficients after division by the norm, since the integrals test opposite weights upon conjugating \(f\). For \(n\ge1\), apply (10) with \(R=1\) on radii \(|t|=j/\eta,\ |u|=1\). This gives
\[
             |f_{nm}|\le C_\eta C^{n+1} n! (e\eta/j)^j
\]
with \(k\) absorbed into \(C\). Using \(n\le j\le 2n\) and choosing \(\eta\) sufficiently small proves (M) for every \(\delta\), absorbing \(n=0\) into the constant.

### Appendix II. A finite axial zero graph with a nonzero limiting center slope requires a full opposite rate

#### Statement

Let \(k>0\), \(d\) a real unit vector and \(U=e^{ikd\cdot X}+s_{\rm out}\) the sound-soft total of a nonempty bounded path connected open material in three dimensions with a compact smooth one-sided embedded connected full boundary and connected exterior. The topology is arbitrary. The incident coefficient is one and the outgoing leading term is \(e^{ikr}F(\theta)/(4\pi r)\). Consider the continuations of the total and its physical conjugate. In real orthonormal coordinates \(n,v_0,d\) put
\[
 w=n+i v_0,\quad B=\bar w/2,\quad w(u)=w+ud-u^2 B/2,\quad
 X=\lambda^2 w(u)+aB,\quad Z=d\cdot X=\lambda^2 u .
\]
Take a bounded offset disk \(D\) with the lines \(w(u)\cdot y=a\) missing the wall on a neighborhood of \(\bar D\times\{|u|\le b_0\}\) for some \(b_0>0\), and a continuous choice of \(\sqrt{2(a-w(u)\cdot y)}\) over the wall, holomorphic in the parameters. At large \(|\lambda|\) use the corresponding distances with those leading coefficients times \(\lambda\). Write \(U_\epsilon=e^{\epsilon ikZ}-A_\epsilon\), \(\epsilon=\pm 1\), with
\[
 A_\epsilon=\int_{\partial A}
     \frac{e^{\epsilon ik r_y}}{4\pi r_y}\,q_\epsilon(y)\,dS_y,\qquad
 r_y^2=(X-y)^2,\qquad q_+=\partial_\nu U,\quad q_-=\overline{q_+}.
\]
Here \(\nu\) points from the material into its own fluid. These formulas follow by applying Green's representation to the scattered field, or to the zero extension of \(U\), and then conjugating. All squares of complex vectors are bilinear. The two signs use the same root at each target. Both values of \(\lambda\) occur.

Suppose \(P\notin D,\ c(a)^2=2(a-P)\), with \(c\) holomorphic. Suppose a common zero graph exists on a finite cover at infinity,
\[
 Z=\lambda G(\lambda^{-1/h},a),\qquad G(0,a)=c(a),\qquad h\ge1,
\]
where \(h\) is an integer and \(G\) is holomorphic through parameter zero, locally uniformly over \(D\). Thus both totals vanish at every indicated target, for every choice on the cover. A local graph always suffices after shrinking the disk of offsets.

Put \(\lambda=Rv,\ u=\zeta/R,\ R\to+\infty\). On \(\mathbb C^*_v\times D_a\times\mathbb C_\zeta\) define
\[
 h_\epsilon=\Re(\epsilon ik c(a)v),\qquad
                   L_{\epsilon,R}=R^{-1}\log|A_\epsilon|.
\]
Each sign individually has a limit in local \(L^1\), either \(h_\epsilon\) or \(|h_\epsilon|\). **At least one of the two limits is \(|h_\epsilon|\)**. The estimates refer to the actual marked corrections, not just the regular sums with the opposite marking.

In particular at **every** \(a\in D\) the convex hull in the complex plane of the marked values \(\sqrt{2(a-w\cdot y)}\), \(y\) on the wall, must contain both \(c(a)\) and \(-c(a)\). This is an obstruction to the stated graphs. No assumption about such graphs or a clear axial line is made in the original uniqueness question. That question remains open.

#### Proof

##### The two possible rates

We include the contact argument of R2410 below, in just the part used here. The graph gives the required roots locally on every fixed scaled chart, since one can choose any branch of \(v^{-1/h}\) on a small disk away from zero. In the coordinates of this argument \(z=Z/R=v^2\zeta\). We use standard compactness of locally uniformly upper bounded plurisubharmonic functions in the form of local \(L^1\) extraction or locally uniform collapse to minus infinity on a connected domain. After extraction the upper estimate along any converging points is the value of the plurisubharmonic representative at the limit, by submeans on fixed balls followed by shrinking the balls. At points with finite value there are recovering sequences by the same submeans and convergence of integrals. These statements apply on exhausted products as well.

##### A disk on which a holomorphic solution cannot be exponentially small

Let \(M\) be a constant symmetric matrix in fixed complex coordinates \(X\), write \(D_M=\sum M_{ij}\partial_i\partial_j\), and suppose
\[
                       (D_M+k^2 R^2)f_R=0 .
\]
Suppose at the origin the rates \(R^{-1}\log|f_R|\) admit the uniform upper estimate on a fixed ball
\[
              m+\Re(p\cdot X)+C|X|^2+o(1),                         \tag{2}
\]
and the height \(m\) is attained in the limit at points tending to zero. Then \(p^t M p=-k^2\). Moreover there are points \(X_R\to0\) and \(p_R\to p\) such that, on a fixed complex disk about zero in \(s\),
\[
      \frac1R\log|f_R(X_R+s M p_R)|
                    \longrightarrow m+\Re(s p^t M p)               \tag{3}
\]
uniformly. In particular these disks have no zeros for late indices. Everything is local, and additions of vanishing errors in (2) are harmless.

Maximize the rate minus \(\Re(p\cdot X)+(C+1)|X|^2\) on the closed ball, taking \(C>0\). The maximizers \(X_R\) tend to zero with rate tending to \(m\). Set \(p_R=p+2(C+1)\overline{X_R}\). Then
\[
  g_R(H)=\frac{f_R(X_R+H)}{f_R(X_R)}e^{-R p_R\cdot H},
  \qquad |g_R(H)|\le e^{(C+1)R|H|^2},\quad
                   g_R(0)=1,\quad \nabla g_R(0)=0 .
\]
The equation at the origin and Cauchy at radius of order \(R^{-1/2}\) give \(b_R=R(p_R^tM p_R+k^2)/2=O(1)\). The conjugated equation is
\[
           (\partial_{M p_R}+b_R)g_R=-D_M g_R/(2R).
\]
All coefficients commute. Thus the Taylor coefficient of \(s^j\) of \(e^{b_R s}g_R(s M p_R)\) is precisely
\[
                     \frac{(-1)^j D_M^j g_R(0)}{(2R)^j j!}.
\]
For \(1\le j\le c_0R\) its modulus is at most \(C_1^j\) by Cauchy on polydisks of radii \(c\sqrt{j/R}\), using
\((2j)!/(j!j^j)\le 2^j\). Choose the constants to stay in the original ball. For \(j>c_0R\), Cauchy on a fixed small \(s\) circle of radius \(r_0\) bounds it by \(\exp(C_2 R)r_0^{-j}\), also bounded by \(C_3^j\). On a sufficiently small fixed \(s\) disk the whole Taylor sum is within \(1/2\) of one. This proves (3).

##### Scaled coordinates and the contact rule

Take any sequence \(R\to\infty\). Write
\[
 l=v^2,\quad x=w\cdot X=a-\frac{z^2}{2l},\qquad
                      X=R^2 l w+R z d+x B.
\]
The letter \(X\) now again denotes physical coordinates. On either inverse chart in \(v\) for \(l\), the exact equation in \((x,l,z)\) is
\[
                (2\partial_x\partial_l+\partial_z^2+k^2R^2)A_\pm=0. \tag{4}
\]
Thus \(M\) exchanges the first two coordinates and fixes the third. In \((l,a,\zeta=z/l)\) the principal polynomial is \(2p_l p_a+p_\zeta^2/l^2\), by the chain rule. We always work over compact subsets avoiding \(v=0\).

Take simultaneous subsequential plurisubharmonic limits \(F_\pm\) of the rates on the full domain in the statement. Indeed physical separation and the layer formula give the upper bound \(C|v|+o(1)\) on compact sets, with the same \(C\) independent of the compact. By the given graph there are common points over a fixed base \((v,a)\) with bounded \(z\) on the sequence. Their two incident values exclude collapse to minus infinity. The upper limits have upper bound \(C|v|\), and are independent of \(\zeta\) by subharmonic Liouville. We use the plurisubharmonic representatives. Standard compactness, submeans and the resulting uniform upper limit property are used as described above.

At a smooth upper test \(T\) for one such \(F\) at \((l,a)\), write
\[
                dT=\Re(p_l\,dl+p_a\,da).
\]
It gives (2) in the coordinates of (4) after translation at **any** lifted point of that base. The attainment needed in (2) follows from local \(L^1\) convergence and submeans by shrinking balls slowly. The change of coordinates here is a fixed local biholomorphism. In particular
\[
                          p_l p_a=-k^2/2.                            \tag{5}
\]
Suppose that near the base point there is a limiting holomorphic graph \(z=G(l,a)\) of the common divisor. For the following rule it suffices that locally a nonempty finite proper family over \((l,a)\) converge to this graph in the sense that the maximum distance in \(z\) tends to zero. The degree may tend to infinity. Let \(g=G/l\). For the physical sign \(m'=+1\) or \(-1\), if \(F> \Re(m'ikG)\) at contact, then
\[
                         g_l p_a+g_a p_l=0.                          \tag{6}
\]
Indeed otherwise the limiting disk of (3) is transverse to \(\zeta=g\), by the principal polynomial in the new coordinates. The nearby disks meet the actual family arbitrarily near the center. To see this use the monic polynomial of the \(\zeta\)-values (local holomorphic coefficients by finite projection). On a small disk boundary in \(s\), replace every root by \(g\) of the current base, linearly, retaining the moving disk. This homotopy of the product is continuous even through branching, and is nonzero on that boundary. The winding is the positive degree times one by transversality. Thus the original product vanishes inside, on disks of any sufficiently small fixed radius. This contradicts (3) and the strict gap to the common incident values, taking the disk small. This argument uses no normal derivative datum and no noncharacteristic hypothesis on the graph.

For this graph \(G_{\rm lim}=cv\) the limiting lower bound \(F\ge h=h_\epsilon\) holds at every base point by the values on the graph and the upper limit property. The following regularity observation justifies the use of test gradients in the classification.

Here are details of the regularity implication used also below. For an upper semicontinuous function with locally bounded upper-test gradients, maximize its value at \(X'\) minus \(m|X'-Y'|^2\) on the closed ball for \(Y'\) in a smaller ball. The functions here are locally bounded above and below. For large \(m\) the maximizers are interior and \(2m|X'-Y'|\) is uniformly bounded by the test condition. Comparing the suprema in both directions at nearby centers costs at most \(C|\Delta Y'|+m|\Delta Y'|^2\), hence \(C|\Delta Y'|\) by subdivision. The suprema decrease to the function by upper semicontinuity. Thus it is locally Lipschitz. At differentiability points, limits of upper-test differentials recover the differential: subtract the linear approximation and the penalty \(\varepsilon |X'-Y'|^2/r_1\) in a ball of radius \(r_1\) so small that the error is below \(\varepsilon r_1/2\), then maximize and send \(\varepsilon\) to zero.

Apply (5)–(6) with \(G=c v\) to an upper test where \(F>h=\pm\Re(ikcv)\) for the corresponding sign. There \(g_l=-c/(2v^3),\ g_a=1/(cv)\). In particular the graph is characteristic for (4) in these coordinates. The disk argument still gives (6). Together the equations give exactly the two possible real differentials \(dh,-dh\), since \(p_a^2=-k^2 v^2/c^2\). At a point of equality \(F=h\), which is a lower bound by the root values, any upper test has differential \(dh\). Hence \(F\) is locally Lipschitz with \(dF=\pm dh\) almost everywhere, using the regularity argument above.

Use coordinates \(\xi=\pm ik c(a)v,\ a\). In these coordinates \(F\) is independent of \(a\), and locally of \(\Im \xi\), by the vanishing distributional derivatives. It therefore depends only on \(t=\Re\xi\), also across the two parts of the punctured imaginary axis by continuity from \(t\ne0\). Its scalar function is convex by subharmonicity (also about \(t=0\) by testing near a nonzero imaginary point). Its value at zero is zero from the upper bound \(C|v|\) and the lower bound \(h\), by approaching \(\xi=0\). It majorizes \(t\), and its derivative is either \(1\) or \(-1\) almost everywhere. Thus necessarily
\[
                  F=\max\{h,-h-B_3\},\qquad 0\le B_3\le\infty .       \tag{13}
\]
The value \(B_3=\infty\) means just \(h\). Each sign is considered separately.

In the finite-graph setting there need be no further labels. We use the following consequence of the change of scale, separately for each sign. Choose a smooth probability density \(\mu\) on an annulus in \(v\) times smaller open disks in \(a,\zeta\), compactly supported, rotation invariant in \(v\), positive on some subproduct. Set
\[
 E(R)=\int L_{\epsilon,R}\,d\mu,\qquad B_*=\int |h|\,d\mu>0 .
\]
The average is continuous for all sufficiently large real \(R\), by local integrability of the logarithm and dilation of the smooth test. On a subsequence with limit (13), its limits at \(R\) and \(tR\) respectively are
\[
         e(B_3),\qquad e(B_3/t), \qquad
             e(s)=\int(-2h-s)_+\,d\mu ,
             \qquad t>0.
\]
Indeed \(v\) changes to \(t v\), \(\zeta\) to \(\zeta/t\), and the scaling denominator gains \(t\). Thus \(0\le\liminf E\le\limsup E\le B_*\). If they differ, let \(e_0\) be strictly between them. There are arbitrarily large last crossings of \(e_0\) on intervals ending at later scales \(R'\) with \(E(R')\le e_0-\delta_0\), for a fixed \(\delta_0>0\). Call the crossings \(R\). Extract at those \(R\). Since \(e(B_3)=e_0\) one has \(0<B_3<\infty\) and \(e(B_3/t)>e_0\) for every \(t>1\). The ratios \(R'/R\) cannot have a finite limit even equal to one, by the same change of variables with moving bounded positive dilation. They must diverge, contradicting \(E(2R)\le e_0\). Thus there is just one limit of \(E\). The two-scale formula excludes a limit strictly between zero and \(B_*\). A zero limit forces \(B_3=\infty\) on every extraction by testing arbitrarily large fixed \(t\). A limit \(B_*\) forces \(B_3=0\). This proves the first assertion.

Suppose both signs have their single signed rates \(h_\epsilon\). Below we use (1) to denote these two rates, (2) to denote the absolute rates \(|h_\epsilon|\) of the sums \(J_\epsilon=A_\epsilon(\lambda)+A_\epsilon(-\lambda)\) on the **whole** offset plane, and (3) to denote
\[
        |f_{jm}|\le C_\delta \delta^j j!/(j+|m|)!\quad(\delta>0),
 \qquad f(\theta)=e^{ik\theta\cdot o}F(\theta),\quad
        w\cdot o=P,\quad d\cdot o=0,
\]
where \(o\) is real, \(f_{jm}\) its centered pattern's orthonormal spherical harmonic coefficients in the frame about \(d\). The following argument from R2413 establishes (2) and (3) using only (1), the physical layers and the contact calculation given above. The \(F\) used as a limiting rate in the preceding calculation no longer denotes such a rate.

##### Whole-plane continuation of the rate of the regular sum

The two opposite markings reverse every distance, so \(J_\pm\) are integrals of the entire kernel proportional to \(\sin(k r_y)/r_y\), where \(r_y^2=(X-y)^2\). This gives entire regular Helmholtz solutions with no need to continue a single marking through the projection of the wall. In the variables of (2),
\[
                 r_y^2=2R^2v^2(a-w(\zeta/R)\cdot y)+(aB-y)^2 .
\]
By \(|\sin(k r)/r|\le k e^{k|\Im r|}\) and compactness, the rates have upper bound in the limit
\[
             \max_{y\text{ on the wall}}
                            |\Re(ik v\sqrt{2(a-w\cdot y)})| .
\]
This applies uniformly with vanishing slack on compacta, including where the square root vanishes. For \(a\in D\), (1) evaluated at opposite \(v\)'s gives opposite rates, so the larger exponential dominates in measure off the real equality set, which has measure zero. Thus no subsequence collapses. Each plurisubharmonic limit \(I_0\) is independent of \(\zeta\) by Liouville, is even in \(v\), and equals the right side of (2) on \(D\) by equality of representatives. At smooth upper contacts in \((\rho=v^2,a)\) it satisfies \(p_\rho p_a=-k^2/2\) by the constant-coordinate contact calculation above, which only needs the Helmholtz equation. In particular these assertions apply on the whole offset plane. The last upper bound is \(O((1+\sqrt{|a|})|v|)\), and for large \(|a-P|\) it is at most the right side of (2) plus \(K |v|/\sqrt{|a-P|}\).

We give the rigidity argument for this upper bound in detail. Take \(I\) to be the upper semicontinuous regularization of \(\sup_{t>0} I_0(tv,a)/t\). This is plurisubharmonic by local uniform upper bounds and submeans (on shrinking translations of a fixed disk one can pass to the upper limit by reverse Fatou). It is positively homogeneous of degree one in \(v\), is even, and satisfies the same bounds and equality on \(D\). It has the same upper contact rule. Indeed the two covectors for a dilate are scaled by \(t\) and \(1/t\) respectively. At a strictified upper contact for the envelope take points and individual dilates approaching its value and maximize their difference from the test on a closed ball. The maximizing points converge to contact by upper semicontinuity of the envelope.

Pass to
\[
              b'=1/(a-P),\qquad \eta=ik\sqrt{2(a-P)}\,v ,
\]
and denote the resulting function by \(G(\eta,b')\). In the rest of this section write \(b\) for \(b'\). This is well defined by evenness, and plurisubharmonic. For small \(|b|\),
\[
                  G(\eta,b)\le |\Re\eta|+C|\eta|\,|b| .             \tag{11}
\]
We use the removable upper extension across \(b=0\) and \(\eta=0\). For each \(b\) the function is convex nonnegative in \(\eta\) and Lipschitz with constants uniform on compact \(b\) sets. In fact an even positively one-homogeneous subharmonic function, unless identically minus infinity, is convex and nonnegative. Writing it as \(r h(\theta)\) gives \(h''+h\ge0\) in distributions. Smooth by angular convolution. The tangential second derivative is nonnegative with radial direction in the Hessian kernel. Also \(h(\theta)+h(\theta+\pi)\ge0\) by integration of \(h''+h\) against a nonnegative half-sine. This proves convexity through zero and nonnegativity by evenness, and the result for the original function follows by distributional convergence and subharmonic representatives. Almost all slices are noncollapsed by local integrability, so joint upper semicontinuity gives nonnegativity everywhere, and the argument applies to all slices. The bound by a constant times \(|\eta|\) on compact \(b\) sets now gives the Lipschitz assertion by subadditivity.

At an upper test at nonzero \(\eta,b\) write \(T=2\partial_\eta G\), with derivatives of a real function at contact denoting derivatives of the test. Convexity in \(\eta\) gives a supporting covector with \(\Re(\eta T)=G\). In the new coordinates the rule becomes
\[
                  2 b\partial_b G=\eta(T-1/T)/2.                    \tag{12}
\]
Indeed \(p_\rho=\eta T/(2\rho)\), \(p_a=b\eta T/2-2b^2\partial_b G\).

We record two upper-test facts. A test after fixing some coordinates can be lifted to nearby full contacts by making the restricted test strict with a quartic, adding to it a large quadratic penalty in the frozen coordinates and maximizing the difference on a small closed ball. By compactness and upper semicontinuity the contacts, values and free derivatives converge to the prescribed ones. At differentiability points of a locally Lipschitz function nearby upper contacts can recover the first derivative by the shrinking quadratic argument above. Also if every upper test of a locally bounded upper semicontinuous function has nonnegative derivative in one real coordinate, the function is nondecreasing in that coordinate. Freeze the other coordinates as just described. If there is a drop between two points, subtract an affine function of small negative slope retaining the drop, and also subtract a small positive multiple of the reciprocal distance to a point just left of the first one. The difference still drops between the points and tends to minus infinity at the pole. An interior maximum supplies a test of negative derivative, impossible. For zero test derivatives use both orientations.

At a positive upper contact of \(G(i,b)\), lift to (12). A limiting \(T\) is bounded by the slice Lipschitz estimate and nonzero by \(\Re(iT)=G(i,b)>0\). The derivative in \(\log |b|\) is \(G(i,b)(1+|T|^{-2})/2\ge0\). At zero the derivative is zero by nonnegativity. Hence \(G(i,b)\) is nondecreasing along each ray from zero. On the open offset disk of equality it vanishes. Thus it vanishes on an open angular sector down to zero. There by evenness, homogeneity and subadditivity \(G(\eta,b)=g(b)|\Re\eta|\). On \(\Re\eta>0\) its Levi matrix has zero \(\eta\bar\eta\) entry, so the mixed entries vanish by positivity and \(g\) is constant on a connected such sector touching the equality disk. This uses positivity of the matrix of distributional measures, equivalently smoothing locally on smaller products. Thus \(G=|\Re\eta|\) on that sector and at \(b=0\) by (11).

On compact subsets of \(\Re\eta>0,\ B'\in\mathbb C\) we claim the locally uniform upper estimate
\[
                 \limsup_{t\downarrow0}
                    \frac{G(\eta,tB')-\Re\eta}{t}\le0.              \tag{13}
\]
These plurisubharmonic functions are locally bounded above by \(C|\eta|\,|B'|\) by (11), and are zero on the fixed open sector in the \(B'\)-variable on compact sets for small \(t\). Any sequence admits a subsequential limit \(J_0\) with that upper bound and equality to zero on the sector. Strictify upper contacts, obtain approaching contacts by local \(L^1\) convergence and submeans, and substitute \(T=1+t\cdot 2\partial_\eta\mathrm{Test}\) in (12). Division by \(t\) yields at upper tests for \(B'\ne0\)
\[
                 B'\partial_{B'} J_0=\eta\partial_\eta J_0.
\]
In coordinates \((s=\eta B',\eta)\) both real \(\eta\) test derivatives vanish. Apply the zero-derivative fact to \(\max(J_0,-m)\) and then let \(m\to\infty\). Connected fibers give \(J_0=j_0(s)\), where \(j_0(s)=J_0(1,s)\) is subharmonic and bounded above by \(C|s|\), with removable upper extension at zero. It is zero in an angular sector of opening strictly greater than \(\pi\), since the fixed open sector in \(B'\) is multiplied by the whole right half-plane. On a sector of opening \(\alpha<\pi\) containing all remaining directions in its interior, compare with \(\varepsilon |s|^p\cos(p\arg(s/s_0))\) about its bisector \(s_0\), with \(1<p<\pi/\alpha\). This harmonic function is positive in that sector, dominates on large circles and suffices on the sides and at zero. Let \(\varepsilon\downarrow0\), then use the maximum principle on the whole plane to conclude \(j_0=0\). This proves (13) by the upper limit property.

Set \(H(\eta,b)=\max_{|\omega|=1}G(\eta,\omega b)\). It is plurisubharmonic, with (12) at upper tests by an attaining rotation. It is nondecreasing and convex in \(\log|b|\) at each \(\eta\), with limit \(|\Re\eta|\) at zero by the sector and (11). Put \(h(r)=H(1,b)\), \(r=|b|\). At an upper test in log radius, lift the angularly constant test in \(\eta\). The limiting \(T\) has \(\Re T=h\ge1\). The imaginary part of (12) gives \(\Im T=0\), so \(dh/d\log r=(h-1/h)/2\) at upper tests and almost everywhere by local convexity in log radius. Hence \(h^2=1+A r\) with \(A\ge0\), and (13) gives \(A=0\).

Finally \(m(r)=\max_{|\eta|=1}H(\eta,b)\) is continuous and convex nondecreasing in log radius. Where \(m(r)>1\), at a radial upper test choose an attaining \(\eta=e^{i\theta}\). Multiplying that test by \(|\eta|\) gives a full test with \(T=m e^{-i\theta}\). Since the left side of (12) is real, \(\sin(2\theta)=0\). The horizontal choices are impossible by \(h=1\). Therefore \(i\) is a maximizing direction, by evenness. Such test radii are dense in the open set \(m>1\) by approximation at differentiability points, so the conclusion holds throughout it by continuity.

At any such radius put \(u(\theta)=H(e^{i\theta},b)\), which is Lipschitz and \(>1\) near \(\pi/2\). At differentiability points there, lift approaching angular upper tests (using homogeneity in the modulus of \(\eta\)) to full tests. The covector satisfies \(e^{i\theta}T=u-i u'\) in the limit. The left side of (12) is real, since the \(b\) angle does not enter \(H\). Thus
\[
          (-u')(u^2+(u')^2+\cos 2\theta)=u\sin 2\theta .
\]
Just to the left of \(\pi/2\) this forces \(u'<0\) almost everywhere, contradicting the maximum at \(\pi/2\). Hence \(m\le1\) everywhere. The bounded convex function \(H(i,b)\) of the whole log radius is constant, and so zero by its limit at zero. Thus \(G(i,b)=0\) everywhere. The earlier convexity and Levi argument gives \(G=|\Re\eta|\) globally. Equality at \(a=P\) for \(I\) follows by plurisubharmonic representatives.

Returning to \(I_0\), for fixed nonzero \(v\) it lies below the claimed harmonic function in \(a\) on the connected plane slit along the ray where the right side of (2) vanishes. Equality on an open part in \(D\) and the strong maximum principle give equality throughout this slit plane. Equality of subharmonic representatives yields (2) everywhere. This proves the claimed convergence and upper bounds.


##### From the regular waves to the measured axis

On the real sphere the signed layers and the convention for \(F\) give
\[
        J_+(X)=-\frac{ik}{8\pi^2}\int_{S^2} F(\theta)e^{ik\theta\cdot X}\,d\theta .
\]
Indeed if \(A_+=\int e^{ik r_y}/r_y\,d\mu(y)\), then \(F=-4\pi\int e^{-ik\theta\cdot y}d\mu(y)\) and the two markings sum to \(2i\int\sin(k r_y)/r_y\,d\mu(y)\). The other sign has the reflected conjugate formula. Both identities extend to all complex \(X\).

Put \(X=o+Y\) on the null cone parametrized by
\[
           \bar w\cdot Y=t^2,\qquad w\cdot Y=-u_0^2,\qquad
                                      d\cdot Y=t u_0 .
\]
On \(|t|=M R,\ |u_0|=1\) for any fixed positive \(M\), \(2\lambda^2=t^2+\bar P,\ Z=t u_0\) and \(a=P-u_0^2+Z^2/(2\lambda^2)=P+O(R^{-2})\). Since \(R u\) stays bounded, both regular waves cost \(\exp(o(R))\) on the whole torus by (2).

For clarity the coefficients \(P_{jp}(\theta)=[t^p u_0^{2j-p}](\theta\cdot Y)^j\) are spherical harmonics of degree \(j\) and weights \(p-j\) (up to the common choice of orientation), with
\[
       \|P_{jp}\|_2^2
         =\frac{4\pi\,j!\binom{2j}{p}}{2^j(2j+1)!!}.
\]
Nullity gives harmonicity, rotations give the weights from the three monomials, and orthogonality separates them. To check the normalization, integrate \(|\theta\cdot Y|^{2j}\) by polarizing the identity \(\int(\theta\cdot x)^{2j}d\theta=4\pi(x^2)^j/(2j+1)\). Nullity leaves \(4\pi j!(Y\cdot\bar Y)^j/(2j+1)!!\) with \(Y\cdot\bar Y=(|t|^2+|u_0|^2)^2/2\), giving the formula. Thus the reciprocal norm costs at most \(C^{j+1}\). Taking \(R=j\) and \(p=j+|m|\), the two signs give the two angular weights (the densities are \(f\) and its conjugate). Cauchy applied to the regular waves, using that total degree \(2j\) only receives the indicated exponential term of order \(j\), gives
\[
          |f_{jm}|\le C^{j+1}j! e^{o(j)}(M j)^{-j-|m|}.
\]
Since \((j+|m|)!\le(2j)^{j+|m|}\), arbitrary \(M\) yields (3) after absorbing finite orders.

Lastly the compact physical source formula and Taylor expansion on the real sphere give \(|f_{jm}|\le C^{j+1}/j!\), by orthogonality to every degree below \(j\). At a fixed real nonpolar latitude, use the complexified azimuthal parameter \(\xi=e^{i\varphi}\). On \(|\xi|=R\) or \(1/R\) a normalized harmonic costs at most \(C\sqrt{2j+1}R^{|m|}\) by the real addition identity and its weight. For \(0<\delta<1/2\), sum (3) using \(j!/(j+|m|)!\le1/|m|!\) and \(\sum_{j\ge m}(2j+1)^{1/2}\delta^j\le C(2\delta)^m\) for \(m\ge0\) and \(\delta\le1/4\). This gives a bound \(C'_\delta e^{2\delta R}\), hence exponential type zero at both ends. Equality with the holomorphic latitude continuation follows from local uniform convergence and equality on the real circle. The compact source estimate also gives such local convergence before using (3).

Choose a latitude on which the field is not identically zero. Such a latitude exists by exterior uniqueness for zero far field and impossibility of the incident plane vanishing on the wall. For different transverse centers the ratio of the two centered patterns away from zeros is \(\exp(A\xi+B_1/\xi)\) with \(A\ne0\) by reality of their transverse difference. Thus one pattern is exponentially small on an arc of fixed positive angular measure at every large radius \(R\), with log modulus at most \(o(R)\) everywhere on that circle. Its circular log mean would be \(\le-c_4 R\), impossible as the finite circular log mean is convex in \(\log R\) by subharmonicity and bounded below by an affine function of \(\log R\). This proves uniqueness of the axis. A change of orthonormal transverse frame preserves (3), since it changes phases or exchanges the two weights.

##### A second scaling pinned by the finite graph

In this application there is no recentering. We will prove the sharper condition
\[
 (j!|f_{jm}|)^{1/j}\to0
       \quad\text{whenever }j\to\infty,\quad |m|/j\to1.             \tag{S}
\]
We use the signed radial approximation and a simplified variant of the angular argument of the native records 75-LOW1–2, ZM1–2 and ZM4. The scale bound \(|G-c|=O(|\lambda|^{-1/h})\) will fix the limiting graph itself at this second scaling. To avoid notation conflicts, \(s\) below is the axial coordinate of the complex unit direction, \(W=\bar w\cdot\omega,\ V=w\cdot\omega,\ WV=1-s^2\). The letters \(h=r/R,\ b=R/r\) in the approximation are radial variables, unrelated to the integer \(h\) in the statement or to the real part of a phase. ADJ3 and RIG2–3 in the approximation mean exactly (1) and (2)–(3), respectively, available here at every scale.

##### LOW1. Separating the markings


Under ADJ3 and RIG2–3 we can separate the two markings on the actual selected scales, to exponential accuracy on the whole trapped disk, without analytic continuation of a signed layer through the wall. Here and below the estimates refer to the actual subsequence. Translate by the real transverse o of RIG3. Put r²=(X−o)², r/R=h→c(a)v, ω=(X−o)/r. Use complex directions ω²=1 parametrized by s=d·ω and L=bar w·ω/R≠0, so w·ω=(1−s²)/(RL). For ε=±1 put g_+=−e^{ikθ·o}F(θ)/(4π), g_- the complex conjugate on the real sphere. Denote by g_{ε,n} their orthogonal degree n spherical harmonics, holomorphically extended. For a single integer sequence N_R=o(R), N_R→∞, define
   Q_ε(h,L,s)= Σ_{n≤N_R} g_{ε,n}(ω) B_{ε,n}(R h),
   B_{ε,n}(r)= Σ_{j=0}^n (ε i/(2k r))^j (n+j)!/[j!(n−j)!].
These are polynomials in 1/h and Laurent polynomials in L. On every compact set where h≠0, |s| bounded, W=RL has 1≤|W|≤C R they have modulus ≤ exp(o(R)). This holds also for any fixed lower cutoff |W|≥c_0>0. On compact parts of the signed layer chart (v,a,ζ) of (1) we have
    r e^{-εik r} A_ε(X)=Q_ε(h,L,s)+O(exp(−δ R)),                     (1)
for some δ>0 depending on the compact part.

Proof. In the (v,a,ζ) variables h²=2v²(a−P)−(bar w·o)(a−P−v²ζ²/2)/R², and bar w·(X−o)=2R²v²−bar w·o. Thus the holomorphic root with h→c(a)v is well-defined on connected subproducts with margins for large R and changes sign under v↦−v, with L tending to 2v/c(a). In (h,L,s) the transformed regular jump J_ε equals, for a finite harmonic truncation of the measured density, exactly
   r^{-1} [ e^{εik r} Q_ε(h,L,s)− e^{-εik r} Q_ε(−h,−L,−s)] .        (2)
To verify constants and signs, from the signed layers the full jump is εik/(2π) times the sphere integral of g_ε(θ) exp(εik r θ·ω). For the constant the identity follows by sine integration. For a harmonic homogeneous polynomial H_n apply H_n(∂_Y)/(εik)^n to the constant case in Y=rω. Contracting derivatives with its trace-free coefficients gives H_n(Y)(r^{-1}∂_r)^n. Applying the latter to each exponential over r gives the two displayed terms. Indeed the radial multiplier of the positive-ε exponential satisfies B_{n+1}=B_n+(B_n'−(n+1)B_n/r)/(εik), verified by the sum, and the opposite exponential brings the parity (−1)^n from H_n(−ω). Continuation gives the identity for complex directions.

We give the cutoff estimates in detail. A normalized weight m harmonic costs ≤C^{n+1} max(1,|W|)^{|m|} for bounded s and |W|≥c0. To see this, its homogeneous extension on bounded complex triples costs ≤C^{n+1}, by the real addition identity followed by polarization (the real symmetric multilinear norm costs n^n/n! via the signed polarization sum). Evaluate first at W=1 and then use its single rotation weight, which only multiplies by W^{±m}. Also |B_{ε,n}|≤exp(C n²/R) when h stays on a compact annulus. The physical density bound gives |g_{ε,nm}|≤C_0^{n+1}/n!, by expanding its compact-source exponential on the real sphere. Thus for n≤αR with α small the normalized sum costs at most exp(Cα log(C/α) R+O(log R)). For αR≤n≤βR, the estimate of RIG3 costs an arbitrarily small exponential base in n times n!/(n+|m|)!, absorbing all angular and radial factors even by n!/(n+|m|)!≤1/|m|! and exp(CR). This includes both signs. Hence on every fixed such interval the sum costs exp(−M R) for every M after passing sufficiently far out.

For n>βR we bound the complete regular term rather than its two parts. The scalar radial multiplier in the sphere integral after removing H_n(ω) costs ≤C^{n+1}(C R)^n e^{C R}/n! by Taylor on real ω and orthogonality to lower degrees (take a unit normalized harmonic and a real direction where its modulus is at least 1/√(4π); the scalar is independent by the differentiation identity). After angular evaluation and multiplication by the density, the bound is e^{C R}(C'R/n)^{2n} times polynomial factors. Taking β sufficiently large gives any required exponential loss. By a diagonal choice of N_R between successively smaller fixed αR cutoffs, on a countable exhaustion of h annuli, bounds on s, and W ranges with margins, (2) differs from J_ε by exp(−M R) for each fixed M. On the same choice all normalized truncated sums are exp(o(R)), using the small-n bound. This choice can be made independent of the two signs.

On the initial connected clear product the actual normalized A_ε is exp(o(R)) above by (1), as is the error in (1). On a nonempty open set with Re(εik c(a)v)>0 the opposite-marking term is exponentially small in this normalization, for both the actual and truncated fields. Subtract the jump identity and (2) to obtain (1) on that set. It propagates on every fixed compact of the product by subharmonicity: an upper bound o(R) on compacta for the logarithm of the error and a strict negative multiple of R on one ball give such a strict bound on successively overlapping balls by three circles on lines with fixed ratios. One may enlarge the product first to contain the starting ball and the negatives of the desired points. This gives (1) on BOTH signs throughout. None of the steps presumes the infinite outgoing Hankel expansion converges through a trapped source cut.

##### LOW2. Arbitrary exponential accuracy

In (1) of LOW1 one can take every fixed δ>0. Indeed for a compact set of (a,ζ) with a in a smaller disk, consider the normalized error as a function of v. Its logarithm divided by R is ≤o(1) on every compact of C*, uniformly over those parameters. At sufficiently large fixed |v| on an open sector where Re(εik c(a)v)>2M, the dominant-marking proof of (1) gives ≤−3M there, with M as large as desired. This works on a covering by finitely many smaller a disks and sectors. If the conclusion fails at points with convergent parameters and v≠0, take their (a,ζ) parameters varying as given, and take a subsequence with a noncollapsed subharmonic limit on C* in v. The compact upper bounds are uniform and a finite lower rate at convergent points precludes collapse. The limit is bounded above by zero, hence constant by removable singularities and subharmonic Liouville. This is impossible because on the indicated sectors that same limit is at most −3M for each integer M. No positive lower bound on |c(a)| outside compacta is used.

Put \(g_+=-f/(4\pi)\), \(g_-=\overline{g_+}\) on the real sphere and use their holomorphic extensions to complex directions. Their forward values are nonzero. Indeed \(F\) cannot vanish identically by the outgoing spherical expansion and continuation to the zero wall. The optical identity
\(\Im F(d)=k\|F\|^2/(16\pi^2)>0\)
follows by integrating the imaginary flux on a large sphere. The two scattered terms pair to \(k\|F\|^2/(16\pi^2)\), the plane alone has zero net flux and the mixed part is \(-\Im F(d)\) by the boundary representation of the scattered field at \(d\).

Assume (S) fails. Define
\[
 A(r,H)=\max_{\epsilon,\ |W|=r,\ |s-1|\le H}\log|g_\epsilon|,
                  \qquad r\ge1,\quad 0\le H\le1.
\]
The finite maximum is continuous since \(V=(1-s^2)/W\). The bound (3) and the harmonic estimates of LOW1 give \(A(r,1)\le o(r)\) by summing \(C_\delta (C\delta)^j r^{|m|}/|m|!\). At \(s=1,V=0\) each function of \(W\) extends through zero with nonzero value, so each circle maximum is bounded below. Put \(H(r)\) equal to the largest \(H\) with \(A(r,H)\ge rH\), zero if there is none. Then \(H(r)\to0\), it is upper semicontinuous, and equality holds when positive at large \(r\).

If \(H(r)\le r^{-\gamma}\) eventually for some \(0<\gamma<1/2\), use \(2r^{-\gamma}\) to get the log bound \(2r^{1-\gamma}\) there. For nonnegative \(m\) write the \(W^m\) part as \(W^m\sum_{j\ge0} a_{mj}(s-1)^j\) for each sign. Then \(|a_{mj}|\le C^{m+j+1}/(m+j)!\). Indeed in harmonic degree \(n\) the coefficient of \(W^m\) is polynomial of degree at most \(n-m\) in \(s\), of cost \(C^{n+1}\) on the fixed circle \(|s-1|=1\) before multiplication by the centered coefficient. Sum the compact-source bound \(C^{n+1}/n!\). At \(r=m^{1+\gamma/2}\), Cauchy gives
\[
              |a_{mj}|\le e^{O(m)} r^{-m+\gamma j}.
\]
For \(j\le m/8\) this is \(\le e^{O(m)}m^{-m(1+\gamma/4)}\), while the factorial estimate suffices for \(j>m/8\). Thus the entire Fourier part on the real sphere has the first bound after increasing constants, using \(|W|\le1,\ |s-1|\le2\). Projection onto the degree \(n\) harmonics with this weight proves (S) since \(n/m\to1\). Conjugacy on the real sphere and both signs take care of the two orientations.

Consequently \(r^\gamma H(r)\) is unbounded for each \(\gamma>0\). Take \(\gamma\downarrow0\), choose arbitrarily large record radii for this quantity, and then take \(R\) at a maximum of \(H\) on the tail starting there. The maximum exists by upper semicontinuity and decay. It is still a record of \(r^\gamma H(r)\). With
\[
             \eta=H(R)>0,\qquad M=\eta R=R^{1-o(1)}
\]
we have \(\eta\to0,\ R^\gamma\eta>1\) and \(H(tR)\le\eta\max(1,t^{-\gamma})\) for \(tR\) above a fixed threshold. Thus at \(W=R L,\ s=1+\eta y,\ |L|=t\), for \(|y|\le1\) the log upper bound divided by \(M\) is \(2t\max(1,t^{-\gamma})\), by using twice the parameter bound at \(tR\). It holds for all \(t\ge1\) and locally uniformly on compact annuli. On \(|y|\le K\) take \(K+2\) in place of 2. Also
\[
     \max_{\epsilon,\ |L|=1,\ |y|\le1}\log |g_\epsilon|=M.           \tag{P}
\]
This last identity will suffice without any optimization over translating centers.

##### Transport to bounded inverse radii

Use \(W=RL,\ s=1+\eta y,\ b=R/r\) and
\(Q_\epsilon=\sum_{n\le N_R} g_{\epsilon,n}(\omega) B_{\epsilon,n}(R/b)\).
This is a polynomial in \(b\) including zero. Because \(M=o(R)\) we can require \(N_R/M\to\infty\) in LOW1 by slowing the diagonal choice. Also require the individual angular tails at \(b=0\) to be \(\le e^{-D R}\) for each fixed \(D\) on compact annuli of \(L\), bounded \(s\). For degrees between any two fixed positive multiples of \(R\) this follows as in LOW1, and above a sufficiently large multiple use \(C^{n+1} R^n/n!\). At this stage the angular functions entering the expansion are \(G_\epsilon=g_\epsilon\), with the center fixed at \(o\). Formula (3) of the next local calculation is local to it. Its (2) follows with the bound \(2|L|\) in our setting. For the angular operator, writing \(T=W\partial_W\), we have
\[
 \Delta_{S^2}=-T^2-T-2sT\partial_s+\partial_s((1-s^2)\partial_s).
\]
Indeed the derivative at fixed real azimuth is \(\partial_s-sT/(1-s^2)\), and the squared azimuth derivative is \(-T^2\). This gives the identity by substitution and continuation.

On all b,y compacta and L∈C*, pass to simultaneous subsequential psh limits
        log |Q_ε|/M → I_ε(L)   in local L¹.                       (1)
They are independent of y,b. Each I is subharmonic on the whole plane, I(0)=0, and
        I_ε(L)≤ 2 |L| .                             (2)
The same uniform limsup bound holds on compacta (with vanishing slack) for Q, independently of the y,b compactum. The angular tail at b=0 is exponentially small at every fixed rate in R as in LOW1, using also the factorial bound above degree βR.

Here is the estimate. For m≥0 the angular polynomial W^m(s−1)^j has total degree n=m+j. Under −Δ_S it goes to n(n+1) times itself plus 2jn W^m(s−1)^{j−1}, by the formula above. Write the radial multiplier with index p as (ε i b/(2k R))^p/p! times ∏_{i=0}^{p−1}(−Δ_S−i(i+1)), and use 0≤p≤n. Expanding by the h lowering steps, the diagonal steps each cost C n² and the successive lowering steps cost 2n times the current exponent j−h'. The binomial choice of steps divided by p! thus gives the total bound
      |W|^m exp(C n²/R) (|s−1|+ C n/R)^j .                       (3)
Here C depends on the b disk. The same holds with V in place of W. Expand the angular truncation in W^m(s−1)^j and V^m(s−1)^j (the latter m>0), with n≤N_R. The coefficients satisfy C^{n+1}/n! uniformly by the argument before (P), also for the V sector by reflecting the transverse frame. The latter sector contributes O(1) on compact sets and even at bounded s. For W powers their coefficients may be replaced by the actual Taylor-Laurent coefficients a_{mj} of G_ε up to exp(−D R) total error on fixed compacta: Cauchy on |W|=C' R with C' larger than required, |s−1|=C'' sufficiently large, using the angular tail and (3). Negative powers in W do not affect this extraction.

For n≥δ M, j≥δ' n, any fixed δ,δ'>0, the factorial bound and (3) give exp(−c n log R), locally uniformly even for bounded s, since M=R^{1−o(1)}. For n≥K M, j<n/8, put u=n/M. Cauchy at |W|=√u R, |s−1|=η and the angular bound above (P) gives
      |a_{mj}| R^m η^j ≤ exp(C M√u (1+log u)) u^{−m/2}.
Thus (3) costs exp(−c n log u) for K sufficiently large on fixed compacts. In fact for |L|≤C_0, y and b fixed in arbitrary large disks, K can first depend on these disks. Of all the terms n≤K M only j=o(M) need be retained at any finite exponential rate, by the first bound and diagonalization. On them the growth from (3) after removing |W|^m η^j is exp(o(M)). Cauchy at |W|=t R, t=|L|, |s−1|=η gives the exact upper estimate (2), independent of the b,y sizes. The same bounds apply locally uniformly in t on compact annuli.

Compactness for psh functions and the upper-limit property apply. No collapse is possible by the circle mean at y=b=0 from the forward values and the angular tail. Liouville in y and b gives (1). Each circle maximum of I is ≥0 by the same circle test. Removability with (2) gives I(0)=0.

##### The limiting graph at the second scaling

Use complex affine coordinates
\[
 X-o=R^2 l w+R z d+\eta q B,\qquad L=2l/z,\qquad z\ne0 .
\]
For \(L\ne0\) take \(z\) so \(a_0=P+z/L\) is in the offset disk. We may always choose such \(z\). For \(q\) in arbitrary bounded disks, locally the inverse chart has \(a=a_0+\eta q+O(R^{-2})\) and \(v=\lambda/R\to L c(a_0)/2\), choosing the sign so \(r/\lambda\sim c(a)\), \(r/R\to z\). Indeed
\[
 2\lambda^2=2R^2l+\bar P,\quad a=P+\eta q+Z^2/(2\lambda^2),
 \qquad r/R=\sqrt{z^2+2\eta l q}=z+\eta Lq/2+O(\eta^2).
\]
Hence \((W/R,(s-1)/\eta,R/r)\to(L,-Lq/(2z),1/z)\), a locally invertible holomorphic change with uniformly controlled inverse Jacobians on smaller charts. For either sign put \(a_\epsilon=\epsilon ik,\ f_R=e^{-a_\epsilon R z} A_\epsilon\). The functions satisfy
\[
 (2\partial_l\partial_q+\eta\partial_z^2+2a_\epsilon M\partial_z)f_R=0,\qquad
 M^{-1}\log|f_R|\longrightarrow
 J_\epsilon=I_\epsilon(L)+\Re(a_\epsilon Lq/2)
\]
in local \(L^1\). The equation follows by scaling the constant Helmholtz equation and conjugating. For convergence, pull back the logarithmic limits just obtained, using continuous approximation in \(L^1\) and the Jacobian bound. The error \(O(e^{-D R})\) in the normalized spherical approximation has no effect in measure on the logarithmic scale \(M=o(R)\), since the limiting logarithms are finite almost everywhere. Compact upper bounds and plurisubharmonic compactness then give the asserted convergence, using also \(\log|r|=o(M)\).

In these coordinates the common graph becomes a holomorphic graph \(q=q_R(L,z)\to0\) locally uniformly, choosing any local branch. In fact
\[
 \frac{Z-\lambda G(\lambda^{-1/h},a)}{M}=-L q/2+o(1).
\]
Here \(h\) is again the finite cover degree. Use the expansion of \(r/R\), \(r=c(a)\lambda+O(1/R)\) on these compact sets and \(R^{-1/h}=o(\eta)\). The convergence is holomorphic so the assertion follows by Rouché and the implicit function theorem. Both \(f_R\) are 1 on the graph. The upper limit property now gives \(I_\epsilon(L)\ge0\) for every \(L\ne0\).

We use the following disk estimate from 75-ZM4, including its proof. The limit function \(I\) below is one of the \(I_\epsilon\), and \(a\) in this local lemma is the nonzero constant \(a_\epsilon\). We only need the nonvanishing disks through a set filling almost every starting point in volume, with the indicated control of their velocities.

Write a=a_ε, f_j=f_R, u_j=M^{-1} log |f_j|−Re(a L q/2), I=I_ε. Thus u_j tends to I in local L¹, the convergence called (2) here. Derivatives of real-valued functions use real differential Re(P·dX). Complex coordinates (L,z,q) and affine coordinates (l,z,q), l=Lz/2, are distinguished throughout.

All estimates are inside compact boxes with several margins. The gradients in (2) converge to the weak gradient in local L¹: the positive real Laplacians have uniformly bounded mass on compacta by (2) with cutoffs. Subtract the potentials of these measures localized with a smooth cutoff equal to one on a larger compactum. The fundamental solution of the real Laplacian and its first derivatives are locally integrable. Approximation in L¹ by smooth kernels and weak convergence of the measures give L¹ convergence of the potentials and their gradients. Apply harmonic interior estimates to the remainders. In particular all limit gradients are finite almost everywhere.

For a large parameter C maximize on a closed larger box
       u_j(X)−|X−Y|_C²,    X=(L,z,q),    |X|_C²=C|L|²+(|z|²+|q|²)/C
for centers Y in an interior box. For C→∞ sufficiently slowly as j→∞ the following hold:
 (i) maximizers are interior, converge in distance to their centers uniformly, and satisfy the upper contact inequality with quadratic remainder |ΔX|_C²;
 (ii) the set of these contacts covers the interior box except for volume tending to zero;
 (iii) at contacts, the complex q and z derivatives of u_j (in this coordinate system) are o(1/C).
Indeed for fixed C any limit of maximizers maximizes the limit penalized function at the limiting center, by the psh upper-limit property and recovery at every point of finite limit value by submeans. That maximizer has the same z,q as its center and, for large C, L arbitrarily close uniformly. For the latter assertion use fixed small balls around center values of L, each containing a point where I is bounded below, with a uniform lower bound by finite covering. Thus take C in a slow diagonal, also with M/C→∞ and η C→0. Differentiating at the maximum gives (iii). In real coordinates scaled to convert the norm to the ordinary Euclidean one, the contact-to-center map is X↦X−∇u_j/2. It is smooth near contacts since f_j does not vanish there. Its derivative at contacts is symmetric nonnegative with trace the real dimension, as u_j is pluriharmonic there. Thus its determinant is ≤1. By change of variables with multiplicities, the contact set has volume at least the volume of the center box. One may use the elementary bound on image volume by the integral of absolute Jacobian, from linear approximation on fine cubes on a neighborhood of the compact contact set. The contacts are compact by the maximum property and continuity away from zeros. Their part outside the box has vanishing volume by (i). This proves (ii).

Retain contacts with |2∂_L u_j|≤G for a fixed large G. In affine (l,z,q) write P for the complex differential at that contact of M^{-1}log|f_j|. Write D=2∂l∂q+η∂z², and V=(P_q,a+ηP_z,P_l). With g(H)=f_j(X+H)e^{−M P·H}/f_j(X) in these affine coordinates, one has
   (∂_V+b_j)g=−Dg/(2M),  b_j=M(2P_l P_q+ηP_z²+2aP_z)/2.
We claim uniformly on a disk |s|≤c_G independent of j,
   M^{-1}log |f_j(X+sV)|=M^{-1}log |f_j(X)|+Re(s P·V)+O_G(1/M).   (4)

For details, use linear scaled increments
 U=√C(Δl−L Δz/2), Z'=Δz/√C, Q'=Δq/√C
at the contact. In these coordinates D has bounded coefficients since η C→0. On a ball of radius c/√C,
          log|g|≤K_G M (|U|²+|Z'|²+|Q'|²).
Indeed ΔL=2U/(√C(z+Δz)), and the remainder from replacing it by its linear part after pairing with the bounded L differential costs O_G(|U Z'|); the phase aLq/2 adds also O(|U Q'|). The asserted estimate follows from the contact quadratic. The scaled length of V is O_G(1/√C) because P_q=a L/2+o(1/C), P_l and P_z are bounded. Thus a fixed s disk stays inside that ball, after shortening it. At zero g=1, ∂g=0, so Cauchy at radius c'/√M gives b_j=O_G(1). All coefficients are constant and commute. As in the characteristic disk argument above, the j'-th Taylor coefficient of e^{b_j s}g(sV) is (−1)^{j'}D^{j'}g(0)/((2M)^{j'}j'!). For 1≤j'≤c' M/C the bound at radius c''√(j'/M) gives modulus ≤K_G'^{j'}, using (2j')!/(j'! j'^{j'})≤2^{j'}. Beyond that cutoff Cauchy on the fixed s circle gives the same form because the cost there is at most exp(K_G'' M/C). On a sufficiently small fixed disk the Taylor sum is within 1/2 of one. This proves (4). The shrinkage of the Gaussian neighborhood does not shorten the disk.

We give the consequence directly. Almost everywhere convergence of the values and gradients, as well as eventual contact at almost every starting point, hold on a further subsequence by the volume assertion. Work on smaller boxes where (4) applies. For almost every fixed \(L\) with \(I_\epsilon(L)>0\) let \(p=2\partial_L I_\epsilon(L)\), and fix \(G_0>|p|+1\) as the derivative cutoff in that calculation. At almost every \((z,q)\) with \(q\) sufficiently small and \(z\) on a smaller disk, the limiting rate is \(>I_\epsilon(L)/2\). At each such starting point the disks (4), shortened by a uniform positive factor depending on \(G_0\), the margins and \(I_\epsilon(L)\), have rate strictly positive throughout for late indices. They therefore avoid the actual graph. In \((L,z,q)\) they converge uniformly on this disk to
\[
 L_s=L,\qquad z_s=z+a_\epsilon s,\qquad
              q_s=q+s(2p+a_\epsilon q)/z .
\]
Indeed the complex derivatives in the affine coordinates tend to
\(P_q=a_\epsilon L/2,\ P_l=(2p+a_\epsilon q)/z\) and \(P_z\) is bounded. The limiting formula follows by the definition of \(V\) in the calculation. If \(p\ne0\), taking an even smaller open disk of starting \(q\)'s about zero gives a simple zero of \(q_s\) inside the fixed disk. Rouché applied to the moving \(q\)-coordinate minus \(q_R\) evaluated along the moving base then forces the forbidden intersection. Almost every starting point in this open set was available. The argument uses countably many boxes and integer cutoffs, so \(2\partial_L I_\epsilon=0\) almost everywhere on \(\{I_\epsilon>0\}\).

On the zero level the weak gradient vanishes almost everywhere too, by absolute continuity of local \(W^{1,1}\) functions on almost every coordinate line and the one-variable derivative at density points of a level. The \(W^{1,1}\) property was proved in the disk calculation, or follows from the locally integrable derivative of the logarithmic potential in one complex dimension. Thus both \(I_\epsilon\) are constant, hence zero by the bounds near zero. Applying the uniform upper limit property at inverse radius zero on the compact in (P), and using the angular truncation error there, contradicts (P). This proves (S).

##### Identification on a whole angular cylinder

We include the estimates from R2416 that apply now with \(L_*=0\) by (S). In this part \(s=d\cdot\omega\), \(M=\max(|W|,|V|)\), and (3) again denotes the measured coefficient bound. Formula numbers (4)–(7) are local.

##### Spherical estimates at weights close to the degree

For complex \(\omega^2=1\) write
\[
                 W=\bar w\cdot\omega,\quad V=w\cdot\omega,\quad
                   s=d\cdot\omega,\qquad W V=1-s^2 .
\]
Use \(\mathscr Y_{jm}\) for orthonormal harmonics with homogeneous harmonic extensions. Write \(l=j-|m|\), and \(M=\max(|W|,|V|)\). We have
\[
 |\mathscr Y_{jm}(\omega)|
      \le C(j+1)^C K_{jl}\, M^{j-l}(1+|s|)^l,\qquad
 K_{jl}\le C_0^j,\quad
   \lim_{\tau\downarrow0}\limsup_{j\to\infty}\max_{l\le\tau j} K_{jl}^{1/j}
                \le1.                                               \tag{4}
\]
One can take \(K_{jl}\) to be the sum of the multinomial coefficients times \(2^{l-2i}\) for counts \(j-l+i,l-2i,i\), \(0\le 2i\le l\). Indeed the null-cone coefficient formula at the end of the regular-wave calculation above takes the indicated extreme-side coefficient of
\((t^2 V/2+t u_0 s-u_0^2 W/2)^j\), or exchanges \(W,V\). Its norm is at least \(2^{-j}/(C(j+1)^C)\) by that formula. In each term pair \(i\) factors of \(W,V\), using \(|WV|\le(1+|s|)^2\). The stated bounds follow since for \(l\le \tau j\) at most \(\tau j\) choices fall outside the most frequent category, with sum bounded by \(2^l\sum_{p\le \tau j}\binom jp 2^p\) for small \(\tau\). Here and below constants can absorb low orders. The same homogeneous bound holds for real \(Y=y-o\) in place of \(\omega\), with \(M=|w\cdot Y|\) and \(1+|s|\) replaced by \(C(1+|Y|)\), by the very same polynomial expansion.

A compact source formula for any realizing wall gives
\[
                   f(\theta)=\int e^{-ik\theta\cdot Y}\,d\mu(Y)
\]
for a finite complex measure on that translated wall. In particular \(j!|f_{jm}|\le C^{j+1}\) by Taylor expansion and orthogonality. The exact projection of the kernel against \(\overline{\mathscr Y_{jm}}\) is
\[
 \frac{4\pi(-ik)^j}{(2j+1)!!}\overline{\mathscr Y_{jm}(Y)}
 \sum_{h\ge0}
       \frac{(-k^2 |Y|^2/2)^h}
            {h!\,\prod_{p=1}^h(2j+2p+1)} .
\]
For example expand the scalar integral \(4\pi\sin(k|Y|)/(k|Y|)\) and apply the conjugate harmonic differential polynomial divided by \((-ik)^j\). Trace freeness leaves on \(|Y|^{2n}\) the multiplier \(2^j n!/(n-j)!\) times \(|Y|^{2n-2j}\) and the harmonic polynomial, giving the formula. The sum is uniformly bounded, and \(j!/(2j+1)!!\le C(j+1)^C 2^{-j}\). Applying the real version of (4) proves the upper bound in (1).

##### What would be accessible beyond the measured length

Use \(L_*=(2/k)\lim_{\tau\downarrow0}\limsup_j\max_{|m|\ge (1-\tau)j}(j!|f_{jm}|)^{1/j}=0\), and fix any \(a_0\in D\). Use a closed smaller disk about \(a_0\) with this strict inequality. For \(r^2=(X-o)^2\ne0,\ \omega=(X-o)/r\), consider the signed spherical series
\[
 \begin{split}
 Q_\epsilon(r,\omega)&=\sum_{j=0}^\infty g_{\epsilon,j}(\omega)
                                             B_{\epsilon,j}(r),\\
 B_{\epsilon,j}(r)&=\sum_{p=0}^j
        \left(\frac{\epsilon i}{2 k r}\right)^p
                    \frac{(j+p)!}{p!(j-p)!},
 \qquad \epsilon=\pm1 .
 \end{split}                                                        \tag{5}
\]
Here \(g_{+,j}\) is the degree \(j\) part of \(-f/(4\pi)\) and \(g_{-,j}\) that of its conjugate on the real sphere. Thus the estimates apply to both signs, including (3) of the single-rate assumption above.

Fix \(M_0>0\) with \(L_* M_0<1\). There is \(\eta_0>0\) such that for large \(R_0\) the series (5) converge normally with
\[
             |Q_\epsilon|\le e^{C R_0}
 \quad\text{if}\quad |r|\ge R_0,\quad M\le M_0 R_0,\quad
                                  1+|s|\le\eta_0 R_0 .              \tag{6}
\]
Constants do not depend on larger \(|r|\). To see this, bound the radial sum by the absolute sum at \(R_0\). The last coefficient there is
\[
               \frac{(2j)!}{j!(2kR_0)^j}
                        \le j!\left(\frac2{k R_0}\right)^j .
\]
The term \(j-h\) relative to it is bounded by \((k R_0)^h/h!\), since each factor \((j-i)/(2j-i)\le1/2\). This gives an extra factor of at most \(e^{kR_0}\). For \(l\le\tau j\) and large \(j\), combine (4) and the definition of \(L_*\) with a small slack in \(L_*\) and in \(K_{jl}^{1/j}\). Taking \(\tau>0\) sufficiently small and \(\eta_0\le M_0\), the remaining factor decays geometrically, since \(L_*M_0<1\). For \(l>\tau j\) use \(j!|f_{jm}|\le C^{j+1}\) and choose \(\eta_0\) sufficiently small so the factor \(\eta_0^{\tau j}\) gives geometric decay even after all fixed exponential costs. This proves (6), with margins when the constants are taken strictly. It also shows the part \(j>B_0 R_0\) is exponentially small for sufficiently large fixed \(B_0\).

When \(1+|s|\) is bounded the bound in (6) improves to \(\exp(o(R_0))\). Indeed keep only \(j\le B_0 R_0\). The radial sum there is at most \(\exp(Cj^2/R_0)\), by \((j+p)!/(j-p)!\le(2j)^{2p}\). Absorb this and the fixed angular costs in an exponential in \(j\). For every \(\delta>0\) the fixed-axis bound gives for these terms, after increasing constants,
\[
                     C_\delta (C\delta)^j
                           \frac{(M_0 R_0)^{|m|}}{|m|!}.
\]
Summing first over \(j\ge |m|\) then over the weights and taking \(\delta\) arbitrarily small proves the improvement.


##### Identification on the prescribed marking

Choose \(M_0\) strictly greater than the supremum of \(1/|a-P|\) on the small offset disk, with \(L_*M_0<1\), shrinking the disk if necessary. In the actual chart
\[
 \begin{split}
     r^2&=2\lambda^2(a-P)-\bar P(a-P-\lambda^2u^2/2),\\
     r W&=2\lambda^2-\bar P,\qquad r V=a-P-\lambda^2u^2/2,\qquad
     r s=\lambda^2 u .
 \end{split}                                                        \tag{7}
\]
Use the root with \(r/\lambda\) close to \(c(a)\) for \(|u|\) small and \(|\lambda|\) large. This changes sign at \(-\lambda\) with \(u,a\) fixed. By (7), (6) holds with margin at \(R_0=|r|\) over this whole chart for sufficiently small \(|u|\).

Write \(\widetilde A_\epsilon=e^{\epsilon ikr}Q_\epsilon(r,\omega)/r\). It gives exactly the same regular sum as \(A_\epsilon\) under reversal of \(\lambda\). Indeed that sum is
\[
           \frac{\epsilon ik}{2\pi}
                    \int_{S^2} g_\epsilon(\theta)
                              e^{\epsilon ik r\theta\cdot\omega}\,d\theta ,
\]
where \(g_\epsilon=\sum_j g_{\epsilon,j}\), by the regular sum identity in the regular-wave calculation above. For one homogeneous harmonic \(H_j\), apply \(H_j(\partial_{X-o})/(\epsilon ik)^j\) to the identity for constants. Trace freeness reduces the differentiation of a radial function to \(H_j(X-o)(r^{-1}\partial_r)^j\). Applied to the two exponentials divided by the signed radius, this gives the polynomials (5) at \((r,\omega)\) and \((-r,-\omega)\). In detail the polynomial for the first term satisfies
\[
       B_{\epsilon,j+1}
          = B_{\epsilon,j}+
            (B'_{\epsilon,j}-(j+1) B_{\epsilon,j}/r)/(\epsilon ik)
\]
by differentiation and direct substitution in (5), and the other term uses the parity of \(H_j\). The integrated series converges by real-sphere convergence of the densities, the two radial series by (6).

Now fix \(a\) in the smaller disk and take \(Z=\lambda y\) with \(y\) in a fixed bounded disk about zero. On this chart \(s\) stays bounded. Both \(r e^{-\epsilon ikr}A_\epsilon\) and \(Q_\epsilon\) are bounded by \(\exp(o(|\lambda|))\), the former by (1) of the single-rate assumption above and \(r=c(a)\lambda+O(1/|\lambda|)\), the latter by the last part of (6). These upper estimates hold in all arguments of \(\lambda\). For fixed \(a,y\), the difference \(E(\lambda,y)\) of these two normalized quantities is holomorphic in an exterior annulus. Equality of the two regular sums gives
\[
                  E(\lambda,y)=e^{-2\epsilon ikr} E(-\lambda,-y).
\]
The second argument changes sign to keep the physical point fixed. On some fixed open sector the difference therefore decays at a strictly positive exponential rate since \(c(a)\ne0\). Its circular log mean would be bounded above by a negative constant times the radius, impossible for a nonzero function by convexity of its circular mean in the log radius. Hence \(E=0\). By holomorphic identity in \(u=y/\lambda\), first at each sufficiently large fixed \(\lambda\), the marked fields equal the spherical formulas on the entire smaller product for small \(|u|\). This identification did not use a path of physical clear lines out of the offset disk.

##### Propagation all the way down the angular radius

For a constant \(C_*>1\), choose it sufficiently large that the hypothesized graph, over a smaller offset disk at large \(|\lambda|\), has \(1<|W|<C_* |r|\) with margin, and \(s\to1\). This follows from (7) and \(r/\lambda\to c(a)\ne0\). Its image lies on common hypersurfaces of
\[
  e^{\epsilon ik r(s-1)}=Q_\epsilon(r,\omega)/r,\qquad
  \omega\ \text{given by } W,\ s,\ V=(1-s^2)/W .                    \tag{8}
\]
Indeed the maps above are local coordinate changes at the points considered. We will show that no such hypersurfaces reach the region
\[
  1\le |W|\le C_*|r|,\qquad |s-1|\le \delta |W|
\]
for a fixed small \(\delta>0\), \(|r|\) large. The proportionality to \(|W|\), rather than \(|r|\), matters here.

Choose constants \(0<\beta<1<L,\ L\beta<1\) and \(\kappa>0\) with \(\kappa C_*<\beta\). Use (6) with \(M_0> 4(L+2)/\kappa\), and choose \(\delta>0\) sufficiently small for its \(\eta_0\) bound below. This is possible because (S) gives \(L_*=0\). All restrictions are taken with margins. In particular (8) is holomorphic on a neighborhood of the entire displayed region for large \(|r|\), by (6) with \(R_0\) the larger of \(\kappa|W|\) and a sufficiently large fixed constant. Here \(|V|\le2\delta+\delta^2|W|\). Bounded \(|W|\) in this region is impossible for simultaneous zeros as \(|r|\to\infty\), since the two left sides multiply to one and the \(Q_\epsilon\) are bounded uniformly by (6).

Suppose there is a sequence of common hypersurface points with
\[
 |r_j|\to\infty,\quad N_j=|W_j|\to\infty,\quad N_j\le C_*|r_j|,
 \qquad |D_j|=\delta N_j,\qquad D_j=s_j-1 .
\]
Consider
\[
 W=\xi W_j,\quad s=1+D_j\xi,\quad
 V=-(2+D_j\xi)D_j/W_j,\qquad |\xi|\le L,\quad |r|\ge\beta |r_j|.
\]
This is holomorphic also at \(\xi=0\), where one uses the unit direction in Cartesian coordinates. With \(R_0=\kappa N_j\), the bounds in (6) hold, since \(M\le (L+2)N_j\) and \(1+|s|\le 2+L\delta N_j\). At simultaneous solutions on this cylinder,
\[
       |r|\le e^{C N_j},\qquad |\Im g|\le C N_j,
          \qquad g=rD_j \xi ,
\]
by the product of the two equations and then each signed equation. A common analytic curve passes through \((r_j,1)\), by restricting a defining factor of the common hypersurface. It cannot restrict identically to zero on a neighborhood, since that would imply both equations on the cylinder identically, contrary to the radius bound. Take the one-dimensional components of the simultaneous analytic set with margins.

On these curves over \(\alpha_j\le|\xi|\le L\), with
\(\alpha_j=e^{-(C+3)N_j},\ D'_j=(2C+2)N_j\), compare
\[
 2\Re\exp((L\beta |r_j| |D_j|\pm g)/D'_j)
             \quad\text{with}\quad
        \frac{\log(L/|\xi|)}{\log(L/\alpha_j)}.
\]
The two expressions on the left are positive. Each is at least one at \(|r|=\beta|r_j|\) and at \(|\xi|=\alpha_j\), using the radius bound at the latter edge. The expression on the right vanishes at \(|\xi|=L\). The lower comparison follows from the minimum principle on the curve normalizations. The part considered is compact by the bounds, and no positive-dimensional compact component can be contained in the open cylinder, by the maximum principle on the coordinates. At \((r_j,1)\) this gives
\[
 |\Re g|\le L\beta |r_j||D_j|+O(N_j\log N_j),\qquad
 |r_j|\le L\beta |r_j|+O_\delta(\log N_j).
\]
Since \(N_j\le C_*|r_j|\), this is impossible. Thus the outer boundary \(|s-1|=\delta |W|\) is free of the common divisor uniformly for large \(|r|\).

Finally fix \(r\) at any one sufficiently large graph point. In the annulus \(1<|W|<C_*|r|\), take the common divisor of (8) restricted **from the three complex coordinates**, in \(|s-1|<\delta |W|\). Its intersection with this fixed \(r\) slice is nonempty by choice and projects properly to the annulus by the just proved boundary exclusion. It has no full \(s\)-fiber since the divisor is closed also across the boundary, which is disjoint from it. Its projection is open by local Weierstrass preparation in \(s\), and closed by properness. Thus the projection includes \(W=2\), already excluded by the bounded-\(|W|\) argument. This contradiction proves that at least one sign has the absolute rate.

For this sign, the layer bound at any \(a\) gives
\[
 |\Re(\epsilon ik c(a)v)|\le
     \max_y \Re\big(\epsilon ik v\sqrt{2(a-w\cdot y)}\big)
\]
for every complex \(v\), by the uniform upper bound from the leading distances, local \(L^1\) convergence and continuity of the two sides. The separating real-linear functionals on the complex plane give both convex-hull inclusions. This finishes the proof.
