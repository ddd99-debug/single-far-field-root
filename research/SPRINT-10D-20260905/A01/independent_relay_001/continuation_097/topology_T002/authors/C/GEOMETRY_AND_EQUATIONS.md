# Role C early geometry and equations

Historical early checkpoint, now superseded by the complete author candidate in STATEMENT.md and PROOF.md. Its initial open calculation is closed there; no independent review or verifier result is implied. The early arithmetic error is preserved in ATTEMPTS_AND_FAILURES.md and native failed_paths.

RH_MODE=RETHLAS_ONLY. Author C; branch C097-C-nonnested-angle. Requested model gpt-6-astra, effort ultra; backend UNKNOWN. Same topology Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; memory c018_topology/T002 initialized by lead, predecessor c018_topology/T001. Author-level derivation only.

## Exact physical geometry

Fix the original k>0 and d in S^2. Choose any finite a>0, an orthonormal coordinate system, and center 0. Define

    D1 = {x: x1^2+x2^2+x3^2 < a^2},
    D2 = {x: x1^2/4 + 4*x2^2 + 4*x3^2/9 < a^2}.

These are a sphere and a triaxial ellipsoid, both smooth embedded balls, hence SC and CB. Their semiaxes are respectively (a,a,a) and (2a,a/2,3a/2). Neither contains the other. No boundary patch is shared. Their intersection is transverse: a common point with parallel normals would be an eigenvector of A=diag(1/4,4,4/9) with eigenvalue 1, which does not exist.

Both materials are radial from the same center, so their union is radial. Every common-fluid point can escape along its outward radial ray to an enclosing sphere. Thus G1 intersection G2 is connected; there is no bounded hidden common-fluid component for this geometry. No intersection/union topology claim is made for arbitrary SC.

## Actual equations

For j=1,2, Uj=p+sj, p(x)=exp(i*k*d.x) with coefficient one, (Delta+k^2)Uj=0 on Gj=R^3 minus closure(Dj), Uj=0 on every point of boundary(Dj), and sj alone is outgoing. Equal full far fields would give U1=U2 throughout this common fluid, by the all-mode Rellich calculation of C096 Lemma4.1.

On each portion of boundary(D2) lying outside closure(D1), U1 has zero trace, obtained by approaching through common fluid. This uses U1 only in its own physical exterior; no field is evaluated inside its own material or continued as a Helmholtz field through a wall.

On a sphere Sigma_R enclosing both materials, if v is the common total trace, the true exterior equation is

    dr Uj = Lambda_out v + b_p,
    b_p = (dr - Lambda_out) p.

In the full orthonormal spherical harmonic basis, with h_l=h_l^(1),

    Lambda_out Y_lm = k*h_l'(kR)/h_l(kR) Y_lm,
    p_lm(R)=4*pi*i^l*j_l(kR)*conj(Y_lm(d)),
    (b_p)_lm = 4*pi*i^l*k*[j_l'(kR)-h_l'(kR)*j_l(kR)/h_l(kR)]*conj(Y_lm(d)).

The basis contains every l>=0 and -l<=m<=l. No bounded-domain Dirichlet operator is inverted and no resonant kernel is discarded.

## First nonautomatic calculation / current candidate obstruction

At an accessible transverse boundary intersection, any first nonzero one-sided Taylor polynomial P of U1 is homogeneous harmonic and vanishes on both tangent planes. With their intersection as z axis write P=sum_j z^j Q_j(x,y). If m is the largest index with Q_m nonzero, Delta_xy Q_m=0 and Q_m vanishes on both lines in the transverse plane. It has degree n>=1 and form r^n(A cos(n theta)+B sin(n theta)). Thus the angle alpha of those lines obeys n*alpha in pi*Z. An irrational angle would force all Taylor jets to vanish and then C096 Lemma6.1 gives U1=0, contradicting p+outgoing. This argument is being checked, not yet an independently reviewed theorem.

For the selected pair, the outward-normal angle beta on the intersection satisfies cos(beta)=a/|A x|. Two points on the same upper intersection loop give different values: z=0 gives cos(beta)=2/sqrt(13); x=0 gives cos(beta)=sqrt(3/8). Continuity therefore supplies a point where beta/pi is irrational. The complete local proof and exact curve parametrization are the next checks. (The early second endpoint value was arithmetically wrong; its correction is preserved in native failed_paths.)

## Scope and open arrow

This tests a complete finite nonnested family, with no smallness, finite modes, simple-eigenvalue, shared-wall or translation argument. Even a completed exclusion leaves constant rational-angle crossings, tangencies, disjoint boundaries and the complete CB/SC targets open. First open arrow: justify the two-tangent-plane Taylor obstruction under actual one-sided smoothness and accessible fluid, then finish this finite geometry's exact exclusion.
