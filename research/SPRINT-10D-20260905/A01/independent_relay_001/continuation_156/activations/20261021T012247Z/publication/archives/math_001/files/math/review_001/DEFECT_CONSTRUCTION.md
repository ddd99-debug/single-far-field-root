# C156 actual nonzero attempts and their failure boundary

Author research. Selected mechanism: DIRECT finite physical Hankel residual.
No complex \(J\) passed the required contact/connection/nontriviality entry
gate; none was selected or named as if it existed. There is one correction
of the direct argument below, not a sequence of complex-continuation forks.

Use the original quartic, complete real eigenbasis, bilinear rows and the
same candidate \(z_0\) of BLOCK_AND_FORCING.md. Work on the branch where
\(B_Nz_0=c_N\); the low incompatibility itself has not been decided.
Set \(\phi_0=\sum_j(z_0)_j\phi_j\). There are no free density coefficients.

## 1. First attempt: turn two-wall dilation positivity into a defect

For a smooth solution \(u\) of \((\Delta+k^2)u=0\), define the real stress
vector
\[
\mathscr R(u)=2\Re[(x\cdot\nabla\bar u)\nabla u]
-x(|\nabla u|^2-k^2|u|^2).
\]
Direct differentiation, including the mixed derivative terms, gives
\[
\operatorname{div}\mathscr R(u)=-|\nabla u|^2+3k^2|u|^2.       \tag{DC.1}
\]
For a shell Dirichlet eigenfunction, the tangential derivatives vanish on
both walls, so \(\mathscr R(u)\cdot\nu_\Omega=(x\cdot\nu_\Omega)
|\partial_{\nu_\Omega}u|^2\). Integration and the exact energy identity give
\[
\mathscr Q(\phi_0):=
\int_\Sigma(x\cdot\nu_K)|q_{\Sigma,0}|^2-
\int_\Gamma(x\cdot\nu_D)|q_{\Gamma,0}|^2
=2k^2\|\phi_0\|_2^2=2k^2\|z_0\|_2^2>0.                   \tag{DC.2}
\]
The strict sign is tied to **this same** candidate: \(c_{00}\ne0\) forces
\(z_0\ne0\). Thus this attempt really reaches a candidate-specific positive
quantity, not just nonzero behavior somewhere in \(E\).

The attempted next implication was that (DC.2) obstructs equality of the
interior field with the plane. It fails. It has neither furnished a linear
functional of the continued interior field nor proved annihilation of the
plane. In fact the derivative-only quadratic on the prescribed plane is
explicitly strictly positive:
\[
\mathscr Q(p)=k^2(1-\rho^3)
\int_\Sigma(y\cdot\nu_K(y))(d\cdot\nu_K(y))^2\,dS_y>0.       \tag{DC.3}
\]
Here the normal is unchanged by homothety, the area scales by \(\rho^2\),
and the support factor by \(\rho\). Strict star-shapedness makes
\(y\cdot\nu_K>0\). At a support point in direction \(d\), the normal is
\(d\); continuity gives a patch with positive remaining factor. Thus the
integral is positive for every original \(d\).

The full stress identity does not repair the annihilation:
\[
\mathscr R(p)=2k^2(d\cdot x)d,\qquad
\int_{\partial\Omega}\mathscr R(p)\cdot\nu_\Omega
=2k^2|\Omega|>0.                                           \tag{DC.4}
\]
Dropping its non-Dirichlet boundary terms on \(p\) would be an error.
Moreover \(\phi_0\) is a shell field and \(\mathcal H\phi_0\) is an interior
layer field: they cannot be interchanged in (DC.2). Linearizing the quadratic
against \(\phi_0\) does not prove a plane-annihilation identity either.
No \(J(p)=0\) or \(r_{N,M}\ne0\) follows.

This is a failed certificate construction, not a counterexample to A156.
The exact spherical eigenfield in CALIBRATION.md also has positive (DC.2)
and an entire inner layer, so positivity cannot measure a universal
nonremovable singularity.

## 2. One evidence-based correction: retain the wall-polynomial volume terms

The failure above comes from replacing a forcing-sensitive relation by a
quadratic identity common to every shell eigenfield. The correction keeps
the specified Hankel forcing and tests the exact two-wall equations.

Write \(s^2=x\cdot x\) on real space and
\[
P_a(x)=\sum_i x_i^4+a^2s^2-a^4,\qquad a\in\{1,\rho\}.
\]
The outer wall is \(P_1=0\) and the inner wall is \(P_\rho=0\). Exact
subtraction gives
\[
P_1-P_\rho=(1-\rho^2)(s^2-1-\rho^2).                       \tag{DC.5}
\]
For a homogeneous Helmholtz test \(v\) on the closed shell, put
\[
\mathcal C_a v=(12s^2+6a^2)v+
\sum_i(8x_i^3+4a^2x_i)\partial_i v.
\]
The product rule gives \(L(P_a v)=\mathcal C_a v\). The full bilinear
Green identity, with the normals of PE, is
\[
\int_\Gamma q_{\Gamma,0}w-\int_\Sigma q_{\Sigma,0}w
=\int_\Omega\phi_0 Lw.                                    \tag{DC.6}
\]
No complex conjugation belongs in this identity.

Take \(v=t^-_{nm}\). It is smooth on the shell, which stays away from its
center at zero. Define the actual rows
\[
B^\Gamma_{nm}z_0=\int_\Gamma q_{\Gamma,0}v,\quad
B^\Sigma_{nm}z_0=\int_\Sigma q_{\Sigma,0}v,
\]
\[
Q^A_{nm}z_0=\int_A s^2q_{A,0}v\quad(A=\Gamma,\Sigma),\qquad
V^a_{nm}z_0=\int_\Omega\phi_0\mathcal C_a v.
\]
They are all linear expressions in the **same** \(z_0\), from the full
original eigenbasis. In particular \(V^a\) is not a free loading.
Using (DC.5) on each respective wall in (DC.6) yields
\[
(1-\rho^2)[Q^\Gamma_{nm}-(1+\rho^2)B^\Gamma_{nm}]z_0
=V^1_{nm}z_0,                                               \tag{DC.7}
\]
\[
(1-\rho^2)[Q^\Sigma_{nm}-(1+\rho^2)B^\Sigma_{nm}]z_0
=V^\rho_{nm}z_0.                                            \tag{DC.8}
\]
These formulas retain the whole volume, both wall sources, all angular
indices and the exact outgoing Hankel function.

Thus an appended physical forcing defect has the exact expression
\[
r_{nm}=B^\Gamma_{nm}z_0-c_{nm}
=\frac{Q^\Gamma_{nm}z_0-(1-\rho^2)^{-1}V^1_{nm}z_0}
       {1+\rho^2}-c_{nm}.                                  \tag{DC.9}
\]
Equation (DC.9) binds the correction to the required candidate. It does
not assert that its right side is nonzero.

## 3. Why subtracting the two wall equations gives no new row

For every \(\phi\in E\), (DC.6) with \(w=v\) gives
\(B^\Gamma_{nm}=B^\Sigma_{nm}\). Further,
\[
\mathcal C_1v-\mathcal C_\rho v=(1-\rho^2)(6v+4x\cdot\nabla v),
\qquad L(s^2v)=6v+4x\cdot\nabla v.
\]
Consequently subtracting (DC.8) from (DC.7) gives exactly
\[
(Q^\Gamma_{nm}-Q^\Sigma_{nm})z_0
=\int_\Omega\phi_0(6v+4x\cdot\nabla v),                    \tag{DC.10}
\]
which is (DC.6) with \(w=s^2v\). There is no new forcing row after that
elimination. This is a precise redundancy of this wall-polynomial pair;
it does not say all conceivable physical Hankel tests are redundant.

For a full Riesz cluster off \(k^2\), the right sides of (DC.7) and
(DC.8) have the additional terms \(\int_\Omega fP_1v\) and
\(\int_\Omega fP_\rho v\), respectively, with
\(f=(H_{\rm cl}-k^2I)z\) interpreted in the cluster frame.
The unweighted row difference is \(\int_\Omega fv\); the weighted one is
\(\int_\Omega\phi L(s^2v)+\int_\Omega fs^2v\).
The same subtraction remains valid only with all these terms retained.

## 4. Actual nonzero estimate attempted after the correction

The weight \(1+\rho^2-s^2\) is strictly positive on \(\Gamma\).
One might try to use \(s^2\le\rho^2R_{\max}^2<1+\rho^2\) to dominate
\(Q^\Gamma z_0\) by a strict multiple of \(B^\Gamma z_0\), leaving a
nonzero plane forcing in (DC.9). This step is not justified: both are
oscillatory **bilinear** moments, and \(q_{\Gamma,0}\) is generally complex.
A pointwise weight inequality bounds the integral of absolute values; it
does not bound the absolute value of one signed moment by another.
No positivity theorem for these moments on the full surviving \(E\) is
available in the read dependencies.

Retaining the volume term is decisive as well. Put
\(a=\rho r_*>0\), \(S=R_{\max}\), and \(D_n=(2n-1)!!\).
The exact finite Hankel polynomial gives, uniformly for real \(s\le S\),
\(|H_n(ks)|\le e^{kS}\), \(|H'_n(ks)|\le2e^{kS}\).
The complete harmonic addition identities give
\[
\|v_n(x)\|_{\ell_m^2}\le
e^{kS}a^{-n-1}\sqrt{(2n+1)/(4\pi)},
\]
\[
\|\nabla v_n(x)\|_{\ell_m^2(\mathbb C^3)}\le
C(k,S,a)(n+1)a^{-n-2}\sqrt{2n+1}.                           \tag{DC.11}
\]
For the angular part use
\(\sum_m|\nabla_SY_{nm}|^2=n(n+1)(2n+1)/(4\pi)\); the radial derivative
is bounded by differentiating \(s^{-n-1}H_n(ks)\).
For the fixed candidate its smooth traces have finite \(L^2\) norms.
Cauchy–Schwarz therefore proves only bounds of the form
\[
\|Q^\Gamma_nz_0\|+\|V^1_nz_0\|
\le C(\rho,k,z_0)(n+1)\sqrt{2n+1}\,a^{-n-2}.                \tag{DC.12}
\]
In contrast, the exact nonzero forcing row is
\[
\|c_n\|=\sqrt{4\pi(2n+1)}\frac{k^n}{D_n}>0.                \tag{DC.13}
\]
The upper envelope in (DC.12), divided by (DC.13), has the factor
\(D_n/(ka)^n\), which grows faster than every fixed exponential.
Indeed consecutive ratios of that factor are \((2n+1)/(ka)\).
These estimates therefore do not establish a useful small upper bound
relative to the actual forcing, nor any signed lower bound for (DC.9).
This is an insufficiency of the obtained bounds, not a lower bound for
the actual rows and not evidence of a collision.

We have neither evaluated a surviving exact block nor bounded the
correlated difference in (DC.9) away from \((1+\rho^2)c_n\).
The correction consequently ends without a nonzero certificate. Its
volume terms cannot be discarded, replaced by free coefficients, or
absorbed into an added nonzero hypothesis.

## 5. Scope and reproduction

The result of this research is the displayed failure analysis and the
exact same-candidate volume identity, not new physical exclusion.
The Rellich and Green formulas are standard tools; their reconstruction
and spherical calibration are not counted as main-target progress.
`scripts/exact_checks.py` checks the polynomial and radial identities with
exact rational arithmetic, and `logs/exact_checks.log` retains its output.
Those checks do not verify the analytic proof or A156.

The sole first open arrow is still: from the original complete-block and
plane constraints, prove \(B_{(N,M]}z_0-c_{(N,M]}\ne0\) for an actual finite
\(M>N\) in the claimed surviving parameter range (or prove low-block
incompatibility). No mature full-target proof has been assembled.
