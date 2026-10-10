# Complete proof assembly and dependency boundary

The full mathematical modules in this packet are P2_COMPLETE_WALL.md, P3_UNIFORM_ASYMPTOTIC.md, P4_HANKEL_AND_OUTGOING.md. Their original author-status text is provenance only, never a correctness premise. No previous independent report or verifier verdict is a dependency. This assembly supplies the exact application and qualifications needed to read those modules as one proof.

## 1. Complete physical normalization and sphere source

Rotate and scale by y=k O^T x, Oe3=d. In y the incident field is exp(iy3), frequency1, and physical FF4 equals dimensionless FF4/k. A_l= k F_l/(4pi) denotes a Legendre coefficient, not an orthonormal coefficient. The actual sphere solution on its whole exterior is

 U_0(r,mu)=sum_{l>=0}(2l+1)i^l [j_l(r)-j_l(a)h_l(r)/h_l(a)]P_l(mu).

Only the scattered term is outgoing. The Wronskian gives Q_l=-(2l+1)i^(l+1)/(a²h_l(a))=(2l+1)(-1)^l exp(-ia)/(a scriptH_l(a)). All degrees are retained. At a=n*pi,b=a+pi,

 H0(0)=0, H1(0)=3pi/[(a+i)(b+i)].

These are exact ACTUAL original-plane coefficients. Define G(z)=(H0(z),a[H1(z)+3H0(z)]) in C²=R4.

## 2. The actual high-band real derivative

P2 sections2-4 and P3 reconstruct the exact Gaunt-selected derivative of the full PDE and its uniform Hankel asymptotics. There is no finite incident cutoff. The four signed real columns of J_a=DG(0) tend to

 (exp(-i lambda_i),3(2i+lambda_i)exp(-i lambda_i)), i=0,1,2,3.

The finite-product inequalities and all signed neighbor moments, including the small-degree endpoint, are explicit in P3. Rounding changes lambda by O(a^-1/2), so the true matrix tends to this fixed invertible REAL map. After subtracting6i times the first complex row and dividing the second by3, the columns are (e^-iλ,λe^-iλ). Explicitly, for output (u,v), put w=v-6iu. The inverse coordinates are z2=-Re(w)/(3pi), z0=Re(u)+z2, z1=Im(w)/(3pi)-(3/2)Im(u), z3=Im(w)/(3pi)-(1/2)Im(u). They give ||J_infinity^-1||<=4 from output |u|+|v| to real l1. One bound on the u part is sqrt((1+4/pi)^2+(2+4/pi)^2)<4, while the v part has norm<=2sqrt(2)/(3pi)<1. For sufficiently large a, a finite Neumann estimate gives ||J_a^-1||<=8. The threshold uses only the explicit exponential-polynomial moments in P3 and the displayed rounding bound.

For the ACTUAL residual, z_N=-J_a^-1 G(0) satisfies a z_N ->(1,0,1,0), hence ||z_N||_1<=3/a after enlarging the fixed lower threshold. This conclusion uses the source vector, not a generic matrix conditioning argument.

## 3. Complete Taylor fields and the exact cancellation

P2 defines W0=U0 and the complete outgoing W_m for m1 through4 by

 W_m(a)=-sum_{q=1}^m f_z^q/q! partial_r^q W_{m-q}(a).

Every W_m has its full infinite outgoing multipole sequence. Only when estimating a FIXED low output do Gaunt triangles restrict its reverse paths to indices<=1+mJ. Positive Gaunt coefficients and detailed balance imply that multiplication by P_j has norm<=1 on sup_l |v_l|/(2l+1); the complete Q has norm<=1/a. Exact radial diagonal bounds on these reverse paths therefore pay cubic and quartic low Taylor coefficients without a finite PDE solve.

The quadratic boundary coefficient is

 W2(a)=f T_a(fQ)+f²Q/a=i f²Q+f(T_a-i+1/a)(fQ).

The second term has low coefficients O(Z²/a²) because the exact remaining DtN multiplier is O(1/a) on the relevant band. The leading first term is -i times the first physical derivative with height f². The exact neighboring-Hankel cancellation in P2 section2 bounds D(A1+3A0)[P_j] by C_B/a across degree<=2J. Thus the SCALED quadratic term is O(Z²), not O(aZ²). This is the essential source-correlated gain. The imaginary outgoing part of the DtN is retained.

Use P2's explicit constants Lambda=36, E=exp Lambda, R_m=2^(m-1)48^m and C2 defined there. No separate rough exp(1000) numerical ceiling is used.

## 4. Whole-wall remainder and legal comparison domain

P2 sections5-6 prove the complete weighted sequence estimate, multiplication operator bound, radial derivative bounds and explicit extension to |r-a|<=1/8 BEFORE any signed-wall evaluation. The plane's full weighted coefficients are controlled by Parseval plus the factorial tail, with P_s and the rationally summable S_s specified there. The fields are independently defined mathematical outgoing comparison series, with any center singularity inside the material. They do not assert physical continuation of an unknown field through a solid.

For clarity about variable-radius evaluation, for each omega the radial fundamental theorem bounds F(a+t f(omega),omega) by its value at a and the integral of |partial_r F| over the fixed collar. Minkowski then bounds its angular L2 norm. Apply the same argument to a^-1 grad_S F, and keep the chain term t partial_r F grad_S f/a. The latter is bounded by16Z times the evaluated radial derivative. Thus fixed-radius estimates are NOT silently substituted for graph-trace estimates.

The integral Taylor remainder after the fourth degree, including all radial/tangential derivatives and the actual surface metric, obeys

 ||E_f||L2(Gamma_f)+||grad_Gamma E_f||L2(Gamma_f)<=3a C_* Z^5.

C_* is the explicit finite recursion and convergent source-sum constant of P2. All modes and both meridian poles are included; the chart is a smooth sphere graph with polynomial height.

The approximate V=U0+W1+...+W4 solves Helmholtz on the ENTIRE true exterior of D_z and has the original plane plus an outgoing part. Its exact correction is the CURRENT own-exterior Dirichlet response e=P_{D_z}[-E_f]. The real star-shaped multiplier identity, proved in P4 section1 and used quantitatively in P2, bounds its whole normal trace. Green's formula keeps both Dirichlet and Neumann terms and yields

 ||F_e||L2(S²)<=600pi a² C_* Z^5,
 |G_e|<=1000 C_* a³ Z^5.

Consequently V+e is the actual original-plane field by whole-wall boundary closure and outgoing uniqueness. This step pays the unretained modes, not merely finite Taylor coefficients.

## 5. Continuity and finite-dimensional existence

For fixed a and its fixed degrees, the actual forward map G is continuous on |z|1<=4/a. One direct ordinary-forward argument uses a smooth real radial cutoff diffeomorphism Psi_z(r omega)=(r+chi(r-a)f_z(omega))omega, equal to identity near0 and near a fixed enclosing sphere. Choose chi=1 near0 in its argument and supported in |r-a|<pi/4. For sufficiently large a, 1+chi' f_z>=1/2. Pull back each whole exterior truncated at the enclosing sphere. The coefficients are exactly J_z det(DPsi_z) and C_z=det(DPsi_z)DPsi_z^-1 DPsi_z^-T; the full outgoing outer DtN and its nonzero plane load stay fixed.

The uniformly elliptic pulled forms are Gårding/Fredholm on the zero-inner-trace H1 space. The complete spherical outgoing DtN has diagonal h_l'(R)/h_l(R) for every l,m; its principal negative part supplies the usual boundary coercivity and the remaining lower-order terms are compact. Injectivity follows by the imaginary Green identity, the all-mode outgoing expansion and connected-exterior continuation, hence the Fredholm operator is invertible. Operator-norm continuity in z and the local inverse identity imply continuous fields and continuous farfield. This is ordinary physical forward continuity only; its constants are NOT used as an uncomputed real matching inverse or nonlinear radius. The actual quantitative radius comes from sections2-4.

Combining those sections gives for Z<=4/a<=1/8

 |G(z)-G(0)-J_a z| <= C2 Z²+7aR3 Z³+7aR4 Z4+1000C_* a³Z5.

All constants are fixed independently of sufficiently large a. On the closed REAL l1 ball |z-z_N|<=1/a, Z<=4/a. Define T(z)=z_N-J_a^-1[G(z)-G(0)-J_a z]. It is continuous and

 |T(z)-z_N| <=8[16C2+448R3+1792R4+1024000C_*]/a²

for a>=1. Choose one integer n so that a=n*pi exceeds this finite constant,32, all asymptotic/inverse thresholds, and all geometric thresholds below. Then T maps the ball into itself. Brouwer's finite-dimensional fixed-point theorem gives z_*=T(z_*), hence G(z_*)=0 and H0=H1=0. All remaining m!=0 coefficients of degree0/1 vanish by the rotational invariance of each actual material and plane and uniqueness of the complete forward problem. Thus Pi_1 equality is exact in the full nonaxisymmetric output convention.

## 6. Fixed geometry protection and scope

Fix this n and its four degrees ONCE. Radius is positive and support lies inside b. The gap is at least pi-4/a>=pi/2. The closed parameter ball maps continuously into C-infinity sphere graphs, hence is compact in that topology. Every derivative has a finite explicit bound from these FOUR fixed Legendre polynomials; no N-dependent limit is used.

For detailed uniform lawfulness, the cutoff Psi_z above has a uniformly positive radial derivative and positive radial factor, is identity near0/outside, and is a smooth ambient diffeomorphism. Its derivatives/inverse derivatives of every fixed order have finite common bounds because its coefficients range over a compact finite ball and its Jacobian stays positive. Both materials are balls up to diffeomorphism and have connected complete walls and exteriors.

A direct reach bound can also be taken from P2 section1's global normal-chord estimate. Its G1 and G2 bounds are finite for this fixed a. To avoid any hidden pole estimate, the Legendre ODE gives partial_theta²P_j=mu P_j'-j(j+1)P_j and the other Hessian eigenvalue=-mu P_j'. With |P_j'|<=j(j+1)/2, these are bounded by1.5j(j+1) everywhere, including smooth pole limits. Thus one can use G2<=1.5J(J+1)Z and G1<=J(J+1)Z/2 in the displayed reach inequality. No curvature-only shortcut is needed.

The fixed ball centered at (a+pi/2)e3, radius pi/8, lies outside every inner material and inside the outer with strict radial margins when4/a<=pi/4. Restoring x=Oy/k gives the claimed witness and geometric costs. The outer sphere itself has reach b/k. Original k,d and source coefficient are unchanged.

This proves only the stated finite degree-one feasibility in K_four(a). The infinitely many higher outputs of both actual fields remain. No next-output zero, small full residual or full original-plane equality follows. Standard exterior uniqueness, Green identities, Legendre/Bessel identities and Brouwer are used in their stated physical/finite-dimensional settings. No C095 real inverse, previous acceptance, auxiliary source or free complex density is imported.


## 7. Explicit Gaunt identity used in the infinite coefficient estimates

For g=(i+j+l)/2 integral and triangle/parity admissible, C_ij^l=(2l+1)*(2g-2i)!*(2g-2j)!*(2g-2l)!/(2g+1)! * [g!/((g-i)!(g-j)!(g-l)!)]^2; otherwise it is zero. This follows by the finite Rodrigues integration formula for the triple Legendre integral. It is nonnegative, sums to1 by evaluation at1, and obeys C_ij^l/(2l+1)=C_il^j/(2j+1) by symmetry of that integral. Therefore the weighted infinite-sequence and positive-matrix estimates used in P2 hold for the COMPLETE actual source.
