# N round03 — original-source adjoint test and its spatial replacement

AUTHOR_UNVERIFIED. Same activation 20261014T075449Z. No fact_submit is
authorized or made. These are internal steps of the developing whole
source comparison, not accepted facts. All general branches remain OPEN.

Keep the original nested pair, unit plane p, full shell Omega, total U,
q=partial_nu- U, r=partial_nu+ U, rho=|U|, a=rho|grad arg U|^2, and the
UNCHANGED canonical residual psi_a=(I-P_a)(p-e_a). Here P_a is conditional
expectation onto phase functions in L2(a dx), and e_a minimizes this
residual over the ENTIRE shell Dirichlet eigenspace E at k^2. Put
f=a psi_a, v=R_-f, t=Tr_+v. The actual outgoing R_- solves LR_-f=-f,
has zero complete inner trace, and uses the accepted outgoing G_-.

For any complex L2 multiplier lambda on Gamma_+, define
Z_lambda(x)=int_Gamma+ G_-(x,y) conjugate(lambda(y)) dS_y.
Write z=Tr_+Z_lambda and s_in,s_out for its two nu_+ derivatives. Then

 int_Gamma+ t conjugate(lambda)=int_Omega f Z_lambda
   =int_Gamma+ [t s_in-z Lambda_+t],
 s_in=s_out+conjugate(lambda),
 int_Gamma+ [t s_out-z Lambda_+t]=0.                 (A)

The complete inner Green row is zero because BOTH v and Z_lambda have
zero inner trace; their inner derivatives have not been declared zero.
The last equality is the bilinear outgoing/outgoing exterior Green
identity, including its vanishing far-sphere limit. Thus the test
lambda=|r|t yields the exact factorization

 int_Gamma+ |r||t|^2 = int_Omega f Z_(|r|t).         (B)

Its right side is not yet smaller than its left side. It is the same
moment by the trace resolvent and its adjoint. There is no assertion
that B*lambda=0. The full accepted adjoint remains

 B*lambda=(-Re(q partial_nu- Z_lambda),Re(r conjugate(lambda))).

For smooth real H on the closed shell, put h=Tr_+H and
c_H=2 grad H.grad conjugate(U)+(Delta H)conjugate(U). Accepted ccec gives
W_1=conjugate(U) in Omega and zero outside. Multiplication yields

 W_h=H conjugate(U)_ext+R_-c_H,
 partial_nu- W_h=H|Gamma- conjugate(q)+partial_nu- R_-c_H,
 A*h=-Im(q partial_nu- R_-c_H).                    (C)

The full source is LW_h=-h conjugate(r)delta_Gamma+; the product's
outer derivative jump and the volume commutator have BOTH been paid.
Consequently the phase-compatible trace test also carries its actual
volume commutator. Constant h removes it and recovers only the known
physical annihilator.

The next, spatial test avoids quotient-domain entrance. Accepted a47
gives nu=L rho_ext=a dx+sigma, with
sigma=2|a_R|H2|R+|q|dS_Gamma-+|r|dS_Gamma+.
The H1 trace estimate follows directly from
int |w|^2 dnu=-2 Re int conjugate(w)grad rho.grad w+k^2 int rho|w|^2.
Apply it to the actual H1 response and use Lv=-f with test rho v:

 int_Gamma+ |r||t|^2+2 int_R |a_R||Tr_R v|^2
 =int_Omega [2rho|grad v|^2-(k^2rho+a)|v|^2]
                         -2 Re int_Omega rho f conjugate(v). (D)

The complete inner measure term is |q||Tr_-v|^2=0, by the actual inner
condition. The full regular-sheet term stays. Exceptional strata have
no nu mass by the accepted amplitude theorem; all their volume energy
remains in (D). No signed complementary spectral sum has been assigned
a positive sign. The first possible reverse estimate for this test is
an independently proved upper bound on the entire right side of (D),
not positivity of its separate gradient term. The whole manuscript will
compute its radial/phase cross terms and test that bound.
