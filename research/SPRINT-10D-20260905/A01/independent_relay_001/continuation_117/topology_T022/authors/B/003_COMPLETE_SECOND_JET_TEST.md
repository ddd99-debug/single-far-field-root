# 003 — the actual first signed drift is a complete quadratic wall response

Author derivation; exact old-section consequences and an attempted source-specific sign test. No new signed enclosure, protected range or terminal-control claim. Same fixed labels, sources, controls, complete walls and original plane as 001–002. No amplitude equivariance is assumed.

## 1. The selected first response, including the controls

Use the unchanged normalized seed radii a,b=a+2pi, zeta=u+i/10, and phase-normalized seed field

    Ubar0=phi0+zeta phi3 P3,
    a0=gamma(1+zeta P3), B0=alpha+beta zeta P3.

Here physical U0=e^(i chi)Ubar0 and its physical normal factors are e^(i chi)a0,e^(i chi)B0. Let C_seed(u) be the COMPLETE C111/C095 compatibility matrix and

    d0(lambda)=C_seed(u)(cos chi,sin chi)^T.

C105's same selected analytic section has c(t,lambda)=t d0+t^2 d1+O(t^3). The notation d1 means partial_t(c/t)(0,lambda)=c_tt(0,lambda)/2, not a prescribed control law.

Its actual first source is f1=p-q0+sum d0,j Q_j. With H^0,H^1 the full high-row solutions for the two actual plane phase loads in C095, the inner material speed is

    h_A=cos chi H^0+sin chi H^1.                       (J1)

The q0 mismatch is exactly zero at the seed, and each Q_j has zero HIGH forcing there. Their low responses are nevertheless essential: d0 is precisely the real vector canceling both full low rows. Define the complete Eulerian first field

    W=U_A[f1]-P_A[e^(i chi)a0 h_A].

Then W(a)=-e^(i chi)a0 h_A and W(b)=-e^(i chi)B0 h_B, where h_B is the full real outer recovery of this SAME response. The common annular-map reconstruction retains both means and the modulus. No independent outer field is substituted.

## 2. All-degree first-field formula

It is convenient to put Wplus=W+U0, whose incidence is p+sum d0,j Q_j and whose wall values agree with W because U0 vanishes on both seed walls. Put

    Delta_j=j_j(b)-E_j j_j(a), E_l=H_l(b)/H_l(a),
    v_l=(2l+1)i^l e^(-i chi)
             +sum_(j=1,2) d0,j gamma zeta/(alpha v Delta_j) 1_(l=j),
    g_l=(a0 h_A)_l.

The symbol v in the control denominator is 1/10; v_l is the displayed incident coefficient. In unnormalized Legendre coefficients the ENTIRE phase-normalized field is

    e^(-i chi)Wplus(r,mu)=sum_(l>=0) [v_l j_l(r)
                     -H_l(r)/H_l(a)(v_l j_l(a)+g_l)]P_l(mu). (J2)

Consequently its two true normal derivatives are

    w_a,l= -i v_l/[a^2 H_l(a)]-[H_l'(a)/H_l(a)]g_l,
    w_b,l= v_l[j_l'(b)-H_l'(b)j_l(a)/H_l(a)]
                                      -[H_l'(b)/H_l(a)]g_l. (J3)

The first identity uses j_l' H_l-H_l' j_l=-i/a^2, with the same Wronskian convention as C095. All plane degrees, all degrees of h_A and its multiplication by 1+zeta P3, and both wall derivatives are retained. The old complete radial tail and positive-width response justify termwise boundary differentiation in the declared smaller norms. This is not a finite-mode physical field.

## 3. Complete second wall equation and a lawful cancellation

Use actual radial normal graph coordinates over the two seed spheres. They exist for the old analytic section. Their second accelerations j_A,j_B include whatever second-order corrections arise when converting the selected conformal chart; they are not identified with bare Phi_tt. Let E0 be the complete spherical outgoing propagation. The second derivative of BOTH actual zero walls gives

    0=2 sum_j d1,j M0 Q_j + L0(j_A,j_B)+R2(W),       (J4)

where L0(j_A,j_B)=-E0(e^(i chi)a0 j_A)+e^(i chi)B0 j_B and

    e^(-i chi)R2(W)
      =E0[(2/a)a0 h_A^2-2h_A e^(-i chi)partial_r W(a)]
          +2h_B e^(-i chi)partial_r W(b)-(2/b)B0 h_B^2. (J5)

This is C112's complete physical second forcing specialized at an EXACT seed zero. Its derivation uses the actual outgoing inner-normal source in W on both walls, not merely the explicit incident derivative. Curvature is 2/a,2/b with material-outward orientation. The off-zero term -h_B^2(Delta_B+1)R is zero here only because the COMPLETE current seed field has R=0. Tangential/chart contributions are in the actual graph accelerations and the justified change of coordinates.

Define instead the quadratic expression using J3,

    B_lambda=E0[(2/a)a0 h_A^2-2h_A w_a]
                        +2h_B w_b-(2/b)B0 h_B^2.       (J6)

Since W=Wplus-U0, exact subtraction gives

    R2(W)=e^(i chi)B_lambda-2 L0(h_A,h_B).             (J7)

The complete real trace extractor ell0 annihilates L0 of ANY permitted real speed pair. Therefore the -q0 contribution to the projected second forcing cancels EXACTLY, through a full geometry-range term; it is not discarded before computing W or its normal derivatives. Applying ell0 to J4 yields

    d1(lambda)=-1/2 ell0(e^(i chi)B_lambda).           (J8)

This is the first potentially nonzero fixed-label normalized control drift. At a positive actual anchor, d_t(tb,lambda)=d1(lambda)+O(tb) in the old common parameter domain. No assertion that d1 is nonzero is made.

## 4. Reduction to the actual complete quadratic source load

At the seed define the REAL scalar load

    r2_lambda=Im(conj(B0) B_lambda)/gamma.             (J9)

Let T=D^-1 P_ge3 A be the full shifted seed operator, L=P_12 A, and define the full compatibility operator on an actual scalar trace r by

    Cquad(r)=L T^-1 D^-1 P_ge3 r-P_12 r.

Since K_Q=-Id at this seed, J8 has the definite sign convention

    d1(lambda)=1/2 Cquad(r2_lambda).                  (J10)

The squared and mixed products in J6 involve all coefficients of the actual first velocities and both actual normal derivatives. No eigenvalue simplicity, arbitrary complex forcing, scalar resonator or pointwise Hermitian positivity is used.

One can separate the two fixed phase loads solely by real linearity of the FIRST solve. Write h_i=e_0 h_i^0+e_1 h_i^1, w_i=e_0 w_i^0+e_1 w_i^1, e=(cos chi,sin chi). Then B_lambda=sum_(j,k=0,1)e_j e_k B_jk, with

    B_jk=E0[(2/a)a0 h_A^j h_A^k-h_A^j w_a^k-h_A^k w_a^j]
          +h_B^j w_b^k+h_B^k w_b^j-(2/b)B0 h_B^j h_B^k. (J11)

This proves the 0/2 phase-frequency form of this jet directly from the full physical first and second equations; it does not prove whole-iteration equivariance. No phase-circle average is used to obtain a bound on V.

## 5. The actual paid disk and what old data do bound

Keep the exact V, tb and n_b=d_b/|d_b|, with |d_b|>=5 rho on its boundary. The new quantity needing a signed enclosure is

    kappa(lambda)=1/2 n_b(lambda) dot Cquad(r2_lambda). (J12)

Here n_b is the ACTUAL positive-anchor boundary direction, not its seed approximation. If B_tt is an actual bound for |d_tt| on a compact subset of the WHOLE old C105 section domain containing [0,T]xVbar, Taylor's integral formula gives

    n_b dot d(t,lambda)
      >= |d_b(lambda)|+(t-tb) kappa(lambda)
                                      -(B_tt/2)(t^2-tb^2). (J13)

C105 analyticity makes such a compact-domain B_tt finite. No numeric value, no new domain and no favorable sign of kappa follows merely from finiteness. If T remains in C111's paid derivative box, its old |d_t|<=B_t instead gives the genuinely justified but OLD bound

    n_b dot d(t,lambda)>=5 rho-B_t(t-tb).              (J14)

Thus the old data already protect whatever old-section interval satisfies B_t(t-tb)<5 rho. This is not a coverage increment and does not require the sign of J12. The same inequality may be used on a larger part of the OLD full analytic domain only after specifying the actual bound there; tau_old is not declared the boundary of that domain.

## 6. Test against the complete C111 certificate

C111's N>108 and F'<-4,876,522 concern the two first-order plane columns and their u derivatives. Their finite dual rows and defect bounds are proved for THOSE full sources. The nonlinear load r2_lambda in J9 is a different source produced by products and outgoing normal derivatives. It is neither r(f) nor partial_u r(f), and its projection is not det C_seed or N. No identity equating their signs has been derived.

The exact reusable dual identity is still valuable. For C111's two seed dual rows Psi, let Ddual=L-Psi T. Then

    Cquad(r2)=Psi D^-1 P_ge3 r2-P_12 r2
                        +Ddual T^-1 D^-1 P_ge3 r2.   (J15)

The first signed term in J15, its actual quadratic source tail, and the last full defect return must all be enclosed. C111's recorded bounds for its original plane V_j and V'_j do not enclose D^-1 P_ge3 r2. The old banded seed does make its specified dual defect finite-supported; that fact is not transferred to a deformed operator. The C095/C105 analytic bounds prove this new forcing belongs to the legitimate spaces and yields finite constants, but give no supplied quantitative signed interval for J12 or negative-integral improvement beyond J14.

FIRST UNPROVED ARROW of this test: obtain a signed or sufficiently small negative-integral enclosure of the ACTUAL quadratic pairing J12, including J15's full tail/defect and the higher-order remainder on the paid disk. No counterexample to that desired bound has been constructed. Missing enclosure is not general impossibility. Even a successful local enclosure would remain a seed/old-domain estimate until attached to a proved family on a genuinely larger paid region.

## Reproduction and dependency boundary

Read C095 infinite_inverse in full for a,b,fields, matrix, all tail, both controls and Wronskian; C105 I–V,VII and IX.3 for the same selected analytic real section, inverse, source convention and radial-chart conversion; C111 PROOF 1–5 for the actual first source and certificate scope; C112_OFF_ZERO_PDE 1–4 for full first/second fields and coordinate transport. Derive J2 from the inner Dirichlet condition, differentiate to J3, substitute the complete second wall equation, and apply the actual high/low extractor. Both Laurent means, modulus, polar regularity and true center are retained by the old physical recovery. The calculation is uncentered; a later synchronized translation must transform the entire source and field once.

No numerical sweep, scattering solve, certificate execution or service request. This file is a source-specific second-jet test and an explicit open enclosure, not a standalone accepted theorem, new boundary margin or terminal deliverable.
