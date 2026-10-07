# Working derivation, preserved before verification

Status: AUTHOR_RESEARCH. Actual timestamp of this save is recorded by the adjacent progress update. No part inherits prior verification.

## Two purposes

C: finite actual tori D1_mu,D2, with actual coefficient-one unit-plane responses and full far-field difference F_mu. S: a restriction derived from any original same-data pair having the specified exposed closed contact band. The latter is a restricted geometric necessary condition, not a reduction of arbitrary pairs to that band.

## Closed-circle coordinates and all-order transport

Let R>0, 0<b<R/20, l=2pi R, theta=s/R, tau=1/R. Write

Phi(s,X,Y)=((R+xi)cos(theta),(R+xi)sin(theta),eta),
xi=cos(theta)X-sin(theta)Y, eta=sin(theta)X+cos(theta)Y.

On |(X,Y)|<4b this is a smooth tubular chart around the circle. The rotating normal vectors are n1=cos(theta)e_r+sin(theta)e_z and n2=-sin(theta)e_r+cos(theta)e_z. Their oriented cross product is -e_s; the transport parameter here is the positively increasing coordinate s, and <partial_s n1,n2>=tau. Do not silently identify this with the opposite t convention in the separate order-two calculation.

Suppose whole wall bands have jets X=-Y^2/(2b)+mu1(s)Y^3+O(Y^4) and Y=-X^2/(2b)+mu2(s)X^3+O(X^4). The remainders are jointly smooth and periodic; no analyticity is required. Suppose the circle is exposed to the unbounded common exterior of an actual same-unit-plane/same-data pair.

Let P_n be the first nonidentically zero homogeneous transverse Taylor coefficient of the common physical jet along the circle. Finite boundary order guarantees a finite n. The normal Laplacian and zero traces give n even, n>=2, and P_n=A(s)H_n, H_n=Im(X+iY)^n. Define J=-Y partial_X+X partial_Y, D_theta=cos(theta)partial_X-sin(theta)partial_Y. The exact Euclidean Laplacian is

Delta=Delta_perp+D_theta/(R+xi)+(1+xi/R)^(-2)(partial_s-tau J)^2.

At the next degree the uniquely determined odd-degree coefficient is
P_(n+1)=A Q_n,
Q_n=Q_c-xi H_n/(2R),
Q_c=n/(2b)[Re(X+iY)^(n+1)-Im(X+iY)^(n+1)].

At degree n the equation for P_(n+2) is
Delta_perp P_(n+2)=A F_n-A''H_n+2tau n A' Re(X+iY)^n+(tau^2 n^2-k^2)A H_n,
F_n=-D_theta Q_c/R+H_n/(2R^2)+3xi D_theta H_n/(2R^2).

Set psi(phi)=sin((n+2)phi), 0<=phi<=pi/2. Orthogonality removes the terms proportional to H_n, while integral psi cos(n phi)=(n+2)/(2(n+1)). If p(phi)=P_(n+2)(cos(phi),sin(phi)), boundary Taylor expansion gives, with eps_n=(-1)^(n/2),
p(0)/A=-n(n+1)/(4b^2)-n cos(theta)/(4bR)-n mu2,
p(pi/2)/A=eps_n[n(n+1)/(4b^2)-n sin(theta)/(4bR)+n mu1].

Projection yields
tau n(n+2)/(n+1) A'=A{n(n+2)[mu1-mu2-(cos(theta)+sin(theta))/(4bR)]-I_n(s)},
I_n=integral_0^(pi/2) psi F_n(cos(phi),sin(phi))dphi.

The mean of I_n is zero: the mean of D_theta Q_c is zero, the H_n term is orthogonal, and mean_s xi D_theta H_n=(n/2)H_n. Thus a nonzero periodic A requires integral_0^l(mu1-mu2)ds=0. This is a real first-order ODE; A either vanishes identically or nowhere, so isolated changes of leading order do not bypass the period constraint.

All equations are finite Taylor identities of actual smooth one-sided physical fields. No assertion is made that the formal Taylor series converges or that the field exists in either obstacle solid.

## Finite geometry and proposed repair

Choose a smooth radial cutoff chi equal to 1 near 0 and zero for r>=b/2. In the tube define
F1_mu=X^2+Y^2+2bX-2b mu chi Y^3,
F2=X^2+Y^2+2bY,
D1_mu=Phi({F1_mu<0}), D2=Phi({F2<0}).

For sufficiently small |mu|b^2 these are smooth solid tori, with connected exteriors and transverse exposed contact along the central circle. The outward quadrant path X=Y=t>0 reaches the obstacle-free region, so the required common exposure is checked directly. Their wall jets are mu1=mu, mu2=0. The proposed balance excludes equality for every sufficiently small nonzero mu, independently of k and incidence.

At mu=0, let Q rotate by -pi/2 around the original incident axis. Then D2=Q D1_0. Actual unit-plane covariance gives f_D2(hat x)=f_D1_0(Q^-1 hat x). Equality would imply equality with Q^2D1_0 as well. D1_0 and Q^2D1_0 have exposed opposite-normal tangency along the central circle, excluded by the complete old phase033 contact proof. This last application is reused, not new general rigidity.

The cubic deformation has true normal velocity rho=2b chi Y^3/|grad_x F1_0|. Its physical derivative is outgoing with whole boundary value -rho partial_nu U_D1_0; D2 is fixed. It is not a freely chosen layer or a target-wall boundary condition.

## Complete outgoing operator cost, prospective quantitative statement

For a fixed smooth actual D, enclose it in a sphere and pull a compactly supported ambient map I+h back to the fixed exterior. Set t=||Dh||_infty<=1/4. With J_h=det(I+Dh), M_h=J_h(I+Dh)^(-1)(I+Dh)^(-T), the exact form is integral(M_h grad v dot grad conjugate(w)-k^2 J_h v conjugate(w)) minus the unchanged exact outgoing DtN on the outer sphere. The actual unit-plane forcing is unchanged there.

Let N be the norm of the full base inverse, c0=16(1+k^2), c2=40(1+k^2), and V0 the H1 norm of the base total field. Matrix estimates give ||A_h-A0||<=c0 t and ||A_h-A0-A1[h]||<=c2 t^2. If Nc0 t<=1/2, the actual inverse has norm<=2N and
||v_h-v0||<=2Nc0 V0 t,
||v_h-v0+A0^-1 A1[h]v0||<=N(c2+2Nc0^2)V0 t^2.

The bounded full outer trace-to-far-field map gives the corresponding complete L2 far-field bounds. For h_mu=mu h1+O_C1(mu^2), this supplies actual linear correction, quadratic remainder and a legal neighborhood. With F0 nonzero, ||F_mu||>=||F0||-L|mu|; no numerical lower bound or inverse norm is invented. The contact transport obstruction controls the remainder of the specified small legal family without pretending these constants are uniform over arbitrary obstacles.

## Hostile limitations

Zero mean of mu1-mu2 only removes this period obstruction; it supplies no higher-jet solution or global outgoing match. Closed contact is essential to the multiplier argument. The result does not cover disjoint, nested or arbitrary transverse-contact competitors. The actual finite family has no counterpair; this does not exclude other real controls, or an isolated pair outside it. No first-order obstruction is promoted to general nonlinear impossibility.
