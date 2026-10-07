# Proof of C122-ARC-PHYSICAL-001

## Dependency boundary

The complete exact source C033_COMPLETE.md is included. We use only its smooth own-wall regularity, full spherical-mode Rellich/connected continuation, outgoing O(1/r) asymptotic, interior analyticity and its finite-boundary-order Lemma1. In exact terms that lemma says: a nonzero real Helmholtz solution on a connected one-sided neighborhood of a C-infinity graph, smooth up to and zero on that graph, has a nonzero derivative of finite order at every graph point; no uniform order is promised. Its full harmonic lift and signed weighted-frequency proof is present in that source, not replaced by an old verdict. The global component/angle conclusions of C033 are not needed to prove T1.

All new coordinate and compatibility calculations are proved below. GEOMETRY.md is part of this proof and proves T2's actual realization. No numerical certificate, finite-mode calculation, approximate field or inverse estimate is a premise.

## Lemma 1: local full-operator incompatibility

Let J be an open interval and let w be a real function smooth up to the edge of (1-delta,1)^2 x J. Suppose it is zero on a=1 and b=1 and satisfies
w_aa+w_bb+(a^-2+b^-2)w_phiphi
+[(a^-2+b^-2)/4+16K/(a^2+b^2)^3]w=0,                 (1)
where K>0. Then every full mixed derivative of w is zero at every point a=b=1, phi in J.

Put x=1-a,y=1-b, so the genuine quadrant has x,y>0. Write the smooth homogeneous TRANSVERSE Taylor coefficient functions P_j(phi,x,y). Zero faces give P_j(phi,x,0)=P_j(phi,0,y)=0. These are finite jet identities, not assumed convergent Taylor expansions. All differentiations of the PDE are on its true side followed by boundary limits.

The transverse order-zero differential operator in (1) has coefficients
T_0=2 partial_phi^2+1/2+2K,
T_1=(x+y)(2 partial_phi^2+1/2+6K),
T_2=(x^2+y^2)(3 partial_phi^2+3/4+9K)+24Kxy Id.       (2)
For example, a^-2+b^-2=2+2(x+y)+3(x^2+y^2)+O_3, and
16K/(a^2+b^2)^3=2K+6K(x+y)+9K(x^2+y^2)+24Kxy+O_3.
Thus all phi derivatives, including the terms in T_1, are retained.

If any coefficient function P_j is nonzero, choose a smaller connected interval J_0 with compact closure in J on which some coefficient is not identically zero. Choose the least degree n with this property. Every lower coefficient function and every phi derivative of it vanishes identically on J_0. The lowest PDE equation is Delta_perp P_n=0. A homogeneous harmonic polynomial vanishing on both coordinate axes must be
P_n=A(phi)H_n,  H_n=r^n sin(n theta),  n>=2 even,    (3)
where A is smooth and not identically zero. Here theta is the NORMAL-plane angle, not phi. The classification follows by the polar Laplacian and the two axis values.

The next degree is harmonic with odd degree and the same zero faces, so P_(n+1)=0. Since Delta_perp(r^2 H_n)=4(n+1)H_n, the FULL next term is
P_(n+2)=-[T_0 A]r^2 H_n/[4(n+1)]+B(phi)H_(n+2),    (4)
with B an unrestricted smooth coefficient. This keeps A'', the full next harmonic freedom and all its later derivatives.

The following equation is Delta_perp P_(n+3)=-T_1 P_n. It is NOT asserted to have zero right side. At the subsequent degree, however,
Delta_perp P_(n+4)
=-T_0 P_(n+2)-T_1 P_(n+1)-T_2 P_n
=-T_0 P_(n+2)-T_2 P_n.                             (5)
There is no P_(n+3) contribution because the gauged equation has no first NORMAL derivatives. The removed term is T_1 P_(n+1), for the established reason P_(n+1)=0.

At each fixed phi write P_(n+4)=r^(n+4)f(theta). Its two zero faces make f(0)=f(pi/2)=0. Project (5) against sin((n+4)theta) on the normal quadrant. The left side is zero because
int sin((n+4)theta)[f''+(n+4)^2f]dtheta
=[sin((n+4)theta)f'-(n+4)cos((n+4)theta)f]_0^(pi/2)=0.
Every T_0 P_(n+2) term has normal angular frequency n or n+2, although its coefficients include T_0^2 A and T_0 B with up to four phi derivatives. Those frequencies are orthogonal to n+4. The separated (x^2+y^2) part of T_2 P_n also has frequency n. The only remaining term gives
0=-24K A(phi) I_n,
I_n=int_0^(pi/2)sin((n+4)theta)cos(theta)sin(theta)sin(n theta)dtheta
   =-n(n+4)/[12(n+1)(n+3)] !=0.                    (6)
For the last equality, product-to-sum gives one quarter of the difference of int sin(2theta)cos(4theta)=-1/3 and int sin(2theta)cos((2n+4)theta)=-1/[(n+1)(n+3)], for even n.

Hence A is identically zero, a contradiction. All P_j are therefore identically zero on J. Differentiating their identically zero smooth coefficient functions shows that every mixed phi derivative also vanishes. This proves the lemma. No integration in phi, periodicity, angular endpoint condition, uniform vanishing order, finite angular support or convergence of an infinite Taylor series has been assumed.

## Lemma 2: exact physical transformation and nonflatness

Assume temporarily that f_1=f_2 under T1's actual hypotheses. The outgoing scattered difference has zero far field, so the full spherical harmonic expansion makes it zero outside a containing sphere. Interior continuation on the connected E gives U_1=U_2 there. It gives no equality on another common-fluid component.

On the actual product in T1 write u(X)=U_1(x_0+ell OX)=U_2(x_0+ell OX), and kappa=k ell. Then (Delta_X+kappa^2)u=0. Its incident field is exactly exp(ik d·x_0)exp(i kappa(O^T d)·X). Thus the physical original k,d,p and its coefficient have not been replaced.

Set R=|Z| and v(Z)=R^-1 u(Z/R^2). The three-dimensional Kelvin chain rule is
Delta_Z v=R^-5(Delta_X u)(Z/R^2),
hence (Delta_Z+kappa^2 R^-4)v=0. To check it directly, the inversion Jacobian is R^-2(I-2ZZ^T/R^2), the Laplacian of its component Z_i/R^2 is -2Z_i/R^4, and its first-derivative contribution cancels the product-gradient term from R^-1; Delta R^-1=0 away from zero. Everything occurs near a=b=1, so this calculation reaches neither a singular source center nor a solid.

For Z=(ab cos phi,ab sin phi,(a^2-b^2)/2) the metric is
ds^2=(a^2+b^2)(da^2+db^2)+a^2b^2 dphi^2.
Its Jacobian density is (a^2+b^2)ab, so
Delta_Z v=[v_aa+a^-1v_a+v_bb+b^-1v_b]/(a^2+b^2)
           +(ab)^-2 v_phiphi.
Since R=(a^2+b^2)/2, multiplication by a^2+b^2 and the positive gauge W=sqrt(ab)v give precisely
W_aa+W_bb+(a^-2+b^-2)W_phiphi
+[(a^-2+b^-2)/4+16kappa^2/(a^2+b^2)^3]W=0.           (7)
Both genuine own-wall traces are zero for the same common field. This is the complete three-dimensional equation, not a meridional truncation.

Here is the smooth-jet interface. U_1 is smooth up to its own C-infinity wall. A local smooth extension across that wall represents its own-side jets, without satisfying any PDE in the solid. On a smaller arc it supplies smooth coefficient functions of phi for the true-side derivatives of W. Equality on the genuine common quadrant makes U_2's zero-face jets the same common jets. We use only actual fluid values and their limits, never values of an unknown homogeneous field in the opponent's solid.

Re U_1 is nonzero on every own-fluid open subset. Otherwise interior continuation on connected G_1 would make it identically zero, whereas Re U_1((2pi N/k)d)=1+O(1/N) at infinity. C033's exact finite-boundary-order lemma therefore gives a nonzero finite full jet of Re U_1 at every own-wall edge point. Smooth coordinate diffeomorphisms and multiplication by nonzero positive gauges preserve finite nonzero order. Consequently w=Re W has a finite nonzero full jet there.

## Theorem T1

With K=kappa^2>0, Lemma1 applied to w from Lemma2 makes every full jet at every edge point zero, contradicting Lemma2. Thus f_1 differs from f_2. The equivalence with nonzero enclosing-sphere trace follows from exterior outgoing uniqueness outside that sphere and then Rellich; their difference has no incident part. This proves exactly T1, without assumptions or conclusions about hidden common fluid.

## Theorem T2

GEOMETRY.md proves every finite material, complete boundary, own exterior, topology, differentness, exposure and normalization assertion for the stated family. On its exposed equatorial arc choose ell=cL/k, x_0=0, O=O_d. The exact outer common faces become |X|=1+mu and |X|=1-mu. In the present coordinates a=1 and b=1 respectively, because |X|=2/(a^2+b^2) and mu=(a^2-b^2)/(a^2+b^2). For a,b<1 close to one, |X|>1+|mu|, so the whole product is the real exterior quadrant connected radially to infinity. T1 applies independently at every L and for every original d. Thus the actual full responses are unequal. All hidden cells remain in the two actual problems.

## Theorem T3

Each ambient diffeomorphism carries the old entire material, its boundary and its entire exterior homeomorphically to the new ones. Hence connectedness, ball-like topology and simple connectedness remain. Since it is the identity outside and near Sigma, injectivity keeps an interior material inside Sigma.

If Psi fixes A pointwise, no point outside A can map into A: a point in A already has itself as its unique preimage. Consequently D'_j intersect A equals D_j intersect A. Choose a sufficiently small product around the shorter arc J_0 within A. Its two exact half-faces, different tangent normals and all radial common-fluid paths to infinity remain. Thus the corrected materials are distinct and the product belongs to their NEW unbounded common exterior. Recompute both actual original-p fields and apply T1. Their far fields differ, establishing T3. No field, spectral projection, response inverse or hidden-cell identification has been transported as though unchanged.

## Mathematical and terminal boundary

This proof excludes the declared exposed-arc class and the precise finite controls preserving that class. It supplies no positive lower bound uniform over deformations, no full real shape inverse, no matching or near-matching state, and no theorem for deformations changing every relevant exposed arc. In particular it neither proves the whole CB uniqueness alternative nor constructs a CB/SC counterexample. There is no numerical or formal-verification claim.

