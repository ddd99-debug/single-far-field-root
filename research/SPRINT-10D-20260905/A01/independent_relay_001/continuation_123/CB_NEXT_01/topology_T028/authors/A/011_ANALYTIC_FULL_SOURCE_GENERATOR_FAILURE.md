# A005: an actual correlated nonaxisymmetric generator fails its real wall at second order

AUTHOR_DERIVATION. This is a new calculation relative to the FULL actually read C098/T026 proofs, not a worldwide-first assertion. It is a local source-subclass failure, not general CB/SC uniqueness or a two-wall construction. It uses the original p and the entire actual response, not a new incident wave or a truncated field.

## Statement and precise scope

Fix k>0, d in S2 and any R>0. Let U_R be the complete actual original-p sphere field continued to x!=0, with the convergent series and source definitions in007. Let a be any fixed nonzero REAL vector with a.d=0. For real epsilon set

V_epsilon(x)=U_R(x)+epsilon D U_R(x),  D=a.grad.          (A11.1)

There exist delta>0 and epsilon0>0, depending on this exact source, R and a, such that for0<|epsilon|<epsilon0 no bounded open material E containing0, with its WHOLE boundary contained in R-delta<|x|<R+delta, can have V_epsilon=0 on all its boundary. In particular this generator cannot deform the known complete sphere zero wall into a nearby complete real wall, let alone supply two nearby legal zero walls.

This is stronger than excluding only a C2 family of walls: the final fixed-ray argument excludes arbitrary enclosing boundaries in that annulus. It does NOT exclude distant walls, finite large epsilon, other full source corrections, or any actual matched pair outside this source family. No quantitative delta or epsilon0 is claimed.

## Entire actual source and all-tail physics

Because Dp=ik(a.d)p=0, V_epsilon=p+[s_R+epsilon D s_R] exactly. Derivatives of the complete outgoing spherical series remain outgoing with uniform far-field/derivative convergence as established from the same factorial majorants. It is homogeneous Helmholtz on punctured space. This is a correlated all-degree source: its coefficients are fixed derivatives of the actual sphere response, not independently prescribed moments or q. D transverse to d makes the field nonaxisymmetric for nonzero epsilon.

For a compact inward representation, first use the exact cutoff source sigma_R from007 inside a fixed rho<R. Then sigma_epsilon=sigma_R+epsilon D sigma_R has the SAME compact support, and its potential equals s_R+epsilon D s_R outside rho, by differentiating the complete convolution (integration by parts has no boundary term for compact smooth sigma_R). The two real source components are recovered from exp(-ik d.y)sigma_epsilon; they are not free. Choose rho<R-delta so any hypothetical E encloses the retained source. These sources are not cutoff entire local calibrations and no cancellation to the free plane occurs.

## Actual source phase is not constant

On the sphere let q(t)=partial_r U_R(R,t), t=d.nu. It is real-analytic in t on a neighborhood of[-1,1], complex-valued and not identically zero. Its FULL Legendre coefficients are

q_l=-i(2l+1)i^l/[kR^2 h_l(K)], K=kR.

In particular, using h0(K)=-i exp(iK)/K and h1(K)=-(1+i/K)exp(iK)/K,

q_1/q_0=3i h0(K)/h1(K)=-3K/(K+i),
Im(q_1/q_0)=3K/(K^2+1)>0.                              (A11.2)

Thus q cannot lie in one constant complex line. This is an exact necessary projection of the COMPLETE actual source, not a two-mode model. If Im(q'(t)conj(q(t))) vanished identically on any open regular interval, q would have constant phase there; real-analytic continuation of the corresponding real component would make q globally constant phase, contradicting(A11.2). Therefore there exists t0 in(-1,1), t0!=0, with q(t0)!=0 and

Im(q'(t0)/q(t0))!=0.                                   (A11.3)

Zeros are not divided out; the chosen point is regular. Pick nu0 with d.nu0=t0 and a_n=a.nu0!=0, possible because a is nonzero and perpendicular to d.

## Joint field/real-wall expansion, with all actual terms

Use a radial graph r=R+epsilon h+epsilon^2 g+O(epsilon^3) near nu0, with h,g REAL. On the complete original sphere, U_R=0 and all tangential derivatives of its trace vanish. Helmholtz in spherical coordinates gives

U_rr(R,nu)=-2q/R.

Write a_t=a-a_n nu. Direct differentiation gives

(DU_R)|B=a_n q,
partial_r(DU_R)|B=a_n U_rr+a_t.grad_B q.

The order-epsilon zero equation forces h=-a_n wherever q!=0. Substituting this into the order-epsilon2 residual gives EXACTLY

q[g+a_n^2/R]-a_n a_t.grad_B q.

Since a.d=0 and grad_B t=(d-t nu)/R, this equals

q[g+a_n^2/R]+(a_n^2 t/R)q'(t).                         (A11.4)

The free real second-order displacement g can cancel only the component parallel to q. Its phase-transverse component is

(a_n^2 t/R) Im(q'(t)/q(t)).                            (A11.5)

At the selected nu0 it is nonzero by(A11.3). This is the first nonautomatic ACTUAL-source term. No actual q has been replaced by a free two-phase datum, and no separated-wall inverse is invoked.

## Turning the jet into an exact finite small-parameter exclusion

Fix this nu0 and set alpha=arg q(t0). The real-analytic function

f(epsilon,r)=Re(exp(-i alpha)V_epsilon(r nu0))

has f(0,R)=0 and f_r(0,R)=|q(t0)|>0. The real-analytic implicit-function theorem gives a unique analytic real root r(epsilon) in a fixed rectangle |epsilon|<epsilon1, |r-R|<delta, after shrinking it if necessary. Its first two coefficients are exactly the real cancellation coefficients computed above. Every COMPLEX zero in that rectangle must use this real root.

At that root, the imaginary residual has expansion

Im(exp(-i alpha)V_epsilon(r(epsilon)nu0))
= |q(t0)| [a_n^2 t0/R] Im(q'(t0)/q(t0)) epsilon^2
  +O(epsilon^3).

Its leading coefficient is nonzero. Analyticity bounds the remainder on a smaller interval, so this residual is nonzero for every0<|epsilon|<epsilon0. Thus there is NO complex zero on this fixed ray within the whole annulus R-delta<r<R+delta.

Any bounded open E containing0 whose entire boundary lies in that annulus has an initial exit point on this ray, by the elementary first-exit argument: the supremum of radii whose initial segment lies in E is positive, finite, belongs to the boundary, and consequently lies in the annulus. Its required complex zero contradicts the ray exclusion. No radial graph, global star-shapedness, smoothness or axisymmetry of E is needed in this last step. Shrink delta<R/2 and the source cutoff radius below R-delta to preserve actual source clearance.

## Concrete correction test, and why it is not yet a new realization

Try the correlated second-order repair

W_epsilon=U_R+epsilon DU_R+(beta/2)epsilon^2 D^2U_R,

where beta is a constant complex coefficient, while walls remain REAL. On the original sphere,

D^2U_R=q(|a|^2-3a_n^2)/R-2a_n^2 t q'(t)/R.             (A11.6)

At a_n=0, choose a regular q point. The second-order phase equation forces Im(beta)=0 because its extra transverse term is Im(beta)|a|^2/(2R). For real beta, the transverse coefficient is(1-beta) times(A11.5), so beta=1 is necessary for a complete C2 real wall family. With beta=1 the second-order residual is purely

q[g+|a_t|^2/(2R)],

and choosing g=-|a_t|^2/(2R) cancels it exactly at that order. These are the first two jets of the translated sphere centered at-epsilon a.

Taking ALL translation terms gives exp(epsilon D)U_R=U_R(x+epsilon a), and because a.d=0 its incident is still exactly p. The zero geometry is exactly the translated original geometry, its singular source translates with it, and no new two-wall property is created. This pays a genuine all-order correction, but it is merely physical translation. Second-order jet agreement alone does not prove every possible higher correction is translation; a nontranslation full correction remains unconstructed.

## Dependencies, comparison and first remaining condition

Read FULL C098 STATEMENT/RESULT/PROOF/ATTEMPTS/DEPENDENCY_SCOPE. Its carrying obstruction is a fixed K40 equatorial Re U sign with a signed infinite tail and exact finite certificate, excluding every enclosing E; this proof imports NONE of those inequalities, certificate values or acceptance. It instead tests a nonaxisymmetric derivative of the actual full source for ANY fixed K>0 and obtains an actual second-order phase obstruction. The complete actual source and standard local uniqueness/analytic IFT are shared background, not current novelty claims. The complete C121 A007/C008 source-return/range results are not re-labelled here.

The first unpaid constructive condition is a nontranslation correlated FULL source correction which generates a complete real first wall and then a distinct complete return wall. The displayed first-derivative generator fails, and its paid exponential completion only translates. This result is an exact local generator rejection, not a carrying solution to the full CB problem. No numerical computation, field truncation, old certificate rerun, public upload, independent review or proof service has occurred.
