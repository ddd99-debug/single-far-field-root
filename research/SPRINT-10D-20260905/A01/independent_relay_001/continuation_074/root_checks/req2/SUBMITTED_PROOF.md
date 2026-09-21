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


# COMPLETE FIRST STATEMENT — EXACT CARRYING TEXT

# Closed-contact transport and a finite analytic two-obstacle test

## Common physical hypotheses and conventions

Fix k>0 and d in S^2 first. An admissible obstacle D is a bounded open subset of R^3 with a one-sided C-infinity boundary and connected exterior G_D=R^3\closure(D); neither D nor its boundary is required to be connected. Its actual total field is U_D(x)=exp(ik x dot d)+u_D^s(x), with (Delta+k^2)U_D=0 on G_D, U_D=0 on the WHOLE boundary, and u_D^s outgoing. Write f_D for its complete complex far field, using u_D^s(x)=exp(ik|x|)f_D(x/|x|)/|x|+O(|x|^-2). Only the scattered part is outgoing.

The following is a scoped necessary-condition/exclusion theorem, not full original-class uniqueness and not a counterpair.

## A. Necessary cubic-jet balance at an entire exposed contact circle

Let D1,D2 be any two admissible obstacles with f_D1=f_D2 for this same unit plane. Let E be the unbounded component of G_D1 intersect G_D2. Suppose their boundaries contain the circle parameterized, after a rigid choice of coordinates, by gamma(s)=(R cos(s/R),R sin(s/R),0), with s in R/(2pi R Z), R>0. Define theta=s/R and tubular coordinates

Phi(s,X,Y)=((R+xi)cos(theta),(R+xi)sin(theta),eta),
xi=cos(theta)X-sin(theta)Y, eta=sin(theta)X+cos(theta)Y.

Assume the entire circle is in boundary(E), and in some whole tubular band the two actual boundary sheets have the smooth graph expansions

X=-Y^2/(2b)+mu1(s)Y^3+O(Y^4),
Y=-X^2/(2b)+mu2(s)X^3+O(X^4),

respectively, for some b>0. Here mu1,mu2 are real smooth periodic functions and the remainders are jointly C-infinity and periodic; their values and all higher jets are otherwise unrestricted. No analytic extension through either solid is assumed. Obstacle sides may be any consistent one-sided choices. No restriction is placed on other boundary components or other intersections outside the specified band.

Then

integral_0^(2pi R) [mu1(s)-mu2(s)] ds = 0.

This conclusion covers every possible finite leading vanishing order of the actual field at the circle; order two is not an extra hypothesis.

## B. A finite analytic family passing the old contact-angle tests

Choose the circle axis parallel to the already fixed d. There exists an absolute epsilon>0 such that the following construction is valid whenever R>0, 0<b/R<epsilon, and |mu|b^2<epsilon. In the Phi coordinates put

f1_mu(X,Y)=X^2+Y^2+2bX-2b mu Y^3,
f2(X,Y)=X^2+Y^2+2bY.

Let t_mu be the unique root near b of t[(1+mu t^2)^2+1]=2b, and set p_mu=(x_mu,y_mu)=(-t_mu-mu t_mu^3,-t_mu), r_mu^2=x_mu^2+y_mu^2. At this point define q_j=grad_(X,Y) f_j, j_j=-y_mu(q_j)_X+x_mu(q_j)_Y, and

a_mu(s)=1+[cos(s/R)x_mu-sin(s/R)y_mu]/R,
beta_mu(s)=[q1 dot q2+R^-2 j1 j2/a_mu(s)^2]/[|q2|^2+R^-2 j2^2/a_mu(s)^2],
w_mu(X,Y)=(X^2+Y^2)^2/r_mu^4.

Define the actual solids

D1_mu=Phi({X^2+Y^2<9b^2, f1_mu-beta_mu(s)w_mu f2<0}),
D2=Phi({X^2+Y^2<9b^2, f2<0}).

These are distinct bounded real-analytic solid tori, with one-sided smooth boundaries and connected exteriors. The tube rim is not an obstacle boundary. Their entire boundary intersection consists of the two curves Phi(s,0,0) and Phi(s,p_mu). Both are exposed to the unbounded common exterior and both have orthogonal outward normals at every point. There are no coincident patches or parallel contacts. Thus these specific contact-angle/parallel-contact conditions from the old exposed-component theorem do not themselves exclude the family.

Nevertheless, for every nonzero mu in this interval,

f_D1_mu != f_D2

as complete complex far fields of the SAME actual prescribed plane. This follows from A at the first curve, whose cubic coefficients are mu and zero. No equality or inequality of the physical fields at the balanced value mu=0 is asserted. In particular that point is not claimed to be a root, near-root or candidate counterpair.

## C. Complete physical response and a legal correction-size bound

For any fixed admissible D, enclose its closure strictly inside a sphere S_L, put X=B_L\closure(D), and V={v in H1(X):v|boundary D=0}, with its standard H1 norm. Let A0:V->V* be the exact exterior Helmholtz form with the full outgoing DtN on S_L, and N=||A0^-1||. Let v0=U_D|X, V0=||v0||_H1. For a real smooth compactly supported h, vanishing near S_L and outside B_L, set t=||Dh||_infty. Let D_h=(I+h)D and v_h=U_D_h composed with (I+h) on X. Suppose t<=1/4 and N c0 t<=1/2, where c0=16(1+k^2) and c2=40(1+k^2).

The exact pulled form uses J_h=det(I+Dh), M_h=J_h(I+Dh)^-1(I+Dh)^-T, and the unchanged full outgoing DtN and unit-plane forcing. Its first derivative A1[h] has coefficients J1=div h and M1=(div h)I-Dh-Dh^T. With v1=-A0^-1 A1[h]v0,

||v_h-v0||_H1 <= 2N c0 V0 t,
||v_h-v0-v1||_H1 <= N(c2+2N c0^2)V0 t^2.

Let K:V->L2(S^2) be the bounded map from the outer trace to its full outgoing far field, and C_far=||K||. Then the same bounds multiplied by C_far hold for f_D_h-f_D and f_D_h-f_D-Kv1. For a differentiable path I+epsilon h, the actual Eulerian derivative is outgoing and has boundary trace -rho partial_nu U_D on EVERY old wall, rho=h dot nu. No target surface is inserted as a boundary condition.

In particular take D=D1_mu* from B with a fixed nonzero legal mu*, and F*=f_D1_mu*-f_D2, delta*=||F*||_L2>0. The family admits a smooth real ambient realization near mu*. Every exact equality with D2 reached by a deformation satisfying the displayed neighborhood bounds would require

||Dh||_infty >= delta*/(2N c0 V0 C_far).

For the actual one-parameter family, if h_mu=(mu-mu*)h1+O_C1((mu-mu*)^2), its full data difference has the genuine linear-response plus quadratic-remainder expansion implied above. No value of N, delta*, contraction factor, or attainability is inferred from a finite sample or from these estimates. This is a fixed-base complete-response bound, not a uniform inverse over moving geometries, and not a claim that a linear obstruction prohibits all nonlinear repair.

## Exact scope

A is the new closed-contact restriction; B is its finite analytic physical test, including the correction of a separate old angle obstruction. C supplies full physical feedback, remainder and correction-size accounting for that test. It does not establish a correction in the direction of the actual residual. Arbitrary same-data pairs are not reduced to A's contact geometry, and neither nesting nor an interpolating path is assumed. No original terminal alternative is claimed.


# COMPLETE FIRST PROOF INCLUDING C033 AND F040 — EXACT CARRYING TEXT

# Complete new proof core

This text proves S(A-C). Full exact carrying texts C033 and F040 are appended in P.md, with byte bindings. Their proofs, not their historical verdicts, are used. C033 supplies finite boundary order, actual equality only on the unbounded common exterior, smooth boundary jets, and the older exposed-contact comparison used for scope. F040 supplies the full exterior variational inverse and outer trace/far-field map for a fixed actual smooth obstacle. No historical author-only ATTACK is a premise.

## 1. Actual physical jets and the least transverse order

For an admissible obstacle its total field is smooth up to each smooth wall and is analytic in the true interior of its fluid region. C033 proves these facts by smooth Dirichlet elliptic regularity and the harmonic lift, and proves Rellich equality only on E. Thus if the far fields of D1,D2 agree, their actual fields agree on E and all their limiting derivatives agree at every point of the specified exposed contact circle. Smooth extensions through the individual walls may be used to record their jets; these extensions are NOT asserted to satisfy the PDE in the solids.

The two graph sheets in A are transverse along the circle. In a small defining-function box their actual common exterior is one connected quadrant times an interval. Since each point of the circle is in boundary(E), that quadrant meets E and hence belongs to E. The limiting jets can therefore be differentiated along the entire periodic circle. Each actual zero wall trace gives zero Taylor coefficients after substitution of its graph, even if only one side of that graph is approached from E: a smooth function vanishing on a one-sided open interval has all the corresponding endpoint jets zero.

Let P_j(s,X,Y) be the homogeneous degree-j transverse Taylor polynomial of this common complex jet. Every coefficient is smooth and periodic in s. There is a least n for which P_n is not identically zero as a function of s,X,Y. Otherwise every transverse coefficient would vanish identically around the circle; its tangential derivatives would also vanish, so the full jet would be flat at every point. This contradicts C033's complete finite-boundary-order proof applied to Re U_D1, which is nonzero on every open fluid set because its actual unit-plane asymptotics are nontrivial. Thus n is finite. No uniform order bound or constant pointwise vanishing order has been assumed.

All P_j for j<n vanish identically, including their s derivatives. The lowest normal-degree PDE term gives Delta_perp P_n=0, and the two zero wall traces give P_n(0,Y)=P_n(X,0)=0. A homogeneous harmonic polynomial in two variables of degree n is a complex linear combination of Re(X+iY)^n and Im(X+iY)^n. Zero on Y=0 removes the real-power term, and zero on X=0 forces n even. The constant and linear cases cannot satisfy both zero axes nontrivially. Consequently n is even, n>=2, and

P_n=A(s)H_n, H_n=Im(X+iY)^n,

for a smooth periodic complex A not identically zero. The operations Re and Im in the definition of these polynomials refer to their real polynomial coefficients, not to the possibly complex scalar A.

## 2. The exact cylindrical operator in the rotating tube

Set theta=s/R, tau=1/R, c=cos theta, q=sin theta, xi=cX-qY, eta=qX+cY. In ordinary circle coordinates the Euclidean metric is dxi^2+deta^2+(1+xi/R)^2 ds^2. Rotating the normal coordinates as above gives

dxi^2+deta^2=(dX-tau Y ds)^2+(dY+tau X ds)^2.

The derivative in s at fixed xi,eta is partial_s-tau J, where J=-Y partial_X+X partial_Y. Also partial_xi=D_theta=c partial_X-q partial_Y. The exact Euclidean Laplacian is therefore

Delta=Delta_perp+D_theta/(R+xi)+(1+xi/R)^-2(partial_s-tau J)^2.                 (2.1)

This identity follows as well directly from the ordinary cylindrical Laplacian with radius R+xi. In particular (partial_s-tau J)xi=0, so no omitted derivative of the coefficient is hidden in the last term. The coordinates are nonsingular on a sufficiently small whole tube, with R+xi>0. For the finite geometry in B we use |(X,Y)|<3b<R.

Write zeta=X+iY and H_n=Im zeta^n. Then JH_n=n Re zeta^n, J Re zeta^n=-nH_n. The terms of degree n-1 in (Delta+k^2)U=0 give

Delta_perp P_(n+1)=-(A/R)D_theta H_n.                                        (2.2)

Set

Q_c=n/(2b)(Re zeta^(n+1)-Im zeta^(n+1)),
Q_n=Q_c-xi H_n/(2R).

Since Delta_perp(xi H_n)=2D_theta H_n, A Q_n satisfies (2.2). The degree n+1 boundary expansions give

P_(n+1)(X,0)=A n X^(n+1)/(2b),
P_(n+1)(0,Y)=-A n epsilon_n Y^(n+1)/(2b), epsilon_n=(-1)^(n/2).

They follow by inserting Y=-X^2/(2b)+O(X^3), respectively X=-Y^2/(2b)+O(Y^3), into P_n+P_(n+1). The displayed Q_n has these values because xi H_n vanishes on both axes. The difference between P_(n+1) and A Q_n is harmonic homogeneous of the odd degree n+1 and vanishes on both axes; such a polynomial is zero. Hence

P_(n+1)=A Q_n.                                                              (2.3)

## 3. The next equation and the exact resonant boundary projection

The degree n terms of the full operator (2.1), including k^2, are

Delta_perp P_(n+2)
 = A F_n-A''H_n+2tau n A' Re zeta^n+(tau^2 n^2-k^2)A H_n,                    (3.1)
F_n=-D_theta Q_c/R+H_n/(2R^2)+3xi D_theta H_n/(2R^2).                         (3.2)

To verify every term, expand (R+xi)^-1=R^-1-xi R^-2+O(r^2), apply its derivative part to P_n and P_(n+1), and use (2.3). This yields -D_theta Q_c/R+H_n/(2R^2)+3xi D_theta H_n/(2R^2). The last term of (2.1) at degree n has coefficient 1 and equals (partial_s-tau J)^2(AH_n)=A''H_n-2tau n A'Re zeta^n-tau^2 n^2 A H_n. All its further coefficient terms and all its actions on higher P_j have greater normal degree. This proves (3.1) without discarding a physical term or a tangential derivative.

On the unit quarter-circle write X=cos phi,Y=sin phi, 0<=phi<=pi/2, and p(phi)=P_(n+2)(s,cos phi,sin phi). The cubic wall terms now enter. Taylor substitution at degree n+2 gives

p(0)=A[-n(n+1)/(4b^2)-n cos theta/(4bR)-n mu2(s)],                            (3.3)
p(pi/2)=A epsilon_n[n(n+1)/(4b^2)-n sin theta/(4bR)+n mu1(s)].                 (3.4)

For completeness at Y=0,
partial_Y Q_n=-[n(n+1)/(2b)+n cos theta/(2R)]X^n,
partial_Y H_n=nX^(n-1), partial_Y^2 H_n=0.
At X=0,
partial_X Q_n=epsilon_n[n(n+1)/(2b)-n sin theta/(2R)]Y^n,
partial_X H_n=-n epsilon_nY^(n-1), partial_X^2 H_n=0.
These four substitutions prove (3.3)-(3.4). In particular the squared quadratic-displacement terms vanish exactly. Quartic and higher wall coefficients first affect the next degree and have not been assumed zero.

Let m=n+2 and psi(phi)=sin(m phi). For a homogeneous degree-m polynomial, Delta_perp restricted to r=1 is p''+m^2 p. Twice integrating by parts, with psi zero at both endpoints, gives

integral_0^(pi/2) psi(p''+m^2p)dphi
 =m p(0)-m(-1)^(m/2)p(pi/2)
 =A n(n+2)[mu1-mu2-(cos theta+sin theta)/(4bR)].                              (3.5)

The elementary trigonometric integrals are

integral psi sin(n phi)dphi=0,
integral psi cos(n phi)dphi=(n+2)/(2(n+1)).                                   (3.6)

The first is orthogonality of distinct even sine modes on [0,pi/2]. For the second use twice the product equals sin((2n+2)phi)+sin(2phi); their integrals are 1/(n+1) and 1. Thus projection removes the A'' term, the k^2 term and the tau^2 term in (3.1), but RETAINS the A' term with its sign and coefficient.

With I_n(s)=integral_0^(pi/2) psi(phi)F_n(s,cos phi,sin phi)dphi, (3.1)-(3.6) imply the exact first-order equation

tau n(n+2)/(n+1) A'
 = A{n(n+2)[mu1-mu2-(cos theta+sin theta)/(4bR)]-I_n(s)}.                     (3.7)

All coefficients are real and smooth periodic functions. Therefore A, initially only known not to vanish identically, is nowhere zero: the elementary solution formula for A'=c(s)A shows that a single zero would force A identically zero. This also resolves possible apparent changes of leading order along the curve; constancy of that order is a consequence of the equation, not an assumption.

## 4. The period calculation proves A

The mean of I_n over a whole s-period is zero. Indeed the average of D_theta Q_c is zero because Q_c is independent of s. The term proportional to H_n projects to zero by (3.6). Finally

average_s[xi D_theta H_n]
 = (1/2)(X partial_X+Y partial_Y)H_n=(n/2)H_n,

whose projection is again zero. The sine and cosine in (3.7) also have zero mean. Since A is a nonzero periodic solution of the real scalar equation (3.7), its multiplier after one period is 1 and hence

0=integral_0^(2pi R) A'/A ds
 =(n+1)/tau integral_0^(2pi R)(mu1-mu2)ds.                                   (4.1)

Equivalently solve (3.7) explicitly and note that its exponent is real; a nonzero multiple of 2pi i cannot rescue a nonzero real integral. This proves A. For constant mu1=mu and mu2=0 the multiplier is exp(2pi(n+1)mu R^2), unequal to 1 for mu!=0.

The proof used finitely many Taylor coefficients once n was chosen. No Taylor convergence, field inside a solid, or continuation from an inaccessible component has been used. The first and second graph jets ensure orthogonal contact all along this particular band, so the conclusion is not merely the older rational/constant-angle condition.

## 5. Analytic construction and its admissibility

We prove B using dimensionless parameters delta=b/R and m=mu b^2. Write x=X/b,y=Y/b. The scalar equation for T=t_mu/b is

T[(1+mT^2)^2+1]=2.                                                         (5.1)

At m=0 it has the simple root T=1, with derivative 2 in T. The ordinary one-variable implicit-function proof (solve monotonically in T near 1; differentiate the nonzero derivative) gives a real-analytic root T(m) near 1. Moreover for |m| sufficiently small the left side is strictly increasing on 0<=T<=5, because its derivative is 2+6mT^2+5m^2T^4, positive there after decreasing the parameter interval. Hence there is exactly one positive root in this range. This monotonicity will exclude extra intersections inside the tube.

The chart Phi is injective for |(X,Y)|<3b<R: cylindrical radius is positive, determines theta modulo 2pi, and then the normal rotation is invertible. All its coefficients and inverse coefficients are analytic. With p_mu as in S, its two scaled coordinates approach (-1,-1), r_mu/b approaches sqrt 2, a_mu(s)>0, and the denominator defining beta_mu is bounded below by a positive multiple of b^2. The coefficient beta_mu is a real-analytic periodic function. In scaled coordinates it tends to zero with all derivatives as (delta,m)->(0,0). Here delta=0 is only a coefficient limit used to obtain estimates; every actual obstacle has delta>0 and finite R.

Let H_mu=f1_mu-beta_mu w_mu f2. Uniformly on the compact scaled tube x^2+y^2<=9, H_mu/b^2 and its first derivatives converge to x^2+y^2+2x. The same is true for all fixed finite derivatives, although only C1 is needed for topology. In polar coordinates about (-1,0), the reference function is r_c^2-1. On, for example, 9/10<=r_c<=11/10 its radial derivative is at least 9/5. For sufficiently small delta and |m| the perturbed radial derivative remains positive, and the signs at those two radii remain negative and positive. Away from this annulus its sign remains the reference sign, by a uniform positive margin on the compact set. The implicit radial root is thus a single positive smooth periodic radial graph r_c=r_c(s,angle), and is analytic in its local charts. The negative set is its full disk interior, with no other components. It stays inside |(X,Y)|<3b, where H_mu is positive at the tube rim. This proves that D1_mu is a bounded analytic solid torus with one-sided smooth boundary. D2 has exactly the circle disk centered at (0,-b) of radius b and is also such a torus.

Each exterior is connected. In any fixed s-fiber a point outside the closed disk can be joined within that fiber's disk complement to the outer tube circle: for D1_mu use the radial-graph coordinates about (-b,0), and for D2 use its circle-center radial coordinates. These paths can be kept in the tube until they enter its obstacle-free outer collar. The complement of the standard closed circular tube xi^2+eta^2<=9b^2 is connected: in the ordinary meridian half-plane (cylindrical radius>=0,z) it is the complement of the disk centered at (R,0) with radius 3b<R, which has paths to large |z| or large radius; rotations give the required three-dimensional paths. Equivalently the explicit cylindrical condition (rho-R)^2+z^2>9b^2 is a connected open exterior. Combining with the outer collar proves connectedness of each full actual exterior. This is a finite-geometry statement, not a limiting argument about scattering fields.

## 6. All intersections, exact orthogonalization, and exposure

On f2=0, H_mu=f1_mu exactly, independent of the nonzero correction. The equation f2=0 gives Y=-(X^2+Y^2)/(2b)<=0. At a nonzero common solution set t=-Y>0. Subtracting f2 from f1_mu gives X=Y+mu Y^3=-t-mu t^3. Substitution gives (5.1) in dimensional form. Inside |(X,Y)|<3b, t<=9b/2, so the monotonicity established above yields exactly t=t_mu. Besides this point there is the origin. Hence the only boundary intersections are the two stated closed curves.

For a defining function f(s,X,Y), its physical gradient has orthonormal components

(f_X, f_Y, [f_s-tau Jf]/a), a=1+xi/R,

in the moving frame (n1,n2,e_s). In particular at p_mu, for the s-independent f_j, its tangential component is -tau j_j/a_mu. Therefore beta_mu is EXACTLY (grad_x f1_mu dot grad_x f2)/|grad_x f2|^2 at that point. Since f2=0 and w_mu=1 there,

grad_x H_mu=grad_x f1_mu-beta_mu grad_x f2.

It is perpendicular to grad_x f2 and remains nonzero by the already proved smooth radial graph and by transversality near the reference circles. At the origin w_mu f2 has total normal degree at least five, so its first three jets vanish. The implicit graph for H_mu=0 has

X=-Y^2/(2b)+mu Y^3+O(Y^4),

while that for f2=0 is Y=-X^2/(2b)+O(X^4). Their gradients at the circle are 2b n1 and 2b n2, so their outward normals are perpendicular. There are no other intersections and therefore no hidden coincident patches or parallel contacts.

Exposure to the unbounded common exterior is checked, not inferred from individual exterior connectedness. At the origin, along X=Y=t>0 up to the outer tube, f2=2t^2+2bt>0 and f1_mu=2t^2+2bt-2b mu t^3. In scaled variables 0<t/b<=3/sqrt 2, these values remain uniformly positive after division by t/b for all sufficiently small |m|. The additional term -beta_mu w_mu f2 is a uniformly small multiple of f2 on the compact scaled tube. Thus H_mu and f2 are positive along this whole ray except at its initial contact, and it reaches the obstacle-free outer collar.

At p_mu take the ray (X,Y)=p_mu-lambda(1,1), lambda>=0, until it reaches |(X,Y)|=3b. At (delta,m)=(0,0), the directional derivatives of both defining functions along this ray are 2b+4lambda, positive, and their initial values are zero. In scaled variables the ray has uniformly bounded length; for sufficiently small parameters the corresponding derivatives of H_mu and f2 remain positive uniformly, say at least b. Hence the ray is in the common exterior after the initial point and also reaches the outer collar. Small open tubes around the noninitial portions of these rays provide fluid access; all these are finite fixed positive geometries. The outer collar and exterior are shared and connected, so both contact curves lie in boundary(E).

The two solids are distinct because their first normals at the origin differ and their interiors occupy different local sides. All of B's admissibility and angle assertions are now proved. Applying A at the first curve gives mu times 2pi R=0 as a necessary condition for equal physical data. Thus every nonzero legal mu is excluded. No physical conclusion at mu=0 follows. In particular the orthogonalization changes D1 globally enough to destroy the original uncorrected quarter-rotation relation; it is not used in this proof.

## 7. Complete actual response, matrix estimates and nonlinear remainder

We prove C. F040 gives the exact fixed-obstacle form and its inverse for any admissible D, including all its components. In the notation of S,

a0(v,w)=integral_X(grad v dot grad conjugate(w)-k^2 v conjugate(w))
         -<T_k gamma v,gamma w>.

The forcing is <partial_r p-T_k p,gamma w> on S_L. It is the actual unit-plane forcing. F040 proves invertibility using the full outgoing spherical DtN, positive imaginary flux, connected-exterior unique continuation and Fredholm alternative, not a finite partial-wave truncation or a small-body Neumann hypothesis.

Extend h smoothly by zero to R^3. The bound ||Dh||<=1/4 makes I+h globally injective and bi-Lipschitz: |(I+h)x-(I+h)y|>=(1-t)|x-y|. Properness and the contraction equation x=y-h(x) give surjectivity. Smooth local inversion gives a global smooth diffeomorphism, identity outside the prescribed support. It preserves the one-sided walls, number of components, connected exterior and compactness. Pulling the EXACT physical variational equation back gives

a_h(v,w)=integral_X(M_h grad v dot grad conjugate(w)-k^2 J_h v conjugate(w))
         -<T_k gamma v,gamma w>.

There is no altered sphere operator or forcing because the map is identity near S_L. There is also no omitted inner-wall load: both pulled total fields belong to the same V with zero trace on the whole pulled old wall.

Here are explicit norm estimates, using the Euclidean matrix operator norm. Put H=Dh, B=(I+H)^-1, t=||H||_infty<=1/4. The determinant expansion in dimension three gives

|J-1|<=4t, |J-1-tr H|<=4t^2,
||B||<=4/3, ||B-I||<=4t/3, ||B-I+H||<=4t^2/3.

The first determinant bound follows from the three linear singular-value bounds, or from |tr H|<=3t, the three principal second minors bounded in total by 3t^2, and |det H|<=t^3. The corresponding remainder is <=3t^2+t^3<=4t^2. Expanding BB^T then gives

||BB^T-I||<=4t,
||BB^T-I+H+H^T||<=5t^2.

For example the latter is bounded by 2(4/3)t^2+t^2+2(4/3)t^3+(16/9)t^4<5t^2. Consequently

||M-I||<=12t,
||M-I-[(tr H)I-H-H^T]||<=32t^2.

For the last estimate write M=J BB^T and bound its second-order remainder by 4t^2(16/9)+3t(4t)+5t^2<25t^2, so 32 is conservative. These pointwise estimates and Cauchy-Schwarz in the standard H1 norm imply

||A_h-A0||_(V->V*)<=c0 t,
||A_h-A0-A1[h]||_(V->V*)<=c2 t^2,

with the c0,c2 in S. A Neumann series for A0^-1(A_h-A0) now gives ||A_h^-1||<=2N, specifically in this fixed-base neighborhood. This is not a claim of a uniform bound over arbitrary moving obstacles.

Let DeltaA=A_h-A0 and R_A=DeltaA-A1[h]. From A_h v_h=A0 v0 we have
v_h-v0=-A_h^-1 DeltaA v0,
so ||v_h-v0||<=2N c0 V0 t. For v1=-A0^-1 A1[h]v0, the exact resolvent identity gives

v_h-v0-v1=-A0^-1 R_A v0-A0^-1 DeltaA(v_h-v0).

Its norm is <=N(c2+2N c0^2)V0 t^2. This establishes the two complete-field estimates with all feedback retained.

The bounded trace V->H^(1/2)(S_L), followed by the full outgoing trace-to-far-field series in F040, gives K and C_far. Since h is identity in that collar and the incident plane is unchanged, the difference of physical far fields is exactly K(v_h-v0). This proves the far-field estimates.

For the path I+epsilon h, the material derivative is v1. On each true fluid compact set the Eulerian derivative is w=v1-h dot grad U_D. Differentiating the constant-coefficient physical PDE there shows (Delta+k^2)w=0. Outside the compact support it equals v1 and is outgoing. Since v1 has zero pulled old trace and U_D has zero tangential derivative on every old wall, its whole boundary trace is w=-rho partial_nu U_D, rho=h dot nu. Thus this is the genuine outgoing response on the actual exterior, including every old component and its induced interaction. The material calculation has not prescribed an arbitrary complex wall forcing.

## 8. Application of the response bound and its precise stopping line

The analytic radial graph construction of D1_mu is smooth in mu on any closed legal parameter interval. Around a fixed mu* it has a smooth normal-graph representation over the whole old wall. Extend that scalar graph in a fixed tubular neighborhood using a real smooth cutoff, identity outside, to obtain ambient maps I+h_mu with h_mu=(mu-mu*)h1+O_C1((mu-mu*)^2). These cutoffs belong to the coordinate realization of a map, not to the actual analytic wall definition. They do not create extra wall pieces or discard any source. By decreasing the parameter neighborhood we meet the explicit operator bounds and preserve all old finite geometric properties.

For a nonzero legal mu*, B gives delta*=||f_D1_mu*-f_D2||>0. If a deformation within the operator neighborhood reached equal complete data with D2, its far-field change would have norm exactly delta*. Section 7 bounds that change by 2N c0 V0 C_far ||Dh||. This proves the correction-size lower bound in C. The same section and the normal-graph expansion give the actual one-parameter linear response plus quadratic remainder, including the quadratic contribution from h_mu itself. These estimates are fixed-base and use actual, generally unknown inverse and field norms; no numerical values or complete-residual contraction are asserted.

For every nonzero parameter B already gives a nonlinear exclusion independent of a tangent approximation. The only parameter not decided by that exclusion is the balanced value zero. Neither the response bounds, analytic dependence, zero mean in A, nor the finite admissibility of that point proves its full complex fields equal or unequal. No path from an isolated hypothetical pair is assumed. A fortiori these results do not give full original-class uniqueness.

## 9. Antecedents and countertests included in the scope assessment

The original uncorrected pair f1_mu,f2 (with or without a cutoff near the first curve) has, at mu=0 and in its cutoff version for small mu, a second exposed curve with normal cosine -R^-2 b^2/[a(s)^2+R^-2 b^2], a(s)=1+[-b cos(s/R)+b sin(s/R)]/R. This varies with s, so old C033 already excludes it. The corrected analytic family in B was derived to remove that exact failure; its complete intersection/angle proof is in section 6. No claim of a new exclusion for the old uncorrected pair is made.

The zero-mean condition in A is necessary, not sufficient: (3.7) then admits a periodic leading coefficient, but no higher jet compatibility, convergent common field or original outgoing realization follows. Open contact arcs need not satisfy a period condition. A restriction to this circular contact chart is genuine; no arbitrary original competitor has been reduced to it.

Targeted primary context: Cao, Diao, Liu and Zou, arXiv:1909.10174, definitions 1.1-1.2 and Theorem 2.7 with its proof concern nodal/generalized singular PLANES of a Helmholtz eigenfunction in a full open neighborhood and rational-angle vanishing-order arguments. They do not supply the curved closed-contact transport proved here, or continuation through a smooth obstacle. Kirsch, Inverse Problems 9 (1993), 81-96, DOI 10.1088/0266-5611/9/1/005, Theorem 2.1 and its complete proof give the actual domain derivative with boundary -rho partial_nu U under that paper's connected C2 obstacle assumptions. The shape formula and the stronger explicit fixed-base quadratic bound needed here were proved directly in section 7 for the present full-component setting. These papers are contextual comparisons, not unchecked carrying inverse theorems. Their actual primary files and extracted proof text were read and are preserved. No worldwide novelty claim is made.

## Main scoped theorem

Sections 1-4 prove S(A), sections 5-6 prove S(B), and sections 7-8 prove S(C), under exactly the physical and geometric hypotheses of S. The complete original uniqueness-or-counterpair alternative remains UNRESOLVED.


# COMPLETE CARRYING DEPENDENCY C033

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# COMPLETE CARRYING DEPENDENCY F040

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.


