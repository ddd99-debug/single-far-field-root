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
