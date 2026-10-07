# Supporting definitions and dependency boundary

For a nonzero complex smooth field u define ρ=|u| and the real phase one-form α=Im(du/u). Let J=Im(conj(u)∇u). If (Δ+k²)u=0 with real k, then div J=0. On the nonzero set, J=ρ²α. A single-valued real phase φ means u=ρ exp(iφ).

Standard foundations used: smooth local boundary regularity for a Helmholtz solution with smooth Dirichlet data on a smooth boundary; real analyticity and unique continuation for the constant-coefficient Helmholtz equation on a connected open set; Sobolev Lipschitz composition and interior mollification; spherical harmonic completeness and the outgoing radial Hankel solution. Their scopes and direct applications are detailed in ../helper_geometry/PROOF.md, which was produced fresh in this lane. Rellich equality is used only on the unbounded common exterior, with the ball-exterior harmonic proof given there.

No old selected dependency has been read at the time of this snapshot.

# lemma lem:discrepancy-cell

## statement

The assertions in item 1 of STATEMENT.md hold.

## proof

Let O=G_1∩G_2. Since both obstacles are bounded, O has exactly one unbounded component E. Any point of ∂E belongs to ∂D_1∪∂D_2: it can neither lie inside an obstacle nor inside O, where a small connected ball meeting E would be contained in E.

Each Ω_j=G_j\closure(E) is bounded open. Distinct smooth regular-open obstacles have, after swapping labels, a nonempty open portion D_2\closure(D_1). That portion lies in Ω_1, proving nonemptiness. All bounded components of O lie in both Ω_j, so no enclosed common-exterior cavity has been discarded.

The boundary of any component C of Ω_j lies in ∂Ω_j, and
∂Ω_j ⊂ ∂D_j ∪ (G_j∩∂E).
On the first portion U_j=0 by its physical boundary condition. On the second portion the other obstacle boundary is present. Rellich equality U_j=U_(3−j) on E and continuity up to each original smooth boundary give U_j=0 there as well. Smooth exterior regularity on a compact enclosing ball supplies U_j∈H¹(C)∩C(closure(C)).

For a real v with these regularity properties and zero continuous boundary, set
T_ε(v)=sign(v)max(|v|−ε,0).
The support is a compact subset of C, hence T_ε(v)∈H_0¹(C) by interior mollification. Its gradient is 1_{|v|>ε}∇v almost everywhere. Also ∇v=0 almost everywhere on {v=0}: points with nonzero gradient lie on local regular zero hypersurfaces, a countable union of null sets. Dominated convergence gives T_ε(v)→v in H¹. Apply this to both real components of U_j.

If a Re U_j+b Im U_j vanished on C, real unique continuation would extend the relation to connected G_j. For a unit e perpendicular to d, x_R=t d+R e satisfies U_j(x_R)→exp(ikt) as R→∞, using outgoing decay O(1/R). Thus a cos(kt)+b sin(kt)=0 for every real t, forcing a=b=0. Finally the classical interior Helmholtz equation and density of smooth compact tests give the weak Dirichlet eigenfunction equations.

# lemma lem:phase-lift-rigidity

## statement

Let Ω be bounded connected open, u∈C²(Ω)∩C(closure Ω)∩H¹(Ω;C), u=0 on ∂Ω, and (Δ+k²)u=0. If any connected component V of {u≠0} admits a single-valued real phase, then u has constant phase throughout Ω.

## proof

Fix smooth χ:[0,∞)→[0,1] with χ=0 on [0,1], χ=1 on [2,∞), and bounded derivative. Put η_δ=χ(ρ/δ). The support of η_δ on V is compact in V. Indeed, any limit point with ρ≥δ is inside Ω because u=0 on ∂Ω, and has a small connected nonzero neighborhood meeting V, hence is in V.

If u=ρ exp(iφ) on V, test div J=0 with the compactly supported function η_δ arctan φ. It is smooth in V; standard approximation suffices if only finite differentiability is retained. This gives
∫_V η_δ ρ²|∇φ|²/(1+φ²)
=−∫_V arctan(φ) J·∇η_δ.
Using |J|≤ρ|∇u| and |∇ρ|≤|∇u|, the right hand side has absolute value at most
C ∫_{V∩{0<ρ<2δ}} |∇u|².
Here the derivative of η is supported on δ<ρ<2δ, so ρ/δ≤2. Dominated convergence makes the bound tend to zero. Fatou gives ρ²|∇φ|²/(1+φ²)=0 in V, and continuity gives ∇φ=0. Thus Im(exp(−iθ)u)=0 on nonempty open V for some θ. Real unique continuation gives this relation on Ω.

No boundary smoothness of Ω, boundedness of φ, simple connectivity of Ω, or absence of zeros elsewhere is assumed.

# lemma lem:period-detection

## statement

Under item 1 of STATEMENT.md, every component V of the cell's nonzero set has a nonzero integral phase period.

## proof

The one-form α is locally dφ, and its integral on every piecewise smooth loop is 2π times an integer: lift u(γ(t))/|u(γ(t))| continuously along the interval parameterizing the loop; its endpoint phase differs from its starting phase by 2πm.

If all periods on V were zero, choose a base point and define φ by integrating α along paths from it. Open connected subsets of R³ are path connected by piecewise smooth paths. Zero periods make this definition path independent. The local derivative is α, and choosing the base phase appropriately gives u=ρ exp(iφ) on V. The phase-rigidity lemma and real unique continuation into G_j would contradict physical real/imaginary independence. Therefore some loop has a nonzero period.

# lemma lem:two-exact-phase-counterattacks

## statement

Items 3 and 4 of STATEMENT.md hold as strictly auxiliary counterexamples.

## proof

Write j_1(z)=(sin z−z cos z)/z². The numerator derivative is z sin z, so j_1 has its first positive zero α in (π,3π/2) and is positive between 0 and α. Choose orthonormal e_1,e_2 perpendicular to d and put
W(x)=j_1(k|x|)(x·e_1+i x·e_2)/|x|.
The expansion j_1(z)=z/3+O(z³) extends W analytically through zero. The elementary radial ODE gives (Δ+k²)W=0. On the ball of radius α/k it vanishes on the whole boundary; inside, its zero set is exactly the d-axis. If f(r)=j_1(kr)/r, its current is
J=f(r)²[−(x·e_2)e_1+(x·e_1)e_2].
A transverse circle has phase period 2π. Thus a simply connected cell can have a nonzero component with nontrivial phase topology. W has incoming and outgoing spherical-wave behavior and is O(1/r), so W−p is not outgoing. It is not an admissible physical total field.

For F=p−R exp(ik(r−R))/r with R=1/k, both summands solve Helmholtz away from zero and the second is exactly outgoing. At any zero their moduli force r=R. Their phases then give k x·d∈2πZ; since |k x·d|≤1, x·d=0. Thus the zero set is the stated circle.

Here is an explicit transverse loop with winding +1, with no numerical step. Set ε=1/10 and, for 0≤t≤2π,
r(t)=R(1+ε cos t), z(t)=R ε(cos t+sin t),
γ(t)=sqrt(r(t)²−z(t)²)e_1+z(t)d.
The square root is positive since r≥0.9R and |z|≤sqrt(2)εR. Along this loop,
F(γ(t))=exp(iε cos t)[(1+ε cos t)exp(iε sin t)−1]/(1+ε cos t).
The numerator bracket is positive real at t=0, negative real at t=π, has positive imaginary part for 0<t<π, and negative imaginary part for π<t<2π. Hence it has winding +1. The other two factors have winding zero. F has a lifted phase sufficiently far out because F/p=1+O(1/r), but not around this ring. Its entire zero set is one-dimensional, so it cannot contain the two-dimensional smooth boundary of any nonempty admissible obstacle; additionally its source must be hidden to obtain a physical exterior. This is an exact failure of radiation-only reasoning, not an obstacle counterpair.

# lemma lem:physical-concentric-spheres

## statement

Two balls centered at the origin, with radii a/k and b/k for a,b>0, cannot have equal full complex far fields for the original fixed coefficient-one plane wave unless a=b. Equivalently the physical ball field cannot vanish on a second larger concentric sphere.

## proof

For the zonal spherical projections l=0,1 along the fixed d, the plane-wave integrals give incident coefficients j_0(kr) and 3i j_1(kr). The outgoing radial equation supplies multiples of h_l^(1)(kr). Vanishing at radius a/k gives
u_l(r)=(2l+1)i^l[j_l(kr)−j_l(a)h_l^(1)(kr)/h_l^(1)(a)]
for l=0,1. There is no zero denominator on the positive real axis, as the explicit formulas below show. Equal full far fields give equal outgoing coefficients; alternatively zero on a second sphere supplies the same necessary equations:
j_l(a)/h_l^(1)(a)=j_l(b)/h_l^(1)(b), l=0,1.

For l=0, j_0(z)=sin z/z and h_0^(1)(z)=−i exp(iz)/z. Therefore e^(−2ia)=e^(−2ib), giving b−a=mπ for an integer m.
For l=1 set y_1(z)=−(cos z+z sin z)/z² and h_1^(1)=j_1+i y_1=−exp(iz)(z+i)/z². Equality of the ratios forces
j_1(a)y_1(b)−j_1(b)y_1(a)=0.
Substituting sin b=(−1)^m sin a and cos b=(−1)^m cos a yields exactly
(−1)^m(a−b)/(a² b²)=0.
Hence a=b.

These are necessary projections of the complete physical boundary equation, used to disprove a construction, not a finite-mode positive equality certificate. There is no justified transfer of these diagonal radial equations to arbitrary smooth obstacles.

# lemma lem:physical-source-equation-and-noninjectivity

## statement

Item 6 of STATEMENT.md holds, and positive surface densities can be nonradiating.

## proof

Let ν point from D into G_D and q=∂νU. Extend U by zero across its zero Dirichlet boundary to V∈H¹_loc(R³). For any compactly supported smooth test ψ, Green's identity on the exterior, with exterior-domain boundary normal −ν, gives
<V,(Δ+k²)ψ>=∫_∂D q ψ.
Thus (Δ+k²)V=q δ_∂D. The outgoing fundamental solution obeys (Δ+k²)Φ_k=−δ. Therefore V−p+S q is a distributional entire homogeneous Helmholtz solution and is outgoing outside a ball. Local elliptic regularity and entire outgoing uniqueness give V−p+S q=0. Consequently S q=p throughout D and by continuity on ∂D.

The far field is −(1/4π)∫_∂D exp(−ik θ·y)q(y)dS. With the same normalization, equality gives Fourier vanishing for σ=q_1δ_∂D1−q_2δ_∂D2 on kS². Moreover Sσ=−(V_1−V_2), whose support is compact because V_1=V_2 outside a ball. This identity does not require smooth intersections of the original boundaries.

For noninjectivity take R=π/k and q=k/π on the sphere S_R. Direct integration gives
∫_S_R exp(−ik θ·y)q dS=q 4πR² sin(kR)/(kR)=0
for every θ, although q>0. If v=j_0(kr) in B_R and zero outside, its derivative at R is −k/π. Green's identity gives (Δ+k²)v=(k/π)δ_S_R, so S q=−v and is zero outside. This q cannot be a physical plane-wave density for this sphere: S q=0 on the sphere while p never vanishes there.

# Original-target status

The scoped statements have complete candidate derivations, not independent verification. They do not prove original A or B. The first original-target open arrow is exclusion of a bounded complete Dirichlet discrepancy cell with nonzero phase periods under the simultaneous full physical boundary and incoming/outgoing constraints. The source equation is a second exact formulation of the same unclosed physical compatibility issue.

