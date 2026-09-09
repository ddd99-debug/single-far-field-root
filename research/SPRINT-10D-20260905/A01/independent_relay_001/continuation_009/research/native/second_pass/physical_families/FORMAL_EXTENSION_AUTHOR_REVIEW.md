# Bounded author-side review of the formal-extension packet

RH_MODE = RETHLAS_ONLY. Problem id: `relay001/continuation_009_second_pass`.
Reviewer configuration: inherited gpt-6-astra / ultra. This is an independent author-side mathematical review, not the native whole-problem verifier, final nonauthor certification, or an original-target proof.

## Reviewed bytes and scope

The complete initial `FORMAL_EXTENSION_ATTACK.md` was read at SHA256

`d4751ea4df2a88832924d025f40016b2c65b91b3d33456017bf67c49caed39a4`.

That version is now preserved by the author as `versions/FORMAL_EXTENSION_ATTACK.v1.md`, with the same checked hash. After the reviewer raised the differentiation wording issue below, the author clarified the coefficient-class paragraph. Its revised paragraph was reread, and the current target hash is

`0df4261b47058a1e82128178be44b4d324504f231e7c2ec7946f6302130b7566`.

The reviewer did not modify either target version. Review focused on all-degree shell nonresonance, factorial harmonic product and inverse bounds, and the nth-order recursion. The moment-map identity, current-flux sign, and escaping-source example were treated as explicit dependencies already assigned to the other reviewer; the interfaces needed by the recursion were checked here, but this report does not duplicate that review or claim to reconstruct the optional first-order seed.

## Main finding

No unsupported implication was found in the reviewed scoped chain after the wording clarification. The phase argument proves nonresonance in every degree except one, not just below a numerical cutoff. The angular coefficient estimates are strong enough for the stated two-trace extension. The induction proves existence at every finite order with constants allowed to depend on the order. It does not prove convergence, a uniform parameter interval, or a physical fixed-plane counterexample.

## 1. All-degree Hankel phase calculation

The zero locations are correctly parameterized by `a=π+δ_1`, `b=2π+δ_2`, where `tan δ_j−δ_j=jπ` and `0<δ_1<δ_2<π/2`. Thus `π<b−a<3π/2` without numerical root approximations.

For `z=r h_l(r)`, put `W=|z|²` and `L=l(l+1)`. Both z and its conjugate solve `z''+(1−L/r²)z=0` for positive real r. Direct differentiation gives

`W'''+4(1−L/r²)W'+4L W/r³=0`.

With `W=Σc_m r^(−2m)`, the coefficient of `r^(−2m−3)` gives exactly

`c_(m+1)/c_m=(2m+1)(L−m(m+1))/(2(m+1))`.

The finite Hankel polynomial has constant-modulus leading coefficient one, so c_0=1. The recurrence produces positive coefficients through m=l, then terminates. For each m≥1 present in both degrees, c_m strictly increases with l; extra terms are positive. Consequently `r²|h_l|²>r²|h_1|²` for l≥2.

The spherical Wronskian has the sign used in the packet: `j_l y_l'−j_l' y_l=1/r²`. Hence a continuous phase has `α_l'=1/(r²|h_l|²)>0`. The degree-one phase increment is an integer multiple of π because both endpoint Hankel values are purely imaginary. It is positive and less than `b−a<3π/2`, so it is exactly π. Every l≥2 increment lies strictly between zero and π. For l=0, `r²|h_0|²=1`, and its increment is b−a, strictly between π and 3π/2. Therefore only l=1 gives zero determinant. There is no omitted low-degree exception.

For the tail, the comparison factor 16 comes from an upper product factor 4 and lower product factor 1/4 in the fixed-radius asymptotics. Once `16(a/b)^(2l+1)<1/2`,

`|j_l(b)y_l(a)|≥(b/a)^l/[4a(2l+1)]`

and subtraction loses at most one half. The lower bound `|Δ_l|≥(b/a)^l/[8a(2l+1)]` follows with the stated constant. This is an existence-of-threshold statement; it does not claim to have computed a certified threshold, and none is needed for the subsequent finite-constant bounds.

## 2. Factorial harmonic class

Let the input coefficient bounds be `C_i B_i^l/l!`. A product coefficient of degree n only receives contributions from degrees l,j with l+j≥n. The Gaunt coefficient obeys, for example,

`|∫Y_lm Y_jq conjugate(Y_nt)|≤||Y_lm||_∞ ||Y_jq||_2 ||Y_nt||_2≤sqrt((2l+1)/(4π))`.

Summing over m,q costs only polynomial factors in l+j. The exact binomial convolution is

`Σ_(l+j=s) B_1^l B_2^j/(l!j!)=(B_1+B_2)^s/s!`.

To make the final tail estimate explicit, absorb `(1+s)^M` into `C_η(1+η)^s`, put `K=(1+η)(B_1+B_2)`, and use

`Σ_(s≥n) K^s/s!≤e^K K^n/n!`,

because `n!/(n+t)!≤1/t!`. This proves exactly the bound claimed in the packet. All harmonic rearrangements are absolutely convergent, since the original factorial decay dominates their polynomial multiplicities and sup-norm bounds. Conjugation only mixes coefficients within a fixed degree and also costs at most a polynomial factor.

Infinitesimal rotation fields preserve each degree and have polynomial operator norm in the degree, so the revised differentiation claim is correct. Its earlier unqualified wording had an overbroad possible reading: arbitrary smooth-coefficient tangent operators need not preserve the class. For instance, take F=theta_x and `X=φ L_z`, with φ a nonzero smooth bump in a proper patch where theta_y≠0. Then `XF=−φ theta_y` is nonzero but vanishes on an open set, so it is not real analytic and cannot belong to A. The author has explicitly excluded this interpretation. The formal residuals require finite products and radial derivatives, so that wording issue was not a failure of the recursion itself.

## 3. Two-trace inverse estimates and field realization

For large l, division by the determinant contributes at most `C(2l+1)(a/b)^l`. Writing `D_l=(2l−1)!!` and `E_l=(2l+1)D_l`, the y-numerator in A_lm then gives the bound

`C(2l+1)(D_l/l!)(B/b)^l`,

up to harmless fixed factors and the smaller analogous outer term. Since `D_l/l!≤2^l`, this is at most `C H^l`. For B_lm, the j-numerator gives, after cancellation of `2l+1`, at most

`C H^l/(D_l l!)≤C H^l/(l!)²`.

The finitely many l≠1 outside the tail have nonzero determinants by the phase proof and can be absorbed into C,H. At l=1 the specified compatibility and nonzero y_1(a) make the given separate choice valid. No division by j_1(a) or an unexamined exceptional low-order y_l(a) occurs.

The regular spherical wave `j_l(r)Y_lm(theta)` is an entire function of Cartesian variables. Its plane-wave integral annihilates Taylor monomials of degree less than l by harmonic orthogonality. The remaining exponential tail on a fixed complex compact is bounded by `C_K^l/l!`, times harmless polynomial factors after a fixed number of spatial derivatives. Thus geometric coefficients A_lm+iB_lm give convergence on every complex compact.

At a fixed positive r, the outgoing coefficient estimate multiplied by the Hankel growth gives

`H^l D_l/(l!)² · r^(−l−1) ≤ C(2H/r)^l/l!`.

This proves the claimed angular factorial class and convergence. Recurrences give the corresponding finite radial derivative bounds; fixed annuli stay away from r=0. Infinitesimal rotations control all smooth angular seminorms on the sphere. The outgoing designation is justified by the unique exterior Dirichlet solution outside a fixed sphere, whose separated radial coefficients are the Hankel quotients written in the packet. It is not inferred by interchanging an uncontrolled infinite harmonic sum with r→∞.

The decomposition sign also checks: `(A+iB)j−iB(j+iy)=Aj+By`. Consequently the prescribed two traces are attained exactly.

## 4. Finite-order induction

At step n, the lower-order coefficients already cancel all powers below n on the graphs truncated at order n−1. Taylor expansion of the finite field sum on those graphs gives Q_R,n as a finite combination of products of existing graph coefficients and finite radial derivatives. Section 2 and the two-trace lemma therefore place Q_R,n in A. This statement needs no infinite formal summation or uniform bound in n.

The flux/moment-map interface used by the packet is consistent: the flux supplies exactly `Im∫conjugate(Psi)(Q_b,n−τ Q_a,n)=0`, which is the stated five-real-dimensional degree-one hyperplane. Once a real quadratic h with `P_1(Psi h)=L` is provided, setting `f_a,n=h/(τκ_a)` is legitimate because τκ_a is nonzero and real. With f_b,n=0,

`P_1(F_b−τF_a)=−L+P_1(Psi h)=0`.

The two-trace inverse therefore supplies U_n. Adding a graph displacement of order t^n changes the trace at that order only through `∂_rU_0(R)=κ_R Psi`; its effect on t^j U_j for j≥1 starts at order n+1 or higher. Adding t^n U_n changes the order-n trace by U_n(R). Hence the displayed correction cancels exactly the new coefficient and leaves earlier ones unchanged.

For a fixed N, all fields are smooth on a common compact annulus and all graph sums are finite. Ordinary parameter Taylor estimates give O(t^(N+1)) in every smooth angular norm, with the neighborhood and constants allowed to depend on N. Positive small graph radii remain separated and enclose the origin, so the singularity allowed in the outgoing corrections does not enter their exteriors. This validates the theorem precisely as a finite-order/formal extension theorem.

## First unsupported implication and limitations

No unsupported line was located inside the reviewed revised formal theorem under its explicit seed assumptions. The first open implication for the construction route remains the packet's stated one:

`order-by-order auxiliary solvability with constants depending on the order ⇒ a convergent globally entire incident family having exact common zero boundaries`.

The review does not supply that implication, validate the optional nontrivial seed's full upstream chain, or continue the incidence to the target coefficient-one plane. In particular, admitting geometric angular regular-wave coefficients at each fixed order permits entire fields beyond real-direction distribution-Herglotz fields; no prohibited restriction to those fields has been smuggled into the proof.

## Retrieval and provenance

A native theorem-search query for the all-degree determinant claim returned unrelated Bessel-zero results, none of which was imported. Its real response is saved in `logs/relay001/continuation_009_second_pass/physical_families/formal_review_native_search.json`. Primary DLMF sections 10.49, 10.50, and 10.19 were opened. The formulas checked were the finite spherical-Hankel representation and square coefficients (10.49.6, 10.49.17–18), the Wronskian (10.50.1), and fixed-argument large-order asymptotics (10.19.1–2). The latter apply at positive fixed a,b and ν=l+1/2; no large-argument interpretation is used. The core recurrence, coefficient comparisons, factorial estimates, and induction were reconstructed explicitly above.

No computation or numerical certificate was needed for these checks. No whole-problem verifier was called. No candidate bytes or frozen older artifacts were edited by the reviewer. Native secondpass memory records preserve the review findings and the wording countertest.

Terminal verdict: **CHECKPOINT**.
