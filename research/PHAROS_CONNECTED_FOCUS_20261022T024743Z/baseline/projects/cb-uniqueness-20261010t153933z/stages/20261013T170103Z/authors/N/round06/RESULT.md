# N06 result: full weighted identity, explicit source correlation still open

AUTHOR_UNVERIFIED. Same original Stage11, fixed k,d and unit p.
No fact_submit, helpers, review, computation, or stage closure.

For the SAME canonical g=p-e_*, phi=E_A[g|theta], psi=g-phi(theta),
the complete calculation gives

    2 E_psi + 4 Re C_psi
      = delta_A^2 + B_psi + k^2(M_g-M_phi).

Here E_psi=int rho|grad psi|^2 and M_f=int rho|f|^2. The original
coefficient/source pairing is explicitly

    C_psi=int overline(phi'(theta))rho beta.
                      [ik d p-grad e_*-phi'(theta)beta]dx
          =int [H_g-a_T phi']overline(phi')dt,
    H_g(t)=int_{theta=t}rho(beta/|beta|).grad(p-e_*)dH^2,
    rho beta=Im(bar U grad U)/|U|, U=p-S_-^+q.

The full nonnegative B_psi is

    int_R |a_R|[|g-phi(theta_R)|^2+|g-phi(theta_R+pi)|^2]dH^2
     +int_Gamma- |q||p-phi(arg q)|^2dS
     +int_Gamma+ |r||p-phi(arg(-r))|^2dS.

The manuscript proves a logarithmic cutoff with vanishing rho-weighted
gradient cost, convergence of the complete phase-lifted level measure,
and the zero canonical BV residual
int a_T(phi-phi_j)overline(phi_j'')->0. The finite-level formula also
prints the term t int_{rho=t}partial_n|psi_j|^2 and proves its vanishing
along a justified sequence. No global ordinary H1 psi is presumed.

Both unit-plane wall inputs occur in the auxiliary identity

    2E_g=k^2M_g+int a|g|^2+B_g,
    B_g=2int_R|a_R||g|^2+int_Gamma-|q|+int_Gamma+|r|.

For the actual nonradiating forced response, the complete real inner
return is the signed expression

    2E_psi+4Re C_psi-k^2(M_g-M_phi)-B_psi.

The independent nonpositive bound required to contradict the positive
canonical gap is NOT derived. The angular equation determines the pure
phase energy T_phi, but leaves precisely C_psi above. The full MAIN21
transverse source and outer derivative are retained in §§3,7.

MAIN21 audit corrections: its response coefficient is renamed eta;
odd means half-turn antisymmetry. Q-orthogonality retains all E freedom
but does not give P_E^(L2)(rho eta)=0, so unchanged individual resonant
coefficients are not proved. The exact r_T=|r|eta(arg(-r)) must be kept;
strict nonvanishing is not established by that formula alone. The
normalization 2pi/kappa and signs otherwise agree.

Whole proof finding: 3cd743d2d8d8029e.
Exact remaining obstruction: 2010b6768a650548.
Full body: DERIVATION.md §§1–8, especially (6.2)–(6.5),(7.2)–(7.5).

Route worth continuing: uncertain for a new independent correlation
estimate on these same coefficients and the complete transverse state;
no for automatically inferring the opposite sign from these identities.
General N/X/CB/SC remain OPEN. A local return does not close Stage11.
