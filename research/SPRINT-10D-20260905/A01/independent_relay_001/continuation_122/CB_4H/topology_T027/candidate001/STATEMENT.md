# C122-ARC-PHYSICAL-001 — precise statement, version 001

## Fixed physical problem and conventions

Fix k>0 and d in S^2 once and for all, and p(x)=exp(ik d·x) with coefficient one. For j=1,2 let D_j be a bounded open one-sided C-infinity material with connected exterior G_j=R^3\closure(D_j). Let U_j=p+s_j be its unique exterior sound-soft total field: (Delta+k^2)U_j=0 on its WHOLE G_j, U_j=0 on EVERY component of boundary D_j, and only s_j is outgoing. The far field convention is s_j(r omega)=exp(ikr)f_j(omega)/r+O(r^-2). Equality means equality of the entire complex functions on S^2.

In a CB application each material and its entire boundary must also be connected. SC additionally means the material is simply connected. Neither the following local condition nor its ball-like application is asserted to reduce arbitrary CB/SC to a special class.

## 1. Exact exposed-arc condition

Let x_0 in R^3, ell>0 and O be a real orthogonal matrix. Choose an open interval J of angular coordinates of length less than2pi and delta in(0,1). For a,b>0 define
Z(a,b,phi)=(ab cos(phi),ab sin(phi),(a^2-b^2)/2),
T(a,b,phi)=x_0+ell O[Z/|Z|^2].
This is a smooth local coordinate map near a=b=1; its circle has positive distance from the inversion center.

Let E be the UNBOUNDED connected component of G_1 intersect G_2. Assume:
- T((1-delta,1)^2 x J) is contained in E.
- T(1,b,phi), 1-delta<b<1, phi in J, is a genuine part of boundary D_1; T(a,1,phi) is a genuine part of boundary D_2.
- T(1,1,phi) belongs to both own smooth walls. Their own exterior sides include the stated common quadrant. All smooth jets are the actual own-side jets.

The half-faces, their access and their full open arc are assumptions on the ACTUAL materials. No field is continued through a solid. In normalized coordinates X=(1/ell)O^T(x-x_0), these exposed half-faces are |X|=1+mu for mu>0 and |X|=1-mu for mu<0, mu=X_3/|X|. No condition is imposed on any buried continuation of these graphs.

### Claim T1

Under these assumptions f_1 is not equal to f_2. Equivalently, for any enclosing sphere Sigma the complete trace R=Tr_Sigma(U_1-U_2) in H^(1/2)(Sigma;C) is nonzero. Global axisymmetry, a full circle, an angular Fourier restriction and conditions at the endpoints of J are NOT hypotheses. There is no quantitative lower bound for ||R|| or any assertion for a merely isolated contact point.

## 2. Finite whole-material realization

The exact family D_+(L),D_-(L) is defined, and every material/topology/exposure condition proved, in GEOMETRY.md. Here epsilon=1/20, c=21/20, L is ANY member of[5pi,15pi], the original coordinate map is x=(L/k)O_d y with O_d e_3=d, and the common enclosing sphere is Sigma=partial B_(30pi/k).

### Claim T2

For every such L and every cutoff choice satisfying the explicitly stated finite inequalities in GEOMETRY.md, these are distinct bounded C-infinity ball-like materials. Each material, whole boundary and own exterior is connected. Each material is simply connected, so the pair is legal for both CB and SC. They may overlap; their common fluid has a hidden bounded component, and no equality of fields is asserted in it. Both actual ORIGINAL-p far fields are unequal.

This is an exclusion of the defined family, not a same-data construction, a near-root or a terminal uniqueness result.

## 3. Finite real corrections preserving one accessible arc

Fix one L and choose a nonempty angular interval J_0 compactly contained in another interval J_1 of length less than2pi. Let 0<delta_mu<w/2 be sufficiently small, where w is the fixed width in GEOMETRY.md. In physical coordinates define
A={x=(L/k)O_d(r omega): phi(omega) in J_1, |omega_3|<delta_mu, r>c-delta_mu}.
Let Psi_+,Psi_- be ANY orientation-preserving C-infinity global diffeomorphisms of R^3 fixing A pointwise and fixing a neighborhood of and the region outside Sigma. Put D'_j=Psi_j(D_j(L)); recompute each entire physical field with the SAME original p.

### Claim T3

Each corrected material remains ball-like and legal CB/SC, the materials remain distinct, and their complete original-p far fields are unequal. The diffeomorphisms need not be small and need not preserve global symmetry, comparison-cell counts or the rest of the contact circle. They DO preserve the specified genuine arc and its actual common access. No result is claimed for corrections eliminating or changing every such exposed arc.

## Quantified limits and evidence boundary

T1–T3 are the complete declared mathematical object. No actual matching state, new protected continuation interval, all-CB uniqueness, general real-control obstruction, arbitrary hidden-component equality or general far-field stability follows. The first open physical arrow outside this object is a full original-plane matching or rigidity mechanism after its exposed-arc hypothesis is genuinely escaped.

The general normal-jet recurrence and finite-boundary-order method have historical predecessors. The exact comparison in PRIOR_SCOPE.md distinguishes the computed application from those methods; it does not claim full-corpus or world firstness. No prior verdict is a premise.

