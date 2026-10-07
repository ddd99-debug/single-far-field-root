# Actual nonlinear finite-source test and its limits

AUTHOR_ONLY. This note records the equations actually executed; no finite projection is accepted as a physical zero. The original Goal is unchanged. No old local existence verdict is invoked as a premise of a numerical result.

## Base and complete incidence

Set k=1 and d=e_z by scaling and rotation. Let
T=(-15+sqrt(160 pi^2-375))/4, a=-pi+sqrt(pi^2+T), b=a+2pi.
Write H_l=j_l+i y_l, P_l(1)=1, zeta=u+i/10 and
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).
The actual base is U0=e^{i chi}(phi_0+zeta phi_3 P_3).
The identity j_l=(H_l+conjugate(H_l))/2 on real r gives exactly

q0=e^{i chi}[-i H_0(a)j_0-i zeta H_3(a)j_3 P_3],
s0=e^{i chi}[i j_0(a)H_0+i zeta j_3(a)H_3 P_3], U0=q0+s0.

Thus q0 is globally entire, s0 is outgoing outside the origin, and no incident coefficient is adjusted by solving for outgoing coefficients. phi_0 and phi_3 vanish at a,b. This follows directly from the displayed radii, the l=0 sine formula, and the l=3 sine/cosine formulas in the copied radial implementation's source antecedent; no prior verifier label is used.

For each finite M the executed field is

U=(1-t)U0+t exp(i r mu)+sum_{l=0}^M c_l H_l(r)P_l(mu)/H_l(a).

Its incidence is exactly (1-t)q0+t p and its scattered part exactly (1-t)s0 plus the displayed outgoing sum. Every finite evaluation retains the complete plane rather than its angular truncation. For r>0 it solves the homogeneous Helmholtz equation. It becomes the original coefficient-one incidence only at t=1. No result of this computation asserts that it has a whole zero wall.

Here u and chi are deliberately allowed to vary between finite parameter tests. Differentiation along such a selection adds q0_u u'(t) and q0_chi chi'(t) terms with the appropriate(1-t) factor. Therefore no preservation of the earlier FIXED-base prescribed W is asserted. That earlier result remains unchanged; this is the distinct varying-base coefficient-free construction test. Algebraic substitution t=1 is meaningful only for an actually defined endpoint field and parameters; no boundedness or cancellation for a divergent parameter selection is assumed.

## Inner wall and old-wall correction

The trial inner graph is r_a(mu)=a+sum_{n=0}^N h_n P_n(mu), with REAL h_n. At M+1 Gauss points, the complex matrix A_{jl}=H_l(r_a(mu_j))P_l(mu_j)/H_l(a) is solved against the negative complete baseline field. This enforces only those point traces. The residual at other inner points is retained; no density theorem turns this interpolation into the actual Dirichlet scattering solution.

Differentiating the exact finite system gives
A dc=-d[(1-t)U0+t p]-U_r dr_a,
where the baseline derivative at fixed r is used and U_r includes ALL outgoing coefficients and the plane. For h_n, dr_a=P_n; for u, dU_baseline=(1-t)e^{i chi}phi_3 P_3; for chi, dU_baseline=i(1-t)U0. A is factored once per evaluation and every derivative right side is solved with that same factorization. The implementation never prescribes arbitrary cavity forcing or independent closed/radiative matrices.

## Actual real outer root and transverse residual

At the base let alpha=-1/(ab), E3=(a/b)^4(15-6b^2)/(15-6a^2), beta=-1/(b^2 E3), and B(mu)=e^{i chi}(alpha+zeta beta P_3(mu)). For real mu this never vanishes: its imaginary part after removal of e^{i chi} forces P_3=0 if it were zero, then alpha is nonzero.

At every outer point the solver takes the near-b REAL root Re(U/B)=0. This root is local and must remain simple; a pointwise Newton iteration is not a proof of its global existence. The remaining residual is R=Im(conjugate(B) U). It is projected onto P_1,...,P_{N+3}. The omitted P_0 coefficient is saved, NOT silently removed using a flux identity for a wall which is not exactly zero.

For any real variation, at fixed r put dv=dU/B-(U/B)dB/B and vr=U_r/B. The exact differentiated real-root equation gives dr=-Re(dv)/Re(vr). Hence
dR=Im(conjugate(dB)U+conjugate(B)(dU+U_r dr)).
The derivative includes the changing REFERENCE phase multiplier B and the complete radial trace/root response. B is the base radial normal field; it is NOT asserted to equal the physical normal derivative on the deformed wall. dB/du=e^{i chi} beta P_3 and dB/dchi=iB. Finite N+3 real equations are solved for N+1 real h coefficients and u,chi. This count does not prove infinite-dimensional solvability.

For clarity the actual outward normal derivative on any real radial graph r=R(mu) is
partial_nu U=[U_r-(1-mu^2)R_mu U_mu/R^2]/sqrt(1+(1-mu^2)(R_mu/R)^2),
where U_mu is the ambient fixed-r derivative, not the derivative of the composed trace. This follows directly from the normal proportional to omega-R^{-1}grad_S R. Only at an exact whole zero wall can one insert U_mu=-U_r R_mu. No such substitution is made at the finite trial. We use no zero-extension distribution to erase its nonzero trace. If zero extension of an uncorrected trial were used, both its nonzero trace and normal data would appear as boundary distributions; retaining only a normal layer there would be invalid.

## First failed formulation and repair

nonlinear_v1.py instead projected Im(U/B). Pointwise its zero set is equivalent because |B|^2>0 on real mu. In an exponentially weighted coefficient norm, division by |B|^2 is not harmless: it introduces the poles of the reciprocal of a polynomial in complex mu. No bound on that multiplier in the selected width was proved. Its actual N48 run stalled and is preserved. nonlinear.py retains the polynomial multiplier and differentiates it completely. The observed improvement is numerical, not a theorem identifying the cause of every error in the first run.

## Necessary hostile checks and unproved physical arrow

Independent Gauss and equispaced samples evaluate both traces with the SAME complete finite field. Precision, quadrature, M and N sensitivity are required to distinguish discretization artifacts. The current arithmetic is high precision but not interval arithmetic. Unsampled supremum bounds, the full outgoing tail, a genuine inverse estimate and a validated continuation are not supplied by small sampled values. Radii sampled positive do not by themselves certify an admissible global graph or a positive holomorphic collar.

The concrete first unproved transfer is from a root of this finite real projected system to an exact whole-inner/whole-outer Dirichlet solution. Only after that would further actual coefficient-free continuation toward t=1 become a physical construction. No computation here is labelled an actually reached member of the earlier verified local family without such a transfer.
