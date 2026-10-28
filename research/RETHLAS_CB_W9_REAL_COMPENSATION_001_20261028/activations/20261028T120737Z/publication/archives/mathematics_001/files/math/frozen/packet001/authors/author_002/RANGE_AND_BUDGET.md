# Range, finite remainder and complete cost — AUTHOR_RESEARCH

All quantities refer to the one affine path u(lambda)=u1+lambda xi from E_*. This is a sufficient-range calculation, not a claim that the path fails beyond that range. No a,h,n,cutoff or profile is reselected.

## Original selector audit

BE009's finite design retains all tube transverse modes, entrance/exit cells, complete receiver, complementary inverse, six-real root and fixed complex-u bound. AFFC uses the original independent compact beta/A boxes, positive full Gram lower bound g_K, and the original source branch. The original n is fixed by its quadrature/source and optical predicates. The original dyadic h is fixed after n by the root/complement conditions, geometry and rounding conditions, aperture/kernel errors, Gram reserve Delta_G<=g_K/2, and E_plus bounds (including the scoped W4/W6 stronger Y budgets).

In particular E_plus contains the full background and source coefficient errors, not just the intended two active coordinates. The row perturbations, removed row, positive three-strength balance, one fixed feedback row, and the real interpolation A_tau are retained. The complete leading L contains its passive scalar correction r_D P g; r_D is determined by the linked plane load and radiation Gram. The actual gamma_3 is not zeroed.

The original outer amplitude is a=(I,V0)_R/(4v0^2); AC6 fixes the macroscopic profile and reserves before the microscopic choice. Inspection of these original arguments supplies no inequality involving the new total-direction collar derivative, the new A1, or the new second response. An additional phrase 'for sufficiently small h' cannot pay one. A failed sufficient upper estimate does not show the actual response is large.

## Actual sufficient geometric window

Let r_map be an original fixed real u radius on which the actual cutoff map has ||DT_u-I||<1/2 and the stated support/identity properties. Let r_u=c_u h^2 be the retained complex coefficient radius. Put

    r_safe=min(r_map,r_u), d_safe=r_safe-|u1|>0,
    lambda_geo=min(a,d_safe/(2|xi|)),

with division by zero interpreted as +infinity if xi=0. The retained original root is inside these balls. Thus the real path through lambda_geo stays in the original safe root-map range, without constructing a new root branch. The factor 1/2 leaves a strict parameter reserve. This interval may be much smaller than a; no quantitative coverage of a has been proved.

Y_lambda=T_(u1+lambda xi)T_u1^-1=Id+lambda X. Its actual inverse exists in this range. The original control support is protected away from housing/port joins, fixes their attachments, and maps the housing C to itself. Xi is the original global smooth autonomous flow. Thus Psi transports the whole material, hidden fluid and every wall; topology and connectedness are preserved. No ambient support commutation is assumed. Since both legs are identity near B_a and sphere45, the fixed outer reference and weak load are unchanged.

The outer gap is at least delta-2a||f||_inf>127delta/128: the root map preserves C, and the collar displacement is at most a||f||_inf. A marked original clearance b_ch=c_geo h/k becomes at least b_ch/I_Psi, where I_Psi=sup||DPsi^-1|| on the geometric interval. No lip is presumed to remain on the plateau; Xi uses the full radial ODE, including chi'.

Here is a conservative complete reach price that can be computed from the maps. Set L_Psi=sup||DPsi||, I_Psi=sup||DPsi^-1||, M_Psi=sup||D^2Psi|| and r0=c_geo h^2/k. Then

    r_new >= r0/[L_Psi I_Psi^2(1+r0 I_Psi M_Psi)] >0.

To see the bound, transform a normal by DPsi^-T and use the original normal-chord bound |nu_x.(y-x)|<=|y-x|^2/(2r0). Taylor's remainder is at most M_Psi|y-x|^2/2; normal normalization costs L_Psi, its inverse factor costs I_Psi, and the chord conversion costs I_Psi^2. The resulting normal-chord inequality yields the displayed tubular radius on the complete embedded boundary. All quantities are global ambient derivative bounds, so the estimate covers pairs of distinct walls as well as local curvature. This conservative price is not substituted by the larger unperturbed reach.

Physical normal, area and conormal on a zero-wall pullback obey

    nu_new composed Psi=DPsi^-T nu/|DPsi^-T nu|,
    J_surf=det DPsi |DPsi^-T nu|,
    q_new composed Psi=|DPsi^-T nu| partial_nu(U_new composed Psi).

The last formula does not replace the new solution by the old one. Complete wall charts are obtained by transporting the original atlas and, if required, subdividing at a scale bounded by r_new and the finite velocity/derivative bounds. No fresh response qualification or endpoint reentry is inferred from geometry alone.

## A quantitative small interval for the full operator, without a complement assumption

Use the fixed E_* H1 norm. For j_s,C_s of the actual Psi_s define

    b1=sup_(0<=s<=lambda_geo)(||partial_s C_s||_inf
                                      +k^2||partial_s j_s||_inf),
    b2=sup_(0<=s<=lambda_geo)(||partial_s^2 C_s||_inf
                                      +k^2||partial_s^2 j_s||_inf).

These are explicit finite coefficient prices from the known Xi_s and Id+sX, with physical cutoff, k and inverse-map factors. They are not derivatives of a C0 field estimate. Let kappa_0 be the entrance full-inverse upper bound in PROOF P5 and set

    lambda_*=min(lambda_geo,1/(2 kappa_0 b1)),
    lambda_*/a=min(1,d_safe/(2a|xi|),1/(2a kappa_0 b1)).             (R1)

Zero denominators again mean +infinity. The form difference has norm at most s b1, so a Neumann series yields ||B_s^-1||<=2kappa_0 on this sufficient interval. This is an actual positive window on the same path. The formula for lambda_*/a is the reported ratio; it has not been bounded below by 1 or any useful amplitude fraction. Full real exterior uniqueness in fact holds on the geometric interval, but it supplies no better priced uniform inverse here. Moment-complement invertibility along that interval is neither inferred nor required for this full-operator estimate.

## Second response and remainder price

Let P_p=||L_p|| in the same dual norm and C_O the complete outgoing observation norm. Let L_resp be the retained outer-response Lipschitz bound, so ||dot V_s||_Y<=L_resp on the original outer interval. By PROOF P6 a sufficient second-response price is

    K2=L_resp+C_O P_p[2(2kappa_0)^3 b1^2+(2kappa_0)^2 b2].         (R2)

It follows on [0,lambda_*] that

    F^c_lambda=F0+lambda D_comp+R2(lambda),
    ||R2(lambda)||_Y<=lambda^2 K2/2.

The repeated term includes every moving load implicitly through the complete weak inverse. The affine path's second material acceleration is DW W+2 DW X, whereas its Eulerian acceleration is DW X-DX W-DX X at zero. The induced second j,C derivatives, including B2=D(DW W+2DW X), are retained in b2. Re Z is not constant for lambda>0; the quadratic term contains B''(w_i,w_j)-2B'(w_i,T_N B'w_j) wherever this Schur differentiation is defined.

K2 is finite, not paid. The displayed value a^2 K2/(2S)=(a^2/(2S)){L_resp+C_O P_p[16 kappa_0^3 b1^2+4 kappa_0^2 b2]} is a formal budget entry; it bounds the remainder at a only if lambda_*>=a (or a separate interval estimate is supplied). This coverage is unproved. No finite detuning or source remainder has been silently set to zero.

## Complete physical cost, including the source prefix

From D_src(3/5) to E_* the actual debit remains

    Cost_src,m=int_(3/5)^1 ||v_src(t)||_Cm dt <=(2/5)C_src,m.

C_src,m is the original AFFC/W4 forward price

    Pi_m[U_1+C_rad_(m,k) h^(2-2m) B_(beta,1)],
    U_1=J_L F_10(h).

Pi_m contains the full derivative, inverse and composition sums; C_rad includes patched physical radius changes, roundings, joins and their fixed outer cutoff. F_10 is obtained from the full complementary inverse/coefficient/moment derivative recursion, not from an idealized source amplitude. Reading W4 within its scoped fact does not reopen or recertify its unconsumed restart claims.

For the new leg,

    v_Y(s)=X composed (Id+sX)^-1,
    v_total(s)=W+(Xi_s)_*v_Y(s),
    Cost_m(lambda)=Cost_src,m+int_0^lambda ||v_total(s)||_Cm ds.     (R3)

For a fully finite derivative recipe let x_r=||D^rX||_inf and let A_r(s) bound D^r(Id+sX)^-1. A_1 may be taken from the actual inverse T_* T_u^-1. If s x_1<1, the optional sharper A_1=(1-s x_1)^-1 is allowed; it is NOT assumed throughout lambda_geo. For r>=2, inverse differentiation gives

    A_r <= A_1 s sum_(pi partitions of {1,...,r}, |pi|>=2)
                            x_|pi| product_(Q in pi) A_|Q|.

This uses the actual inverse A_1 and therefore remains valid without the optional smallness condition. Let B_0=x_0 and

    B_r=sum_(pi partitions of {1,...,r})
                            x_|pi| product_(Q in pi) A_|Q|.

These bound D^r v_Y. Put D_j(s)=||D^j Xi_s|| and I_j(s)=||D^j Xi_-s||, obtained by differentiating the original flow ODE (D_1,I_1<=exp(s||DW||), higher orders by the finite product recursion). For h_s(z)=DXi_s(z)v_Y(s,z),

    H_r(s)=sum_(q=0)^r binom(r,q) D_(q+1)(s) B_(r-q)(s).

Then ||D^r[(Xi_s)_*v_Y]|| is bounded by

    P_0(s)=D_1(s)B_0(s),
    P_r(s)=sum_(pi partitions of {1,...,r})
                            H_|pi|(s) product_(Q in pi) I_|Q|(s).

Consequently an explicit upper cost for the max-derivative C^m convention is

    Cost_m(lambda) <= (2/5) C_src,m
            +lambda||W||_Cm+int_0^lambda max_(0<=r<=m) P_r(s) ds, (R4)

with the fixed equivalence factor for any original summed C^m convention. W's derivatives contain delta^-j derivatives of the ACTUAL chi_hat and the actual surface f, normal and physical torus metric. None is replaced by a unit constant. This includes pushforward and off-zero inverse transport, not merely a||W||. Finite every-order cost gives neither a summable iteration nor an affordable response budget. If a true half-level occurs earlier on the source leg, only its actual prefix would be charged; no such new level is certified here.

## Normalized ledger and unproved comparisons

| Quantity | Exact sufficient expression/status |
|---|---|
| xi | -M^-1 g on the original real inverse range |
| entrance C^m control | P_m |xi| <= P_m J_* c_W Ebar_W^2 |
| A1 | min(A_corr,A_adj,A_raw), all defined in PROOF P4-P5 |
| a A1/S | (a/S)min(A_corr,A_adj,A_raw); comparison with 1/48 unproved |
| lambda_*/a | (R1); positive, useful-amplitude coverage unproved |
| K2 | (R2); finite, unpaid, valid on the sufficient interval |
| a^2 K2/(2S) | displayed above; not an endpoint remainder bound without coverage |
| source and compensation costs | (R3)-(R4), no deleted source debit |
| certified portion of S/48 | none |
| certified positive remainder reserve | none |

The first missing inequality is the complete source-correlated Y response budget in FIRST_UNPROVED_ARROW.md. Downstream, the affine range must cover a and the remainder must fit the positive reserve. These downstream items are retained, not claimed to be independent earlier successes.

At lambda<a the actual test is ||F0+lambda D_comp+R2(lambda)-Q_tail(lambda)||_X<=e_in/2; Q_tail=Obs(U_Blambda-U_Ba) is kept exactly. At lambda=a, only after coverage and a A1+a^2 K2/2<=S/48, the inherited scalar calculation would give ||R_phys(a)||<=5S/96 and margin S/1280. This conditional arithmetic is not a new half-level.
