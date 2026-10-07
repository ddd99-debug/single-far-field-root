# Critical analytic collar from an actual farther fluid level — draft002

AUTHOR_RESEARCH. Lead derivation, not an independent audit or acceptance. Draft001 remains unchanged. This is a non-small geometric forward theorem candidate, not a new zero-control state or a CB/SC construction. All sums below contain every axial degree.

## 1. Declared physical object and assumptions

Fix k>0. Let 0<Q<1, a=log Q, D=-a, sigma>0, delta>0, H=sigma+D, and choose b>H+2delta and eta>0. The symbol b in THIS proof denotes a logarithmic far fluid level, not the old seed's dimensional outer radius. Put T=b-a and p=1/4.

A real-conjugation-symmetric holomorphic meridian Phi is defined on an open neighborhood of the closed annulus exp(-H-eta)<=|w|<=exp(b+eta). For r=e^s define w_±=r exp(±i theta), mu=cos theta,

 M_r=(Phi(w_+)-Phi(w_-))/(w_+-w_-),
 J_r=Phi'(w_+)Phi'(w_-),
 Z_r=(Phi(w_+)+Phi(w_-))/2,
 X_r(theta,phi)=(r M_r sin(theta)cos(phi),r M_r sin(theta)sin(phi),Z_r).

The pole values are defined by removable continuation. Require that these real surfaces for a<=s<=b form a smooth, outward-oriented, nested embedded foliation of a bounded shell in the actual connected exterior of the smooth bounded inner material A. Each level is its whole closed boundary, with the usual smooth pole charts. In particular the far level is REAL FLUID, not an analytic continuation into a solid. Require positive real M,J, uniformly bounded metric and inverse metric in regular pole charts, and their required first derivatives. Require that the symmetric continuations M,J are holomorphic on all closed angular ellipses used below with a common spare eta, that M has no zeros there, and that the positive-real square-root branches and the polar quotient below are regular and bounded there. These are checkable meridian/geometric inputs, not a bound on the field. Nonzero J branches may also be retained for the physical normal factors.

For gauged Dirichlet data g at s=a, let u be the UNIQUE actual outgoing solution of (Delta+k^2)u=0 in the COMPLETE exterior of A with u(X_Q)=Q^(-1/2) M_Q^(-1/2)g. Only u is outgoing; this theorem is a forward datum theorem and imposes no second zero wall. The fixed outer-sphere formulation uses the whole DtN, with every spherical harmonic. Assume a stated ordinary physical bound

 ||u||_{H1(Omega_R)} <= F_phys ||g||_{H^(1/2)(S2)}

on a fixed truncated exterior containing the whole shell. F_phys includes the actual trace lifting, metric factors and the ordinary outgoing variational inverse. It is not an analytic inverse or a normalized shape inverse. The complete exterior is reconstructed with the exact outer DtN. No global unweighted H1 norm is asserted.

Write Y_l for normalized zonal spherical harmonics, N Y_l=l Y_l, A0=N+1/2, and

 ||f||_{A_tau^p}^2=sum_{l>=0} e^(2tau l)(l+1)^(2p)|f_l|^2.

These are complex Hilbert spaces. Physical real/conjugate restrictions will be addressed only when the theorem is subsequently used in the real shape equation.

## 2. Exact gauge, pole regularity and physical norm

Let y=e^(s/2)sqrt(M)y_phys, where y_phys=u(X_(e^s)). To avoid ambiguity all later occurrences of y mean this GAUGED field. It satisfies

 y_ss-A0^2 y+W(s,mu)y=0,
 W=k^2 e^(2s)J+(J/M^2-1)/(4(1-mu^2)).                       (1)

Here is a direct derivation. The meridian's cylindrical radius is Y=Im Phi(e^(s+i theta))=e^s M sin(theta). Conformality gives Y_ss+Y_theta theta=0 and |grad_(s,theta)Y|^2=e^(2s)J. The three-dimensional metric is diag(e^(2s)J,e^(2s)J,e^(2s)M^2 sin^2(theta)). Multiplying the axisymmetric Helmholtz equation by e^(2s)J gives

 u_ss+(1+M_s/M)u_s+u_theta theta+(cot(theta)+M_theta/M)u_theta+k^2e^(2s)J u=0.

With h=e^(s/2)sqrt(M)=sqrt(Y/sin(theta)), direct differentiation gives

 (h_ss+Delta_S2 h)/h=1/4-(J/M^2-1)/(4sin^2(theta)).

Substituting u=y/h proves (1), since A0^2=-Delta_S2+1/4 on zonal functions. Symmetric divided differences are analytic in mu. At mu=±1, J=M^2; hence the numerator has both corresponding zeros and its quotient by 1-mu^2 extends holomorphically. Uniform bounds on a slightly larger closed ellipse control the quotient at the poles as well. The derivative formula, if desired, is K(±1)=-r^2 Schwarzian(Phi)(±r)/6. No omitted axis boundary appears.

The exact physical energy identity is

 ||u||_H1(shell)^2 = integral [|y_s-alpha y|^2+|y_theta-beta y|^2+e^(2s)J |y|^2] ds dOmega,
 alpha=1/2+M_s/(2M), beta=M_theta/(2M).                      (2)

Consequently the ordinary cylinder H1 norm of y is at most G ||u||_H1, for example with
 G^2=max(2,sup[(1+2|alpha|^2+2|beta|^2)/(e^(2s)J)]).

For a scalar v in H1(a,b) and lambda=l+1>=1, choosing a point no larger than its mean square and integrating (|v|^2)' proves

 lambda |v(s)|^2 <= (1+1/T) integral lambda^2 |v|^2 + integral |v'|^2.

Sum in l; (l+1)^2<=2(1+l(l+1)). Thus y is continuous into H^(1/2), and its supremum H^p norm is bounded by C_tr G F_phys ||g||_H^(1/2), with C_tr=sqrt(2(1+1/T)). The positive sigma gives

 ||g||_H^(1/2) <= C_sigma ||g||_A_sigma^p,
 C_sigma=sup_l (l+1)^(1/4)e^(-sigma l)<infinity.

Set F0=C_tr G F_phys C_sigma. Then

 sup_s ||y(s)||_H^p <= F0 ||g||_A_sigma^p.                    (3)

This is an ordinary physical estimate with a fixed positive input width, not the desired varying-width conclusion.

## 3. Uniform truncated multiplier lemma

Define theta(s)=min(H+s,b-s). Then theta>=0, theta(a)=sigma, theta(b)=0, and theta is one-Lipschitz. Its maximum is (b+H)/2. For s<=delta it equals H+s. Moreover s-theta(s)>=-H and s+theta(s)<=b. The eta-wider ellipse therefore uses meridian arguments only in the declared annulus.

Let B_W bound |W(s,mu)| on all ellipses of width theta(s)+eta. This is a coefficient/geometric bound obtained from (1), not from the unknown y. Expand W=sum_j w_j(s)P_j(mu). Chebyshev's Laurent expansion on an ellipse yields a polynomial of degree j-1 with uniform error at most
 2 B_W e^(-(theta+eta)j)/(1-e^(-eta)).
Orthogonality to P_j then gives, including j=0 after increasing the same constant,

 |w_j(s)| <= C_eta B_W (2j+1)e^(-(theta(s)+eta)j),
 C_eta=2/(1-e^(-eta)).                                      (4)

This approximation estimate follows directly by writing mu=(z+z^-1)/2 and bounding the Laurent coefficients on |z|=exp(theta+eta); no analytic regularity theorem about y is used.

For each integer K>=0 define E_K(s)Y_l=e^(theta(s) min(l,K))Y_l. Multiplication by P_j has bandwidth j in normalized zonal coefficients and each matrix entry has absolute value <=1, because |P_j|<=1 on [-1,1]. If that entry from n to l is nonzero, |l-n|<=j. Therefore the ratio of exponential weights is <=e^(theta j), while the polynomial ratio is <=(j+1)^p. There are at most 2j+1 nonzero entries in every row and column. Schur's bound proves

 ||E_K M_W E_K^-1||_{H^p->H^p} <= M_*,
 M_*=C_eta B_W sum_{j>=0}(2j+1)^2(j+1)^p e^(-eta j)<infinity. (5)

This is uniform in K,s. The same M_* bounds unweighted multiplication. Every degree above K is retained; E_K is a bounded invertible weight, not a Galerkin truncation.

## 4. Actual two-sided reference representation

Let g=y(a), h_b=y(b), where h_b is the actual trace of the SAME outgoing solution. For A_l=l+1/2 set

 L_a,l(s)=sinh(A_l(b-s))/sinh(A_l T),
 L_b,l(s)=sinh(A_l(s-a))/sinh(A_l T),
 G_l(s,t)=-sinh(A_l(min(s,t)-a))sinh(A_l(b-max(s,t)))
                          /(A_l sinh(A_l T)).

G has derivative jump +1 and zero endpoint values. The elementary reference operator d_s^2-A0^2, not the physical Helmholtz shell operator, is inverted. Modewise ODE uniqueness gives

 y(s)=L_a(s)g+L_b(s)h_b-integral_a^b G(s,t)W(t)y(t)dt.        (6)

This also holds for the actual energy solution by modewise weak integration and continuity. Let c_T=(1-e^(-T))^-1. Exact exponential expressions give

 |L_a,l(s)|<=c_T e^(-A_l(s-a)),
 |L_b,l(s)|<=c_T e^(-A_l(b-s)),
 |G_l(s,t)|<=c_T/(l+1)e^(-A_l|s-t|).                        (7)

The constant degree is included because A_0=1/2. No shell eigenvalue or hidden mode is deleted.

## 5. Noncircular exact-width estimate

For finite K, Y_K=sup_s||E_K(s)y(s)||_H^p is finite by (3). In (6), the inner lift has weighted norm at most c_T||g||_A_sigma^p because theta(s)<=sigma+s-a. The outer lift has weighted norm at most c_T||h_b||_H^p because theta(s)<=b-s.

For the integral, split OUTPUT degrees at a finite L. Since theta is one-Lipschitz,

 ||P_>L E_K(s)G(s,t)E_K(t)^-1||_{H^p->H^p}
    <=c_T/(L+2).

After (5), its contribution is at most c_T T M_* Y_K/(L+2). Choose any finite L>=0 with L+2>=2c_T T M_*.

For the low output use (3) directly, rather than an unknown weighted norm:

 ||P_<=L E_K(s) integral G(s,t)Wy(t)dt||_H^p
 <=c_T T e^(theta_max L) M_* F0 ||g||_A_sigma^p.

Together,

 Y_K <= c_T(1+F0)||g||+c_T T e^(theta_max L)M_*F0||g||+(1/2)Y_K.

Thus, uniformly in K,

 Y_K <= C_lens ||g||_A_sigma^p,
 C_lens=2c_T[1+F0+T e^(theta_max L)M_*F0].                    (8)

Let K increase. Monotone convergence of the nonnegative squared harmonic sums at each s, followed by the supremum, yields

 sup_(a<=s<=b)||y(s)||_A_theta(s)^p <= C_lens||g||_A_sigma^p.  (9)

In particular theta(s)=sigma+s-a for a<=s<=delta, which is exactly the requested C1 with NO loss of angular width. Geometry and W need not be small. The finite cutoff is chosen in the proof from actual coefficient constants; no physical modes are truncated, and no smallness of the physical residual is assumed.

## 6. Complete normalized outgoing transfer

Let K^+g=Q^-N y(0). Evaluating (6) at zero yields

 K^+=sqrt(Q) I+R^+,
 R^+:A_sigma^p -> A_sigma^(p+1) bounded.                      (10)

To verify every term, Q^-l L_a,l(0)=sqrt(Q)(1-e^(-2A_l b))/(1-e^(-2A_l T)); its difference from sqrt(Q) is exponentially decreasing in l. The actual far-trace term satisfies
 e^(Hl)|L_b,l(0)| <= c_T e^(-b/2)e^(-(b-H)l);
b-H>0 pays any one polynomial power while (3) bounds h_b. For the integral,

 (l+1)e^((H-theta(t))l)|G_l(0,t)| <= c_T e^(-|t|/2),

because theta(0)=H and theta is one-Lipschitz. Equation (5) without truncation and (9) now give the one-order bound by direct Minkowski integration. No conormal boundary term was dropped; the entire actual far trace was retained. The incoming conjugate has the corresponding reflected statement.

The inclusion A_sigma^(p+1)->A_sigma^p is diagonal with singular values (l+1)^-1, hence compact. This proves a compact remainder, not a two-order gain or trace-class assertion.

For THIS PURE TRANSFER there is also physical injectivity: K^+g=0 implies zero Dirichlet trace of the actual outgoing u on X_1. Whole-exterior Dirichlet uniqueness outside X_1 gives u=0 there; unique continuation in the connected exterior of A gives g=0. A scalar nonzero identity plus compact has index zero, so K^+ is a bounded isomorphism at the fixed geometry. One elementary proof factors a norm-small infinite remainder after finite-rank approximation; the remaining finite-dimensional linear map is invertible exactly when its kernel is zero. This argument retains the true outgoing branch. It gives no numerical uniform inverse constant over a noncompact family.

The inverse remainder identity in a safe order is

 (K^+)^-1-Q^-1/2 I=-Q^-1/2 R^+(K^+)^-1.

It has the same one-order mapping property once the base-space inverse is established. This is a forward transfer inverse, NOT the real two-wall shape inverse, NOT a source-control inverse and NOT a new zero-control state.

## 7. Non-small real example and source calibration

Phi(w)=B(w+gamma/w), B,gamma>0, is globally univalent on |w|>sqrt(gamma), since equality at w,z gives (w-z)(1-gamma/(wz))=0. Its derivative is nonzero there. For c=gamma/r^2,

 M=B(1-c), J=B^2[(1-c)^2+4c(1-mu^2)],
 (J/M^2-1)/(4(1-mu^2))=c/(1-c)^2.

The real levels are nested prolate spheroids with semiaxes B(r-gamma/r) and B(r+gamma/r), both strictly increasing for r>sqrt(gamma). All larger levels are in the connected exterior of the inner one. Setting gamma/Q^2=1/2 makes the inner axis ratio exactly three. Every above assumption is compatible with sigma+eta<(log 2)/2 and arbitrary finite b>H+2delta. In particular neither the real nor complex geometry is required to be an infinitesimal spherical perturbation. The ordinary exterior inverse remains the actual smooth-obstacle outgoing inverse, not a transplanted spherical estimate.

The outgoing point-source field at an interior focus has distance
 R=B(r+gamma/r-2sqrt(gamma)mu)
and field exp(ikR)/(4pi R). Its complex pole has angular width log(r/sqrt(gamma)), increasing by exactly log(r/Q). This is a calibration of the actual all-input theorem, not a permitted new load in the original unit-plane construction. It shows why the inner angular margin must not be discarded.

## 8. Exact scope and first downstream test

This draft supplies a geometric forward candidate on a class with a farther embedded fluid level and actual ordinary forward bound. It does NOT prove that a specified C105 actual state has that longer retained meridian domain. The old positive state's short collar alone is insufficient. It also does not give an allowed zero-control core inverse, source-relative cost, a larger attained set, an original-p endpoint, or general CB/SC uniqueness.

Subsequent use in the real shape equation must still retain the ordered outer-width phase multiplier, complete compact remainder, possible finite kernel, both low compatibility rows, weighted constant, barycenter and Q mean. The actual source is t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot Dq_z), with c_sec=dot c_sec=0. Physical injectivity in section 6 must not be transferred to that reflected real operator.

Dependencies: the metric/gauge identities are reconstructed here from the actual C095 definitions. No C095 inverse, finite certificate, SECTION regularity, C108 author verdict, or public-paper theorem is a premise of (9)-(10). Standard physical outgoing uniqueness/unique continuation and the stated ordinary forward inverse are used at their real smooth-exterior scope. The actual C105 downstream state is a separate conditional historical dependency, not an existence conclusion of this theorem. No executable numerical certificate, floating computation, or formalization is used.

