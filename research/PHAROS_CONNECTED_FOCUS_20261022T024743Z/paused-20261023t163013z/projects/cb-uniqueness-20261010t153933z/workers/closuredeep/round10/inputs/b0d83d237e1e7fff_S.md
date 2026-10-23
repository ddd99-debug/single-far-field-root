# Actual original torus continuation by lifted reflection

execution_backend: PHAROS. Worker closuredeep, round 2 preflight, 2026-10-23.
Status: **AUTHOR_UNVERIFIED**. This is the complete round-one proposition,
retained at its entire scope for a possible main-released whole submission.
The frozen round-one bytes are preserved separately. No verifier submission
is currently authorized; final independent advice and an exact release are
required. No acceptance, original equal-data pair, or first-reuse H is claimed.

Fix k>0 and d in the unit sphere before constructing obstacles, and fix an
orthonormal frame (e1,e2,e3) with e3=d. Write x_j=x dot e_j and retain the sole
incident field p(x)=exp(ik x_3), with coefficient exactly one. For b>0 set

    C_b = {x : (sqrt(x_1^2+x_2^2)-32/k)^2+x_3^2 < b^2},
    B=C_(8/k),                 G_b=R^3\closure(C_b),
    b_*=237/(50k).

Let U_B=p+s_B be the actual sound-soft total field in G_(8/k), with s_B
outgoing and complete complex far-field normalization
s_B(r omega)=exp(ikr)F_B(omega)/(4pi r)+O(r^-2). Write
q_B=partial_nu U_B on the whole boundary of B, with nu pointing into fluid.
The original qualitative inward analytic continuation supplied by native
be009316fe50f7a8 is denoted W_old. Let b_initial=8/k-delta, with delta and
W_old exactly as in that fact; in particular 0<delta<=1/(2k).

**Proposition candidate.** There is a unique single-valued real-analytic
function W on all of G_(b_*) satisfying

    (Delta+k^2)W=0,             W=U_B on G_(8/k).

It equals W_old on its complete domain, has the same incident plane and
outgoing scattered field at infinity, and retains the actual complete
Cauchy data W=0 and partial_nu W=q_B on boundary B. No boundary density
is chosen in this construction.

Put r_*=1/(400k) and

    K_h={x : 19/4-1/400 <=
               sqrt((k sqrt(x_1^2+x_2^2)-32)^2+(k x_3)^2)
                                      <=8+1/400}.

This is a compact subset of G_(b_*). For every integer j>=0 there is a
finite constant M_j, depending only on k and this fixed original field,
such that, simultaneously for every b in [19/(4k),b_initial],

    max_(|gamma|<=j) sup_(dist(x,boundary C_b)<=r_*)
                                      |partial_x^gamma W(x)| <= M_j.    (S1)

Here gamma is a Cartesian multiindex, and no angular modes are deleted.
There is also a single positive complex neighborhood of K_h on which W
has a bounded single-valued holomorphic extension. This last statement
is qualitative in its width; it is not a priced physical correction.

The proof constructs the ordinary and both reflected kernels, rather
than inferring W from coefficient pole avoidance. Its fixed coordinates
and bounds are as follows. In dimensionless meridian coordinates

    rho=k sqrt(x_1^2+x_2^2),  Y=k x_3,  X=rho-32,
    X+iY=8 exp(alpha),       X-iY=8 exp(beta),
    alpha=t+i theta,         beta=t-i theta,
    u(rho,Y)=U_B((rho/k)e1+(Y/k)e3),
    v(rho,Y)=sqrt(rho)u(rho,Y),
    F(t,theta)=v(32+8e^t cos(theta),8e^t sin(theta)),

the available exterior germ has t>=0 and the boundary is t=0. Set

    L=log(7/4),       T=log(400/237)<L,
    c_hat(a,b)=64e^(a+b)[1/4+1/{4(64+8e^a+8e^b)^2}].

The same letter F denotes the local complexified germ in (alpha,beta).
Its transformed complex equation is F_(alpha beta)+c_hat F=0. For each
real angular center theta_c use

    D_c={a in C : |Re a|<L, |Im a-theta_c|<1/4},
    E_c=D_c x (-D_c),
    d_0=2 sqrt(L^2+1/16), M=49(1+1/1296), A=M d_0^2.

For every source P=(a_P,b_P) in E_c the ordinary Riemann kernel R_P(a,b)
and reflected kernels V_(1,P),V_(2,P) are jointly holomorphic in P and
(a,b) in E_c x E_c and satisfy

    (partial_a partial_b+c_hat)R_P=0,
    R_P(a_P,b)=R_P(a,b_P)=1;

    (partial_a partial_b+c_hat)V_(j,P)=0,
    V_(j,P)(a,-a)=R_P(a,-a),
    V_(1,P)(a,-a_P)=1,      V_(2,P)(-b_P,b)=1.             (S2)

They are unique holomorphic solutions with these data. They obey

    |R_P|<=exp(A),          |V_(j,P)|<=exp(2A),            (S3)

and, on any smaller product chart whose four variables have distance
at least eta>0 from the respective chart boundaries,

    |partial^gamma R_P|<=gamma! eta^(-|gamma|) exp(A),
    |partial^gamma V_(j,P)|<=gamma! eta^(-|gamma|) exp(2A). (S4)

In (S4), gamma is a multiindex in the four complex source and field
variables and gamma! is the product of its component factorials.
All estimates include source derivatives. Restrictions agree on overlapping
angular charts. Simultaneous translation of source and field variables by
(a,b)->(a+2pi i,b-2pi i) preserves the kernels with the chart translated.
These assertions are internal parts of this one continuation proof.

The ordinary iteration is bounded by A^n/(n!)^2. The reflected iterations
are bounded by A^n/n!, because one fixed-endpoint characteristic variable
remains ordered even though the other lower endpoint moves. No smallness
of M, potential, original field, or Cauchy data is assumed.

Only the LOCAL reflection formula of Savina, arXiv:1009.1262v1, Theorem 3.1,
is used externally. P.md restates its complete zero-first-order local
specialization and verifies its hypotheses on the line t=0. Every estimate
needed to reach t=-T is proved here; the paper's global continuation sentence
and the inaccessible Yu theorem are not premises. Auxiliary logarithmic
fundamental solutions are not asserted globally single-valued.

Scope: this pays the stated actual deep analytic-domain input only if the
whole proposition is independently accepted. It supplies no common physical
fluid corridor for another material, no deep trace phase independence or
source Gram margin, no original passive-load/real-row realization, no routes
or positive-scale physical path, no whole-wall operational class, no H,
and no exact distinct equal-FF4 pair.

Direct native predecessors at the exact scopes used: be009316fe50f7a8
(original B, actual U_B and its matched analytic collar) and
edce6d1507222d53, one-obstacle part (actual exterior uniqueness, regularity,
source identity and conormal convention). AUTHOR findings are method leads
only. The substantial new proof is wholly internal to P.md.

