# Complete AUTHOR_UNVERIFIED zero-volume-core inverse and original-source consumer

Worker stage11r2b, continuation round25. execution_backend: PHAROS.
No fact_submit; no new accepted fact or general-CB conclusion.
One integrated author result; the non-H1 known-reference input remains independent.


<!-- BEGIN S.md -->
# Uniform outgoing inverses near a zero-volume core, and an original-source consumer

Worker stage11r2b, continuation round25. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. One integrated author theorem and proof;
no fact_submit is authorized or made. This is not the general CB theorem.

## Fixed spaces, geometry, and physical normalization

Fix k>0 and radii 0<r<L. Write D_t={x in R^3:|x|<t},
S_L=partial D_L, and N_epsilon(K)={x:dist(x,K)<epsilon}.
Let K be a nonempty compact subset of D_r such that |K|=0 in
three-dimensional Lebesgue measure and G_K=R^3\K is connected.
No assumption on the Newtonian capacity or regularity of K is made.
The empty K case has no nonempty confined obstacles and is vacuous.

An admissible obstacle B is a nonempty bounded open set with complete
compact embedded one-sided C-infinity boundary and connected complete
exterior G_B=R^3\closure(B). Its material or boundary may have more
than one component. A legal CB obstacle additionally has path-connected
material and connected complete boundary. The inverse assertion below
holds on the larger admissible class.

All spaces are complex. Put

    H=H^1(D_L),
    ||v||_H^2=integral_D_L (|v|^2+|grad v|^2),
    V_B={v in H:v=0 almost everywhere on B},

where closure(B) is contained in D_r. The space V_B has the norm
inherited from H. It is exactly the isometric material-zero extension
of H^1(D_L\closure(B)) with zero trace on the ENTIRE inner wall;
the outer-sphere trace is free. V_B' denotes the continuous anti-dual,
with norm sup_{v in V_B, ||v||_H=1}|ell(v)|. Let gamma be the trace on S_L.

Let T_k:H^(1/2)(S_L)->H^(-1/2)(S_L) be the full exterior outgoing
Dirichlet-to-Neumann operator. With an orthonormal basis of spherical
harmonics e_lm in L^2(S_L), l>=0 and -l<=m<=l, its multipliers are

    t_l=k h_l^(1)'(kL)/h_l^(1)(kL),

where h_l^(1) is the spherical outgoing Hankel function. No degree,
multiplicity, resonance, or kernel is removed. The sphere normal is
the increasing radial direction. Pairings are linear in the first
entry and conjugate-linear in the second. Set

    a(u,v)=integral_D_L (grad u dot grad conjugate(v)-k^2 u conjugate(v))
           -<T_k gamma u,gamma v>,
    (A_B u)(v)=a(u,v),   u,v in V_B.

For the physical statements, fix one real unit direction d and retain
the coefficient-one plane p(x)=exp(ik d dot x). For each admissible B,
U_B=p+s_B is its actual sound-soft total field on ALL of G_B, with
zero whole-wall trace and outgoing scattered field s_B. Use complete
complex FF4 data:

    s_B(t theta)=exp(ikt) F_B(theta;d,k)/(4pi t)+O(t^-2).

Denote the material-zero extension of U_B by u_B, locally in H^1(R^3).
Define the single fixed ambient load

    ell_p(v)=<partial_r p-T_k gamma p,gamma v>,   v in H.

For an obstacle normal nu_B pointing out of the material into its
own fluid, the complete physical source is

    T_B=(Delta+k^2)u_B=(partial_nu_B U_B) dS_partial B.

Here H^(-1)(R^3) means the anti-dual of H^1(R^3), and distributions
use the same conjugate-test convention. This convention fixes the
positive sign of the displayed source.

## The uniform theorem

There are epsilon_0>0 and M<infinity, depending only on k,K,r,L,
with closure(N_epsilon_0(K)) contained in D_r, such that for EVERY
admissible B with closure(B) contained in N_epsilon_0(K),

    A_B:V_B -> V_B' is an isomorphism,
    ||A_B^(-1)||_{V_B' -> V_B} <= M.                         (U)

Equivalently, ||v||_H<=M ||a(v,.)||_{V_B'} for all v in V_B, and
every anti-dual load has a solution. The constants do not require B
to contain K, a two-sided Hausdorff limit, monotonicity, any prescribed
topology, uniform curvature/charts, or capacity tending to zero.
They are independent of d and of any reference obstacle or matching data.

The ACTUAL physical fields solve

    A_B u_B=ell_p|V_B,
    ||u_B||_{H^1(D_L)} <= M ||ell_p||_{H'}.                 (P)

Choose any fixed real chi in C_c^infinity(D_L) equal to one near
closure(N_epsilon_0(K)), and let C_chi be the norm of multiplication
by chi from H^1(R^3) to H^1(D_L). Then the entire original source obeys

    ||T_B||_{H^(-1)(R^3)}
       <= (1+k^2) C_chi M ||ell_p||_{H'}.                 (S)

This is an independent upper budget for each whole original-p source.
It is neither a smallness estimate nor a statement that the fields or
sources converge to one fixed capacitary-screen response. In particular,
no strong H^1 or strong H^(-1) convergence is claimed for arbitrary
confined sequences.

## Conditional known-reference consumer

Fix an actual legal CB reference A with K compactly contained in A
and closure(A) contained in D_L. Its field U_A and its data F_A use
exactly the same k,d,p and FF4 convention. Independently supply a
single-valued function H_A in H^1_loc(G_K) satisfying

    (Delta+k^2)H_A=0 on G_K,
    H_A=U_A on G_A.                                      (C1)

The equation is distributional; it makes H_A real analytic off K.
Assume, independently of unknown obstacles, that

    there is no h in H^1(D_L) with h=H_A a.e. on D_L\K.   (C2)

This is failure of ambient finite local energy through K, not failure
of square integrability of the incident plane at spatial infinity.

Then there is epsilon_A>0, chosen from the fixed data and supplied
reference information BEFORE B, such that every original legal CB B
with closure(B) contained in N_epsilon_A(K) satisfies

    F_B(.;d,k) != F_A(.;d,k).                             (C)

One may take epsilon_A<=epsilon_0 with
closure(N_epsilon_A(K)) contained in A. There is no B-dependent
response budget, chosen limiting screen, or matching-data assumption
in the forward estimate (U).

The following weaker, precisely specified continuation premise also
suffices in place of (C1)-(C2). There are a fixed open neighborhood
O of K with closure(O) contained in D_L, a connected open set
Omega contained in D_L\K with O\K contained in Omega, and a nonempty
open seed Q contained in Omega lying in a fixed outer collar outside
closure(A) and closure(N_epsilon_0(K)). A single-valued H_A in
H^1_loc(Omega) solves Helmholtz on ALL of Omega, agrees with U_A on Q,
and has no extension in H^1(O) agreeing on O\K. All these objects and
identities are supplied independently of B. No field is assumed on
unidentified or deleted fluid merely by naming a continuation domain.

## Credit and remaining application input

C043 phase032 already proves its complete positive-capacity,
zero-volume decreasing-family scattering limit, original shell mass,
binary mask, strong gradients, and both distinct nonzero H^(-1)
sources. Those results retain their original credit and scope. The
present proposed extension is the uniform inverse under one-sided
confinement with no limiting-space identification, and its consumer (C).

C142 Lemma 5.1 supplies an actual original-p continuation off the
ellipsoid's focal disk; the inspected original source does not supply
(C2). Exact ellipsoid uniqueness is already a separate historical
result. No new unconditional ellipsoid-perturbation family or general
CB uniqueness is asserted here. The prolate focal segment remains a
consistency check already covered by the earlier small-capacity consumer.

<!-- END S.md -->


<!-- BEGIN P.md -->
# Complete author proof: confined zero-volume cores and original sources

Execution backend: PHAROS. Status: AUTHOR_UNVERIFIED.
This proof keeps all new steps inside one object. No unverified sibling
lemma is used as a predecessor, and no native acceptance is claimed.

The notation and quantifiers are exactly those of S.md. The C043
phase032 foundation and its compactness proof are the methodological
baseline. The changed limiting argument is proved below rather than
attributed to its Mosco theorem. Precise historical access and reading
scope appear in SOURCE_SCOPE.md.

## 1. Fixed Sobolev space and whole-wall zero extension

For an individually smooth one-sided B, an H^1 function on its exterior
has zero inner trace if and only if its extension by zero to B belongs
to H^1 across the wall. In a flattened wall chart this is the
one-dimensional H^1 slice statement: the two traces of an ambient H^1
function agree; conversely, piecewise H^1 functions with equal traces
have distributional first derivatives equal to their piecewise first
derivatives, because the interface term is their trace difference.
Integration against smooth tests, a finite partition of unity, and
the individual smooth change of coordinates give the assertion on
the whole compact wall. Thus its zero extension has gradient zero
inside B, exterior gradient outside, and the norm specified in S.md
is exactly the physical exterior H^1 norm. This is not an extension
operator for arbitrary, nonzero-trace exterior functions.

V_B is closed in H: strong H convergence implies L^2 convergence on B,
so the condition of vanishing there passes to the limit. All outer
traces are now taken from the SINGLE ball D_L. Its trace bound and
compact embedding H^1(D_L)->L^2(D_L) have constants independent of B.
One can obtain these fixed-ball statements by a finite flattening and
reflection construction at S_L, followed by the one-dimensional trace
inequality and Fourier truncation on a fixed cube. For compactness,
the squared L^2 tail above Fourier frequency N is at most N^-2 times
the squared H^1 bound. No boundary chart for a varying B occurs in
this compactness argument.

We will also use the corresponding outer zero-extension statement:
if v in H^1(D_L) has gamma v=0, extension by zero outside D_L belongs
to H^1(R^3), and its weak gradient is the zero extension of grad v.
The same trace/gluing proof at the fixed sphere establishes it.

## 2. Full outgoing sphere operator, with every harmonic degree

This subsection gives the exact fixed-frequency foundation, including
its compact remainder, rather than an estimate for a truncated problem.
Let e_lm(L omega)=Y_lm(omega)/L, where Y_lm is orthonormal for ordinary
area on S^2. Equivalent sphere Sobolev norms are

    ||phi||_{H^s(S_L)}^2
       =sum_lm (1+l(l+1)/L^2)^s |phi_lm|^2.

The outgoing solution of the radial equation in degree l is

    h_l(z)=exp(iz) sum_{j=0}^l
       i^(j-l-1) (l+j)!/[2^j j!(l-j)!] z^(-j-1).          (2.1)

Substitution into h''+2h'/z+[1-l(l+1)/z^2]h=0 gives this finite
recursion, with leading outgoing coefficient (-i)^(l+1).
For positive real z, writing h_l=j_l+i y_l, the radial equation
gives (z^2(j_l y_l'-j_l' y_l))'=0. The leading real sine and cosine
coefficients of (2.1) at infinity fix its value to one. Hence

    j_l y_l'-j_l' y_l=1/z^2,
    h_l(z)!=0,
    Im(k h_l'(kL)/h_l(kL))=1/[k L^2 |h_l(kL)|^2]>0.       (2.2)

All low degrees are included in this strict positivity statement.

To check the high-degree operator bound and compactness, reverse the
finite polynomial (2.1). For l>=1,

    h_l(z)=-i(2l-1)!! z^(-l-1) exp(iz) b_l(z),
    b_l(z)=sum_{m=0}^l (-iz)^m/m!
             product_{h=0}^{m-1} 2(l-h)/(2l-h).           (2.3)

The products are in [0,1]. Their distance from one is at most
m(m-1)/(2l), since each factor is 1-h/(2l-h), and the sum of these
h/(2l-h) is at most m(m-1)/(2l). For m>l the missing coefficient
is bounded by m^2/l. Summing m^2 Z^m/m! gives, uniformly on |z|<=Z,

    b_l(z)=exp(-iz)+O_Z(1/l).

Cauchy estimates on the disk of radius Z+1 give the same bound for
each fixed derivative on |z|<=Z. In particular, for high l,
b_l is nonzero there and b_l'/b_l=-i+O_Z(1/l). Therefore

    t_l=-(l+1)/L+k(i+b_l'(kL)/b_l(kL)),
    t_l+(l+1)/L=O_{k,L}(1/l).                            (2.4)

Together with the finite nonzero low denominators, this proves that
T_k is bounded H^(1/2)->H^(-1/2). Define the static operator T_0 by
the multiplier -(l+1)/L. Then R_k=T_k-T_0 is compact between these
trace spaces: truncation through degree N is finite rank, and (2.4)
bounds the norm of its omitted tail by C/(N+1)^2.

For clarity, the exact outgoing realization of boundary trace phi is

    E_k phi(t omega)=sum_lm phi_lm h_l(kt)/h_l(kL)
                                      Y_lm(omega)/L,   t>L.   (2.5)

On any fixed annulus, (2.3) bounds the high-degree ratios by
C(L/t)^(l+1), and their first radial derivatives by that expression
times C(l+1). Integrating the squared radial/tangential terms up to
the sphere gives a bound by C sum_lm(l+1)|phi_lm|^2; low degrees are
finite in number. Consequently the partial sums converge in H^1 on
bounded exterior annuli up to S_L, with trace phi and conormal T_k phi.
Away from the sphere the same estimates give every fixed derivative.
They represent the outgoing solution; alternatively Green representation
on a slightly larger sphere gives its usual outgoing asymptotic.

These formulas also prove the only Rellich implication used below.
An outgoing homogeneous solution outside a sphere has an expansion
s(t omega)=sum_lm a_lm h_l(kt)Y_lm(omega). In FF4 normalization its
coefficient of Y_lm in F is exactly
4pi(-i)^(l+1)a_lm/k. In (2.5), a_lm=phi_lm/[L h_l(kL)].
Zero complete far field forces EVERY coefficient to vanish, hence
the field vanishes outside the sphere. Analytic unique continuation
then propagates equality wherever the relevant common domain is
connected. No finite collection of moments is substituted for FF4.

## 3. A fixed coercive form and the complete compact remainder

Define on the full H, before choosing any B,

    a_0(u,v)=integral_D_L grad u dot grad conjugate(v)
                    -<T_0 gamma u,gamma v>,
    c(u,v)=-k^2 integral_D_L u conjugate(v)
                    -<R_k gamma u,gamma v>.

Then a=a_0+c, and

    a_0(v,v)=||grad v||_2^2
                 +sum_lm (l+1)/L |(gamma v)_lm|^2.       (3.1)

This positive Hermitian form is equivalent to the H norm. For the
lower bound, a contrary sequence with H norm one and a_0 energy
tending to zero has a strongly L^2 convergent subsequence and weakly
H^1 convergent limit. Its gradient is zero, so it is constant on the
ball. Its trace is zero, because (3.1) controls the L^2 sphere trace
and the trace map is weakly continuous. The constant is zero. Strong
L^2 convergence and the vanishing gradients contradict H norm one.
The upper bound is the fixed trace theorem. Thus, for fixed c_0>0,

    a_0(v,v)>=c_0 ||v||_H^2.                             (3.2)

The operator C:H->H' associated with c is compact: its volume part
factors through the compact embedding into L^2, and its boundary
part is gamma' R_k gamma with R_k compact by (2.4).

One obtains the full fixed Gårding estimate

    Re a(v,v)>= (c_0/2)||v||_H^2-C_G||v||_{L^2(D_L)}^2,  v in H. (3.3)

Here is a justification that its constants are independent of V_B.
For each eta>0, compactness of C implies
|c(v,v)|<=eta||v||_H^2+C_eta||v||_2^2. If this failed, homogeneous
normalization would give H-unit vectors with L^2 norms tending to
zero and |c(v,v)|>eta. Their weak H limit is zero, so compactness
gives Cv->0 in H', a contradiction. Take eta=c_0/2 in (3.2).
This proves (3.3) on the ambient ball itself. Every V_B inherits it.

Restriction of a_0 to any closed V_B is coercive. Its Riesz operator
is an isomorphism; composition of A_B with its inverse is identity
plus compact on V_B. Such an operator is Fredholm of index zero:
finite-rank approximation of the compact operator gives index zero,
and the usual approximate-null-vector compactness argument gives
closed range and a finite-dimensional kernel and cokernel. Thus
injectivity of A_B will also give surjectivity onto its ENTIRE anti-dual.

## 4. Individual injectivity and the exact original-p load

Suppose v in V_B and a(v,w)=0 for every w in V_B. Taking w=v and
using (2.2) yields

    0=-Im a(v,v)=sum_lm Im t_l |(gamma v)_lm|^2.

All summands are nonnegative, and every coefficient Im t_l is strictly
positive. Hence gamma v=0. Extend v by zero outside D_L, calling the
result v^0. Section 1 makes it an ambient H^1 function. For any
psi in C_c^infinity(G_B), its restriction to D_L is in V_B.
The variational equation and T_k gamma v=0 give

    integral_R3 (grad v^0 dot grad conjugate(psi)
                             -k^2 v^0 conjugate(psi))=0.

This also treats tests crossing S_L: it proves the zero exterior
extension glues with the correct conormal, rather than inferring
a Cauchy condition from zero trace alone. Thus v^0 solves Helmholtz
on connected G_B and vanishes on the open region outside D_L.

The constant-coefficient unique continuation used here has a direct
analytic basis. If (Delta+k^2)w=0 distributionally, exp(kt)w(x)
is weakly harmonic in one more real variable. Interior harmonic
regularity and mean-value derivative estimates make it real analytic.
Its restriction w is real analytic, and the identity theorem along
overlapping balls propagates a zero open set throughout a connected
domain. Apply this to v^0. It is zero on G_B and already zero inside
B. The smooth wall has measure zero, so v=0 in H. Section 3 now
proves that A_B is an isomorphism, including at every interior resonance.

For the actual total field, whole-wall zero trace removes the inner
boundary term when testing against V_B. On S_L its scattered part
satisfies partial_r(U_B-p)=T_k(gamma U_B-gamma p). Green's formula
therefore gives exactly

    a(u_B,v)=<partial_r p-T_k gamma p,gamma v>=ell_p(v),
                                                        v in V_B. (4.1)

Conversely, the solution of (4.1) has the homogeneous interior-fluid
equation and whole inner zero trace. Formula (2.5) applied to its
outer trace minus gamma p glues its scattered part to an outgoing
exterior solution with the same conormal; the load in (4.1) is exactly
what pays this gluing. Individual uniqueness identifies it as U_B.
Thus no auxiliary incident field or arbitrary source density enters.

## 5. Uniformity under one-sided confinement: the new step

Assume (U) is false. By individual invertibility, there are positive
epsilon_j tending to zero and admissible B_j with
closure(B_j) contained in N_epsilon_j(K), and w_j in V_B_j such that

    ||w_j||_H=1,
    rho_j:=||a(w_j,.)||_{V_B_j'} ->0.                     (5.1)

For example, choose inverse norms tending to infinity in each of
the neighborhoods with epsilon<=1/j and normalize the corresponding
solutions. We may assume all obstacles lie in D_r. A subsequence has

    w_j weakly ->w in H,
    w_j strongly ->w in L^2(D_L).                        (5.2)

We do NOT put w in a capacitary Dirichlet space at K.

Self-testing (5.1) gives |a(w_j,w_j)|<=rho_j. Its imaginary part
is precisely the full outgoing quadratic form:

    0<=sum_lm Im t_l |(gamma w_j)_lm|^2<=rho_j.           (5.3)

For each FIXED l,m, weak trace convergence in H^(1/2) gives convergence
of that coefficient to (gamma w)_lm. Its strictly positive weight
in (5.3) forces the limit coefficient to vanish. Every coefficient
of gamma w is therefore zero. This argument does not claim a
uniform positive lower bound for Im t_l over high degrees, and it
does not exchange an uncontrolled infinite sum with a limit.

Let w^0 be the zero extension of w outside D_L. It belongs to
H^1(R^3) by gamma w=0. Fix any psi in C_c^infinity(R^3\K).
Its compact support has positive distance from K. Therefore
v=psi|D_L belongs to V_B_j for all sufficiently large j, regardless
of whether B_j contains K or of how B_j meets other confined sets.
The fixed norm ||v||_H and (5.1) give a(w_j,v)->0; weak continuity
in the first entry gives a(w,v)=0. Because gamma w=0,

    integral_R3 (grad w^0 dot grad conjugate(psi)
                             -k^2 w^0 conjugate(psi))=0. (5.4)

Equation (5.4) includes sphere-crossing tests, so the complete outer
conormal gluing is paid. It says that w^0 solves Helmholtz on all
of G_K. That fixed domain is connected, and w^0 is zero on its
open exterior portion. The analytic continuation argument in
Section 4 gives w^0=0 on G_K. Finally |K|=0 implies w^0=0 almost
everywhere on R^3, so w=0 as an H^1 vector.

By (5.2), ||w_j||_2->0. Apply the full, fixed Gårding estimate (3.3)
and the self-test bound in (5.1):

    c_0/2 <= Re a(w_j,w_j)+C_G||w_j||_2^2 ->0,

a contradiction. Equivalently, the compact remainder c(w_j,w_j)
vanishes and would force a_0(w_j,w_j)->0. This is the step that
rules out concentration of gradient energy after the weak limit
has vanished. Vanishing outside K or small volume alone would not
pay it.

The negation argument proves there is ONE epsilon_0 and ONE M
working for EVERY confined admissible B. Shrink epsilon_0 if
needed to keep its closed neighborhood inside D_r. Inverse norms
and all intermediate constants use only k,K,r,L. No reference A,
direction d, matching data, limiting space, or unknown response
appears in this choice. This proves (U).

## 6. Actual response and the full original normal-source budget

The fixed smooth plane and fixed sphere trace theorem make ell_p
an element of H'. Restriction to V_B cannot increase its anti-dual
norm. Applying (U) to the ACTUAL equation (4.1) proves (P) with
its original, unnormalized amplitude.

To check the source and its sign, take a smooth compactly supported
test phi. Integrate on G_B, where its outward normal at the inner
wall is -nu_B. Green's formula and U_B=0 on the whole wall give

    <(Delta+k^2)u_B,phi>
       = integral_partial B (partial_nu_B U_B) conjugate(phi) dS. (6.1)

The zero extension solves Helmholtz away from that wall, so this
is the ENTIRE supported distribution. It is not only an exposed
patch or one component of the wall. No normalization changes it.

Since chi equals one on a neighborhood of every such wall, for an
arbitrary phi in H^1(R^3) the source is paired by

    <T_B,phi>=-integral_D_L grad u_B dot grad conjugate(chi phi)
                         +k^2 integral_D_L u_B conjugate(chi phi).

Cauchy-Schwarz and the multiplier norm give

    |<T_B,phi>| <= (1+k^2) C_chi ||u_B||_H ||phi||_{H^1(R^3)}.

Combining with (P) proves (S). In particular all source bounds
are obtained before selecting any hypothetical matching B.

For a confined sequence with epsilon_j->0, any weak H^1 subsequential
limit of its actual u_B_j solves Helmholtz off K, because every fixed
compact interior test there is eventually admissible in (4.1).
The corresponding weak H^(-1) source cluster is supported on K:
tests a positive distance from K eventually miss every complete
wall. Nothing here makes that source zero, identifies a capacity
trace on K, or proves strong gradient or source convergence.

## 7. Complete consumer for an independently known reference continuation

Assume (C1)-(C2) and suppose no positive epsilon_A gives (C).
Choose epsilon_j->0, eventually below epsilon_0 and below half
dist(K,R^3\A), and legal CB B_j with closure(B_j) contained in
N_epsilon_j(K) and F_B_j=F_A. All these are the actual fields for
the SAME coefficient-one p. Then closure(B_j) is compactly contained
in A. The uniform estimate gives an H^1(D_L)-bounded sequence
u_j=u_B_j, so after extraction u_j weakly converges to some u in H
and strongly in L^2(D_L).

For any phi in C_c^infinity(D_L\K), the test belongs to V_B_j
eventually, and its sphere trace is zero. Equation (4.1) gives

    integral_D_L (grad u dot grad conjugate(phi)
                                 -k^2 u conjugate(phi))=0. (7.1)

Thus u solves Helmholtz on the WHOLE D_L\K. Every compact region
there is genuinely fluid for B_j at sufficiently large j. Equation
(7.1) therefore retains all limiting regions; it does not compare
the two fields in an inaccessible finite-j common-fluid component.

The far-field equality, the outgoing nature of s_B_j-s_A, and
Section 2 give U_B_j=U_A outside a sufficiently large sphere.
Since G_A is connected and contained in G_B_j, unique continuation
gives this equality on all of G_A. In particular it holds on a
FIXED open collar inside S_L. Its weak limit there is U_A, so
u=U_A on that collar.

Glue u in D_L to U_A outside D_L. The two functions coincide
in a collar, so the glued function v is in H^1_loc(R^3) and solves
Helmholtz on all of G_K by (7.1) and the actual exterior equation.
It equals H_A on a nonempty exterior open set by (C1). Both are
single-valued Helmholtz solutions on connected G_K. Therefore

    v=H_A on G_K.                                       (7.2)

But u=v|D_L is an H^1(D_L) extension of H_A across K, contradicting
(C2). This establishes the positive epsilon_A in (C), independent
of the unknown B. Shrinking it gives the stated containment in A.

The whole original source accounting is consistent with this
argument. The fixed cutoff formula in Section 6 gives weak
H^(-1)(R^3) convergence T_B_j ->(Delta+k^2)v, with support of that
limit contained in K. The reference source remains
T_A=(partial_nu_A U_A)dS_partial A. For every finite j,

    T_B_j-T_A=(Delta+k^2)(u_B_j-u_A).

No wall source is removed. If one uses the shell notation, nesting
and the full G_A comparison give exactly
u_B_j-u_A=1_(A\closure(B_j))u_B_j. These are the old full-shell
identities, not a new mass/mask or strong two-source result. The
contradiction here is the nonexistent ambient H^1 extension (7.2),
not an unsupported assertion that the limiting source on K vanishes.

For the weaker fixed-domain version stated in S.md, the same
bounded sequence and (7.1) apply. On the fixed outer seed Q it
equals U_A by the far-field comparison. Thus u-H_A solves Helmholtz
on connected Omega and vanishes on Q; it vanishes on all Omega.
Since O\K is contained in Omega, u|O supplies the forbidden H^1(O)
extension. This proves that variant without assigning H_A anywhere
outside its independently supplied domain.

## 8. What the independent continuation premise must actually supply

Only H^1_loc regularity OFF K and a distributional homogeneous
equation on the complete specified continuation domain are needed;
elliptic regularity then supplies analyticity and unique continuation.
Equality on a nonempty fixed open physical seed is sufficient when
the domain is connected. A local wall germ or an exterior-only
function, without extension to the punctured neighborhood where
nonextendibility is asserted, is insufficient. Monodromy or omitted
fluid cannot be hidden in the phrase "continuation".

Condition (C2) is a separate assertion about this known reference
field. It could be certified, for example, by divergent local
H^1 energy off K. It could also follow from a nonzero jump of two
well-defined one-sided traces across a smooth open patch of K:
an ambient H^1 function has a single trace there by Section 1.
The latter obstruction need not be described as divergent energy
on the punctured domain. Neither certificate is supplied for a
new physical reference family in this round.

The uniform bound is compatible with the previously identified
failure of one-sided confinement to select V_K. Small balls near
one point of a positive-capacity disk and whole-disk approximations
need not have the same response; a common finite bound does not
claim they do. Similarly, W for the exterior of a smooth reference
is not W for a screen exterior. Neither W occurs in the present proof.

The connectedness of R^3\K is used exactly in (5.4) to reach all
of that fixed domain from the exterior zero set. Zero volume is
used only after that propagation to kill the ambient weak vector.
The compact Gårding remainder then excludes concentrated energy.
These are separate steps; none is replaced by small capacity.

C142's precise relevant original theorem is Lemma 5.1, equations
(5.2)-(5.3): its full normally convergent W on
(C\[-1,1]) times Q, Q={omega in C^3:omega dot omega=1}, gives the
actual original-p field on R^3\Sigma through its real coordinate
inverse. For a1>a3 and 0<=alpha<1,

    f=sqrt(a1^2-a3^2), alpha=(a1^2-a2^2)/f^2,
    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1},
    y_i=(x-c) dot e_i.

This is a compact zero-volume focal disk with connected complement;
the alpha=0 case is the circular oblate disk. The original domain
record explicitly assigns no value on Sigma and does not assert
that it is the smallest singular set. Lemma 5.1 and the inspected
original review do not establish failure of ambient H^1 extension.
Their off-disk normal convergence is only on compact subsets away
from the cut, which supplies no such boundary conclusion. Thus they
provide (C1) for those exact references, but not the further input
(C2) needed for THIS consumer. Exact C142 reference uniqueness is
already proved by its separate rigidity/whole-wall mechanism and
is not reproved or advertised as a consequence here.

The new uniform estimate removes the independent possible blow-up
of arbitrary confined inner responses. It supplies a complete
conditional core consumer with a fixed known-reference hypothesis.
It does not yet supply a new unconditional strong-analytic perturbed
oblate/triaxial family, select a limiting screen field, or settle
general CB. The prolate focal segment is already handled by the
earlier absolute-small-capacity route. R019's actual disconnected
material examples remain intact: this argument neither removes
their remote original sources nor asserts exclusion without the
fixed confinement and independent nonextension premises.

<!-- END P.md -->


<!-- BEGIN RESULT.md -->
# Round25 result and precise remaining input

Worker stage11r2b. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED — complete author proof attempt.**
No fact_submit, current verdict, or new fact_id.

The framed uniform-inverse probe has an affirmative author proof in
[S.md](S.md) and [P.md](P.md). Fix k, a compact zero-volume K with
connected complement, and an enclosing sphere. There are one positive
neighborhood thickness and one finite inverse bound for EVERY smooth
admissible obstacle confined in that neighborhood. The inverse is the
complete V_B' to V_B outgoing inverse, with ambient material-zero H^1
norms and all harmonic modes retained. B need not contain K or have
small capacity, monotone geometry, common topology, or uniform curvature.

The key change from C043 phase032 is in the almost-null limit. Radiation
vanishing forces each fixed outer trace coefficient to vanish. Tests
away from K become legal eventually; with the sphere-crossing tests
they give a zero exterior extension solving Helmholtz on all R^3\K.
Connectedness and zero volume kill the ambient weak limit. The fixed
coercive form and complete compact remainder then exclude energy
concentration. There is no inferred Mosco limit.

The same fixed original-p load therefore yields a common H^1(D_L)
bound for actual u_B and a common H^(-1)(R^3) bound for the ENTIRE
source T_B=(partial_nu_B U_B)dS. These upper budgets are selected
without any unknown matching obstacle or B-dependent response norm.
They need not be small and do not imply convergence to a screen field.

The complete consumer is also proved conditionally inside this object.
If a known reference A has an independently supplied actual Helmholtz
continuation to R^3\K that cannot extend through K in ambient H^1,
then some fixed positive core thickness excludes every original legal
CB B confined there with F_B=F_A. A precisely stated connected fixed
domain and physical seed suffice instead of the whole complement.
The proof uses weak compactness and whole-domain unique continuation;
it assumes no equality in deleted finite-j hidden fluid.

The nonextension input is substantial and remains independent. It is
not supplied merely by saying that the continued field is undefined
on a cut, by exterior W, by positive capacity, or by full forward
solvability. A fixed local jump or an infinite local energy calculation
could certify it, but neither is furnished for a new physical reference
family in this round.

C142's actual relevant continuation is Lemma 5.1, equations (5.2)-(5.3),
on R^3 minus its closed focal elliptical disk; alpha=0 gives the oblate
circular disk. Its product continuation is (C\[-1,1]) times the entire
quadric Q. The exact domain record gives no values on the focal set
and says the cut need not be the smallest singular set. The scoped
original theorem/review reading did not identify a non-H^1 certificate.
Consequently this round supplies no unconditional perturbed-oblate or
perturbed-triaxial reference family. Exact arbitrary-ellipsoid uniqueness
is already C142's result and is not a new application of this work.

C043 phase032's original positive-capacity decreasing-family theorem,
actual mass, binary masks, strong gradients, and both distinct nonzero
sources retain full historical credit. The new assertion addresses
the larger class with only one-sided confinement and deliberately
makes weaker convergence claims. The prolate focal segment is a
consistency check already covered by the previous small-capacity exit.
No general CB/SC uniqueness or original counterexample is claimed.

Route worth continuing: **yes**, for the independent response budget
and its potential consumer; an unconditional new physical application
is still **open**. The next useful step is a whole-object independent
mathematical read, followed only if main decides it has adequate use
by a later whole gate. Any further application must first produce the
known-reference continuation/nonextension input at its exact domain
and fixed k,d. Another Mosco relabeling or exact-ellipsoid uniqueness
proof would not fill that gap.

The source/review records and precise personal reading boundaries are
in [SOURCE_SCOPE.md](SOURCE_SCOPE.md). The complete author checks and
limitations are in [SELF_AUDIT.md](SELF_AUDIT.md). Native GM publication
and the required natural timestamped round report are recorded in
HANDOFF.json after this packet is finalized.

<!-- END RESULT.md -->


<!-- BEGIN SOURCE_SCOPE.md -->
# Exact sources, reading scope, and historical credit

Execution backend: PHAROS. New object: AUTHOR_UNVERIFIED.
This is an author-only assignment; no native verifier call is made.
All new estimates and the consumer are proved internally in P.md.
No unverified shared finding is adopted as a mathematical predecessor.

## 1. Steering and scope screen

Read the current TASK.md, the full fixed PROBLEM.md, current
expert_guidance/GUIDANCE.md (including its 3C+3U override), both launch
START_HERE files, own local notes/events, and these complete designated
cards:

    control/launch-20261021/N_POSITIVE_CAPACITY_CORE_REUSE_SCREEN.md
    control/launch-20261021/C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md

The first card is ADVICE_ONLY / FAILED_DIRECT_REUSE_ARROW. It identifies
the missing weak-limit constraint under one-sided confinement and
proposes the uniform-inverse question. Its proposal is not a supplied
estimate. P.md pays that estimate without choosing a limiting space.
The second card restores the full positive scope and original review
of C043 phase032. This round then reads the original S/P and review
directly, rather than transferring the card reader's reading credit.

Native fact_search and gm_search were used before proof development.
Focused results included accepted f0504a2b98a31670, c9b870abbc056ca4,
5b96de983e82c56b and other source/interface facts, but no exact duplicate
of the present one-sided-confinement theorem was identified. Most long
search statements were only skimmed at their returned summaries; no
unread whole proof or fresh fact_get reading is claimed. These facts
are not logical predecessors of the internally proved new theorem.
This limited search is not a claim of world novelty.

The worker's previous complete prolate-consumer SOURCE_SCOPE and its
local completed-round notes were consulted for boundaries only. The
current a24 proof and other workers' private memory were not read.

## 2. C043 phase032: exact original and actual review

Read-only repository, relative to this worker:

    ../../materials/rethlas-history-20261021/repository.git

Fixed commit: 5afeef3da02a27edf671e3b35f90083fd504ec03.
Exact prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/

Original S/P/request/response:

    native_phase_032/S.md
    native_phase_032/P.md
    native_phase_032/req1.json
    native_phase_032/resp1.json

Original independent review prefix:

    verification/req1/results/20260917T144309Z_bab5151a406b/

Preserved review files: RESULT.md, verification.json,
statement_checks.json, reference_check.json. They are saved unchanged
in sources/C043phase032/ with REVIEW_ prefixes. The actual original
verdict is correct, critical_errors=[], gaps=[]. It accepts exactly
the original conditional A-C theorem, not this new extension.

Personal reading this round:

| Original object | Actual reading |
| --- | --- |
| S.md | All 30 lines, including A-C and the conditional component exit |
| P.md | All 190 lines: fixed sphere foundation, retained space/Mosco proof, disk example, actual limit, confinement, mass, mask, both full sources, and scope |
| RESULT.md | Whole original independent report |
| verification.json | Whole real correct verdict and report |
| statement_checks.json | Every one of its 23 checks |
| reference_check.json | Whole original definitions/applicability record |
| req1.json | Both complete fields compared byte-for-byte with the read S/P |
| resp1.json | Preserved original raw return; status cross-checked against the actual review, not counted as a separate proof reading |

Measured SHA-256 values:

| File | SHA-256 |
| --- | --- |
| S.md | bab5151a406b4bfef47b51522b1f73adb4d6e69584f7e1b95054b9c4e9cdc45b |
| P.md | 0c77852d872c22e5b05504a6dbc0b3c11d158014ac1fe0e68e6aa34899138457 |
| req1.json | 81813544681923e2a1093bbd96d9375fbffa2daf4c7bea432938c414c5948e91 |
| resp1.json | bff4e22d45084b4dff189c0e23f12c3589847f26fe877059a9c8c725fef4ab90 |

The actual original theorem assumes strictly decreasing inner obstacles,
intersection K, zero volume, positive capacity, and connected complement.
It retains V_K and proves strong original-field convergence. Its
matched-outer conclusions additionally assume actual same-p matching
strictly outer competitors at each step. They preserve original mass,
binary masks, full gradients, and two distinct nonzero H^(-1) sources,
with a fixed test detecting outer source away from K. Its final exit
requires a separate property of the actual SCREEN field's complete
nonzero components. None of these results is being reclaimed.

The old proof obtains a weak almost-null limit in V_K using Mosco and
annihilates it using invertibility there. P.md Section 5 replaces that
route with direct radiation, eventual off-K tests, connected-complement
continuation, zero volume, and the fixed compact remainder. It neither
assumes V_B subset V_K nor concludes any common screen response.

## 3. C142: exact focal continuation and the missing nonextension input

Fixed commit: f4788f132341cad3e94de5e98ab789add29b72bb.
Exact archive prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/

Original candidate objects copied unchanged:

    candidate_001/files/math/STATEMENT.md
    candidate_001/files/math/PROOF.md
    candidate_001/files/math/DOMAIN_AND_VISIBLE_WALL.md

Actual original acceptance and response:

    accepted_main_001/files/math/ACCEPTANCE.json
    accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json

These are in sources/C142/. The genuine original run is
20261015T174455Z_bf98fee39a42, correct with no critical errors or gaps.
The frozen candidate's old unaccepted header is not its terminal status.

| File | Measured SHA-256, matching original acceptance |
| --- | --- |
| PROOF.md | f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353 |
| STATEMENT.md | bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5 |
| ACTUAL_RESPONSE.json | caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421 |

Personal reading: full mathematical T_ell statement (lines 1-32;
the appended historical operational task is not executed), entire
DOMAIN_AND_VISIBLE_WALL, PROOF lines 1-80 for coordinates and start
of the metric calculation, Lemma 5.1 in full (590-634), and the
endpoint/domain passages 990-1045. Entire ACCEPTANCE and actual
response were read. A targeted text search for focal domains,
Sobolev regularity, singularity, and continuation was made on this
single known proof file. The whole 1307-line P was NOT reread and
no such personal credit is claimed.

Also read the complete existing C142_MAXIMAL_CONTINUATION_INTERFACE
card to locate exact original paths. Its reader's broader C143 reading
is not inherited; no C143 or broad C141-C151 source reread was made.

The exact useful assertion is C142 Lemma 5.1, equations (5.2)-(5.3).
For the actual coefficient-one plane it identifies a normally convergent
full field on (C\[-1,1]) times Q, Q={omega dot omega=1}, and a real
analytic Helmholtz continuation on R^3\Sigma. For 0<=alpha<1 the
real Sigma is the closed elliptical disk displayed in P.md Section 8;
alpha=0 is its circular oblate endpoint. This supplies the known
reference continuation domain in (C1) for the exact ellipsoids.

No non-H^1 extension theorem was identified in these scoped original
passages or the actual review. The domain file expressly assigns no
value on Sigma and says the cut need not be the smallest singular set.
Compact normal convergence away from Sigma does not decide ambient
H^1 extension through it. The needed (C2) therefore remains open here,
especially for any new perturbed family. This is a limitation of the
current usable input, not a claim that C142's exact uniqueness fails.

## 4. Primary literature: definitions and method comparison only

Simon N. Chandler-Wilde, David P. Hewett, Andrea Moiola, Jeanne Besson,
Boundary element methods for acoustic scattering by fractal screens,
Numerische Mathematik 147 (2021), 785-837,
DOI 10.1007/s00211-021-01182-y, arXiv:1909.05547v2.
[Primary paper](https://arxiv.org/abs/1909.05547).

The exact abstract result in Lemma 2.5 is: a bounded compactly
perturbed coercive form, invertible on a closed Hilbert subspace W,
has eventually uniformly bounded restricted inverses on closed
subspaces W_j Mosco-converging to W; solutions for a single fixed
ambient anti-dual load converge strongly. Definition 2.2 requires
both strong recovery and membership of every subsequential weak
limit. This is context, not an invoked theorem for the current B_j.

The two targeted Matlas queries did not return this exact lemma or
the proposed confinement result; they returned other Mosco/impedance
results and unrelated operator statements. Those hits were not used.
The primary arXiv page was then opened directly. Its version history
lists v2, 2021-02-01, as the latest version. No later version was
listed; no separate corrigendum search is claimed.

No exact 1909.05547/CHHMB file was located under the shared paper-name
search. The v2 PDF was downloaded once to downloads/1909.05547v2.pdf
and extracted once to the adjacent .txt. Personally read the exact
text lines 267-441, corresponding to Sections 2.2-2.3, Definition 2.2,
Lemmas 2.3-2.5 and the full Lemma 2.5 proof, on printed pages 6-9.
The comparison checks the complex Hilbert anti-dual realization,
coercive-plus-compact meaning, both Mosco directions, and the precise
point where its proof uses them. No fractal screen boundary-integral
space is substituted for the physical V_B.

The new P.md proves its fixed-space foundation and changed limiting
argument directly. Thus no external theorem is silently used without
its hypotheses, and no external_refs submission is made in this
author-only round. A future gate must preserve this distinction.

## 5. Operations and boundaries

Skills used: query-memory; immediate-consequence assessment and
direct-proving for the single framed argument; search-math-results
for its narrow source comparison. Their developer-supplied exact
SKILL.md paths were read. No new helper or subagent was created.

All original-source access was read-only through fixed project Git
objects. New writes are confined to this worker's author artifacts,
own local memory, native GM, and its required project-level report.
No original source, control/root ledger, model/account, Goal, or
fact graph was changed. No mathematical computation or pharos
compute call was needed. Text extraction, hashes, and exact field
comparisons are document checks, not mathematical verification.
No source proof or private draft was sent to external services;
public literature queries contained mathematical statements only.
No outward publication or messages to third parties occurred.

<!-- END SOURCE_SCOPE.md -->


<!-- BEGIN SELF_AUDIT.md -->
# Whole-object author audit

Execution backend: PHAROS. AUTHOR_UNVERIFIED.
This is an author check, not a verifier verdict or independent acceptance.

## Mathematical checks

| Obligation | Where paid and checked |
| --- | --- |
| Actual norm and anti-dual | S.md fixes the full ambient H^1 norm and V_B' norm; all inverse bounds use them |
| Whole inner zero trace | P1 proves its equivalence to material-zero extension, using individual charts only |
| No uniform extension hypothesis | Compactness and traces are on the single fixed ball after zero extension |
| Full outgoing sphere | P2 includes every degree/multiplicity; denominators are nonzero by the radial Wronskian |
| Low modes and resonances | Finite low denominators are kept; no inner Dirichlet eigenvalue is excluded |
| High modes | The reversed finite radial polynomial gives the O(1/l) multiplier remainder, not a finite-mode substitute |
| Fixed coercivity | P3 proves a_0 coercive on ALL H^1(D_L), before V_B is chosen |
| Complete compact remainder | Volume Rellich and gamma' R_k gamma give a fixed compact H->H' operator |
| Gårding estimate | P3 derives the L^2 compact remainder bound by a normalized contradiction, with constants independent of B |
| Onto the entire anti-dual | Individual Fredholm index zero plus full outgoing injectivity gives isomorphism, not only one-load solvability |
| Uniformity rather than individual inverses | P5 negates one neighborhood/one bound, constructs shrinking neighborhoods and normalized almost-null vectors, and obtains a contradiction |
| Radiation limit | Nonnegative diagonal flux makes each FIXED limiting trace coefficient zero; no false uniform positive lower bound over l is used |
| Outer conormal gluing | Fixed global tests off K include those crossing S_L; zero trace alone is never treated as zero Cauchy data |
| Limiting domain | The weak vector solves on the fixed entire R^3\K after zero extension; it is never assigned to V_K |
| Connected complement | Used only after the global weak equation is justified, to propagate the exterior zero set |
| Zero volume | Used after continuation to conclude that the ambient weak vector is zero a.e. |
| Concentrated gradients | The full fixed Gårding/compact form argument is applied after weak-limit vanishing |
| Same original forcing | P4 derives ell_p from partial_r(U-p)=T_k(U-p); p retains coefficient one |
| Whole source and sign | P6 derives +(partial_nu_B U_B)dS on every wall component, with exterior normal -nu_B |
| Global H^(-1) source budget | A fixed chi and full ambient H^1 norm give the bound, before any competitor is chosen |
| No smallness invention | The common bound is finite but not claimed small |
| No screen-limit invention | No common capacity trace, V_K limit, strong H^1 convergence, or strong H^(-1) convergence is asserted for arbitrary confined obstacles |
| Complete FF4 | The consumer uses zero full far field of an outgoing difference, and all harmonic coefficients, not finite moments |
| Original field identification | Rellich and actual connected G_A give equality on the seed collar; all later fields are limits of actual u_B |
| Hidden fluid | Off-K compact sets are eventually physical fluid of B_j; finite-j equality on an inaccessible G_B_j\K component is not assumed |
| Independent reference information | (C1)-(C2) are supplied before B; no unknown B norm or data-equality reformulation is used to manufacture them |
| Ambient nonextension | (C2) concerns H^1 on a bounded ball through K, not global integrability of p |
| Whole continuation domain | H_A is single-valued and solves on all G_K, or all the exactly specified connected Omega containing O\K |
| Conditional consumer | A hypothetical matching sequence produces an ambient H^1 extension, contradicting precisely (C2) |
| Source preservation in the consumer | T_B_j and fixed T_A remain complete; a possible weak residual source on K is not deleted |

## Stress tests and limits

1. A positive-capacity disk can allow both shrinking balls near one point
   and approximations retaining the whole disk. The theorem permits
   different limits; uniform boundedness does not select a boundary
   condition. This remains consistent with the completed reuse screen.

2. Merely assuming each B has an inverse is insufficient. The new
   normalized almost-null argument explicitly quantifies over obstacles
   in successively smaller neighborhoods. It uses no common charts or
   fixed topology, so thin handles and arbitrary individually smooth
   geometry are included in its stated class.

3. Radiation weights can tend to zero in high angular degrees. The
   proof uses their strict positivity only coefficient by coefficient,
   then pays all remaining gradient energy with the coercive compact
   form. It never treats outgoing flux as a uniform H^(1/2) norm.

4. A zero outer trace alone would not allow continuation by zero.
   Equation (5.4) includes sphere-crossing tests and hence supplies
   the missing weak conormal identity. The same issue is checked
   in the fixed-B injectivity proof.

5. Zero volume is not capacity zero and is not removability for arbitrary
   Helmholtz fields. The source supported on K may be nonzero. The
   zero-volume step acts only on an already zero-off-K ambient H^1
   homogeneous almost-null limit, after connected-domain continuation.

6. If the supplied continuation has a jump across a smooth part of K,
   finite energy measured separately away from K does not by itself
   make it ambient H^1. Conversely, being undefined on K or having a
   named complex cut does not prove such a jump. The consumer uses
   the exact ambient extension condition, so neither substitution
   enters.

7. The consumer requires no convergence to U_K or W_K. C043 phase032's
   actual mass/mask/strong two-source theorem is not silently transplanted
   to the arbitrary confined family. Smooth-reference W is not screen W.

8. C142 exact arbitrary-ellipsoid uniqueness already includes oblate and
   triaxial references at every original k,d. The scoped source provides
   an off-focal-disk continuation but not the non-H^1 input used here.
   This packet does not repeat its uniqueness proof or announce a new
   perturbative reference family from that missing input.

9. The prolate focal segment has zero capacity and was already covered
   by round24. No new prolate application is counted. R019's disconnected
   original-p examples are not excluded by a theorem requiring complete
   confinement and an independently nonextendible reference field; no
   donor material or remote source is dropped from them.

## Administrative checks and status

The C043 S/P bytes were compared exactly with both req1 fields;
their hashes and original response hashes agree with the source card.
C142 S/P/actual-response hashes agree with its actual acceptance.
The original source/review paths and honest reading ranges are in
SOURCE_SCOPE.md. Such bindings are document identity, not proof.

All new theorem steps are internal to this complete author object.
No fact_submit, gate replay, new actor, mathematical computation,
private sibling memory access, root-control/Goal change, old source
edit, or external publication occurred. The native GM proof_attempt
will contain the entire five-document object, and its exact readback
will be checked. A natural timestamped report is required before
this round ends; HANDOFF.json records its completed path and IDs.

Author verdict: no carrying gap identified in (U), (P), (S), or the
conditional consumer (C) after the above checks. This is not an
accepted fact. The unproved physical application input is (C2), or
its fixed-domain counterpart, for a new reference family. General
CB/SC remains open.

<!-- END SELF_AUDIT.md -->
