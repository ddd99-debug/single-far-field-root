# Overlap, full core derivatives, and ORIGINAL-t predictor accounting

Bounded author analysis at the unchanged S0. No new chart is presumed. References B1-B11 mean ACTUAL_CORE_AND_SOURCE_CANCELLATION_001.md in this directory.

## 1. Independent check of the lead overlap argument

Classification: OLD_LOCAL_COROLLARY. Hypotheses: two real analytic complete augmented sections have the same UNcentered input (1-t)q0(u,chi)+tp, the same entire Q_j and real amplitudes convention, the same uncentered base (Phi0,Q0,c0), and the same Laurent reconstruction/gauge including both means. Both maps are analytic into fixed positive-width meridian spaces with enough common retained width for the old complete augmented inverse. Both actual forward fields have the prescribed outgoing remainder. These hypotheses are stronger than merely having the same finite core zero.

Proof. Differentiate the two whole-wall identities in any parameter direction at the common base and subtract. Since their explicit input derivatives agree, their difference is the homogeneous FULL real augmented derivative. On the common smaller analytic width the old augmented inverse gives h_A=0 and dot c=0. The actual R-recovery with b_R nonzero gives h_B=0. The common two-mean Laurent formulas then give dot Q=0 and Xi=0: a hidden tangential meridian gauge would invalidate this last inference, and is explicitly excluded by the same reconstruction. Outgoing uniqueness identifies the corresponding field derivative.

Inductively suppose every mixed derivative of total order below n agrees. Differentiate the actual complete wall equations n times in any multi-index. All lower-jet compositions, source/control derivatives, normal/area factors and transport terms cancel between the two maps. The remaining highest jets enter the SAME base linearization. The just stated uniqueness forces equality at order n, including modulus, both means and the field. Each finite differentiation is made after a legitimate fixed spatial-width restriction; no uniform bound in n is needed to prove equality. To apply analytic uniqueness, choose once a positive common target width into which BOTH original maps were already analytic. The equal jets are equal as functions, hence in that target space. Their convergent Banach-valued parameter Taylor series agree on a smaller parameter neighborhood. This proves equality of germs.

The exact finite barycenter/translation/phase map may now be composed with both identical uncentered germs. It yields equal centered germs with the correct x3 moment row. Equality is not established by inserting an independent center into the source. The argument proves neither the existence of the second section, global uniqueness, nor equality through a degeneracy outside the common inverse domain.

Consequences: a hypothetical analytic restart satisfying these conditions has the SAME d=c/t and all parameter jets as C111 on overlap. It cannot claim a better physical state merely by changing coordinates or t denominator. A genuine analytic continuation beyond the old sufficient domain is not excluded; it must have new estimates and paid coverage there.

## 2. Complete Schur derivatives, with high feedback retained

Along a differentiable actual state/source path, write H=H_S, L=L_S, v=v_S(f), l=l_S(f), x=H^-1 v and C=Lx-l. Total dots include changes of the field f as well as geometry, normals, phase, modulus, row normalizer, parameters and actual forward inverses. Directly differentiating Hx=v gives

    x'=H^-1(v'-H'x),
    x''=H^-1(v''-H''x-2H'x'),
    C'=L'x+Lx'-l',
    C''=L''x+2L'x'+Lx''-l''.                         (J1)

For example v'=dot(v_S)(f)+v_S(f') and v''=ddot(v_S)(f)+2dot(v_S)(f')+v_S(f''); similarly for l. Thus no derivative of the infinite inverse, source, projection or geometry is absent. K' and K'' are obtained by applying (J1) to each ACTUAL Q_j,z path, including u/chi and recovered-center derivatives. They are not derivatives of fixed seed columns.

With actual operator bounds M_H, H1,H2,L0,L1,L2 and total source-load bounds V0,V1,V2,l0,l1,l2 on a specified compact, define

    X0=M_H V0,
    X1=M_H(V1+H1 X0),
    X2=M_H(V2+H2 X0+2H1 X1),
    C0=L0 X0+l0,
    C1=L1 X0+L0 X1+l1,
    C2=L2 X0+2L1 X1+L0 X2+l2.                         (J2)

These bound x,x',x'' and C,C',C''. For a=K^-1 C along such a path,

    a'=K^-1(C'-K'a),
    a''=K^-1(C''-K''a-2K'a'),                       (J3)

so |a|<=M_K C0, |a'|<=M_K(C1+K1 M_K C0), and the second bound follows by the written formula with 2K1|a'|. These costs are defined from actual all-mode operators, not supplied numerical constants. OLD S0 has finite constants on its old compact. No such controlled compact for a new chart has been proved by B.

## 3. Derivative of the actual unresolved source

The normalized u column in B7 uses f_u^norm=(p+r q_m)/zeta, r=(1-t)/t. Along any path,

    r'=-t'/t^2, r''=2(t')^2/t^3-t''/t^2,
    q_m'=i chi' q_m+z' Dq_m,
    q_m''=(i chi''-(chi')^2)q_m
             +(z''+2i chi'z')Dq_m+(z')^2 D^2q_m,
    (zeta^-1)'=-u'/zeta^2,
    (zeta^-1)''=2(u')^2/zeta^3-u''/zeta^2.          (J4)

The full source jets are obtained by the product rule, e.g.

    (f_u^norm)'=(r' q_m+r q_m')/zeta
                         -u'(p+r q_m)/zeta^2,
    (f_u^norm)''=(r''q_m+2r'q_m'+r q_m'')/zeta
            -2u'(r'q_m+r q_m')/zeta^2
            +(2(u')^2/zeta^3-u''/zeta^2)(p+r q_m). (J5)

The plane is the original fixed p; Dp=0. The center derivatives are those of the actual finite geometry, with its full second-moment quotient terms. On t>=t0/2, the denominators obey 1/t<=2/t0, 1/t^2<=4/t0^2, 1/t^3<=8/t0^3 and |zeta|^-1<=10. These valid upper costs do not create a useful smallness estimate for q_m/t. Every spatial D uses available source compact or a paid spatial loss.

For the phase column, d_chi=K^-1 C(ip), so differentiating it uses (J1)-(J3) with fixed source ip. In particular d_chichi=K^-1[(partial_chi C_S)(ip)-(partial_chi K)d_chi], with actual geometry/source effects inside the operator derivative. No derivative of K is dropped because c=0.

## 4. Gamma and the off-zero residual jet

For the completed section, R=-t Gamma d exactly. In a path parameter s, all t derivatives are of the ORIGINAL t(s):

    R'=-t'Gamma d-t Gamma'd-t Gamma d',
    R''=-t''Gamma d-2t'Gamma'd-2t'Gamma d'
                      -t Gamma''d-2t Gamma'd'-t Gamma d''. (J6)

At a fixed-t lambda step this specializes to DR=-t[Gamma Dd+(D Gamma)d] and D^2R=-t[Gamma D^2d+2(D Gamma)Dd+(D^2 Gamma)d]. For ||Gamma||<=G0, ||DGamma||<=G1, ||D^2Gamma||<=G2, ||d||<=D0, ||Dd||<=D1, ||D^2d||<=D2, the full second-derivative norm is bounded by t(G0D2+2G1D1+G2D0). This is a derivative of the actual completed section map; no unaugmented full-zero identity is used at its off-zero points.

At t=t0 a raw new normalization c/(t-t0) is invalid: c(t0,lambda) is generally nonzero for lambda!=lambda0, and even along lambda0 its quotient describes c_t rather than C111's d. Original c/t is analytic on t>=t0/2 and is the only normalization used here.

## 5. Exact analytic tangent predictor: what is paid and what is not

Set J0=D_lambda d(t0,lambda0), a0=-J0^-1 d_t(t0,lambda0). This is the actual old tangent, ||J0^-1||<=1/5 by C111. Let lambda_hat(t0+h)=lambda0+h a0, and EVALUATE the COMPLETE OLD SECTION there. The map d then has zero value and first h derivative. On any compact line segment actually inside the old graph box, let Dnu2 bound (partial_t+a0.partial_lambda)^2d, calculated from the complete derivatives above. Taylor's integral gives

    |d(t0+h,lambda_hat)|<=Dnu2 h^2/2,
    ||R_phys||<= (t0+h) G0 Dnu2 h^2/2,
    ||J0^-1 d||<=Dnu2 h^2/10.                       (J7)

This is an OLD-section calibration, not a new step theorem. C111's E/t correction costs are O(h^2) on precisely this path; its old geometry t-factor gives O((t0+h)h^2). A predictor made by Taylor-expanding the WALLS separately is a different object: its actual residual is not given by (J6) or (J7) until membership in a completed section is proved. The constructive test in PREDICTOR_CLOSURE_COUNTERTEST_003.md addresses this gap.

First unproved arrow: a genuinely new augmented chart/physical correction class, beyond the old sufficient domain, with the full actual real inverse and quantitative source-load bounds (J2)-(J5). A finite Schur computation or overlap equality cannot supply it. Reproduction is exact differentiation and substitution; no numerical solver, model, verifier or search request was made.
