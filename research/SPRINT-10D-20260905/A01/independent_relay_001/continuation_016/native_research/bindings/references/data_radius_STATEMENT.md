# A data-dependent outer radius for the complete fixed-far-field fibre

Status: independent analytic candidate. No new native verification, solver,
or model service has been run for this package. The original unrestricted
single-plane-wave uniqueness problem is not solved here.

Fix k>0 and d in S^2. An admissible obstacle D is nonempty, bounded, open,
one-sided C-infinity, with connected exterior G_D=R^3\closure(D). Neither
D nor its boundary is required to be connected. Its total field is
U_D(x)=exp(ik d·x)+s_D(x), with zero Dirichlet trace and outgoing s_D.
The far-field normalization throughout is

    s_D(r eta)=exp(ikr) F_D(eta)/r + O(r^(-2)).

The remainder is uniform in eta. Fix one physically realizable full
complex far field F. No prior size restriction is placed on competitors
in the fibre H(F)={D:F_D=F}.

## T1. A data-only radius certificate, with an existence theorem

Let Y_lm be the orthonormal complex spherical harmonics on S^2, and set

    f_lm = integral F conjugate(Y_lm),
    A_l = (sum_{m=-l}^l |f_lm|^2)^(1/2),
    C_l = sqrt((2l+1)/(4pi)),
    P_l(t) = sum_{j=0}^l (l+j)!/[j!(l-j)!] t^j,
    T_F(R) = (1/R) sum_{l=0}^infinity
                 (l+1) C_l A_l P_l(1/(2kR)).

The value +infinity is allowed. If T_F(R)<1, then the series

    s_F(r eta)=k sum_{l,m} i^(l+1) f_lm h_l^(1)(kr) Y_lm(eta)

defines a continuous field for r>=R, an analytic outgoing Helmholtz
field for r>R, and its far field is F. Moreover

    sup_{r>=R, eta in S^2} |s_F(r eta)| <= T_F(R)<1,
    closure(D) is a subset of B_R(0), for every D in H(F).

For each physically realizable F, T_F(R) is finite for every sufficiently
large R and tends to zero as R tends to infinity. In particular the
following exact-data rule defines a finite radius using F alone:

    n_F=min{n in {0,1,2,...}: T_F(2^n/k)<=1/2},
    R_F=2^(n_F)/k.

No norm, containing radius, or curvature of an unknown competitor is an
input to this rule. An arbitrary realizing obstacle is used only to prove
that the set in this minimum is nonempty.

The rule uses the full exact coefficient sequence. It is not claimed to
be a stable finite-sample reconstruction algorithm. PROOF.md gives an
explicit sufficient all-tail envelope and a closed-form tail bound that
make any proposed finite certificate independently checkable when that
envelope itself has been proved.

## T2. The exterior-component issue does not obstruct T1

More generally, suppose a field s_F with far field F is analytic and
outgoing on {|x|>R}, continuous on {|x|>=R}, and has modulus strictly
less than one there, uniformly. Then every D in H(F) has
max_{closure(D)}|x|<R. The proof only continues equality in the component
of G_D intersect {|x|>R} that reaches infinity. The whole intersection
need not be connected. At a maximum-radius boundary point, its outward
radial ray is in this component and gives the required boundary limit.

## T3. A genuine, but limited, finiteness consequence

If D and D' in H(F) satisfy D strictly contained in D', then

    volume(D'\closure(D)) >= v_k,
    v_k = 3pi^2/(2 sqrt(2) k^3).

This deliberately nonsharp constant has a short Fourier proof included
here. Thus every finite strict inclusion chain D_1<...<D_N in H(F)
satisfies

    N <= 1+floor(volume(B_R)/v_k)

for any radius R certified in T1. There are no infinite strict inclusion
chains. This does not bound the cardinality of a nonnested antichain.

For a general pair D_1,D_2 with the same data, let E be the unbounded
component of G_1 intersect G_2, and put C_j=G_j\closure(E). Every
nonempty connected component of either C_j has volume at least v_k.
There are at most floor(volume(B_R)/v_k) such components for each j.
For a distinct pair at least one C_j is nonempty; for a nonnested pair
both are nonempty. This is a filled-union difference, not necessarily a
subset of the other obstacle. Writing H for the union of the bounded
common-exterior components gives the precise relation

    |C_j|=|D_other\closure(D_j)|+|H|.

The common-exterior cavity volume therefore cannot be silently charged
to the symmetric difference. The filled-difference spectral argument
is classical; the complete restriction/zero-extension justification
and the nonsharp constant used here are supplied in PROOF.md.

The prior local-geometry theorem says the fibre is locally discrete,
has no accumulation at an admissible geometric limit, and has no
nonconstant continuous path. T1 eliminates escape to spatial infinity.
Together these results still do not prove that H(F) is finite or a
singleton. Same-data geometric degeneration within B_R is the remaining
compactness issue; no physical example of such degeneration is claimed.

## T4. Precise limitations of the proposed analytic-wall compactness route

For any prescribed k>0 there exist a bounded connected open set Omega,
one fixed nonzero real analytic solution u of (Delta+k^2)u=0 in Omega,
and infinitely many disjoint round spheres S_n contained in boundary
Omega, such that u is smooth up to each S_n, u=0 there, and its one-sided
normal derivative is everywhere nonzero there. Their radii tend to zero.
Thus even complete smooth zero walls and pointwise regularity do not
produce a uniform curvature or reach bound from one-sided analyticity
alone. A variational construction and all geometric details are proved
below. This is an auxiliary perforated-domain field, not a physical
counterpair: it is not a solution in the complete exterior of any one
of these individual balls, and has no asserted plane-wave/outgoing
decomposition.

Conversely, a nonempty physical fibre cannot be handled by assuming its
common total-field germ extends as a Helmholtz solution over a whole
neighbourhood of closure(B_R). Such an extension would give an entire
outgoing scattered field, hence zero; the remaining incident plane wave
has no zero boundary. This overly strong analytic extension assumption
is impossible, not an available compactness theorem.

The first open arrow toward fibre finiteness is a physical-data estimate
excluding all admissibility-destroying geometric accumulation within the
certified ball (or a different PDE argument excluding an infinite
nonnested fibre). Finiteness would still leave the separate arrow of
excluding two geometrically separated obstacles with the same F.
