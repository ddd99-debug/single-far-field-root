# D2 — exterior-sphere DtN and mixed original-source pairing

Exploratory candidate only. No native submission or accepted status is claimed.
First formula saved 2026-10-13T03:12Z, before the remaining derivation.

Let R contain both original obstacles, z=kR, and let Y_lm be an orthonormal complex spherical-harmonic basis on the unit sphere. Set h_l=h_l^(1). The complete outgoing spherical DtN operator has eigenvalues

\[
 T_RY_{lm}=\lambda_lY_{lm},\qquad
 \lambda_l=k\frac{h_l'(z)}{h_l(z)},\qquad
 \Im\lambda_l=\frac1{kR^2|h_l(z)|^2}>0.
\tag{D2.1}
\]

For the coefficient-one incident plane p=exp(ikd·x), the exact total-field boundary condition is affine:

\[
 \partial_rU=T_R(U|_{S_R})+b_R,\qquad
 (b_R)_{lm}=-\frac{4\pi i^{l+1}\overline{Y_{lm}(d)}}{kR^2h_l(kR)}.
\tag{D2.2}
\]

Derivation: p_lm=4π i^l j_l(kR) overline(Y_lm(d)); use j_l h_l'-j_l' h_l=i/z². There is no division by j_l, so interior Dirichlet resonances have not been deleted. For real z>0, j_l and y_l cannot vanish simultaneously, so h_l is nonzero. The skew-Hermitian DtN form has every angular channel; it is positive but not asserted uniformly coercive on arbitrary Cauchy data.

The next calculation will pair the actual total field with an original-field-derived outgoing test and retain both original walls and all hidden fluid. First unpaid arrow: extraction of a sign-definite constraint from the remaining mixed phase/source term.

## First mixed elimination (saved before frontier deadline)

Use the convention T=partial_d-ik, v=TU=Ts, Jz=p² conjugate(z), delta=d·nu, q=partial_nu U. Then Lv=0, L(JU)=4ik Jv, U=JU=0 on the full original wall, and v=delta q there. On Ω_R=G∩B_R, with the material-outward normal nu,

\[
 4ik\int_{\Omega_R}p^2\overline v^{\,2}
 =\mathcal B_R(JU,v)-\int_\Gamma\delta p^2\overline q^{\,2},
\qquad
 \mathcal B_R(z,v)=\int_{S_R}(\overline v\,\partial_rz-z\partial_r\overline v).
\tag{D2.3}
\]

At the sphere, writing u=U|S_R and a=v|S_R, the EXACT affine-DtN expression is

\[
 \mathcal B_R(JU,v)
 =\int_{S_R}p^2\{\overline a\,\overline{T_Ru+b_R}
       +2ik(d\cdot\theta)\overline a\,\overline u
       -\overline u\,\overline{T_Ra}\}.
\tag{D2.4}
\]

Thus the original coefficient-one source b_R remains even though Tp=0. The remaining volume term is the complex square of the actual source-derived field, not its nonnegative norm.

Let e=JU-U and c=k/(16π²). The outgoing far field of v is A=-ik(1-d·theta)F. The inherited full-own-exterior Green pairing (accepted edce6d1507222d53, proof §2 read) gives

\[
 \mathcal B_R(U,v)=\int_\Gamma\delta|q|^2
 =-2ck\int_{S^2}(1-d\cdot\theta)|F|^2=-\mathrm{Fwd},
\tag{D2.5}
\]

exactly for every enclosing R. Subtracting it from D2.3 gives the sourced mixed elimination

\[
 \mathcal B_R(e,v)
 =\mathrm{Fwd}
  +\int_\Gamma\delta p^2\overline q^{\,2}
  +4ik\int_{\Omega_R}p^2\overline v^{\,2}.
\tag{D2.6}
\]

This separates the measured angular intensity functional from the phase-sensitive wall and volume terms. Both real and imaginary parts are retained. No sign follows for either complex-square term. For a same-data pair, D2.6 is applied to both COMPLETE own exteriors before subtracting; their common unbounded-fluid contributions cancel, while the two actual hidden-fluid fields remain separately in the bounded remainder. This remainder is being developed next.

### Duplication audit at03:17 UTC

A further bearing read of accepted fact 4cd51a75ed22d09d, statement parts5–6 and complete proof §§6–7, shows D2.3–D2.6 and their hidden-fluid difference are ALREADY accepted there. They are retained here only as a sign-checked independent derivation, NOT new progress or a submission candidate. The distinct continuation below is the spherical DtN source functional and its exact radiation-space domain, followed by a second original-field-derived test with the complete reactive cross term retained.
