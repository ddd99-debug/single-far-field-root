# Executed nonrotational contact construction and its rejection

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. This is a new geometric application of OLD phase069 contact restrictions, not a new transport theorem. Original target remains unresolved. No independent verifier was called by C3.

Fix normalized k=1,d=e3 solely for writing geometry. At original k,d map y=kQ^T x, Qe3=d; the coefficient-one plane is unchanged and far fields rotate and acquire factor 1/k.

Put a=3,R=6, epsilon=pi/2. Tube coordinates about the radius-R core circle are

T(r,theta,phi)=((R+r cos theta) cos phi,(R+r cos theta) sin phi,r sin theta).

Define F=3theta+epsilon cos phi and

h=a cos F / sqrt(9+a^2 epsilon^2 sin^2 phi/(R+a cos theta)^2),

r_plus=a+h, r_minus=a-h.

Each solid is the entire radial tube 0<=r<r_plus/minus, including its core circle. Because 2a/3<=r_plus/minus<=4a/3<R, these are smooth embedded analytic solid tori, bounded with connected exteriors. Both contain the core tube r<2a/3; their union is a positive radial tube around the same core, so its exterior is connected. They are distinct, nonnested and nonrotational. The six contact curves F=pi/2+j pi all lie at r=a and are exposed to the unbounded common exterior. The full boundary is present.

At any contact, the tangential gradient of h on the base torus r=a has norm exactly one. Thus outward normals (n0-grad_S h)/sqrt2 and (n0+grad_S h)/sqrt2 are orthogonal. Avoiding irrational-angle exclusion is NOT sufficient for realization.

On the contact F=pi/2, theta(phi)=epsilon(1-cos phi)/3. Let rho=R+a cos theta and v^2=a^2 theta_phi^2+rho^2. With s actual arclength, direct differentiation gives

tau=<partial_s n_plus,n_minus>=-R theta_phi/v^2.

Indeed n0=e_r, grad_S h=-(rho e_theta-a theta_phi e_phi)/v, and tau=<partial_s n0,grad_S h>. Since partial_s n0=(theta_phi e_theta+cos theta e_phi)/v, the displayed formula follows exactly.

At phi=0, theta=0, tau=0 and

partial_s tau=-R epsilon/[3(R+a)^3] !=0.

The true normal plane there is the meridian y=0. In that plane h(theta,0)=-(a/3)sin(3theta). Reflection z->-z exchanges the two walls and exchanges their outward normal axes n_plus=(e_rho+e_z)/sqrt2 and n_minus=(e_rho-e_z)/sqrt2. Therefore their exact cubic normal-graph coefficients satisfy a3=b3.

OLD phase069 SUBMITTED_STATEMENT.md part B2, carrying proof SUBMITTED_PROOF.md sections on true-side common jets, simple zeros and formal finite-order selection, requires at a simple zero of tau that delta=a3-b3 have exact order zero and

delta(0)/tau'(0)=(m+1/2)/(n0+1)>0

for integers m>=0 and even n0>=2. Our delta(0)=0 violates this. The proof does not assume that the globally first amplitude is nonzero: select the first transverse coefficient with nonzero full tangential Taylor series using the OLD finite boundary-order argument. Its transport is valid in the formal Taylor ring and supplies the contradiction. An equivalent local scalar calculation gives exponent -1/2 and excludes nonzero smooth matching.

Consequently these actual whole tori cannot have the same full complex far field for the prescribed unit plane, at any physical scaling. This is an author-side exact application of a carried scoped theorem, not an independent verified new theorem or original-class uniqueness. The OLD mechanism was discovered by lead feedback after C3's independent geometry calculation; that exposure is explicitly retained.

First failed physical condition: compatibility of the common nonflat true-side field jet at the exposed point phi=0. Failure occurs before global outgoing matching. Numerical ring optimization was abandoned rather than performed on this excluded pair.

Repair pursued in this same task: separated nested nonrotational tori, eliminating every contact premise, with actual unit-plane response and a whole-second-wall real displacement test. See PROOF.md and finite_wave_diagnostic.py.
