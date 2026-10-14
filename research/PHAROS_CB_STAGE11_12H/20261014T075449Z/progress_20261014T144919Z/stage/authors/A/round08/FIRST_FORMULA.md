# A08 first complete-source regularization — AUTHOR_UNVERIFIED

Execution backend PHAROS. No fact submission or helper. This is an author
calculation on the original nonnested fields, not an application of the
nested hypotheses of a47c11bc04d476f2.

Let W=U_1^0-U_2^0, S=q_1 dS_Gamma1-q_2 dS_Gamma2 and L=Delta+k^2.
The zero extensions are mathematical only. W=0 on the unbounded common
fluid E, W=U_1-U_2 on every hidden common fluid, W=U_1 on D_2 intersect
G_1, W=-U_2 on D_1 intersect G_2, and W=0 in both materials.
Set rho=|W|, r_e=(|W|^2+e^2)^(1/2), rho_e=r_e-e, J=Im(bar W grad W).
The complete weak chain identity is

    Delta rho_e = B_e + Lambda_e - k^2 |W|^2/r_e dx,
    B_e = Re[(bar W/r_e) S],
    Lambda_e = (|J|^2+e^2|grad W|^2)/r_e^3 dx >= 0.

All source factors use the common continuous trace of W on the complete
original walls. Consequently B_e converges in total variation to

    B = 1_{rho>0} Re[(bar W/rho) S],

and the FULL weak limit Lambda of Lambda_e obeys

    L rho = B + Lambda,
    Lambda(R^3)=k^2 integral rho - integral B.

The nonnegative measure Lambda includes zero-trace wall kinks. In a
single oriented wall chart with W=0 on the trace and one-sided normal
slopes a_+,a_-, its surface density is |a_+|+|a_-|, not zero. Off the
zero set and walls its density is |J|^2/rho^3. At nonzero trace the whole
surface jump belongs to B and can have either sign.

For example, on Gamma_1 intersect G_2 write v=Tr U_2 and
t=partial_nu1 U_2. Where v!=0 the density is

    -Re(bar v q_1)/|v|.

Where v=0, the kink density is |q_1-t|+|t| (surface-a.e.; critical and
intersection strata still require the full proof). On Gamma_1 inside
D_2 it is |q_1|. The analogous Gamma_2 formulas retain q_2 and U_1.

This first formula already prevents importing nested positivity for
L rho itself. The source comparison, full zero-stratum accounting and
polarized loop consumer are being completed in the accompanying body.
