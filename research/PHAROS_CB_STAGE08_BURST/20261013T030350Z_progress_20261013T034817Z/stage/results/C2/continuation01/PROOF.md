# C2 continuation01 — actual signed source comparison and current connection

AUTHOR CANDIDATE ONLY. This continues the same Stage08/T0/account/model.
The explicit human quota override was actually read at continuation start;
the former 03:33:50 UTC stop is cancelled. No native submission, descendants,
mathematical computation, or physical counterpair search.

## Early formulas saved 2026-10-13T03:47 UTC

Keep the original C2.27, with its coefficient-one plane term:

    K_j=c_j-2 Re <q_j,ell_j>+<q_j,Q_j q_j>.

Here Q_j=K_C,j-K_col,j+M_m is the signed complete source form;
all own fluid, all original wall, and the full resonant response remain.
On the accepted finite joint space, write q_j=Qsrc_j c and Bc=b_p.
Its actual vector is c_p=Gsrc^(-1)g_p, Gsrc=B*B. Define

    l_(j,a)=<q_(j,a),ell_j>,
    H_(j,ab)=<q_(j,a),Q_j q_(j,b)>,
    E_ab=int_Omega_s grad(bar Psi_a).grad Psi_b.

Then E is positive definite (zero gradient on the open collar implies a
zero Helmholtz solution and then zero joint state). The explicit boundary
dual y_j=B Gsrc^(-1)l_j satisfies

    <q_j,ell_j>=<b_p,y_j>,
    ||y_j||^2=l_j*Gsrc^(-1)l_j.

For ANY rho,tau>=0 let H=E+rho R_Fwd+tau R_ED/k; H is positive definite.
The real, computable finite constant

    Lambda_j=||H^(-1/2)H_j H^(-1/2)||_F

gives the proved upper estimate

    K_j <= c_j-2 Re<b_p,y_j>
                     +Lambda_j (E_s+rho Fwd+tau E_D/k).       (C2c.1)

This keeps the signed original-plane term exactly. It is an actual norm
bound, not a definition of a desired infimum. Its constants need not be
small, and it does not establish the target strict loss.

A distinct field-dependent connection is defined from the ORIGINAL own
wall source. Put delta=d.nu, r=|q|^2, j=Im(bar q grad_Gamma q), epsilon>0,
and let theta be a smooth nonnegative wall cutoff supported away from the
fixed collar. Give the compact vector Z_epsilon the wall value

    Z_epsilon|Gamma=-theta delta j/(r+epsilon^2),
    Z_epsilon.nu=0,

using a fixed smooth normal tubular extension. Set v=(d.grad-ik)U,
w=Z_epsilon.grad U, f=(Delta+k^2)w. A full own-exterior calculation gives

    Im int_G bar(v+w) f
           =int_Gamma theta delta^2 |j|^2/(r+epsilon^2).     (C2c.2)

The new wall phase square is thus paid exactly by a volume forcing term.
It is not a free negative correction. The complete proof, derivative
estimates, signed budget comparison, and source-matrix audit follow below.

