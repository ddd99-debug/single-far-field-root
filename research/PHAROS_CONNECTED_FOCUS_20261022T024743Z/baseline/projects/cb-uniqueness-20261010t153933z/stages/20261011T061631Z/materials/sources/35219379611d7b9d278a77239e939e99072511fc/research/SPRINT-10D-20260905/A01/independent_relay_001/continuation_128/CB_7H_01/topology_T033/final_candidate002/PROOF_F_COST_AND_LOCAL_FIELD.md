# Remaining proof of F2 on the SAME solved-source realization

PROOF_F_SETUP and PROOF_F_MAIN are the complete first part of this proof. Their full old response kernels, positive capacities, actual sources, all-angle output estimates and complete trace-space realization are retained. No additional load is prescribed here.

## Individual radiation cost

Write area_R=pi A^2 R_rem, gamma=2pi sigma/k, T=(1+i gamma)^(-1), and a_j=(A_j^s)^(-1)f_j. The proved estimates are

 ||f_j-e^(-ikR_rem)||_2=O(sqrt(area_R)/R_rem),
 ||a_j-e^(-ikR_rem)T||_2=o(sqrt(area_R)).

The pairing is linear in its first entry. Therefore

 <f_j,a_j>/area_R -> conjugate(T),
 Im conjugate(T)=gamma/(1+gamma^2)>0.

The COMPLETE sheet radiation identity, proved by Green on both sides of the mathematical layer with every old wall zero, is

 c_rad ||Q_j^s a_j||_2^2=4pi sigma Im<A_j^s a_j,a_j>
                              =4pi sigma Im<f_j,a_j>.

This yields ||Q_j^s a_j||^2/area_R -> C_sigma as stated. Since the fixed old F_j has finite norm, the cross term in ||F_j-Q_j^s a_j||^2 is O(sqrt(area_R)), which vanishes after division by area_R. The selected finite-radius realization has error <=R_rem^(-1), so the same limit holds for its actual far fields. For sigma=k/(2pi), A^2=pi/k, C_sigma=16pi^2 and area_R=pi^2 R_rem/k; their product is16pi^4 R_rem/k.

This calculation uses full angular flux, not point evaluation from an L2 norm. It neither assumes a disk-size-independent radiation operator norm nor omits the grazing sector.

## Actual local old fields

Fix a compact K in the true old exterior of D_j and a finite derivative order m. Its clearance from the remote disk is positive for large R_rem. With x_z=-R_rem d+z, r_z=|x_z| and omega_z=x_z/r_z, expand the SOURCE variable of the complete Dirichlet Green kernel:

 G_j(x,x_z)=e^(ik r_z)/(4pi r_z) U_j(x;-omega_z)
                  +O_(C^m(K))(R_rem^(-2)).

To prove this, expand the explicit Phi(x-x_z) and its entire trace on the fixed old wall, in every finite Sobolev norm needed. The remainder is O(R_rem^(-2)). Apply the same complete fixed outgoing Dirichlet map and local elliptic regularity. The leading incident exp(-ik omega_z.x) plus its old-wall correction is precisely U_j(x;-omega_z). This is a mathematical kernel expansion in actual fluid, not an unknown field extended through a solid.

Smooth dependence of this auxiliary forward family on the incident direction, obtained by differentiating the fixed plane boundary data, gives U_j(x;-omega_z)=U_j(x;d)+O_(C^m(K))(|z|/R_rem). Since ||a_j||_1<=C L^2, L=A sqrt(R_rem), the complete mathematical sheet field satisfies

 ||U_j^s-(1-t_j,R)U_j||_(C^m(K))
       <=C_(j,K,m)(L^3/R_rem^2+L^2/R_rem^2),
 t_j,R=sigma integral e^(ik r_z)a_j(z)/r_z dz.

The solved-source Fresnel calculation already proves

 t_j,R -> [i gamma/(1+i gamma)](1-e^(i phi)),
 1-t_j,R -> alpha.

Thus U_j^s -> alpha U_j in C^m(K), with error bounded by C_(j,K,m)(E_L+R_rem^(-1/2)+R_rem^(-1)). The same proof in own-side smooth boundary collars, using homogeneous old-wall traces and boundary regularity, gives convergence of the old physical normal derivatives. No field is evaluated on the wrong side of new or old material.

## Transfer to finite positive balls and the diagonal order

At every fixed R_rem, the full density error in PROOF_F_MAIN section7 tends to zero in ell2 H^(-1/2). Layer evaluation from that finite disk to a fixed separated K is bounded into C^m(K), with a bound allowed to depend on R_rem,K,m. The full cell-to-sphere and Galerkin errors likewise tend to zero in these evaluation norms because the evaluation kernels are smooth and separated. Choose h(R_rem)>0 small enough to make the far-field error and any given finite collection of local errors <=R_rem^(-1), while also h(R_rem)<=R_rem^(-1).

An increasing exhaustion of the true old exterior by compact sets, together with increasing finite derivative order, supplies the simultaneous assertion for every fixed K,m. This is a diagonal choice of finite positive radii, not a uniform bound on growing compacts, global analytic width, or strong geometry. Every finite member remains its own exact original-plane scattering problem.

At alpha=0 both old local fields and old sources vanish locally in the limit, while the individual full outgoing far fields diverge in norm. The incidence at infinity remains coefficient one for each finite member. The local and infinity limits do not commute because the added material escapes. These are costs of this actual specified family, not a theorem excluding every possible CB construction.

## Preserved repair provenance

The original author cost note M_FRESNEL_COMMON_RADIATION_COST_005.md printed16pi^3 R_rem/k after correctly displaying C_sigma and area_R. Its separately preserved ERRATUM_001 corrects the product to16pi^4 R_rem/k. This packet uses the corrected coefficient; it has no inherited review on changed bytes.
