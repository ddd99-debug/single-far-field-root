# Exact finite window coupled to the proposed H4 safety certificate

Status: AUTHOR/UNVERIFIED; internal continuation of SAFETY_CERTIFICATE.md. No fact is asserted. All quantities concern the same D0 and fixed quarter-target. There is no change of n,h,B,k,d, illumination, source selection, modes, normals or area.

## 1. Prices of the actual pair

Let R0=Obs(U_B-U_D0), e0=||R0||X>0, v=||V||X>0 and Tq=e0 V/(4v). Fix the actual real smooth pair (phi0,r0) from the inherited W3 strong-observation construction, with

    integral_Gamma r0 dS0=0,
    K0=Obs[E_D0^+(q0 phi0)+(i/4)E_D0^+(r0/conjugate(q0))],
    ||R0+K0-Tq||Y <= 3e0/128.

The existence and prices of this pair are used only at the exact scoped W3 interface. They are not a newly verified W4 fact. Set phibar=phi0/e0, rbar=r0/e0, p_H=||phibar||H4(Gamma), and p_m=||phibar||Cm(Gamma). Separate the ordinary p_m from phase-profile derivatives throughout.

The already-paid bound is

    p_H <= H_cert := C_mol,H4 Bhat_q,
    p_1 <= C_emb,H4->C1 H_cert.                                 (P1)

Here Bhat_q is exactly W3 author002(15), retaining the separately paid incoming56 inverse, upstream B2,0, the physical density and reciprocal, actual q charts and finite corridor exponent. None of those quantities has been removed or made uniform.

The higher-order ledger admits a further elementary sharpening for the SAME original mollification scale sigma=min(sigma0,(128 C_sm Bhat_q)^(-1)). In two chart dimensions,

    p_m <= C'_m Bhat_q max{1,sigma^(-(m-3))},  m>=4,              (P2)

and the corresponding bound holds for rbar with its own density constants. To prove it, let f be the unsmoothed H4 control. For |alpha|=m>=4 choose beta<=alpha with |beta|=4. The weak-derivative convolution identity and Cauchy--Schwarz give

    ||D^alpha(rho_sigma*f)||infinity
      <= ||D^(alpha-beta)rho_sigma||L2 ||D^beta f||L2
      = C_alpha sigma^(-(m-3)) ||f||H4.

Lower derivatives are bounded with all available input derivatives on f; the maximum with 1 covers sigma>1 and the lower-order terms. Coordinate-to-physical Cm comparisons are finite. For the phase control use exactly r_sigma=m_density^(-1)rho_sigma*(m_density r_raw). The finite Leibniz formula retains density derivatives through four in the H4 input product and inverse-density derivatives through m at the output. Zero extension is legitimate for the H4_0 supported raw controls. The physical zero mean remains exact. The constants C'_m include those density/coordinate derivatives; H4 has not been declared to embed in C6.

Thus the ordinary C6 debit still includes a potentially large finite factor Bhat_q max(1,sigma^(-3)); it is not free. The old cruder displayed P6_cert used Bhat_q sigma^(-7). Formula (P2) sharpens accounting for existing data, while the main new safety row uses (P1), with no sigma loss at all.

## 2. Full carrier branch, with both bounds on the integer frequency

Assume r0 is not zero. Use the complete W3 homogeneous carriers built at D0 for this pair, including their positive background, cross carriers, compensation, full outgoing DtN and smoothing part. With a nonnegative weight a>0 put x=a e0 and delta=sqrt(x N). The same actual graph is

    rho(u)=u delta hbar_N + (u^2 delta^2/2) gbar_N
                                      + u^2 x phibar,  0<=u<=1.

Keep the original actual constants a_h=A_h,1, a_g=A_g,1, M2,M3,C_nl,C_osc and C_leak,9 in Y. They are all constructed before N. Use nine integrations by parts; this is a fixed finite order, not an unpriced all-order limit. Define A_h,H and A_g,H by explicit physical H4 derivative sums, so

    ||hbar_N||H4 <= A_h,H N^4,
    ||gbar_N||H4 <= A_g,H N^7,
    G_H(N)=A_h,H sqrt(x)N^(9/2)+(A_g,H/2)x N^8+x p_H.            (P3)

One admissible construction is to multiply the known C4 carrier bounds by the fixed finite H4/C4 comparison constant (including area and atlas). This does not pretend that phase-profile high derivatives are inexpensive. A sharper H4 carrier calculation can replace these majorants if separately proved.

SAFETY_CERTIFICATE(S11) supplies eta_H before the pair/frequency is tested. Requiring G_H<=eta_H keeps the whole actual path and all straight/mixed Taylor segments inside both the new complete safety certificate and the C1 analytic response ball.

The full realization error remains exactly the inherited six-term estimate

    ||E||Y/x <= C_leak,9 N^(-8)/delta + C_osc/(2N)
              + C_nl delta N^6
              + M2 p_1[a_h delta N+(a_g/2)delta^2 N^4
                                             +delta^2 p_1/(2N)]. (P4)

This includes ordinary square, ordinary/oscillatory mixing, complete second response, all cross carriers and the whole-ball cubic remainder. On rho(u) it is an absolute path error bounded by the same right-hand side times x; no division by u^2 is used.

Set epsilon=1/1024. With zero-term conventions, define

    N_min=max{N0,1,C_osc/(2epsilon),
                    [C_leak,9/(epsilon sqrt(x))]^(2/17)},

    N_max=min{
        [epsilon/(C_nl sqrt(x))]^(2/13),
        [epsilon/(M2 p_1 a_h sqrt(x))]^(2/3),
        [2epsilon/(M2 p_1 a_g x)]^(1/5),
        x^(-1/7),
        [eta_H/(3 A_h,H sqrt(x))]^(2/9),
        [2eta_H/(3 A_g,H x)]^(1/8)}.                            (P5)

The frequency-independent conditions are

    x p_H <= eta_H/3,
    (M2/2) x p_1^2 <= epsilon,
    ceil(N_min) <= floor(N_max).                               (P6)

If these tests pass, choose the finite integer N=ceil(N_min) and delta=sqrt(xN). The six response terms are at most epsilon each. The bound x^(-1/7) is precisely delta N^3<=1. The last two upper bounds plus the first row of (P6) give G_H<=eta_H. Hence ||E||Y<=6x/1024<x/128, all paths are physically legal, and every used response estimate is eligible. This is a finite selection rule, not 'N sufficiently large and delta sufficiently small.'

For the unit quarter-target update use a=1, x=e0. This paragraph is a conditional consequence of the NEW safety estimate, not a claim that (P6) is paid at D0. Actual entry into (P6) is the remaining issue.

No smallness restriction on C5/C6 graph norms has been silently retained. Instead, for each required finite m record

    G_m=A_h,m sqrt(x)N^(m+1/2)+(A_g,m/2)xN^(m+4)+x p_m,          (P7)

then insert B_m=E_mG_m into the full inverse/Eulerian polynomial (S12). Its m=6 value bounds the actual c_6 in the fixed ambient frame. This is the path-specific safety alternative of PROBLEM section4 item4. If a separate fixed scalar C6 debit cap is additionally imposed by another argument, its extra inequality c_6<=that cap is still owed; this candidate does not erase it.

## 3. Higher inputs actually consumed

Before selecting N, pay the same fixed D0 inputs as the complete W3 formula: the full weak outgoing45 inverse and original load; C1 graph-extension and the first three matrix/form derivative bounds defining M2,M3; the full physical Poisson/FF4 kernels with observation derivatives through two; source C8 for the second-response tests and C9 for leakage; physical q and reciprocal, cutoffs and density through the corresponding orders; all fixed amplitude and phase derivatives; phase separations; the finite symbol seminorms of the full DtN and its smoothing kernel listed in W2 section3.11; and the H^(m+3)->H^(m+2) full DtN bounds used to form each A_g,m.

For the C8/C9 kernel rows, W2 section2.2 uses free source derivatives through 11/12 and gives a conservative fixed wall-atlas input through16. This same finite source list is retained; lowering the safety norm does not lower those already consumed kernel inputs. The fixed-state smooth pair and (P2), with density constants, price each higher profile order. To record (P7) at m=6, amplitude/phase/q derivatives through9 and the corresponding DtN norms are required. Any still higher endpoint/restart order is entered explicitly at that order via (P7) and the field/atlas recursion of section6 of the certificate. All these are finitely many prices for a finite chosen path, and may be very large.

This distinguishes paying high-order values from demanding that all of them be small. No high-order quantity is bounded just because the H4 safety radius is small. No unknown uniform high-order constant over an H4 ball is used.

## 4. Ordinary branch

If r0=0, use rho(u)=u a phi0. There is no N, delta, tensor background, oscillatory error or mixed term. A sufficient one-step certificate is

    x p_H<=eta_H,
    (M2/2)x p_1^2<=1/128,
    x=a e0.                                                     (P8)

The complete whole-ball Taylor estimate gives ||E||Y<=x/128. The path H4 bound is x p_H and the actual Cm graph/path bounds are x p_m; the Eulerian costs use (S12). For a=1, the same endpoint/restart conclusions below follow. This branch cannot be excluded merely because a carrier window is not certified.

## 5. Endpoint and restart, conditional on actual window payment

For a=1 in either branch,

    R1=R0+K0+E,
    ||R1-Tq||Y<=3e0/128+e0/128=e0/32,
    7e0/32<=e1<=9e0/32<e0/2.                                   (P9)

Since (R1,V)_real>=(7e0/32)v and ||R1||<=9e0/32, the endpoint angle is at least7/9. This exceeds the fixed mu=eta/8<=1/8 from the original W1/ac6 input. All outer predicates depending monotonically on e improve, the fixed B and its fields remain unchanged, and the gap-next-use margin was independently preserved in r_H. The endpoint actual transverse-zero, nonzero-support, density and complete inverse certificates are (S7)--(S10). The endpoint is the actual material (I+H_rho(1))(D0), with its own complete unit-plane solution, not a continued old source formula.

Let C_obs,2 denote the complete sphere45-to-Y2 observation constant with its 0.5/k gap. Form the C1 whole-ball derivative bound M1,2 from the same complete inverse/load and this observer. With B2,0 from the inherited actual-source estimate and S_Gamma,1 as above,

    ||R1||Y2 <= e0 B2,0+M1,2 S_Gamma,1 G_H,
    ||R1||Y2/e1 <= (32/7)[B2,0+M1,2 S_Gamma,1 G_H/e0].           (P10)

This uses a complete forward increment, not inward continuation of a Y estimate. With the actual endpoint higher-order field/chart data already charged, rebuild its source sphere45.75, pairing sphere45.625, physical H4 tests and finite buffered corridors. This gives finite C_Q2,1, beta2,1, C_sm,1, C_mol,m,1 and sigma0,1. For a next ordinary half-target, for example, the explicit renewed price is

    Bhat2,1=[C_Q2,1 (L2,1+||V||Y2/(2v)
                       +4 gamma e1 C_W2/m_B)]^(1/beta2,1)
                                         128^(1/beta2,1-1),
    sigma_1=min{sigma_{0,1}, [128 C_{sm,1} Bhat_{2,1}]^(-1)}.    (P11)

All symbols here refer to actual endpoint forward data. The notation sigma0,1 means the endpoint support scale, not the number1. Its smooth pair has the H4 price and higher prices constructed by the same finite procedures. Formula (P11) is a finite restart certificate, not a promise that the next useful block is affordable. If an exact zero endpoint occurs in some other path, normalization by that residual is stopped; (P9) itself has a positive lower bound.

There is no intermediate renewal in this one-graph argument. Hence the whole physical path need not satisfy the small-step tau_cap derived to preserve every intermediate residual predicate. Legal fields, actual q supports and complete inverse/graph-ball eligibility ARE imposed along the entire path. Every consumer requiring additional intermediate qualification must still pay it.

## 6. First unpaid comparison and conclusion grade

| Quantity | Old conservative sufficient row | Proposed new row and payment |
|---|---|---|
| Independently usable safety | small cumulative C6 budget from b_flow | fixed r_H from (S10), actual path satisfies sup H4<=r_H; no future success enters its definition |
| Ordinary geometry | e0 C_mol,6 Bhat_q max{sigma0^(-7),(128 C_sm Bhat_q)^7}<=eta6/3 | e0 C_mol,H4 Bhat_q<=eta_H/3; actual p_H can be used instead |
| Ordinary quadratic response | (M2/2)e0(P1_cert)^2<=1/1024 | (M2/2)e0 p_1^2<=1/1024; H4 embedding is available but this row is not solved |
| Carrier geometry upper frequencies | separate small Cm allowances through m=6 | the H4 rows in (P5); actual Cm costs remain (P7),(S12) |
| Full operator, leakage, mixed response and integer test | all W3 terms | every term remains in (P4)--(P6) |
| Endpoint restart | renewed complete data needed | formulas (S7)--(S12),(P9)--(P11), conditional on window payment |

The improvement changes the actual input norm required by the safety proof. At the level of the inherited price majorant, it changes a small-sigma eighth power of Bhat_q to a first power in the ordinary geometry row. It does not prove a numerical gain in the overall fixed-instance window: eta_H contains the fully paid reference H4 forcing norm T4 and other microscopic constants, and phase/kernel prices may still dominate.

The first unpaid formula in this concrete new certificate is

    e0 p_H <= eta_H/3
    (sufficiently: e0 C_mol,H4 Bhat_q <= eta_H/3),               (OPEN-H)

followed by (M2/2)e0 p_1^2<=1/1024 and ceil(N_min(e0))<=floor(N_max(e0)). No fact in this project currently proves these inequalities at D0. Their negations are not proved either. The directional test (S8) is an additional possible check, but no source/target relation making its actual D_b small has been derived in this round.

Recommended classification for coordinator review: a new proposed safety/price relation, AUTHOR/UNVERIFIED, potentially W4_TARGET_PRICE_PARTIAL after a valid gate; not W4_FINITE_HALF_BLOCK_PROVED and not W4_SCOPED_OBSTRUCTION. The first source-price route being investigated by worker max remains separate; this certificate can support a genuine actual control once its prices are known.
