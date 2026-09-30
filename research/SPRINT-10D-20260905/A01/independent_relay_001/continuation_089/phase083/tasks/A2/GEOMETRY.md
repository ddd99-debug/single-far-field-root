# C089 A2 frozen finite physical family

Task ID: C089_WEB01_ORIGINAL_PLANE_DIRECTIONAL_REACHABILITY/A2.
RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_EXACT_DEPENDENCIES. Original UNRESOLVED.

Choose a rotation O with Oe3=d and y=k O^T x. The fixed physical incidence becomes exactly exp(iy3), coefficient one; physical f=4pi FF1 scales as f_phys(hat x)=f_y(O^T hat x)/k. k is not varied.

The primary complete obstacles have centers c+=2e3,c-=-2e3 and radii
r_j(omega)=6+sum_(l=0)^8 beta_jl B_l^8((omega3+1)/2)+omega1 sum_(l=0)^3 zeta_jl P_l(omega3).
The complete radial solids include every radius 0<=r<r_j(omega). Each beta lies in [-1/5,9/5]. For each side, sum_l (1+l(l+1)/2)|zeta_jl|<=1/100. This is one finite family; no backup has been used. The active initial direction search uses zeta=0, but the family allows genuine nonzonal deformations.

The exact starting decimal rationals are:

beta+=[-0.03787222063511271,0.8769244502230195,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2,-0.2]

beta-=[-0.2,0.6123484839476737,-0.2,-0.2,-0.2,-0.2,-0.2,1.6397690588037537,1.8]

zeta+=zeta-=0.

These are the exact second endpoint in phase074/SUBMITTED_STATEMENT_REQ2.md(C); that old response interval is imported only with its proof, not as certification of any current derivative or new step.

For the beta box, r in[5.8,7.8], spherical |grad r|<=8 and great-circle |r''|<=64. Adding the zeta allowance gives r in[5.79,7.81], |grad r|<=8.01. The boundary remains analytic, embedded, and sphere-centered star-shaped. Its normal numerator about the origin is at least 5.79(5.79-2)-2(8.01)>5.92. Thus both individual exteriors and their common exterior have radial access. Support lies in B9.81. Both obstacles contain B3.79(0); their union contains B5.4(0). No component or channel can close.

P±=closed B_(1/4)(±7.5e3) remain inside their own solid with clearance at least .04 and outside the opposite closure with clearance at least1.44. In particular dist(±7.5e3,opposite closure)>=1.69, yielding d_H(closure D+,closure D-)>=1.69 (all physical lengths divide by k). This protects distinctness independently of objective descent. A uniform reach value for the extended nonzonal box is not yet claimed; the zonal beta box has the old explicit reach >.15, subject to independent review of that proof.

For a radial parameter increment eta_j, velocity V_j=eta_j omega and physical normal speed h_j=eta_j(omega dot nu_j)/k. On the actual zero wall the Eulerian boundary datum is -eta_j partial_r U_j=-h_j partial_nu_phys U_j. No arbitrary complex load is an allowed shape control.

The response solver represents the entire outgoing trial field about each own center by sum_(n=0)^L c_jn h_n^(1)(r)/h_n^(1)(6) P_n(mu), multiplied by exp(±2i). Its full far field is multiplied by exp(±2i(1-mu)) and by4pi. Truncating the trial representation does not truncate the actual physical response; continuous whole-wall error estimates must bound their difference. Binary64 fits and holdouts remain UNVALIDATED until then.
