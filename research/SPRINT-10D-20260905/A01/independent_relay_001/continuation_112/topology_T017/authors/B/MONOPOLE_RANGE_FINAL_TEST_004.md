# Final bounded test: the actual monopole response divided by original t

Same frozen S0, no earlier point substituted and no new research route. This file completes B's directed u-column test. It does not establish a new full real chart or a larger protection domain.

## 1. Exact monopole representation in the actual fluid

Use the explicit entire q_m from B001 and the actual recovered center -z e3 inside A. Let r_z(x)=|x+z e3| on real fluid points, with its positive-root analytic continuation on the old complex wall charts. Put

    V_m(x)=e^(i(chi-z)) phi0(r_z),
    phi0(r)=j0(r)y0(a)-y0(r)j0(a)=-sin(r-a)/(a r).

The difference V_m-q_m=e^(i(chi-z)) i j0(a)H0(r_z) is an outgoing monopole whose singular center stays strictly inside A. It is used only on A's actual exterior. The complete outgoing uniqueness argument therefore gives

    U_A[q_m]=V_m+P_A[-V_m|A],
    M q_m=V_m|B-E(V_m|A).                               (U1)

This is an exact source-specific representation, not an independently prescribed boundary load or a field evaluated in a solid. The sourcecenter clearance is the old one; no replacement source was introduced into the actual incident.

On the actual pulled wall charts define radial distances ABOUT THAT SOURCE CENTER

    r_A=a+eta_A=|X_A+z e3|,
    r_B=b+eta_B=|X_B+z e3|.

They are not the centered radii about x=0. Since b-a=2pi and sinc(s)=sin(s)/s with sinc(0)=1, set

    A_a(eta)=sinc(eta)/[a(a+eta)],
    A_b(eta)=sinc(eta)/[a(b+eta)].

Equation (U1) becomes the complete whole-wall identity

    M q_m=e^(i(chi-z))[-eta_B A_b(eta_B)
                                     +E(eta_A A_a(eta_A))],
    M q_m/t=e^(i(chi-z))[-(eta_B/t) A_b(eta_B)
                                  +E((eta_A/t) A_a(eta_A))]. (U2)

Every angular mode of the actual radial deviations and of E remains. The signs follow directly from phi0; both walls and the interior-normal response term are essential. No gamma seed approximation has replaced E.

## 2. What upper bound (U2) actually proves

Choose legitimate fixed analytic trace spaces X_A,Y_B on the current old compact, with the actual full transfer E:X_A->Y_B and enough retained width for multiplication by A_a(eta_A), A_b(eta_B). These can be the original increasing-width spaces with a fixed strict margin; source smoothness allows the required higher polynomial order on a smaller width. Denote the ACTUAL multiplier norms by M_a,M_b, and E0=||E||. They are finite because the old charts keep r_A,r_B and their analytic branches away from zero. Then

    ||M q_m/t||_YB
       <=M_b ||eta_B/t||_YB+E0 M_a ||eta_A/t||_XA.        (U3)

If eta is measured in a unital Banach multiplier algebra and ||eta||=e<r (r=a or b), its explicit series also yields

    ||sinc(eta)/(a(r+eta))||
       <= [sinh(e)/e]/[a r(1-e/r)],                    (U4)

with sinh(e)/e=1 at zero. This follows from the absolute sinc series and the geometric reciprocal series. When the chosen norm is not such an algebra, use the actual multiplier norms in (U3), not (U4) in an incompatible C111 Y norm.

At S0 the old analytic geometry gives eta_i=t W_eta,i on its original common domain. The quotient W_eta is supplied by the original G=G_seed+t W_G and analytic radial composition. Thus (U3) is finite there. This is the ONLY proved uniform upper source cost obtained in this test. Naming ||eta_i/t|| at S0 an actual number does not evaluate it or bound it from new margins.

The normalized u core in B7 consequently has the legitimate bound

    |C_S([p+(1-t)q_m/t]/zeta)|
       <= ||C_boundary,S|| [ ||M(p/zeta)||
                  +(1-t)||M(q_m/zeta)/t|| ],            (U5)

where C_boundary,S is the complete real Schur operator on actual complex trace functions and complex division stays inside its argument. Multiplication by 1/zeta contributes at most 10 BEFORE real projection. Its norm still contains the complete real high inverse, true normals, and low feedback. The bound supplies neither a lower singular value for the two-column core nor a new actual-state inverse.

In particular no upper bound follows from C104's lower displacement cost. The relation (1-t)Mq_m+(1-t)zeta Mq_b+tMp=0 at c=0 only exchanges the unknown monopole response for the unknown degree-three response. It does not make either separately O(t) on a new geometry.

## 3. Independent check of the lead's off-zero phase refinement

For ANY actual trial geometry, freeze its geometrically determined center for an explicit partial derivative. Keep t,u,c fixed. Put F=e^(-i chi)MI, f_p=e^(-i chi)Mp, b=e^(-i chi)partial_nuB U_A[I], b_p=e^(-i chi)partial_nuB U_A[p]. Actual forward linearity and I_chi=iI-itp give EXACTLY

    partial_chi F=-it f_p,
    partial_chi b=-it b_p,
    F(chi+theta)=F(chi)+t(e^(-i theta)-1)f_p,
    b(chi+theta)=b(chi)+t(e^(-i theta)-1)b_p.            (U6)

No zero-wall premise is needed for these explicit partials. The finite formulas do not freeze the actual forward map incorrectly: geometry is fixed, so that map really is linear and unchanged. They concern an analytic diagnostic phase normalization, not a physical change of plane coefficient or a free complex control.

The derivative of the REAL projection is still present. On a reciprocal chart b_R=Rb!=0, m=Sb/b_R and J=S-mR, u fixed, one has

    m_chi=t J(-i b_p)/b_R,
    partial_chi(c0 JF)
       =t c0 [J(-i f_p)-(J(-i b_p)/b_R) RF].           (U7)

This exact residual-dependent term is retained even when F!=0. An actual upper bound is

    ||partial_chi(c0 JF)||
       <= t |c0| [||J(-i f_p)||
            +||M_(J(-i b_p)/b_R)|| ||RF||].             (U8)

All norms require the actual whole response, multiplier domains and reciprocal margin. Geometry derivatives add the full normal/transport/area and recovered-center terms; (U6)-(U8) do not cancel those. At fixed geometry the high normalizer has no chi derivative, so (U7) also holds after applying every normalized high row and both low rows. No weighted constant is declared redundant off zero.

For the second diagnostic gauge, set q_m=e^(i chi)q_m^0, q_b=e^(i chi)q_b^0 and Q_j,z=e^(i chi)zeta Q_j^0 with the same frozen actual center. Then

    F/zeta=(1-t)M q_b^0
           +[(1-t)M q_m^0+t e^(-i chi)Mp]/zeta
           +sum c_j M Q_j^0,
    partial_u(F/zeta)/t
       =-[(1-t)M q_m^0/t+e^(-i chi)Mp]/zeta^2.         (U9)

Thus the gauge leaves the SAME actual monopole/t problem. Derivatives of u-dependent projectors and normalizers are additional off-zero terms, already retained in B002's full Schur jets. They do not supply an upper estimate for (U9).

## 4. Exact outcome and first unsupported arrow

The phase t factor survives explicit off-zero phase forcing and can be bounded by actual forward responses plus a paid residual term. The final u test yields the exact whole-field representation (U2), but only inherited OLD-section bounds for eta/t and the real Schur inverse. No useful new core separation or source-controlled correction beyond the old sufficient domain has been obtained.

First unsupported arrow: the actual full-real Schur response to [p+(1-t)q_m/t]/zeta, with a quantitative joint lower bound against the phase column C_S(ip) and nonlinear residual closure, on a genuinely new paid chart. B has not proved this arrow false; it is missing evidence.

This is a bounded failed estimate attempt, not a new physical obstruction, M3, auxiliary milestone or original-p result. No extra point, root value, seed rank computation, source scan, numerical solve or model request was made. Service remains NOT_EXECUTED/NO_MATHEMATICAL_VERDICT.

## Reproduction and dependencies

Use exact C095 j0,y0,H0 formulas and b-a=2pi; substitute them into actual outgoing uniqueness on A's exterior; differentiate the exact affine-u/phase source at fixed geometry. C105 Parts I-V, VII, IX and C111 full proof/collar supply only the stated old domains and responses. Complete relevant scopes and hashes are recorded in this directory. No literature-firstness is claimed; source covariance is an old mechanism specialized and checked here.
