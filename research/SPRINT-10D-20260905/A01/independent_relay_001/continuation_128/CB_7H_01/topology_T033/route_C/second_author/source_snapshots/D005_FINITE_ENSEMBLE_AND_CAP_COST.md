# D005 — finite positive ensemble: complete interaction cost and bounded-support countertest
AUTHOR_RESEARCH / mechanism test. No new matched state, protected range, inverse or terminal conclusion. No numerical calculation. Current source is the SAME fixed U_D[p]; auxiliary U_D(.;-theta) is only its actual response kernel.

## 1. Full ensemble calculation, not independent point loads
Fix finitely many distinct true-fluid centers x_i, positive numbers rho_i, and put b_i=t rho_i. Let G_D=Phi+R_D be the complete outgoing Dirichlet Green function. In the direct product of whole spherical H^(-1/2) density spaces, the rescaled single-layer system has diagonal S_(kb_i)+b_i R_ii and off-diagonal b_j G_ij. Every kernel is evaluated at x_i+b_i xi,x_j+b_j eta; all old D sources are inside G_D. At t=0 the diagonal is S_0, whose full eigenvalues are1/(2l+1).

Use the finite product max norm. For fixed separated center balls choose ACTUAL operator majorants c_ii,c_ij for the diagonal perturbation and each smooth off-diagonal block, after S_0 inverse, including the chosen small center neighborhoods. Then
  ||K(t)-I|| <= t K_*=t max_i(c_ii rho_i+sum_(j!=i)c_ij rho_j).
This is NOT an N-independent bound nor a source-count argument. Choosing tK_*<=1/2 gives the full inverse and
  sigma_i=U(x_i)1+O_X(t C_U)
with C_U paid from K_*, actual complete U and its gradients. Density signs follow the representation U_new=U-sum_i b_i int G_D sigma_i.

Full farfield reciprocity then yields
  delta F=t G+E_t,
  G(theta)=sum_i rho_i g_(x_i)(theta),
  g_x=-4pi U(x)U_D(x;-theta),
  ||E_t||_H^s <= t^2 B_s
for every FIXED finite s. B_s is a finite explicit combination of the above block majorants, sum rho_i, actual source gradients and angular/center derivatives of the full Green farfield on these compact separated sets. It is not replaced by a uniform unspecified inverse. All angular modes are retained by the whole Sobolev inverse; physical identification follows zero trace on every old/new wall and actual exterior uniqueness. This construction is the general-background version of the FULL-read phase065/P_CORE section1 (blob34ce50...), so the interface itself is REUSE.

If a finite positive combination satisfied ||G-H||<=epsilon||H|| for H=-F, the exact inequality would be
  ||F+delta F|| <= (1-t+t epsilon)||F||+t^2 B_0,  0<t<=1.
To infer a useful fixed contraction one must pay t B_0/||F||, K_*, all b_i/separations and then the connected-root error. Cone density supplies NONE of those bounds. Thin-root convergence can make one finite error small but its reach/strong cost is not uniform.

## 2. Actual forward-direction cap: a bounded positive cone is not arbitrary
The complete original-p responses have, uniformly in theta,
  U(x)=exp(ik d.x)+O(1/|x|),
  U_D(x;-theta)=exp(-ik theta.x)+O(1/|x|).
Uniform constants here come from the fixed physical D forward solver applied to the compact smooth plane-direction family, not a changed-geometry inverse. Hence there exists a fixed R_0 outside D with
  |U(x)U_D(x;-theta)-exp(ik(d-theta).x)|<=1/4
for |x|>=R_0, all theta.

Now impose an ACTUAL finite support cap R>=R_0. For R_0<=|x|<=R and |theta-d|<=min(1,1/(2kR)), the phase has magnitude<=1/2, and cos(phase)>=7/8. Therefore
  Re g_x(theta)<=-4pi(7/8-1/4)<=-2pi.
Choose any nonnegative smooth cap function psi with integral1, supported strictly in this cap. Then every finite positive combination obeys
  Re integral psi G <= -2pi sum rho_i.                 (D5.1)
The same holds for its L2-closed cone at fixed R; in particular that cone has a NONZERO smooth L2 polar. This is a real original-p correlation, not an arbitrary matrix or independently chosen kernel.

For an actual desired H=F_other-F_D satisfying
  h=Re integral psi H>0,
Cauchy--Schwarz gives the complete mismatch lower bound
  ||G-H||_L2 >= (h+2pi sum rho_i)/||psi||_L2.
This is conditional on that ACTUAL target sign; it is NOT true for every residual or after freely interchanging the active material. No new field/pair is constructed to manufacture the sign.

The restriction also persists in the genuinely controlled nonlinear ensemble: from section1,
  Re integral psi delta F <= -2pi t sum rho_i + ||psi||_2 B_0 t^2.
If the last term is at most (pi/2)t sum rho_i, and the complete connected-material error has cap pairing at most the same amount, the final correction still has strictly negative cap pairing. It cannot equal H with h>0. The smallness conditions are explicit proof-regime conditions, not a claimed universal obstruction for large finite devices.

## 3. What this changes, and what it does not
D002's sign choices use unrestricted distant centers. Even if a new proof gave unrestricted L2 cone density, it cannot be converted to bounded-support positive-capacity density: (D5.1) is a direct obstruction. As R grows, the cap shrinks and its L2 test norm grows; there is no uniform error floor from this argument over unbounded support. Likewise positive and negative coefficients are not interchangeable physical additions, and simultaneously changing BOTH materials is a different correlated map. Oppositely signed two-material returns might remove this particular cap restriction; they still require the full new two-background interaction/nonlinear cost.

This is not a CB uniqueness theorem, global positive-bulb impossibility, or a new near-root. It may be an old positive-cone calibration under changed observation norm; targeted prior comparison remains pending. It must not become the stage's main result merely because the short sign proof is complete. The next meaningful arrow is a complete target-aligned TWO-material finite correction with actual source/spacing/strong-geometry costs, or a different substantive source input; not more single-member cone algebra.

## Source scope
FULL-read inputs/c107/corpus_text/34ce50ebb626a991ad2b9a11275a435b719d0817.txt (phase065/P_CORE) includes complete fixed finite-ball system, its actual moment inverse, nonlinear target step and the positive phase-floor/amplitude failure. Its cited large appended proof/certificates are not rerun/imported here. Other C068 positive-cone modules remain to be located/read by C2. Current D002/D003/C006 are author material, not acceptance.

