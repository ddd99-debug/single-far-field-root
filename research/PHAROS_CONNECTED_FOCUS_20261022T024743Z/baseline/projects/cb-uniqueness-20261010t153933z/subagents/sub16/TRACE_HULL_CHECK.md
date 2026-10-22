# MAIN01 actual trace hull — bounded mathematical advice

**Status:** exposed-author mathematical ADVICE by native helper `sub16`, not a fact, native acceptance, blind reconstruction, novelty assessment, or either fresh final review. No submission, computation, external message, or Git operation was performed, and no additional helper/model actor was launched. This check is confined to MAIN01 sections 1–4 and the conditional consumer in section 5. The actual-wall coupling/analytic-entrance question and the N source question were not investigated.

**Assessment:** I find no substantive mathematical obstruction in sections 1–4 under their stated hypotheses. The physical PDE supplies exactly the whole `|m|` projections. The use of central differences correctly avoids assuming that individual rotations preserve the trace hull. The factorial estimates are valid with constants independent of derivative order. Section 5's conditional consumer uses no additional spectral symmetry of the hull.

Two presentation details should be made explicit: use a complex pairing linear in the shifted function, and define a safe box with compact angular closure in a slightly larger actual-fluid box. The quantifier **every nonempty open arc**, already present in MAIN01, must remain; a bound on just one fixed arc is insufficient for this argument. The producer still owes that bound and mean exclusion. This advice establishes neither of them.

## 1. Compact reconstruction of the block argument

Let `T=R/(2pi Z)`, `H=L2(T,dtheta)`, and fix the convention

\[
\langle f,\psi\rangle=\int_{\mathbb T} f(\theta)\overline{\psi(\theta)}\,d\theta.
\]

Let `V` be a nonempty open meridian rectangle with `rho>0`. Each member `u` of the family is an actual smooth Helmholtz solution on the **whole** physical product `V x T`, and each angular trace is real analytic. Joint real analyticity assumed in MAIN01 is more than sufficient. Set

\[
M=\overline{\operatorname{span}_{\mathbb C}\{u(b,\cdot):b\in V,\ u\in\mathcal F\}}^{\,H}.
\]

For each fixed `u`, the map `b -> u(b,.)` is smooth into `H`: on a compact meridian neighborhood the full angular circle is compact, so all derivatives are uniformly bounded and differentiation under the integral is legitimate. Finite meridian differences are finite linear combinations of generating traces. Their limits therefore put every meridian derivative at every interior `b` in the closed space `M`. The family itself need not be closed under differentiation.

In physical cylindrical coordinates the equation gives

\[
\partial_\theta^2u=Bu,\qquad
B=-\rho^2(\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2+k^2).
\]

Since `B` has no angular dependence, it commutes with `partial_theta`. Thus

\[
\partial_\theta^{2j}u=B^ju\quad(j\geq0),
\]

and `partial_theta^(2j)u(b,.)` belongs to `M`. Here `B^j` means genuine operator composition, including derivatives of its coefficients; it is not obtained by commuting `rho^2` through the meridian differential operator. Only derivatives of the generators have been asserted to lie in `M`; no everywhere-defined unbounded operator on `M` is being assumed.

Fix one generating trace `f` and `psi in M-perp`. A real-analytic periodic function on the compact circle extends holomorphically to some strip `|Im z|<delta`. Its periodic local extensions agree on overlaps, and compactness supplies a positive uniform strip width for this one trace. No common width over the family or over `b` is needed. Hence

\[
A(t)=\left\langle\frac{f(\cdot+t)+f(\cdot-t)}2,\psi\right\rangle
\]

is holomorphic in such a strip. The bounded linear functional in the first argument preserves holomorphy. All even derivatives at zero vanish by the preceding paragraph; all odd derivatives vanish because `A` is even. The identity theorem gives `A(t)=0` for all real `t`.

Write `e_n=(2pi)^(-1/2) exp(in theta)`, `f_n=<f,e_n>` and `psi_n=<psi,e_n>`. On the real axis,

\[
A(t)=f_0\overline{\psi_0}
 +\sum_{m\geq1}\bigl(f_m\overline{\psi_m}
                       +f_{-m}\overline{\psi_{-m}}\bigr)\cos(mt).
\]

The coefficient products are absolutely summable by Cauchy–Schwarz, so extracting cosine coefficients is justified directly. The constant coefficient is `<Pi_0 f,psi>`, and the coefficient of `cos(mt)` is `<Pi_m f,psi>`. There is no sign separation or missing factor of two. All these coefficients vanish, so `Pi_m f in M`. Boundedness of each projection extends this to all finite linear combinations and then all of `M`:

\[
\Pi_mM\subset M,\qquad
M=\mathop{\bigoplus}_{m\geq0}^{\perp}
  (M\cap\operatorname{ran}\Pi_m).
\]

The zero block has dimension at most one, and every positive block at most two. A one-dimensional positive block can have an arbitrary complex ratio between its two signs. Neither complex conjugation nor individual rotations need preserve it. With an inner-product convention conjugate-linear in its first argument, write the displayed integral explicitly or reverse the pairing; the written holomorphy assertion then has no convention ambiguity.

There is also an important analytic-vector distinction: angular analyticity gives the factorial bounds appropriate to the translation generator, or to `sqrt(-partial_theta^2)`. It need not make `f` an analytic vector for `-partial_theta^2` itself with `j!` bounds on its `j`-th power. The cosine-translation argument uses `(2j)!` and is valid; a direct analytic-vector theorem for the squared generator would require an additional justification.

## 2. Compact reconstruction of analytic recovery

Assume that for every nonempty open arc `J` there is one finite constant `C_J` with

\[
\|g\|_H\leq C_J\|g\|_{L^2(J)}
\tag{Obs}
\]

for **all finite complex linear combinations** of the original traces. Restriction is a bounded map on `H`, so taking limits extends this estimate to all `g in M`, with the same constant. Its image `R_J M` is closed: if `R_J g_n` is Cauchy, `(Obs)` makes `g_n` Cauchy in the closed space `M`, and the limit restricts to the prescribed limit.

Every bounded multiplier scalar on each `|m|` block preserves `M`, by finite partial sums and closedness. In particular

\[
D_h=2I-T_h-T_{-h},\qquad
\widehat{D_hg}(n)=(2-2\cos(nh))\widehat g(n)
\]

preserves `M`, and so does each finite power `D_h^j`. This does not require `T_h M subset M`.

Suppose `f in M` agrees almost everywhere on an open arc `I` with a real-analytic function `q`. Choose closed arcs `I_0 compactly inside I_1 compactly inside I`, both with nonempty interior. Apply `(Obs)` on `J=int(I_0)`; endpoints have measure zero. There are `A,R>0`, independent of the order, such that

\[
\sup_{I_1}|q^{(n)}|\leq A n!R^{-n}\quad(n\geq0).
\]

For `h != 0`, let `K_h(s)=(|h|-|s|)_+`. On an interval where the shifts are allowed,

\[
D_hq(\theta)=-\int K_h(s)q''(\theta+s)\,ds.
\]

The kernel has support `[-|h|,|h|]` and mass `|h|^2`. For `j>=1`, iterating gives

\[
D_h^jq(\theta)=(-1)^j\int K_h^{*j}(s)q^{(2j)}(\theta+s)\,ds,
\]

whose kernel has support `[-j|h|,j|h|]` and mass `|h|^(2j)`. For each fixed `j`, choose `h` small enough that this support stays in `I_1` when based at `I_0`. The finite shifted sum defining `D_h^jf` agrees with that for `q` almost everywhere on `I_0`; a finite union of shifted null sets causes no difficulty. Therefore

\[
\|D_h^jf\|_H
\leq C_J|I_0|^{1/2}A|h|^{2j}(2j)!R^{-2j}.
\tag{1}
\]

The case `j=0` follows directly from `(Obs)` and `f=q` on `I_0`. There is no extra `2^j` or `j!` from the central differences. The permitted `h` may shrink with `j`, while the constants in (1) do not.

Set `K=C_J|I_0|^(1/2)A`. Divide (1) by `|h|^(2j)`, square and use Parseval. For each Fourier frequency,

\[
\frac{2-2\cos(nh)}{h^2}\longrightarrow n^2.
\]

Fatou's lemma gives

\[
\sum_{n\in\mathbb Z}|n|^{4j}|f_n|^2
\leq K^2((2j)!)^2R^{-4j}.
\]

Thus the weak derivative of order `2j` exists in `H`, and

\[
\|f^{(2j)}\|_H\leq K(2j)!R^{-2j}.
\tag{2}
\]

Fourier Cauchy–Schwarz gives, with the zero frequency harmless,

\[
\|f^{(2j+1)}\|_H^2
\leq\|f^{(2j)}\|_H\|f^{(2j+2)}\|_H.
\]

Consequently

\[
\|f^{(2j+1)}\|_H
\leq K\sqrt{\frac{2j+2}{2j+1}}(2j+1)!R^{-(2j+1)}
\leq\sqrt2K(2j+1)!R^{-(2j+1)}.
\tag{3}
\]

All Sobolev orders are now finite, yielding a smooth periodic representative. The one-dimensional Sobolev inequality applied to `f^(n)` and the adjacent bounds (2)–(3) gives

\[
\|f^{(n)}\|_\infty
\leq C_S\sqrt2K n!R^{-n}(1+(n+1)/R)
\leq A' n!(R/2)^{-n},
\]

where `A'=C_S sqrt(2)K(1+1/R)` works because `n+1<=2^n`. Taylor's remainder proves real analyticity at every point of the circle. The proof gives existence of a positive radius; it asserts no uniform radius over different local analytic data or varying hulls.

## 3. Domain and quantifier audit

The following interfaces must not be silently weakened.

- **Actual whole-circle traces on a meridian-open set.** The physical PDE and meridian difference quotients are used on `V x T` with `rho>0`. A germ on a short angular arc, a lone meridian point, or compatible but unproved-convergent formal columns does not supply this argument. A rectangle is convenient, not essential; the local full-circle product is what matters.
- **Physical angular coordinate.** The equation separating `partial_theta^2` from the meridian operator must hold in the actual Euclidean rotation coordinate. A joint angular/transverse shear does not inherit that assertion without a new argument. The axis and angular origin are fixed throughout; angular lifts may differ by a full period.
- **Actual analytic angular generators.** Smoothness suffices for meridian differentiation but does not justify inferring an analytic function is zero from its zero Taylor series. MAIN01 has genuine interior analyticity, so this step is paid. No uniform strip over all generators is required.
- **One closed complex linear space and all finite sums.** The same `M` must contain all relevant meridian traces. The estimate must allow arbitrary complex coefficients and arbitrary finite-sum length, with one `C_J` for the whole span. Uniform estimates for the separate Fourier generators, for example, plainly do not give the estimate for their sums. A field-dependent or meridian-dependent space cannot simply replace this common `M` in the continuation argument.
- **All arcs needed by the continuation.** Recovery on a given analytic arc uses an estimate on a strictly interior subarc. Propagation uses estimates on the various safe arcs met in the actual fluid. MAIN01's every-arc hypothesis is sufficient. A single fixed observation arc cannot replace it in this proof when rotations need not preserve `M`.
- **Uniform-in-order local analytic bounds.** The fixed nested arcs supply one pair `A,R` for all derivative orders. The difference step depends on the order; the observation and factorial constants do not. Odd derivatives need only exist in `H`; the argument never requires them to lie in `M`.
- **Safe boxes with a genuine compact margin.** For the Banach-valued analytic argument, choose a lifted angular interval of length less than `2pi` whose closure, together with each compact meridian neighborhood under consideration, lies in a slightly larger physical box contained in `G`. Bare containment of an open product without this angular margin is not by itself the compactness justification written in MAIN01. Such smaller boxes always exist at interior points, so this is a formulation repair, not a new geometric hypothesis on the obstacle.
- **The physical consumer remains conditional.** The actual connected exterior, the starting full-circle product, mean exclusion, the unit plane wave, and the outgoing character of `s=U-p` must all be supplied. Properness of `M`, its block decomposition, or compatibility of formal kernel columns gives neither `(Obs)` nor mean exclusion.

A small functional example shows why the all-arc quantifier is substantial. For an integer `N>=1`, let

\[
M_N=\overline{\operatorname{span}_{\mathbb C}
\{\cos(jN\theta):j\geq1\}}^{\,L^2(\mathbb T)}.
\]

This is a block-invariant space with no zero block. Its functions are even, `2pi/N` periodic and mean zero. Reflection and periodicity give, for the **single** arc `I_N=(0,pi/N)`,

\[
\|g\|_{L^2(\mathbb T)}^2=2N\|g\|_{L^2(I_N)}^2\quad(g\in M_N).
\]

But `f_N(theta)=dist(N theta,2pi Z)-pi/2` belongs to `M_N`, equals the analytic affine function `N theta-pi/2` on `I_N`, and has corners on the circle. Thus a single fixed-arc bound—even with block invariance and mean exclusion—does not imply the claimed global analytic recovery. This is only a logical test of weakened hypotheses, not a physical obstacle pair or a new construction route. MAIN01 explicitly assumes all arcs and is unaffected.

## 4. Brief audit of the safe-box and full-source consumer

In a safe box `W x I` chosen with the compact margin above, the physical solution is jointly real analytic. Finite covers of compact subproducts give uniform meridian factorial bounds, hence an analytic map `b -> U(b,.)|I` into `L2(I)`. By `(Obs)`, `R_I M` is closed. Pairing that map with any vector orthogonal to `R_I M` gives a scalar real-analytic function of `b`; vanishing on a nonempty meridian-open set forces vanishing on connected `W`. Thus membership propagates across one meridian box.

At a limit of good points, intersect a new safe box `W x I` with a good box in a product `O x K`. For each `b in O`, the old representative in `M` agrees with actual `U` on an arc and is analytic on its entire circle by section 2 of this advice. It and `U(b,.)` agree on `K`, so angular analytic uniqueness extends equality through the new connected arc `I`. The meridian closed-image argument then extends membership through all of `W`. No rotation of `M`, comparison with a conjugate field, or solution of a PDE in a blocked angle occurs here.

The good set is therefore nonempty, open and relatively closed in `G` minus the axis. This latter set is connected: any path can be covered by a finite chain of interior balls; each ball with a line removed is path connected, and overlapping balls have overlap points off the line. At any actual full circular orbit, one good local representative agrees with the physical analytic trace on an interval, hence on the whole circle. In particular all far-exterior circular traces lie in `M`.

If `Pi_0 M=0`, the actual rotational mean of `U` vanishes on an open neighborhood of infinity. Differentiating that smooth identity also kills its radial derivative. On a large sphere centered at an axis point `o`, the exact identity is

\[
(\partial_L-\Lambda_{\rm out})U
=(\partial_L-\Lambda_{\rm out})p,
\]

because **the scattered field** `U-p` is outgoing. The complete outgoing spherical DtN operator has multipliers `k h_l^(1)'(kL)/h_l^(1)(kL)` on every degree and commutes with physical axial rotations. Positive real arguments are not Hankel zeros, by the real `j_l,y_l` Wronskian. This symmetry belongs to the outgoing spherical operator; no corresponding symmetry of `M` is required.

The degree-zero coefficient on the left is zero. The exact coefficient on the right is

\[
\sqrt{4\pi}e^{ik o\cdot d}
k\left[j_0'(kL)-\frac{h_0^{(1)\prime}(kL)}{h_0^{(1)}(kL)}j_0(kL)\right]
=\frac{\sqrt{4\pi}}{L}e^{ik o\cdot d-ikL}\ne0.
\]

Indeed `h_0'/h_0=i-1/t` and `j_0=sin(t)/t`, so the bracket is `exp(-it)/t`. This includes axial incidence and retains the unit amplitude and coordinate phase. Taking the degree-zero consequence of the **full** physical Cauchy identity is legitimate; it does not replace the outgoing field by finitely many modes. The contradiction is therefore valid conditional on the producer inputs already listed.

## 5. Actual reading and evidence binding

All paths below are relative to `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z` unless noted otherwise.

- Read `PROBLEM.md` in full. Read the operator-language/preference portion of `OPERATOR.md`; the first tool output was truncated, so no full reread of its historical notes is claimed.
- Read `stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md` and `control/TRACE_HULL_ADVICE_TASK.md` in full.
- Read `stages/20261012T061036Z/materials/task_packet/NEXT_TASK.md` and `NEXT_TASK_ADDENDUM.md` in full after separate, untruncated reads. These did not launch or extend a stage.
- Read **all** of `stages/20261012T061036Z/math-main/MAIN_01_ACTUAL_TRACE_SPECTRAL_HULL.md`, including sections 5–6 and provenance. Checked source SHA-256: `ca0fd6eebc7fa13c05c320c2d0b2c5bae32522e85ba160642f17b5fa251a026e`.
- Read the complete `stages/20261012T061036Z/materials/ROLE_SOURCE_INDEX.json` to identify the C076 fixed source.
- Read C076 `SUBMITTED_PROOF.md` **sections 2 and 3 (lines 47–91), and section 6 (lines 140–166), in full**. Source: `stages/20261012T061036Z/materials/fixed_sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/SUBMITTED_PROOF.md`. Full-file SHA-256 checked against the role index: `fb5896c32a9b9c28fa7b926adf886c782599e5f99a4e136fe35fe9e24510feeb`. Other sections were not read for this advice; a heading scan is not counted as reading their proofs. Neither appendix nor the separate C076 statement is claimed as read.
- No native fact was fetched, submitted, accepted, or used as a newly checked predecessor. C076 is the identified historical consumer source; the transfer at the requested conditional scope is reconstructed above. The actual two-wall entrance and spectral producer were expressly outside this check.

The early partial findings were saved at `subagents/sub16/TRACE_HULL_CHECK.partial.md` and initially copied to the stage advice path at 06:43 UTC. The full advice is saved at both `stages/20261012T061036Z/advice/TRACE_HULL_CHECK.md` and `subagents/sub16/TRACE_HULL_CHECK.md`. Any shared-memory entry is labelled exposed, unverified advice and points to this exact evidence path.
