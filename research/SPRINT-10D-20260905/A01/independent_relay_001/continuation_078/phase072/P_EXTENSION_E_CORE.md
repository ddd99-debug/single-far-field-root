# Full proof of E: exact subtraction and outgoing phase regularization

The complete previously frozen A-D statement and proof are appended below as exact mathematical content, not as a verdict. Only their actual geometry, global scattered-field estimates and transformed equation are used. This submission's new conclusion is E alone. A-D is not resubmitted as a new discovery. No pending/favorable report is a premise.

## 1. Uniform true-fluid estimates and the L2 limit

Let x_delta be the stated circles. Their radius rho=b exceeds R+2a, so they all avoid every old solid K_j, and the limiting circle except for c also lies in the true old fluid. On a small ball about c the full actual outgoing expansion gives |G|<=C and |grad G|<=C/r^2. The derivative estimate follows directly from G=L/r s_D(Ix), DI=L^2 O/r^2, s_D(Ix)=O(r), grad s_D(Ix)=O(r), all with the differentiated Green expansion carried below. Away from c the union of these circles for delta in[0,delta_0] is compact in the true fluid; the full functions and derivatives are bounded there. In particular g_delta is uniformly bounded on the whole circle.

For theta!=0 let g_0(theta)=G(b cos theta,b sin theta,c_z). This is an actual fluid evaluation, not continuation into a solid. Give it any value at theta=0. It is bounded almost everywhere. On the vertical segment x_t(theta), 0<=t<=delta,
 |x_t(theta)-c|^2=t^2+4b^2 sin^2(theta/2)>=4b^2 sin^2(theta/2).
Thus the fundamental theorem of calculus and the actual gradient estimate give
 |g_delta(theta)-g_0(theta)|<=C delta/|theta|^2,
for 0<|theta|<=pi, with a change of fixed constants also covering the compact part away from c. Uniform boundedness provides the second bound C, hence their minimum. For sufficiently small delta, split the normalized squared integral at |theta|=sqrt(delta). The first part is bounded by C sqrt(delta); the second by
 C delta^2 integral_(sqrt(delta))^pi theta^-4 dtheta<=C sqrt(delta).
This proves the claimed norm estimate. Units are absorbed in the constants of this fixed geometry; there is no dimensionless uniform-class claim.

For delta>0, actual smoothness gives continuity of delta->g_delta into L2. The proved estimate supplies continuity at0. Therefore its image for delta in[0,delta_0] is compact. The Fourier projections Pi_N have norm1 and converge strongly to identity on L2 by completeness of exp(im theta). For any tolerance choose a finite L2 net of this compact image and then an N approximating all its finitely many centers; the contraction bound controls every other element. This proves the uniform projection limit. It is an approximation statement, not membership in a finite Fourier subspace.

## 2. Smooth outgoing compactification with complete source dependence

We justify more than a merely formal expansion. Take a fixed sphere enclosing D. For y=c+L^2 omega/r and z on that sphere put
 Q(r,omega,z)=sqrt(1+2r omega dot(c-z)/L^2+r^2|c-z|^2/L^4),
choosing the positive branch for real sufficiently small r and omega on S^2. It is real analytic jointly near {0} times S^2 times the compact source sphere. The quotient (Q-1)/r has a removable real-analytic extension there, since Q(0)=1. The exact Green kernel then satisfies
 exp(-ikL^2/r) Phi_k(c+L^2 omega/r,z)
 = r/(4pi L^2 Q) exp(ik L^2 (Q-1)/r).
The double-layer kernel is obtained by differentiating this exact expression in the fixed source variable z. Its expression has the same removable analytic structure after division by r. Integrating these kernels against the two smooth fixed physical Cauchy traces yields an actual real-analytic extension of
 F(r,omega)=(L^2/r)exp(-ikL^2/r)s_D(c+L^2 omega/r)
to r=0. Uniform analytic neighborhoods on a finite coordinate cover of S^2 and the compact source sphere justify all differentiations and convergent local power series under the integral. No analytic obstacle boundary or convergence of its wall Taylor jets is assumed; the integration sphere is in the true exterior and its source traces are fixed smooth functions. The leading coefficient is exp(ik c dot omega) f_D(omega), by the full far-field definition. Both Green layers are used.

Set G=L^-1 exp(iK0/r)F, K0=kL^2. The exact transformed equation is (Delta+K0^2/r^4)G=0. Differentiate the product in spherical coordinates: for the phase a(r)=exp(iK0/r),
 a'/a=-iK0/r^2,
 a''/a+2a'/(ra)=-K0^2/r^4.
The phase-square term therefore cancels the full potential, and multiplication by r^2 gives exactly
 r^2 F_rr+(2r-2iK0)F_r+Delta_(S^2)F=0.
The smooth extension permits the stated r=0 relation. The value F(0) is the ACTUAL complete outgoing coefficient determined by the whole original exterior boundary problem, not a chosen cavity load. This blow-up keeps every direction at r=0 separately and does not turn G or V into a smooth Cartesian function at c.

## 3. Physical interpretation and limits

The known plane has been subtracted exactly, never changed. All actual old and image walls remain and every response is its true direct solution. The E1 regularization therefore is a valid hostile test of any assertion that the A-D TOTAL-field tail excludes all angular approximation. The E2 regularization supplies a correct full outgoing representation, without deleting the dependence of f_D on all walls. It gives no equality of the two independently determined f_D's and no nonlinear physical shape-control inverse. In particular it neither repairs a two-wall match nor excludes one. Original UNRESOLVED.
