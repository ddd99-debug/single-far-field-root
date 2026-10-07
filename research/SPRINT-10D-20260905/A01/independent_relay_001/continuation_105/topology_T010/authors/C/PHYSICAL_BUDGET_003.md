# AUTHOR C — full physical budget interface and actual missing input

AUTHOR_RESEARCH. This is a proved conversion of a specified regular simple-root branch into physical bounds; the ACTUAL root hypothesis is not proved here. Therefore no actual G1 branch or G2 step is claimed by this file. It must not be submitted as the stage's carrying result by itself. All controls and sources are those of INTERFACE_001, not freely assigned wall data.

## Exact conditional statement

Retain all original C095 SECTION premises, including its complete certificate, all-mode inverse and corrected analytic bounds. Suppose the SAME selected map is C2 in theta=(t,u,chi), taking (Phi,Q,c_sec) into a fixed twelve-derivative geometry space on A_Hbar with

    H_infty>Hbar>max_(Q in I) log(1/Q)+sigma_*, sigma_*>0.

The finite-step argument in HOSTILE_REGULARITY_CHECK_002 is an author derivation of this premise, subject to independent reconstruction. It preserves the full physical outgoing field. At t=0, Phi=bw and Q=Qbar for all lambda. Suppose an ACTUAL compatible seed lambda*=(u*,chi*) in the interior has d(0,lambda*)=0 and invertible J*=D_lambda d(0,lambda*), where d=c_sec/t is the C1 extension. This last supposition is presently unresolved and is not replaced by the old endpoint signs.

Then there is a positive interval [0,t_*] carrying the actual C1 zero-control branch lambda(t), with both complete walls, full outgoing field and a fixed positive analytic width. It has a finite upper physical speed budget, sources inside the inner material, positive separation, and ball topology. Any finite motion furnished here lies inside the old SECTION domain and is G1 scope at most. No G2 enlargement or original-plane endpoint follows.

## Real rates and quantitative branch domain

Fix Euclidean parameter norms. Put M_J=||J*^-1||. Choose a compact box |t|<=tau, |lambda-lambda*|<=r, wholly inside the original local section's domain, such that

    ||J*^-1(D_lambda d-J*)||<=1/2,
    sup ||d_t||<=B_t,
    M_J B_t tau<=r/2.                                  (P1)

Continuity supplies the first bound; the last may require reducing tau. The map lambda -> lambda-J*^-1 d(t,lambda) is a contraction of the closed r-ball into itself, because its Lipschitz constant is <=1/2 and its center displacement is <=M_J B_t |t|. Its convergent iteration gives the unique real lambda(t) in the ball. Difference quotients in the exact equation d(t,lambda(t))=0 give

    lambda'(t)=-(D_lambda d)^-1 d_t,
    |lambda'|<=2 M_J B_t=:L_lambda.                   (P2)

This argument states the concrete assumptions of the finite-dimensional implicit step; it does not assert that J* has been found. It uses REAL u/chi rates with v fixed. Continuity of lambda' follows from continuity of d's first derivatives and the inverse. Since c_sec=t d, both incidence controls vanish identically along this branch.

Let Z=(Phi,Q). On the same compact box define the finite constants

    B_Zt=sup ||partial_t Z||_(12,Hbar),
    B_Zmix=sup ||partial_t D_lambda Z||_(12,Hbar).

Their finiteness follows from the stipulated C2 theorem; a majorant is supplied by the explicitly summable derivative-increment series of HOSTILE_REGULARITY_CHECK_002 plus the finite initial terms. Because D_lambda Z(0,lambda)=0, the fundamental theorem of calculus gives ||D_lambda Z(t,lambda)||<=t B_Zmix. Thus the SAME actual path obeys

    ||Z'(t)||<=B_Zt+t B_Zmix L_lambda=:B_Z(t).        (P3)

No inverse-response lower bound was turned into an upper bound in (P3). It derives from the new parameter regularity and the actual solved root.

## Meridian derivative, radial chart, and actual center

The physical meridian map at radius r=1 or Q is

    w_+=r exp(i theta), w_-=r exp(-i theta),
    M_r=(Phi(w_+)-Phi(w_-))/(w_+-w_-),
    Z_r=(Phi(w_+)+Phi(w_-))/2,
    Gamma_r(omega)=(r M_r omega1,r M_r omega2,Z_r).

Divided differences use their analytic diagonal limits at both poles. In differentiating this expression, the inner r=Q has r'=Q'; in particular

    d/dt Phi(Q exp(+-i theta))
       =dot Phi(Q exp(+-i theta))+Phi'(Q exp(+-i theta))Q' exp(+-i theta).

The same derivative applies to the denominator and prefactor in M_r. There is no fixed-Q shortcut. In a smaller fixed angular ellipse, analytic composition, divided differences and the near-identity inverse of Gamma/|Gamma| have bounded first and second derivatives on the chosen compact geometry neighborhood. Therefore there is a finite C_geo, determined solely by those fixed spatial margins, such that the uncentered radial graphs R_A,R_B satisfy

    ||dot R_A||_C3+||dot R_B||_C3<=C_geo B_Z(t)=:V_unc(t). (P4)

The analytic norm version also holds on one fixed smaller ellipse. This estimate follows by differentiating the explicit maps and their inverse, with the lower Jacobian and radius bounds already retained by the old neighborhood. An equivalent physical formula at fixed radial direction is dot R_i=h_i/(omega.nu_i), where h_i is the actual normal speed. Its denominator is a positive radial-chart Jacobian, not a complex normal derivative of U.

The true axial barycenter is

    z(t)= [(1/4) integral mu R_A(t,omega)^4 dOmega]
           /[(1/3) integral R_A(t,omega)^3 dOmega].

For a material normal speed h_A its derivative is exactly

    z'=|A|^-1 integral_boundaryA (x3-z) h_A dS.       (P5)

If min R_A>=r_min>0, max R_A<=r_max and |z|<=r_max, then volume>=4pi r_min^3/3. The actual area of a radial graph is

    dS=R_A sqrt(R_A²+|grad_S R_A|²)dOmega.

With an upper bound S_A for its area and Rbound for |x3-z|,

    |z'|<=S_A Rbound/(4pi r_min^3/3) ||h_A||_infty
         <=C_z V_unc(t).                            (P6)

The constants are geometric suprema on the SAME fixed neighborhood; all are finite and the denominator is positive. Center both walls by Gamma_i^c=Gamma_i-z e3 and set q_z=exp(-iz)q0(x+ze3). Then

    X_i=h_i-z' (e3.nu_i),
    ||dot Gamma_A^c||+||dot Gamma_B^c||+|z'|
         <= C_cen V_unc(t)=:V(t)                    (P7)

in the chosen fixed geometry norm, after applying the same uniformly bounded radial rechart. The centered field is exp(-iz)U(x+ze3), and p is exactly unchanged. Its incident derivative contains z'(1-t)(partial_3-i)q_z, as in INTERFACE_001. Discarding that term would break the actual tangent equation.

## Width, complete field, and interior source region

Fix once and for all an angular ellipse width eta0>0 below the uniform radial-chart width furnished by Hbar and its margins. It remains valid for every t in the chosen box. Accordingly choose H_phys(t)=eta0 and

    W(t)=0.                                         (P8)

This is a local fixed-chart budget, not a width guarantee outside the box. The complete old iteration has already spent its summable 8 delta_n losses before reaching Hbar. Recharging those losses at every infinitesimal t would be incorrect; asserting this fixed chart beyond its proved region would also be incorrect.

The actual outgoing field is w=P_A[-((1-t)q0+t p)|A] on the entire uncentered exterior. Along the branch its Eulerian derivative is

    dot w=P_A[-f|A-partial_nuA U h_A],
    f=(p-q0)+(1-t)(partial_u q0 u'+i q0 chi').       (P9)

The inner operator, all coefficients and observation maps come from the same complete exterior inverse. Thus fixed-enclosing-sphere value and normal derivative bounds are finite and continuous, not a finite-mode field prescription. At B the differentiated full zero supplies the second actual trace. The weighted constant follows from actual Green as in INTERFACE_001; it is not an extra assigned datum.

For explicit source bookkeeping apply the full actual-source lemma an:source to the uncentered inner radial graph on a fixed ellipse L>eta>0. Choose A0>a close enough, and then shrink the old local input box so that

    R_src=A0 exp(-eta)<inf_(t,omega) R_A(t,omega).

This is possible, for example by first selecting A0<a exp(eta), then a strict intermediate radius between R_src and a. The source lemma gives every outgoing coefficient with its original factorial bound and analytically continues the SAME scattered field to |x|>R_src. The whole generating ball is inside A. After centering it is B(-z e3,R_src), inside A^c; the exact common translation preserves the clearance. The explicit seed Hankel center -z is likewise inside A^c. No source or continuation is placed in actual fluid, and no field is evaluated in the opponent's solid.

## A finite step with explicit positive margins

Take any t0 in (0,t_*) and define the actual positive initial margins

    m_rad=min R_A(t0),
    m_src=min R_A(t0)-R_src,
    m_gap=dist(closure A(t0),boundary B(t0)),
    m_chart=remaining geometry-neighborhood norm margin,
    m_par=distance(lambda(t0),boundary of its parameter box),
    m_t=t_*-t0.

Let Vbar=sup_(0<=t<=t_*) max(V_unc(t),V(t),1), a finite bound given by (P3)-(P7). With all norm-equivalence constants absorbed into Vbar, choose

    0<Delta<=min(m_t/2, m_par/[2 max(1,L_lambda)],
      m_rad/[2 Vbar],m_src/[2 Vbar],m_gap/[4 Vbar],
      m_chart/[2 Vbar]).                             (P10)

Then the fundamental theorem of calculus gives actual finite changes, not just a tangent:

    ||Z(t0+Delta)-Z(t0)||<=integral B_Z(t)dt,
    ||R_i(t0+Delta)-R_i(t0)||<=integral V_unc(t)dt,
    m_src(t0+Delta)>=m_src(t0)-integral V_unc(t)dt,
    gap(t0+Delta)>=gap(t0)-2 integral V_unc(t)dt.     (P11)

The last inequality uses Hausdorff distance of each radial material/boundary, bounded by the sup radial change. It is an actual Euclidean gap estimate; a same-ray radial gap alone need not equal Euclidean separation. Positive initial nesting cannot change without boundary contact. Centered distances are identical because both materials undergo the same translation. Equations(P10)-(P11) retain at least half of each chosen positive margin, and H_phys=eta0 persists.

Each positive radial graph bounds a ball-like material by the explicit smooth radial map r omega -> [r+cutoff(r)(R_i(omega)-R_i,seed)]omega, with cutoff zero near the origin and one near its reference sphere; the already chosen small C1 neighborhood makes its radial derivative positive. Its boundary is a sphere. Radial escape to a large sphere proves its FULL exterior connected. Consequently both materials satisfy the chosen SC and CB requirements; the positive gap makes A and B different. All their walls are genuine zero walls of the one reconstructed field under the auxiliary incidence. The outgoing remainders for A and B agree outside B by physical uniqueness.

If temporal differentness from the starting pair is additionally required, use the scoped C104 lower cost only to prove nonzero velocity, not as an upper budget. Along this actual branch its hypotheses hold: geometry and center are O(t), controls/core vanish, t'=1, v fixed, all real rates and full tails remain. Its positive lower bound implies the centered normal pair at t0 is nonzero. The actual centered radial derivative v0 in L2 pair space is consequently nonzero. By continuity choose delta_diff>0 so that ||dot rho^c(t)-v0||<=||v0||/2 for t in [t0,t0+delta_diff]. Reduce Delta by delta_diff. Pairing rho^c(t0+Delta)-rho^c(t0) with v0/||v0|| is at least Delta||v0||/2>0. Thus this finite step changes the centered physical pair as well.

## Cumulative scope and first missing arrow

On this local interval, integral V(t)dt is finite with the explicit majorant

    C_cen C_geo [B_Zt (t1-t0)
       +(B_Zmix L_lambda/2)(t1²-t0²)].               (P12)

No upper bound here is inferred from C104. No geometry rate is divided by a possibly zero normal derivative of U. Actual nonlinear states come from the proved branch, not from integrating an arbitrary pointwise response. All unchanged old angular modes, normals, actual surface factors, plane normalization and source-center terms are present.

At present J*'s invertibility (or a valid alternate actual branch theorem) is UNPROVED. Thus (P10) does not yet specify an attained new t0, and none of (P10)-(P12) is reported as an executed nonlinear advance. If that root closes and the regularity upgrade survives reconstruction, this conversion supplies a G1 budget. It is wholly within the original SECTION ball, so local shrinkage, reparametrization and a new name do not make it G2. A G2 theorem must identify old coverage, new coverage, and a distinct estimate that reaches the latter. No such estimate is supplied here. At t<1 auxiliary sources remain; restoring x=Oy/k retains the original fixed coefficient-one plane only at the required t=1 endpoint.

Reproduction: use the displayed contraction and derivative bounds, differentiate the explicit meridian/volume formulas, apply the old actual-source coefficient theorem, and integrate the resulting majorants. This is exact analysis with no numerical computation. All premise failures and the first unresolved actual root are kept separate from the proved conditional implications.
