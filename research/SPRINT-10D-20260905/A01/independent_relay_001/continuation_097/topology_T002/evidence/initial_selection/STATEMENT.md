# C097 complete scoped candidate — three finite physical exclusions, exposed-wall check, and full matching consequence

Fix k>0 and d∈S² before choosing materials. The incident field is exactly p(x)=exp(ik d·x), with coefficient one. Every material below is nonempty, bounded and open in R³, has smooth one-sided C∞ boundary and connected own exterior G_D=R³\overline(D). Its actual total field U_D=p+s_D satisfies (Δ+k²)U_D=0 in its whole own exterior and U_D=0 on every material wall; s_D alone is outgoing, with s_D(rθ)=exp(ikr)f_D(θ)/(4πr)+O(r^−2). Data equality always means equality of the entire complex far field for this same k,d,p.

## E: auxiliary exposed common-wall theorem

Suppose both materials and both entire boundaries are connected. Let G_∞ be the unbounded component of G_1∩G_2. If their boundaries share a nonempty relatively open patch, locally have the same material side there, and the common outward fluid collar of that patch belongs to G_∞, then f_1=f_2 implies D_1=D_2. Global nesting is not required. A shared patch exposed only to a bounded hidden common-fluid component is not included.

## A: actual incoming-tail obstruction and finite real controls

Choose coordinates z=d·x and, for f>0 and t>1, put

    D(f,t)={|x_perp|²/[f²(t²−1)]+z²/(f²t²)<1}.

For all finite f>0 and 1<a<b, the strictly nested SC pair D(f,a),D(f,b) has unequal full far fields. The exact wall separation is f(b−a)>0; the axial point z=f(a+b)/2 witnesses distinctness. This excludes arbitrary shell multiplicities and all low-order spectral retuning within this family.

More precisely, put c=kf. Let S_n(c,η) be the real L²(−1,1)-normalized regular eigenfunction of −[(1−η²)S']'+c²η²S=λ_n(c)S, ordered by increasing eigenvalue and signed by S_n(c,1)>0. Let H_n(c,ξ) solve [(ξ²−1)H']'+(c²ξ²−λ_n)H=0 with H_n=exp(icξ)/ξ+O(ξ^−2) outgoing. If v_n(ξ)=∫_(−1)^1 U_D(f,a)(ξ,η)S_n(c,η)dη in actual prolate fluid coordinates and λ_n>c²b², then

    |v_n(b)| ≥ 2|S_n(c,−1)|/|H_n(c,a)| ∫_a^b dt/(t²−1) >0.

On Q={1≤c≤2, 2≤a≤3, 4≤b≤5}, let m=min_c|S_10(c,−1)|>0, M_H=max_(c,a)|H_10(c,a)|<∞ and γ=(m/M_H)log(6/5)>0. The full residual pulled back by the ellipsoid parametrization X_b:S²→∂D(f,b) satisfies ||U_D(f,a)∘X_b||_L²(S²)≥sqrt(2π)γ.

This obstruction persists under the following actual finite real controls. On each parameter sphere take all sixteen real harmonics of degrees0 through3 and h_j(ω)=k^−1∑t_(j,l,m)Y_lm^real(ω), with the combined32 coefficients t real. The two walls become X_j+h_jν_j. There is a uniform positive δ on Q, explicitly defined by finite geometric and actual exterior-operator norms in the proof, such that for |t|≤δ the resulting materials are smoothly embedded balls, remain strictly nested with separation≥1/(2k), and their actual full residual has norm≥sqrt(2π)γ/2. The estimate includes the nonaxisymmetric response created by these controls and is a finite nonlinear estimate, not derivative injectivity. No numerical value for δ or uniform small-residual/far-field stability equivalence is claimed.

## B: finite cyclic-symmetry exclusion and a large nonaxisymmetric SC test

Suppose cl(D1) is compactly contained in D2 and both materials are invariant under the rotation by2π/N about a line L=c_0+R e, N≥2. If d is not parallel to e and floor(N/2)>kR_L, where R_L=max_(cl D2)dist(x,L), then their full far fields differ. Only this finite cyclic symmetry is required; neither continuous axial symmetry, smallness, convexity nor eigenvalue simplicity is assumed.

An explicit excluded SC pair for every fixed k,d is obtained by choosing e perpendicular to d, e_1=d, e_2=e×d, and

    g(ω)=Re[(ω·e_1+iω·e_2)^256],
    r_1(ω)=(50/k)[1+g(ω)/20],
    r_2(ω)=(100/k)[1−g(ω)/20],
    D_j={0}∪{rω:0<r<r_j(ω)}.

These are finite smooth star-shaped ball-like materials with separation≥42.5/k and R_L≤105/k<128/k. Neither is a body of revolution about any line. Every wall and every angular residue-class tail enters the exclusion.

## C: accessible transverse crossings and an exact nonnested SC test

At a transverse intersection of the two walls, call the point accessible if its local common exterior sector belongs to G_∞. If f_1=f_2, then at every accessible transverse crossing the angle β∈(0,π) between outward normals is a rational multiple of π. On each connected accessible smooth crossing arc, β is constant. Thus a nonconstant angle on one such arc excludes equal data, without analytic-wall or smallness assumptions.

For every a>0, every fixed k,d and every orthonormal coordinate frame, the two materials

    D1={x_1²+x_2²+x_3²<a²},
    D2={x_1²/4+4x_2²+4x_3²/9<a²}

are a nonnested SC pair with no common open wall and connected entire common fluid, and have unequal full far fields. Their complete finite geometry has a connected transverse crossing arc on which cos²β varies between4/13 and3/8. No endpoint irrationality claim is needed. Hidden crossings, tangencies, disjoint walls and constant rational-angle crossings are not excluded by C alone.

## M: consequence for the complete original-plane matching relation

For any fixed sphere Σ_R enclosing both materials strictly, let Ω_j=B_R\cl(D_j). Define C_j⊂H^(1/2)(Σ_R)×H^(−1/2)(Σ_R) as the full energy Cauchy relation for Helmholtz on Ω_j with zero trace on all actual material walls, with conormal directed radially outward on Σ_R. Retain the entire Dirichlet kernel and all compatibility conditions at resonance. Let Λ_R^out be the true free outgoing sphere DtN, with all multipliers k h_l^(1)'(kR)/h_l^(1)(kR), and b_p=(∂r−Λ_R^out)p|Σ_R.

Then data equality is equivalent to the full system

    ∃v∈H^(1/2)(Σ_R): (v,Λ_R^out v+b_p)∈C_1∩C_2.

Consequently this system is empty for every distinct pair satisfying E, and for every pair excluded in A, B or C above, including all interior resonances and all angular orders. In an orthonormal spherical harmonic basis,

    (b_p)_lm=−4π i^(l+1) conjugate(Y_lm(d))/(kR²h_l^(1)(kR));

each angular degree has a nonzero incident load. The relation permits hidden common-fluid components in general and never evaluates one field in the opponent's solid. Its equivalence alone is preparation; the emptiness consequences rely on the proved physical mechanisms E/A/B/C.

## Exact scope

This is a complete scoped candidate for checking finite physical mechanisms. E is the user-supplied auxiliary candidate independently reconstructed, not the stage's sole contribution. Standard topology, existing symmetry/planar nodal precedents and the response formula are not claimed as worldwide novelties. Every explicit pair above is independently certified SC and CB, but is an excluded pair, not an equal-data construction. The original full CB and SC problems remain UNRESOLVED. No Lean formalization, certified floating computation, general single-plane uniqueness, or topology-compatible exact matching mechanism is asserted.
