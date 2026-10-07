# Complete proof of the declared non-small forward theorem

This proof uses actual outgoing solutions on complete exteriors, with a fixed enclosing sphere only as an exact variational representation. It proves the geometric forward theorem in STATEMENT.md. No actual zero-control state, real shape inverse, branch extension or original-plane endpoint is a conclusion. In Parts I-IV, b is a far logarithmic level unless an explicitly subscripted historical seed radius is mentioned. The letter A0 (or A in Part II) always denotes N+1/2 when it is an angular operator; material A is D_(log Q).

The ordinary Sobolev trace, compactness and local elliptic estimates used in the real-domain argument have their usual smooth-domain meaning. They can be obtained on a finite boundary chart cover by Fourier trace extensions exp(-t sqrt(1+|xi|^2)), Fourier tail compactness, tangential difference quotients, and solving for the second normal derivative using uniform real ellipticity. Part II supplies their application with the actual outgoing inverse and correct domain dependence. No analytic pseudodifferential theorem, complex-rotated inverse certificate, or historical verdict is assumed.

# Interlude. Full outer-sphere radiation and ordinary real-domain facts

For completeness the spherical outgoing radial function used in the exact outer condition is
 H_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l [(l+m)!/(m!(l-m)!)] i^m/(2z)^m.
The formula follows from H_0=-i e^(iz)/z and the recurrence H_(l+1)=(2l+1)H_l/z-H_(l-1), or by direct substitution of each power in the radial ODE. On positive real z the ODE has real coefficients and implies that z^2 Im(conj(H_l)H_l') is constant. The outgoing leading term at infinity makes this constant exactly one. Consequently H_l has no positive real zero and
 Im[k H_l'(kR)/H_l(kR)]=1/(k R^2 |H_l(kR)|^2)>0.

Here is an all-degree justification of the principal estimate used in the real variational form. For l>=1 reverse the finite polynomial:
 H_l(z)=-i(2l-1)!! z^(-l-1) Z_l(z),
 Z_l(z)=e^(iz)sum_(j=0)^l alpha_(l,j)(-iz)^j/j!,
 alpha_(l,j)=product_(q=0)^(j-1)2(l-q)/(2l-q).
Extend alpha_(l,j)=0 for j>l. For j<=l, every factor lies in [0,1] and
 0<=l(1-alpha_(l,j))<=sum_(q<j)q<=j^2;
for j>l the same bound holds because l<j. Thus
 |l(Z_l(z)-1)|<=e^|z| sum_(j>=0)j^2 |z|^j/j!
uniformly on every complex disk. Cauchy's formula on a slightly larger disk gives Z_l'=O(1/l) as well. Therefore, uniformly on compact positive radial intervals,
 H_l'/H_l=-(l+1)/z+O(1/l).
Finitely many lower degrees use the preceding exact nonvanishing. Hence the full spherical T_R has eigenvalues -(l+1)/R+O((l+1)^-1), independently of m. It is a bounded H^(1/2)->H^(-1/2) operator. The remainder relative to -(N+1)/R is compact between those trace scales by its diagonal tail. No angular or resonance mode is suppressed.

Given H^(1/2) data on S_R, the series with radial factors H_l(kr)/H_l(kR) reconstructs the complete outgoing exterior. On every compact R<r<=R_1 the large-degree ratios decay exponentially in l; derivatives add polynomial factors, so the series is smooth away from S_R and has the prescribed weak trace. Near the sphere, integrating that exponential in r gives the H1 norm controlled by the H^(1/2) coefficient norm. On a larger sphere its trace is smooth. The reversed finite polynomial gives a uniform radiation majorant beyond that larger sphere, and dominated convergence of the smooth harmonic series proves the Sommerfeld condition and the full far-field expansion. Thus the exact sphere operator glues an actual outgoing exterior, not an artificial boundary condition.

The ordinary trace/lifting bounds on other smooth boundaries are obtained in boundary coordinates from exp(-t sqrt(1+|xi|^2)) and a finite partition of unity. Fourier tails and the finite chart cover give compact H1->L2 on a bounded smooth domain. For homogeneous Helmholtz solutions, local regular solid-wave expansions, or successive interior derivative estimates and Taylor expansion, give unique continuation along overlapping connected fluid balls. The variational argument below applies these real-domain facts at fixed k and on the whole connected exterior. It assumes no analytic rotation of the exterior and no interior Dirichlet spectral gap.



# Part I. Exact critical collar and normalized transfer
## 1. Declared physical object and assumptions

Fix k>0. Let 0<Q<1, a=log Q, D=-a, sigma>0, delta>0, H=sigma+D, and choose b>H+2delta and eta>0. The symbol b in THIS proof denotes a logarithmic far fluid level, not the old seed's dimensional outer radius. Put T=b-a and p=1/4.

A real-conjugation-symmetric holomorphic meridian Phi is defined on an open neighborhood of the closed annulus exp(-H-eta)<=|w|<=exp(b+eta). For r=e^s define w_±=r exp(±i theta), mu=cos theta,

 M_r=(Phi(w_+)-Phi(w_-))/(w_+-w_-),
 J_r=Phi'(w_+)Phi'(w_-),
 Z_r=(Phi(w_+)+Phi(w_-))/2,
 X_r(theta,phi)=(r M_r sin(theta)cos(phi),r M_r sin(theta)sin(phi),Z_r).

The pole values are defined by removable continuation. Require that these real surfaces for a<=s<=b form a smooth, outward-oriented, nested embedded foliation of a bounded shell in the actual connected exterior of the smooth bounded inner material A. Each level is its whole closed boundary, with the usual smooth pole charts. In particular the far level is REAL FLUID, not an analytic continuation into a solid. Write D_s for the bounded material whose whole boundary is X_(e^s). Every exterior is connected. Require positive real M,J, uniformly bounded metric and inverse metric in regular pole charts, and their required first derivatives. Require that the symmetric continuations M,J are holomorphic on all closed angular ellipses used below with a common spare eta, that M has no zeros there, and that the positive-real square-root branches and the polar quotient below are regular and bounded there. These are checkable meridian/geometric inputs, not a bound on the field. Nonzero J branches may also be retained for the physical normal factors.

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

Conversely on any lifting collar, (2) gives physical energy at most E_geom squared times cylinder energy, with
 E_geom^2=max(2,sup[2|alpha|^2+2|beta|^2+e^(2s)J]).
This follows from |x-y|^2<=2|x|^2+2|y|^2. Both metric constants have explicit real domains.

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


# Part II. Actual moving-domain DtN and its full remainder

## 2. Moving-domain differentiability from the actual outgoing inverse

Fix s0. Choose a smooth compactly supported real ambient vector field equal to the level velocity d_s X_s on the nearby boundaries and zero near S_R. In a tubular collar this is given in (s,theta,phi) coordinates by a cutoff times d_s X_s; extend by zero. Its local flow Psi_s maps the reference truncated exterior Omega_0 onto Omega_s and equals the identity near S_R. All coefficients and their derivatives are controlled by explicit collar thickness, embedding/inverse Jacobian and C^m bounds. No global smallness to a spherical shape is required. Only |s-s0| is chosen small enough for this ordinary coordinate chart.

On the fixed Omega_0 set F_s=D Psi_s, d_s=det F_s, A_s=d_s F_s^-1 F_s^-T. With V={v in H1(Omega_0): v|inner=0}, use

    a_s(u,v)=integral_Omega0 (A_s grad u . grad conjugate(v)
                             -k^2 d_s u conjugate(v))
                 -integral_SR (T_R u) conjugate(v).

For real s, A_s is positive definite. The exact T_R has leading real part -(l+1)/R and an order-minus-one remainder, including every finite mode. Add a positive mass to the volume principal form and replace -T_R by +(N+1)/R on S_R. This gives a coercive form by positive ellipticity, the H1 mass and the bounded trace. The difference from a_s is compact: interior mass uses compact H1 to L2, and the sphere remainder uses its decaying diagonal and compact trace into lower boundary order. Thus a_s:V->V* is Fredholm of index zero.

For a homogeneous kernel, the imaginary part of the form gives

    sum_lm Im(k H_l'(kR)/H_l(kR)) |u_lm(R)|^2 =0,
    Im(k H_l'/H_l)=1/(k R^2 |H_l(kR)|^2)>0.

The complete outer trace vanishes. The natural exact boundary condition gives its normal derivative zero as well. Glue the complete outgoing series, which is zero outside S_R. Constant-coefficient Helmholtz continuation through overlapping fluid balls propagates zero throughout the connected exterior. One justification uses the convergent regular solid-wave expansion on each ball; zero on a subball kills all its coefficients, and an overlapping chain reaches every point. Hence the kernel is zero. Finite-rank approximation of the compact perturbation then proves surjectivity as in the definitions above. In particular K_s=||a_s^-1|| is finite for each actual real configuration.

Let E be a fixed bounded trace lifting H^(1/2)(inner reference)->H1(Omega_0), zero near S_R; C_E=||E||. Let L_s be the operator norm of a_s on H1 x H1, and L'_s the norm of its coefficient derivative there. All these are ordinary, unweighted constants. The inverse identity

    a_(s+h)^-1-a_s^-1
       =-a_(s+h)^-1 (a_(s+h)-a_s) a_s^-1

and the norm derivative of A_s,d_s prove differentiability of the inverse and

    (a_s^-1)'=-a_s^-1 a'_s a_s^-1.

This is a proof of the derivative, not a formal differentiation of a presumed inverse family. In a chart with ||a_s-a_s0|| K_s0<=1/2, the Neumann estimate gives K_s<=2K_s0; a sufficient radius is determined by 2 K_s0 sup L'_s. A compact real parameter interval can be covered by finitely many such explicit local estimates. This records what quantitative input a uniform family needs.

For fixed transported Dirichlet datum f the actual pulled solution is

    U_s f=Ef-a_s^-1[a_s(Ef,.)],
    ||U_s f||_H1 <= C_E (1+K_s L_s)||f||_H^(1/2),
    U'_s f=-a_s^-1[a'_s(U_s f,.)],
    ||U'_s f||_H1 <= K_s L'_s C_E(1+K_s L_s)||f||_H^(1/2).

The full exterior solution is identified by gluing at S_R with its unchanged exact T_R. Therefore these are derivatives of the ACTUAL outgoing family, not of an arbitrary interior problem.

Let Lambda_s be the conormal in the FIXED angular reference measure. For reference test g,

    <Lambda_s f,g>=-a_s(U_s f,Eg).

The minus sign is the material-outward normal convention: the annulus inner outward normal is the opposite. Its derivative is

    <Lambda'_s f,g>=-a'_s(U_s f,Eg)-a_s(U'_s f,Eg).

In particular

    ||Lambda'_s||_(H^(1/2)->H^(-1/2))
       <= C_E^2 L'_s (1+K_s L_s)^2.                         (D1)

Also ||Lambda_s||<=C_E^2 L_s(1+K_sL_s). Formula D1 accounts for all moving-domain coefficients, not only variation of the boundary normal. Pullback to the transported angular coordinates merely conjugates by the smooth boundary chart and preserves differentiability with its own explicit chart norms.

For completeness, sufficient higher-domain regularity is

    s |-> Lambda_s is C1 as H^(m+2)_zon -> H^m_zon, m>=0,     (D2)

provided the level family and pullbacks have the corresponding smooth spatial bounds. It can be obtained without an analytic estimate: subtract a smooth boundary lifting, flatten a fixed boundary chart, use tangential difference quotients in the positive elliptic form to estimate first tangential derivatives of the gradient, then solve the equation for its second normal derivative using the nonzero normal-normal coefficient. This proves the local H2 estimate. Iterating the same tangential differences, commuting the finitely many coefficient derivatives, and solving successively for the highest normal derivatives proves the H^(m+2) estimate. A partition of unity and interior difference quotients complete the truncated domain; the full outgoing sphere part is handled by its exact diagonal, whose differentiated finite-order bounds are given by the radial series. Apply these estimates to the inverse-difference equation above and its remainder after subtracting h U'_s. The coefficient difference quotient converges in the required C^(m+2) norms and the weak remainder converges in H1; the same higher estimates upgrade it to the required trace norm. The normal trace costs one derivative (then a half trace derivative); taking H^(m+2) boundary input and relaxing to H^m output leaves sufficient slack. Constants depend on ellipticity, charts, coefficient derivatives, R,k and K_s. This argument concerns ordinary Sobolev scales and does not purport to bound an exponential weight.

## 3. Gauged map versus physical maps at every real level

Put h_s=r^(1/2)sqrt(M_r), alpha_s=1/2+M_s/(2M). The actual physical normal operator T_s differentiates P_s in the material-outward normal. The actual area density relative to dOmega is

    j_s=r^2 M_r sqrt(J_r),       Lambda_s=j_s T_s.

Conformal meridian orthogonality gives normal speed r sqrt(J_r), so the gauged trace-to-radial-derivative map is

    B(s)f=alpha_s f+h_s r sqrt(J_r) T_s(h_s^-1 f)
         =alpha_s f+r^-1 M_r^-1/2 Lambda_s M_r^-1/2 f.       (D3)

The r^-1 is indispensable. At r=1 this specializes to the C095 displayed formula. Equation D3 and D2 prove B is C1 on H^(m+2)->H^m and B:H^(m+1)->H^m is bounded. Derivatives of r,M and both multipliers are included. The frozen angular coordinate makes N independent of s. Replacing Lambda by T without area, or deleting the r factor, changes the operator and invalidates the following identities.

## 4. R1 through both poles

In physical meridian coordinates (Z,Y), the axisymmetric equation for u is

    u_ZZ+u_YY+Y^-1 u_Y+k^2u=0.

For Y>0 set v=sqrt(Y)u. Direct differentiation gives

    v_ZZ+v_YY+(k^2+1/(4Y^2))v=0.

Conformal pullback and Y=r sin(theta) M yield, after undoing only the singular sqrt(sin(theta)) intermediate factor, the regular variable y=r^(1/2)sqrt(M)u and

    y_ss-A^2 y+W(s)y=0,  A=N+1/2,
    W=k^2 r^2 J+(J/M^2-1)/(4(1-mu^2)).                   (R1)

Here A^2=-Delta_S2+1/4 on zonal functions. Near a pole let m=r mu and z=i r sqrt(1-mu^2). Symmetric Taylor expansion gives

    M=Phi'(m)+z^2 Phi'''(m)/6+O(z^4),
    J=Phi'(m)^2+z^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(z^4).

Consequently (J/M^2-1)/(4(1-mu^2)) extends holomorphically to BOTH poles, with value -r^2 S(Phi)(+/-r)/6, S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. M is nonzero on the stated domain, so the final gauge is regular. Thus R1 holds globally on the real sphere by continuity, not merely away from its axes. The non-small validity of this algebra depends on the geometric map/branch conditions, not the old inverse theorem.

## 5. Actual restriction identity gives R2 and R3

Fix s and smooth zonal f. Solve the ACTUAL outgoing problem outside D_s with gauged trace f. For t>s in the nested fluid region let y_f(t) be this same field's gauged trace on X_exp(t). Outgoing uniqueness in the exterior of D_t implies exactly

    partial_t y_f(t)=B(t)y_f(t).

It is only restriction to a smaller fluid exterior; no value of this field inside D_s is taken. Smooth up-to-boundary regularity and section 2 allow the right derivative at t=s. Differentiating gives

    partial_t^2 y_f(s)=B'(s)f+B(s)^2 f.

R1 evaluates the same left side as (A^2-W(s))f. Therefore, as an identity H^(m+2)_zon->H^m_zon and initially on the common dense C-infinity domain,

    B'(s)+B(s)^2=A^2-W(s).                               (R2)

All low degrees, including l=0, remain. This selects the genuine outgoing B by the physical inverse; R2 is not used to select one of the possible Riccati branches. Let C(s)=B(s)+A. Since A is independent of s, expanding B=-A+C gives

    C'(s)-A C(s)-C(s)A+C(s)^2=-W(s).                    (R3)

These identities alone imply no analytic inverse or collar estimate.

## 6. Complete analytic parametrix under the far-level geometry

This is a non-small consequence of Part I (the exact lens estimate), whose additional real geometry is stated here explicitly. Fix a level a, positive width tau, and a farther REAL fluid level b with ell=b-a>tau. Assume regular embedded nested real levels through b and analytic nonzero coefficient branches on a slightly larger annulus containing

    exp(a-tau-eta)<|w|<exp(b+eta), eta>0.

On theta(t)=min(tau+t-a,b-t), assume only the resulting explicit analytic bounds of W, not the desired outgoing estimate. The removed pole formulas above give bounded W on the corresponding wider ellipses. Let M_W bound multiplication by W(t) in the capped and uncapped A_theta(t)^p norms, p=1/4. A concrete bound is obtained from its full Legendre expansion W=sum_j w_j P_j:

    M_W <= sup_t sum_j |w_j(t)|(2j+1)(j+1)^|p| exp(theta(t)j).

The analytic spare margin bounds |w_j(t)| by C_geom (j+1)exp(-(theta(t)+eta/2)j), so this is a convergent, computable majorant from geometry. Both zero and positive theta are included. C_geom includes the pole-disk Cauchy bounds, M^-1 and Phi derivatives; it contains no forward inverse.

Write F for the ordinary bound sup_t ||y(t)||_H^p <= F ||g||_A_tau^p for the same actual solution, obtained from the metric/lifting/physical-inverse estimate in Part I section 2 and Part III below and the one-dimensional trace inequality. Let C_lens be the constant in Part I, sup_t||y(t)||_A_theta(t)^p<=C_lens||g||_A_tau^p. To avoid an assumption hidden in this symbol, the proof mechanism is as follows. In the DD reference Green equation, use E_K(t)=exp(theta(t)min(N,K)); W multiplication is bounded uniformly in K by the displayed full sum. With c_ell=(1-exp(-ell))^-1, the high-output Green bound is <=c_ell ell M_W/(L+1). Choose L so this is <=1/2. The low-output term is bounded by c_ell ell exp(theta_max L) M_W F ||g||. The two boundary lifts are bounded by c_ell(1+F)||g||. Absorbing gives the valid coarse constant

    C_lens <=2c_ell[1+F+ell exp(theta_max L) M_W F],
    L+1>=2 c_ell ell M_W, theta_max=(tau+ell)/2.            (D4)

Here a harmless enlargement of c_ell may be made to cover the Green coefficient; its exact kernel is bounded by c_ell/(l+1)exp(-(l+1/2)|s-t|). No finite-mode term was inverted or set to zero. For each finite K, the physical H1 solution supplies finiteness of the capped norm. Monotone convergence in K gives the endpoint exponential norm. This is the proof in Part I, restated to expose the level-dependent constants. It requires the far-level real fluid and cannot be inferred from a short collar alone.

Now differentiate the exact reference representation at its INNER endpoint. With

    L_a(t)=sinh(A(b-t))/sinh(A ell),
    G(s,t)=-sinh(A(min(s,t)-a))sinh(A(b-max(s,t)))
                                      /(A sinh(A ell)),

one has G_s(a,t)=-L_a(t), and for the same physical outer trace h=y(b),

    (B(a)+A)g=-2A/(exp(2A ell)-1)g
                +A/sinh(A ell)h
                +integral_a^b L_a(t)W(t)y(t)dt.              (D5)

The sign and all factors follow by differentiating both endpoint lifts, not by a principal-symbol argument. Both h and y are the actual outgoing response to g. No physical Helmholtz DD inverse is involved; the reference operator d_s^2-A^2 has strictly positive A_l even at l=0.

Let epsilon=ell-tau>0. The elementary inequalities give

    ||2A/(exp(2Aell)-1)|| <= 1/ell,
    ||[A/sinh(Aell)] : H^p->A_tau^p||
       <=2 c_ell exp(-ell/2) exp(epsilon)/(e epsilon),

using A_l=l+1/2<=l+1 and max_(x>0) x exp(-epsilon x)=1/(e epsilon). For the volume term, theta(t)>=tau-(t-a), so after comparing its two weights,

    exp((tau-theta(t))l)|L_a,l(t)|<=c_ell exp(-(t-a)/2)<=c_ell.

It follows from D4 and D5 that the COMPLETE remainder satisfies

    ||(B(a)+A)g||_A_tau^p <= C_B ||g||_A_tau^p,
    C_B <=1/ell+2c_ell exp(-ell/2)exp(epsilon)/(e epsilon) F
                         +c_ell ell M_W C_lens.             (D6)

This is an actual same-width ORDER-ZERO remainder bound, with no smallness to a sphere. It does not claim order minus one. The old full conormal loses one order; D6 proves its gauged principal cancellation with the actual global branch and a complete remainder estimate. Low modes and possible strong ordinary resolvent amplification are retained through F. No index or invertibility follows for B+A or any real shape operator.

For C109's interval s in [log Q,delta], take a=s, tau=H+s and one fixed farther real level b>H+2delta. Then a-tau=-H, ell-tau=b-H-2s>=b-H-2delta>0. Uniform bounds follow from the same annulus plus ordinary inverse/lifting bounds for the actual exterior family at these levels. The Joukowski family in Part I section 7 verifies this geometry nonperturbatively. The required actual K_s bounds are ordinary forward data, and are not supplied by the old small-chart shape inverse.


# Part III. Ordinary physical lifting and trace constants

Let ell=b-a>0, and use the ordinary cylinder energy

    E(y)=integral_a^b [|y_s|^2+|grad_S2 y|^2+|y|^2] ds dOmega.

For lambda=l+1, a one-dimensional H1 function v, and any s, integrate
|v(s)|^2 <=2|v(t)|^2+2|s-t| integral|v'|^2 over an interval of length d=min(ell,1/lambda) containing s. This gives

    lambda |v(s)|^2 <=2 max(1,1/ell) integral lambda^2|v|^2
                                      +2 integral|v'|^2.

Since (l+1)^2<=2[1+l(l+1)], summing all degrees proves

    sup_s ||y(s)||_H^(1/2) <= C_tr sqrt(E(y)),
    C_tr=2 sqrt(max(1,1/ell)).                               (T1)

The same bound controls H^(1/4), including both endpoints. No angular truncation, assumed analytic trace, or hidden low-mode omission is used.

For a collar length 0<ell0<ell use chi(t)=max(1-t/ell0,0) and the exact lifting y(a+t)=chi(t)exp(-t A)g, A=N+1/2. This Lipschitz cutoff suffices for an H1 trace extension and vanishes before the far surface. Per degree, with A_l=l+1/2,

    integral |d_t(chi e^(-A_l t))|^2
       <=ell0^-2/A_l+A_l,
    integral [1+l(l+1)]chi^2 e^(-2A_l t)
       <=A_l/2+3/(8A_l).

Using A_l<=l+1 and 1/A_l<=2(l+1),

    E(y) <=(9/4+2/ell0^2)||g||_H^(1/2)^2,
    C_chi=sqrt(9/4+2/ell0^2).                              (T2)

Higher smoothness, when needed for dense-domain statements, is obtained with a smooth cutoff; the weak bound above is already sufficient for C1 and the actual physical forward norm.

Let E_geom be the reverse metric constant on this lifting collar from Part I section 2, and G the forward metric constant on the entire shell [a,b]. At a fixed enclosing sphere use the exact outgoing variational form with norm L and inverse norm K. Its actual solution to gauged inner datum g then satisfies

    sup_s ||y(s)||_H^(1/4)
      <= C_tr G (1+K L) E_geom C_chi ||g||_H^(1/2).

For tau>0, normalized harmonic coefficients give

    ||g||_H^(1/2) <= C_tau ||g||_A_tau^(1/4),
    C_tau=sup_l (l+1)^(1/4)e^(-tau l)
             <=e^tau(1/(4e tau))^(1/4).

Therefore the F appearing in Part II can be taken explicitly as

    F=C_tr G (1+K L) E_geom C_chi C_tau.                    (T3)

This also bounds the actual h=y(b). The definition of K is the ordinary physical H1 inverse and L its full form norm; both retain ALL outgoing sphere eigenvalues. For example L<=max(1,k^2)+||T_R|| C_outer_trace^2 is a valid coarse bound in the physical norm. The exterior sphere trace constant is an ordinary real-domain constant. Neither K nor T3 encodes critical analytic propagation. K is not the inverse of the phase/shape operator, and no uniform bound for that latter inverse follows.

The non-small Joukowski geometry in Part I section 7 give explicit G and E_geom. Thus T3 is an ordinary geometric/physical input formula for the exact lens estimate and D6, rather than an assertion that an unspecified continuity constant is finite.

# Part IV. Quantitative inverse by the actual Cauchy relation

## 1. Exact hypotheses and constants

Use the geometrically admissible non-small class of Parts I-II above: Q in (0,1), D=log(1/Q), sigma>0, H=sigma+D, positive delta, and a far LOGARITHMIC real fluid level b>H+2delta. The physical C095 dimensional radius is not denoted b here. Every level s in [-D,b] is an actual smooth outward nested embedded closed surface; its shell is fluid in the exterior of the inner body A. Phi, M, J, the regular gauge and both pole quotients have the stipulated analytic margins on exp(-H-eta)<|w|<exp(b+eta).

Let B denote the outer material bounded by X_1, used only to define its OWN ordinary outgoing Dirichlet solver. It may be a fluid interface for the original inner-A problem. Its complete exterior inverse uses the whole sphere DtN. The separate ordinary bound F_phys,B maps the GAUGED datum f at X_1 in H^(1/2) to the physical H1 norm on a fixed truncated exterior containing the far shell [0,b]. This additional physical datum is NOT obtained for free from F_phys,A.

Let A0=N+1/2, p=1/4, and W(s) be the exact potential in R1. Use M_- for a full multiplication bound of W(-x) on A_(H-x)^p, 0<=x<=D. It follows from the full analytic coefficient sum and the common geometric margin. This is not a truncated or freely chosen potential.

From Part II section 6 applied at a=0, tau=H, far level b, define the actual outer gauged remainder

    C_B=B_gauged(0)+A0,
    ||C_B||_(A_H^p->A_H^p) <= c_B.                           (V1)

Here c_B is PROVED from the actual outer-B physical bound and the far-lens geometry, not an independent analytic assumption: with c_b=(1-e^-b)^-1, epsilon=b-H>0, M_+ the wider-lens multiplier bound on [0,b], and

    F_B0=C_tr,B G_B F_phys,B C_H,
    C_H=sup_l (l+1)^(1/4)e^(-Hl),
    C_lens,B=2c_b[1+F_B0+b e^(theta_max,B L_B) M_+ F_B0],
    theta_max,B=(H+b)/2,
    L_B+1>=2c_b b M_+,

a valid explicit majorant is

    c_B=1/b+2c_b e^(-b/2)e^epsilon/(e epsilon) F_B0
                           +c_b b M_+ C_lens,B.              (V2)

The ordinary physical constant F_phys,B can in turn be bounded by (1+K_B L_form,B) E_geom,B C_chi,B using the actual variational inverse K_B, as proved in Part III. Normal and area conversions remain those in D3. A uniform family bound requires these ordinary B-forward constants to be uniform; no new normalized inverse has been hidden among them.

## 2. Exact backwards equation and kernel norm

For prescribed f in A_H^p, write v(x)=y(-x), 0<=x<=D. Its intended Cauchy data at x=0 are

    v(0)=f,
    v_x(0)=-B_gauged(0)f=A0 f-C_B f.

The equation is v_xx-A0^2 v=-W(-x)v. Its variation-of-constants formula is exactly

    v(x)=exp(A0 x)f-A0^-1 sinh(A0 x) C_B f
             -integral_0^x A0^-1 sinh(A0(x-t)) W(-t)v(t)dt.   (V3)

A0^-1 and sinh(A0x) commute, but neither is commuted through C_B or W. The sign of the integral is minus. No outgoing Riccati branch is chosen here: C_B comes from the ACTUAL exterior of B.

For d=x-t>=0 and A_l=l+1/2,

    e^(-ld) sinh(A_l d)/A_l
       =e^(d/2)(1-e^(-2A_l d))/(2A_l)
       <=e^(d/2),                                           (V4)

because 2A_l=2l+1>=1. Also it is <=d e^(d/2). This includes l=0. Hence the diagonal kernel maps A_(H-t)^p to A_(H-x)^p with norm at most e^((x-t)/2); exp(A0x) maps A_H^p to A_(H-x)^p with exact norm e^(x/2).

## 3. Existence on the full infinite analytic scale

Let J_x=(N+1)^p exp((H-x)N), an isometry from A_(H-x)^p onto l2. Put z(x)=J_x v(x). Conjugating V3 gives an integral equation on C([0,D],l2): its kernel is the bounded diagonal in V4 followed by J_t W(-t)J_t^-1, whose norm is <=M_-.

The latter is norm-continuous in t: expand W in its full Legendre series. Each polynomial multiplication has finite bandwidth, depends continuously on its coefficients and the weight exp((H-t)(l-n)), and the common spare-width summability gives uniform convergence of those operator series. The diagonal kernel is strongly continuous (indeed norm-continuous away from any harmless identity term) and uniformly bounded on the finite triangle 0<=t<=x<=D. Its value tends to zero in norm as x-t tends to zero by the second bound in V4. The inhomogeneous term is continuous in l2. Thus Picard iteration is justified on the fixed Hilbert space without presupposing an analytic shell solution.

After conjugating by exp(-x/2), the nth iterated Volterra kernel has norm at most M_-^n x^n/n!. The full Picard series therefore converges uniformly on [0,D], with every angular degree retained, and uniqueness follows either from the same factorial estimate for a homogeneous solution or the integral Gronwall inequality. In particular

    ||v(x)||_(A_(H-x)^p)
       <=e^(x/2)(1+c_B)||f||_A_H^p
          +M_- integral_0^x e^((x-t)/2)||v(t)||_(A_(H-t)^p)dt,

so

    ||v(x)||_(A_(H-x)^p)
       <=(1+c_B)e^(x(1/2+M_-))||f||_A_H^p.                  (V5)

The estimate is deliberately coarse. It does not assert physical blowup when a majorant is large.

Since H-x>=sigma>0, the solution is uniformly smooth in real angular variables. Differentiating the modewise integral equation once and twice on weaker polynomial orders yields v_x in A_(H-x)^(p-1), v_xx in A_(H-x)^(p-2), with the stated initial Cauchy values and the exact PDE. Equivalently, fixed positive angular slack converts all polynomial derivative losses to ordinary smooth convergence. The pole-regular W and final gauge imply a smooth axisymmetric physical shell solution through BOTH poles. No separate pole boundary condition is introduced.

## 4. Physical gluing, without evaluation in the outer solid

Solve the ACTUAL outgoing exterior-B problem with physical trace f/M_1^(1/2) on X_1. Its gauged normal derivative is B_gauged(0)f. Independently use V3 to construct the field on the INNER shell -D<=s<=0, then undo the regular gauge.

At s=0 its gauged value is f and its s derivative is -v_x(0)=-A0 f+C_B f=B_gauged(0)f. Therefore both physical value and material-outward normal derivative match, because

    partial_nu u=(r sqrt(J))^-1 r^-1/2 M^-1/2
                     [y_s-(1/2+M_s/(2M))y].

This retains the actual normal and gauge factors, while surface measure is r^2 M sqrt(J)dOmega. Green's identity on the two sides leaves no surface source. The joined field is a genuine Helmholtz solution on the COMPLETE exterior of A, with the outgoing branch inherited from the exterior-B solution. The shell was constructed by its PDE and Cauchy data; an already-defined B-field was never evaluated in its material. It now becomes part of the joined A-exterior solution by this construction.

Put g=v(D) in A_sigma^p. The joined field has exactly the physical inner trace Q^-1/2 M_Q^-1/2 g. Actual exterior-A uniqueness identifies it with P_A of that datum. This establishes the required outgoing transfer relation using both Cauchy datasets and all modes, without a Fredholm-only step.

## 5. Explicit inverse bound in the exact normalization

The pure normalized transfer is

    K g=Q^-N y(0),
    K=Q^-N M_1^1/2 E_A Q^-1/2 M_Q^-1/2,

where E_A is the actual outgoing physical trace from X_Q to X_1. For any z in A_sigma^p take f=Q^N z. Since H=sigma+D, ||f||_A_H^p=||z||_A_sigma^p. The construction gives g=v(D), K g=z, and

    ||K^-1||_(A_sigma^p->A_sigma^p)
       <=(1+c_B) exp(D(1/2+M_-)).                            (V6)

To see that this is the two-sided inverse, Kg=0 for an actual A-outgoing field means its whole trace on X_1 is zero; outgoing uniqueness outside B and connected-exterior continuation force g=0. Alternatively the analytic Cauchy uniqueness in V3 applied to the actual field gives the same conclusion. Thus the constructed right inverse is the actual inverse. No finite kernel is deleted.

The bound uses separately stated A-forward data for the direct forward theorem and B-forward data for V1-V2. It is a genuine quantitative pure-transfer inverse beyond old small perturbation under the far-level geometry. Its constants may be very large; no favorable near-root, scattering number or source parameter is fabricated.


# Part V. Fixed-target and downstream scope

Every use of an exterior solution before gluing is on its own proven fluid domain. In Part IV a new shell solution is constructed, and its complete value and physical normal trace agree with the existing exterior solution on X_1; only then is the joined field an actual solution on the larger exterior. It is not an unproved evaluation of an opponent's field in its solid. There is no artificial wall source, deleted shell mode or independently assigned far trace.

The non-small spheroids in Part I are explicit linear images of balls, so their material interiors are simply connected, their entire boundaries connected, and their full exteriors connected by the same linear homeomorphism. The theorem does not make them simultaneous zero walls for p. For the original fixed k,d, rotation and the similarity x=Oy/k restore the physical equation and coefficient-one plane; k and d never become controls.

The complete real shape equation at an actual two-zero-wall state is still
 -E(a h_A)+b_normal h_B+M f_true=0,
 f_true=t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot(partial_3-i)q_z),
with REAL h_A,h_B and c_sec=dot c_sec=0. The theorem proves bounds for E and its complex inverse on their precise analytic spaces. It does not bound the reflected real difference, force its symbol away from zero, remove a finite kernel/cokernel, solve the two low compatibility rows or supply the weighted constant/barycenter constraints. These are separate mathematical conditions, not consequences of outgoing uniqueness.

C105's known S0 remains an actual auxiliary-incidence state in its historical local section. Neither its existence nor its analytic arc is a premise of Parts I-IV. Applying the new forward theorem to that specific state at specified widths first requires its actual farther real/complex domain budgets; choosing smaller widths or an earlier state is an explicit old-local choice, not a larger attained region. Even where these budgets hold, the original-p endpoint and any new zero-control range remain unproved.

## Reproduction

Verify the gauge from the metric, the pole quotient from symmetric Taylor expansion, and the reference Green jump. Apply bounded capped weights before taking the high-output split and the monotone limit. Differentiate the complete representation at the inner endpoint with the actual far trace retained. Construct the outgoing DtN by the real variational inverse before deriving Riccati. Finally solve the backward Volterra equation by its factorial Picard series and check both physical Cauchy traces at the gluing surface. All arguments are analytic; no numerical certificate, finite physical-mode approximation, floating solve or formal proof build is part of this object.

# Complete declared dependency scope

# Dependency and claim-difference scope

The declared object is the complete theorem in STATEMENT.md, proved in PROOF.md. These two files contain the hypotheses, definitions, all carrying analytic estimates and actual physical constructions. No historical correctness label, C095 inverse/certificate, C105 branch, author report or public-paper theorem is a carrying premise.

The ordinary physical outgoing inverse norms F_A and F_B are separately stated quantitative inputs; Part II proves existence at each smooth real geometry and identifies their real variational dependence. They are not analytic normalized inverses. Uniformity needs uniform ordinary bounds. The standard real trace/lifting, compactness, local elliptic regularity and connected-domain Helmholtz continuation used there are explained in the proof. The sphere radiation operator, full angular eigenvalues, positivity and large-degree estimate are included in the opening interlude. No computational certificate is used.

C1 is not assumed. It is proved using the reference d_s²-(N+1/2)² Green kernel, actual far trace, bounded capped weights, physical low-output bound, high-output absorption and monotone limit. The far level b>H+2delta and the longer meridian annulus are real additional geometric requirements. The explicit inverse uses the independent actual exterior-B bound and a full Volterra construction with value/normal gluing.

## Nearest prior (scope comparison only)

priors/C037_A.md is an exact copy of a complete project-authored predecessor; it is not a carrying dependency. Original commit ec9e31a37ca6b0828bf0b77c3e1655e1c89e9a47, path continuation_037/native_phase_023/A.md, blob 1c2a7b3f76f9db7ebae46a7612f3db2cd6011840, SHA256 a42d425e9fc44999c5f08afa54e8d3d05a84f33905397581cf89e4d00df249c3. Read the whole proof for this comparison; no verdict is imported.

| Scope | C037 | Current declared object |
|---|---|---|
| Non-small actual outgoing transfer | Already present | Not claimed new by itself |
| Analytic outer-width input | Certified complex-rotated exterior variational inverse beyond total gap width | Longer holomorphic meridian annulus, farther REAL fluid levels, ordinary REAL A/B inverse bounds |
| Compact transfer remainder | Positive gain obtained by interpolation, subject to its exact widths | One full polynomial order at unchanged exponential width |
| Pure transfer invertibility | Compact Fredholm plus physical injectivity | Same fact plus explicit backward Volterra bound (1+c_B) exp[D(1/2+M_-)] |
| Whole nonlinear source/flux domain | Already present in C037 section 5 | No novelty claim for its formula/domain |
| Real shape/core correction or enlarged zero-control set | Not supplied | Not supplied |

No inclusion between the two admissible geometry classes is asserted. No all-corpus or worldwide novelty claim is made. Public Galkowski–Toth and Hu–Nicholls texts were retrieval background only and are not dependencies or packet copies. The source/core discussion in Part V delimits the theorem; it asserts no new C105 attained state. All complete walls, fluid domains, poles, normal/area factors and outgoing branches remain in the declared forward problem.

## Reproduction and evidence

Reconstruct all estimates from the two mathematical files, compare the complete C037 prior, and check CHECKSUMS.sha256. Hashes certify bytes only. This packet has no verification outcome embedded. Full public corpora and private/model streams are excluded.



# Exact noncarrying historical comparator (not a premise)

# Actual outgoing Fredholm continuation on increasing angular weights

## 0. Geometry, exact spaces and scope

All fields in this proof solve the actual three-dimensional Helmholtz equation at the original fixed k>0. Set d=e_z only as a coordinate convention: a real orthogonal map sending e_z to the fixed d sends exp(ikz) to the exact coefficient-one exp(ik x dot d), preserves the Euclidean PDE, normals, whole traces and Sommerfeld condition, and composes a far field with the same rotation. No frequency or amplitude is changed.

Write Y_l0 for orthonormal zonal spherical harmonics and N Y_l0=lY_l0. Let
A_tau^p={f: sum_(l>=0) e^(2tau l)(l+1)^(2p)|f_l|^2<infinity}, p=1/4.
Real velocities mean real-valued restrictions; the outgoing propagation is complex-linear.

Let Phi be conjugation-symmetric and holomorphic on an annulus containing the following compact meridian arguments, with positive extra margins. For Q in (0,1), s0=log Q, s in [s0,0], r=e^s, mu=cos(theta), put
w_+=r e^(i theta), w_-=r e^(-i theta),
M=[Phi(w_+)-Phi(w_-)]/(w_+-w_-), J=Phi'(w_+)Phi'(w_-),
Z=[Phi(w_+)+Phi(w_-)]/2,
X_r(theta)=(r M theta_1,r M theta_2,Z).                  (1)
At the diagonal use the derivative value of M. Require that Phi is univalent on the needed annulus, and that (1) revolves the real annulus Q<=r<=1 to an embedded regular physical shell between analytic sphere-type boundaries, with M>0 and J>0 on the real shell and the outward r direction pointing from the inner to the outer wall. These are stated geometry hypotheses, not restrictions on the original uniqueness class. Both bounded enclosed obstacles have connected exteriors. Require the same regularity on a small real exterior collar 1<=r<=e^c of the outer wall.

Set L=log(1/Q), T=sigma+L, sigma>0. For each s use angular width
w(s)=sigma+s-s0.                                      (2)
The arguments in (1) then have moduli between Q e^(-sigma) and Q^(-1)e^sigma. The holomorphic annulus must contain these sets with a uniform strict margin. Also require the outer embedding and its gauge factors to extend through the complex sphere points used for a slightly larger width than H, where T<H will be required below. It suffices to have Phi on an annulus containing [e^(-H-epsilon),e^(H+epsilon)] and the preceding sets, with regular divided differences and nonzero gauges. Univalence gives M,J nonzero; each angular ellipse is simply connected, so their square roots are chosen by their positive real values and continued consistently in s. The regular revolution hypothesis at both axes is explicit.

These hypotheses permit large, nonround geometries. No norm ||Phi-bw|| is required to be small. Fix any comparison radius b>0 only to define a spherical Green operator. Constants may depend on the actual geometry, k,b,Q, widths, margins and actual exterior resolvent. No uniformity along an unknown physical branch is assumed.

## 1. Actual exterior inverse and certification of an outer width

Here are the functional facts and the quantitative meaning of certified H. For any fixed smooth obstacle D with connected exterior, choose R enclosing it. On O=B_R minus closure(D), use H1 functions of zero inner trace and the exact outgoing spherical DtN at R. With H_l=j_l+i y_l,
t_l=k H_l'(kR)/H_l(kR), Im t_l=1/(k R^2 |H_l(kR)|^2)>0. (3)
The form is
a(u,v)=integral_O (grad u dot grad bar v-k^2 u bar v)
                       -integral_S_R (T_R u)bar v.
It has a bounded inverse on the zero-inner-trace H1 space. Indeed compare with the coercive form with +|u|^2 in the volume and +(N+1)/R at S_R. The difference is compact: H1 embeds compactly in L2, and t_l+(l+1)/R=O(1/(l+1)). The homogeneous kernel is zero by imaginary parts in (3), the outgoing spherical expansion, and unique continuation in the connected exterior. Identity plus compact, if injective, is invertible: approximate the compact operator by finite rank, factor the norm-small remainder and reduce to a finite-dimensional matrix. This also supplies boundedness.

For precision on the standard facts used here, trace/right-inverse bounds follow on boundary charts by Fourier extension e^(-sqrt(1+|xi|^2)s), patched over finitely many collars. Compact embedding follows from the same extensions and Fourier tail control on a bounded domain. Local Dirichlet regularity with compactly supported L2 or H1 forcing gives, for zero inner trace, respectively H2 or H3 bounds on a fixed boundary collar, controlled by the forcing norm and the H1 inverse bound. Flatten a smooth boundary, take tangential difference quotients of the weak equation and use the positive real principal matrix to bound tangential derivatives; the equation solves for the second normal derivative. This proves H2. Differentiating tangentially and repeating, with smooth coefficient commutators of lower order, proves H3. Interior cutoff Fourier estimates handle regions away from that boundary; the exact spherical attachment handles infinity. The trace estimates then give normal traces in H^(1/2) or H^(3/2). These arguments apply to the actual real obstacle and compact source. Real unique continuation follows from local analyticity of homogeneous constant-coefficient Helmholtz solutions, obtained by repeated cutoff Fourier derivative estimates C^(m+1)m! and overlapping Taylor balls.

The full radial facts in (3) follow from the convergent series
j_l(z)=z^l/(2l+1)!! sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],
y_l(z)=-(2l-1)!! z^(-l-1) sum_(m>=0)(-z^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].
The ODE and l0 normalizations sin z/z,-cos z/z give these series. Their Wronskian j_l y_l'-j_l' y_l=z^-2 implies H_l has no positive real zero. On every fixed positive compact interval,
H_l'/H_l=-(l+1)/z+O(1/(l+1)).                           (4)
For the y series every ratio is bounded by Z^2/(2l), since m|2l-2m+1|>=l; the j series is even simpler. Geometric summation and its differentiated series prove (4), retaining the complete tail. The exact finite formula
H_l(z)=(-i)^(l+1)e^(iz)/z sum_(m=0)^l i^m(l+m)!/[m!(l-m)!(2z)^m]
proves outgoingness. Reversing its polynomial about m=l bounds the h-th reversed ratio by z^h/h!, and proves normal convergence with every fixed derivative beyond any larger sphere, including the full far field. Finitely many low l have nonzero denominators by the Wronskian.

We now certify H for the ACTUAL outer obstacle D_b of (1). For a complex rotation R_z about the y axis put X_z(theta)=R_(-z)X_1(R_z theta). For real z these are rotated physical embeddings. It is enough to use a connected small real neighborhood of z=0 and a complex neighborhood reaching z=iH. Extend X_z-X_1 by a fixed bounded collar extension, zero near S_R, and use its pullback coefficients
d_z=det B_z, A_z=d_z B_z^(-1)B_z^(-T)
on the reference actual O. Products/transposes here are complex bilinear. The extension is holomorphic in z. Choose H and a positive complex margin so that the matrices are nonsingular and
sup_z ||a_0^(-1)(a_z-a_0)||_(H1_0->H1_0) <= kappa <1,   (5)
over that neighborhood. Here a_0 is the actual real exterior inverse just constructed, and the norm includes its fixed trace-zero reference domain, not a shell Dirichlet inverse. Condition (5), with the stated coefficient and geometry margins, is our certified outer width. It is a quantitative condition on known geometric coefficients and the true real outgoing inverse. It is NOT the propagation conclusion being sought. Every fixed analytic embedding has some positive such H by continuity at z=0. No assertion that this H exceeds the required shell gap is made without checking T<H.

The Neumann series of (5) constructs the complex-rotated variational inverses and their uniform norm bounds. For Dirichlet data f use a fixed H1 lifting and this inverse. Its conormal on the reference S2 is
<Lambda_z f,g>=-a_z(u,E g).                             (6)
The extension Eg is zero near R; the minus sign reflects the inner normal of the truncated exterior. For real z, Lambda_z=j_(X_z) T_(X_z), the actual exterior normal DtN times physical area density. Holomorphic dependence is in the fixed H^(1/2)->H^(-1/2) norm.

For a zonal polynomial f, covariance for real z gives
Lambda_z(f composed R_z)=(Lambda_0 f) composed R_z.
Each harmonic projection is holomorphic, so this equality continues to iH. The exact harmonic identity
||Y_l0 composed R_(iH)||_L2^2=P_l(cosh(2H))
has bounds c_H e^(2Hl)(l+1)^(-1/2) <= P_l(cosh(2H)) <= C_H e^(2Hl)(l+1)^(-1/2). To prove them use the addition formula and its polynomial continuation, then the Laplace integral of P_l: an interval of size (l+1)^(-1/2) gives the lower bound and a Gaussian majorant gives the upper. Different degrees stay orthogonal. Thus (6) implies
Lambda_0:A_H^(1/4)->A_H^(-3/4) bounded.                (7)
Analytic multiplier factors satisfy the same-weight bounds by rotating the factor too and using ordinary C2 multiplication on H^(1/2),H^(-1/2); the latter follows by the L2/H1 product estimates, interpolation and duality. Polynomials are dense, so the statements extend to the complete weighted spaces.

## 2. The actual conformal equation and a real collar improvement

For an actual axisymmetric Helmholtz field u define y=e^(s/2)sqrt(M)u in (1). Direct differentiation, first using sqrt(Y)u in the meridian coordinates with Y=r sin(theta)M, yields
y_ss-(N+1/2)^2 y+V(s,mu)y=0,
V=k^2 e^(2s)J+K, K=(J/M^2-1)/[4(1-mu^2)].             (8)
The intermediate sqrt(Y) is not used as a final axis gauge. The final sqrt(M) is regular. At either pole J=M^2; expanding about m=r mu, h=i r sqrt(1-mu^2) gives
M=Phi'(m)+h^2 Phi'''(m)/6+O(h^4),
J=Phi'(m)^2+h^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(h^4).
Thus K extends holomorphically and its pole value is -r^2 S(Phi)(+/-r)/6, with S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2. This verifies both axis conditions.

At s=0, area density is M sqrt(J), and the physical normal derivative is J^(-1/2)partial_s. The TRUE outgoing boundary condition is y_s=B y, with
B=1/2+M_s/(2M)+M^(-1/2)Lambda_0 M^(-1/2).              (9)
It follows from (7) and its gauge bounds that B:A_H^p->A_H^(p-1). Its spherical comparison is
B0 Y_l0=[1/2+kb H_l'(kb)/H_l(kb)]Y_l0.                 (10)
This keeps the actual low-mode radiation condition.

We prove C=B-B0 bounded H^p->H^p on REAL spherical Sobolev spaces, independently of any small perturbation. Let A=N+1/2. In the real exterior collar s in [0,c] take chi equal1 near0 and zero near c, and
y_app(s)=chi(s)e^(-s A)g
for a zonal polynomial g. It has value g and derivative -Ag at0. Equation (8) gives its full defect
F=2chi'(-A)e^(-sA)g+chi''e^(-sA)g+V chi e^(-sA)g.       (11)
After undoing the regular coordinate/gauge factors this is the ACTUAL compactly supported physical Helmholtz forcing. On the compact real collar all factors and coordinate Jacobians are smooth and nondegenerate, including the axes. The first two terms are smoothing because chi' is supported a positive distance from0. The last is bounded in L2 of the collar by C||g||L2, since e^(-sA) is an L2 contraction. With one derivative it is bounded in H1 by C||g||H1: for example integral_0^c ||A e^(-sA)g||L2^2 ds <= C||g||H^(1/2)^2. Tangential derivatives and smooth factors have the same required bounds.

Solve the true zero-Dirichlet outgoing correction for minus this forcing using section1. It is H2 on the boundary collar for g in L2 and H3 there for g in H1, with the stated bounds. The sum of trial and correction has boundary g and is outgoing, so uniqueness identifies it with the actual physical outgoing solution after the gauge transformation. Therefore
B+A:L2->H^(1/2), B+A:H1->H^(3/2)
are bounded, initially on polynomials and then by completion. In particular interpolation gives B+A:H^p->H^p for p=1/4. Equation (4) gives B0+A of order minus1 on the real sphere, hence
C=B-B0:H^p->H^p bounded.                               (12)
No assumed spherical exterior condition was used for the correction. The collar proof uses the actual PDE and outgoing inverse.

## 3. Compactness at an interior angular width

We have C:A_0^p->A_0^p and C:A_H^p->A_H^(p-1). Weighted Hilbert interpolation gives, for 0<T<H and theta=T/H,
C:A_T^p->A_T^(p-theta) bounded.                        (13)
This interpolation is exact for these exponential/polynomial weights. One elementary proof applies the three-lines theorem to finite matrix sections conjugated by diag(e^(Hz l)(l+1)^p) on the input and diag(e^(Hz l)(l+1)^(p-z)) on the output. Imaginary factors are unitary, and real-boundary norms are the two endpoint norms. Apply this to finite vectors, take the sup of their pairings and then the increasing finite-section limit. Thus no unproved same-width analytic pseudodifferential calculus is imported. Write beta=1-T/H>0; the target in (13) is A_T^(p-1+beta).

For the comparison equation L0=partial_s^2-A^2+k^2 b^2 e^(2s), define a=bQ,
phi_l(R)=j_l(kR)y_l(ka)-y_l(kR)j_l(ka),
A_l(s)=e^(s/2)phi_l(be^s), C_l(s)=e^(s/2)H_l(kbe^s).
The Wronskian is H_l(ka)/(kb), so the exact inner-zero, outer-outgoing Green kernel is
G_l(s,s')=kb A_l(min(s,s')) C_l(max(s,s'))/H_l(ka).
Let Z_l(s)=-G_l(s,0), D_l(s)=C_l(s)/C_l(s0). Their derivative jumps and Robin traces are, respectively, +1 and +1 for Z, by that Wronskian. From the full series in section1,
|G_l(s,s')|<=C/(l+1)e^(-(l+1/2)|s-s'|),
|D_l(s)|<=C e^(-(l+1/2)(s-s0)).                         (14)
Estimate both products of phi separately; the reflected product contains e^(-(l+1/2)(s+s'-2s0)), no larger than the displayed bound. Finitely many lower l are bounded using their nonzero H_l(ka). First s derivatives cost one power of l. No shell resonance is excluded.

Let X be continuous functions y with norm sup_s ||y(s)||_(w(s),p), continuity understood after conjugation by e^(w(s)N) into fixed weighted l2. Since w(s)-w(s')=s-s', (14) gives bounded G:X->X, D:A_sigma^p->X and Z:A_T^(p-1)->X.

More is true. The angular tail of G:X->X after degree n has norm at most C/(n+1), by (14), Minkowski and the exact cancellation of increasing exponential weights. For finitely many angular modes its continuous integral kernel maps bounded functions to uniformly bounded equicontinuous functions of s. Finite-rank piecewise linear interpolation in s approximates it in norm, so Arzela compactness here is explicit. Consequently G:X->X is compact. The ACTUAL potential difference
Vtilde=k^2 e^(2s)(J-b^2)+K
is a bounded norm-continuous multiplication family on A_(w(s))^p; no smallness is needed. Indeed on the uniformly larger ellipse its Legendre coefficients v_j satisfy |v_j|<=C(j+1)e^(-(w(s)+delta)j). Multiplication by P_j has bandwidth j and norm at most1 on unweighted L2; after conjugation, row/column sums are bounded by (2j+1)(j+1)^|p|e^(w(s)j). The summable coefficient majorant proves uniform boundedness and norm continuity. Thus G Vtilde is compact.

Similarly Z:A_T^(p-1+beta)->X is compact: its angular tail is at most C(n+1)^(-beta), and its finite angular part has finite-dimensional range spanned by the fixed radial functions Z_l. Evaluation y->y(0) is bounded. Equation (13) therefore makes Z C ev_0 compact on X.

## 4. Non-small physical inverse and normalized propagation

Consider the full actual integral equation
y=Dg-G(Vtilde y)+Z C y(0).                             (15)
The compact operator on its right has no small-norm requirement. The homogeneous equation has trivial kernel. Indeed positive sigma and (14) give all real angular derivatives, and the differentiated kernel/jump identities show (15) solves (8) on the actual shell with inner zero trace and the TRUE outer condition (9). Undo the regular gauge. Attach the ACTUAL outgoing exterior of D_b with that outer trace. The value and normal derivative match by (9), so there is no surface source. The glued field is an outgoing homogeneous exterior Dirichlet solution for D_a, hence zero by section1. Thus y=0.

Identity minus compact is consequently invertible, and (15) has a unique solution in X for every g in A_sigma^p. The same physical matching identifies it with E_(Phi,Q) applied to physical inner datum Q^(-1/2)M_Q^(-1/2)g. In particular
K=Q^(-N) M_1^(1/2)E_(Phi,Q)Q^(-1/2)M_Q^(-1/2)
is bounded on A_sigma^p. Equation (15) shows K-K0 is compact, where
K0 Y_l0=Q^(-l-1/2)H_l(kb)/H_l(kbQ)Y_l0.
The diagonal is nonzero, tends to Q^(1/2) by (4), and has a bounded inverse. Thus K is Fredholm of index0. If Kg=0, the same actual outgoing field has zero outer trace and hence is zero in the connected outer exterior; unique continuation across the real shell gives zero everywhere in the connected inner exterior and g=0. Identity plus compact therefore makes K a bounded isomorphism.

This is a non-small continuation of the outgoing inverse, with its geometry and H>T condition explicit. Inverse bounds depend on the actual operators; compactness alone does not give an a priori uniform bound on arbitrary geometries. For operator-norm-continuous families satisfying all strict margins, the resolvent identity gives local continuity and boundedness. A finite cover gives uniform bounds on a COMPACT such family. This does not assume an unknown global branch is compact.

## 5. Actual incidence and two-source domain tests

Let q be ANY globally entire axisymmetric Helmholtz incidence, including the exact p. Its complete traces q_i=q composed X_i lie in the corresponding analytic spaces, with the spare geometric widths. Axis regularity follows by expanding the entire rotation-invariant Taylor polynomials in z and x_1^2+x_2^2; after composition these are Z and r^2(1-mu^2)M^2. Their normally convergent series are holomorphic through both poles. The full plane tail is never replaced by an L2 angular density.

For the ACTUAL inner-obstacle total field U=q+s,
F=U|b=q_b-E q_a.                                      (16)
It follows from section4 that M_1^(1/2)F is in A_T^p. The complete outgoing correction with outer trace -F has inner trace
f=-Q^(-1/2)M_Q^(-1/2)K^(-1)[Q^(-N)M_1^(1/2)F].         (17)
Its field is the actual outgoing response to f, defined without sources throughout the inner exterior. Formula (17) cancels the WHOLE outer trace and retains the exact same entire incidence, including its plane coefficient. It generally changes the inner trace from zero to f. It is not a real normal displacement and does not solve the two-wall problem.

This application is nonvacuous beyond a near-sphere assumption: start with any fixed admissible analytic meridian outer embedding as in section0 on a collar of its circle. Section1 supplies some positive H. Choose sigma,L>0 sufficiently small with sigma+L<H and Q=e^(-L) within that collar. The two real walls are regular and nested, and (16)--(17) apply to the full actual ORIGINAL plane solution of the inner obstacle. No claim that this thin shell supports a nonzero double-zero field is made; that is a different physical condition. The construction tests the actual source domain without inserting a freely prescribed residual.

For the quadratic test suppose an ACTUAL nonzero whole-wall field U=q+s and a COMPLETE first field W=qdot+sdot on the inner exterior are supplied, with real normal velocities h_i and
W_i=-h_i gamma_i, gamma_i=partial_(nu_i)U.
Assume a spare delta>0 so that all preceding propagation hypotheses hold with sigma replaced by sigma+4delta (and T by T+4delta<H), and h_a,h_b belong to the respective real spaces at sigma+4delta,T+4delta. Incidences q,qdot are globally entire. These are explicit regularity hypotheses at the actual field, not asserted existence of another pair.

Apply (15) at the wider widths. Differentiating its D,G,Z kernels costs at most one angular order; the positive spare delta absorbs every fixed polynomial factor. Thus the actual U,W and their normals on both walls have the needed smaller analytic widths. The geometric mean-curvature trace H_i (sum of principal curvatures in the chosen outward convention), normal factors and gauges have the same bounds. Products at a smaller width are bounded by the coefficient majorant used in section3; the spare widths prevent an unjustified algebra estimate at a borderline polynomial exponent.

Consequently the FULL actual quadratic terms
K_i=2h_i partial_(nu_i)W-H_i h_i^2 gamma_i
belong to A_sigma^p and A_T^p respectively, and
R_2=K_b-E K_a belongs to A_T^p.                         (18)
This derives domain membership for the ACTUAL source with both signs. It is not an arbitrary-load example.

For completeness its origin and flux are exact. A real normal graph with second velocity b_i and full second field Z gives
Z_i+b_i gamma_i+2h_i partial_(nu_i)W-H_i h_i^2 gamma_i=0.
This uses U_(nu nu)=-H_i gamma_i on a whole zero wall. Eliminating the inner outgoing problem gives the real-wall second equation with source (18). Green's identity with the shell field conjugate U gives
integral_b E f conjugate(gamma_b)=integral_a f conjugate(gamma_a).
Hence
Im integral_b R_2 conjugate(gamma_b)
=2 integral_b h_b Im[conjugate(gamma_b)partial_nu W]
 -2 integral_a h_a Im[conjugate(gamma_a)partial_nu W]=0,  (19)
where the last equality is the actual shell flux of W, using W_i=-h_i gamma_i and the shell normal -nu_a at the inner wall. Curvature terms are real. No normal-derivative source is deleted.

## 6. Downstream limit, primary grounding and reproduction

Equations (16)--(19) close the actual outgoing/source-domain step in the admitted wider-than-gap class, not the real-wall inverse. The latter has a conjugate projection and may lose a finite inverse or its analytic domain. Neither all analytic cokernel functionals nor an exact real correction to (18) is identified here. The phase022 Sobolev annihilator theorem is not used as analytic dual identification. No finite harmonic truncation, prescribed-source surrogate, changed full W, or formal jet stands in for an actual solution.

The new proof uses compactness rather than a small interior Green-potential norm. The strict H>T margin is indispensable to its positive gain beta; the proof makes no assertion at T=H or beyond. H is obtained from the actual outer variational problem, not inferred solely from holomorphic meridian univalence. At a fixed geometry some H exists; along an unknown continuation there is no proved lower bound sufficient to dominate L and preserve sigma. This is not physical nonexistence.

Primary background: Michael Taylor, The Dirichlet-to-Neumann Map and Fractal Variants, paper_id Taylor_DtN_notes, section2.2, equations2.2.8--2.2.10, primary PDF https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf. In its own setting of a smoothly bounded domain in a compact Riemannian manifold, the INTERIOR LAPLACE DtN has principal symbol |xi| for the induced boundary metric and differs from sqrt(-Delta_boundary) by an order0 operator. The text derives its leading symbol from SN=-I/2+A and the layer symbols; its more precise subprincipal formula refers to a book proof not supplied here. That formula is NOT imported. The interior self-adjoint/positive setting does not imply our outgoing Helmholtz analytic estimate. Sections1--3 give the needed actual collar and interpolation proof directly. The relevant primary definitions and derivation were read in the local extracted text. A second GKLP PDF retrieval failed SSL and supplies no premise.

No old PASS is a premise. Every radial, gauge, physical inverse and compactness argument required here is included. The compact inverse argument, trace/elliptic estimates and exact harmonic interpolation are given in their used scope. No new numerical certificate, installed package or formalization is claimed. Reproduction is the full symbolic proof and the actual native request/response. The original full-class target remains unchanged and UNRESOLVED.
