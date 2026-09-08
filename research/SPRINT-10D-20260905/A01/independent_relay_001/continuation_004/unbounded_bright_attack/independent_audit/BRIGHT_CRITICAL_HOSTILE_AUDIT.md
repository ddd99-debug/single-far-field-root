# Independent hostile audit of the critical bright bridge

Contract A_INDEPENDENT_RELAY_V1_20260908. Completed 2026-09-09.
Independent author-side mathematical audit; no native verifier was called.

## 1. Input binding and conclusion

I read every section of
../BRIGHT_CRITICAL_MOMENT_THEOREM_WORKING.md and independently checked the
identities and limiting arguments described below. The author subsequently
froze the identical bytes as ../BRIGHT_CRITICAL_MOMENT_THEOREM_FROZEN.md.
Local SHA256 calculation confirms that both files have hash

    b46c3f94283705afbf0d12b6fa09d95c144f26091962c9c780adb2a2f9a045d5

No material mathematical defect was found in this scoped candidate.
In particular, the incident-load parity lemma, imaginary double
normalization, exact compatibility bound, real remainder scale, rank-one
branch, and orthogonal-window double-bright case all close as written.

This conclusion is not a native verification result and does not certify
the original unrestricted obstacle problem. The candidate's declared
complete dependencies must accompany any independent combined verification:
the exact synchronous pole-removed screen formulation and uniform disk
estimates, the finite-jet phase classification and its transfer
denominators, and fixed-screen thickening for the final physical-transfer
assertion. I did not rely on a historical PASS label for any step.

## 2. Exact bright blocks, including the double leading shift

The two reflection operations in the candidate are exact symmetries of
the geometry and of the spherical interface multipliers:

* Reflection in \(P=\operatorname{span}(\omega_1,\omega_2)\) distinguishes
  the normal mode from both planar modes.
* Reflection in the plane normal to \(p_-\) swaps the equal windows,
  fixes \(p_+\) and \(n\), and reverses \(p_-\).

Therefore the effective matrix is exactly diagonal in the fixed real
basis \(p_+,p_-,n\). No small off-diagonal term is being multiplied by an
unbounded amplitude and discarded.

For the two atomic limits of \(S e_\pm/\varepsilon^3\), direct evaluation
of the quadratic radiation kernel gives
\[
 \begin{aligned}
 &\kappa^2d_\pm^2
   \big(J_{11}+J_{22}\pm J_{12}\pm J_{21}\big)\\
 &\hspace{1cm}
 =\kappa^2C_*(1\pm q)(J_0\pm J_{12}).
 \end{aligned}
\]
Thus the constants in candidate equation (2.4), including the factor of
two, are correct. Strict positivity follows from the positive harmonic
weights of \(J\) and the nonzero atomic distributions
\(\delta_{\omega_1}\pm\delta_{\omega_2}\).

Both leading bright numerators are nonzero: \(g_1+g_2=0\) or
\(g_1-g_2=0\) would make
\(\operatorname{Im}(\overline{g_1}g_2)=0\). At a critical sign the
denominator divided by \(\varepsilon^3\) tends to zero, whereas the
similarly divided numerator tends to a nonzero value. Hence the
corresponding amplitude tends to infinity. The positive imaginary
denominator is at least \(c\varepsilon^6\), giving
\(|t_\pm|\le C\varepsilon^{-3}\) without locating any finer real shift.

When \(q=0\), both leading shifts coincide, so BOTH components diverge
by this same argument. The proof never assumes that the two exact
denominators coincide, nor that one component remains bounded. Selecting
the larger component for the phase normalization is valid in this case.

For the normal component, \(\|S e_n\|_1=O(\varepsilon^4)\) and the load
\(e_n=O(\varepsilon)\) on the windows give \(M_{nn}=O(\varepsilon^5)\).
Also
\[
 |b_n|=\left|\int e_n\,Sg_R\right|
 \le C\varepsilon\,\|Sg_R\|_1=O(\varepsilon^4).
\]
Since \(\sigma/\varepsilon^3\to s_*<0\), its denominator is bounded
below in modulus by \(c\varepsilon^3\), so \(t_n=O(\varepsilon)\).
This weaker estimate suffices for the proof.

## 3. Independent verification of the incident-load parity lemma

The Wronskian gives
\[
 j_l'h_l^{(1)}-j_lh_l^{(1)\prime}=-i/\beta^2.
\]
Consequently the candidate's degree-\(l\) Legendre coefficient of the
physical closed-sphere derivative is
\[
 G_l=(2l+1)\frac{-i\,i^l k}{\beta^2h_l^{(1)}(\beta)}.
\]
With \(J_l=k/(\beta^2|h_l^{(1)}|^2)\), dividing the coefficient of
\(\operatorname{Im}(\eta g_*)\) by \(J_l\) gives exactly
\[
 (2l+1)\operatorname{Im}
       \big[-i\,\eta\,i^l\overline{h_l^{(1)}(\beta)}\big].
 \tag{3.1}
\]
An equation with \(+J\nu\) changes the overall sign of the prescribed
coefficient of \(\nu\); this has no effect on its magnitude. A fixed
nonzero physical-area factor also has no effect on the contradiction.

Put \(c_l=-i\eta i^l\), \(h_l=j_l+iy_l\). The scalar in (3.1) is
\[
 \operatorname{Im}(c_l\overline h_l)
       =j_l\operatorname{Im}c_l-y_l\operatorname{Re}c_l.
 \tag{3.2}
\]
For even \(l\), \(|\operatorname{Re}c_l|=|\operatorname{Im}\eta|\);
for odd \(l\), it is \(|\operatorname{Re}\eta|\).
Because \(|\eta|=1\), at least one parity has this magnitude at least
\(1/\sqrt2\). On that infinite parity subsequence,
\[
 |\operatorname{Im}(c_l\overline h_l)|
 \ge |y_l|/\sqrt2-|j_l|\ge c|y_l|
\]
for all sufficiently large \(l\). Fixed-argument asymptotics give
\[
 |y_l(\beta)|\sim(2l-1)!!\,\beta^{-l-1},
 \qquad |j_l/y_l|\to0.
\]
The proposed degree-\(l\) block of \(\nu\) is zonal, and its \(L^2\)
norm is at least \(c\sqrt l\,|y_l(\beta)|\), using
\(\|P_l(d\cdot\theta)\|_2^2=4\pi/(2l+1)\). This grows faster than any
power of \(l\).

A distribution on the compact sphere belongs to some negative Sobolev
space and has at most polynomially growing harmonic block norms.
Alternatively its finite-order test-function bound, combined with the
spherical reproducing-kernel derivative estimates, directly gives a
polynomial upper bound. Thus the proposed inverse coefficients cannot
be a distribution.

This verifies the lemma for every distribution, which is stronger than
the finite-atomic radiation correction actually needed later. The
degree-one comparison function cannot affect the large degrees. The
argument does not merely say that a generic complex load has a phase:
it uses an exact even/odd obstruction furnished by the coefficient-one
incident plane.

## 4. Smooth load compactness and the two imaginary normalizations

The estimate \(\|h\|_1\le C\varepsilon^3(1+|t|)\le C\) follows first
from the original complex coercive inverse. Therefore the radiation
terms \(Jh^R,Jh^I\) have bounded norms of every fixed smooth order,
independently of the later normalizations. This avoids circularity.

For \(D_\varepsilon=\max(1,|t^I|)\), the candidate's normalized load is
\[
 \bar f_\varepsilon
 =D_\varepsilon^{-1}\big[
      \operatorname{Im}(\eta g_R)-E_Rt^I+Jh^R\big].
\]
The rotated real measures \(h^R\,dS\) have uniformly bounded total
variation; their limits are real atomic measures at the two fixed
centers. Smooth-kernel convergence therefore gives the claimed
subsequential limits
\[
 \bar f_0=d_0[\operatorname{Im}(\eta_0g_*)+J\nu]-E_*b_0.
\]
If \(d_0=0\), the definition of \(D_\varepsilon\) forces \(|b_0|=1\),
so this is a nonzero degree-one function. If \(d_0>0\), identical
vanishing contradicts the parity lemma after division by \(d_0\).
These limits are analytic, since the closed-sphere incident derivative
and the radiation kernel have superexponentially decreasing harmonic
coefficients.

The compactness argument for a common finite jet order \(J\) is valid.
If no such order existed, one could choose \(\varepsilon_m\to0\) whose
first \(m\) jets at the two centers tend to zero. A smooth convergent
subsequence would have a nonzero analytic limit with every jet zero
at a center. Analytic continuation on the connected sphere contradicts
this. The argument does not require an a priori algebraic rate for the
original imaginary amplitude or its center loads.

The first normalization
\[
 L_\varepsilon=\max_{i,|\alpha|\le J}
    \varepsilon^{|\alpha|}|c_{\varepsilon i\alpha}|
       \ge c\varepsilon^J
\]
makes the rescaled load converge to a nonzero pair of real polynomials
of bounded degree. Taylor remainders have size
\(O(\varepsilon^{J+1}/L_\varepsilon)=O(\varepsilon)\);
fixed derivatives in the rescaled variables obey the same conclusion.
The disk inverse is the real operator with principal part \(2|D|\).
Its polynomial-moment vector cannot vanish, because pairing its
solution with the polynomial load gives a strictly positive energy.

The second normalization is therefore justified:
\[
 N_\varepsilon\ge c'\varepsilon^J,\qquad
 \zeta_\varepsilon
       =\varepsilon^3D_\varepsilon L_\varepsilon N_\varepsilon>0.
\]
After dividing the imaginary physical trace by \(\zeta_\varepsilon\),
the factors \(D_\varepsilon,L_\varepsilon\) cancel exactly. Its test
remainder is
\[
 O(\varepsilon^{J+1}/N_\varepsilon)\|\psi\|_{C^{J+1}}
       =O(\varepsilon)\|\psi\|_{C^{J+1}}.
\]
The displayed jet coefficients have maximum magnitude one. Since the
finite set of derivative-evaluation functionals remains independent
as \(R\to R_*\), every limit is a nonzero real finite jet \(\mu_I\).
The needed bound is in \((C^{J+1})^*\); the proof does not assume a
total-variation bound for this second normalized source.

## 5. The exact resonant scale and the real remainder

The potentially dangerous ratio is controlled by an exact identity,
with no asymptotic error:
\[
 E_R^*h^I=\sigma_Rt^I
 \quad\Longrightarrow\quad
 \frac{\varepsilon^3t^I}{\zeta_\varepsilon}
 =\frac{\varepsilon^3}{\sigma_R}\,
       \nu_\varepsilon^I[E_R].
 \tag{5.1}
\]
Here \(E_R\) is a vector of test functions uniformly bounded in
\(C^{J+1}\), and
\(\varepsilon^3/\sigma_R\to1/s_*\ne0\). Thus the vector \(z_\varepsilon\)
is bounded even if \(\zeta_\varepsilon\) is much smaller than any
previously considered radiation scale.

The real part is normalized independently. Dividing its exact equation
by \(T_\varepsilon\) gives
\[
 C_R(h^R/T_\varepsilon)
 =-E_R(t^R/T_\varepsilon)+O(T_\varepsilon^{-1})
\]
in every smooth norm of the load. The bounded radiation term has already
been established before this division. The constant-load disk limit
therefore gives
\[
 \frac{h^R\,dS}{\varepsilon^3T_\varepsilon}
 \longrightarrow-\kappa\sum_i(E_*a)(\omega_i)\delta_{\omega_i}.
 \tag{5.2}
\]
The sign and the power \(\varepsilon^3\) are correct.

For the real-linear field change
\[
 F=U^R/T_\varepsilon
       +i\,\varepsilon^3U^I/\zeta_\varepsilon,
\]
the two regular remainders are exactly
\[
 P_R^{\rm reg}h^R/T_\varepsilon
       =\varepsilon^3P_R^{\rm reg}\nu_\varepsilon^R,\qquad
 \varepsilon^3P_R^{\rm reg}h^I/\zeta_\varepsilon
       =\varepsilon^3P_R^{\rm reg}\nu_\varepsilon^I.
\]
This verifies the common remainder factor in candidate (8.1).
The map is invertible at each sufficiently small fixed \(\varepsilon\).
No bound for its inverse uniform in \(\varepsilon\) is needed to preserve
zeros. The candidate correctly refrains from asserting that \(F\) is
a new physical scattering field.

## 6. Rank two, rank one, and source support

After fixing the selected bright index along a subsequence,
\[
 a_p=1,\qquad z_p=0.
\]
If \(z\ne0\), these identities imply linear independence of the real
vectors \(a,z\). The normal component of \(z\) need not vanish; nothing
in the finite-jet theorem requires it to lie in \(P\).

The real atomic source (5.2) is nonzero because \(a\in P\setminus\{0\}\)
and the two nonparallel directions span \(P\). At every point carrying
a nonzero real atomic coefficient, \(E_*a\) is nonzero. Therefore that
point is not a zero of the full complex degree-one field
\(Y_0=E_*(a+iz)/(k j_1'(\beta))\).

The imaginary distribution \(i\mu_I\) cannot cancel this real local
distribution: test with real functions in a small neighborhood and
take real parts. Hence the complex source has a nonzero component
away from the zeros of \(Y_0\). This contradicts the exact finite-jet
kernel classification if its phase residual vanished. The proof does
not require the other window center to avoid a polar zero.

When \(z=0\), the finite-jet theorem with independent real and imaginary
vectors is not applicable. The candidate uses the correct separate
argument. \(Y_0\) is real and nonzero, and the phase residual is
\(Y_0T\mu_I\). If it vanished everywhere, continuity would make
\(T\mu_I=0\), since the nonzero set of \(Y_0\) is dense. Eventual
nonvanishing of the multipliers implies that \(\mu_I\) is a finite
harmonic sum and is smooth. Its finite support then forces it to vanish,
contrary to its normalized nonzero jet vector.

This rank-one argument also closes the compactness boundary as
\(z\to0\). The imaginary jet cannot disappear during that limit,
because its normalization is independent of \(z\). Consequently the
continuous phase residual is nonzero at every cluster member, including
the phase-aligned members.

## 7. Fixed annulus and final scope

The normalized real atomic coefficients, imaginary finite-jet
coefficients, \(a_\varepsilon,z_\varepsilon\), and the finite choice of
selected index have compact cluster sets. Kernel convergence in the
required mixed interior/source derivative norms gives convergence of
the residual and a uniform radial derivative bound.

If the sphere supremum of the residual had no positive lower bound,
a subsequence would converge to one of the zero-residual limits just
excluded. Thus the claimed positive lower bound is justified. A
uniform radial Lipschitz bound supplies one fixed annular thickness.
The resonant contribution cancels exactly under phase projection
because \(j_1(kr)\) is real. A first exit of the selected ray from any
sandwiched open domain then supplies the contradiction, without
boundary regularity.

The fixed-screen physical thickening consequence is correctly ordered:
fix the actual aperture parameter first, take the positive minimum of
the original physical field on its nonzero compact segment, and choose
the thickness last. It asserts no uniform thickness rate.

Audit result: no correction requested for the bound input. The proof
establishes its stated critical-bright annular obstruction conditional
on the complete declared mathematical dependencies. Arbitrary moving
walls, non-sandwiched closed domains, and the original equal-data
obstacle problem remain outside this audit's conclusion.
