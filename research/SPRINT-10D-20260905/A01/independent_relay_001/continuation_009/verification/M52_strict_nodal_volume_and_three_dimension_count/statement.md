# Strict physical nodal volumes and a three-dimensional component count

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

