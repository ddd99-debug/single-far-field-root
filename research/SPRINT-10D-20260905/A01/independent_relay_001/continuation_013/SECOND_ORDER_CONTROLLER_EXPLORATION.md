# Controller's independent second-order screening calculation

Exploratory derivation, not a fresh-verified theorem. Written after root read
the complete c006 complex first-order construction, higher-order note and
far-field topology addendum. The native second-order author was already
running independently; this note has not been inserted into its live input.
No claim of priority, physical counterpair, or nonlinear continuation.

Use exactly c006's k=1 normalization, its two j1 roots a,b, Psi=theta_x+i theta_y,
U0=j1(r)Psi, Wp=plane+V and actual interpolation derivative W=Wp-U0.
For the second-order radial graph convention

    r_epsilon=R+epsilon f_R+(epsilon^2/2) g_R+o(epsilon^2),
    U_epsilon=U0+epsilon W+(epsilon^2/2) Z+o(epsilon^2),

the necessary full boundary equation, if such twice differentiable families
actually exist, is

    Z(R theta)+kappa_R Psi g_R
       +2 f_R partial_r W(R theta)+f_R^2 j1''(R)Psi=0.

Z is outgoing for the linear incident interpolation. This formula is only
the chain rule at a hypothesized family. It does not establish a second
shape derivative theorem, existence of the family, or existence of Z.

The interpolation correction -U0 changes the quadratic load by
-2 kappa_R f_R Psi. A change of the real g_R absorbs it. The curvature term
j1''(R) f_R^2 Psi is also pointwise a real multiple of Psi. Neither term
can be treated as an independent imaginary phase obstruction. Their other
Fourier sectors must still remain in the complete boundary equation.

For the self-paired azimuthal m=1 sector, use the real angular basis
Psi P_l'(theta_z), l>=1. If its outgoing component is

    Z_(m=1)=Psi sum_l c_l h_l(r) P_l'(theta_z),

write F_R(t)=-2 Im[(f_R partial_r Wp)_(m=1)/Psi] and expand
F_R=sum_l F_(R,l) P_l'(t), with real coefficients. The c006 globally smooth
formula gives

    F_R(t)=(2/kappa_R) Im[K_R P_R+(1-t^2) conjugate(K_R)L_R].

This identifies the exact load to investigate, including both terms and
the physical plane residual already present in P_R. One cannot substitute
a product upper bound or the asymptotic of one factor for this expression.

Putting c_l=A_l+i B_l gives the two real equations

    y_l(a) A_l+j_l(a) B_l=F_(a,l),
    y_l(b) A_l+j_l(b) B_l=F_(b,l).

When Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a) is nonzero, algebra therefore forces

    B_l=[y_l(a)F_(b,l)-y_l(b)F_(a,l)]/Delta_l,
    A_l=[j_l(b)F_(a,l)-j_l(a)F_(b,l)]/Delta_l.

At l=1 both j1 traces vanish, so the necessary compatibility is
y1(a)F_(b,1)-y1(b)F_(a,1)=0. Its possible automatic flux origin must be
proved from the full fields; the old note's short reference is not itself
an independently supplied proof. Other low resonant degrees must be checked,
not removed by assuming that l=1 is the only resonance.

For any smooth outgoing field on the exterior of the inner ball, its far
field is smooth. In this angular convention the nonzero phase multiplying
c_l in the far field has unit modulus, while angular normalization grows
only polynomially. Thus a rigorous lower bound forcing these c_l to grow
exponentially along infinitely many degrees would obstruct such a field.
A large coefficient at finitely many degrees is no such obstruction. This
is a proposed test, not a claim that its lower bound has been obtained.

The first-order tail scale beta=b^2/a makes naive product estimates tempting.
However K_R and conjugate(K_R) have opposite oscillatory phases; the two
radii and the two central quadratic terms can cancel their leading parts.
The actual two-radius numerator above is therefore the object needing a
proof or a convergent exact computation. No all-degree nonzero asymptotic,
smooth solution of the other sectors, or nonlinear branch follows from
this screening calculation. Even an exact second-order solution would
leave the original coefficient-one plane endpoint unresolved.
