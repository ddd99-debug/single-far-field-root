# Actual azimuthal source continuation and its Sobolev barrier

## statement
For each of the ACTUAL canonical affine and exponential-gap six-control families, take the complete prescribed selected field phi_t (including its full W and gauge) and its actual outward-shell normal densities gamma_a,t and gamma_b,t relative to dOmega. Use k=1,d=e_z, a,b the first two positive j1 zeros, E_l=(2l+1)!!, a_*=5a/4 and c_*=3b/4. Let Y_lm be the standard complex orthonormal harmonics with Y_lm(R_lambda theta)=lambda^m Y_lm(theta), where R_lambda acts by (Psi,Psi_-,mu)->(lambda Psi,lambda^-1 Psi_-,mu). Define the ACTUAL moments
 Z_lm(t)=i integral j_l(rho_a(t,theta)) conjugate(Y_lm(theta)) gamma_a,t(theta) dOmega,
 Q_lm(t)=i integral h_l^(1)(rho_b(t,theta)) conjugate(Y_lm(theta)) gamma_b,t(theta) dOmega.

There exist epsilon>0, t0>0 and C independent of small real t!=0 and lambda such that, whenever |t|<t0 and |t|(|lambda|+|lambda|^-1)<epsilon,
 (sum_m |lambda^m Z_lm(t)|^2)^(1/2) <= C(|lambda|+|lambda|^-1) a_*^l/E_l,
 (sum_m |lambda^m Q_lm(t)|^2)^(1/2)/E_l <= C(|lambda|+|lambda|^-1)c_*^(-l-1)/(2l+1)
for EVERY l>=0. The actual normal densities have holomorphic H^4-valued continuations in this lambda annulus, with the same C(|lambda|+|lambda|^-1) bound. Both complete physical wall traces, full canonical first field and real admissible walls are retained. The moment estimates come from the actual densities, not arbitrary loads or a finite section.

Consequently the SAME outgoing series continues normally on the radial cover to r R_lambda theta for theta real and |r|>a_* throughout this annulus; the SAME regular series continues there for |r|<c_*. More precisely the series are holomorphic in (r,lambda) on these domains for every fixed real theta and normally convergent uniformly on compact r,lambda sets and theta in the real sphere. No single-valued complex-Cartesian assertion across the radial deck flip is made. The outgoing branch and its real exterior far field are unchanged.

This is an azimuthal continuation of the actual source, of width log(1/|t|)+O(1), not an all-radius or globally entire-incidence statement. The complete characteristic-barrier theorem in the appended statement S.md also holds: both actual inner characteristic branches have |w_chi(t)|<0.001, both affine crossings |w_cross(t)|>0.004 for small t, and every whole-sphere complex-azimuth path to either crossing meets a characteristic rotation where the finite-complement Sobolev inverse fails. Thus enlarging the admissible annulus by that full inverse cannot reach those crossings. This does not exclude special-source or more general contour continuation beyond the proved domain.

The original fixed-k,d coefficient-one-plane uniqueness/counterpair goal remains UNRESOLVED. No full entire-incidence two-frame or plane endpoint is asserted.
