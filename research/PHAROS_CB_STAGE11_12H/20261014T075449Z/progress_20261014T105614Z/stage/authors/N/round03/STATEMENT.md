# Whole source-comparison statement — N round03

AUTHOR_UNVERIFIED. No new accepted fact or pair exclusion is claimed.
This statement is carried by the COMPLETE DERIVATION.md, including all
the spatial adjoint calculations; no unverified sublemma is a predecessor.

Fix k>0,d in S2 and p=exp(ik d.x) with coefficient one. Let the original
nonempty bounded CB materials D_-,D_+ have connected material, complete
smooth one-sided embedded boundary and own exterior, with closure(D_-)
compactly contained in D_+. Assume their complete complex FF4 far fields
for p agree. Write Omega=D_+ minus closure(D_-), L=Delta+k^2,
U=U_-[p], q=partial_nu- U, r=partial_nu+ U, where both normals point
out of their materials. Put rho=|U|, theta=arg U circle-valued,
beta=Im(dU/U), a=rho|beta|^2 off U=0 and zero there, mu=rho a.
Let E be the ENTIRE complex Dirichlet eigenspace at k^2 on Omega.
Let P_a be conditional expectation onto functions of theta in L2(a dx),
e_a the full-E minimizer of ||(I-P_a)(p-e)||, and
psi_a=(I-P_a)(p-e_a), f_a=a psi_a. Let v_a be the unique outgoing
inner-zero response Lv_a=-f_a, t_a its complete outer trace, and G_-
the outgoing inner Dirichlet Green function with LG_-=-delta.

The following is the single whole author-level comparison.

1. The unchanged source is compact H^-1 and its particular trace has
   the literal representation T_a(z)=int G_-(z,y)f_a(y)dy on Gamma_+.
   It is continuous, with modulus O(h(1+|log h|)); no global C1 claim
   is made. Thus int|r||T_a|^2=0 would imply complete outer nonradiation,
   including critical zeros of r. That zero estimate is not proved.

2. For the full real adjoint, lambda=|r|t_a has pairing
   int|r||t_a|^2=Re int f_a Z_lambda, with
   Z_lambda=int G_- conjugate(lambda). The complete bilinear shell
   and outer Green rows factor this as reciprocity. Its parallel and
   perpendicular real phase parts have separate nonnegative costs.
   Only the perpendicular part automatically kills the SECOND adjoint
   component. Neither full multiplier is assumed to be in ker B*.

3. For every real smooth outer test h, multiplying the accepted compact
   W_1=conjugate(U)_ext by a collar extension H produces the full
   commutator c_H=[L,H]conjugate(U) and exact outgoing identity
   W_h=H conjugate(U)_ext+R_-c_H. Single-scale extensions have direct
   actual-source work O(delta^3), uniformly at critical r zeros, but
   c_H converges strongly in H^-1 to h conjugate(r)delta_Gamma+.
   The correction keeps the same outer trace, far field and inner
   real adjoint. Logarithmic extensions make both the rho- and
   rho^2-weighted control energies tend to zero, with the same retained
   surface source. The complete Fermi-coordinate volume terms and
   both physical wall conditions are part of this statement.

4. In particular, boundedness of the ACTUAL complex functional
   int H f_a conjugate(U)+int grad H.[v_a grad conjugate(U)
                                  -conjugate(U)grad v_a]
   in the norm (int a|H|^2+int rho|grad H|^2)^(1/2), for all smooth
   real H vanishing near Gamma_-, is equivalent to t_a=0 and outer
   nonradiation. It is not a cheaper sufficient premise already paid
   by the canonical normal equations. On every noncritical outer
   patch the corresponding weighted current norm has logarithmic
   coefficient int |r||t_a|^2, with both real components retained.

5. Let R be the complete regular interior nodal-sheet locus of U and
   a_R its normal derivative. The independent spatial amplitude test
   gives the exact finite identity

   int_Gamma+ |r||t_a|^2+2 int_R |a_R||Tr_R v_a|^2
    =int_Omega[2rho|grad v_a|^2-(k^2rho+a)|v_a|^2]
                                  -2 Re int rho f_a conjugate(v_a).

   Its full conditional-phase expansion uses h=P_a v_a and eta=v_a-h:

   2 int rho|grad eta|^2+4 Re int rho grad eta.beta conjugate(h')
    =int a|eta|^2+B_eta+k^2 int rho|eta|^2
        +2k^2 Re int rho eta conjugate(h)+2 Re int rho f_a conjugate(eta).

   Here B_eta includes |q||h(arg q)|^2 on Gamma_-,
   |r||t_a-h(arg(-r))|^2 on Gamma_+, and BOTH sheet phase values.
   The BV circle derivative, full weak radial covariance and all
   conditional-gradient variance terms are evaluated in the proof.
   No cross term is removed by the wrong weighted orthogonality.

All eigenvalues below k^2, all E coefficients, the full outgoing lift,
all nodal strata, both original q/r and the original plane return are
retained. Any use of the bounded source has exactly
f_mu=rho f_a+mu[(e_a-e_mu)+(phi_a-phi_mu)(theta)], with its entire
resolvent correction. No source change is hidden in the tests.

The first unpaid source estimate is an independent upper bound on the
ENTIRE right side of item 5 by its interior-sheet term, or another
actual q/r inequality forcing the particular complete outer moment to
vanish. After such nonradiation the same inner-plane return is still
delta_a^2>0, so its opposite bound is a further unpaid physical step.
General N/X/CB/SC remain OPEN; no actual counterpair is constructed.
