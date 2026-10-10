# R1 independent initial whole-chain report — T038, packet001

**Terminal verdict: PROVED**, scoped exclusively to the declared fixed-family theorem in this packet. **Declared theorem supported: YES. First unsupported mathematical arrow: NONE.** This is one independent nonauthor review, not a verification-service result, a second review, a root decision, or a claim to have solved CB/SC.

RH_MODE=RETHLAS_ONLY. Requested settings: gpt-6-astra / ultra, fork_context=false. Actual backend: UNKNOWN. No descendants. I did not author the candidate. No author, peer, ROOT, or service judgment is a premise. The initial report was completed without opening any peer report, stage RESULT/DECISION, author final-result/check content, or prior independent/service judgment. Author-status labels within the required mathematical modules were exposed and ignored as evidence of correctness. See EXPOSURE.md for the exact boundary.

## 1. Reviewed object and binding

All paths in this report, unless stated otherwise, are relative to `results/c018_topology/T038/review_packet001/` in the authorized generation workspace. The four supplied bindings match exactly:

| Object | SHA256 |
|---|---|
| CHECKSUMS.sha256 | 3ff93f2136c9726e34cdfe98425619204014f3b1627ec23940df0e68527d32f3 |
| STATEMENT.md | df8316ea68e613fd3c6f65641d140350370812918941ca1dd675c23b9f179309 |
| PROOF.md | 7876876b56e1adc96e808253d992a62635e8574d741acf219134591a65929ba4 |
| FAMILY_FREEZE.json | 500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009 |

All 32 CHECKSUMS entries and all 29 packet-byte/length entries in SOURCE_BINDING match. This verifies the supplied packet, not the inaccessible history of original author files: I did not open the original paths outside the packet. Hashing `exact_checks/` is not a semantic read of those files; none of their code or returns was used. READ_SCOPE.md records full semantic ranges, hash-only files, repaired initial truncation, and exact hashes.

## 2. Exact theorem scope

Fix the original k>0, d in S² and coefficient-one p(x)=exp(ik d·x). Only scattered fields satisfy the outgoing condition. FF4 is s(x)=exp(ik|x|)F(x/|x|)/(4π|x|)+O(|x|^-2). After y=k O^T x, Oe3=d, the dimensionless incident wave is exp(iy3), and A_l=k F_l/(4π) is the normalized Legendre coefficient.

There is one fixed integer n=ceil(T)+1, a=πn and b=a+π. In the following definitions C6, K6, Lold denote the freeze's C,K,L (they are not the scalar residual K):

    C6 = exp(6)(6^4+21·6^3+135·6^2+258·6+90)/72,
    K6 = C6+2(9+C6)^2,             Lold=10(K6+1000),
    R_m=2^(m-1)48^m,
    C_B=9+219exp(36)+216exp(72)+3888exp(108),
    C2=R2+C_B+216exp(36),
    M=16C2+448R3+1792R4+1024000 C_*,
    T=100000+8M+2(C6+10)+128Lold+(128·56)^2+128·132.

C_* is exactly the finite constant in old/P2 §6 (its defining recurrence is reconstructed below). It has no dependence on the later degree-two discovery or an adjustable radius. The reviewed old theorem itself has an uninstantiated sufficiently-large integer; the new freeze supplies a unique finite integer expression. The recorded pre-discovery timestamp/order and the absence of another instantiation in excluded operational history are provenance, not facts independently established by searching that excluded history. No such search or radius selection is needed to verify the mathematical theorem at the specified n.

Set j0=0 and, for i=1,2,3,

    j_i=floor(sqrt(1+4 i n π²)/2),   epsilon_i=(-1)^(j_i+1).

This is nearest-integer rounding, ties upward, of the positive root of j(j+1)=2a·iπ/2. A tie would force π² to be rational, so the signs and degrees are uniquely specified even though their decimal expansions are not printed. For real z with Z=|z|1≤4/a, f=sum epsilon_i z_i P_(j_i)(d·omega), the inner material has radial boundary (a+f)/k, and the outer material is the fixed ball B_(b/k). Each has its own full sound-soft forward problem with the same p. H_l=A_l(inner)-A_l(outer).

The conclusions under review are precisely:

1. Z1={Z≤4/a: H0=H1=0} is nonempty, with the fixed geometric protections.
2. **For every z in Z1**, Re H2(z)≤-50/a³. Thus |H2(z)|≥50/a³>0 and Z2={z in Z1:H2=0} is empty.

The all-root quantifier includes all components and parameter-ball boundary points. No unique root, selected Brouwer point, regular zero set, or equation-count inference occurs. Rotational invariance of the actual material and incident plane, followed by uniqueness of the full exterior problem, makes all m≠0 coefficients vanish. The theorem therefore concerns the full Pi_1/Pi_2 conventions, while leaving all higher physical modes present.

## 3. Physical source, outgoing transfer, and whole-wall closure

The sphere total field is the infinite series

    U0=sum_(s≥0)(2s+1)i^s[j_s(r)-j_s(a)h_s(r)/h_s(a)]P_s.

Its Wronskian yields

    Q_s=-(2s+1)i^(s+1)/(a²h_s(a))
       =(2s+1)(-1)^s exp(-ia)/(a scriptH_s(a)),
    h_s(r)=(-i)^(s+1)exp(ir)scriptH_s(r)/r.

The normalized outgoing transfer from a trace v_s is a exp(-ia)t_s v_s, where t_s=1/scriptH_s(a). These identities give the stated FF4/k normalization and all derivative signs. There is no adjustable load or incident multiplier.

I reconstructed the positive squared-Hankel identity rather than assuming a nonvanishing denominator. For v_s=x h_s(x), M_s=|v_s|² satisfies

    M_s'''+4(1-s(s+1)/x²)M_s'+4s(s+1)M_s/x³=0.

Its finite expansion has c0=1 and

    c_j=(2j-1)[s(s+1)-j(j-1)]c_(j-1)/(2j)>0.

Consequently |scriptH_s|≥1 for every s, and |Q_s|/(2s+1)≤1/a. Positivity also gives |h_(s-1)|≤|h_s| and the inward-collar ratio bound used below. None is restricted to a retained PDE band.

For the old complete Taylor fields, u0=U0 and

    u_m(a)=-sum_(q=1)^m f^q partial_r^q u_(m-q)(a)/q!,  m=1,...,4.

Each u_m is the full outgoing series with this trace. The following details validate the quantitative physical remainder in old/P2, rather than treating the old conclusion as a premise:

* In the weighted squared norm 4π sum |v_l|² exp(l/(2a))(1+l/a)^(2s)/(2l+1), the full plane trace is bounded by P_s, with P_s²=4π[81·9^(2s)+S_s] and S_s=sum_(l≥0)(2l+1)(1+l)^(2s)4^-l. S_s is a finite rational evaluation of (2D+1)(D+1)^(2s)(1-z)^-1 at z=1/4. Parseval handles l≤8a; the factorial bound and e<3 handle the entire l>8a tail.
* Positive Gaunt coefficients, their sum-one identity, triangle support, and detailed balance give the weighted multiplication norm at most exp(j/(4a))(1+j/a)^s. Thus M_s=3·5^s bounds multiplication by f after extracting Z. This is an infinite-sequence operator estimate.
* Differentiating the exact radial ODE gives D_t=8^t t! in |partial_r^t h_l(r)|≤D_t(1+l/a)^t|h_l(r)| for r≥a/2. On |r-a|≤1/8, the squared-Hankel identity gives |h_l(r)/h_l(a)|≤exp(sigma0(l+1)), sigma0=log(a/(a-1/8))≤1/(4a). Hence the explicitly constructed comparison fields exist on both sides of the reference sphere wherever a current wall is evaluated.
* The explicit trace constants are B_(q,s)=2^((s+1)q)P_s+D_q P_(s+q), and C_(m,s)=sum_(q=1)^m M_s^q/q! times B_(q,s) if q=m, otherwise D_q C_(m-q,s+q). Only m+s≤7 is needed. They bound the complete sphere traces by C_(m,s)Z^m.
* Variable-radius evaluation is paid by the radial fundamental theorem over the fixed collar and Minkowski, also applied to angular derivatives. The composition derivative includes (partial_r F)grad f/a, bounded using |grad f|/a≤16Z≤2. E_t=8(D_t+D_(t+1)+D_(t+2)) dominates those terms. A fixed-radius L² estimate is never substituted directly for a graph trace.

Specifically, put K0=10 sqrt(4π)+E5 P7 and K_m=E_(5-m) C_(m,7-m) for m≥1. Then

    C_*=sum_(m=0)^4 [1+16(5-m)]K_m/(5-m)!.

Integral Taylor's formula gives the exact whole boundary defect

    b_f=sum_(m=0)^4 f^(5-m)/(4-m)! ·
          integral_0^1(1-t)^(4-m) partial_r^(5-m)u_m(a+tf)dt.

The derivative of f^(5-m) is covered by the displayed factor 1+16(5-m). Surface metric and area bounds then give

    ||b_f||L2(Gamma)+||grad_Gamma b_f||L2(Gamma)≤3a C_* Z^5.

The correction e is the outgoing Dirichlet solution with trace -b_f on the **current** exterior. For beta=y·nu≥a/4 and |y|≤2a, the multiplier M e=y·grad e+e-i|y|e has nonnegative bulk divergence

    |partial_r e-i e|²+|grad e-e_r partial_r e|².

Its outer flux tends to zero by the outgoing expansion. The resulting full boundary inequality gives ||partial_nu e||2≤72a C_*Z^5. Both traces enter Green's formula. The complete comparison plus e therefore equals the actual original-plane field by whole-wall closure and outgoing uniqueness. The center singularities of comparison series are inside the material; no unknown physical solution is presumed to extend through a solid.

This re-establishes the old complete remainder, with output norm |u|+|v| and input real l1:

    |G-G(0)-J_a z|
      ≤C2 Z²+7a R3 Z³+7a R4 Z^4+1000 C_* a³ Z^5
      ≤M/a²,
    G=(H0,a(H1+3H0)).

The constants include all physical modes, real geometry, normal traces, and both poles.

## 4. Old thresholds, source center, and Z1 existence at this a

The finite-product proof in old/P3 is valid uniformly down to small j. With q=j(j+1), lambda=q/(2a), its coefficient defect is bounded by the nonnegative polynomial

    P(s)=s²(s-1)²(s²+8s+25)/18.

The complete sum is lambda² exp(lambda)p(lambda)/18, p(lambda)=lambda^4+21lambda^3+135lambda²+258lambda+90. Dividing by q² gives the printed C_Lambda/a² bound without an artificial singularity at lambda=0; j=0 is exact. The reciprocal identity gives error K_Lambda/a² once a≥2(D_Lambda+C_Lambda+1).

The signed neighbor moments E Delta=1/a, E Delta²=2lambda/a+1/a², E Delta³=4lambda/a²+1/a³ and E Delta^4=4lambda²/a²+6lambda/a³+1/a^4 were independently checked. They justify the cancellation rather than an absolute third-moment estimate.

For the four selected columns, the actual lambda is within 2/sqrt(a) of (0,π/2,π,3π/2), and all required immediate neighbors lie in [0,6]. The explicit old-threshold estimates imply

    ||J_a-Jinf||≤Lold/a+56/sqrt(a)<1/64,
    Jinf column_i=(exp(-i lambda_i),3(2i+lambda_i)exp(-i lambda_i)).

For output (u,v), setting w=v-6iu gives the real inverse

    z2=-Re w/(3π),    z0=Re u+z2,
    z1=Im w/(3π)-(3/2)Im u,
    z3=Im w/(3π)-(1/2)Im u.

Its norm is <4 from |u|+|v| to real l1. Neumann therefore gives ||J_a^-1||<8. The actual sphere anchor is G(0)=(0,3πa/((a+i)(a+π+i))), not an arbitrary source vector. For ginf=(0,3π) and zinf=(1,0,1,0), Jinf zinf=-ginf and |aG(0)-ginf|≤132/a. Thus the frozen bounds give |a z_N-zinf|≤5/16 for z_N=-J_a^-1G(0), so |z_N|1<3/a.

The map z -> z_N-J_a^-1(G(z)-G(0)-J_a z) maps the closed real l1 ball of radius 1/a around z_N into itself because a>8M. The actual forward map is continuous: the radial cutoff pullback has positive Jacobian, exact stiffness J DPsi^-1 DPsi^-T, and **one** mass factor J=det DPsi. The all-mode outer DtN and original nonzero load (partial_r-Lambda_out)p stay fixed. Standard exterior uniqueness and Fredholm continuity apply to this ordinary forward problem; they are not an uncomputed quantitative matching inverse. Brouwer gives Z1 nonempty.

This is at n=ceil(T)+1, with no later enlargement. All remaining new thresholds fit the same a: a>128π C_B>497664 exp(108)>10^50, whereas R=110000(157985/4)exp(36)<10^27 and Lold<4·10^11. The exact rational comparisons were checked independently.

## 5. New linear calculation: recurrence, differentiated defect, and complex disk

Write K=H2+5H1+10H0. A003 names this scalar L. It is not either angular operator called L in B/C. Detailed balance and parity applied to the full Q give exactly

    DK[epsilon_j P_j]=5 t_j F,
    F=t2 N/D2-3t1 v/D1+2,
    v=1+w, w=-i scriptH_j'/scriptH_j, u=1/a,
    D1=v²+ivu+q u²,
    t1=(1+iu)^-1, t2=(1+3iu-3u²)^-1.

The one-step ratios scriptH_(j-1)/scriptH_j=v-iju and scriptH_(j+1)/scriptH_j=v+i(j+1)u follow directly from the spherical Hankel recurrence. The two-step ratios are

    Qplus=1-(2j+3)(j+1)u²+i(2j+3)vu,
    Qminus=1-j(2j-1)u²-i(2j-1)vu.

Independently clearing the three Gaunt denominators gives D2=Qplus Qminus and

    D2=1+4ivu+[(4q-3)v²-(4q+3)]u²
           +i(4q-3)vu³+q(4q-3)u^4,
    N=1+ivu+q(v²-5/2)u²+iqvu³+q²u^4.

The zero weights at j=0,1 remove unused negative degrees; the regular large-a formulas remain valid there.

There is no differentiation of an unknown asymptotic remainder. For fixed integer j, every coefficient of the **actual** finite-product defect is a fixed number times a^-s. Its derivative is exactly -s/a times that coefficient. Applying this weight to the preceding P(s) majorant proves

    |r'|≤C1/a³,
    C1=exp(36)[38p(36)+36p'(36)]/72≤42 C,
    C=(157985/4)exp(36).

For A(lambda)=lambda/2+i lambda²/6 and B(lambda)=i lambda-lambda²/2, division by |scriptH_j|≥1 then gives

    |w+lambda u-B(lambda)u²|≤1000 C u³.

After substituting q=2lambda/u, the rational expression is regular at u=0. For v=1-lambda u+eta u², direct numerator algebra gives the u² coefficient -12+9i lambda+3lambda²+3eta. Setting eta=B gives -12+12i lambda+(3/2)lambda².

The Cauchy estimate has a genuine complex domain. On |u|≤1/10000, 0≤lambda≤36, the rational majorants independently give |w0|<0.003607, |D1-1|<0.015, |D2-1|<0.001, |N|<1.03, and the low Hankel factors are bounded away from zero. In particular |F(w0,u)|<7. Cauchy gives the tail 14·10^12 u³ for real u≤1/20000. On the actual w-to-w0 segment, |w|≤37u and the differentiated rational formula has |partial_w F|<10; my additional rational check used this more conservative segment bound explicitly. Thus the defect in w is also paid. The resulting true derivative bound is

    |DK[epsilon_j P_j]-Phi(lambda)/a²|≤R/a³,
    Phi(lambda)=exp(-i lambda)(-60+60i lambda+(15/2)lambda²),
    |DK[epsilon_j P_j]|≤12000/a²,
    R=110000C.

No discrete-index smoothness of an unexplained remainder is assumed.

## 6. Real low-row elimination on ALL Z1

For the four prescribed target lambdas, the real row Re Phi is (-60,30π,60-(15/2)π²,-90π). Independently substituting the Jinf columns verifies that it is ell composed with Jinf, where

    ell(u,v)=60 Re u+15π Im u+(5π/2)Re v-20 Im v,
    ||ell||=max(sqrt(3600+225π²),sqrt(400+25π²/4))<77.

With E=a² Re DK-ell J_a, the derivative and rounding estimates give

    ||E||≤(R+77Lold)/a+5992/sqrt(a)<1.

The exact sphere values are H0(0)=0, H1(0)=3π/((a+i)(b+i)), and H2(0)=-15π(ab+3)/(Q2(a)Q2(b)), Q2(x)=x²+3ix-3. The independently checked K anchor numerator is

    K(0)=15π N0/((a+i)(b+i)Q2(a)Q2(b)),
    N0=2i(a+b)(ab-6)-3(a²+b²)-11ab+12.

For D0=denominator/a^6, |D0|≥1, |D0-1|≤24/a, and |N0/a³-4i|≤42/a. Explicit rational majorants at a≥100000 confirm these constants. They give

    |a³ Re K(0)-ell(aG(0))+(15/2)π²|<1.

For an **arbitrary** z in Z1, the actual low-row equation is J_a z=-G(0)-R_G(z), |R_G|≤M/a². Hence

    a³ Re(K(0)+DK z)
      =a³ Re K(0)-ell(aG(0))-ell(aR_G(z))+a E z.

Here |ell(aR_G)|<77/(8π)<4 and |aEz|≤4||E||<4. Thus a³ Re(K(0)+DKz)<-(15/2)π²+9<-58. This uses the value remainder only and covers all roots. The enclosure |z-z_N|1≤8M/a² also follows, but no uniqueness or differentiability away from zero is extracted from it.

## 7. Complete quadratic payment

B002 uses the angular operator Lhalf=-Delta_S/2, with eigenvalue c_s=s(s+1)/2. It retains both terms of

    u2(a)=i f²Q+f S_a(fQ),  S_a=scriptH'/scriptH.

For the bilinear pairing without conjugation, define

    L_a(h)=a exp(-ia)<Q,h>=sum_s(-1)^s t_s h_s,
    Tlow=5(t2 P2+3t1 P1+2),  ||Tlow||coef≤30.

The exact identities K[v]=a exp(-ia)<v,Tlow>, DK[h]=-L_a(h Tlow), and K[fS_a(fQ)]=L_a(f S_a(f Tlow)) follow by transposition. They apply a finite test to an infinite physical field.

The finite-product first defect gives |t_s-exp(-i lambda_s)|≤234 exp(36)/a. The signed first/second neighbor moments then give |L_a((1+mu)h)|≤C_N||h||coef/a, C_N=468exp(36)+38. Directly differentiating that actual finite coefficient defect gives

    S_a=-i Lhalf/a²+R_a,   |(R_a)_s|≤17532exp(36)/a²

on the reverse test band. Its imaginary outgoing part is retained. The l=2 signed moments through order four, checked independently, are 3/a, 6lambda/a+9/a², 48lambda/a²+27/a³, and 48lambda²/a²+246lambda/a³+81/a^4. Together with P3's paid reciprocal expansion they give |DK[h]|≤30(K36+50000)||h||coef/a² for degree h≤2J.

For T0=(15/2)(1+mu)² and ||Tlow-T0||coef≤45/a, direct differentiation with **Lhalf** gives

    f Lhalf(fT0)=(15/2){(1+mu)²[f Lhalf f-2(1-mu)ff']
                                  +f²(1+mu)(3mu-1)}.

Factoring one (1+mu) leaves coefficient norm ≤800aZ², using c_J≤9a and positivity of the Legendre derivative expansion. The actual-source one-factor bound pays that term. The delta-T term costs 450Z², and the R_a term costs 30·17532exp(36)Z²/a². This proves the complete quadratic estimate

    |K[u2]|≤C_Q Z²/a²,
    C_Q=4816210+(2222279895/2)exp(36)
                  +(374388903375/4)exp(72).

All reverse tests, including their neighbors, stay below lambda=36 at the frozen a. The exact coefficient comparison C_Q<C_B/100 and a>128π C_B give a³|K[u2]|<1/(800π). Neither summand is omitted and there is no unpaid quadratic order-a^-3 term.

## 8. Cubic, quartic, and current-wall Green projection

C002 uses Lfull=-Delta_S, which is **2 Lhalf**, never the same operator without that factor. Expanding the complete trace recursion without commuting f past S_a or Lfull gives

    u3(a)=(2/3)f³Q-i[f²S_a(fQ)+fS_a(f²Q)]
          -fS_a(fS_a(fQ))
          +f²Lfull(fQ)/(2a²)-f³Lfull Q/(6a²).

I independently checked this identity as a noncommutative polynomial. Both angular terms and both single-S terms are present; all scalar curvature terms cancel algebraically.

For cubic output l≤2, exact reverse paths have s≤2+3J and lambda_s<80. Thus |S_s|≤80exp(80)/a and |Lfull_s|≤160a. The elementary first-order K gain for degrees ≤3J gives |DK[f³]|≤C_D Z³/a, with C_D=40 exp(80)·80·83/6+30·80+105. Applying the full-source reverse-path bound to the other terms yields |K[u3]|≤40000exp(80) Z³/a. At the same frozen a, a³|K[u3]|<10^-8.

For quartic output, s≤2+4J and 1+s/a<6 suffice; no lambda≤80 assumption is used there. The exact radial multipliers and the four U0/Q derivatives give R_m=sum_(q=1)^m48^q R_(m-q)=2^(m-1)48^m. Consequently |K[u4]|≤30R4 Z^4 and a³|K[u4]|<15/(28π).

For the actual current-exterior correction, projecting the full FF4 Green formula onto degree l before applying norms gives

    A_l(e)=±(2l+1)(-i)^l/(4π) ·
      integral_Gamma [e partial_nu psi_l-psi_l partial_nu e]dS,
    psi_l=j_l(r)P_l(mu).

The normalization follows by integrating exp(-i hat x·y) against P_l in the observation direction. Both Green terms survive. The exact j0,j1,j2 formulas give |psi_l|≤2/a and |grad psi_l|≤3/a on the true wall. Bounding the ambient gradient pays the genuine normal, including its tangential part and both smooth poles; it is not a radial-normal substitution. With sqrt(area)≤4sqrt(π)a and the complete traces from §3,

    |A_l(e)|≤(2l+1)153a C_*Z^5/sqrt(π)
             <100(2l+1)a C_*Z^5.

The combination costs 5+15+10=30, so |K[e]|≤3000a C_*Z^5 and a³|K[e]|<3/(8π). This is a fixed-output projection of the full response, not a finite PDE model.

Therefore the cubic, quartic and actual-wall correction together cost less than 10^-8+51/(56π)<1/3 after multiplication by a³. With the quadratic cost, their complete sum is <1. Combining with the all-root linear inequality gives Re K(z)<-57/a³, hence the stated weaker Re H2(z)≤-50/a³ at every z in Z1.

## 9. Entire fixed geometry

The rounding definition gives four distinct degrees and J≤4sqrt(a); a>100000 suffices, with substantial room. Z≤4/a≤1/8 makes r=a+f positive. The radial cutoff map is a smooth ambient diffeomorphism, identity near zero and outside its fixed collar, with radial derivative ≥1/2. Thus each material, complete wall, and own exterior is connected, and both materials are ball-like and simply connected. The parameter ball is compact, and the four fixed Legendre polynomials give all-order smooth bounds and C-infinity compactness. No varying-degree or a→infinity physical endpoint is taken.

The gap is at least (π-4/a)/k≥π/(2k), and support is bounded by b/k. The witness ball centered at (a+π/2)d/k with radius π/(8k) has radial range [(a+3π/8)/k,(a+5π/8)/k], strictly outside every inner closure and strictly inside the outer material when 4/a≤π/4.

I also reconstructed the displayed reach inequality. Let rmin=a-Z, rmax=a+Z, G1=sup|grad f|, G2=sup|Hess f|. For two sphere points at angular distance theta and chord c, theta≤πc/2. The graph chord has squared length ≥rmin²c². Dotting it with the initial graph normal and using Taylor's formula along the sphere geodesic gives

    2|normal·graph_chord|≤c²[rmax+(π²/4)(G1+G2)
                                      +(π²/2)G1²/rmin].

Indeed the nonradial first-order error is bounded by (G1+G2)theta²/2 and the product error by G1²theta²/rmin. A point with two nearest graph points at distance below the resulting quotient would contradict this normal-chord inequality. It proves the stated positive reach bound directly. The Legendre ODE gives Hessian eigenvalues mu P_j'-j(j+1)P_j and -mu P_j', bounded by (3/2)j(j+1), including the pole limits. Thus the freeze's G1=J(J+1)Z/2, G2=3J(J+1)Z/2 are valid. Physical lengths, including reach, divide by k. The optional stronger reach a/(4k) is unnecessary.

## 10. Findings, novelty, state increment, and limits

**Mathematical errors or carrying omissions found: none.** The old ambiguous mass phrase is explicitly replaced within the reviewed dependency boundary by the correct single-determinant clarification; its precise weak formulation checks directly. The different meanings of L are resolved by MODULE_DICTIONARY and were kept separate throughout this reconstruction. Author-status/open-arrow prose in individual modules describes their original modular scopes; it does not assert a missing arrow in the assembled chain once the other supplied modules are used.

No AUTHOR repair content is added by R1. The re-derivations above audit the existing displayed identities and bounds; they do not replace a failed estimate, enlarge a threshold, change a hypothesis, or insert a new mechanism required to rescue the theorem.

Compared specifically with the included prior A008, the proposed scalar combination and an order-a^-2 upper bound already existed. The actual increment is the paid order-a^-3 signed separation at this one exact a on **all** low-row roots: an exact neighboring recurrence with derivative control, real-row/source elimination, the complete source-correlated quadratic/cubic payments, and the fixed-output current-wall gain. I make no literature-wide novelty claim; external retrieval was not performed.

Actual local mathematical increment supported by this review: Z2 is empty in the single frozen K_four(a), with the explicit lower bound 50/a³. The old Pi_1 existence statement is preserved at this a. This is neither a Pi_2 feasible pair nor general uniqueness. It gives no reduction of arbitrary CB/SC geometries to this family, no terminal original-problem solution, and no controlled full residual near-root. CB and SC remain unresolved. Under the user's already fixed gate, exclusion does not meet the construction-continuation criterion; strategic routing and root state edits are outside R1's authority.

## 11. Reproduction and actual runtime

Read the exact full mathematical packet at the hashes/ranges in READ_SCOPE. `independent_exact_checks.py` contains 37 independent integer/rational polynomial and majorant checks; `supplementary_exact_checks.py` contains 15 additional rational checks plus packet binding checks. Both ran normally and all 52 mathematical checks passed. Their actual outputs, commands and code are saved locally. These small checks support algebra and constants; they do not replace the analytic full-PDE reasoning above. No floating arithmetic, scattering solve, optimization, scan, large enumeration, installation, Lean, or external mathematical source was used.

Memory: NOT_INITIALIZED. Search: NOT_SUBMITTED. Verification service: NOT_SUBMITTED. The user's known refusals were neither retried nor bypassed. Native independent review is separate from service verification. No Goal/Git/GitHub/config/account/database/service-management or thread-messaging action was taken.

Owned descendants: zero. Owned in-flight requests at safe return: zero. No pending peer discussion was initiated. This initial report and its binding are frozen before any peer discussion, and I return normally without self-closing, dispatching anyone, or starting a new problem.
