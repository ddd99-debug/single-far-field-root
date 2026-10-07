# Real finite controls and the response needed after departure

This is a source-side calculation and failure analysis. It is not the main C101 result, a new range theorem or a repetition of the lead's broader finite-family local-chart argument.

## All actual Q controls retained

Use the exact old controls, with real alpha1,alpha2:

    qtilde0=q0+alpha1 Q1+alpha2 Q2,
    Qj=exp(i chi)gamma zeta j_j P_j/(alpha v D_j),
    D_j=j_j(b)-E_j j_j(a)=i phi_j(b)/H_j(a),
    K_j=gamma/(alpha v phi_j(b)),  x=K1 alpha1, y=K2 alpha2.

The constants K_j are real and nonzero. The explicit formulas phi1(b)=(b-a)/(a^2 b^2) and phi2(b)=3(b-a)(3+ab)/(a^3 b^3) prove this without a finite certificate. Both new and old physical controls are still real.

Let E=exp(ia)/a and define

    h1=1+i/a,
    h2=1-3/a^2+3i/a,
    D=1-15/a^2+i(6/a-15/a^3), S=1/zeta.

Here H0=-iE, H1=-E h1, H2=iE h2, H3=E D. The exact axisymmetric Herglotz density of qtilde0 is

    density(mu)=exp(i chi)zeta E F(mu)/(4pi),
    F(mu)=D P3(mu)+x h1 P1(mu)-y h2 P2(mu)-S.             (C1)

This follows from integral_S2 exp(i omega dot x)P_l(omega3)domega=4pi i^l j_l(r)P_l(x3/r). It is a full entire incidence identity. Translated densities have the exact factor exp(iz(mu-1)). The amplitude conditions below concern the actual given Q_j, not freely chosen complex loads.

## Cancelling the backward endpoint is allowed

The leading backward-plane coefficient vanishes exactly when F(-1)=0, equivalently

    x h1+y h2=-D-S.                                      (C2)

The real determinant of the two complex columns h1,h2 is

    Im(conj(h1)h2)=2/a+3/a^3>0.

Thus (C2) has a unique real pair x,y for every allowed u, with continuous bounded coefficients on the compact u interval. The common phase cancels out. Bounded alpha_j are compatible with vanishing epsilon alpha_j Q_j,z at the endpoint, but this does NOT show there are matching walls for these controlled incidences.

This supplies an exact countertest to importing the zero-control lower bound on A_- after adding arbitrary real Q controls.

## The next endpoint data cannot both disappear

Under (C2),

    F(1)=2(D+x h1),
    F'(-1)=3(D-S)-2x h1.

Since x is real,

    Im(F(1)/h1)=10a/(a^2+1)>0,
    Im(F'(-1)/h1)
      =3[5/a+(v+u/a)/(u^2+v^2)]/(1+1/a^2)>0.            (C3)

Proof: Im(D/h1)=5a/(a^2+1), whereas Im(S/h1)=(-v-u/a)/[(u^2+v^2)(1+1/a^2)]<0. These exact rational identities prove (C3), including their signs. Thus cancelling the backward endpoint leaves both a nonzero forward endpoint and a nonzero first derivative at the backward endpoint. Uniform lower bounds follow on the allowed compact u interval. No numerical fit or scan is used.

For positive large z, the Herglotz endpoint expansion can be checked directly by twice integrating the exact azimuthally averaged integral by parts. With d(mu) the density, and

    H(mu;x)=exp(i mu x3) J0(sqrt((x1^2+x2^2)(1-mu^2))),

the endpoint values are H(1)=p, H(-1)=p_-, and i partial_mu H(1)=V_+. If d(-1)=0, the leading forward field is 2pi d(1)p/(iz), and the z^-2 terms contain the actual backward plane response with coefficient -2pi d'(-1)exp(-2iz) and the forward curvature field with coefficient 2pi d(1)/i. Neither can be dropped. Their spatial fields are entire and the expansion is in fixed X_L by the same larger-complex-ball argument as SOURCE_SPECIFIC_ESTIMATE.

In particular the next physical response after backward cancellation involves M V_+ together with M p_- and M p. These are outputs of the SAME actual outgoing inner solver. Coefficient nonvanishing alone gives no lower bound for their real or complex combination on a nonround exact state.

## Tested departure mechanism and remaining physical input

At the round seed, the full responses to p,p_-,V_+ are linearly independent: their degree-l coefficients are f_l, (-1)^l f_l, and i l(l+1)f_l/2. Two different sufficiently high even degrees and one odd degree give a nonsingular three-column test. Forward continuity preserves a lower bound in a small separated chart. This is only local; it is subsumed by the lead's larger finite-family departure approach and is NOT promoted as an author main result.

Outside that chart no actual positive-t configuration has been supplied with a verified lower bound for these three complete responses, or an inverse for the true source-specific normal correction. Replacing M by its round value would erase precisely the geometry dependence under study. Moreover complex independence of source responses, even if proved, would not itself produce the REAL normal correction needed in the continuation equation.

The independent nonlocal test is in NONLOCAL_CURVATURE_ATTEMPT.md: try to control M V_+ by the exact rotation covariance of actual two-wall states, retaining all real shape and mixed source derivatives. It fails at a specific real-range step, not because a numerical search lacked evidence.
