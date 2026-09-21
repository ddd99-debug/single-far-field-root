# Complete proof of the general transport and balanced finite test

This is a new exact standalone extension. The complete first statement and proof, with its complete C033/F040 carrying proofs, are appended as text dependencies. No verdict is a premise. The first proof's express nonclaim at mu=0 is preserved as its historical scope; the new argument below supplies that previously missing finite-family test. The exact finite arithmetic check in check_balanced_jet_algebra.py is sanity only: all identities and remainder estimates are proved here independently of execution.

## 1. Actual common jets and an arbitrary closed normal frame

Use the physical hypotheses in the new statement. The full C033 proof carried below gives Rellich equality on E only, smoothness to each wall, and finite order of the nontrivial real component at every wall point. The complete first proof explains how exposed transversality makes a whole local fluid quadrant belong to E and gives common smooth jets along the periodic curve without continuing either solution through a solid. The same argument applies to the present arbitrary smooth closed curve.

Choose its arclength orientation, put t=gamma', and let the actual outward normals n1,n2 be the normal frame. Orthogonality gives smooth real functions kappa1,kappa2,tau with

t'=kappa1 n1+kappa2 n2,
n1'=-kappa1 t+tau n2,
n2'=-kappa2 t-tau n1.

The sign of the ambient orientation of (t,n1,n2) is immaterial. A sufficiently small whole normal tube exists because the curve is smooth, embedded and compact. With a=1-kappa1 X-kappa2 Y and J=-Y partial_X+X partial_Y its metric is

(dX-tau Y ds)^2+(dY+tau X ds)^2+a^2 ds^2.

Write D=partial_s-tau J. Its coordinate divergence is zero. The volume element is a, and the Dirichlet energy in these coordinates has normal coefficient a and tangential expression a^-1|D u|^2. Integration by parts therefore yields the exact operator

Delta=Delta_perp-(kappa1 partial_X+kappa2 partial_Y)/a+a^-1 D(a^-1 D).          (1.1)

Here a>0 on a sufficiently small tube. In particular D acts on its coefficients as well as on u; those derivatives have not been discarded.

Let P_j(s,X,Y) be the homogeneous transverse Taylor coefficients of the common actual jet. As in the complete first proof, a finite least n with P_n not identically zero exists. If every coefficient vanished identically around the curve, all its tangential derivatives would vanish too, contradicting finite boundary order for Re U_D1. All lower coefficients and their s derivatives vanish identically. The lowest normal degree of (1.1) and the two zero axes give

P_n=A(s)H_n, H_n=Im(X+iY)^n, n even, n>=2,                                  (1.2)

with smooth periodic complex A not identically zero. No nonvanishing of A at every point is assumed at this step.

## 2. General next coefficients and the cancellation of curvature

Put zeta=X+iY and kappa dot x=kappa1 X+kappa2 Y. At the next degree, (1.1) gives

Delta_perp P_(n+1)=A(kappa dot grad)H_n.

The two quadratic graph terms determine its two axis values. The unique solution is

P_(n+1)=A[Q_c+(kappa dot x)H_n/2],
Q_c=-n b2 Re zeta^(n+1)+n a2 Im zeta^(n+1).                                 (2.1)

Indeed Delta_perp((kappa dot x)H_n)=2(kappa dot grad)H_n. At Y=0 the required value is -n b2 A X^(n+1), and at X=0 it is n a2 epsilon_n A Y^(n+1), epsilon_n=(-1)^(n/2), exactly those of Q_c. A difference would be a harmonic polynomial of odd degree n+1 vanishing on both axes, hence zero. The s dependence of kappa,a2,b2 causes no missing terms at this degree, since tangential derivatives preserve normal degree.

At degree n the equation becomes

Delta_perp P_(n+2)=A F_n-A''H_n+n(2tau A'+tau' A)Re zeta^n
                       +(tau^2 n^2-k^2)A H_n,                              (2.2)
F_n=(kappa dot grad)Q_c+|kappa|^2H_n/2
                       +3(kappa dot x)(kappa dot grad)H_n/2.                 (2.3)

To check the variable coefficients carefully, expand a^-1=1+kappa dot x+O(r^2). Its normal first-order term acting on P_(n+1) and the next normal coefficient acting on P_n give precisely (2.3). At degree n the tangential term in (1.1) is D^2(AH_n). Since D a is O(r), the derivative of a^-1 contributes only degree n+1 or higher. Since tau may vary,

D^2(AH_n)=A''H_n-n(2tau A'+tau' A)Re zeta^n-tau^2 n^2 A H_n.

This includes the tau' term absent in the earlier constant-rate example.

Write p(phi)=P_(n+2)(s,cos phi,sin phi) and m=n+2. The boundary substitutions, with all cubic terms retained, give

p(0)=-n A[b3+(n+1)a2 b2+b2 kappa1/2],
p(pi/2)=n epsilon_n A[a3+(n+1)a2 b2+a2 kappa2/2].                             (2.4)

For verification, partial_Y H_n=nX^(n-1) on Y=0 and partial_X H_n=-n epsilon_n Y^(n-1) on X=0. The second pure normal derivatives there vanish. The corresponding derivatives of the bracket in (2.1) are n[(n+1)a2+kappa1/2]X^n and -n epsilon_n[(n+1)b2+kappa2/2]Y^n. Inserting the graph displacement proves (2.4). Quartic wall terms first enter the next degree.

Projection onto psi=sin((n+2)phi) on [0,pi/2], integrating twice by parts, yields the endpoint expression

integral psi Delta_perp P_(n+2)
 =n(n+2)A[a3-b3+(a2 kappa2-b2 kappa1)/2].                                   (2.5)

The elementary integrals of psi against sin(n phi) and cos(n phi) are respectively 0 and (n+2)/(2(n+1)). Also

(kappa dot x)(kappa dot grad)H_n on r=1
 =n[|kappa|^2 sin(n phi)/2
       +(kappa1^2-kappa2^2)sin((n-2)phi)/2
       +kappa1 kappa2 cos((n-2)phi)].                                       (2.6)

Every term in (2.6) has zero psi projection. The sine terms are orthogonal even modes; for the cosine term the product-to-sum frequencies are 2n and 4, both multiples of four, whose sine integrals on [0,pi/2] vanish. For n=2 the zero sine mode is identically zero and the same cosine calculation remains valid.

Finally the coefficient of Re zeta^n in (kappa dot grad)Q_c is n(n+1)(a2 kappa2-b2 kappa1). Thus

integral psi F_n=n(n+2)(a2 kappa2-b2 kappa1)/2.                               (2.7)

This EXACTLY cancels the curvature term in (2.5). Projecting (2.2) and dividing by n(n+2) proves the full equation

tau A'+(tau'/2)A=(n+1)(a3-b3)A.                                             (2.8)

It uses every necessary physical PDE and wall term. In particular the curvature terms were computed before cancellation, not omitted by a flat-space substitution.

## 3. The closed-curve consequence

By hypothesis tau is nowhere zero, so (2.8) is a regular real-coefficient first-order ODE. Its nontrivial smooth solution A is nowhere zero and has the exact multiplier

exp integral[(n+1)(a3-b3)/tau-tau'/(2tau)]ds.

The derivative integral of log|tau| is zero over the closed curve because tau has a constant sign and is periodic. Since A is periodic, and the displayed exponent is real, the other integral must be zero. This proves new statement A, including its exact leading-order and transport assertions. It imposes no restriction on other components and does not cover zeros of tau, nonorthogonal contact, or competitors lacking the specified whole exposed curve.

## 4. The balanced finite geometry and its exact normals

The full prior statement/proof below proves that the family in new B is analytic, finite, one-sided and has connected exteriors, precisely two exposed orthogonal contact curves, and no other contacts, for sufficiently small positive b/R and |mu|b^2. It also proves full-data inequality for every nonzero mu by its first-circle transport. We do not repeat those foundations as new progress. The remaining test is mu=0 at the second curve, using actual geometric derivatives and new A.

The invariant integral in A is unchanged by uniform scaling of geometry: a3,b3 scale with length^-2, tau with length^-1 and ds with length. Therefore set b=1 ONLY for the geometric calculation and let delta=1/R. No physical field or incident plane is rescaled here. For general b the same calculation applies with delta=b/R to the dimensionless invariant, while the physical k,d remain as first fixed.

At mu=0 the second transverse point is p=(-1,-1). Put theta=s/R, xi=-cos theta+sin theta, a=1+delta xi, q=delta/a. At p the exact orthonormal components of the gradients of f1 and f2 in the old frame (n1,n2,e_s) are

grad f1=(0,-2,-2q), grad f2=(-2,0,2q),
beta=-q^2/(1+q^2), w=(X^2+Y^2)^2/4.

Because f2=0 and w=1 at the second curve, H=f1-beta w f2 has gradient grad f1-beta grad f2 there. Its magnitude and that of grad f2 are

g1=2 sqrt((1+2q^2)/(1+q^2)), g2=2 sqrt(1+q^2).

Their unit outward normals therefore have the uniform expansions

N1=(-delta^2,-1+delta^2/2,-delta+xi delta^2)+O(delta^3),
N2=(-1+delta^2/2,0,delta-xi delta^2)+O(delta^3),                               (4.1)

and g1=g2=2+delta^2+O(delta^3). Each O term here, and every finite derivative in theta needed below, is bounded by a constant times its stated power uniformly on the compact circle. This follows directly from the exact displayed rational/square-root expressions: their denominators are bounded away from zero for delta small, and Taylor's theorem with bounded derivatives on a compact parameter neighborhood applies. In particular these are not truncated numerical normals.

The second curve is gamma2(theta)=Phi(R theta,-1,-1). In the old frame,

gamma2'(theta)=delta^-1 a e_s+n1-n2,
ds2/dtheta=delta^-1 sqrt(a^2+2delta^2)=delta^-1(1+O(delta)).                   (4.2)

The old frame derivatives are n1_theta=n2+cos theta e_s, n2_theta=-n1-sin theta e_s, and (e_s)_theta=-cos theta n1+sin theta n2. From (4.1),

<partial_theta N1,N2>=-1+O(delta),
tau2=<partial_s2 N1,N2>=-delta+O(delta^2).                                   (4.3)

Thus the actual second-curve twisting rate is nowhere zero for all sufficiently small positive delta.

## 5. Genuine Cartesian third jets, with a uniform remainder

Fix theta and a vector v=alpha N1+beta_v N2 at the contact point. The coefficients alpha,beta_v are independent real direction parameters; beta_v is not the geometric orthogonalization coefficient beta. We compute the defining functions along the ACTUAL Cartesian straight line gamma2(theta)+t v. This avoids replacing normal derivatives by derivatives along moving curvilinear coordinate vectors.

In the old orthonormal frame its components are

v1=-beta_v+delta^2(-alpha+beta_v/2)+O(delta^3),
v2=-alpha+delta^2 alpha/2+O(delta^3),
v_s=delta(beta_v-alpha)+delta^2 xi(alpha-beta_v)+O(delta^3).

Write v_r=cos theta v1-sin theta v2, v_z=sin theta v1+cos theta v2, rho0=R+xi, eta=-sin theta-cos theta. The exact cylindrical coordinates of the straight line are

rho(t)=sqrt((rho0+v_r t)^2+v_s^2t^2),
theta(t)=theta+arctan(v_s t/(rho0+v_r t)), z(t)=eta+v_z t.

For theta(t) take the local angular branch at t=0; the resulting jets are periodic and do not require a global choice of arctan branch. For bounded alpha,beta_v and a fixed small t-neighborhood all denominators are positive for delta small. Rationalizing the square root gives the EXACT identity

rho(t)-R=xi+v_r t
 +delta v_s^2 t^2/[sqrt((1+delta(xi+v_r t))^2+delta^2 v_s^2t^2)+1+delta(xi+v_r t)].

Since v_s=O(delta), the additional radial term is O(delta^3) in C^3 of t, uniformly also in theta and in bounded direction parameters. The exact arctangent formula likewise gives
theta(t)-theta=delta^2(beta_v-alpha)t+O(delta^3) in those norms. The expressions extend smoothly, indeed analytically, to delta=0 after rationalization. Thus all the following finite Taylor coefficients have rigorously controlled C^3 remainder, not just pointwise asymptotics.

Now X(t)=cos(theta(t))[rho(t)-R]+sin(theta(t))z(t) and Y(t)=-sin(theta(t))[rho(t)-R]+cos(theta(t))z(t). Substitution gives

X(t)=-1-beta_v t+delta^2[-beta_v t/2+alpha(alpha-beta_v)t^2]+O_C3(delta^3),
Y(t)=-1-alpha t+delta^2[(beta_v-alpha/2)t+beta_v(beta_v-alpha)t^2]+O_C3(delta^3). (5.1)

The coefficient beta(theta(t))=-delta^2+O_C3(delta^3); its theta dependence cannot affect order delta^2. The exact polynomial w=(X^2+Y^2)^2/4 is evaluated along (5.1). Keeping the Taylor polynomial through t degree three, elementary multiplication gives

f2=2 beta_v t+(alpha^2+beta_v^2)t^2
       +delta^2[beta_v t+(beta_v^2-alpha^2)t^2]+O_C3(delta^3),                 (5.2)

H=2 alpha t+(alpha^2+beta_v^2)t^2
 +delta^2[alpha t+(2alpha^2+4alpha beta_v+4beta_v^2)t^2
 +(2alpha^3+6alpha^2 beta_v+6alpha beta_v^2+6beta_v^3)t^3]
 +R4(t,delta)+O_C3(delta^3),                                                (5.3)

where R4 has zero t derivatives through order three at zero. Equation (5.2) is meant through that same Taylor order; any terms of degree at least four can likewise be included in R4 without affecting the calculation.

One direct check of the multiplication is to denote the delta^0 coordinates by X0=-1-beta_v t,Y0=-1-alpha t, and the delta^2 coefficients in (5.1) by X2,Y2. The delta^2 coefficient of f2 is 2X0X2+2(Y0+1)Y2=beta_v t+(beta_v^2-alpha^2)t^2, with its cubic coefficient exactly zero. The coefficient of f1 is (alpha-2beta_v)t+(alpha^2-beta_v^2)t^2. Adding w0 f2, where w0=(X0^2+Y0^2)^2/4, gives precisely the delta^2 polynomial in (5.3). This proves the identities algebraically; the saved rational-arithmetic script only reproduces this finite calculation.

For a smooth defining function F with grad F=g N1 at the point and coordinates x=gamma2+X N1+Y N2, its zero graph X=a2 Y^2+a3Y^3+O(Y^4) has

a3=-F_222/(6g)+F_12 F_22/(2g^2).                                           (5.4)

This follows by Taylor expansion: a2=-F_22/(2g), and the cubic equation is g a3+F_12 a2+F_222/6=0. For the second wall use F=f2, gradient g2 N2 and exchange indices, giving

b3=-F_111/(6g2)+F_12 F_11/(2g2^2).                                         (5.5)

Equations (5.2)-(5.3) give H_222=36delta^2+O(delta^3), H_12=4delta^2+O(delta^3), H_22=2+8delta^2+O(delta^3), while (f2)_111 and (f2)_12 are O(delta^3). With g1,g2 from section 4, (5.4)-(5.5) yield

a3^(2)=-2delta^2+O(delta^3), b3^(2)=O(delta^3),                              (5.6)

uniformly in theta. These are the actual normal graph coefficients required by A at the second curve, not the original X,Y graph coefficients in a different frame.

## 6. Nonzero period and the actual physical conclusion

Combining (4.2), (4.3), and (5.6),

[(a3^(2)-b3^(2))/tau2](ds2/dtheta)=2+O(delta)

uniformly on 0<=theta<=2pi. Integration proves

integral_second_curve (a3^(2)-b3^(2))/tau2 ds2=4pi+O(delta).                  (6.1)

Taylor bounds established above give an actual constant C and interval 0<delta<delta0 with absolute error<=C delta; decreasing delta0 if needed makes it less than 2pi. Thus the integral is strictly positive at every sufficiently small finite positive delta. No limiting obstacle is identified with a physical object: the estimate excludes each member in this positive interval separately.

If the actual unit-plane full data of D1_0,D2 were equal, A would force the left side of (6.1) to be zero. Every hypothesis has been checked: both are original-admissible, the entire second curve is exposed, normals are orthogonal, tau2 has no zeros, the fields are the actual same-plane responses, and the earlier complete proof retains all walls and provides equality only on E. Contradiction. This proves the new mu=0 exclusion. For nonzero mu in the same legal interval the earlier first-circle argument applies unchanged. Shrinking the common parameter bound gives the epsilon in new B.

Because the geometric period is scale invariant, (6.1) reads 4pi+O(b/R) at arbitrary b. The physical proof never uses a normalized field or substitutes a different k or incidence; k^2 cancels only in the exact resonant Taylor projection. Hence the conclusion applies to the originally fixed k,d with coefficient one. This proves new B; section 7 proves the further joint-neighborhood statement C.

## 7. Compact finite family and the complete joint response bound

Fix R,b and a closed interval I strictly inside the legal parameter range. The radial graph construction in the complete first proof depends smoothly on mu, with all derivatives bounded on this compact interval. It gives smooth real ambient identifications of the whole D1_mu exterior with one fixed reference exterior, identity in a fixed collar of a common enclosing sphere. One explicit construction uses polar coordinates about the cross-section center, sends the reference radial boundary graph to the current radial graph, and interpolates to the identity in two fixed radial collars; the graphs stay uniformly close to the circle, so its radial derivative is positive. Extend by the identity outside the tube. Its coefficients, inverse coefficients and all fixed finite derivatives are continuous in mu. It is a diffeomorphism of the whole ambient space, not an identification of fields inside obstacle solids.

Under these identifications the exact outgoing forms, their actual unit-plane forcing and the norm-equivalence constants of the H1 spaces depend continuously on mu. Each operator is invertible by the complete F040 proof. The inverse is locally norm-continuous by its genuine Neumann perturbation identity. A finite open cover of compact I gives a finite bound for all pulled inverse norms; uniform equivalence of the norms transfers it to the actual-domain inverse norms N_mu. The same argument bounds the actual total solutions in H1. The outer trace/far-field map is bounded uniformly because a single fixed obstacle-free sphere collar suffices for its trace estimate. Include the fixed actual D2 in these bounds and choose positive finite N*,V*,C* as in the statement. No uniform estimate on an unrestricted family is being invoked.

The same complete physical operator continuity implies continuity of mu->F_mu in L2 of the whole far-field sphere. New B proves F_mu!=0 at every point of I, including zero. Compactness therefore gives delta0=min_I||F_mu||>0. This is a fixed finite-family consequence, with neither a computed numerical value nor a claim that every admissible geometry is compactly represented.

For two real ambient perturbations h1,h2 satisfying the stated t0 bound, apply the full carried response estimate separately to U_D1_mu and U_D2. Each actual far-field change is at most 2N*c0 V*C* t0. Both actual outgoing solvers, every old wall and their sources are present. The triangle inequality gives

||f_((I+h1)D1_mu)-f_((I+h2)D2)||
 >=delta0-4N*c0 V*C*t0>=delta0/2.

Each perturbation is a global smooth diffeomorphism because ||Dh_j||<=1/4, as proved in the carried response argument. Hence it preserves each obstacle's original admissibility. High derivatives need not be uniformly bounded for this variational H1 estimate, and no such extra geometric bound is inferred. The complete linear response of the two-data difference is the difference of the two actual Eulerian outgoing derivatives, with wall traces -rho_j partial_nu U_Dj. The sum of the two carried quadratic estimates bounds its nonlinear remainder by

N*(c2+2N*c0^2)V*C* (||Dh1||^2+||Dh2||^2), c2=40(1+k^2),

when the linear terms refer to the two pulled first-order operators as in the carried statement. Thus the positive residual floor has been connected to a real legal joint neighborhood and a complete nonlinear response estimate. No arbitrary complex forcing, fixed target-wall substitute or assumed inverse of the correction map is used. This proves new C.

## 8. Exact scope, hostile tests and the first remaining arrow

The repaired finite family passes the old exposed constant-angle and parallel-contact tests, but its full matching fails: nonzero mu is excluded at one contact and zero mu at the other. That is the precise finite-construction failure. Changing a third-jet parameter to satisfy one necessary period did not satisfy the second independent actual contact restriction. No lower residual, normalized field, fixed-shell spectrum or finite modal solver was used.

The general condition remains necessary only. If tau vanishes, division and the regular period argument are unavailable; (2.8) itself remains the formal finite-jet identity at the globally chosen leading order, but no stronger conclusion at such zeros is part of this statement. Nonorthogonal rational contact and pairs without exposed transverse contact are likewise outside A. Even imposing every proved period balance does not construct convergent common Cauchy data or an original outgoing pair. Thus the original full alternative remains UNRESOLVED. The first missing original arrow is a mechanism controlling the complete actual wall/field matching for competitors that satisfy, or avoid, these contact restrictions. No arbitrary pair is assumed to lie on the tested finite path.
