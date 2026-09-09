# Three low-energy directions per bounded complex nonzero component

This is a complete scoped consequence of the retained complex-envelope
proof and the explicitly proved positive-first-eigenfunction observation.
It is not a proof of the original obstacle uniqueness alternative.
No native verdict is used as a premise.

## 1. Statement under the unchanged original physical assumptions

Fix k>0,d in S^2. Let F be the family of bounded one-sided smooth open
obstacles with connected exteriors, having the same full complex far
field as a fixed admissible D_0 for the SAME coefficient-one incident
plane wave exp(ikx.d). Their components and boundary components need
not be connected.

Use the complete retained c005/complex_envelope_refinement/PROOF.md.
As proved there, choose R>0,L>R such that every closed obstacle in F
lies in B_R and every corresponding physical field is nonzero for
|x|>=R. Put

    Q=(-L,L)^3,
    M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2},
    J_3=floor(M/3).

For every D in F the number N_D of bounded connected components of

    {x in G_D:U_D(x)!=0}

satisfies N_D<=J_3.

Consequently all conclusions of that complete retained proof hold
with J_3 replacing floor(M/2): at most 2^J_3 unbounded common
exteriors E(D,H) relative to any D, at most 2^J_3 containing
competitors H, every inclusion chain has at most J_3+1 members,
and one finite actual generating list containing D_0 and at most
2^J_3-1 other members has a filled union containing the whole family.
No smoothness of that filled union or injective encoding of arbitrary
smaller fillings is asserted.

## 2. The retained foundations used, with their exact scopes

The entire c005 proof is a carrying dependency, not its statement or
a verification response. Its Sections 1--4 prove the following:

- There is a common containing ball by the farthest-boundary-point
  argument and nonvanishing of the reference total field at infinity.
- For fixed D, v=Re U_D and w=Im U_D are real-linearly independent on
  every nonempty open subset of the connected physical exterior.
  This follows by analytic continuation and the two phase sequences
  of the coefficient-one plane at infinity.
- Each bounded complex nonzero component Omega is contained in B_R.
  Its v,w restrictions lie in H10(Omega), even if its boundary is
  irregular. The compact amplitude cutoffs chi(|U|/epsilon)v,w
  converge in H1, including after zero extension into Q.
- For all real linear combinations f,g of v,w on this component,

    integral_Omega grad f.grad g=k^2 integral_Omega f g.  (2.1)

  Distinct components' zero extensions are orthogonal both in L2
  and in gradient inner product.

These full statements and proofs are exactly what is needed below.
In particular a complex nonzero component is not assumed simply
connected, and no global phase lift is assumed there.

## 3. The first eigenfunction supplies the third independent direction

For any bounded connected open Omega, zero extension embeds
H10(Omega) into H10(Q) for a containing cube. Compactness of the
latter embedding into L2 proves existence of a first Rayleigh
minimizer, with eigenvalue lambda_1(Omega)>0. A minimizer may be
replaced by its absolute value without changing either norm.
Its Euler--Lagrange equation and interior elliptic regularity make
this nonnegative minimizer a smooth weak solution of

    -Delta phi=lambda_1 phi.

It is strictly positive: Delta phi=-lambda_1 phi<=0 and the
interior strong minimum principle exclude an interior zero.
Every nonzero first eigenfunction is also a minimizer; applying
the same reasoning to its absolute value makes that absolute value
strictly positive. If the first eigenspace had dimension at least
two, choose a nonzero real linear combination vanishing at one
prescribed interior point. That contradicts the preceding property.
Thus the first eigenspace is simple.

On a bounded complex nonzero component of the actual physical
field, v,w are two independent eigenfunctions at k^2. Therefore

    lambda_1(Omega)<k^2.                                (3.1)

Take a real positive first eigenfunction phi. Testing its weak
equation against v, and the v equation against phi, gives

    (k^2-lambda_1) integral_Omega v phi=0.

The same applies to w, so phi is L2 orthogonal to both. The mixed
gradient inner products with phi also vanish. Since v,w are
independent and phi is nonzero and orthogonal to their span,

    E_Omega=span_R{v,w,phi}

has dimension three. For F=a v+b w+c phi, equations (2.1) and
the orthogonalities give exactly

    ||grad F||_2^2
       =k^2||a v+b w||_2^2+lambda_1 c^2||phi||_2^2
       <=k^2||F||_2^2.                                 (3.2)

This proves the local lambda_3(Omega)<=k^2 statement as well.
The inequality, rather than equality, in (3.2) is sufficient for
the cube dimension count.

## 4. Extension and the global count

Extend each phi by zero. This belongs to H10(Q) directly from the
definition of H10(Omega): extend its compactly supported smooth
approximants by zero, and pass to the H1 limit. Its weak gradient
is zero off Omega. Thus its cross L2 and gradient products with
all zero extensions from any other component vanish, just as for
v,w. No boundary regularity of Omega is used.

If there were m distinct bounded complex nonzero components, the
direct sum of their three-dimensional spaces after zero extension
would have dimension 3m and satisfy

    ||grad F||_(L2(Q))^2<=k^2||F||_(L2(Q))^2             (4.1)

for every vector F in that sum.

The full cube sine basis and Parseval proof in the retained
Section 5 show that every nonzero H10(Q) function orthogonal
to the M modes of eigenvalue <=k^2 has strictly larger Rayleigh
quotient than k^2. If 3m>M, dimension counting supplies a nonzero
vector in the direct sum orthogonal to all M modes, contradicting
(4.1). Hence 3m<=M. This also excludes an infinite collection,
which would contain a finite collection violating the same bound.

Thus N_D<=floor(M/3), uniformly for all D in F.

## 5. Why the remaining encoding statements are unchanged

For fixed D, the retained Sections 6--9 prove that each connected
component of {U_D!=0} is either wholly in E(D,H) or excluded from it.
The sole unbounded component is included. The unbounded common
exterior is recovered from the remaining component selection by

    E(D,H)=int_(G_D)(closure_(G_D) A_I).

This uses relative regular openness from the actual smooth
one-sided competitor boundary; it does not continue equality
into any bounded common-exterior pocket. There are at most
2^N_D selections, giving the stated 2^J_3 bound.

For D subset H, connectedness gives E(D,H)=G_H and regular
openness determines H, so the same bound counts containing
competitors. A strict inclusion chain strictly increases the
excluded index set, hence has at most N_D+1<=J_3+1 members.
Finally choose one actual representative for every attained
exterior, using D_0 for its own exterior. The retained filled-union
construction produces a bounded regular-open envelope with
connected exterior, continuous whole zero trace of the common
physical field, and a list of at most 2^J_3-1 additional members.
None of this promotes the envelope to a smooth physical obstacle.

These arguments repeat the exact needed conclusions of the full
retained encoding proof so that the role of the new count is
explicit. All its original hypotheses remain unchanged.

## 6. Scope and numerical meaning

The improvement is from 2N_D<=M to 3N_D<=M in one fixed spectral
container. No uniform bound on the physical field derivatives,
obstacle boundary-component count, or geometric curvature is
introduced. The unrestricted family is not thereby shown finite
or a singleton.

Formally J_3=0 when M<=2. For the stated symmetric cube, however,
the first positive eigenvalue has multiplicity one and the next
has multiplicity three, so the low counts are 0,1,4,... . The
formal threshold change from M<=1 to M<=2 by itself creates no
new interval of this cube parameter. For larger M the improved
integer counts genuinely tighten the envelope and chain bounds.

This proof contains no numerical computation, native call or
new imported paper theorem. Its only added general spectral input,
positivity and simplicity of the first eigenfunction on an arbitrary
bounded connected open domain, was proved in Section 3 using the
standard variational compactness and interior minimum principle.

