# A005 — current actual-source nonlinear route, not yet frozen as complete

This note responds to the latest lead reassignment: A003 is PRIMARY again. A004's explicit antipodal N=1 standard application is saved, but no review or novelty claim is sought for it.

## 1. Fixed four-mode source choice

Let a=n pi, b=a+pi, lambda targets (0,pi/2,pi,3pi/2). For i=1,2,3 choose j_i(a) to be the nearest nonnegative integer to the positive solution of j(j+1)=2a lambda_i; j_0=0. Define real dimensionless inner-wall motion

    f_z=sum_(i=0)^3 (-1)^(j_i+1) z_i P_(j_i),

and keep the outer sphere fixed at b. This is the same actual J037 graph class. Let A=kF/(4pi), H=A_inner-A_outer, G=(H0,a(H1+3H0)).

The true Jacobian tends, in these signed columns, to

    (exp(-i lambda_i),3(2i+lambda_i)exp(-i lambda_i)) in C^2.

Subtracting 6i times its first complex row from its second leaves (exp(-i lambda_i),3lambda_i exp(-i lambda_i)). The limiting Newton vector for the ACTUAL G(0)=(0,3pi/a+O(a^-2)) is

    z_Newton=(1,0,1,0)/a+O(a^-3/2).

Thus the main leading displacement is -1/a+(-1)^(j_2+1)P_(j_2)/a. It is O(1/a), in contrast with the previous fixed-degree trials. No arbitrary forcing direction is being substituted.

## 2. Proposed paid remainder argument

The aim is to prove, on |z|_1<=C0/a,

    |G(z)-G(0)-DG(0)z| <= C1 |z|_1^2+C2 a^3 |z|_1^5,

with all constants uniform for large a and obtained from explicit source/radial estimates. A fourth-order OUTGOING FIELD Taylor construction is sufficient; it avoids assuming a uniform shape inverse radius.

Let U0 be the complete sphere response and q=partial_r U0(a), with all Legendre coefficients

    q_l=(2l+1)(-1)^l exp(-ia)/(a H_l(a)).

Set W0=U0. For m=1,...,4 define the full outgoing W_m by its sphere trace

    g_m= -sum_(s=1)^m f^s/s! [partial_r^s W_(m-s)](a).

Each W_m retains ALL degrees; its exact outgoing solution is the full series sum_l (g_m)_l h_l(r)/h_l(a) P_l. The finite low-output coefficient of each Taylor order uses only q_l with l<=m max(j_i)+1, by Gaunt triangles. That observation is used only for low-output bounds, not to replace the full W_m.

The proposed two estimates are:

* for each fixed m<=4, the degree0/1 output of W_m obeys |A0(W_m)|+a|A1(W_m)+3A0(W_m)|<=C_m |z|_1^m;
* the complete own-graph trace E_f=(U0+W1+...+W4)(a+f(omega),omega) obeys ||E_f||_(H^1 scaled by 1/a)<=C_wall |z|_1^5.

These must be established from exact source bounds, not from a low-output truncation. The full-field route uses the positive identity

    |H_l(a)|^2=sum_(s=0)^l [(l+s)!/(l-s)!] [(2s)!/(s!)^2] /(2a)^(2s).

It gives |H_l|>=1 and |H_l|>=(2l-1)!!/a^l. Consequently q is bounded uniformly in every fixed angular Sobolev norm scaled by 1/a, including a fixed exponential weight exp(eta l/a). The tail is retained and bounded using the factorial term for l>=6a. Multiplication by a Legendre mode has exact finite bandwidth; positive Gaunt coefficients and |P_j|<=1 give uniform weighted Sobolev bounds for multiplication when j<=C sqrt(a). Radial derivatives are diagonal and satisfy |h_l^(s)(a)/h_l(a)|<=C_s(1+l/a)^s. These facts are being assembled into the two estimates above.

## 3. Actual exterior error estimate, directly available

For a real radial graph with a/2<=r<=2a and x.n>=a/2, let w be the actual outgoing solution with complete Dirichlet trace g on that graph. In dimensionless k=1 variables, set M w=x.grad w+w-i|x|w and

    Q=2 Re(conjugate(Mw) grad w)-x(|grad w|^2-|w|^2).

Direct differentiation using (Delta+1)w=0 gives

    div Q=|partial_r w-iw|^2+|grad_tangential_to_spheres w|^2 >=0.

The outgoing expansion makes the flux of Q through spheres tend to zero at infinity. Therefore integral_Gamma Q.n<=0. Decomposing grad w=q n+grad_Gamma g and dropping the positive |g|^2 term yields

    ||q||_(L2 Gamma) <=12(||g||_(L2 Gamma)+||grad_Gamma g||_(L2 Gamma))

for a>=1 and the displayed comparability constants. The full Green farfield representation then bounds each low output by C a^2 ||g||_(scaled H1), hence its G-output by C a^3 ||g||_(scaled H1). This estimate uses the entire physical boundary and no material-side continuation of an unknown field.

Applied to w=U_actual-(U0+W1+...+W4), with g=-E_f, this gives the second term in the desired remainder. The trial fields must first be proved to converge on the collar r>=a-O(1/a); this is legitimate explicit analytic continuation of KNOWN sphere series, not an assumption that an opponent's actual field exists in solid.

## 4. Current status and exact remaining proof work

The scaled-source multiplier estimates and the complete graph-trace Taylor remainder need a fully checked written proof with quantitative constants before claiming a finite root. If both hold, Brouwer on a ball of radius C0/a around the exact linear Newton vector supplies an exact N=1 root, and then ONE fixed sufficiently large n defines a compact four-parameter family with support b/k and radial gap at least pi/(2k). No n-to-infinity OUTPUT limit is used as a protected realization. Arbitrary N remains open.

This file is a route/current-calculation record, not a completed proof. The unresolved step is explicitly the uniform complete-source Taylor/remainder estimate just stated. It does not inherit any acceptance from A004 or a low-output rank calculation.
