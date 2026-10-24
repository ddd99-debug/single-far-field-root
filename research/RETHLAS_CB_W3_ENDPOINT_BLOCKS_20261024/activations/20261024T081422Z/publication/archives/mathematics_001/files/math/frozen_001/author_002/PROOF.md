# W3 job2 supplement: actual-entry correlations and the residual floor

RH_MODE = RETHLAS_ONLY. Public-history author; no independent verification. The model/effort recorded in the local configuration is gpt-6-astra/ultra. No other model was called.

输入仍是同一个实际 W2 端点，B、k、d、单位平面波、n、h 均未改变。本补充实际使用 W2 已实现的频率选择器，推导旧控制强响应的衰减因子，并把完整初始源的误差逐项转移到 Y2，得到有来源、有价格的实际端点上游强范数界。它们没有支付新控制与微观几何预算之间的比较，因此没有证明实际减半或有用的累计推进。

另一个确切新增是：在这个实际物体上，把安全调度的总费用预先选得足够小，可以严格证明整条路径的残差始终至少为初值的 3/4。这个结论只诊断该预算调度；它不否定其它控制，也不否定原 W3 问题。

## 0. Scope and notation

Write D−, R−, e− for the frozen W1 output immediately before W2; D0, R0, e0 for the *already realized* W2 endpoint. Let tau*=alpha² N*^−15, alpha=1/2, on W2's r− != 0 branch. The ordinary branch is handled separately below. Put q*=1−49tau*/32>0. A subscript 0 on a newly built control price refers to D0, never D−. X and Y=Y+ are the original spaces. Y2=H²({45.5/k<|x|<54.5/k}) direct-sum H²(S²), with complete FF4.

All statements concerning this seed remain conditional on W1's historical complete-source/six-root interfaces and W2's scoped finite theorem. Job1 is an unreviewed author proposal. Its finite homogeneous realization, new-state control construction, transport comparison and safe-trajectory construction are used below only as explicitly identified *author lemmas*, not accepted dependencies. The new selector algebra, source-norm transfer and ambient travel inequality are derived here. No original-source existence proof, microlocal foundation, or job1 proof is declared independently verified.

The source identifiers and exact personal ranges are in DEPENDENCIES.json and PERSONAL_READING.json. No new external-paper theorem is imported. In particular, the specialized complete second-response estimate used below retains W2 §0's inherited N37/classical-calculus boundary.

## 1. What the realized W2 selector actually suppresses

### Statement

For Q=Y or Y2, define the complete response constants M1,Q, M2,Q, M3,Q, C9,Q, Cosc,Q and Cerr,Q on D− using W2 §§1–4, replacing only the observation norm by Q. The actual pair, phases, graph, N* and tau* are unchanged. In this section Pj−=||phi−||Cj is unnormalized; Ah,j− and Ag,j− are W2's original carrier bounds. Set C=Cerr,Y, N=N*, and

    A_Q(N) = alpha²/(128 C) [
          M1,Q P1− N^−14
        + (M1,Q Ag,1−/2) N^−9
        + (M2,Q (Ah,1−)²/2) N^−11
        + (Cosc,Q/2 + Cerr,Q) N^−15 ].                 (1)

Then

    ||R0−R−||Q/e− <= S_Q,
    S_Q := min{ M1,Q G1(N)/e−, A_Q(N) },
    ||R0||Q/e0 <= (||R−||Q/e− + S_Q)/q*.             (2)

Every coefficient in (1) is retained. Negative powers of the realized N are not a claim of uniform smallness when the source or geometry changes.

### Proof and observation costs

W2's complete radius45 weak operator has the same load, same inverse ball and same coefficient derivatives in both norms. For Y2 the sphere45 observation gap is 0.5/k, rather than 1/k. Define Cobs,2 by the full sphere Green representation, differentiating all volume and FF4 observation components through order two and pairing H^(1/2) and H^(−1/2) traces. All constants of the finite sphere atlas and the actual gap are included. In W2 (1.6), replace Cobs by this number; do not change its complete inverse K0 or its graph-extension factors L1,L2,L3. For example

    M1,2=Cobs,2 Pload K0² L1,
    M2,2=Cobs,2 Pload(2K0³L1²+K0²L2).                 (3)

Source C8/C9 bounds follow by the same complete outgoing Poisson formula in W2 (2.1), with the smaller observation separation, the full DtN norms through the required orders, physical density and supported q− reciprocal. Define Cosc,2 by the same finite-test expression (3.12), and C9,2 by the same ninefold integral (3.13). Only these kernel constants change. The phase/symbol frequency threshold N0 is unchanged. Thus the same proof yields the complete Y2 realization error <=tau* Cerr,2/N; it is **not** asserted <=tau*e−/128. No enlargement of the old selector is made.

To see the correlation, write K−=Kord+Kr. W2 (3.1) implies

    ||Kr + N Z_N/2||Q <= Cosc,Q/(2N),
    ||Z_N||Q <= M1,Q Ag,1− N^4
                           + M2,Q (Ah,1−)² N²,
    ||Kord||Q <= M1,Q P1−.                            (4)

The first identity uses Kr=(i/4)Obs E(r−/conj(q−)); all cross carriers and the complete outgoing DtN remain in Z_N. Multiply (4) by tau*/e−. The powers before using the selector are respectively N^−15, N^−10, N^−12, N^−16. Since the *realized* W2 selector gives

    N > 128 C/e−,  hence 1/e− < N/(128 C),            (5)

they become N^−14, N^−9, N^−11, N^−15. Adding the complete error tau* Cerr,Q/(N e−) proves (1). The other bound in (2) follows by integrating the whole-ball first derivative along the straight graph segment, ||rho||C1<=G1. Finally e0>=q*e− proves (2).

In particular job1 (2.2)'s tau* kappa− contribution can be replaced by the bracket (1) without the Cerr,Q term; the realization term is then added separately. This exposes a correlation between the original control price and its realized advance that job1's standalone H4 price did not use.

The C6 side of the same selector gives, without changing any constants,

    G6(N)<=Cgeom/N<delta_geom/2,
    ||q0 composed Psi−q−||C1<=Cq G6(N),
    M45(D0) <= (4/3)M45(D−) in the pulled weak norms.  (6)

Reference/physical norm conversions remain as in W2 §8. This pays actual low-order persistence, not a small absolute inverse norm. Cgeom contains P6− and carrier constants. It contains no new D0 control and no separately paid incoming56 perturbation threshold. W2's higher-order bounds contain Ah,j− alpha N^(j−7); for j>7 the available upper estimate can grow. It supplies no uniform high-derivative chart/kernel price at D0. This is an upper-estimate limitation, not a lower bound on an actual derivative.

If r−=0, do not invent N*. Use W2 (7.4) and

    S_Q^ord = [tau* M1,Q P1−
                   +(M2,Q/2)tau*²(P1−)²]/e−.         (7)

Then (2) holds with S_Q^ord. For example its second summand is <=tau* M2,Q(P1−)²/[256 max(1,M2,Y(P1−)²)]. The old ordinary selector pays its own finite update, not a new quarter-target pair.

## 2. A source-dependent Y2 bound, without reselection or inward continuation

### Statement

The original complete source and physical-transfer formulas provide an explicit bound B2− for ||R−||Y2/e−. Consequently

    L2,0 := ||R0||Y2/e0 <= B2,0 := (B2−+S_Y2)/q*.     (8)

This is a priced relation to the upstream quantity in job1 §10. It does not bound all renewed control prices by macro constants alone.

### Proof: full source, full transfer, actual outer path

Let s=2pi/n, ell=||L||X, eta be W1's original source angle, kappa=47/64 and t0=1/4. None is reselected. On the original fixed housing define K_j^(2), j<=5, by taking the full Y2 norms of its physical Poisson/FF4 kernel derivatives in the source variable. The observation region is separated from that housing. The kernel proof in affc §1 applies verbatim after differentiating twice in the observation variable: use the housing's own complete radius45 inverse and DtN/trace bounds, not the inner microbody's inverse or an inward estimate from Y. These are new finite gap-dependent constants.

Here is an explicit way to carry the source remainder. On the *same* source rows, affc §§2,4 give

    H=H0−s²D+E_H,   ||E_H||Y2<=C_H,2 s³,
    rho_src=1−s²r_D+epsilon_rho,
    |epsilon_rho|<=C_rho s³,   |rho_src|<=5/4.          (9)

C_H,2 is the sum of: the periodic quadrature bound Cquad,2 s^4; K_0^(2) times the existing row-perturbation and feedback s^8 bounds; the existing balancing-row s^4 bound times K_0^(2); and the endpoint/column Taylor s³ bound using K_1^(2) and the fixed row derivatives. Divide these displayed *bounds*, not an unknown residual, by s³ and use s<=1 to form C_H,2. Cquad,2 is the four-derivative Fourier bound (affc (2.1)–(2.2)) with K_j^(2). C_rho is the already paid scalar quotient Taylor constant from the same complete far field. No smaller source neighborhood or larger n is required: rho_src and its scalar inequalities have not changed.

Since H0 c0=Pg and L=Dc0+r_D H0c0, direct expansion gives

    Rsrc−s²L = −rho_src E_H c0
             +s²(rho_src−1)Dc0
             −epsilon_rho H0c0.

Thus one may take

    C_R,2=(5/4)|c0| C_H,2
            +(abs(r_D)+C_rho)||Dc0||Y2
            +C_rho||H0c0||Y2,
    ||Rsrc−s²L||Y2<=C_R,2 s³.                        (10)

This derives the new observer estimate from the actual finite-source formulas; it is not an inference ||error||Y2<=constant ||error||Y for arbitrary outgoing fields.

Keep all of ac6 (8.3)'s actual aperture/coefficient moduli at the already chosen h. Define

    e_H,2=sqrt(3)[K_0^(2)e_mass+K_1^(2)d_ap M_TV],
    E2=C_bg K_0^(2)h³+e_H,2 C_c+(H_K,2+e_H,2)e_c,     (11)
    e_c=2(Delta_b+k Delta_G C_c)/(k g_K).

H_K,2 is the complete three-column norm on the original finite box, bounded by the source measures and these kernels. The same physical trace measures, full complementary trace, original load, Gram cross terms and all three coefficients enter (11). The exact normalized matrix equation and its original Delta_G<=g_K/2 threshold are unchanged. Applying the Poisson formula to those measures proves the physical error <=E2; the source representation is used only on this initial body.

When the three original denominator bounds are positive, put

    chi2=max{1,K_0^(2)/K_0^+,K_1^(2)/K_1^+,H_K,2/H_K,+}.

Termwise comparison of the nonnegative bounds proves E2<=chi2 Eplus. The original h already satisfies Eplus<=s²ell eta/32. If a denominator bound is zero, use (11) directly instead of this ratio shortcut; no division by zero or new selector is permitted.

For the actual first outer path, define C_V,2 by W1 §2's full macro inverse derivative with Cobs,2 and its gap 0.5/k. Then ||V_u||Y2<=C_V,2 and a<=t0(1+eta/16)s²ell/v0. Integrating that *actual* path and using e−>=kappa(1−eta/16)s²ell proves

    B2− = [ ||L||Y2/ell + C_R,2 s/ell
               + E2/(s²ell)
               + t0(1+eta/16)C_V,2/v0 ]
                                      /[kappa(1−eta/16)]. (12)

This bound is valid also under the zero-denominator convention. In the positive-bound case it has the useful already-paid substitute

    C_R,2 s/ell + E2/(s²ell)
       <= [C_R,2/max(1,C_R,+)+chi2] eta/32,             (13)

because W1's actual n paid max(1,C_R,+)s<=ell eta/32. The observation/kernel ratios in (13) must be recorded; they are not one by convention. Formula (8) now follows from §1, using the complete deformed W2 solver rather than (11) on D0.

## 3. Actual substitution into the quarter-target entry test

Use the same-state target Tq=e0 V/(4v). The complete optical identity gives |ell_D0(R0−Tq)|<=3gamma e0²/2. Its denominator is >=m_B/2, so its projected target obeys

    ||Zc,q||Y2/e0 <= B2,0+||V||Y2/(4v)
                                      +3gamma e0 C_W2/m_B. (14)

C_W2 is B's own complete trace-lift/weak-inverse bound with the new observation gap. The last term is <=3 C_W2/(512 C_W) by the original Y reserve. This is a paid ratio, not an assertion that the Y2 optical correction is <=e0/128. In Y it is <=3e0/512<e0/128.

For job1's strong-observation construction, retain its separate incoming56 inverse at D0, source sphere45.75/k, pairing sphere45.625/k and the nested collars (45.56,45.69)/k and (45.59,45.66)/k. The outgoing source-to-Y gap is 0.25/k. Its C_Q2 includes that sphere map, trace lift, full incoming inverse, complete H6 collar constant, real physical-area tests using q and 1/q, density and reciprocal density, cap solve and the actual finite corridor propagation. These factors have no new bound supplied by (5). With beta2=2^(−J2−1), its author price becomes the concrete source-dependent quantity

    Bhat_q=[C_Q2 (B2,0+||V||Y2/(4v)
                        +3gamma e0 C_W2/m_B)]^(1/beta2)
                                      128^(1/beta2−1),
    P_m^cert=Cmol,m Bhat_q
                  max{sigma0^(−m−1),(128 Csm Bhat_q)^(m+1)}. (15)

All constants in (15) belong to D0 and this observation construction. X-only control instead uses (2) with Q=Y and the original incoming source geometry; the price issue below remains.

There is a useful first-block-only extension. In the fixed safe environment, the complete ambient derivative proof of §5 also holds in Y2, with its separately priced Cobs,2. Call that constant M_amb,2. For any actual prefix of C1 debit d, before the residual first falls below e0/2,

    L2(D)<=2[B2,0+M_amb,2 d/e0].                       (15a)

This follows from ||R(D)||Y2<=e0 B2,0+M_amb,2 d and the actual residual lower bound on that prefix. It avoids an infinite observation-space hierarchy for this one finite block. It still charges the complete forward inverse and the 0.5/k gap, and supplies neither the new chart/kernel bounds nor an affordable debit for halving. It is not a uniform estimate as e0 varies or over infinitely many blocks.

The direct t=1 WindowIII requires, *before a frequency can help*, at least the following ordinary rows in its sufficient certificate:

    e0 P6^cert <= eta6/3,
    (M2,0/2)e0 (P1^cert)² <= epsilon, epsilon=1/1024.   (16)

For the actual selected ordinary profile its norm may be cheaper; (16) is the conservative price-based test, not a necessary physical inequality. Even replacing P1^cert by the sharper H4-to-C1 bound Cemb Cmol,H4 Bhat_q leaves an unpaid comparison. The graph allowances eta_m must already pay the actual ambient extension, inverse/composition factors, complete analytic graph ball and conormal/geometry margins.

For clarity, one of the *additional* interval comparisons is

    max{N0,new,1,Cosc,0/(2epsilon),
           [C_leak,L,0/(epsilon sqrt(e0))]^(1/(L−1/2))}
       <= [epsilon/(Cnl,0 sqrt(e0))]^(2/13).             (17)

The other upper bounds and the integer test are still required as in job1 WindowII. Neither (16) nor (17) is established on D0. Substituting the actual source scale gives

    q* kappa(1−eta/16)s²ell <= e0
                             <=(1+eta/16)s²ell.        (18)

W1's small s paid macro optical/source conditions before h and before these consumer prices. W2's huge N paid a tiny **advance**, not a new reduction of e0 to that inverse/control scale: its lower factor q* is at least 79/128. The inherited complete inverse bound can contain C_design[1+2/(k g_K t_h²)], t_h=h³ exp(−mu_ch/h); q-chart inverses, physical density derivatives and new kernel orders retain their own factors. No estimate relating the right side of (18) to (15) and eta6 has been obtained. Finiteness of all these factors cannot establish (16).

This is the precise outcome of the entry attempt: the inherited normalized observation cost is now better accounted for, including L2,0, but the actual sufficient interval is **not certified**. It has not been proved empty. A failure of the certified upper prices in (16) would still not prove impossibility of physical entry.

## 4. Correlated transported controls: the remaining finite-prefix price

The same attempt also tests reuse of one quarter-target pair. Transport phi as a scalar and r as r_Phi composed Phi=r/J_surf. This keeps the physical mean zero; q's scalar normal transform is separate. Conditional on job1 (7.3)'s complete transport comparison, set H0=||(phi0,r0)||H4 and let C_K be its full inverse/trace/q/density constant. If actual step weights a_i>=0 sum to one, then

    ||R_M−R0−K0||Y
       <= C_K H0 sum_i a_i ||Phi_i−I||C6 + sum_i ||E_i||Y. (19)

Together with the initial quarter-target error <=3e0/128, the payments

    C_K H0 sup_i||Phi_i−I||C6 <= e0/128,
    sum_i||E_i||Y <=e0/128                              (20)

would give e_M<=37e0/128<e0/2. This uses correlation, not renewed accuracy of each transported target. To implement it one must also pay the actual graphs and whole paths. Normalizing the transported pair by the fixed e0, its certified order-six graph cost per unit a_i is

    e0 [Ah,6,i N_i^7/delta_i
                       +(Ag,6,i/2)N_i^10+P6,i],        (21)

followed by its actual ambient chain factors. With fixed family/frequency, making steps smaller raises the first coefficient in (21). W2 suppression (5) does not supply (20) and a unit accumulated weight within the available travel budget. No finite prefix meeting these conditions is constructed. Equation (21) is a cost majorant; its poor behavior is not a lower bound on true cost.

## 5. Positive residual floor for the sufficiently small safe schedule

### Statement

On the actual D0 safe environment, there is a forward-defined M_amb<infinity such that any concatenated legal ambient path with total C1 Eulerian debit d satisfies

    ||R(t)−R0||X <= M_amb d(t),
    e(t) >= e0−M_amb d(t).                             (22)

In particular, conditional on job1's finite-step/safety author lemmas, a fully specified smaller choice of its debit schedule gives an actual strictly descending smooth trajectory with

    e(t)>=3e0/4>0 on every segment,
    e_infinity>=3e0/4,
    sum_n tau_n <= (32/15)log(4/3) < (32/15)log 2.      (23)

This statement concerns an explicitly budgeted trajectory on the same physical object. It does not assert that job1's unspecified original value of b_flow already meets the new inequality.

### Proof and source-dependent debit

Use D0 as the fixed reference and the complete radius45 weak form, unchanged load and observation outside the ambient support. Let K_safe bound the pulled inverse throughout the safe C6 environment, Cobs,X the sphere45-to-X map, and L_A a bound for the first coefficient/form derivative per ambient C1 displacement. These are obtained from the same finite det/inverse matrix derivatives as W2 §1; no wall portion is removed. If the path is Phi'=v composed Phi, its strict C1 map bound gives ||Phi'||C1<=2||v||C1 (enlarging the norm convention constant to two). Resolvent differentiation gives

    ||dR/dt||X <=2 Cobs,X Pload K_safe² L_A ||v||C1.

Take this expression's coefficient as M_amb. Integration proves (22), including intermediate paths. The incoming56 and higher geometry bounds are still required for the safety/control construction, though not for this forward inequality itself.

Use the strictly positive *already paid* lower bound

    e_low=q* kappa(1−eta/16)s²ell <=e0.

Before any new prefix, set

    b=min{b_flow,e_low/max(1,M_amb)},
    b_n=b 2^(−n−3),   s_n=n+6.                         (24)

Job1's finite selector permits these positive prescribed debits, with c_(n,m)<=b_n for m<=s_n. Thus total C1 debit is <=b/4. Formula (22) implies e(t)>=e0−e_low/4>=3e0/4, while the C6 budget remains inside the same fixed environment. The same-tail construction supplies smooth convergence conditionally on that author lemma; (22) then applies also at the limit. The residual upper recurrence gives (15/32)sum_(n<M)tau_n<=log(e0/e_M)<=log(4/3); taking the supremum proves (23).

This is an actual lower-bound obstruction for the travel class d<=b/4. In contrast, (16)–(17) are uncertified sufficient upper-bound tests. Neither statement rules out a larger affordable debit, different profiles, correlations, or another legal W3 control. If an already frozen schedule is to be tested, use its actual cumulative debit in (22); do not retroactively replace its prefix by (24).

A compact smooth limit with positive residual permits a fresh positive step if the author renewal lemma applies there. It does not provide a half block within the old debit cap: every halving path confined to this neighborhood must have d>=e0/(2M_amb). Additional local controllability cannot remove this necessary travel. Thus compactness alone does not pay progress.

## 6. Boundary and reproduction

New relative to job1: the realized-selector correlation (1); the full-source upstream transfer (10)–(13) and actual L2,0 bound (8); their explicit substitution (14)–(18) identifying what suppression does not buy; and the strictly positive residual floor plus finite total-advance bound (23) for schedule (24). The transport calculation (19)–(21) diagnoses the same entry attempt and is not claimed as a newly paid block.

No actual halving, unit transported weight, or finite startup prefix with a useful accumulated advance has been paid. The single first open arrow remains: **actual D0 data imply a finite residual-halving update/block within its actual remaining ambient budget**. In the tested one-graph route the first unpaid price comparison is (16), followed by the remaining window and whole-path conditions. A source-dependent boundary has been sharpened, not a physical impossibility established.

Reproduce by checking the frozen source hashes/ranges, substituting the *realized* W2 constants in (1)–(7), the original aperture and source data in (9)–(13), and then (15)–(18). Check the powers and nonnegative coefficient comparisons algebraically. For the diagnostic use the actual derivative constant and (24). No numerical PDE solve, scan, model search, verifier, Horizon, Lean build, publication or native registration was performed. The original full target remains in data/W3_ENTRY.md; this is a partial supplement, not a proof of that target or a verified blueprint.
