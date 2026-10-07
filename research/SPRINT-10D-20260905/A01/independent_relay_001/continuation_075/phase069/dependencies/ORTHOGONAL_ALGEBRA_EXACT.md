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

