# Author C initial derivation, version 1

## Exact geometry

Fix the prescribed k>0 and d. Choose e perpendicular to d, and cylindrical coordinates (rho,phi,z) with axis e and phi=0 toward d. Put r=|x|, t=z/r. Choose a>0, 0<c<1, R>a sqrt(1+c), and define

D_sigma={x!=0: (r-R)^2<a^2(c-sigma t)}, sigma in {+1,-1}.

The boundary is an analytic regular level set: the radial derivative only vanishes at r=R, where t=sigma c is not a pole and the angular derivative is nonzero. Both are bounded smooth nonspherical materials. Each is diffeomorphic to a ball. For D_+, stereographic coordinates y from the north pole give t=(|y|^2-1)/(|y|^2+1). With h=(r-R)/a, v=sqrt(1-c)y, w=sqrt(1+|y|^2)h, the defining inequality becomes |v|^2+w^2<1+c. The map and inverse are smooth up to boundary, and r stays positive. D_- is its reflection. Each exterior is connected (the missing cap connects inner and outer fluid). Thus both SC and CB certificates are actual and finite.

The common fluid has exactly two components:

E={r>R+a sqrt(c+|t|)} and H={r<R-a sqrt(c+|t|)},

with the origin included in H. At t=0 the walls intersect only at r=R+-a sqrt(c), two circles. There is no common open wall. The two full materials are nonnested.

## Actual source equations

p=exp(ik rho cos(phi)) has coefficient one. U_sigma=p+s_sigma is the unique actual Dirichlet exterior response on G_sigma=R^3\closure(D_sigma), with zero trace on every wall and only s_sigma outgoing. No density or Cauchy load is freely chosen.

Rotational projection P_m U=e^{im phi}u_m(rho,z) is legal because each full geometry is rotational. The prescribed incident projection is

P_m p=i^m J_m(k rho)e^{im phi}, m any integer.

No high mode is discarded. The projected scattered field is outgoing and O(1/r).

## First nonautomatic calculation

Assume the two complete far fields agree. Rellich and unique continuation give U_+=U_- on E, but not on H. Let Omega be the bounded filled envelope R^3\closure(E), with interior convention, and V_+=Omega\closure(D_+), the bounded portion of the actual D_+ fluid. It contains H and the passage through D_+'s missing cap. Its boundary consists of actual D_+ walls and exposed envelope walls, where the exterior equality gives zero Dirichlet trace for U_+. No equality of the two fields on H is assumed.

For an integer m>kB, B=R+a sqrt(1+c), the proposed exact energy test on V_+ is

0=integral_(V_+) (|grad(P_m U_+)|^2-k^2|P_m U_+|^2)
 >= (m^2/B^2-k^2) integral_(V_+) |P_m U_+|^2.

Thus the mode must vanish on an open part of its true fluid domain and, by unique continuation, on G_+. This would force outgoing s_+,m=-p_m. On the cylinder rho=rho_0 with J_m(k rho_0)!=0 and |z|->infinity, |p_m| is a fixed positive number, contradicting s_+,m=O(1/|z|).

The proof obligation is the complete trace/H_0^1 justification for V_+, including both rims and the hidden chamber. This is not a small-obstacle bound, simple-spectrum assumption, or finite-mode approximation. One actual high mode witnesses incompatibility of equality of ALL modes.

## Strongest countertests

1. If e is parallel to d, all nonzero azimuthal incident modes vanish. The contradiction disappears. Never extend this method to axial incidence.
2. If the materials cease to be rotational about the same axis, the projection need not preserve their zero wall data. No small nonsymmetric stability or all-CB/SC conclusion follows.
3. Using only D_-\D_+ and assigning zero trace on its hidden-facing boundary would be false. V_+ must include the full hidden chamber.
4. The use of V_+ restricts U_+ only to its own physical fluid; it never assigns U_- inside D_-. All comparisons of two actual fields occur on common E only. No global shared field on H is postulated.

## Status

Author derivation under active checking, not reviewed or service-verified. Full CB/SC remain unresolved. No source root, residual contraction, or inverse is claimed.

