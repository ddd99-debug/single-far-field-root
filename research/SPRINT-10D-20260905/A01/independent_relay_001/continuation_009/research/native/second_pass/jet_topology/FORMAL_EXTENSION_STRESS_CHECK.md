# Stress-check of the fresh root finite-order extension

RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra. This is a check of the root's
new formulas, not a reconstruction of the supplied first-order construction.
Original-target terminal verdict remains **CHECKPOINT**.

## 1. Exact real quadratic moment map

Let e=(1,i,0), Psi=e dot theta, and h(theta)=theta^T A theta for a real
symmetric 3 by 3 matrix A. The sphere fourth moment identity gives

\[
 P_1(\Psi h)=c\cdot\theta,
 \qquad c={[(\operatorname{tr}A)I+2A]e\over5}.
\]

Indeed the coefficient of theta_j is 3/(4pi) times the integral of
theta_j Psi h, and integral theta_i theta_j theta_a theta_b is
(4pi/15)(delta_ij delta_ab+delta_ia delta_jb+delta_ib delta_ja).

Put M=[(tr A)I+2A]/5. Then
c_x=M_xx+i M_xy, c_y=M_xy+i M_yy, c_z=M_xz+i M_yz. Thus the image is exactly
the real five-dimensional subspace

\[
 \operatorname{Im}(c_x-i c_y)=0.
\]

Conversely prescribe those five entries of M from c, put M_zz=0, and set
A=(5M-(tr M)I)/2. Since tr A=tr M, this returns the required M. The formula
therefore solves every compatible degree-one residual using real quadratic h.

## 2. Flux compatibility and signs

Assume lower-order total fields solve Helmholtz in a neighborhood of the
closed base shell, and the real moved graphs make all boundary coefficients
below order n vanish. The finite truncated total field still solves Helmholtz
exactly, by linearity. With its unknown order-n field and graph coefficients
temporarily set to zero, write its moved-boundary trace as t^n Q_R+O(t^(n+1)).
The radial derivative at order zero is kappa_R Psi.

The outward flux current is Im(conjugate(U) partial_n U). On the outer
boundary its order-n coefficient is
-b^2 kappa_b Im integral conjugate(Psi) Q_b. On the inner boundary the shell
normal reverses sign, giving
+a^2 kappa_a Im integral conjugate(Psi) Q_a. Corrections to normals, area and
the normal derivative multiply a trace already of order n and contribute only
at order n+1. Divergence of the current is zero, so

\[
 b^2\kappa_b\operatorname{Im}\!\int\bar\Psi Q_b
 =a^2\kappa_a\operatorname{Im}\!\int\bar\Psi Q_a.
\]

With tau=a^2 kappa_a/(b^2 kappa_b), this is precisely the compatibility of
P1(Q_b-tau Q_a)=c dot theta, because
integral conjugate(Psi)(c dot theta)=(4pi/3)(c_x-i c_y).

Choose h as above, f_b=0 and f_a=h/(tau kappa_a). For
F_R=-Q_R-kappa_R Psi f_R one has

\[
 P_1(F_b-\tau F_a)
 =-P_1(Q_b-\tau Q_a)+P_1(\Psi h)=0.
\]

All signs in the root proposal therefore check. This check assumes the actual
lower-order boundary cancellation and Helmholtz neighborhood hypotheses; it
does not infer them from a formal verbal description.

## 3. Coefficient-class issue in finite-order induction

At each fixed order, finite products, finitely many spatial derivatives, and
finite sums can preserve a factorial angular coefficient class with a changed
geometric constant. In the supplied axis-dependent setting, one way to make
this precise is to retain finite azimuthal support and entire functions of
theta_z with finite exponential type; each finite product stays in that class.
Real conjugation acts by reflection of the entire coefficients and also
preserves the class. The degree-one correction above is polynomial.

This is a plausible route for the root's finite-order induction, but no
constant uniform in the order n follows. The all-degree shell determinant and
normal-derivative coefficient estimates must still be stated exactly at the
inductive step. This note does not independently audit their supplied upstream
proofs or certify a convergent infinite-order construction.

## 4. Exact moving-source countertest to a common analytic radius

Fix the original k>0 and d in S2. For x real write z=x dot d and choose the
branch near t=0 of

\[
 s(t,x)=\sqrt{1+2tz+t^2|x|^2},\qquad
 F(t,x)={\exp(ik(s(t,x)-1)/t)\over s(t,x)}.
\]

The removable value is F(0,x)=exp(ikz). On each fixed compact of real x this
is analytic for sufficiently small t, with the size of the neighborhood
depending on the compact. Expansion of the square root and exponential shows
that every Taylor coefficient is a finite polynomial in x times exp(ikz).

For positive real t, s=t|x+d/t|, hence

\[
 F(t,x)=e^{-ik/t}{e^{ik|x+d/t|}\over t|x+d/t|}.
\]

Away from x=-d/t this solves the Helmholtz equation; the radial identity
(Delta+k^2)(e^{ikr}/r)=0 for r>0 verifies it directly. Differentiation at t=0
on each compact proves that every Taylor coefficient is a global Helmholtz
solution. Being polynomial times a plane, each coefficient is entire and
tempered, hence distribution-Herglotz by the elementary range argument.

Nevertheless these coefficients have no common positive parameter radius in
C-infinity-loc(R3). Along x=z d, the analytic branch has s=1+tz near zero,
and therefore

\[
 F(t,zd)={e^{ikz}\over1+tz}
        =e^{ikz}\sum_{n\ge0}(-z)^n t^n.
\]

At z=-R the scalar Taylor radius is exactly 1/R. A single radius for
convergence in all local smooth seminorms would have to be at most 1/R for
every R>0, which is impossible. Equivalently the genuine positive-t fields
have a point source at -d/t that approaches infinity as t tends to zero.

Thus even distribution-Herglotz membership of every formal coefficient cannot
replace the missing common-radius or uniform-order majorant. This is an
auxiliary countertest; it does not give sound-soft obstacles or equal data.
It excludes a convergent Taylor or real-analytic realization on a common
parameter neighborhood. It does not exclude a merely C-infinity family with
the same jets; a smooth realization may have a nonzero flat remainder.

## 5. Dependency and reproducibility boundary

The moment-map proof uses only sphere second/fourth moments; the flux proof
uses the exact divergence identity and the explicitly stated lower-order
cancellations. The moving-source example is verified by its displayed radial
formula and one-dimensional restriction. No numerical calculation, imported
paper theorem, or whole-problem verifier was used. A native theorem search was
run for grounding; no result was needed as a proof premise.

First open arrow remains the passage from auxiliary formal/local constructions
to an exact physical pair satisfying all original conditions. The moving-source
example identifies a specific failure of the proposed convergence shortcut.
