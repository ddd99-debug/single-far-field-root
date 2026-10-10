Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
D_j be a nonempty bounded open subset of R^3 with a complete one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j be its sound-soft total field,
where (Delta+k^2)U_j=0 in G_j, U_j=0 on Gamma_j, and s_j is outgoing.
Write F_j for the complete complex far field with the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a Euclidean
circle C of radius R>0 and center o. Choose a constant unit normal b to
the plane of C and an arclength parametrization gamma of C with period
L=2 pi R. Put e(s)=(gamma(s)-o)/R and use the tube coordinates

    X(s,x,y)=gamma(s)+x e(s)+y b.

Assume that in this tube the two original walls have the following exact
normal-fiber graph descriptions, with smooth L-periodic real functions
f_1(s,rho), f_2(s,rho):

    Gamma_1: (x,y)=(rho,f_1(s,rho)),
    Gamma_2: (x,y)=rho(cos alpha,sin alpha)
                      +f_2(s,rho)(-sin alpha,cos alpha),

where alpha is either pi/3 or 2 pi/3. For j=1,2 assume

    partial_rho^r f_j(s,0)=0 for r=0,1,2,3 and every s.

Define the real smooth periodic fourth normal-fiber coefficients
lambda_j(s)=partial_rho^4 f_j(s,0), the sign eta=cos(3 alpha), and
Lambda(s)=lambda_2(s)-eta lambda_1(s). Thus Lambda=lambda_1+lambda_2
when alpha=pi/3 and Lambda=lambda_2-lambda_1 when alpha=2 pi/3.

If Lambda(s)<=0 for every s, then F_1 and F_2 are not identical.

More generally, the exact necessary leading-jet equation under hypothetical
far-field equality is as follows, without any sign assumption on Lambda.
Multiply the common one-sided boundary jets of U_1,U_2 by
h^(1/2), where h=1+x/R. If m is their least nonzero normal Taylor degree
as a section over C, then m is a positive multiple of 3, and the degree-m
term is a(s) Im(x+iy)^m for a nonzero complex smooth L-periodic function a.
Every such leading coefficient satisfies

    a'' + [1/(4R^2) + R(m+1)(m+2)Lambda(s)/(3 sin alpha)] a = 0.

The same equation holds for each nonzero real phase projection of the
physical total field, with its own least normal degree. Under Lambda<=0,
the periodic real kernel at every m has dimension at most one, and there
is at most one m with a nonzero periodic kernel. This contradicts the two
real independent phase components of the prescribed plane-wave response.

All walls and all hidden fluid components remain those of the original
pair. No equality in a hidden common-fluid component, extension of the
physical PDE through material, analytic boundary, material nonresonance,
simple spectrum, global symmetry, or finite hidden-interface geometry is
assumed. The circular geometry and the stated wall-jet restrictions are
additional local hypotheses. The result is a subclass exclusion only;
general X, CB, and SC uniqueness are not asserted.
