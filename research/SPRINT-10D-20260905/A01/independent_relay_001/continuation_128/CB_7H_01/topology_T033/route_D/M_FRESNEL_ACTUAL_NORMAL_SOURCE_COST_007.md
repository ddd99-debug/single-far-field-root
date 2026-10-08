# Actual new-wall normal source cost, not assigned layer charge

AUTHOR_RESEARCH on the SAME S2 realized family. This tests the physical source budget needed to connect the two main chains. No new geometry or freely chosen density is introduced.

Fix R_rem first and the positive spheres b=sigma h^2. For small h, kb<pi. The exact representation U_j,new=U_j-sum b integral G_j tau_j is a mathematical layer expression on the OLD true exterior, including the future balls. It is not a continuation of an unknown new physical field through its solid. It solves Helmholtz inside each ball, and its complete trace is zero there by the exact sphere system. The first Dirichlet eigenvalue of that ball is pi^2/b^2>k^2, so this auxiliary interior field is zero. The exterior derivative jump of the subtracted layer is +tau_j,i/b. Thus the ACTUAL exterior material-normal source on every whole new sphere is exactly

 q_j,new(y_i(eta))=tau_j,i(eta)/b,
 integral_(sphere_i) q_j,new dS=b integral_S2 tau_j,i
                                      =sqrt(b) integral_S2 v_j,i.

This identity pays the full surface area and all solved density modes. Interior uniqueness here is only a small added-ball identification, not an exclusion for the original backgrounds.

The full trial and residual bound in S2/002 give vhat_j,i=sqrt(b)a_j,i^h and ||v_j-vhat_j||_(ell2 X)<=2rho_j(R_rem,h), with rho_j->0 at each fixed R_rem. Pair the COMPLETE error with the constant harmonics, whose Y norm is sqrt(4pi). Therefore

 |sum_i integral_(sphere_i)q_j,new -4pi sigma integral_(Omega_h)a_j^h|
       <=2 sqrt(4pi N b) rho_j(R_rem,h).

At fixed R_rem, N b is bounded and a_j^h->a_j in L2. Choose the same diagonal h(R_rem)>0 still smaller, if needed, to make this whole charge error <=R_rem^(-1), together with the earlier full far-field/local-field errors. No assertion about an L1 norm from H^-1/2 is used.

The ACTUAL solved profile satisfies a_j=e^(-ikR_rem)T+o_(L2)(sqrt(area_R)), T=(1+i gamma)^(-1), area_R=pi A^2 R_rem. Cauchy–Schwarz then yields the full complex charge asymptotic

 e^(ikR_rem)/area_R sum_i integral_(sphere_i)q_j,new dS
                      ->4pi sigma T.

Consequently the unsigned physical normal-source mass obeys

 liminf [sum_i integral_(sphere_i)|q_j,new| dS]/area_R
                         >=4pi sigma |T|>0.

For gamma=1,A^2=pi/k this gives a lower asymptotic coefficient sqrt(2)pi^2 R_rem for each problem's added-wall source mass. This is a lower bound, not an unproved matching upper bound. It is compatible with the individual far-field norm growing only like sqrt(R_rem), because far-field cancellation within the array remains.

Crucial restriction: the individual source masses used by the S1 factorial estimate therefore grow at least linearly on this construction. This does NOT prove that every representation of the PAIRED residual must have growing total variation: common-wall source differences may cancel, and a sharper paired source representation could improve that estimate. Nor does a diverging available majorant prove impossibility of an endpoint by another method. It identifies the unpaid uniform source/geometry budget in the attempted integration, using actual normals rather than prescribed charges.

No new accepted verdict, protected range or CB/SC endpoint is claimed. This is a complete author-side cost calculation requiring independent review if adopted as carrying.
