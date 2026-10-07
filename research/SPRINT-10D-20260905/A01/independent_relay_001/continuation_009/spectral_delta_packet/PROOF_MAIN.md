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
