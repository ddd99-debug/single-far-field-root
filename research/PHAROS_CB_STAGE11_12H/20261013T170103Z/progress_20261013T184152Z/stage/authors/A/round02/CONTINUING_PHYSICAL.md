# The exact common-source space in the two-root case

Stage11 author A, round02. AUTHOR_UNVERIFIED continuing manuscript,
separate from the frozen formal theorem. Execution backend: PHAROS.

This argument does not use the unverified formal-kernel isomorphism.
It rederives the necessary two-root filtration inside this proof from
accepted finite rows. It supplies an actual source restriction and a
scoped symmetry exclusion even on the remaining Gamma_(n,m)=0 branch.
It does not prove an unrestricted original-pair contradiction.

## 1. Precise statement and accepted inputs

Fix k>0 and d in S^2 before choosing the two original CB obstacles
D_1,D_2. They have nonempty bounded path-connected materials, connected
complete compact embedded one-sided C-infinity boundaries Gamma_j,
and connected own exteriors G_j=R^3 minus closure(D_j). Let
p(x)=exp(ik d dot x), coefficient one, and let U_j=p+s_j be their
actual complete sound-soft outgoing responses. Let E be the unbounded
component of G_1 intersect G_2. All normal derivatives use nu_j pointing
from the respective material to its own fluid. Use FF4,

    s_j(R omega)=exp(ikR)F_j(omega)/(4pi R)+O(R^(-2)).

Assume exactly the exposed orthogonal closed-loop, nowhere-zero twist,
period psi(L)=0, and D0 hypotheses of accepted 49bf9327e2f93d1d.
Use its fixed curve, marked origin, frame, complete original wall
coefficients and fixed k. Define its unshifted polynomial P by

    O_l^(2)=l(l+5)/(l+4)
                   P(l)/[(l+1)(l+3)(l+5)], l=2,4,6,... .   (1)

Assume P is nonzero and its complete positive even root set is {n,m},
with n<m. No third-row coupling or matrix-rank condition is assumed.
The complete geometric definitions of the cited fact are required,
including exposure to E and actual own-fluid sides. These are extra
local geometric hypotheses, not consequences of CB.

For a real field pair V=(V_1,V_2), define membership in C_R by:

* V_j is a real smooth Helmholtz solution in G_j, smooth up to every
  part of Gamma_j, with V_j=0 on the whole Gamma_j;
* V_1=V_2 on E.

No radiation or growth condition belongs to C_R. Set C_C=C_R+i C_R.
For any entire complex Helmholtz solution a, denote by V_j[a]=a+t_j[a]
its outgoing sound-soft response in G_j. Entire means defined on all
of R^3 and solving (Delta+k^2)a=0 there. Existence uses only its smooth
boundary trace; no condition at infinity is imposed on a itself.
Let I_common be the complex space of these a for which V_1[a]=V_2[a]
on E. This is a mathematical comparison space, not additional measured
data. For a distribution T on S^2, define

    H_T(x)=<T(omega),exp(ik omega dot x)>.

The pairing is complex linear in T and has no conjugation. For a
function g this is integral_S2 g(omega)exp(ik omega dot x)domega.
Delta_e denotes the unit point mass at e in S^2; thus H_(delta_d)=p.

Suppose, for the conclusions below, that the original prescribed
unit-plane far fields are equal. Write their common complete field
data as F and q_j=partial_nu_j U_j. Put

    c_k=k/(8pi^2),
    chi(omega)=-i c_k conjugate(F(-omega)),
    a_sharp(x)=exp(-ik d dot x)+H_chi(x).                  (2)

Then the candidate conclusions are:

    C_R=span_R{(Re U_1,Re U_2),(Im U_1,Im U_2)},
    C_C=span_C{(U_1,U_2),(conjugate U_1,conjugate U_2)},   (3)
    I_common=span_C{p,a_sharp}.                          (4)

In particular every common response to a mathematical entire input
has full original normal sources

    q_j[a]=alpha q_j+beta conjugate(q_j),
    a=alpha p+beta a_sharp,                             (5)

for the SAME two complex constants alpha,beta on both complete walls.
Formula (5) retains every source coefficient, every critical zero,
and every resonant response. It is not a choice of free layer density.

For distributional Herglotz inputs the exact common kernel is

    {T in D'(S^2):H_T in I_common}
        =span_C{delta_d,delta_(-d)+chi domega}.           (6)

Its intersection with L^2(S^2) is {0}. The only unit plane wave
exp(ik e dot x), e in S^2, belonging to I_common is the original p.
In particular the opposite plane does not give matching complete
far fields in this case. The smooth correction chi is nonzero.

There is a resulting actual-pair exclusion. Suppose there also exist
a point o in R^3 and an orthogonal matrix R with

    A(x)=o+R(x-o),   A(D_j)=D_j for j=1,2,   Rd!=d.       (7)

Then the original F_1 and F_2 cannot agree. Central inversion of both
original obstacles is one instance of (7), with R=-Id. The curve need
not be invariant under A; other components are not deleted. This is
conditional coverage under (7), not a claim that every CB pair has
such a common symmetry or that a seed geometry is nonempty.

Accepted inputs, each at its actual stated or explicitly proved scope:

* 5c672a0e2a039ba2 and 49bf9327e2f93d1d: the complete first and second
  finite-jet calculations and their leading transports, all positive
  even origins, original exposure, and the two unit-plane real phases.
* 2c98210dc59fde04, proof Section 2: the local finite-boundary-order
  lemma for ANY real nonzero smooth Dirichlet Helmholtz solution on
  one smooth fluid side. That local lemma is proved for a general
  harmonic function before application to the unit-plane phases.
  No enlargement of its incident-field conclusion is presumed.
* edce6d1507222d53, statement part 1 and proof Sections 0--2: complete
  own-exterior source representation, outgoing uniqueness/existence
  for smooth Dirichlet trace, regularity, and zero-far-field uniqueness.

No new external theorem or numerical computation is used. The frozen
round02 STATEMENT/PROOF is not a predecessor of this manuscript.

## 2. Finite order and the bound for all common fields

We first justify why the finite-jet calculation applies to C_R, where
the incident wave and radiation condition have deliberately not been
inserted. The local lemma proved in Section 2 of fact 2c98210dc59fde04
states the following: a real harmonic function, smooth up to a smooth
graph side, zero on that graph, and nonzero on every interior open set,
has a nonzero full Taylor derivative at a boundary point. For a real
Helmholtz solution v in three dimensions, exp(kz)v(x) is harmonic in
the four-dimensional product side and inherits zero trace. Flatness
of v would give flatness of the lifted harmonic function. Thus the
same conclusion applies to every nonzero real Dirichlet Helmholtz
solution on a connected own exterior, by interior unique continuation.

For clarity, the carrying estimate in that accepted local lemma is
not boundary analyticity. For a graph x_b=f(x') with bounded second
derivatives and an interior shifted center y=A r^2 e_b, the weighted
quantities

    H_y(t)=integral v^2(t^2-|x-y|^2),
    I_y(t)=integral |grad v|^2(t^2-|x-y|^2)^2

obey monotonicity of I_y/H_y on the chosen small ball range. Comparing
centers yields for G(r)=integral v^2(r^2-|x|^2)

    log[G(r/2)/G(r/4)] <= (1+C r)log[G(r)/G(r/2)].

The product of 1+C 2^(-j)r_0 is finite, so G(r)>=c r^B for fixed
finite B. An infinite-order zero would instead give G(r)<=C_q r^(2q+b+2)
for every q, a contradiction. The complete sign and graph-center
construction is in the cited accepted proof. This is the property
used here; no factorial estimate or convergence of a boundary series
is claimed.

If V in C_R is nonzero, both entries are nonzero: a zero first entry
would force the second to vanish on E and then on its connected own
exterior. On the exposed loop, equality on the connected local common
positive quadrant gives equality of all one-sided jets. Each own-wall
zero trace supplies its corresponding wall substitution. This repeats
the exact domain argument in the accepted entrance and uses no hidden
common-fluid component.

The transverse coefficient tower of W=(1-rho)^(1/2)V therefore cannot
vanish identically: if it did, all further tangential derivatives would
make its full boundary jet zero at a curve point, contrary to the
local lemma. Its least nonzero degree l exists. The lowest PDE and
two tangent-ray values make it A_l(s)H_l with l positive even, and
the exact first transport is

    tau A_l'+[tau'/2+(l+1)delta]A_l=0.

Because tau!=0, A_l is one nonzero real constant times the accepted
positive periodic h_l. Now use the complete accepted first and second
forced rows on these actual lower coefficients. Their derivations use
only this finite PDE system, the full original wall substitutions and
periodicity; their only use of p was to ensure the original pair had
two independent phases. The present general V already has its finite
origin. Its actual periodic coefficient at degree l+4 forces
O_l^(2)=0, hence P(l)=0 by (1). Thus l is n or m.

This gives dim_R C_R<=2 without the formal sufficiency theorem. Here
is a direct linear argument also covering an infinite initial field
space. The degree-n coefficient map has image contained in R h_n H_n
and kernel consisting of pairs with all degrees through n zero. In
that kernel every nonzero pair starts at m, with coefficient in
R h_m H_m. The latter map is injective: a nonzero member of its kernel
would have a first origin beyond m, which was just excluded. Therefore
the first kernel has dimension at most one and C_R has dimension at
most two. Equivalently any three real common pairs can have their
degree-n and degree-m coefficients eliminated by a nontrivial real
linear combination, which must then be the zero pair.

Under the hypothesized original equality, Re U and Im U are independent
real pairs. A nonzero real combination has at infinity a nonzero
combination of cos(k d dot x), sin(k d dot x) plus O(|x|^-1), so it
cannot vanish in the own exterior. The accepted original entrance
gives the same independence. They fill the preceding dimension bound,
proving the first identity (3). Since the equations and zero boundary
conditions are real, real and imaginary parts of any complex common
pair belong to C_R. Complexification proves the second identity (3).
The pair U and its conjugate are independent over C because their real
and imaginary parts are independent over R.

## 3. Complete source calculation of the second incident field

For any entire Helmholtz input a, put q_j[a]=partial_nu_j V_j[a].
The same direct Green calculation as edce6d1507222d53 gives

    V_j[a]=a-S_j^+ q_j[a] in G_j,
    S_j^+ q_j[a]=a throughout D_j,                       (8)

where

    S_j^+r(x)=integral_Gamma_j exp(ik|x-y|)r(y)/(4pi|x-y|)dS_y.

Indeed the outgoing field t_j has boundary trace -a and normal trace
q_j[a]-partial_nu_j a. Its double-minus-single representation is
-D_j^+a-S_j^+q_j[a]+S_j^+partial_nu_j a. The first and last terms
sum to zero in G_j by Green's formula for the entire a inside D_j.
They sum to a in the material. This proves (8) with the same complete
source and with no inverse of an interior layer operator. The symbol
D_j^+ in this paragraph denotes the double-layer operator only,
distinct from the obstacle D_j; it is used solely in this verification.

Define S_j^- with exp(-ik|x-y|) in place of exp(ik|x-y|). Conjugating
the original source formula yields

    conjugate(U_j)=conjugate(p)-S_j^- conjugate(q_j)
      =[conjugate(p)+(S_j^+-S_j^-)conjugate(q_j)]
                                             -S_j^+ conjugate(q_j). (9)

The bracket is an entire Helmholtz function because the kernel
difference has its diagonal singularity removed. More precisely,

    (exp(ik|z|)-exp(-ik|z|))/(4pi|z|)
          =i k/(8pi^2) integral_S2 exp(ik omega dot z)domega. (10)

To check the constant, rotate z to the polar axis and integrate:
the sphere integral equals 4pi sin(k|z|)/(k|z|), continuously also
at z=0. The complete original FF4 source convention is

    F(omega)=-integral_Gamma_j exp(-ik omega dot y)q_j(y)dS_y.

Consequently

    integral_Gamma_j exp(-ik omega dot y)conjugate(q_j(y))dS_y
                                      =-conjugate(F(-omega)).

Substitution into (9)--(10) makes the bracket exactly a_sharp in (2),
independent of j. Thus conjugate(U_j) is the outgoing response to this
specific derived entire input: its scattered part is -S_j^+bar q_j.
This is not a claim that it is the outgoing response to the bare
opposite plane. All of the smooth correction chi is retained.

Now take any a in I_common. By (3) its actual pair is
V_j[a]=alpha U_j+beta bar U_j with the same constants on both exteriors.
Taking complete own-wall normal traces gives the first formula (5).
Comparing (8) with the linear combination of the original formula and
(9) gives a=alpha p+beta a_sharp on G_j. Both sides are entire, so
the identity holds everywhere by interior continuation. Conversely,
each such input has the displayed combination as its outgoing response
and hence is common. This proves (4)--(5).

The far field F is nonzero. Otherwise the original outgoing s_j has
zero far field and is zero in its connected own exterior by the
accepted zero-far-field argument. Its total field would be p, whose
modulus is one on every real wall point, contradicting the complete
zero boundary trace. Therefore chi!=0.

This calculation supplies the actual complete-source map on the two
columns, not merely a named matrix. In a real basis its entire input
distributions are

    T_R=(delta_d+delta_(-d)+chi domega)/2,
    T_I=(delta_d-delta_(-d)-chi domega)/(2i).              (11)

They obey H_(T_R)->Re U_j and H_(T_I)->Im U_j in both original exteriors.
The scalar c_k and the sign in chi use exactly FF4. Formula (11)
agrees with main's separately exposed 18:19 source-interface advice;
that advice is not a premise of the derivation (8)--(10).

## 4. Distributional injectivity and the actual restrictions

We give the injectivity of T->H_T explicitly. If H_T=0, differentiation
at x=0 shows <T,omega^alpha>=0 for every multiindex alpha, since k>0.
For integer N>=0 define the polynomial kernel

    K_N(omega,eta)=(N+1)/(4pi) ((1+omega dot eta)/2)^N.

It is nonnegative and its omega integral is one. For every fixed
epsilon>0, the mass outside |omega-eta|<epsilon tends to zero uniformly
in eta; there the parenthesized factor is at most 1-epsilon^2/4.
For any continuous f, the averages K_N f converge to f uniformly,
by splitting that small cap and its complement and using uniform
continuity. The operators commute with rotations because the kernel
depends only on the dot product and the measure is rotation invariant.
Differentiating this identity shows commutation with every rotation
vector field, and then with every finite product of these fields.
They span the tangent directions of S^2 locally; on a finite chart
cover their products control all fixed C^l seminorms. Thus for smooth
f, K_N f -> f in C-infinity. For each N the function K_N f is a
polynomial in eta, of degree at most N. All its T pairings vanish.
Continuity of the distribution gives <T,f>=0 for every smooth f,
and hence T=0. This proves distributional injectivity without a
boundary-series convergence assumption.

Combine injectivity with (4) to obtain (6). If a measure with L^2
density g were alpha delta_d+beta delta_(-d)+beta chi domega, its
point masses at the distinct points d and -d would have coefficients
alpha and beta. An L^2 density has zero mass at individual points,
so alpha=beta=0 and then g=0. This proves the regular Herglotz
restriction. It applies to mathematical test waves; no equality for
any such wave was assumed as physical input.

For a unit plane in direction e, distributional injectivity says

    delta_e=alpha delta_d+beta delta_(-d)+beta chi domega. (12)

If e is neither d nor -d, its mass at e contradicts (12). If e=-d,
the two atomic coefficients force alpha=0 and beta=1, leaving
chi=0, contrary to Section 3. If e=d, alpha=1,beta=0 works. This
proves the single matched direction assertion, including the
nontrivial opposite-direction case which cannot be decided by
atomic supports alone.

## 5. A genuine scoped consumer from a common exact symmetry

Assume (7) for the original pair. If the original far fields matched,
the known pair U would provide the transformed mathematical fields

    V_j(x)=c_A^(-1) U_j(A^(-1)x),
    c_A=exp(ik d dot(o-R^(-1)o)).

The Euclidean Helmholtz operator is invariant under the orthogonal
part R. Since A preserves each original material, these fields lie
on the same complete own exteriors and vanish on the same whole walls.
Their incident terms are exactly exp(ik(Rd) dot x), with coefficient
one. Their scattered terms remain outgoing under the isometry.
The isometry maps E to itself, so equality of U_1,U_2 on E gives
equality of V_1,V_2 there. Thus this particular transformed plane is
a mathematical member of I_common. Section 4 forces Rd=d, contradicting
(7). This proves the scoped exclusion from the original one-plane
data without requesting a second measurement.

This extra symmetry is not implied by CB or by the two-root condition.
For a common rotation or reflection it can be checked on the given
original walls. No wall is perturbed, no physical counterpair is
constructed, and no nonemptiness of the subclass is asserted.

## 6. First unpaid arrow and failed shortcuts

For a completely unrestricted original two-root, Gamma=0 candidate,
the paid chain in this manuscript is

    original matching unit plane
      -> all smooth common fields have exactly two real dimensions
      -> exact entire-input space (4), with full linked correction chi
      -> no nonzero regular Herglotz common input and no second plane.

An exact common symmetry moving d supplies the missing second plane
and therefore a contradiction. Without it, the first unpaid arrow is
an independent construction of a nonzero regular common input, a
second matched plane, or another incompatibility with (4) from the
original two walls. None is supplied by the formal periods.

Two attempted shortcuts fail for precise reasons. First, replacing
the conjugate response by the response to exp(-ik d dot x) deletes
the nonzero full term H_chi in (9); outgoing uniqueness then does not
justify the replacement. Second, approximating delta_d by L^2 angular
densities yields approximate, not exact, common data. The exact kernel
on L^2 is zero by Section 4. Compactness or smoothness of a far-field
map does not turn convergence of residuals into membership of its
kernel or bound an inverse on this range. No such lower bound is
proved here.

The local analytic-extension alternative also has a recorded limitation:
the complete accepted local diagnostic in 2c98210dc59fde04, part 6 and
proof Section 10, has two smooth nonanalytic zero sheets and a field
smooth on both true fluid sides whose finite edge jets do not reconstruct
its actual values. That diagnostic is not a global same-plane pair or
a closed nonzero-twist loop; it is used only to reject deriving boundary
Taylor convergence from open-fluid analyticity alone. No construction
route has been reopened.

Classifications: NECESSARY_CONSTRAINT through (6), and
SCOPED_PAIR_EXCLUSION under the explicit common symmetry (7).
Native status: AUTHOR_UNVERIFIED, zero submissions. The unrestricted
two-root case, P identically zero, general X, N and CB remain OPEN.
