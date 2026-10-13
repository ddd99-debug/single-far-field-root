# Finite-jet exclusion at an exposed orthogonal simple twist zero of denominator three

Stage11, author stage11b, controlled round03. Execution backend PHAROS.
Classification: SCOPED_PAIR_EXCLUSION candidate. Native status:
AUTHOR_UNVERIFIED; no submission is authorized for this object.

Fix k>0 and d in the unit sphere S^2 before choosing obstacles, and put
p(x)=exp(ik d dot x), with coefficient exactly one. For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
satisfying (Delta+k^2)U_i=0 throughout G_i and U_i=0 on Gamma_i, with
s_i outgoing. Define its complete complex far field by FF4:

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2), omega in S^2.

Let E be the unbounded connected component of G_1 intersect G_2.
Assume that Gamma_1 intersect Gamma_2 intersect boundary(E) contains
a smooth embedded closed curve gamma on which the two material-outward
normals nu_1,nu_2 are orthogonal. Give gamma arclength s of period L>0
and orientation T=gamma'=nu_1 cross nu_2. Put e_1=nu_2,e_2=nu_1, and
define real smooth frame coefficients x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In the actual tube Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the
original walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_i(s,r)=sum_(a=2)^9 f_(i,a)(s)r^a+O(r^10).

Each coefficient includes its Taylor factorial denominator. All
coefficients of normal order ten and higher remain unrestricted.
The remainders are actual smooth wall remainders; a fixed finite
number of tangential derivatives may be taken on compact subarcs.

Choose a point s0, set t=s-s0 as signed arclength, and fix real
constants kappa0!=0, xi,D5,S and a positive odd integer P with
3 not dividing P. Set N=P+13. Define the following reference functions
of t, solely for comparison of geometric Taylor coefficients:

    x^0=y^0=0, tau^0=kappa0 t,
    f_(1,3)^0=-P kappa0/12-xi,
    f_(2,3)^0=-P kappa0/12+xi,
    f_(1,5)^0=D5/2, f_(2,5)^0=-D5/2,
    f_(1,7)^0=f_(2,7)^0=(S/2)t^P,
    f_(i,a)^0=0 for a in {2,4,6,8,9} and i=1,2.

Suppose that each of x,y,tau and f_(i,a), i=1,2, 2<=a<=9, has the
same derivatives of orders zero through N at t=0 as its corresponding
reference function. This is an exact finite-jet hypothesis on the
given geometry, not a smallness assumption or a prescription of sources.
In particular tau has a simple zero at s0, and with
delta=f_(1,3)+f_(2,3) one has -2delta(0)/tau'(0)=P/3.

**Candidate theorem.** If

    S!=0 and (xi,D5)!=(0,0),

then F_1 and F_2 cannot be identical on S^2.

No straight arc, exact polynomial wall germ, analytic boundary,
convexity, material nonresonance, simple spectrum, or symmetry is
assumed. Higher tangential derivatives, higher normal coefficients,
and the geometry away from the selected point are unrestricted.
Both original real phases, every intermediate forced response, and
all negative Laurent terms are retained in the proof, including n=2.
No field is extended as a Helmholtz solution into material, and fields
are identified only in E and their one-sided exposed boundary jets.
The comparison reference is not asserted to be a bounded obstacle or
a physical scattering realization.

This theorem is conditional on all the displayed exposed-curve and
finite-jet hypotheses. It does not assert that a general CB pair has
them. General N, X, CB and SC uniqueness remain OPEN.
