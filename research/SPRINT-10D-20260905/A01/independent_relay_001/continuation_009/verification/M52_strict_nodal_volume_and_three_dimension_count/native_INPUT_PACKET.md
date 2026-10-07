Run_id: 20260909T000634Z_4972252e1132. Statement: # Strict physical nodal volumes and a three-dimensional component count

Fix k>0 and d in S^2. An admissible obstacle is a bounded open
D subset R^3 with compact one-sided C-infinity boundary and connected
exterior G_D=R^3 minus closure(D). Neither D nor its boundary need
be connected. Its physical total field is

    U_D(x)=exp(ikx.d)+u_D^s(x),

solves (Delta+k^2)U_D=0 in G_D, has zero Dirichlet value on its WHOLE
boundary, and has an outgoing scattered part. All far fields below
use one common normalization and this SAME coefficient-one plane wave.

Define H10(Omega) as the H1 closure of compactly supported smooth
functions for every open set Omega, regardless of boundary regularity.
Dirichlet eigenvalues are the variational eigenvalues of -Delta on
this space, counted with real multiplicity. Put

    c_k=4pi^4/(3k^3).

The following conclusions hold.

## A. Strict spectral and volume necessities

For any physical field U_D and any nonempty bounded connected open
Omega subset G_D on whose whole boundary U_D vanishes continuously,
its restriction is a nonzero H10(Omega) Helmholtz eigenfunction.
Here U_D on closure(G_D) denotes its smooth exterior-continuous
extension, so this boundary statement permits contact with partial D.

The real fields Re U_D and Im U_D restricted to Omega are linearly
independent, and

    lambda_1(Omega)<k^2,   lambda_3(Omega)<=k^2.

Every nonzero real phase projection
f=A Re U_D+B Im U_D, (A,B)!=(0,0), changes sign in Omega.
Each connected component N of {f>0} or {f<0} within Omega satisfies

    |N|>c_k.

In particular |Omega|>2c_k=8pi^4/(3k^3). For each such f its
number q of nodal domains in Omega is finite and |Omega|>q c_k.
No boundary regularity of Omega or N is assumed.

If D_1!=D_2 are admissible obstacles with equal full complex far
fields, let E be the unbounded component of G_1 intersect G_2
and H_j=G_j minus closure(E). At least one H_j is nonempty.
Every connected component Omega of every nonempty H_j is a
region satisfying all the preceding assertions for U_j.
No equality on a bounded common-exterior component is assumed.

The strictness uses the Faber--Krahn equality case and the exact
nondecaying physical plane wave. It supplies no uniform positive
margin above c_k or 2c_k.

## B. Three-dimensional count and the full original-class encoding bounds

Fix one admissible D_0, and let F be the family of all admissible
obstacles with its full complex far field for this fixed k,d,p.
There are common R>0 and L>R such that every closure(D), D in F,
is contained in B_R and every U_D is nonzero for |x|>=R. Fix such
R,L and put

    M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2},
    J_3=floor(M/3).

Then:

1. For every D in F, {x in G_D:U_D(x)!=0} has exactly one unbounded
   connected component and at most J_3 bounded connected components.
   Each bounded component is contained in B_R.
2. For each fixed D in F there are at most 2^J_3 unbounded common
   exteriors E(D,H), H in F. Equivalently there are at most that
   many filled unions R^3 minus closure(E(D,H)).
3. At most 2^J_3 members H in F contain a given D in F.
   Every subfamily of F totally ordered by inclusion has at
   most J_3+1 members.
4. There exist actual members D_0,D_1,...,D_s, with
   s<=2^J_3-1, whose filled union contains every H in F.
   Precisely, if E_* is the unbounded component of the
   intersection of those exteriors and K=R^3 minus closure(E_*),
   then K is bounded regular open, G_K=E_* is connected, and
   every H in F is contained in K. Their common exterior field
   has the same plane and far field and extends continuously
   by zero to the whole boundary of K.

No smoothness or admissibility of K is asserted, and no arbitrary
smaller filling is identified from its exposed envelope alone.
The new count is 3N<=M, improving the retained 2N<=M, by adjoining
each bounded complex component's positive first eigenfunction.

## C. Proof dependencies and exact scope

The full proof.md contains the complete new independent proof,
a precise Faber--Krahn dependency/primary-source locator, and the
complete retained c005/complex_envelope_refinement/PROOF.md.
No prior verification verdict is a premise. The imported
Faber--Krahn assertion is for arbitrary finite-volume open sets
with H10 defined by closure; only equality modulo null sets
with a ball is used. No other p-Laplacian or HKS conclusion is
needed, and no paper is used to infer original obstacle uniqueness.

The repeated phase-winding theorem is not a new theorem of this
packet. These statements do not prove unrestricted finiteness or
singleton uniqueness of F, construct an original physical pair,
or impose extra topology, analyticity or symmetry on the original
obstacle class. For the fixed symmetric cube the low spectral
counts are 0,1,4,...; the formal J_3=0 condition M<=2 does not
create a new small cube-parameter interval by itself.

. Proof:
# Complete proof: strict nodal volumes and the three-dimensional count

This is one complete scoped candidate for a separate fresh check.
It keeps the original fixed k>0,d and coefficient-one plane.
The accompanying retained proof is supplied in full as an appendix;
no historical correct/PASS report is a mathematical premise.

## 1. Physical and variational foundations

Write p(x)=exp(ikx.d), G_D=R^3 minus closure(D), U_D=p+u_D^s.
Smooth exterior Dirichlet regularity gives a smooth extension of U_D
and its derivatives up to each original boundary patch, with zero
trace. On closure(G_D) intersect any fixed ball, U_D and its first
derivatives are bounded: use a finite cover of the compact original
boundary and interior regularity on the remaining compact part.
No uniform derivative bound over different obstacles is claimed.

Interior Helmholtz solutions are real analytic and satisfy unique
continuation on connected open sets. For example multiplying a real
Helmholtz solution by exp(kt) gives a harmonic function in one extra
variable, which explains the analyticity used here. The outgoing
scattered field is O(1/|x|) uniformly at infinity. A radiating field
with zero far field is zero outside a containing ball by Rellich;
the spherical-mode proof of this fact is included in the retained
appendix, Section 1. Only the unbounded common-exterior continuation
follows for two obstacles.

Each one-sided smooth D is regular open: D=int(closure D).
Its exterior is connected by hypothesis. No connectedness of an
arbitrary intersection of two exteriors is assumed.

For any bounded open A, H10(A) embeds into H10 of a containing cube
by zero extension of its compactly supported smooth approximants.
Compactness of the containing cube's H10 to L2 embedding proves
compactness for A. Poincare's inequality and the usual real
self-adjoint variational construction therefore give positive
discrete Dirichlet eigenvalues on H10(A), with min-max principle,
even if partial A has no regularity.

The elementary Sobolev truncations used below obey the a.e. chain
rule. In particular, for real f in H1,

    T_epsilon(f)=sign(f)(|f|-epsilon)_+,
    grad T_epsilon(f)=1_(|f|>epsilon) grad f,

and grad f=0 almost everywhere on {f=0}. These are the ordinary
Sobolev level-set/chain-rule facts, not a trace theorem on a wild
boundary.

The only extra isoperimetric dependency is the classical
Faber--Krahn assertion, for every nonempty finite-volume open
A subset R^3,

    lambda_1(A)>=pi^2(4pi/(3|A|))^(2/3).                (1.1)

Equality implies agreement modulo a Lebesgue-null set with an open
ball of volume |A|. The exact scope, source and equality convention
are given in PRIMARY_DEPENDENCY.md, supplied as a complete companion.
We do not import a literal geometric equality assertion for arbitrary
rough domains, or the paper's nonlinear spectral results.

## 2. Compact truncations give H10 on the actual rough regions

Let A be a bounded open set and let f be real, H1(A), continuous
on closure A, and zero on partial A. The set

    K_epsilon={x in closure A:|f(x)|>=epsilon}

is compact and disjoint from partial A. The function
T_epsilon(f) has compact support in A and belongs to H1(A).
Extend it by zero and mollify within a neighborhood of that compact
support; this proves T_epsilon(f) in H10(A). Moreover
|f-T_epsilon(f)|<=epsilon, and

    grad(f-T_epsilon(f))=1_(|f|<=epsilon) grad f.

Dominated convergence and the Sobolev level-set fact give H1
convergence to f. Closedness proves f in H10(A).
Apply this separately to the real and imaginary components for a
complex field. This argument requires neither a Lipschitz boundary
nor a trace operator on A.

Now let Omega be any bounded connected open subset of a physical
G_D with continuous zero U_D value on its whole boundary. Its closure
is contained in closure(G_D), so the boundedness facts in Section 1
give U_D in H1(Omega) intersect C(closure Omega). The preceding
argument gives H10(Omega). The interior PDE, tested first with
compactly supported smooth functions and then by density, gives

    integral_Omega grad f.grad g=k^2 integral_Omega f g  (2.1)

for every pair f,g in the real span of Re U_D and Im U_D.
In particular the restriction is a weak Dirichlet eigenfunction
once its nontriviality is established below.

## 3. Physical independence, the first eigenfunction, and sign change

Put v=Re U_D and w=Im U_D. Suppose Av+Bw=0 on a nonempty
open subset of G_D, with A,B real. Analytic continuation in the
connected original exterior would make it zero everywhere there.
At points x=rd with r large,

    Av(rd)+Bw(rd)=A cos(kr)+B sin(kr)+O(1/r).

If (A,B)!=(0,0), choose theta_0 with
A cos(theta_0)+B sin(theta_0)=sqrt(A^2+B^2)>0 and set
r_n=(theta_0+2pi n)/k for sufficiently large n. The displayed
quantity tends to that positive value, a contradiction.
Thus v,w are independent on every nonempty exterior open set.
In particular neither the complex restriction nor any nonzero
real phase projection is zero identically on Omega.

For completeness, the first eigenvalue on a bounded connected
open Omega is simple and has a strictly positive eigenfunction.
Compactness supplies a Rayleigh minimizer. Its absolute value is
also a minimizer, hence solves -Delta phi=lambda_1 phi weakly.
Interior elliptic regularity makes it smooth; Delta phi<=0 and
the strong minimum principle make this nonzero nonnegative
function strictly positive. Every nonzero first eigenfunction
is itself a minimizer, so its absolute value is strictly positive.
If that eigenspace had dimension at least two, a nonzero real
linear combination could be chosen to vanish at one prescribed
interior point. Its absolute value would then contradict strict
positivity. This proves simplicity.

Equation (2.1) and independence give two eigenfunctions at k^2.
It follows that

    lambda_1(Omega)<k^2.                                (3.1)

If phi_1>0 is the first eigenfunction, testing the two weak
eigenfunction equations against each other yields

    integral_Omega phi_1 v=integral_Omega phi_1 w=0.    (3.2)

The mixed gradient products are zero as well. Their span with
phi_1 is three-dimensional and has every Rayleigh quotient <=k^2;
hence lambda_3(Omega)<=k^2 by min-max. Finally (3.2) holds for
every nonzero real projection f=Av+Bw. A nonzero continuous
function of only one sign would have a strictly nonzero integral
against phi_1. Thus every such f changes sign.

## 4. Every real nodal domain exceeds the threshold strictly

Fix nonzero f=Av+Bw in Omega and a connected component N of
{f>0} or {f<0} within Omega. It is a bounded open set.
At an interior boundary point of N, continuity and connectedness
of a sufficiently small sign ball force f=0. At a boundary point
on partial Omega the same is true by the whole zero trace of U_D.
Thus f|N is continuous on closure N and zero on partial N.
It belongs to H1(N) by the bounded physical gradient, and Section 2
gives f|N in H10(N). Its inherited Helmholtz equation implies

    integral_N |grad f|^2=k^2 integral_N f^2.

The function is nonzero. Its quotient and (1.1) give

    k^2>=lambda_1(N)>=pi^2(4pi/(3|N|))^(2/3),

or |N|>=c_k, where c_k=4pi^4/(3k^3).

Suppose equality held. Then lambda_1(N)=k^2 and equality holds
in Faber--Krahn. There is a ball B=B(c,pi/k) with
|N symmetric-difference B|=0. Let F be the zero extension of
f|N to R^3. From H10(N), F belongs to H1(R^3), with gradient
1_N grad f. It is also continuous: interior continuity and the
continuous zero value on partial N give continuity across that
boundary. Since N is bounded its closed support is compact.

We have F=0 almost everywhere outside B. Continuity makes F
zero everywhere outside B and on partial B: any exterior point
where F were nonzero would have a positive-measure nonzero
neighborhood, and boundary values follow by continuity.
Its restriction to B is therefore in H10(B) by Section 2.
The null-set equality and zero-extension gradient formula give

    ||grad F||_(L2(B))^2=k^2||F||_(L2(B))^2.

This is the first Rayleigh quotient of that ball. Simplicity
identifies F on B with

    g(x)=C sin(k|x-c|)/|x-c|, C!=0 real,                (4.1)

including its removable value at c. To check the ball facts without
an unstated radius constant, the radial function in (4.1) is
positive for 0<|x-c|<pi/k, has zero boundary trace, belongs to
H10(B), and solves -Delta g=k^2g. The sign characterization by
orthogonality to a positive first eigenfunction forces its
eigenvalue to be lambda_1(B). Thus lambda_1(B)=k^2; the same
scaling also gives lambda_1(B_1)=pi^2 in (1.1).

The even power series of sin(kr)/r proves that g is an entire
real-analytic Helmholtz field in R^3. The open set N intersect B
is nonempty, since the two open sets agree modulo null sets and
have positive volume. There f=g. Their difference is analytic
on the connected original G_D and vanishes on this open subset,
so f=g throughout G_D.

But g(rd)=O(1/r), whereas the phase subsequence from Section 3
has f(r_n d) tending to sqrt(A^2+B^2)>0. This contradiction proves

    |N|>c_k.                                           (4.2)

No equality of N and B as open sets was required. No field was
continued across its obstacle: only the independently entire g
was compared with f on connected G_D.

Section 3 supplies at least one positive and one negative nodal
domain, so |Omega|>2c_k. Distinct nodal domains are disjoint;
a bounded finite-volume Omega cannot contain arbitrarily many
sets of volume >c_k. Their number q is finite, and summing
the strict inequalities gives |Omega|>q c_k. No assertion that
the nodal set itself has measure zero is needed for this summation.

## 5. Construction of the rough discrepancy regions from an actual pair

Let D_1!=D_2 have the same full far field, G_j their connected
individual exteriors, and E the unbounded connected component
of G_1 intersect G_2. Rellich outside a common ball followed by
continuation in E gives U_1=U_2 on E. No equality in another
component is inferred.

The open sets H_j=G_j minus closure E are bounded: outside a ball
containing both obstacles the connected exterior belongs to E.
At least one H_j is nonempty. Indeed distinct regular-open
obstacles have a point in D_2 minus closure D_1 or vice versa.
If both differences were empty, openness and D_j=int(closure D_j)
would give both inclusions and equality. A point in the first
difference lies in G_1 and in the interior of D_2. This interior
is disjoint even from closure E, so the point belongs to H_1.

Take a connected component Omega of any nonempty H_j. It is
open, connected and bounded. A boundary point of Omega cannot
lie in H_j: a small connected ball in H_j meeting Omega would
place that point in Omega. Therefore

    partial Omega subset partial G_j union partial E.

Furthermore partial E subset partial D_1 union partial D_2.
Any point approached from E is in both closed exteriors. If it
were interior to both, a small connected common-exterior ball
meeting E would make it an interior point of E, a contradiction.

On partial D_j, U_j has zero trace. If x belongs to
partial E intersect G_j, it lies on the other obstacle's
boundary. Approach it through E, where the fields agree;
the other field's smooth zero exterior trace gives U_j(x)=0.
These cases prove continuous zero U_j on all of partial Omega.
The bound and continuity in Section 1 apply on its compact
closure. Sections 2--4 therefore apply to every such Omega,
proving all the assertions in statement A.

This construction uses H_j rather than the raw obstacle set
difference. It includes hidden bounded common-exterior pockets
without making a false continuation assertion about them.

## 6. Common localization and the three-dimensional count

For clarity we recall the needed localization, also proved in
complete detail in the appended retained proof. Choose A>0 with

    closure D_0 subset B_A,
    |u_D0^s(x)|<1/2 for |x|>=A.

For any nonempty competitor H, a farthest point q of closure H with
|q|>=A would be on partial H. The ray tq, t>1, is in both
exteriors and joins infinity. On that ray U_H=U_D0; taking
t down to 1 gives zero U_H trace against |U_D0(q)|>1/2,
a contradiction. Thus all closed competitors lie in B_A.
Choose R>A and L>R. All fields agree with U_D0 outside B_R,
so they are nonzero there. Fix Q=(-L,L)^3 and M as stated.

For fixed D, the region |x|>=R is connected and contained in
{U_D!=0}. Every unbounded component meets it, so there is
exactly one unbounded complex nonzero component. Every bounded
one Omega lies in B_R. Its whole boundary value of U_D is zero:
an interior nonzero boundary point would have a nonzero ball
meeting and contained in the component, and an original boundary
point has zero physical trace. Thus Sections 2 and 3 give the
independent eigenfunctions v,w and a positive first eigenfunction
phi_Omega with eigenvalue strictly below k^2.

Extend these three functions by zero into Q. For v,w the H10
and mixed-energy assertions follow from Section 2, or from the
full amplitude-cutoff construction in the retained Section 3.
For phi_Omega, zero extension is justified directly by extending
its C_c-infinity(Omega) approximants, hence belongs to H10(Q).
Each weak gradient is zero outside its own component.
Different components are orthogonal in both L2 and gradient
inner products. Within a component phi_Omega is orthogonal
to v,w in both products by (3.2), and (2.1) controls the v,w span.

For m distinct components their extended direct sum has dimension
3m and, for every F in that sum,

    ||grad F||_(L2(Q))^2<=k^2||F||_(L2(Q))^2.           (6.1)

The three directions are counted separately even though the
positive-first-eigenfunction direction has strictly lower energy.

The real cube sine basis

    phi_n(x)=L^(-3/2) product_(j=1)^3
                 sin(n_j pi(x_j+L)/(2L))

has eigenvalues lambda_n=pi^2|n|^2/(4L^2), and for H10(Q)

    ||F||_2^2=sum |c_n|^2,
    ||grad F||_2^2=sum lambda_n |c_n|^2.

These follow by odd Fourier extension and Parseval first for
compactly supported smooth F, then by H10 density. A nonzero
F orthogonal to the M modes with lambda_n<=k^2 has strictly
larger Rayleigh quotient than k^2. If 3m>M, dimension counting
provides such an F in (6.1), a contradiction. Hence 3m<=M.
An infinite collection would contain a finite one violating this
bound. Therefore N_D<=floor(M/3)=J_3, uniformly for all D in F.

This proof does not need Faber--Krahn: the volume and count
conclusions have distinct quantitative dependencies.

## 7. Complete encoding and containing-competitor consequences

We give the reconstruction details to specify exactly how the
new count enters the old original-class conclusions. Fix D in F
and list its bounded complex nonzero components Omega_1,...,Omega_N,
where N<=J_3. For a competitor H set E=E(D,H).

At q in partial E intersect G_D, a common-exterior ball would
make q interior to E, and an interior point of H could not be
approached from E. Thus q lies on partial H. Equality on E and
the zero exterior trace of U_H give U_D(q)=0. Each connected
component of {U_D!=0} is path connected. If it met both E and
its complement, a path within it would meet such a zero point.
Thus each component is either wholly included or wholly excluded.
The unique unbounded component is included. Every excluded
component is one of the N bounded ones.

Let I(H) be its excluded index set, and A_I the union of all
complex nonzero components except the bounded ones with index
in I. Then A_(I(H))=E intersect {U_D!=0}. The latter is dense
in E, since U_D has no open zero set.

The set E is regular open RELATIVE to G_D. At a relative
boundary point q, the argument above places q on partial H.
A one-sided H boundary chart contained in G_D contains open
pieces of H in every neighborhood of q, disjoint from closure E.
So q cannot be interior to the relative closure of E.
Consequently

    E=int_(G_D)(closure_(G_D) A_(I(H))).                (7.1)

This proves that the excluded finite index set determines E,
giving at most 2^N<=2^J_3 possibilities. It does not determine
all obstacles sharing E.

For any finite list A_0,...,A_s of competitors, let O be the
unbounded component of the complement of the union of their
closures. Any q in partial O is on at least one partial A_j:
a point outside all closures has a connected complement ball,
and a point in an obstacle interior cannot be approached from O.
The one-sided interior of this A_j provides in every neighborhood
of q an open set disjoint from closure O. Hence O is regular open.
For K=R^3 minus closure O, elementary complement/interior identities
give

    K=int(closure K),   R^3 minus closure K=O,
    partial K=partial O.                               (7.2)

It is bounded and contains all A_j. The common physical fields
agree on O since it lies in every pair's unbounded common exterior.
At q in partial O choose one A_j with q on partial A_j.
Along O its field is the common field and tends to zero at q.
This proves continuous whole zero trace, including at junctions;
no regularity of K is claimed. Applying this to D,H proves
the equivalent filled-union formulation in statement B.2.

If D subset H, connectedness gives E(D,H)=G_H, and
regular openness recovers H from that exterior. Thus at most
2^J_3 competitors contain D. For a strict finite inclusion
chain use its smallest member as reference. The exteriors
strictly decrease, so (7.1) forces strict growth of excluded
index sets. There are at most N strict steps. Therefore chains
have at most J_3+1 members, also for arbitrary totally ordered
subfamilies, since any larger one would contain a forbidden
finite chain.

Finally with D_0 as reference choose one actual representative
for every attained E(D_0,H), choosing D_0 for its own exterior.
There are q<=2^J_3 representatives, hence at most 2^J_3-1 others.
Let E_* and K be their finite common exterior and filled union.
For any H, choose its representative D_j. The connected
unbounded E_* lies in E(D_0,D_j)=E(D_0,H), so is disjoint from
H. Since H is open it lies in int(R^3 minus E_*)=K.
Equation (7.2) and the preceding trace argument give all of
statement B.4.

## 8. Dependency, duplication and original-goal boundary

The retained appendix is the complete earlier complex-envelope
proof, with its original factor-two conclusion preserved rather
than silently edited. The new Sections 3 and 6 prove the factor
three, and Section 7 shows its substitution in every listed
encoding conclusion. The repeated phase-winding theorem is
not asserted as a new conclusion and is not a dependency.

The strict nodal-volume proof uses only the exact Faber--Krahn
assertion (1.1) with its necessary equality case modulo null sets,
plus the physical continuation and plane-wave asymptotic.
No rough domain is assumed smooth, and no regularity of its
trace map or phase lift is introduced.

These restrictions do not force M to be small, the envelope
to be an admissible obstacle, or different hidden fillings
to agree. For the stated symmetric cube, M takes the small
values 0,1,4,..., so the formal zero-index condition M<=2
does not by itself provide a new cube-size regime.

The unrestricted original fixed-plane uniqueness/counterexample
alternative remains open. This packet is prepared only; its author
has not submitted it, called a verifier, changed any frozen source,
or operated on B, Git, publication state or the Goal.

# Complete accompanying file: PRIMARY_DEPENDENCY.md

Role: exact primary quantitative dependency.

````````text
# Exact primary dependency: Faber--Krahn on arbitrary open sets

This is the sole additional quantitative paper theorem needed for
the strict-volume part. The three-dimensional spectral count does
not depend on it.

**Dependency used.** If A subset R^3 is nonempty, open and of
finite volume, let lambda_1(A) be the infimum of the Dirichlet
Rayleigh quotient over H10(A), with H10 defined as the closure
of compactly supported smooth functions. Then

    |A|^(2/3) lambda_1(A) >= (4pi/3)^(2/3) pi^2.

If equality holds, there is an open ball B with |B|=|A| and
|A symmetric-difference B|=0.

Only this necessary equality conclusion is used. There is no
assertion that an arbitrary rough open A literally equals B:
removal of capacity-zero sets must not be excluded silently.
No topological or boundary-smoothness assumption is added to A.

**Primary source actually read for this packet.** Lorenzo Brasco
and Giovanni Franzina, *On the Hong-Krahn-Szego inequality for the
p-Laplace operator*, author-hosted complete primary PDF:

https://cvgmt.sns.it/media/doc/paper/520/HKSp_final_rev.pdf

The exact locator in its printed pagination is Section 2, printed
page 7, the assertion headed “Faber-Krahn Inequality”, equation
(2.6). The Sobolev-space definition and weak problem are on printed
page 4; the connected first-eigenfunction assertions are Theorems
2.3 and 2.4 on printed pages 4--5. Section 3, printed pages 7--9,
contains the nodal-domain argument for the two-ball bound.

The local primary PDF and existing complete pdftotext extraction,
both byte-bound in SOURCE_MANIFEST.json, are

    .runtime/generation/data/relay001/continuation_009.refs/
        nodal_brasco_franzina_hks.pdf
        nodal_brasco_franzina_hks.txt

relative to independent_relay_001. The extraction through Section 3
was read directly during preparation of this packet. No new
download, extraction, installation or numerical run was needed.
The full PDF/extracted paper is not copied into this public packet.

**Applicability.** The primary statement allows every finite-volume
open subset of R^N and 1<p<infinity. We use only p=2,N=3.
Its gradient-norm closure definition agrees with H10 defined in
the H1 norm on bounded sets by Poincare. The unit-ball first
eigenvalue at p=2,N=3 is pi^2; PROOF_MAIN.md Section 4 checks the
radial eigenfunction and radius normalization. Thus its equation
(2.6) gives exactly the displayed inequality.

The paper phrases equality as a ball. The present application
deliberately retains only equality modulo null sets, the ordinary
measure-theoretic necessary conclusion of Faber--Krahn, which also
follows from the equality case of the classical symmetrization/
isoperimetric argument. This weaker conclusion suffices because
the physical nodal restriction is extended continuously by zero
before it is compared with a ball eigenfunction.

The source recalls rather than newly proves the classical
Faber--Krahn inequality. Accordingly it is explicitly an imported
standard isoperimetric theorem here, not a theorem claimed proved
from scratch by this packet. The physical strictness is proved
in full in PROOF_MAIN.md Section 4. The sign and simplicity facts
needed here are proved independently in Section 3, so no nonlinear
or disconnected-set p-Laplacian spectral statement is imported.
Neither the quantitative stability results nor the full HKS
theorem are used.

No claim about the original inverse obstacle problem is attributed
to this primary paper.
````````

# Complete accompanying file: dependencies/COMPLEX_ENVELOPE_PROOF.md

Role: complete retained complex-envelope proof; its old factor-two conclusion is unchanged.

````````text
# Complete proof using complex nonzero components

This proof establishes the exact statement in STATEMENT.md. It includes
the exterior matching, localization, H10 and spectral arguments, relative
regular-open reconstruction, and finite-envelope geometry in full. No
previous verifier verdict or unproved real-component encoding is used
as a premise. The two-dimensional contribution of each bounded complex
nonzero component is proved rather than assumed.

## 1. Physical background and a uniform containing ball

For a smooth one-sided sound-soft obstacle, the total field is smooth
up to each exterior boundary chart, has zero trace there, and is real
analytic in its connected exterior. Its scattered part has the uniform
far-field expansion

    u_D^s(r omega)=exp(ikr) F_D(omega)/r+O(r^-2).

These are the usual properties of the smooth exterior Dirichlet
scattering solution specified in the statement. Analyticity is an
interior property of the constant-coefficient equation; no analyticity
of the obstacle boundary is required. For instance, locally
U_D(x) exp(kt) is harmonic in four real variables, which gives this
interior analyticity.

For completeness, equal far fields imply equality on precisely the
unbounded common exterior. Outside a ball containing a pair of
obstacles, their scattered-field difference is outgoing and has zero
far field. Its coefficient in any spherical harmonic of degree l
satisfies

    a''+(2/r)a'+(k^2-l(l+1)/r^2)a=0.

The outgoing condition selects a=c h_l^(1)(kr). The coefficient of
exp(ikr)/r in this mode is c(-i)^(l+1)/k, so the zero far field makes
c=0. Completeness of spherical harmonics gives equality outside the
ball. Interior analyticity and connected continuation extend this
equality to E(D,H), the unbounded component of the common exterior.
No equality on other components is inferred.

Choose a>0 such that closure D0 subset B_a and

    |u_D0^s(x)|<1/2 for |x|>=a.

Then |U_D0(x)|>1/2 there. If a competitor H has a farthest closed-set
point q with |q|>=a, q is on its boundary, and the whole ray tq, t>1,
lies outside both closed obstacles and connects to infinity. It lies
in E(D0,H). Taking t down to 1 contradicts the zero exterior trace
of U_H and the continuous nonzero value of U_D0 at q. Thus every
closed H lies inside B_a.

Fix any R>a and L>R. All fields in F match outside B_R and satisfy

    |U_D(x)|>1/2 for |x|>=R, D in F.                   (1.1)

This choice of R and L is independent of the later reference D. A
one-sided smooth obstacle is regular open: D=int(closure D). In
particular its exterior determines it by

    D=R3 minus closure G_D.                            (1.2)

If empty obstacles are allowed, the same arguments apply, with their
zero scattered field and empty boundary.

## 2. Every open part of a physical exterior has two real field directions

Fix D in F and write

    v=Re U_D, w=Im U_D.

Suppose real constants b,c satisfy bv+cw=0 on a nonempty open subset
of G_D. The function bv+cw is real analytic in connected G_D and
therefore vanishes throughout it. For large positive r on the ray x=rd,
the coefficient-one incident wave and the far-field decay give

    v(rd)=cos(kr)+O(1/r),
    w(rd)=sin(kr)+O(1/r).

Using r=2pi n/k and letting n tend to infinity yields b=0. Using
r=(2pi n+pi/2)/k yields c=0. Consequently v and w are real-linearly
independent on every nonempty exterior open subset. This statement
uses k>0, the fixed nonzero plane wave, and the connected exterior.
It need not hold in an isolated bounded cavity or for a real-valued
standing-wave model; neither is substituted here.

In particular U_D is nontrivial and cannot vanish on an open subset of
G_D. Its complex zero set has empty interior.

## 3. Compact cutoffs on one bounded complex nonzero component

Let Omega be a bounded connected component of

    T_D={x in G_D : U_D(x) != 0}.

The region |x|>=R is connected and contained in T_D by (1.1). Every
unbounded component of T_D meets that region and hence is the same
component. Thus T_D has exactly one unbounded component, while every
bounded component Omega is contained in B_R.

The continuous exterior field is zero on the whole boundary of Omega.
Indeed, a point of that boundary in G_D with nonzero value would have
a ball in T_D meeting Omega and hence lie in Omega itself. A boundary
point outside G_D must lie on partial D, where the trace is zero; it
cannot lie inside the open set D.

On a compact neighborhood of closure B_R, v,w and their exterior
gradients are bounded. To see that there is no boundary singularity
hidden here, use smooth up-to-boundary charts on the compact smooth
boundary, together with a finite interior cover. The field extended
by zero into D is continuous on this compact neighborhood. We use
these facts only for this fixed D; no uniform derivative bound over F
is needed.

Put rho=|U_D|=(v^2+w^2)^(1/2). On Omega, rho is positive and smooth,
with

    grad rho=(v grad v+w grad w)/rho,
    |grad rho| <= (|grad v|^2+|grad w|^2)^(1/2)
                 =: |grad U_D|.                       (3.1)

Choose a smooth real function chi on [0,infinity) with

    0<=chi<=1, chi(t)=0 for t<=1, chi(t)=1 for t>=2,
    |chi'(t)|<=C_chi.

For epsilon>0 define on Omega

    v_epsilon=chi(rho/epsilon) v,
    w_epsilon=chi(rho/epsilon) w.                       (3.2)

Their supports lie in

    closure Omega intersect {rho>=epsilon}.

Here rho on closure Omega is understood through its continuous zero
trace. This set is compact and lies entirely in Omega, since rho=0
on its boundary. The functions (3.2) are smooth inside Omega, because
rho is positive there; their support is compactly contained in Omega.
Thus they are actual C_c^infinity(Omega) test functions. Their zero
extensions also belong to C_c^infinity(Q), Q=(-L,L)^3. No regularity
of the nodal boundary is used to obtain these test functions.

For f=v or w, differentiation inside Omega gives

    grad[chi(rho/epsilon)f]
      =chi(rho/epsilon) grad f
        +chi'(rho/epsilon)(f/epsilon) grad rho.         (3.3)

The second term is supported in epsilon<rho<2epsilon. There
|f|/epsilon<=rho/epsilon<=2; hence throughout Omega

    |grad[chi(rho/epsilon)f]|
        <=(1+2C_chi)|grad U_D|.                        (3.4)

For each fixed x in Omega, eventually rho(x)>2epsilon, so (3.2)
equals f and (3.3) equals grad f. Boundedness on this bounded domain
and dominated convergence show that (3.2), extended by zero, converge
in H1(Q) to

    V_Omega=1_Omega v, W_Omega=1_Omega w.

Consequently both limits are in H_0^1(Q), with weak gradients

    grad V_Omega=1_Omega grad v,
    grad W_Omega=1_Omega grad w.                        (3.5)

The same convergence on Omega shows their restrictions belong to
H_0^1(Omega). The construction proves this on the arbitrary rough
domain directly; it does not appeal to an extension theorem requiring
a Lipschitz nodal boundary.

## 4. Full cross-energy identity and two independent dimensions per component

Each of v,w solves the real Helmholtz equation in Omega. For either
f=v or w and either g=v or w, test the equation for f by the compactly
supported function g_epsilon in (3.2). This gives

    integral_Omega grad f . grad g_epsilon
        = k^2 integral_Omega f g_epsilon.

The H1 convergence from Section 3 and boundedness of f,grad f permit
the limit. Thus, for all four choices of f,g,

    integral_Omega grad f . grad g
        = k^2 integral_Omega f g.                     (4.1)

In particular this is the mixed v,w identity, not just two separate
Rayleigh equalities. Equations (3.5) turn (4.1) into the same identity
for their two zero extensions on Q.

If b V_Omega+c W_Omega=0 in L2(Q), continuity makes bv+cw=0
throughout the nonempty open set Omega. Section 2 then gives b=c=0.
Thus these two zero extensions are real-linearly independent. This
argument covers components with phase vortices or other nontrivial
phase topology; no global phase function is chosen.

For distinct components Omega_i and Omega_j, the zero extensions
vanish outside their respective open components and have weak gradients
given by (3.5). They are therefore orthogonal both in L2(Q) and in the
gradient inner product, for all choices of their real or imaginary parts.

It follows that for any m distinct bounded components the real span
of these 2m functions has dimension 2m and satisfies

    integral_Q |grad F|^2 = k^2 integral_Q |F|^2
    for every F in that span.                         (4.2)

There is no assumption that the union of two physical exteriors is
simply connected or that their intersection is connected in this step.

## 5. Explicit cube spectrum gives the half-dimension count

The functions

    phi_n(x)=L^(-3/2) product_(j=1)^3
                    sin(n_j pi(x_j+L)/(2L)),
    n in {1,2,...}^3,

form a real orthonormal basis of L2(Q), with Dirichlet eigenvalues

    lambda_n=pi^2 |n|^2/(4L^2).

For F in H_0^1(Q) and a_n=(F,phi_n), the sine Parseval identities are

    ||F||_2^2=sum_n a_n^2,
    ||grad F||_2^2=sum_n lambda_n a_n^2.                (5.1)

These follow first by odd Fourier extension for compactly supported
smooth functions, and then by their defining H1 density for H10. Let
M count all modes with lambda_n<=k^2, including the entire eigenspace
if equality occurs. This count is finite.

Any nonzero F orthogonal to all M low modes has energy strictly greater
than k^2 ||F||_2^2, because every nonzero term remaining in (5.1)
has lambda_n>k^2. If 2m>M, the projection of the 2m-dimensional
space in (4.2) onto those M modes has nontrivial kernel, contradicting
(4.2). Hence every finite collection of bounded components has

    2m<=M.

An infinite collection would contain a finite one violating this
inequality. Therefore the number N of bounded components satisfies

    N<=floor(M/2)=J.                                   (5.2)

The cube and M are identical for all D in F by Section 1. This proves
conclusion 1 of the statement, including its asserted energy identity.

## 6. Encoding the entire unbounded common exterior by complex components

Fix D in F and list its bounded nonzero components as
Omega_1,...,Omega_N, N<=J. For a competitor H let E=E(D,H).

If q belongs to partial E intersect G_D, then q is on partial H.
For a point in G_H, a small connected ball inside both exteriors
meeting E would put it inside the same component E. A point in the
open set H cannot be a limit of E. These observations leave only
partial H. Matching of the two fields on E and the zero exterior
trace of U_H therefore give

    U_D(q)=0 for q in partial E intersect G_D.         (6.1)

Each connected component Omega of T_D is path connected, since it is
open in Euclidean space. If it met both E and its complement, a path
inside Omega would cross the boundary in (6.1), contradicting
U_D!=0 on Omega. Thus every component is wholly contained in E or
wholly excluded. The unbounded component meets the common region
outside B_R and is contained in E. Every excluded component is one
of the N bounded ones.

Let I(H) be the set of excluded bounded indices. Let A_I be the union
of all components of T_D except Omega_j for j in I. Then

    A_(I(H)) = E intersect T_D.                        (6.2)

This set is dense in E, because U_D has no open zero set. To recover
E itself from it, rather than only its nonzero portion, we need the
following relative regular-openness.

For q on the relative boundary of E in G_D, the preceding geometric
argument puts q on partial H. Within a small one-sided smooth chart
lying in G_D, every neighborhood of q contains an open piece of H.
H is open and disjoint from E, and is therefore disjoint even from
closure E. It follows that q is not an interior point of the relative
closure of E. Points outside that closure are not interior points
either, so

    E=int_(G_D)(closure_(G_D) E).                      (6.3)

Taking relative closures in (6.2), and using density and (6.3), proves
the exact reconstruction formula

    E(D,H)=int_(G_D)(closure_(G_D) A_(I(H))).           (6.4)

There are at most 2^N<=2^J index sets I. Formula (6.4) therefore
proves the common-exterior bound in conclusion 2. No equality of fields
on a bounded common-exterior component is used. Such pockets are
handled through the components excluded from E, not filled by an
unjustified continuation argument.

## 7. Filled finite unions: topology and continuous zero trace

Let A0,...,As be any finite list from F and let O be the unbounded
component of their common exterior. Put

    C=union_(j=0)^s closure A_j,
    K=R3 minus closure O.

There is exactly one unbounded component of R3 minus C, since that
set contains the whole connected outside of B_R. If q is on partial O,
then q belongs to C; otherwise a small connected ball in its complement
meeting O would put q inside O. The point is not interior to any A_j.
Finiteness of the list therefore implies q is on partial A_j for at
least one j. Every neighborhood of q contains an open piece of this
A_j, disjoint from closure O. Hence q cannot be interior to closure O,
and O is regular open:

    O=int(closure O).                                  (7.1)

Elementary closure/interior complement identities now show that K is
regular open and

    R3 minus closure K=O, partial K=partial O.         (7.2)

K is bounded because O contains the outside of B_R. Every A_j is
contained in K: it is open and disjoint from O, so lies in
int(R3 minus O)=K.

O is connected, unbounded and contained in each pair of exteriors,
so lies in the unbounded common component of each pair. All their
physical fields therefore agree on O by Section 1. At a given boundary
point q choose one fixed j with q on partial A_j. As x tends to q
within O, the common field equals U_Aj(x) and tends to its zero
exterior trace. This proves continuous extension by zero on the whole
boundary in (7.2), even at nonsmooth junctions. The field on O keeps
the specified plane wave and outgoing scattered part. No regularity
or well-posedness assertion about a Dirichlet problem on rough K is
needed.

Applied to the pair D,H, (7.1)-(7.2) show that E(D,H) is recovered
as the exterior of its filled union. This proves the equivalent
filled-union formulation in conclusion 2.

## 8. Containing competitors and inclusion chains

If D is contained in H, their exteriors satisfy G_H subset G_D.
The exterior G_H is connected by the original admissibility condition,
so

    E(D,H)=G_H.

Equation (1.2) says that this exterior determines H. The bound from
Section 6 therefore gives at most 2^J competitors H containing the
fixed D.

For any finite strict chain

    H0 subsetneq H1 subsetneq ... subsetneq Ht,

use H0 as reference. Its bounded complex nonzero components number
at most J. The exteriors G_Hj strictly decrease, since regular-open
obstacles with identical exteriors would be equal. Their excluded
index sets from Section 6 increase. Equal index sets would reconstruct
equal exteriors by (6.4); hence every strict step adds at least one
index. There are at most J such steps, so t+1<=J+1.

This also bounds an arbitrary totally ordered subfamily: any J+2
distinct members could be sorted into a forbidden finite strict chain.
No smallest member of an infinite total order is assumed. This proves
conclusion 3.

## 9. Finite actual generators for an envelope covering the entire fiber

With reference D0, let q be the number of attained common exteriors.
Section 6 gives q<=2^J. Select one actual competitor per attained
value. For the value E(D0,D0)=G_D0, select D0 itself. List the other
representatives as D1,...,Ds, where

    s=q-1<=2^J-1.

Let E* be the unbounded common exterior component of this finite list,
and let K=R3 minus closure E*. Section 7 proves all the asserted
topological and trace properties of K.

For an arbitrary H in F, choose its representative D_j, possibly D0,
so that E(D0,H)=E(D0,D_j). The connected unbounded set E* lies in
G_D0 intersect G_Dj, hence in E(D0,D_j)=E(D0,H). It is therefore
disjoint from H. Openness of H gives

    H subset int(R3 minus E*)=R3 minus closure E*=K.

Thus the finite actual list covers the whole family through its filled
union. Neither injectivity of H into the exterior list nor smoothness
of K is inferred. This proves conclusion 4.

## 10. Exact scope and the restrictive zero-index corollary

If M<=1, then J=0. With reference D0 there is only one common
exterior, namely G_D0; every H is therefore disjoint from G_D0 and,
being open, is contained in D0 by regular openness. A distinct H
would give a two-member inclusion chain, forbidden by J+1=1. Hence
the fiber is a singleton in that explicitly restricted spectral case.

For arbitrary M this proof supplies no injective encoding of the
obstacles themselves when they need not contain a fixed reference.
The envelope K may have junctions, and it is not asserted to belong
to the smooth admissible class. Its finite generation and the finite
upper-cone bound do not alone bound the number of smaller fillings.

All counted components are components of the complement of the complex
zero set of the actual fixed physical total field. The proof has not
replaced that field by a Herglotz wave, changed the incident coefficient,
assumed connectedness of a pair's entire common exterior, chosen a
global phase, or inserted an unverified finite-dimensional span
assumption. The factor two follows from the actual two real field
directions on every open exterior set. No unrestricted uniqueness
proof or precise physical counterexample is obtained. QED.
````````


# Fresh complete verification boundary

Verify the entire original-class scoped statement A-C: actual rough discrepancy regions; H10 restrictions without trace regularity; phase independence and first-eigenvalue strictness; all real nodal domains with the strict Faber-Krahn volume threshold including null-set equality handling; 3N<=M; and every finite common-exterior, containing-competitor, chain and finite actual generator conclusion. The complete retained complex-envelope proof is included verbatim in the appendix, not merely its statement or verdict. Independently check the exact classical primary Faber-Krahn dependency for arbitrary finite-volume open sets and the equality implication modulo null sets. Do not assume connected obstacles/boundaries, smoothness of the envelope, equality in hidden common-exterior pockets, or injective encoding of arbitrary smaller fillings. No claim of original uniqueness, original physical counterexample, all-fiber finiteness, or broad novelty is made. No previous verdict is a premise.


Use AGENTS.md to verify the above proof for the statement.