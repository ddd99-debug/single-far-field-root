# W9 packet001 — RANGE AND BUDGET

Both exact author texts follow. No mathematical edits were made during assembly. AUTHOR_RESEARCH labels identify provenance and cannot anticipate a later review. PRE_REVIEW_ERRATUM_001 documents the draft (1.4) error already corrected in the final text. Each part uses its own explicitly defined notation; no unproved bound in one part is supplied by a name reused in the other.


# author_001

# Actual affine range, geometric price and budget ledger

AUTHOR_RESEARCH; CHECKPOINT / D. All constants refer to the original finite instance. A finite formula is not labeled a paid response gain.

## 1. Control fields with physical scales and cutoffs

For z=kx and z0=kx0 define the actual dimensionless fields

    Qbar_alpha(z0+s omega)=z1 chi_rad(s/k) chi_cav(omega)
                              (Y^T T_alpha Y) omega.

Then Q_alpha(x)=k^-1 Qbar_alpha(kx), including the same ambient extension by zero and the same protected support. Thus for every j>=0,

    ||D_x^j Q_alpha||infty=k^(j-1)||D_z^j Qbar_alpha||infty.
                                                               (1.1)
Differentiating chi_rad(s/k) contributes k^-r chi_rad^(r)(s/k); angular derivatives and all derivatives of the actual cutoff collar enter the right-hand side. The nonzero support has positive inner radius, so angular derivatives are finite there. Formula (1.1) is not permission to redesign the cutoff or to regard its derivatives as universal.

Let q_j^map=(sum_alpha ||D^j Q_alpha||infty^2)^(1/2), distinguished from the cavity normal derivative q0. To compute every derivative of X_alpha=Q_alpha composed T_*^-1, first bound the inverse derivatives I_j^*=||D^j T_*^-1||infty. Set I_1^*=(1-eta_*)^-1, and for j>=2 use the finite partition recursion

    I_j^* <= I_1^* sum_(pi partition of {1,...,j}, |pi|>=2)
                   ||D^|pi| T_*||infty product_(B in pi) I_|B|^*.
                                                               (1.2)
Here ||D^r T_*||<=|u1|q_r^map for r>=2. For j>=1 set

    x_j^b=|xi_*| sum_(pi partition of {1,...,j})
                      q_|pi|^map product_(B in pi) I_|B|^*,
    x_0^b=|xi_*| q_0^map.                            (1.3)

Then ||D^j X||<=x_j^b and, using the sum-of-derivative-suprema C^m norm,

    ||X||Cm<=sum_(j=0)^m x_j^b,
    ||X||Cm<=|xi_*|(sum_alpha ||X_alpha||Cm^2)^(1/2). (1.4)

where the last inequality is also valid directly by triangle and Cauchy–Schwarz (one may use either bound, not assume the partition bound is smaller). If a different recorded C^m norm is used, insert its finite norm-conversion factor. Combine (1.3) with Xi_bound=3 J_F c_W^+ P2 e2 from PROOF to price it entirely in the listed data.

## 2. Exact affine geometry and the actual window ratio

Linearity of T_u in the six real coordinates gives an exact simplification:

    Y_lambda=T_(u1+lambda xi_*) T_*^-1=Id+lambda X,
    v_Y(lambda)=X composed (Id+lambda X)^-1.         (2.1)

There is no omitted nonlinear retuning curve. Xi and Y are composed in the prescribed order and need not commute.

Let q_xi,1=||D(sum xi_alpha Q_alpha)||infty<=|xi_*|q_1^map, x1=||DX||infty. Fractions with zero denominator below are interpreted as +infinity. A concrete positive window that stays in the original complex-ball control range and in a strict real diffeomorphism range is

    lambda_* =min{a, d_u/(2|xi_*|),
                   (1/2-eta_*)/(2 q_xi,1), 1/(2 x1)}.
                                                               (2.2)
At xi_*=0 all three control restrictions disappear. When xi_* is nonzero the inherited entry margins make (2.2)>0. For 0<=lambda<=lambda_*,

    |u(lambda)|<=|u1|+d_u/2<r_h,
    ||DT_u(lambda)-I||<=eta_*+(1/2-eta_*)/2<1/2,
    ||DY_lambda^-1||<=1/(1-lambda x1)<=2.

The contraction equation for the globally supported T_u proves its global inverse, not only a local wall chart. Its support is the old protected cavity patch, identity near routes, tube junctions, housing and the observation sphere. A global diffeomorphism fixing those structures cannot identify two distinct walls or detach a neck. Xi subsequently moves the entire rounded housing/tube-mouth geometry, as in the original collar construction.

The reported ratio is exactly

    lambda_*/a=min{1, d_u/(2a|xi_*|),
                  (1/2-eta_*)/(2a q_xi,1), 1/(2a x1)}. (2.3)

No bound proving that all three latter entries are >=1 has been established. Replacing (2.3) by 1 from |xi_*|=O(h3) would be an unproved step involving fixed but unpriced constants, a, and the root range.

For completeness, the residual radius of the original ROOT contraction ball R_root=C_A h3 is not d_u. If xi_* !=0, its forward affine exit time is

    lambda_root=[-u1.xi_*+sqrt((u1.xi_*)^2
                 +|xi_*|^2(R_root^2-|u1|^2))]/|xi_*|^2. (2.4)

It is zero if u1 is on that ball's boundary and xi_* points strictly outwards. No positive root-ball slack beyond |u1|<=R_root is supplied by that inequality. This does not invalidate (2.2): the proposed affine path need not be a root of the original source target for lambda>0. It DOES prevent claiming that the entire path is covered by the old same-root parameter-box transfer. The complex coefficient ball and the real ambient map range are the appropriate local restrictions here. Only the entry compensation is asserted.

## 3. All-order velocities, map derivatives, reach and gaps

Let A_j=||D^j W||infty in physical coordinates, obtained by differentiating the fixed torus normal-coordinate field, retaining f, chi_hat, delta and curvature derivatives. A_0<=F0 and A_1<=D_W in PROOF (4.4). Higher A_j are the actual finite cutoff composition derivatives, not new adjustable constants.

For the collar flow Xi_s, let H_1(s)=exp(s A_1), and for j>=2 use

    H_j(s)=integral_0^s exp((s-r)A_1)
       sum_(pi partition of {1,...,j}, |pi|>=2)
           A_|pi| product_(B in pi) H_|B|(r) dr.     (3.1)

The same bounds with |s| give inverse-flow derivatives. These recursions follow by differentiating the ODE, moving the A_1 D^j Xi term to the linear part; the higher derivatives start at zero. They give explicit finite integrals for every fixed order.

For Y_s^-1 set I_1(s)=(1-s x1)^-1. With x_j=||D^j X|| (or the upper bounds (1.3)), define

    I_j(s)<=I_1(s) sum_(pi partition of {1,...,j}, |pi|>=2)
                         s x_|pi| product_(B in pi) I_|B|(s),
    V_Y,0(s)=x_0,
    V_Y,j(s)<=sum_(pi partition of {1,...,j})
                         x_|pi| product_(B in pi) I_|B|(s).       (3.2)

These bound all derivatives of v_Y in (2.1). To make the full pushed velocity price explicit, define

    Z_j(s)=sum_(r=0)^j binom(j,r) H_(r+1)(s) V_Y,j-r(s),
    P_0(s)=Z_0(s),
    P_j(s)=sum_(pi partition of {1,...,j})
                    Z_|pi|(s) product_(B in pi) H_|B|(s), j>=1.
                                                               (3.3)

The first line is the product rule for D Xi_s times v_Y; the last is composition with Xi_s^-1. Hence the actual composite Eulerian velocity obeys

    v_total(s)=W+(Xi_s)_*v_Y(s),
    ||v_total(s)||Cm<=sum_(j=0)^m [A_j+P_j(s)].       (3.4)

This pays the control contribution at every order. It is not a bound by a||W||Cm alone.

For Psi_s=Xi_s Y_s a common bi-Lipschitz constant and second derivative bound are

    L(s)=max{exp(s A_1)(1+s x1), exp(s A_1)/(1-s x1)},
    M2(s)=H_2(s)(1+s x1)^2+H_1(s)s x2.              (3.5)

If r_* is a reach lower bound for the actual complete entry wall and b_* a clearance between designated disjoint entry structures, the usual tangent-distance estimate, proved below, gives

    reach(partial E_s^c)>=r_*/[L(s)^2(L(s)+r_* M2(s))],
    clearance_s>=b_*/L(s).                          (3.6)

Indeed the original chord's normal component is <=|x-y|2/(2r_*). Projecting Psi(y)-Psi(x)=D Psi(x)(y-x)+remainder to a unit normal of the image gives <=[L/(2r_*)+M2/2]|x-y|2, while the image chord is >=|x-y|/L. The defining tangent-distance inequality gives (3.6). This proves a lower bound for the union of all walls when r_* is its full reach, not merely an exposed-wall curvature radius. Normal and area are transformed by cof D Psi nu/|cof D Psi nu| and |cof D Psi nu|, respectively; every wall is transported.

The controls are identity near C and cannot transport the inner material outside C while remaining a global diffeomorphism. Xi_s moves points by at most sF0, and the fixed B_a differs from B0 by at most aF0. Thus the original separation >=delta gives the conservative outer gap

    gap(E_s^c,B_a)>=delta-(s+a)F0
                      >=delta-2aF0>127delta/128,    (3.7)

using the inherited aF0<delta/256. This bound is for the nested domain gap; it does not imply a response estimate or preserve a same-root target. Route/neck identities and global diffeomorphism give connectivity and wall correspondence; (3.5)–(3.6) pay their quantitative deterioration.

## 4. Source-prefix and prior-history costs

The move to the entry E_* has already traversed the original source segment 3/5<=tau<=1. Its actual debit is

    Cost_src,m=integral_(3/5)^1 ||v_src(tau)||Cm d tau,
    Cost_m(lambda)=Cost_src,m+integral_0^lambda ||v_total(s)||Cm ds.
                                                               (4.1)

Retain the W4/AFFC finite upper bound

    Cost_src,m<=(2/5) C_src,m,
    C_src,m=Pi_m[J_L F_10(h)+C_rad,m,k h^(2-2m) B_beta,1]. (4.2)

Pi_m denotes the full original product/composition and inverse-derivative recipe, with its cutoff and norm-conversion constants; it is not set to one. F_10 includes the original source direction, all moment-density/Gram derivatives and the original varying target derivative. This is the inherited source-leg price, not a replacement definition for the new xi_*.

One can expand that recipe completely at each order as follows. Put U_0=C_A h3 and U_1=J_L F_10 in its recorded norms (convert these if necessary). Let C_1^T=1+U_0 q_1^map, C_j^T=U_0 q_j^map for j>=2, and let I_j^T be (1.2) with I_1^T=2 and these C_j^T. For the original patched radius velocity set r_j=sup_tau||D_x^j v_rad,tau||. AFFC (8.1)–(8.2) gives

    r_j<=k^(j-1) C_j^dim h^(2-2j) B_beta,1.

The constants C_j^dim are the actual finite product/quotient derivative bounds of the original smoothed-min and tangential-mouth construction: they contain the lower wall-gradient c_grad, the corner dual-vector transversality, all original cutoffs and route charts. They are not new chosen constants. Set

    S_j=U_1 q_j^map+sum_(r=0)^j binom(j,r) C_(r+1)^T r_(j-r),
    C_src,0^explicit=S_0,
    C_src,m^explicit=S_0+sum_(j=1)^m sum_(pi partition of {1,...,j})
                             S_|pi| product_(B in pi) I_|B|^T.

This follows from the exact velocity (partial_tau T_u+DT_u v_rad) composed T_u^-1. It is an explicit replacement upper bound for C_src,m in (4.2), retaining the physical k factors and every inverse/composition derivative. F_10 itself is obtained from the original differentiated weak-coefficient and moment maps using the inverse recursion in AFFC (8.4), not from a normalized C0 transmission derivative. The endpoint map and its inverse are bounded by the ODE recursion (3.1) with this source velocity. No source prefix has disappeared into the new collar price.

Equation (3.4) gives the new explicit debit

    Cost_m(lambda)<=Cost_src,m
           +integral_0^lambda sum_(j=0)^m[A_j+P_j(s)] ds.        (4.3)

Any older forward/reverse costs and the historical ambient chart Phi_hist remain recorded separately. The current total chart is Psi_lambda composed Theta_src,1 composed Phi_hist, with derivatives bounded by the same partition composition rule. No history is reset at E_*. If a half-level had occurred earlier on the source leg, only the corresponding actual source prefix would be charged; this package has not certified such a new event.

## 5. What the original selector does and does not pay

| Item | Exact source or calculation | Status in this author package |
|---|---|---|
| Original n, h, all source rows and feedback | AC6 §8 first-even/first-dyadic existential selection | Preserved; no reselection |
| beta(1), original A_1 | AFFC compact source box and interpolation (3.5) | Entry is in old box; A target has original holding margin |
| Complete moment-complement inverse and actual-root Jacobian inverse | BE009 §4; AFFC (6.2), (8.4)–(8.5); AC6 (8.5) | Included in original thresholds, with norm conversion disclosed |
| Old complex-u ball and root transfer | BE009 (7.4); PROOF (5.1) | d_u explicit; half-ball test exposed, no fresh h condition imposed |
| Fixed-housing column/Gram/plane-load bounds | AFFC (6.4)–(6.7) | Entry only; never differentiated in new housing |
| E_W,c_W,xi and fixed-order control norms | PROOF §4; (1.1)–(1.4) above | Factored symbolic bounds, no response-budget claim |
| New a times the norm of xi_* and map/radius comparisons | (2.2)–(2.4) | Positive local window; coverage of a NOT established |
| Complete A1 | Response (2.6), (3.2) | Explicit finite majorant; budget benefit UNPAID |
| a A1/S | (b_outer/v0) min(A1_sep,A1_full) | <1/48 NOT established |
| K2 and a2 K2/(2S) | New finite-path derivative estimate would be needed | UNPAID, not zero |
| Source prefix plus control/collar cost | (4.1)–(4.3) | Retained at each fixed order |
| Actual residual for lambda<a | F^c_lambda-Q_tail(lambda) | Q_tail retained; no earlier half-level |

Only after a full-response budget with positive reserve is established would a finite-response test be useful. No conclusion of class B or C follows from the present table. The next recommendation is to park this candidate after root's single review; no automatic family expansion or W10 is authorized.


# author_002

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
