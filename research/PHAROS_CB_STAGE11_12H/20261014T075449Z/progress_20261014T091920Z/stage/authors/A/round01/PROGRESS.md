# A round01: first formula and paid/unpaid arrows

2026-10-14T08:18Z. PHAROS. AUTHOR_UNVERIFIED. No native submission authorized.

Let Q5=Vstar S5+4L5, Q7=S7+B6, rho_j=w^j/tau,
I_R'=rho1 R, J5'=rho2 Q5, T7'=rho2 Q7. All three primitives are the
actual based periodic primitives. Put

    J_nm=(D9/2)J5+12D1 T7,
    P_nm=integral_0^L rho1 R J_nm.

The exact primitive comparison is

    P_nm=-integral_0^L I_R rho2[(D9/2)Q5+12D1 Q7].

Together with A07's full C1 and C9 rows this independently checks every
factor and sign in MAIN26(26.8). In particular the derivative cost is
retained, and no division by Vstar is used. This check is conditional on
the A07 full finite-source formulas; those are not accepted facts.

Concrete actual-field test now being derived: for either original wall,
take a smooth compact vector field X_epsilon in its own-fluid Fermi
collar, with normal boundary value

    X_epsilon.nu = (rho1 R J_nm/h_n^2) chi(t/epsilon),

where chi is an even smooth cutoff and t is the signed transverse wall
coordinate. The actual U_i satisfies the full Rellich identity

    int_Gamma_i (X_epsilon.nu)|q_i|^2
     =int_G_i [(div X_epsilon)(|grad U_i|^2-k^2|U_i|^2)
          -2 Re((partial_a X_epsilon,b)partial_a U_i conjugate(partial_b U_i))].

All of the complement wall is present with zero localized multiplier.
Adding a constant translation keeps the full complement and infinity
terms, which are to be subtracted explicitly, not deleted. The left
side divided by alpha^2 n^2 epsilon^(2n-1) int chi(x)x^(2n-2)dx tends
to P_nm. The next calculation determines the entire matching bulk
limit, including cutoff derivatives, to see whether it gives a new
constraint or merely reproduces P_nm.

Paid: accepted ca96 excludes P nonzero and supplies both actual leading
phases and the complete current -k^2 Fgap. Accepted aa913 supplies the
complete finite third row and old-constant responses. MAIN26 algebra is
checked as a conditional author identity.

Unpaid: full A07 transfer has no native acceptance; neither P_nm nor the
complete remaining fifth/seventh/eighth/ninth source terms have a proved
incompatible sign. C0=C1=C9=0 remains included. General N/X/CB/SC OPEN.

## Whole-body update, 2026-10-14T09:15Z

The first stress test is completely computed in FIRST_STRESS_TEST.md:
the full annular bulk term reproduces P_nm with the same coefficient.
It gives no independent source constraint. This failure is preserved.

The new whole manuscript WHOLE_NEARFIELD_PAIRING.md gives a different
actual-source comparison. Put N=n+m, sigma_j=(-1)^(j/2),
lambda=-sigma_n sigma_m, c=(h_nh_m|tau|)^(-1/2), and use the real
kernel cos(k|x-y|)/(4pi|x-y|) on both complete original wall sources.
For the explicit antisymmetric two-weight pairing B_epsilon there,

    lim B_epsilon(c I_R,c J_nm)/
                   [epsilon^(N+2)log(epsilon_0/epsilon)]
      =-2alpha beta n m M_n M_m sigma_n sign(tau) P_nm/pi.

The source definitions, both normal expansions, uniform singular
remainder, all cutoff derivatives, and the lambda=-1 extra sum source
are present in the body. Its exact source identity is

    B_epsilon=local current+M_epsilon+(1-lambda)E_epsilon.

The local current has zero logarithmic limit; the full nonlocal
commutator and the retained sum source carry precisely the displayed
coefficient. The full signed physical current remains on the whole
original walls with the known negative complementary-wall limit.
The smooth radiation kernel has zero limit at this normalization.

The small source-pole interface is independently checked from the
accepted complete finite generator. A07's WHOLE rational collapse
still has no native acceptance and is used only conditionally. No
source coefficient, all-zero branch, free constant or source zero
was removed. Main's D9 C0-8C9 equation remains fully unpaid.

The independent next test is now fixed, including its wall signs:
with f_i=(d.nu_i)q_i and omega=(1,lambda), use the complete outgoing
Dirichlet-to-Neumann maps Lambda_i and H_i=(Lambda_i+Lambda_i*)/2.
The antisymmetric conormal response equals

    -2 sum_i omega_i Im<a f_i,H_i(b f_i)>,
    a=chi_epsilon c I_R, b=chi_epsilon c J_nm.

Its full forcing representation and all multiplier derivatives are
printed in Section 10 and NEXT_ADJOINT_TEST.md. No asymptotic or
connection of this new response to R_nm is claimed. Its radiation
part cancels, so a sign still needs a new actual-source argument.

Status: NEW_IDENTITY / COMPUTED_OBSTRUCTION, AUTHOR_UNVERIFIED.
No fact_submit, helper, mathematical computation or publication action.
The whole-body versions and the first next-test version are preserved.
