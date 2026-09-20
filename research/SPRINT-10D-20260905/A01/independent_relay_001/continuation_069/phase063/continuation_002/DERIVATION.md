# Direct derivation in progress

## Full spectral design

On 1<r<2 the radial transform v=r f gives -v''+l(l+1)r^-2 v=lambda v, zero endpoints. Its nth eigenvalue lies between n² pi²+l(l+1)/4 and n² pi²+l(l+1), strictly for l>0. The first l=1 triplet is separated from l=0 first by more than1/2, from all l>=2 first modes by at least1, and from all n>=2 by the radial bound4pi². No angular cutoff is used.

For outer graph 2+epsilon P2(n_z)+epsilon² H4(n), H4=n_x^4-6n_x²n_y²+n_y^4, the normalized l=1 basis a(r)n_i has first matrix eta diag(1,1,-2), eta=16pi a'(2)²/15>0. The complete nearby xy cluster is the irreducible complex two-dimensional representation of D4; the equivariant spectral projection identifies it with the original xy space, and a commuting self-adjoint operator on this one copy is scalar. Thus the exact double eigenvalue persists and separates from z. Scale lengths by sqrt(lambda_xy)/k; the fixed unit plane remains coefficient-one exp(ik x dot d).

## Actual finite group access

The average w=1/8 sum_g u(g^-1 x) solves homogeneous Helmholtz ONLY on X=R3 minus(cl A union union_g g cl C). It is the average of actual same-plane scattering fields, not the solution for the union obstacle. On Omega it is orthogonal to the complete E. Solving the Dirichlet operator on E-perp and Green pairing yields ||w||_Omega<=C||T||_boundaryB. T=0 gives w=0 on Omega; continuation contradicts the original incoming plane if this component reaches infinity.

The l=0 incoming coefficient of w on any complete exterior annulus of width pi/k yields the exact floor ||w||²_annulus>=pi²/k³. Harmonic lift e^(kt)w and the four-dimensional r,4r,16r three-ball inequality give an actual access/response tradeoff; no field is extended across any obstacle.

## Actual finite-ball response budget: new calculation

Let C be finitely many balls with centers p_j, radii a_j, q_j=a_j/|p_j|, all remote from the fixed A ball. T=0 requires every central ray meet an orbit image, hence 8 sum_j(1-sqrt(1-q_j²))>=2. Therefore sum q_j²>=1/4 and qmax<=delta gives sum q_j>=1/(4delta).

This can be related to the FULL old-background operator, not a guessed free-space interaction. The actual A Green kernel satisfies G_A(x,y)=Phi_k(x-y)+R_A(x,y), |R_A|<=K/(|x||y|) uniformly at remote centers. For sufficiently large R0, |G_A(p_i,p_j)|>=1/[8pi(|p_i|+|p_j|)]. Let i minimize |p_i|; then >=1/(16pi|p_j|). The exact mean of off-diagonal scaled sphere blocks on constant densities is

    4pi a_j j0(k a_i)j0(k a_j)G_A(p_i,p_j).

This follows from the full Helmholtz sphere-mean identity twice, retaining R_A exactly. The mean of S0^-1 is unchanged. Choosing independent constant phases in input blocks j!=i gives the full product-maximum H^-1/2 operator norm lower bound by the sum of these absolute means. If k a_j<=1, j0>=5/6, then

    ||K|| >= (25/144) sum_(j!=i) q_j.

At any exact T=0 endpoint with qmax<=1/16 this is at least1575/2304>1/2. Thus the actual complete operator cannot stay inside the earlier sufficient Neumann regime ||K||<=1/2. This does NOT prove scattering singularity or failure beyond that regime, and does not erase diagonal or other modes; setting input block i=0 gives a lower bound for the whole operator.

## Finite aperture and the next hostile repair

A fixed round off-axis aperture can leave the individual exterior connected yet its orbit covers a separating sphere. This is finite legal geometry. However C retains a vertical reflection. In a full spherical collar near A, the m=1 component of the complete E is f(r,theta)(a cos phi+b sin phi), with f real and nonzero by continuity from the base triplet. Invariance under ANY vertical reflection forces (a,b) to be a complex multiple of one real vector. Then the whole E field has constant phase, contradicting a unit-plane physical field on its connected exterior. This tests the actual shield field; it is not a symmetry inference for arbitrary C.

A genuinely asymmetrical aperture or two unequal non-coplanar apertures avoids that reflection assumption. The field at such a design remains an actual unknown whole-wall response, not a candidate root. Further testing must retain this distinction.
