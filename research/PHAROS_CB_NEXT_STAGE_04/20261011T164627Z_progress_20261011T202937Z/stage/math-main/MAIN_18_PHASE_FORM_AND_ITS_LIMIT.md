# Main18 — the whole phase-only form and its exact index limit

2026-10-11 20:10UTC. PERSONAL SYNTHESIS / UNVERIFIED. No submission.
Native fact/memory search was done first. It recovered the SAME project's
stage03 MAIN_28_PHASE_ENERGY_PUSHFORWARD and max14's carrying proof
PHASE_ENERGY_FIRST_VARIATION.md. Main reread all of MAIN28 and the latter's
sections1--3 plus the start of4 (lines1--180). Uniform phase-energy pushforward
is OLD author-level work, not a new stage04 result or an accepted fact.
The new comparison below uses that argument explicitly and explains the limit
of trying to improve MAIN17 by taking more phase harmonics. It does not revive
the already failed source-variation inference in max14.

## 1. The fixed component and admissible tests

Use exactly the original nested pair/common U of accepted ccec61f8b1a236b2,
and a complete connected component C of {U!=0} in the bounded shell Omega.
Write rho=|U|, omega=U/rho, J=Im(bar U grad U), and

    E_C=integral_C |J|^2/rho^2.

This is finite since its integrand is at most |grad U|^2; it is positive by
the independent component-period clause of accepted e1a550f65eb9c368.
For a smooth real2pi-periodic F, the function u_F=rho F(arg U) is single
valued on C without choosing a global argument. Its gradient is bounded by
(||F||infty+||F'||infty)|grad U|. Multiplying by H(rho/epsilon), zero below1
and one above2, gives smooth compactly supported functions on C. The cutoff
derivative is bounded by a constant times |grad U| on the transition.
Dominated convergence proves u_F in H0^1(C), and its zero extension is in
H0^1(Omega). No regularity of the component boundary or perimeter is used.

For the real shifted Dirichlet form b_C(u,v)=integral_C grad u.grad v-k^2uv,
the full polar calculation gives

    b_C(u_F,u_G)
      =integral_C (|J|^2/rho^2)(F'G'-FG)(arg U).        (1)

To justify integration through zeros, use on C the classical equation
Delta rho=(|grad arg U|^2-k^2)rho, multiply by
H(rho/epsilon)^2 rho FG, and integrate. All terms are integrable, since
rho^2|grad arg U|^2<=|grad U|^2. The extra derivative of H is bounded by
C_F,G |grad U|^2 on epsilon<=rho<=2epsilon and tends to0 in L1.
The remaining terms converge by the same domination. Expanding grad(rho F)
and grad(rho G) gives(1). This is a form identity, not a claim that u_F is a
homogeneous Helmholtz field after extension across a nodal sheet.

## 2. Reusing the old uniform pushforward, with its proof

For any smooth periodic h, test div J=0 with H(rho/epsilon)h(arg U) on C.
The cutoff error is at most C_h integral_{epsilon<=rho<=2epsilon}|grad U|^2,
which tends to0. Thus integral_C (|J|^2/rho^2)h'(arg U)=0. Every smooth
zero-mean periodic function is such a derivative, by direct integration.
Consequently the pushforward of (|J|^2/rho^2)dx under omega is
E_C dtheta/(2pi), exactly as in the old MAIN28/max14 proof. Substitution in(1)
gives the entire phase-only form:

    b_C(u_F,u_G)=(E_C/(2pi)) integral_0^{2pi}(F'G'-FG)dtheta. (2)

In particular F->u_F is injective: a nonzero continuous F is nonzero on an
open arc, and that arc receives positive phase energy. Its image is an
infinite-dimensional family of admissible form tests in the SAME physical C.
These tests are not extra incident waves or freely specified source fields.

## 3. What the entire family can actually add

For real trigonometric polynomials, direct elementary orthogonality in(2)
shows that the constant phase function is one negative direction, cos theta
and sin theta give the two-dimensional radical, and every harmonic of order
n>=2 has strictly positive shifted energy. Thus this whole polynomial phase
family has EXACT negative index1 and nullity2. Increasing the number of
phase harmonics does not produce more independent nonpositive directions.
The usual periodic smoothing/finite Fourier approximation extends the form
identity if desired, but the polynomial family already settles this test.

This explains the three directions used by MAIN17: rho, Re U, Im U. In this
particular family they exhaust the possible nonpositive dimension; a large
phase winding number does not supply extra negative directions by replacing
theta with its integer multiples. The L2 mass pairing is instead

    (u_F,u_G)=integral_C rho^2(FG)(arg U),

whose phase pushforward is NOT shown uniform. Equation(2) is not a statement
that these higher phase harmonics are eigenfunctions, nor does it determine
their Rayleigh quotients from circle eigenvalues alone.

MAIN17's finite component budget, if verified, is still useful necessary
information. This calculation gives no global bound on the full spectrum of
arbitrary CB geometry and no independent reverse inequality for accepted
a47c11bc04d476f2. It is a scoped method comparison, not a new N producer.
The accepted phase period and the newly accepted full amplitude measure are
consistent with(2). All physical walls, zeros, q/r, unit incidence and every
resonant mode remain fixed. No new review or assignment is requested.
