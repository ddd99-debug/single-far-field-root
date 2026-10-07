# A round 2: finite-amplitude nonseparable real radial graphs

Same author A context; branch C097-A-round2-nonseparable; RH_MODE=RETHLAS_ONLY; requested gpt-6-astra/ultra, fork none, backend UNKNOWN. Ownership is this round2 directory and append-only c018_topology/T002 memory. The previous C097-A-freeze01 packet is unchanged.

## Exact finite parameter box

Fix the original k>0,d and p=exp(ik d.x), coefficient one. Write eta=d.omega. Let

    r1(eta)=a[1+alpha P2(eta)+beta P4(eta)],
    r2(eta)=b[1+gamma P2(eta)+delta P4(eta)],
    D_j={r omega:0<=r<r_j(d.omega)}.

Use the concrete real compact box

    8/k<=a<=9/k,       30/k<=b<=31/k,
    1/5<=alpha<=3/10,  1/10<=beta<=3/20,
    -3/10<=gamma<=-1/5, -3/20<=delta<=-1/10.

Since |P2|,|P4|<=1,

    4.4/k<=r1<=13.05/k,
    16.5/k<=r2<=44.95/k.

Thus every radius is positive and finite, and dist(Gamma1,Gamma2)>=3.45/k=69/(20k), using the containing sphere for D1 and the contained sphere for D2. Both domains are smooth radial balls with connected own exteriors. A radial collar or an isotopy through positive radial functions gives an explicit ball certificate. Every point of radius 15/k is a non-diagonal witness lying in D2 and outside closure(D1). All comparisons use the actual inner exterior; there is no hidden common-fluid component.

These walls are not ellipsoids: a nonconstant degree-four polynomial radial function cannot have its reciprocal square equal to an affine polynomial in eta^2. Their nonzero P4 terms therefore exclude prolate/confocal ellipsoid walls. Moreover the outer wall's minimum radius 16.5/k is greater than the first packet's maximum controlled outer radius 10/k+1/(16k). This is a finite-amplitude domain outside that demonstrated neighborhood, not a perturbative reuse of its lower bound.

## Exact nonseparable shell form

Put h(eta)=r2-r1 and R(t,eta)=r1+t h, 0<t<1. For an axisymmetric field write v(t,eta)=U(R(t,eta),eta). The exact shell Helmholtz form, divided by the azimuthal factor 2pi, is

    integral_0^1 integral_(-1)^1 {
       (R^2/h) |v_t|^2
       +h(1-eta^2)|v_eta-(R_eta/h)v_t|^2
       -k^2 R^2 h |v|^2 } d_eta d_t.

The mixed term and eta-dependent coefficients remain at finite amplitude. At a matched pair the real and imaginary parts belong to the FULL Dirichlet kernel with v=0 at both t endpoints; regularity at eta=+/-1 is retained. No shell eigenvalue simplicity is assumed and no separated reference eigenfunctions are substituted.

## Actual residual and physical source

Let U1=p+s1 be the actual zero-wall exterior solution for D1 and q1=partial_nu1 U1 its actual conormal. The exact outgoing representation is

    s1(x)=-integral_Gamma1 G_k(x,y)q1(y)dS_y,
    G_k(x,y)=exp(ik|x-y|)/(4pi|x-y|).

q1 is determined by the original physical exterior solve; it is NOT a selectable complex load. This formula follows from exterior Green representation and cancellation of the incident wave's interior Green formula. The actual matching residual is

    F(eta)=exp(ik r2(eta)eta)
            -integral_Gamma1 G_k(r2(eta)omega,y)q1(y)dS_y.

Strict nesting makes F=0 equivalent to equal full complex far fields. Every wall of each finite material remains zero in its own physical problem.

On every sphere r>13.05/k, expand in the full axisymmetric orthonormal harmonics Y_l0. All l>=0 are retained:

    U1(r,eta)=sum_l [A_l j_l(kr)+B_l h_l^(1)(kr)]Y_l0(eta),
    A_l=sqrt(4pi(2l+1)) i^l,
    B_l=-ik integral_Gamma1 j_l(k|y|)Y_l0(y/|y|)q1(y)dS_y.

Thus the incoming h_l^(2) coefficient is A_l/2, nonzero for every l and fixed by the original p. On the variable wall r2(eta), multiplication by j_l(kr2(eta)) and h_l(kr2(eta)) couples the angular orders. Setting each fixed-radius radial channel to zero separately would be false.

The derivation under test is an analytic-control/degree construction using this ACTUAL source-specific response, with rigorously bounded infinite tails. Its first substantive question is whether the source-specific outgoing continuation required by a proposed analytic starting seed exists; analytic regularity and generic same-Sobolev control arguments do not answer that question.
