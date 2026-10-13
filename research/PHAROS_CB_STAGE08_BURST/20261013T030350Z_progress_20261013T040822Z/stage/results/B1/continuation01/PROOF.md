# B1 continuation01 — full third-angle transport

Complete author candidate; no native acceptance or independent review. The original all-q body in ../PROOF.md is preserved. The direct human override and LIVE_STAGE.json were actually read: the old absolute stop is cancelled, with no replacement wallclock.

Let gamma(s), s in R/(L Z), parametrize the exposed closed transverse curve by arclength. If nu_i are the two original exterior normals and alpha is the common-fluid sector angle, take the periodic normal frame e2=nu1 and e1=(nu2+cos(alpha)nu1)/sin(alpha). Thus the two tangent rays are v1=(1,0), v2=(cos(alpha),sin(alpha)), and their rotated normals are w1=(0,1), w2=(-sin(alpha),cos(alpha)); the actual exterior normals on the curve are w1 and -w2. In the tube gamma(s)+X e1(s)+Y e2(s), each ORIGINAL wall is y=t v_i+f_i(s,t)w_i, with f_i(s,0)=partial_t f_i(s,0)=0. Define

    gamma''=kappa1 e1+kappa2 e2,
    e1'=-kappa1 gamma'+tau e2,
    e2'=-kappa2 gamma'-tau e1.

This frame stays smooth even at a zero of curvature. Its twist tau need not equal Frenet torsion. All functions are smooth and periodic; no analytic wall assumption is made.

The wall-adapted periodic normal frame has curvature components kappa1,kappa2 and twist tau. Write rho=kappa1 X+kappa2 Y, J=-Y partial_X+X partial_Y, D=partial_s-tau J, beta=D rho, and h=1-rho. Conjugate only the actual one-sided jets by W=h^(1/2)U. The exact jet operator is

    Delta_perp W + D(h^(-2)D W) + V W = 0,
    V = k^2 + |kappa|^2/(4h^2) + D beta/(2h^3) + 5 beta^2/(4h^4).

For q=3 put n in 3N, H_n=Im(X+iY)^n, W_n=A(s)H_n, and write each original wall graph f_i=b_i t^2+c_i t^3+d_i t^4+O(t^5). Put V0=k^2+|kappa|^2/4 and V1=(|kappa|^2 rho+D beta)/2. The complete PDE pieces needed through the first resonance are

    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-(D^2+V0)(A H_n),
    Delta_perp W_(n+3)=-(D^2+V0)W_(n+1)
                         -2 rho D^2(AH_n)-2 beta D(AH_n)-V1 A H_n.

The first wall correction is exactly

    W_(n+1)=A S_n,
    S_n=-n b1 C_(n+1)+n(b1 cos alpha-b2)H_(n+1)/sin alpha.

The second section also enters the final wall shifts. Its full twist-dependent polynomial and the complete scalar residual are derived below before the spectral assertions. No normal jet above degree four can enter the first q=3 resonance, by degree count.

## 1. Complete closed coefficient formulas

Write zeta=sin(alpha)=sqrt(3)/2, epsilon=cos(3alpha) in {+1,-1}, so cos(alpha)=-epsilon/2. All primes are arclength derivatives. Define geometry independent of the leading degree:

    K = -kappa1-2 epsilon zeta kappa2,
    T = kappa2-2 epsilon zeta kappa1,
    delta = 2(b2-epsilon b1)/zeta,
    e = b1+epsilon b2,
    P = K-delta,
    r1 = (b1 cos(alpha)-b2)/zeta,
    r2 = (b1-b2 cos(alpha))/zeta,
    Lambda = 24[(d2-epsilon d1)-(c2 r2-epsilon c1 r1)
                                      -(b2^3-epsilon b1^3)],
    F = delta'+tau(3T-8e),
    H = Lambda+3 zeta[8 tau e'-(K+delta)tau^2],
    C = (|kappa|^2 P+P''-delta'')/4-k^2 delta
                    -tau' T/4+4 tau e'+(delta-9K/4)tau^2.

Here K is a signed curvature combination, NOT the curvature magnitude, T is another curvature combination, and tau is wall-frame twist. For every n in 3N put nu_n=n+3/2 and g_n=(n+1)(n+2)/(3 zeta). The full candidate first-resonance equation is

    P A''+[P'+2 nu_n F]A'+[C+nu_n F'+g_n H]A=0.       (1.1)

In particular the full subprincipal coefficient is P'+(2n+3)F. If P is nowhere zero, the determinant of its actual periodic companion monodromy is

    det M_n = exp[-(2n+3) I],   I = integral_0^L F/P ds. (1.2)

If I=0, the positive periodic transformation

    y_n = sqrt(|P|) exp(nu_n phi) A,
    phi(s)=integral_0^s F/P dt,

gives

    y_n''+[Q+g_n H_star/P]y_n=0,                       (1.3)
    H_star = H-3 zeta F^2/P,
    Q = C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2).

No sign is inferred for P, H_star, Q or I. Sections 2--4 derive these formulas directly from every term of the first resonant graph identity. They reduce exactly to the accepted planar unmatched equation f240adcc527d81d1 when kappa1=-K, kappa2=tau=0. Sections 6--7 prove two explicit sufficient original-geometry subclasses, including comparison of different allowed leading degrees and the actual two-phase consumer.

## 2. Exact second section, including the twist correction

Put sigma=cos(n alpha), sigma_1=1, sigma_2=sigma, l=n+1, R^2=X^2+Y^2, H_j=Im(X+iY)^j and C_j=Re(X+iY)^j. The first section is

    S_n=-n b1 C_l+n r1 H_l,
    S_n(v_i)=-n sigma_i b_i,
    partial_wi S_n(v_i)=n l sigma_i r_i.

These identities follow from cos(alpha)=-epsilon/2 and the definitions of r1,r2. Define the full amplitude-dependent scalars

    J_A=A''+(V0-n^2 tau^2)A,
    Z_A=n(2 tau A'+tau' A),
    t_i=-n c_i-n(n+1)b_i r_i,
    T1=-epsilon(t2+t1/2)/zeta,
    T2=epsilon(t1+t2/2)/zeta,
    T_n=t1 C_(n+2)+T1 H_(n+2),
    E_n=R^2 C_n-C_(n+2)+2 epsilon zeta H_(n+2).

The complete section is

    W_(n+2)=-J_A R^2 H_n/[4(n+1)]
                    +A T_n+Z_A E_n/[4(n+1)].              (2.1)

Indeed its Laplacian is -J_A H_n+Z_A C_n. The polynomial E_n vanishes on both rays because cos(2alpha)=-1/2 and sin(2alpha)=-epsilon zeta. The exact wall values at this degree are sigma_i t_i A; the first radial particular term also has zero ray values. The homogeneous correction T_n attains the required values. The trace map at degree n+2 is invertible, so no additional amplitude is omitted.

The normal derivatives needed one degree later are

    partial_w1 E_n(v1)= 2 epsilon zeta(n+2),
    partial_w2 E_n(v2)=-2 epsilon zeta(n+2)sigma,
    partial_wi T_n(v_i)=(n+2)sigma_i Ti,
    partial_wi W_(n+2)(v_i)/sigma_i
      =-n J_A/[4(n+1)]+(n+2)Ti A
          +sign_i epsilon zeta(n+2)Z_A/[2(n+1)],           (2.2)

where sign_1=1 and sign_2=-1. Omitting E_n would lose the term that cancels most of the apparent quadratic dependence on n in the subprincipal coefficient.

## 3. All final wall shifts

Let B_i be the required value of W_(n+3)(v_i). The full degree-n+3 wall substitution is

    B_i=-n sigma_i d_i A-c_i A partial_wi S_n(v_i)
        -b_i partial_wi W_(n+2)(v_i)
        -(b_i^2/2)A partial_wi^2 S_n(v_i)
        -(b_i^3/6)A partial_wi^3 H_n(v_i).                (3.1)

The possible b_i c_i term multiplying partial_wi^2 H_n vanishes because that derivative is zero at both rays. Every other degree-n+3 composition is printed in (3.1). Harmonicity and homogeneity give

    partial_wi^2 S_n(v_i)=n^2(n+1)b_i sigma_i,
    partial_wi^3 H_n(v_i)=-n(n-1)(n-2)sigma_i.

Use (2.2) in (3.1), subtract epsilon times the first value from the second divided by sigma, and simplify. The exact result is

    B2/sigma-epsilon B1
      =n zeta delta J_A/[8(n+1)]-n Lambda A/24
                  +zeta(n+2)e Z_A/[2(n+1)].              (3.2)

Here is the full cubic-jet cancellation, which does not assume matching. Put E_c=c2 r2-epsilon c1 r1, E_3=b2^3-epsilon b1^3 and F_b=epsilon b1 r1^2-b2 r2^2. Direct expansion using zeta^2=3/4 gives 3F_b=-E_3. Also

    b2 T2-epsilon b1 T1=-epsilon r1 t1+r2 t2
                              =-n E_c+n(n+1)F_b.

The scalar A coefficient in the difference is therefore

    -n(d2-epsilon d1)-n(n+1)E_c
    -(n+2)[-n E_c+n(n+1)F_b]
    -n(n^2+3n-1)E_3/3
      =-n[(d2-epsilon d1)-E_c-E_3]=-n Lambda/24.

The radial H_n derivative gives the first term in (3.2); the two opposite derivatives of E_n give its last term. Thus both complete walls and all their relevant jets have been retained.

## 4. Full PDE residual and its resonant trace

For a degree-n+3 polynomial P define its resonant trace difference

    D_n(P)=P(v2)/sigma-epsilon P(v1).

For a linear polynomial aX+bY, define K(a,b)=-a-2epsilon zeta b and T(a,b)=b-2epsilon zeta a. A particular inverse of Delta_perp acting on (aX+bY)H_n is

    R^2[a H_(n+1)-b C_(n+1)]/[8(n+2)]
       +R^4[a H_(n-1)+b C_(n-1)]/[16(n+1)].              (4.1)

For (aX+bY)C_n a particular inverse is

    R^2[a C_(n+1)+b H_(n+1)]/[8(n+2)]
       +R^4[a C_(n-1)-b H_(n-1)]/[16(n+1)].              (4.2)

Their trace differences are respectively

    -n zeta K(a,b)/[16(n+1)(n+2)],
    (3n+4)zeta T(a,b)/[16(n+1)(n+2)].                   (4.3)

This follows by evaluating H_(n+1),H_(n-1) at the second ray as sigma zeta,-sigma zeta, and both cosine polynomials as sigma cos(alpha). In (4.3), cos(alpha)-epsilon=-2epsilon zeta^2. A harmonic polynomial of degree n+1 has the particular inverse R^2/[4(n+2)] times itself.

Write beta=beta1 X+beta2 Y and D beta=gamma1 X+gamma2 Y. The exact curvature contractions are

    K(beta)=K'+tau T,          T(beta)=T'-tau K,
    K(gamma)=K''+tau' T+2tau T'-tau^2 K.                  (4.4)

The source for Delta_perp W_(n+3) is the sum of the following three complete terms:

    -(D^2+V0)(A S_n),
    -{2rho A''+2beta A'
            +[(|kappa|^2/2-2n^2 tau^2)rho+(D beta)/2]A} H_n,
    +{4n tau rho A'+2n(tau' rho+tau beta)A} C_n.          (4.5)

Let N_n=8(n+1)(n+2)/(n zeta). The normalized trace difference of a particular solution for the first term in (4.5) is

    (n+1){delta A''+[2delta'+8(n+1)tau e]A'
      +[delta''+4(n+1)tau'e+8(n+1)tau e'
                         -(n+1)^2tau^2delta+V0 delta]A}. (4.6)

To verify (4.6), at harmonic degree l=n+1 one has

    D_n(S_n)=-n zeta delta/2,
    D_n(J S_n)=2n l zeta e,
    J^2 S_n=-l^2 S_n,
    D^2(A S_n)=A''S_n+2A'(S_n'-tau J S_n)
                    +A(S_n''-tau'J S_n-2tau J S_n'-l^2tau^2S_n).

These formulas include derivatives of the varying wall coefficients. Applying (4.3)--(4.4) to the last two terms in (4.5) gives their combined normalized trace difference

    K A''+[K'+3(2n+3)tau T]A'
     +{(|kappa|^2 K+K'')/4
          +(3n+17/4)tau'T+(3n+9/2)tau T'
          -(n^2+3n+17/4)tau^2 K}A.                       (4.7)

For an intermediate sign check, the H_n term alone is

    K A''+(K'+tau T)A'
      +[(|kappa|^2/4-n^2tau^2)K
                    +(K''+tau'T+2tau T'-tau^2K)/4]A,

and the C_n term alone is

    2(3n+4)tau T A'+(3n+4)[tau'T+tau T'-tau^2K]A.

At the resonant degree n+3, adding a harmonic polynomial adjusts the cosine coefficient but not D_n. Thus the final compatibility is exactly the sum of (4.6) and (4.7), minus N_n times (3.2). Its fully expanded zero-order coefficient is

    (|kappa|^2 P+K'')/4-k^2delta+(n+1)delta''+g_n Lambda
      +(3n+17/4)tau'T+(3n+9/2)tau T'
      -4(2n+3)tau'e+8(n+1)^2tau e'
      -(n^2+3n+17/4)tau^2K-(n^2+3n+1)tau^2delta.          (4.8)

The A'' coefficient is K-delta=P. The A' coefficient is

    K'+2(n+1)delta'+(2n+3)tau(3T-8e)=P'+2nu_n F.

Using nu_n^2=(n+1)(n+2)+1/4 and P''=K''-delta'', the coefficient (4.8) equals exactly C+nu_n F'+g_n H with the definitions in section 1. This proves (1.1), with no discarded curvature, twist, wall or frequency term.

In the angular-integral normalization of the preserved all-q body, the complete scalar residual is -epsilon n(n+3)zeta/[8(n+1)(n+2)] times (1.1). Thus its subprincipal coefficient in that normalization is this same factor times P'+(2n+3)F. The factor is nonzero and independent of s, so the monodromy is identical. Its leading coefficient agrees with the preserved all-q G_alpha formula because G_alpha=-epsilon zeta P.

## 5. Integrated transport and the common potential family

Assume only for this section that P is nowhere zero. Its sign is then constant on the closed loop. Divide (1.1) by P and use the companion state (A,A'). Its trace is -P'/P-2nu_n F/P. The determinant of the fundamental matrix solves the scalar equation given by that trace, proving (1.2), since the integral of (log|P|)' is zero.

In particular, two linearly independent real periodic amplitudes at the SAME degree force I=0 and in fact M_n=I_2. If I is nonzero, the periodic kernel has dimension at most one at each n. This alone does not compare two different degrees and does not exclude the actual two physical phases.

Let phi'=F/P. Substitute A=exp(-nu_n phi)b. The A' drift cancels and the exact equation for b is

    (P b')'+[C-F^2/(4P)+g_n(H-3zeta F^2/P)]b=0.          (5.1)

For direct checking, before using nu_n^2=3zeta g_n+1/4 the zeroth coefficient is C+g_n H-nu_n^2 F^2/P: the term nu_n F' is cancelled exactly by differentiating the gauge, including the P' contribution. Set y=sqrt(|P|)b. This gives (1.3) with

    W=H_star/P,
    H_star=Lambda+3zeta[8tau e'-(K+delta)tau^2-F^2/P],
    Q=|kappa|^2/4-k^2delta/P-K''/(4P)
           +(P'^2-F^2)/(4P^2)-tau'T/(4P)
           +4tau e'/P+(delta-9K/4)tau^2/P.                (5.2)

The latter formula is algebraically identical to section 1. It explicitly retains every curvature/twist derivative present in the full equation.

If I=0, phi and the positive gauge are periodic, giving one common periodic domain for all n. If I is nonzero, the correct endpoint condition is

    (y_n(L),y_n'(L))=exp(nu_n I)(y_n(0),y_n'(0)).         (5.3)

The corresponding scalar Hill monodromy has determinant one; its required eigenvalue is exp(nu_n I). Replacing (5.3) by periodic values is invalid. The original amplitude monodromy and this Hill monodromy give equivalent conditions because the full gauge endpoint change is included. I is therefore an actual integrated coefficient invariant of the scalar equation in the periodic wall frame, not a normal-frame holonomy condition.

More precisely, a further periodic nonzero real scalar gauge of the amplitude changes the divided subprincipal coefficient by a logarithmic derivative with zero period; its integrated value stays (2n+3)I. The same physical equation in a nonperiodic normal frame must be supplied with that frame's endpoint transition, exactly as in the preserved all-q body.

## 6. Quantified original-geometry exclusion by periodic comparison

Here is a complete candidate subclass statement. Fix k>0 and d before choosing the original obstacles. Let both original exterior Dirichlet scattering problems and the complete complex FF4 data have the fixed problem's hypotheses: U_j=exp(ik d.x)+s_j, (Delta+k^2)U_j=0 in the connected own exterior G_j, U_j=0 on the entire original wall Gamma_j, and s_j outgoing. Assume the two original walls have an entire smooth exposed closed transverse intersection C of length L with constant common-fluid sector angle alpha in {pi/3,2pi/3}. Use the periodic wall frame and actual fiber graphs of the introduction. No planarity, nonvanishing curvature magnitude, zero twist, analytic wall, material nonresonance, or restriction on higher wall jets is assumed.

Compute P,I,Q,W from the actual geometry by sections 1 and 5. Suppose

    P is nowhere zero,
    I=0,
    Q(s)<mu0=(2pi/L)^2 for every s,
    W(s)<=0 for every s,
    either W is not identically zero, or integral_0^L Q ds>0. (6.1)

Then the two complete complex far fields are different. In particular one may impose the simpler sufficient hypotheses P>0, I=0, Q<mu0, integral Q>0, and H_star<=0. These are explicit additional conditions on the original geometry and fixed k; no condition in (6.1) is claimed to follow from CB topology.

### All-degree comparison proof

For every n in 3N let K_n be the real periodic kernel of y''+(Q+g_n W)y=0. The potentials are strictly below mu0, uniformly in n. Any nonzero real periodic solution has only simple zeros: a double zero makes the integral initial-value equation force the solution to vanish, first on a sufficiently short interval and then everywhere. Accumulation of zeros would give a double zero. If there are zeros, their number on a period is even, so some consecutive nodal interval has length ell<=L/2. Multiplying by y and integrating on that interval gives

    integral |y'|^2 = integral (Q+g_n W)y^2 < mu0 integral y^2.

On the same interval the elementary Dirichlet inequality is

    integral [y'^2-(pi/ell)^2 y^2]
      =integral sin^2(pi t/ell)[(y/sin(pi t/ell))']^2>=0.

It follows by integration by parts; the quotient has finite smooth limits at the endpoints because y vanishes there. Since (pi/ell)^2>=mu0, this is a contradiction. Every nonzero real periodic solution therefore has one strict sign. Two independent periodic solutions would admit a nonzero combination vanishing at any selected point. Thus dim_R K_n<=1.

If W<=0 is not identically zero and m<n both have positive generators y_m,y_n, then

    (y_m' y_n-y_m y_n')'=(g_n-g_m)W y_m y_n.

The full-period integral on the left vanishes. The integral on the right is strictly negative, because g_n>g_m and W is negative on an open interval. This is impossible. At most one admissible degree has any nonzero kernel.

If W is identically zero, a positive periodic generator would satisfy

    integral Q = -integral [(log y)']^2 <=0,

contradicting the remaining hypothesis in (6.1). In this case no degree has a nonzero kernel. Hence in all cases

    sum_(n in 3N) dim_R K_n <= 1.                        (6.2)

The transformations from A to y are positive, real and periodic, although generally dependent on n. They preserve each kernel dimension and constant complex phase. This proves a comparison across every admissible leading degree, not merely at the first degree observed for the complex field.

### Actual physical two-phase consumer

Under hypothetical equal FF4 data, exterior uniqueness and interior continuation make U_1=U_2 on the unbounded common exterior E. At every transverse exposed point, the local common-fluid quadrant lies in E. Taking actual one-sided derivative limits gives a common full jet and both original zero-wall identities. Smooth jet extensions are only bookkeeping; they are not Helmholtz solutions in material.

For every constant phase theta, Im(exp(-i theta)U_j(rd))=sin(kr-theta)+O(r^-1). It is nonzero on an unbounded sequence. Hence every nonzero real linear combination of Re U and Im U is a nonzero real solution in the connected own exterior and on each fluid open set. Its full boundary jet has finite order at each smooth Dirichlet wall point, by the local proof recorded in section 9 below.

It follows that every nonzero member of the two-dimensional real space V=span_R{Re U,Im U} has a least normal section that is not identically zero along C. The leading section is harmonic and zero on both tangent rays, so it is A H_n for n in 3N. Sections 2--4 then apply to this real solution, with its OWN n. Equivalently, the decreasing normal-order filtration of V has total dimension two and injects its degree-n graded quotient into the corresponding real periodic amplitude kernel. Thus

    2 <= sum_(n in 3N) dim_R K_n,

contradicting (6.2). Concretely, if the complex leading amplitude has a one-dimensional real kernel, constant real phase rotation makes it real; the other physical phase remains nonzero by the original unit plane and has a higher finite leading degree. That higher degree is precisely the second origin excluded by the comparison. No hidden common-fluid equality, arbitrary density, or disappearance of a later resonant amplitude has been assumed.

## 7. A second explicit subclass allowing nonzero drift

The zero-period assumption is not necessary for a stronger energy criterion. Keep only P nowhere zero and define

    a=I/L,
    R_*=W+3zeta a^2,
    Q_*=Q+a^2/4,
    V_3=Q_*+g_3 R_*,       g_3=20/(3zeta).              (7.1)

Suppose the actual original geometry satisfies

    R_*<=0,  V_3<=0 everywhere,
    and at least one of R_*,V_3 is not identically zero.   (7.2)

Then the same original-pair far-field exclusion holds, with no assumption I=0, no sign assumption on P beyond being nowhere zero, and no periodic spectral-gap assumption on Q.

To prove it, write phi0(s)=phi(s)-as, which is periodic. The positive periodic change

    z_n=sqrt(|P|) exp(nu_n phi0) A

is legal for every n. Since y_n=exp(nu_n as)z_n, equation (1.3) becomes

    z_n''+2nu_n a z_n'+[Q_*+g_n R_*]z_n=0.             (7.3)

For a real periodic z_n, integration after multiplication by z_n gives the exact energy identity

    integral |z_n'|^2=integral [Q_*+g_n R_*]z_n^2,      (7.4)

because the constant-drift term has zero full-period integral. Since n>=3 and g_n increases, its potential is V_3+(g_n-g_3)R_*<=0.

If V_3 is nonzero somewhere, it is strictly negative on an open interval. Equation (7.4) forces z_n to be constant and then zero, for every n. If V_3 is identically zero, (7.2) says R_* is negative on some open interval. For every n>3 the same argument gives zero kernel. For n=3, (7.4) forces constants; these indeed form exactly a one-dimensional kernel of (7.3). Thus again the total real kernel dimension over all n is at most one. Apply the same actual two-phase consumer as section 6.

Within the stated exposed third-angle class, the strict conditions R_*<0 and V_3<0 everywhere are stable under sufficiently small changes of the coefficient functions with P bounded away from zero. In geometric terms, the displayed formulas show continuity under C^2 changes of the curvature components and quadratic wall coefficients, C^1 changes of twist, and uniform changes of cubic/fourth wall coefficients, on a fixed periodic parametrization (or after a smooth common reparametrization). This is an explicit strong subclass and an all-degree bound. It is not a claim that arbitrary physical same-data geometry obeys (7.2), and no new physical pair is constructed or searched for.

## 8. A twist-permitting transparent specialization

For an original pair with delta=0 and e=3T/8, F=0 identically even when tau is not zero. Thus I=0, P=K, and the complete first resonance is already self-adjoint. Its common potentials are

    Q=|kappa|^2/4-(log|K|)''/4
                      -tau'T/(4K)+3tau T'/(2K)-9tau^2/4,
    W=[Lambda+3zeta(3tau T'-K tau^2)]/K.                (8.1)

Whenever K is nowhere zero and these actual functions satisfy (6.1), the original pair is excluded. Both curvature components, their longitudinal variation, and the wall-frame twist remain in (8.1). This is a quantified curved/twisted geometry condition, not an inference of sign from connected boundaries. The full criterion (6.1) does not require this specialization.

At kappa1=-K, kappa2=tau=0, section 1 gives exactly the accepted planar unmatched equation f240adcc527d81d1 and its potential transformation. This is the already accepted comparison scope; the new candidate content is the complete second curvature and twist extension, the undivided subprincipal invariant, and the additional nonzero-drift energy criterion. No novelty claim against unread literature is made.

## 9. Physical entrance and finite boundary order, with no planar hypothesis

The following local argument is reproduced from the fully read carrying proof of accepted f240adcc527d81d1, Sections 1--2. Its geometry is an arbitrary smooth graph domain; planarity of the intersection was used only later in that source. It is included here so that the new physical consumer does not silently import a planar-only statement as a general predecessor.

The standard PDE inputs are exterior Rellich uniqueness outside a containing ball, interior analyticity/continuation of Helmholtz solutions, and smooth up-to-wall regularity for an existing smooth zero-Dirichlet solution. Their exact specializations and source identities are recorded in the source ledger. The boundary regularity estimate includes an L2 term and does not assert an inverse at a material eigenvalue.

For completeness, consider a real harmonic function v in a smooth one-sided graph domain Omega={z_N>f(z')} near zero, smooth up to and zero on the graph, and nonzero on every interior open set. Normalize f(0)=Df(0)=0 and bound |D^2 f| by M. With an interior center y, Z=z-y, and w=t^2-|Z|^2, integrate on Omega intersect B_t(y):

    H_y(t)=integral v^2 w,
    I_y(t)=integral |grad v|^2 w^2,
    J_y(t)=integral (Z.grad v)^2 w.

Integration of div(v grad v w^2), div(Z v^2 w), and the Rellich vector field |grad v|^2 Z-2(Z.grad v)grad v gives, respectively,

    I_y=4 integral v(Z.grad v)w,
    H_y'=(N+2)H_y/t+I_y/(2t),
    t I_y'=(N+2)I_y+8J_y+B_y,
    B_y=integral_(graph intersect B_t(y)) (Z.nu)|grad v|^2 w^2.

All spherical boundary weights vanish and v is zero on the graph. The graph trace of the Rellich vector field is -(Z.nu)|grad v|^2. These facts fix the displayed signs. Cauchy--Schwarz gives I_y^2<=16H_y J_y. Consequently I_y/H_y is nondecreasing whenever Z.nu>=0, and log H_y(t) is convex in log t.

Choose A0>M+1. For a sufficiently small r, put a0=A0 r^2 and y=a0 e_N. On the graph inside B_r(0),

    (z-y).nu=[z'.Df(z')-f(z')+a0]/sqrt(1+|Df(z')|^2)>=0.

Set G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|z|^2). The positive spherical weights compare at

    t1=r/4-a0,  t2=r/2+a0,  t3=r-a0,
    H_y(t1)<=G(r/4),  H_y(t2)>=G(r/2),  H_y(t3)<=G(r).

For example (t^2-|z-y|^2)_+<=((t+a0)^2-|z|^2)_+; interchanging centers gives the opposite comparison. All balls used lie within the region with nonnegative graph contribution. Convexity therefore yields

    log[G(r/2)/G(r/4)]
      <= {log[(1/2+A0 r)/(1/4-A0 r)]
           /log[(1-A0 r)/(1/2+A0 r)]} log[G(r)/G(r/2)].

The factor in braces is 1+O(r), uniformly for small r. Iterating over r_j=2^(-j)r0 multiplies factors with summable errors, hence bounds every successive logarithmic ratio. Thus G(r)>=c r^N0 for some finite N0 and c>0, first on dyadic radii and then on all small radii by monotonicity. A zero Taylor jet would instead give G(r)=O(r^M0) for every M0, a contradiction. The integration identities hold for regular radii and extend in integrated form by absolute continuity.

For a real Helmholtz solution u in dimension three, exp(kt)u(z) is harmonic in one higher dimension and has the same zero-Dirichlet graph, extended independently of t. A zero full jet of u would give a zero full jet of its lift. This proves the finite boundary-order assertion used in section 6 for arbitrary original smooth walls.

Equal FF4 data make the outgoing difference O(r^-2) outside a ball containing both obstacles; its squared sphere integral tends to zero, so Rellich uniqueness and interior continuation give equality in E. A transverse exposed point has a connected sufficiently small common exterior quadrant after smooth straightening by the two defining functions. Exposure makes this quadrant a part of E. Own-wall smoothness then identifies the full common jet at C and permits differentiation of the original PDE from its true side. No extension into material or hidden fluid is needed.

Finally, in a periodic wall frame the exact Fermi metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2.

The dual longitudinal derivative is D=partial_s-tau J. Its volume factor is h, and the scalar Laplacian is Delta_perp-kappa.grad/h+h^(-1)D(h^(-1)D). Conjugating by h^(1/2) yields the operator at the start of this proof, including D beta/(2h^3) and 5beta^2/(4h^4). The latter has transverse degree two and genuinely cannot enter the first q=3 resonance; it has not been dropped from the full operator.

## 10. Limitations and the exact remaining arrow

The undivided equation (1.1) holds without P being nonzero. At any zero of P, it gives

    [P'+2nu_n F] A'+[C+nu_n F'+g_n H]A=0

at that point. No point or zero set may be removed. If P vanishes identically on an arc, its P' contribution also vanishes there. The scalar second-order monodromy and all gauges used above require the explicitly stated regularity P nowhere zero.

For arbitrary regular q=3 geometry, (5.3) is the exact nonzero-drift condition. Under I=0 the complete potentials are still not automatically ordered or below the first periodic nodal threshold. Conditions (6.1) and (7.2) are actual sufficient subclass hypotheses, not consequences of the original CB assumptions. They supply a complete two-phase exclusion when they hold; they do not decide the remaining geometries. Later resonant amplitudes stay in the full physical jet and have never been replaced by independently prescribed data.

The principal all-q formulas and complete finite all-q operator in ../PROOF.md remain unchanged. This continuation closes the full explicit subprincipal, zero-order, invariant and all-leading-degree comparison problem at q=3. It does not claim a new closed scalar subprincipal formula for every q>3. The general-q finite operator remains available for that further derivation.

First unpaid general-X arrow: derive an all-degree restriction from arbitrary original geometry and the original complete source when P is singular or neither explicit subclass condition holds, and treat other rational angles. Nothing here establishes general N, X, CB or SC uniqueness.

All new statements in this file are author candidates. No native submission, acceptance, independent review, descendant, mathematical computation, physical pair/root/donor search, or protected-file modification has occurred.
