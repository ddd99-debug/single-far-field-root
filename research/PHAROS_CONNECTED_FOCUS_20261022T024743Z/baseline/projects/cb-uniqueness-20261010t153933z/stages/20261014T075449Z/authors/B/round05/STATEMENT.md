# Actual phase rank transfer at a genuine zero-twist endpoint

Author stage11r2b. Stage 20261014T075449Z, round05. PHAROS.
Whole native-review payload based on the complete frozen round02 object.
NECESSARY_CONSTRAINT / SCOPED_PHASE_RESTRICTION. Proof: PROOF.md.
Acceptance is determined only by the native terminal receipt and fact graph.
This endpoint statement is separate from accepted zero-arc fact 13151e527ea18cb0.

Fix arbitrary k>0 and d in S^2 and retain p(x)=exp(ik d dot x), with
coefficient one. For i=1,2 let D_i be nonempty bounded open obstacles
with path-connected materials, complete compact connected embedded
one-sided smooth walls Gamma_i, and connected own exteriors
G_i=R^3 minus closure(D_i). Their actual sound-soft fields U_i=p+s_i
are locally H^1 up to their walls, solve (Delta+k^2)U_i=0 throughout G_i,
vanish on the whole Gamma_i, and have outgoing scattered fields s_i.
Use the complete complex FF4 convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Suppose F_1=F_2. Let E be the unbounded component of G_1 intersect G_2.
Assume the original walls meet orthogonally along a smooth embedded
closed curve gamma contained in Gamma_1 intersect Gamma_2 intersect
boundary(E). Orient its arclength t by T=nu_1 cross nu_2, with nu_i the
normal from material into its own fluid. Put e_1=nu_2,e_2=nu_1 and

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

At a chosen point t=0 use the actual tube
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). Write the walls as

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+O(r^4),
    f_2=e r^2+f r^3+O(r^4),
    delta=b+f, C=-2ae-b-ax+ey+xy/2.

The coefficients include their Taylor factorials; every higher actual
wall coefficient is retained in the proof. Assume tau=0 on I=(-eta,0)
and tau!=0 at points arbitrarily close to 0 on the positive side. Thus
0 is a genuine endpoint. The positive side may have a single adjacent
nonzero interval, infinitely many components, isolated zeros or
accumulating zero sets. Assume C(0)!=0 and shrink I so C is nonzero
there. No assumption is made on C away from this neighborhood.

The actual common exposed jets are named in the positive real gauge
W=(1-xX-yY)^(1/2)U. Write W_j for its degree-j homogeneous normal
section. For positive even j let z_j be the coefficient of
H_j=Im(X+iY)^j in the TOP harmonic part of W_j. This is a fixed finite
linear functional of the actual normal jet; it is defined smoothly
across all twist zeros. Let n be the least degree nonzero as a complex
section on I. Then n is positive even, W_j=0 for j<n on I, and
W_n=A H_n with A=z_n. Lower sections may be nonzero on the positive
side despite being flat at 0.

**Proposed endpoint restriction.** If Re A and Im A are independent real
functions on I, then w(0)=Im(conjugate(A(0))A'(0)) is nonzero. There is
a neighborhood of 0 with the following property. For any connected
component J of {tau!=0} on the positive side which either has 0 as
its endpoint or has BOTH endpoints in that neighborhood, and every
t_* in J, the finite actual matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2)

has real rank TWO. Its rank is independent of the interior point t_*.

Equivalently, take either original conormal source q_i=partial_(nu_i)U_i
in its graph coordinate r and write

    a_(i,ell)(t)=partial_r^ell q_i(t,0)/ell!.

Then the finite matrix with rows
(Re a_(i,j-1)(t_*),Im a_(i,j-1)(t_*)), j=2,4,...,n-2, has rank two.
All lower forced responses are included in the equivalence; the change
from z_j to these source coefficients is a real lower triangular matrix
with nonzero diagonal, reconstructed from the entire PDE and both wall
substitutions. This is a necessary condition on the actual source, not
an extra physical observation or a source prescription.

Consequently n=2 or n=4 cannot have two independent leading real phases
at such a genuine endpoint. For those two origins, A has one constant
complex phase on the connected regular-C zero arc. The other actual
real phase has a finite later normal origin after that constant phase
is eliminated; it has NOT been excluded. Thus this conclusion is a
scoped phase restriction, not a pair-uniqueness theorem.

For n=6 the required source condition is explicitly

    Delta_i(t)=Im(conjugate(a_(i,1)(t))a_(i,3)(t)) != 0

on every component under consideration. With all the original source
terms retained, these determinants satisfy

    Delta_2=-Delta_1,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i.

They are nevertheless flat at 0. Their nonzero values away from 0 do
not contradict finite boundary order of the higher whole field.

The complete finite transport is specified in PROOF.md
Sections 2--3. Its undivided rows are

    K_j{tau z_j'+[tau'/2+(j+1)delta]z_j}+F_j=0,
    K_j=j(j+2)/(j+1),

where F_j is evaluated by the full polynomial source and both exact
binomial wall substitutions, with every lower coordinate and forced
section retained. On each nonzero component this gives a real triangular
finite system for the two actual phase columns. Its homogeneous part
has diagonal -tau'/(2tau)-(j+1)delta/tau; all off-diagonal coefficients
are explicitly generated by that finite procedure. Endpoint limits are
taken only after adding the complete forced and homogeneous responses.
The entire first nontrivial F_4 is printed in proof Section 6.

For any surviving same-origin rank-two branch at n>=6, a further precise
norm consequence holds. Let J_i(t) be the lower source matrix just
defined and let E_0 have columns (Re z_n(0),(Re z_n)'(0)) and
(Im z_n(0),(Im z_n)'(0)). On the actual two-dimensional source image,
define T_i(t)[J_i(t)v]=E_0v for v in R^2. With the ordinary Euclidean
norms on these fixed finite-jet spaces, for every integer M>=0 one has

    ||T_i(t)|| >= c_M t^-M

on the relevant components sufficiently close to 0, for some c_M>0.
This follows from flatness of all lower source entries and invertibility
of E_0. It is a necessary growth cost, not a physical upper bound.

The proof also supplies an independent full own-fluid quotient argument
for the degree-two case. It factors both physical real phases by the
two actual wall defining functions, retains their conormal sources,
and derives 2tau R'=0 from the actual Helmholtz equations and symmetry
of the mixed Hessian. At higher multiplicity extra real nodal sheets
prevent the required quotient from being a smooth unit; their source
response is not discarded.

The blanket assertion that flat lower forcing divided by flat tau is
bounded is false at the auxiliary finite-operator level. Proof Section 7
gives an exact smooth construction satisfying the full first two tube
rows with C=1 on the zero arc and C(0)=1 (hence C nonzero near 0)
and a nonflat upper section, but F_4/tau unbounded.
It is neither a physical counterpair nor a realization of the infinite
tower or of the original scattering source.

Only accepted e134fee5ad2d6fa8, 352e15c5acb74e86 and 2c98210dc59fde04
are proposed mathematical predecessors. The regular second-order
zero-arc row is reconstructed internally from the accepted full raw row;
round01 is not adopted as a fact. No division by a possibly vanishing
physical amplitude, analytic wall, equality in hidden fluid, material
PDE extension, nonresonance, convexity, or changed incident field occurs.
The C(0)=0 class, two independent flat lower states at n>=6, later
distinct physical origins, and general N/X/CB/SC remain unresolved.
