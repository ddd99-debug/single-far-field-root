# A001: selected actual toroidal response and first nonautomatic wall test

AUTHOR_RESEARCH checkpoint, not nonauthor acceptance. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra/max, fork_context=false; hidden backend UNKNOWN. No descendants or external-service calls. This is the shared object proposed to M/B/C, not a proved favorable seed.

## 1. Exact physical object

Keep the original k>0, unit d, p(x)=exp(ik d.x), coefficient one. Choose a unit a perpendicular to d and b=a cross d. Write x=rho(cos(phi)d+sin(phi)b)+z a. Fix the actual material

A={x: (rho-3/k)^2+z^2<(1/k)^2}.

This is a smooth embedded solid torus: connected material, connected entire boundary, and connected complete exterior G_A. It is CB, not SC. Its central hole is actual exterior fluid, not hidden solid or a deleted comparison component. This is neither a translation nor a near-round/radius-calibration family. The sole actual field is U=p+P_A[-p|boundary A] on ALL of G_A; U=0 on the whole first wall and U-p is outgoing. No new incident controls are introduced.

The candidate complete nested walls are initially the toroidal normal graphs

X_h(alpha,phi)=((3/k)+(1/k+h(alpha,phi))cos(alpha))(cos(phi)d+sin(phi)b)+(1/k+h(alpha,phi))sin(alpha)a,

with real smooth h, 0<inf h<=sup h<1/(2k). They bound complete connected solid tori B_h with cl(A) strictly inside B_h. The graph is embedded since its tube radius is positive and strictly less than 3/k; every point on it is in true G_A. Distinctness and minimum separation are at least inf h. These are selected CB candidates only. No h or complete real zero wall is asserted to exist.

## 2. Exact actual-source angular decomposition

The geometry is invariant under rotations about a, but p is not. Its Fourier coefficients are p_m(rho,z)=i^m J_m(k rho), for every integer m. This follows by integrating exp(ik rho cos(phi))exp(-im phi)/(2pi); equivalently by its everywhere convergent power series. Fourier projection of the ACTUAL full U, not an independently chosen family of waves, gives U_m=i^m v_m. Each projected physical solution satisfies

(partial_rho^2+rho^(-1)partial_rho+partial_z^2+k^2-m^2/rho^2)v_m=0

in the complete meridian fluid, v_m=0 on the material circle, and v_m-J_m(k rho) is the Fourier projection of the outgoing scattered field. In particular, for fixed rho>0 as z tends to either infinity,

v_m(rho,z)=J_m(k rho)+O(1/|z|).

All integer modes remain. The Fourier decomposition converges in every finite C^j norm on compact fluid subsets, by smoothness of the actual solution. No numerical truncation or uniform lower bound on a high-order coefficient is assumed.

## 3. First nonautomatic whole-wall calculation

Suppose h is independent of phi and a complete candidate wall has U=0. Its meridian shell Omega_2 is bounded away from rho=0 and has rho<=rho_max. Then EVERY actual v_m has zero Dirichlet trace on BOTH components of boundary Omega_2. Integrating its equation against conjugate(v_m) with the correct weight rho gives

integral_Omega2 [|grad v_m|^2+(m^2/rho^2-k^2)|v_m|^2] rho d rho dz=0.

For any integer |m|>k rho_max this forces v_m=0 on the shell, hence throughout connected meridian fluid by unique continuation. This contradicts the displayed axial asymptotic because J_m(k rho) is not identically zero. Thus the SAME actual torus field has no rotationally invariant complete nested complex zero wall. This is a whole-tail obstruction, independent of low-mode resonances and shell eigenvalue multiplicities. It is not a proof about nonsymmetric walls or arbitrary CB.

There is also a stronger filter for constant phase eta. Let u=Re(eta U), eta a fixed nonzero complex constant. Reflection phi -> -phi leaves A and p fixed, so U is even in phi. Its cosine coefficients are Re(eta i^m v_m). If a rotationally invariant complete wall has u=0, the same coercive identity forces each sufficiently large real coefficient to vanish globally. At fixed rho and z -> infinity, this implies Re(eta i^m)J_m(k rho)=0. Infinitely many m of at least one parity have Re(eta i^m) nonzero, a contradiction. Therefore the natural axisymmetric closed real-wall construction already fails for every CONSTANT eta. Variable eta and nonsymmetric walls do not obey that inference.

## 4. Current construction boundary

The proposed physical reason to test this object was the closed meridional cavity around the material ring. The exact response shows that propagating low-order standing patterns alone cannot close a full wall: actual arbitrarily high azimuthal orders obstruct every symmetric closure. This is a failed positive construction, not the terminal target renamed as an exclusion. Its next substantive question is whether a genuinely nonsymmetric full wall can couple all those forced modes while satisfying both real equations. No small deformation, inverse, near-root, favorable phase bound or approximate field is supplied.

FIRST OPEN ARROW: construct or exclude a complete nonsymmetric real-zero graph for this actual U, with its exact remaining whole phase retained.

## 5. Dependencies and scope

Exterior Dirichlet existence/uniqueness is the actual forward-problem interface specified by TASK. Other dependencies: Fourier integration, smooth interior elliptic regularity, real Helmholtz unique continuation, and the printed weighted integration by parts. This is an author derivation; public and local nearest-prior comparison is pending. It is not the old finite torus transport construction, and no historical inverse is imported. No external theorem or verdict is used as a black box. The all-mode energy calculation supplies no quantitative phase residual or nonlinear correction cost.

Reproduction: use the exact formulas in sections 1-3; check the cylindrical Laplacian and integrate with weight rho. There is no computational claim or floating calculation.
