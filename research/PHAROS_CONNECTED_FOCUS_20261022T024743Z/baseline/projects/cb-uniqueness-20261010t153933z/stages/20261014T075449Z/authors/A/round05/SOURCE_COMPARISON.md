# A05 exact source comparison and consumer

PHAROS. AUTHOR_UNVERIFIED. This is a navigation file for the whole body,
not a substitute for STATEMENT.md, PROOF.md and the full source appendix.

The complete comparison, with t=epsilon/c_*, is

 B_epsilon^(1/t)=exp(-kt)(V_t+C_t)+D_t^skew,
 C_t=C_t^loc-V_t,
 exp(-kt)C_t^loc=epsilon^(n+m+2)ell_AB log(1/epsilon)
                                      +O(epsilon^(n+m+2)),
 D_t^skew=O(epsilon^(n+m+2)),
 B_epsilon-B_epsilon^(1/t)=O(epsilon^(n+m+2)).

Every term is specified in Proof (3.2)--(3.7),(5.1)--(5.2). V_t
uses A_t of the compact relative ORIGINAL field; its own-fluid,
material-filled, hidden-fluid and E tails are (2.3). C_t includes
the complete outside-support tail (3.5). The induced complete wall
traces (2.4) cancel as equal ab products in (3.3), not as zero traces.
The imaginary-source expansion (3.6) retains the original plane,
its whole S_I correction, both product commutators and the SUM
column when lambda=-1.

The surviving C_t^loc is an explicit double ORIGINAL-source integral.
Its two cross-wall blocks each carry one half of ell_AB. Their signed
dipoles are (e_1,sigma_n e_2) and (e_1,-sigma_n e_2); the two
same-wall logarithms cancel. All complementary kernel terms and
every fixed far tail are paid, while the shrinking annulus is
included in the full evaluated double integral.

For the specified primitives,

 ell_AB=-(2alpha beta nm M_n M_m sigma_n sign(tau)/pi)p_nm.

Thus preserving the unit plane does not remove the original logarithm
in this implementation. The putative absorption into V_t cancels
against the -V_t inside the complete source-weight commutator.

The distinct original-field test is the radial Euler Green identity
on each actual real phase. Its whole cap, two moving-wall conormals,
inhomogeneous Euler forcing and multiplier derivative give Xi_j in
Proof (9.5). The exact evaluation is

 Xi_j=-8G(j), j=n,m,
 Xi_j|_(8,9)=-8 integral rho_3[6(e_g f_(1,8)+a_g f_(2,8))
                                             +f_(1,9)-f_(2,9)].

The wall contribution is integral rho_3[-8H9+12jH8]; the cap
contribution is -12(j+4)integral rho_3 H8. This calculates the
previously unpaid term in the proposed radial implementation. It
is not a source norm or a repeated positivity test.

With Delta_j defined by the ENTIRE finite period, the actual rows are

 R_nm+p_nm=-D9D1(Delta_n-Delta_m)/(z_m-z_n),
 D9C0-8C9=D9[(z_n-1)Delta_n-(z_m-1)Delta_m]/(z_m-z_n).

The complete Xi tests return these existing rows and provide no
independent sign or rank. No old full A07 two-pole collapse is used.
The result neither proves nor refutes the independent physical
log-scale bound. P=0, all-zero higher periods and general N/X/CB/SC
remain open.
