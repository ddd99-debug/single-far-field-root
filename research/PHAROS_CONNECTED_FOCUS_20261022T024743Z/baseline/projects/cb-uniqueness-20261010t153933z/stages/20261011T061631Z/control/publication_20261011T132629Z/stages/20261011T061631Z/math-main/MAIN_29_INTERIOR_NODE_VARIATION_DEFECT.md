# Main29 — a source term at an ACTUAL interior real nodal sheet

MAIN / UNVERIFIED local derivation for the existing N14 variation probe.
No submission, novelty, physical construction or general-zero-set claim.
The extra sheet and source nondegeneracy below are NOT asserted to occur
in the original pair. This identifies an explicit zero-cutoff term if
they do occur; it is not a way of deleting the other strata.

## 1. Actual local hypotheses and the full source

Suppose an interior analytic patch of the ORIGINAL fluid contains a
two-sided simple real nodal sheet of U. In normal coordinates (s,t),
with metric dt^2+g_ij(s,t)ds^i ds^j, write exactly

    U(s,t)=t a(s,t),    a(s,0)!=0.

All coordinates refer to the actual field and a compact subpatch; no
new wall is inserted. Let v=v_h=-integral_Gamma- h qP be any actual
smooth response, analytic on this separated fluid patch. Put

    A0=Re(v(s,0)/a(s,0)), B0=Im(v(s,0)/a(s,0)),
    c(s)=Im(conj(a(s,0))v(s,0))=|a(s,0)|^2 B0.

Assume |B0|>=b_*>0 on the patch in this calculation. This is an
additional condition on the SAME actual source, not free outer data.
In particular c=-Im[conj(a) integral h qP], with all source points kept.
Take a real compactly supported smooth test psi(s,t), nonnegative when
discussing positivity. The perturbation U_e=U+e v, e real, is only a
local PDE test; it is not asserted to be a double-Dirichlet family.

Define J_e=Im(conj(U_e)grad U_e), mu_e=|J_e|^2/|U_e|^2 off zeros,
and set the integrand to zero on zeros. Let omega_e=U_e/|U_e| there.
For a smooth real periodic phase test phi put

    I_phi(e)=integral psi phi(omega_e) mu_e dV.

No integration region is varied in this local definition.

## 2. Exact root factor and the singular energy piece

Uniform fixed-disc analytic contraction, applied to
t -> t-U_e(s,t)/a(s,0) for small parameters, constructs the unique
root zeta_e(s) and gives its linear term by substitution:

    U_e=b_e(s,t)(t-zeta_e(s)),
    zeta_e=-e(A0+iB0)+O(e^2),   b_0=a.

The divided difference of U_e constructs the nonzero analytic unit b_e;
the contraction and all derivatives are uniform on the compact patch.
Set x_e=Re zeta_e, eta_e=-Im zeta_e, T=t-x_e, G_e=|b_e|^2.
Then eta_e=e B0+O(e^2) and |eta_e| is comparable to |e| for e!=0.
The real displacement x_e=-e A0+O(e^2) remains in T throughout.

Writing vartheta_j=Im(partial_j b_e/b_e), direct multiplication gives

    (J_e)_t=-G_e eta_e+|U_e|^2 vartheta_t,
    (J_e)_i=G_e(T partial_i eta_e+eta_e partial_i x_e)
                                      +|U_e|^2 vartheta_i.

Consequently, with the complete metric retained,

    mu_e=G_e eta_e^2/(T^2+eta_e^2)+R_e.                 (1)

The normal unit-phase terms in R_e are
-2G_e eta_e vartheta_t+G_e(T^2+eta_e^2)vartheta_t^2.
Tangential unit/cross terms are smooth functions of (s,t,e).
The only remaining rational tangential term is

 G_e g^{ij}(T eta_i+eta x_i)(T eta_j+eta x_j)/(T^2+eta^2).

Since x_i,eta_i=O(e) and |eta|>=c|e|, its absolute value is O(e^2)
uniformly, including t=0. Thus R_e has an L1 first derivative at0.
At e=0, R_0=mu_0=O(t^2). This also controls multiplication by the
phase test: its difference quotient is at most
C min(|e|^(-1),|t|^(-1)), so its product with R_0 is dominated by
C|t|. The other smooth terms have bounded difference quotients;
the rational remainder divided by e tends to0 in L1. Dominated
convergence proves differentiation of the R_e part, with the phase
included. These are local estimates, not a statement about all zeros.

## 3. The retained defect and its exact angular shape

Off the original zero set let A=Re(v/U), B=Im(v/U), mu=|J|^2/S.
The ordinary pointwise derivative density is

    D_phi=phi'(arg U) B mu
             +phi(arg U)(2A mu+2J.grad B).              (2)

It is locally integrable here by the bounds just proved. The singular
term in(1) has pointwise derivative zero for t!=0, but its integral
does not. Setting T=|eta_e|u and keeping the real shift gives, for
sigma=sign(e),

 lim_(e->0 with sign sigma) [I_phi(e)-I_phi(0)]/e
  = integral psi D_phi dV
    +sigma integral_sheet psi(s,0)|c(s)|
       [ integral_(H_(sigma sign B0))
                       phi(arg a(s,0)+theta)dtheta ] dS.           (3)

Here H_+=(0,pi) and H_-=(-pi,0). Indeed
eta^2/(T^2+eta^2)dT=|eta|du/(1+u^2), and
arg(u+i sign eta) runs through exactly that semicircle. The constant
factors converge to psi(s,0)|a|^2|B0|=psi(s,0)|c|. The integrable
1/(1+u^2) tail justifies the scaled limit. Formula(3) retains both
sides of the interior sheet, the actual metric area and all qP data.

For phi=1 this is a positive cusp:

    I_1(e)=I_1(0)+e integral psi D_1 dV
                  +pi |e| integral_sheet psi|c|dS+o(|e|).          (4)

For phi=f', where f is periodic, the two one-sided derivatives instead
AGREE, but with an extra LINEAR source term:

    I_(f')'(0)=integral psi D_(f') dV
      +integral_sheet psi c(s)
          [f(arg a(s,0)+pi)-f(arg a(s,0))]dS.           (5)

The equality follows because the integrals of f' over complementary
semicircles are opposite. No zero-cutoff interchange can discard the
second term in(5). The source coefficient is signed c, not a freely
prescribed density or a positive quantity declared zero.

## 4. Check by the exact variation flux and scope

For the periodic-phase observable of MAIN28,
D_(f')=div[f(argU)W+f'(argU)B J] off zeros, with
W=Im(conj(U)grad v-v gradconj(U)). At the sheet,
W.normal=-c, while BJ tends to0. The traces of f(argU) on the
two sides are f(arg a) and f(arg a+pi). Its distributional flux
jump is therefore c[f(arg a+pi)-f(arg a)], exactly(5).
This is an independent sign check, not an omitted zero-set flux.

The current whole-shell source probe must keep this possible interior
contribution. Phase compatibility controls traces on the TWO original
walls, not this additional internal sheet. Other interior zeros,
higher factors and B0=0 require their own estimates; they are not
classified here. The local result does not show c!=0 for an actual
admissible h, exclude a pair, or integrate a matching shape derivative.
It explains a precise unpaid term in the proposed phase-energy variation.

Same stage/Goal/models; reserve14:18:05.888300UTC and absolute
STOP14:21:05.888300UTC. General N/X/CB/SC remain OPEN.
