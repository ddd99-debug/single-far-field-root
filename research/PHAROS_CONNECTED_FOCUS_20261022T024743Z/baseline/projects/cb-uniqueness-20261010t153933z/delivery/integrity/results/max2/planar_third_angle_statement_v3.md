Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
D_j be a nonempty bounded open subset of R^3 with a complete one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j be its sound-soft total field,
where (Delta+k^2)U_j=0 in G_j, U_j=0 on Gamma_j, and s_j is outgoing.
Write F_j for the complete complex far field with the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve C lying in a plane. Let gamma:R/(L Z)->C be an
arclength parametrization, where L>0 is its length. Assume its curvature
K(s)=|gamma''(s)| is strictly positive everywhere. Put
e(s)=-gamma''(s)/K(s), choose a constant unit normal b to its plane, and
use the tube coordinates

    X(s,x,y)=gamma(s)+x e(s)+y b.

Define the real smooth periodic function

    Q(s)=[K(s)^2-(log K(s))'']/4,

where primes denote arclength derivatives. Assume the explicit bound

    Q(s)<(2 pi/L)^2 for every s.

Assume that in this tube the two original walls have exact normal-fiber
graph descriptions, with smooth L-periodic real functions f_1,f_2:

    Gamma_1: (x,y)=(rho,f_1(s,rho)),
    Gamma_2: (x,y)=rho(cos alpha,sin alpha)
                      +f_2(s,rho)(-sin alpha,cos alpha),

where alpha is either pi/3 or 2 pi/3, and

    f_j(s,0)=partial_rho f_j(s,0)=0, j=1,2, and every s.

Put eta=cos(3 alpha), c(s)=partial_rho^2 f_1(s,0), and assume the
matched second-jet condition partial_rho^2 f_2(s,0)=eta c(s).
Define beta_j(s)=partial_rho^3 f_j(s,0),
lambda_j(s)=partial_rho^4 f_j(s,0), and

    Lambda(s)=lambda_2(s)-eta lambda_1(s)
                        -2 sqrt(3)c(s)[beta_1(s)+beta_2(s)].

The functions c, beta_1, and beta_2 need not vanish or be constant.

If Lambda(s)<=0 for every s, then F_1 and F_2 are not identical.

The exact necessary leading-jet equation under hypothetical far-field
equality is as follows; this equation requires neither the displayed
curvature bound nor the sign assumption on Lambda. Multiply the common
one-sided boundary jets of U_1,U_2 by h^(1/2), where h=1+K(s)x. Let
W_r(s,x,y) be the resulting degree-r homogeneous normal Taylor section,
and let m be the least r for which W_r is not identically zero on C.
Then m is a positive multiple of 3 and W_m=a(s) Im(x+iy)^m for a
nonzero smooth complex L-periodic function a satisfying

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).

Equivalently A=K^(1/2)a satisfies

    A''+[Q+c_m Lambda/K]A=0.

Every nonzero real phase projection of the physical field obeys the same
rule with its own least degree. Under the curvature and sign bounds,
the real periodic kernel at each m has dimension at most one, and there
is at most one m with a nonzero periodic kernel. This is incompatible
with the two independent real phase components of the prescribed plane
response.

For a circle of radius R>0, K=1/R and L=2 pi R, so the curvature bound
holds automatically. Its leading equation reduces to

    a''+[1/(4R^2)+R(m+1)(m+2)Lambda/(3 sin alpha)]a=0.

All walls and hidden fluid components remain those of the original pair.
No equality in a hidden common-fluid component, extension of the physical
PDE through material, analytic boundary, material nonresonance, simple
spectrum, global symmetry, or finite hidden-interface geometry is assumed.
Planarity, positive curvature, the curvature bound, and the wall-jet
conditions are additional local hypotheses. The result is a subclass
exclusion; general X, CB, and SC uniqueness are not asserted.
