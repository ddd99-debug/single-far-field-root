ADVICE_ONLY — same nativehome sub82 — 2026-10-23 UTC.

The sharper estimate is valid for the SAME fixed smooth R4 pair:
\[
 \|g_N\|_{C^j(\Gamma_D)}\le\widetilde G_jN^{j+1}.
 \tag{1}
\]
The proof below uses the COMPLETE actual outgoing DtN, its full local symbol, all chart cutoffs and the global smooth-kernel remainder. A sufficient profile budget is still derivatives through j+3, now applied to the amplitudes rather than to the oscillatory product. Thus the extra derivatives no longer cost extra powers of N. No H4-only bound, symbol truncation, profile replacement or new mean constraint is used.

For the unretuned physical map the proposed normalized cubic power **N^(9/2) is valid**, after the separate mixed and quadratic terms are paid. The compensator displacement is **epsilon N^(j+2)**. Normal/area, curvature, field and regraph costs still have their respective derivative losses. In particular local area still has a carrier-slope contribution epsilon N^3 at order zero.

This does not automatically give the same cubic exponent for a root-restored map. The currently read Budget R4 states a C2 retuned Taylor ledger. Its direct substitution gives a sufficient normalized cubic bound **sqrt(epsilon) N^(15/2)**. Its first knob jet, mixed jets and changed ordinary/phase targets are retained below. A C1 retuned-map upgrade would improve this but is not imported here. Budget R4 is used only CONDITIONALLY as a whole author interface, without duplicating its inverse or root-branch proof.

All conclusions concern one frozen positive-scale body and its complete original coefficient-one plane-wave problem. They are new advice, not accepted facts. This supplements, and does not overwrite, [PROFILE_PHASE_CONVERSION_ADVICE.md](PROFILE_PHASE_CONVERSION_ADVICE.md). The complete direct source/binding ledger is [SHARP_PHASE_DTN_READ_LEDGER.md](SHARP_PHASE_DTN_READ_LEDGER.md).

**1. Unchanged profile, tensor, supports and norms.**

Retain the earlier certificate's notation and constants. A means this activation directory. Fix the same R4 pair (f,r), current D and B, actual conormals q and q_B, physical area, finite n, positive h, six initial numerical knobs, and all support margins before N or epsilon. Let b>0 be its fixed normalization, ordinarily b=||R||_X, and put fhat=f/b, rhat=r/b, fhat_B=f_B/b if the outer ordinary slot is used. Only
\(\int_\Gamma rhat\,dS=0\) is assumed. The ordinary fhat need not have zero mean.

The same R4 smoothing scale sigma and envelope give
\[
 p_j=C_{{\rm mol},j}(B_{R4}/b)\sigma^{-j-1},\qquad
 \|fhat\|_{C^j}+\|rhat\|_{C^j}\le p_j.                 \tag{2}
\]
Use the previous H4/C2 improvement for j<=2 and running maxima if desired. These bounds hold for ONE pair at every fixed j, not different approximants. No smoothing is performed in this continuation.

Keep exactly the native small-cone choice
\(\lambda=1+2p_0/\delta_{dec}\) and
\(K^\pm=\lambda K_0\pm L_{rhat}\), with the finite noncolliding N37 phase lists. Every phase is affine in the one actual q-coordinate chart w=(Re q,Im q), and every amplitude has compact support in its fixed larger annulus. Write
\[
 h_N^\pm=\sum_\ell a_\ell^\pm\cos(N\kappa_\ell^\pm\cdot w),
 \quad A_m=\sum_{\pm,\ell}\|a_\ell^\pm\|_{C^m},
 \quad\|h_N^\pm\|_{C^j}\le H_jN^j.                    \tag{3}
\]
The same square-root/Leibniz formula in the previous certificate supplies
\(A_0\le D_0\sqrt\lambda\) and
\(A_m\le D_m\sqrt\lambda(1+p_m/\lambda)^m\) for m>=1; H_j=C_phi,j A_j. All cutoff, lift, metric, tensor-basis and physical-coordinate conversions are included. In particular these amplitudes occupy the larger N37 annulus even when f,r are supported in Q2.

Use the ENTIRE compensator
\[
 g_N=\mathcal H h_N^2+
       2h_N\operatorname{Re}\{\Lambda_D(qh_N)/q\},       \tag{4}
\]
where mathcal H is actual mean curvature. The supported quotient is extended smoothly by zero as in N37. Every cross-carrier term, including outgoing radiation, is present.

X is the fixed H2 annulus 50/k<|x|<52/k plus full FF4 H2(S2) norm; Yplus uses 46/k<|x|<54/k and the same entire FF4. The original certificate's forward comparison from the complete complex observer at 45/k to Yplus is retained. No finite angular projection or different residual norm occurs.

**2. A finite-order estimate for the complete DtN.**

Accepted N37 91c17995419db195, P6a–6b, supplies for this actual complete exterior
\(\Lambda_D\in\Psi^1_{cl}\), with outgoing principal symbol -|xi|_g and a retained global smoothing correction. Its construction uses a layer parametrix, not invertibility of the single layer or cavity nonresonance. The original fixed full inverse and every radiating/low-frequency term enter its full-symbol and smooth-kernel constants. They can be large at this state; no uniformity as h changes is asserted.

Here is the estimate needed beyond that accepted input. Take fixed nested cutoffs around the union of ALL amplitude supports, still inside the actual q chart. Localizing the input and output gives an exact full symbol a(w,xi) in S^1_(1,0), plus, if not absorbed into that symbol, an exact smooth kernel S. Outside the output cutoff the actual DtN kernel is smooth because output and the actual input support are separated. Physical area is already included in the coordinate kernel. Define
\[
 s_j=\max_{|\alpha|\le j}\sup_{w,\xi}
       \langle\xi\rangle^{-1}|\partial_w^\alpha a(w,\xi)|,
 \quad r_j=\max_{|\alpha|\le j}\sup_w
       \int|\partial_w^\alpha S(w,y)|\,dy,              \tag{5}
\]
enlarging r_j to include every separated-output chart. These are full operator constants, not principal-symbol constants. All coordinate conversions and cutoff derivatives will be included in D_DtN,j below.

For any fixed compactly supported amplitude v and a carrier covector kappa, the exact quantization identity is
\[
 \operatorname{Op}(a)(ve^{iN\kappa\cdot w})
 =e^{iN\kappa\cdot w}(2\pi)^{-2}
       \int e^{iw\cdot\xi}a(w,\xi+N\kappa)\widehat v(\xi)d\xi.
                                                               \tag{6}
\]
Leibniz differentiation through j, including differentiation of the exterior exponential, and
\(\langle\xi+N\kappa\rangle\le C_\kappa N\langle\xi\rangle\) for N>=1, give
\[
 \|\operatorname{Op}(a)(ve^{iN\kappa\cdot w})\|_{C^j}
 \le C_j s_jN^{j+1}\int\langle\xi\rangle^{j+1}
                                  |\widehat v(\xi)|d\xi
 \le C'_js_jN^{j+1}\|v\|_{H^{j+3}}.                    \tag{7}
\]
The last step is Cauchy–Schwarz with weight <xi>^-2, whose square is integrable in dimension two. Thus it requests precisely j+3 amplitude derivatives in this sufficient integer-order recipe. Importantly v is the unmodulated amplitude. Applying H^(j+3) to ve^(iN kappa.w) would recover the old unwanted N^(j+3).

The exact remaining smooth kernels satisfy
\(\|S(ve^{iN\kappa\cdot w})\|_{C^j}\le r_j\|v\|_\infty\).
This O(1) term is retained within (7); no superalgebraic estimate or cancellation is needed for it. Summing both signs of all cosines, with v=q a_l and the fixed cutoffs, proves the global actual-wall bound
\[
 \|\Lambda_D(qh_N)\|_{C^j(\Gamma_D)}
       \le D_jN^{j+1},\qquad
 D_j=D_{{DtN},j}Q_{j+3}A_{j+3},\quad Q_m=\|q\|_{C^m}
       \text{ on the source chart}.                    \tag{8}
\]
D_DtN,j contains s_j,r_j, the finite covector list, compact support size, and physical chart/density comparisons. Smooth kernels on remote wall pieces retain the complete geometry of those pieces. The proof neither flattens the physical problem nor suppresses their response. The quantization convention and symbol definition are also consistent with [Grubb, chapter 7, pp.164–165](https://web.math.ku.dk/~grubb/dist7n.pdf); the new bound (7) is derived here, not quoted as a theorem from that text.

Distribute derivatives in (4), rather than multiplying two full Cj bounds with their largest N powers. With R_m=||1/q||_Cm on its supported nonzero neighborhood, a concrete sufficient constant is the finite multinomial sum
\[
 \widetilde G_j=C_{{atlas},j}\left[
  \sum_{a+c+d\le j}c_{acd}\|\mathcal H\|_{C^a}H_cH_d
 +2\sum_{a+c+d\le j}c_{acd}H_aR_cD_d\right].             \tag{9}
\]
Here the c_acd are the actual multiindex Leibniz coefficients with component sums; increasing the sum bounds every order <=j. Its curvature terms have power at most N^j and its DtN terms power N^(a+d+1)<=N^(j+1). This proves (1), for both signs and all N>=1.

Consequently a coarse profile-only envelope is
\[
 \widetilde G_j\le C_j\lambda\left[
  (1+p_j/\lambda)^{2j}
 +(1+p_j/\lambda)^j(1+p_{j+3}/\lambda)^{j+3}\right],       \tag{10}
\]
with the just-defined full fixed-body factors in C_j and the usual zero-order convention. This is the SAME sufficient p_(j+3) derivative budget as the old Sobolev recipe, with two fewer N powers. In particular j=0 uses p3 and j=1 uses p4; neither is silently charged to the C2 bound. Averaging still requires p8. No claim that these derivative counts are optimal is needed.

**3. Full unretuned finite-amplitude error, before and after simplification.**

Keep the original carrier leakage and averaged second-jet estimates, with their old complete-kernel constants:
\[
 \|W_N\|_{Yplus}\le M_LN^{-L},\quad W_N=-\operatorname{Obs}E_D(qh_N),
\]
\[
 \left\|(N/2)Z_N-V_{rhat}\right\|_{Yplus}\le C_{av}/N,
 \quad Z_N=DO_D(0)g_N+D^2O_D(0)[h_N,h_N],
 \quad V_{rhat}=(i/4)\operatorname{Obs}E_D(rhat/\bar q).
                                                               \tag{11}
\]
M_L is priced by p_L and the complete separated source kernels through L; C_av uses p8 and the original finite DtN/test list. The new strong estimate (1) does not change these weak-averaging estimates or their targets.

For prescribed epsilon>0 put t=sqrt(epsilon N), and use the SAME graph path
\[
 \rho_D(u)=ut h_N+u^2(t^2g_N/2-\epsilon fhat),\quad
 \rho_B(u)=-u^2\epsilon fhat_B,\qquad 0\le u\le1.          \tag{12}
\]
Omit the outer slot when fixed. Let B2 bound the complete inner Hessian in the C1 graph norm into Yplus on the declared interpolation neighborhood, B3 its full cubic Taylor remainder, and B2B the corresponding outer Hessian. These are accepted fixed-body forward-map constants after the observer conversion, not inverse-control prices. Their graph/interpolation/inverse domain must be tested as in section 6.

Put x=tN=sqrt(epsilon)N^(3/2), H=H1, G=Gtilde1, F=||fhat||C1, FB=||fhat_B||C1. Exact second-order Taylor accounting yields the following endpoint normalized error for the inner target E_D(q fhat)+V_rhat, or for the signed two-body target in the previous certificate:
\[
\begin{split}
 \mathcal E_L(\epsilon,N)={}&C_{av}/N
       +M_L\epsilon^{-1/2}N^{1/2-L}\\
 &+\tfrac12 B2HG\sqrt\epsilon N^{9/2}
       +\tfrac18 B2G^2\epsilon N^6\\
 &+B3\sqrt\epsilon N^{9/2}(H+Gx/2)^3\\
 &+B2FH\sqrt\epsilon N^{3/2}
       +\tfrac12B2FG\epsilon N^3
       +(B2F^2+B2B(FB)^2)\epsilon .                    \tag{13}
\end{split}
\]
All inequalities are sufficient upper estimates. The third term is the actual h,g Hessian, the fourth is the g,g quadratic term, and the fifth is the complete cubic remainder. The last line follows by integrating DO between the phase graph and that graph minus epsilon fhat; it retains ordinary/carrier, ordinary/compensator and ordinary/ordinary terms. The independent outer solve contributes its true-q_B quadratic term. There is no cross-body Hessian for the difference of the two independently solved fields.

Specifically the three pure-phase remainders before division by epsilon are bounded by
\[
 \tfrac12B2HGt^3N^3,\quad\tfrac18B2G^2t^4N^4,\quad
 B3(tHN+t^2GN^2/2)^3.                                    \tag{14}
\]
These are full forward-map estimates, not a principal-symbol expansion. They require the actual complete inverse throughout their interpolation ball.

If x<=1, then epsilon N^6<=sqrt(epsilon)N^(9/2). Define
\[
 C_R=\tfrac12B2HG+\tfrac18B2G^2+B3(H+G/2)^3,
 \quad C_H=B2FH,\quad C_G=B2FG/2,
 \quad C_O=B2F^2+B2B(FB)^2.
\]
Then (13) is at most
\[
 \boxed{\mathcal D_L^♯=C_{av}/N
 +M_L\epsilon^{-1/2}N^{1/2-L}
 +C_R\sqrt\epsilon N^{9/2}
 +C_H\sqrt\epsilon N^{3/2}
 +C_G\epsilon N^3+C_O\epsilon.}                           \tag{15}
\]
Thus N^(9/2) is justified, but the prerequisite is now tN<=1, not merely a formal truncation of the second jet. It replaces the earlier tN^3<=1 condition.

Along the WHOLE path the leakage has factor u, averaging u2, the h,g term u3, g,g u4, and the cubic term is
\(u^3 B3\sqrt\epsilon N^{9/2}(H+uGx/2)^3\).
The ordinary/carrier, ordinary/compensator and ordinary quadratic terms have factors u3,u4,u4. Dividing by the fixed epsilon gives (15) uniformly for 0<=u<=1. An error asserted to be u2 epsilon D at the origin would still be false in general.

If the SAME R4 direction actually satisfies ||L(f,f_B,r)-R||X<=eta_R4 e, b=e, and epsilon=theta e, the unretuned endpoint conclusion remains exactly
\[
 \|R_{new}-(1-\theta)R\|_X
       \le\theta e\{\eta_{R4}+\mathcal D_L^♯(\theta e,N)\}.
                                                               \tag{16}
\]
This does not evaluate the optical qualification which produced that pair. R4 target approximation is in X; the realization error is bounded in Yplus and hence X.

**4. Actual whole-wall geometry and its derivative prices.**

For each fixed j the maximum graph size and integrated scalar variation are bounded by
\[
 d_j^♯=H_j\sqrt\epsilon N^{j+1/2}
             +\tfrac12\widetilde G_j\epsilon N^{j+2}
             +\epsilon F_j,\qquad d_j^B=\epsilon F_j^B. \tag{17}
\]
The fixed complete tubular extension has norm E_E,j, including all inverse collar widths and actual normal/projection derivatives. Thus
\(\int\|\dot w_E\|_{C^j}\le a_{E,j}=E_{E,j}d_j^E\).
It is the entire material image under Id+w, with every boundary/fluid component preserved by the diffeomorphism. All coefficients in the complete pulled PDE therefore move as specified; none is frozen independently.

Use the actual gap, reach, support clearance inside 44/k, and the finite low-order smallness tests from the previous certificate. In particular Dw and reach D2w must be small and displacement must be less than half the original separation. Uniform higher geometry constants below refer to declared finite seminorm boxes, not to bounds inferred merely from a small observed response.

| Quantity in Cj | Wall order charged | Carrier power | Compensator power | Highest R4 profile order in this cap |
|---|---:|---:|---:|---:|
| displacement / integrated path | j | sqrt(epsilon) N^(j+1/2) | epsilon N^(j+2) | r: j+3; f: j |
| normal, metric, area and reciprocal area | j+1 | sqrt(epsilon) N^(j+3/2) | epsilon N^(j+3) | r: j+4; f: j+1 |
| second fundamental form / mean curvature | j+2 | sqrt(epsilon) N^(j+5/2) | epsilon N^(j+4) | r: j+5; f: j+2 |
| inverse-map path / general nearest-normal regraph | j+2, safe common cap | sqrt(epsilon) N^(j+5/2) | epsilon N^(j+4) | r: j+5; f: j+2 |
| complete field and scalar conormal | j+6, conservative | sqrt(epsilon) N^(j+13/2) | epsilon N^(j+8) | r: j+9; f: j+6 |
| actual q-chart, inverse and area transport | j+10, conservative | sqrt(epsilon) N^(j+21/2) | epsilon N^(j+12) | r: j+13; f: j+10 |

The table uses bounds by a constant times the charged wall order on the declared finite box; constants include products of lower orders. The ordinary terms are epsilon times the corresponding F order. It does not claim that every geometric quantity has the displacement's epsilon N^(j+2) power.

For completeness, with T=I+Dw the exact normal/area identities are
\[
 \nu_{new}\circ\Phi={T^{-T}\nu\over|T^{-T}\nu|},\quad
 J_{surf}=\det T\,|T^{-T}\nu|,\quad
 q_{new}\circ\Phi=|T^{-T}\nu|\,\partial_\nu(U_{new}\circ\Phi).
                                                               \tag{18}
\]
For a normal graph J_surf also contains the actual quadratic slope term. Its Cj carrier/carrier cost is epsilon N^(j+3); carrier/compensator and compensator/compensator cost respectively epsilon^(3/2) N^(j+9/2) and epsilon2 N^(j+6). The ordinary cross costs are bounded by epsilon^(3/2)N^(j+3/2), epsilon2 N^(j+3), and epsilon2, times their named profile factors. These follow by distributing j derivatives between the two slopes. Curvature and higher area terms are charged by (18) on the stated low-order small box. Oscillatory integral cancellation cannot remove a local Cj area price.

The inverse time derivative is -((I+Dw)^-1 dot w) composed with Phi^-1; its state derivative loss is paid by j+2. For a new reference surface, use its actual tubular projection P, set F_ch=P composed Y, and regraph with F_ch^-1. The products involving chart displacement and grad rho are retained. If the reference is precisely the base D, P(x+rho nu)=x exactly; this does not remove normal/area/field changes. Transport of a balanced profile uses the exact old/new physical-area ratio. It preserves its mean, not its adequacy for a new residual.

The full-field/conormal and chart rows reuse the earlier finite-order complete-wall regularity argument and its conservative j+6/j+10 charges. They include every channel/cavity collar and full inverse; all state coefficient bounds through those orders are part of their constants. They are not h-uniform exposed estimates. Native 9c6765dbbdd8695f gives the underlying C6-to-C1 conormal chart persistence. Actual zero/chart margins must still be checked.

For a nontrivial fixed list the native L2 carrier lower bound is unchanged. Now ||g_N||L2<=C N, so under tN sufficiently small and the ordinary term lower order, ||rho_D(1)||L2>=c t. The improvement does not make carrier height O(epsilon). If r=0 and no phase direction is needed, omit the phase actuator rather than imposing a fictitious nonzero carrier.

**5. An explicit finite prescribed-amplitude certificate.**

Fix error eta>0 and FINITELY MANY actual ambient allowances xi_E,j through J>=2, increasing J for any desired complete field/q-chart tests. The allowances must imply the geometry and full interpolation neighborhood used above. Choose
\[
 L>\max\{5,J+1\},\quad\beta=(2L-1)^{-1},
 \quad N_a=\max\{N_0,1,\lceil6C_{av}/\eta\rceil\},
 \quad D_L=6M_L/\eta,
\]
\[
 N_\epsilon=\max\{N_a,\lceil(D_L/\sqrt\epsilon)^{1/(L-1/2)}\rceil\},
 \quad K=2\max\{N_a,1,D_L^{1/(L-1/2)}\}.
                                                               \tag{19}
\]
Then N_epsilon<=K epsilon^-beta for 0<epsilon<=1. All needed profile data for the unretuned finite-J certificate are through max{L,J+3,8}. The first two terms in (15) are each <=eta/6. Put
\[
 p_R=1/2-(9/2)\beta,\quad p_H=p_T=1/2-(3/2)\beta,
 \quad p_G=1-3\beta,
 \quad a_j=1/2-(j+1/2)\beta,\quad c_j=1-(j+2)\beta.
\]
They are positive in the stated range. The remaining response and x<=1 tests follow from
\[
 \epsilon\le\min\left\{
  (\eta/(6C_RK^{9/2}))^{1/p_R},
  (\eta/(6C_HK^{3/2}))^{1/p_H},
  (\eta/(6C_GK^3))^{1/p_G},\eta/(6C_O),
  K^{-3/(2p_T)}\right\}.                                 \tag{20}
\]
Each inner geometry test is ensured by
\[
 \epsilon\le\min_{0\le j\le J}\left\{
  (\xi_{D,j}/(3E_{D,j}H_jK^{j+1/2}))^{1/a_j},
  (2\xi_{D,j}/(3E_{D,j}\widetilde G_jK^{j+2}))^{1/c_j},
  \xi_{D,j}/(3E_{D,j}F_j)\right\};                         \tag{21}
\]
the outer test is epsilon<=xi_B,j/(E_B,j F_B,j). Omit zero-coefficient restrictions. Include the actual collar/observer/complete-inverse and chart conditions in these allowances. Their minimum with 1 defines a positive explicit epsilon_*.

For EVERY 0<epsilon<=epsilon_* the finite N_epsilon realizes the SAME normalized pair with Yplus error <=eta epsilon and the prescribed finite allowances. The improvement from L>7 to L>5 is real. At L=6 the nonlinear exponent is 1/11, although p8 is still needed for averaging. A vanishing-error algebraic trial N about epsilon^-beta_trial has the error window 1/(2L-1)<beta_trial<1/9; geometry through J imposes its additional caps. No one algebraic selector gives small geometry at all j simultaneously. The old N37 sequence and Budget R1 subpower selector retain that separate all-fixed-j role.

For the requested USEFUL amplitude epsilon_use=theta_use e the concrete test remains
\[
 N\in\mathbb N,\ N\ge N_0,\quad
 \mathcal D_L^♯(\epsilon_{use},N)\le\eta,\quad
 \sqrt{\epsilon_{use}}N^{3/2}\le1,\quad
 E_{E,j}d_j^E(\epsilon_{use},N)\le\xi_{E,j},                \tag{22}
\]
together with the complete domain/inverse conditions. For example the error lower thresholds are 6C_av/eta and (6M_L/(eta sqrt(epsilon_use)))^(1/(L-1/2)), while the cubic upper threshold is (eta/(6C_R sqrt(epsilon_use)))^(2/9). The compensator geometry upper threshold becomes [2xi_D,j/(3E_D,j Gtilde_j epsilon_use)]^(1/(j+2)); the carrier threshold is unchanged. This intersection has not been numerically or analytically certified at theta_use e from R4's declared constants. Failure of these sufficient tests would not prove actuator impossibility.

**6. Complete inverse and original source: changed frequency debit, unchanged obligation.**

The accepted generic safe neighborhood from the previous certificate is still available: for the complete weak form A_E(w), fixed original plane load ell_p and actual full inverse cap K_E, require K_E C_A||Dw||<=1/2 with the actual extension factors. This retains the full outgoing sphere DtN, entire complement and original load. Its full differentiated forward constants give the unretuned C1 Taylor estimates. All mixed/ordinary interpolation graphs must lie in that ball; checking only the endpoint is insufficient.

CONDITIONAL alternative: consume the entire current Budget R4 S1–S7/S12 interface if independently established on this larger annulus and actual interpolation family. To avoid collision with our t, write tau_0=h3 exp(-mu_ch/h) for its frozen resonant scale. Its exposed/general C1 sizes a,b must satisfy
\[
 q_0(C_Pa+C_Gb)\le1/2,\qquad
 D_Pa+D_Gb/\tau_0\le\delta_*;
 \quad K_*=2q_0+4W_*^2/(kg_0\tau_0^2).                    \tag{23}
\]
The literal old 2K_D cap is a separate S7a test; K_* is not automatically equal to it. A real path inverse allowance does not automatically extend the old complex-ball Taylor constants. One must use complete real derivative caps on every interpolation in that allowance.

With actual extension caps A_H,j and A_G,j=(1/2)E_D,j Gtilde_j, the exposed debit is now
\[
 A_j\le A_{H,j}\sqrt\epsilon N^{j+1/2}
          +A_{G,j}\epsilon N^{j+2},\qquad
 B_j\le A_{F,j}\epsilon                                   \tag{24}
\]
(ordinary exposed motion may instead join A_j, with its own allowance share). For positive r_P,r_G meeting S12, a sufficient C1 inverse test is
\[
 \epsilon\le\min\{r_P^2/(4A_{H,1}^2N^3),
                    r_P/(2A_{G,1}N^3),r_G/A_{F,1}\}.
                                                               \tag{25}
\]
At C2 the first denominator has N5 and the second N4. This updates the old compensator N5/N6 denominators to N3/N4, without removing the carrier, actual constants or complete-wall tests.

At every state retain the exact whole decomposition u=v+w alpha, alpha=Z^-1 beta, beta=L_p(w), and full Gram Z=Re Z-ik F*F. The differentiated forcing is F_u=-dot A(u,.), and its entire three-complex-vector (F_u(w_i)) is retained. The complete response price therefore still includes Budget R4's moment diagnostic and possible tau_0^-1 loss; zero physical mean of r does not eliminate it. The improved graph bound does not improve that physical source price by decree. Ordinary f has no free mean, optical or modal orthogonality. No optical-divisor evaluation, projection into a moment kernel, re-selection of roots, or altered original source is performed here.

**7. Optional root restoration: every jet and the changed target.**

This section is conditional on the entire current author Budget R4 root branch and derivative caps. Its exposed/full-wall support distinctions and complete inverse tests remain as in section 6. This is a recalculation of that interface, not a proof of the branch. Denote its six tuning coordinates by v, L_root=D_v Re Z, and O=Obs U_D for the complete original-plane field. The same current S20 defines the exact finite-N matrix
\(D_N=Z_f[g_N]+Z_{ff}[h_N,h_N]\). With kappa_i the actual lift conormals, its entries are
\[
 D_{N,ij}=\int h_N\left\{
 {\kappa_i\kappa_j\over q}\Lambda_D(qh_N)
 +{\kappa_i\kappa_j\over\bar q}\overline{\Lambda_D}(\bar qh_N)
 -\kappa_i\Lambda^c(\kappa_jh_N)
 -\kappa_j\Lambda^c(\kappa_ih_N)\right\}dS,
\]
where \(\overline{\Lambda_D}z=\overline{\Lambda_D\bar z}\) is incoming conjugation and
\(\Lambda^cz=\Lambda_Dz-\kappa^T Z_0^{-1}(\int\kappa_jz\,dS)_j\).
All entries including (3,3), outgoing radiation and the finite-rank correction remain. Put R=|q| and omega=Im(grad q/q), without assuming a single-valued phase on the annulus. The matrix functional is
\[
 \mathcal H_{root}(K)_{ij}=\operatorname{Re}\int K:
 \{R^2\nabla(\kappa_i/R)\mathbin{\odot}\nabla(\kappa_j/R)
                  -\kappa_i\kappa_j\omega\otimes\omega\}\,dS,
\]
with the symmetrized tensor product. Its S21 gives
\[
 N\operatorname{Re}D_N=\tfrac12\mathcal H_{root}(K)
                          +O(C_K\tau_0^2/N).             \tag{26}
\]
Unlike the unretuned p8 bound, the currently supplied P8 sufficient root-averaging recipe uses derivatives through 24. Its C_K must therefore be paid from A24 (hence p24), the actual kappa_i=partial_nu w_i, q/density/cutoff derivatives, full symbol and finite-rank smoothing constants. This higher profile price cannot be hidden in C_av or H4. We do not improve that independent root calculation.

For A=t h_N and C=t2 g_N-2epsilon fhat, the exact finite path jets are
\[
 \eta=-L_{root}^{-1}\operatorname{Re}Z_f[A],\qquad
 \zeta=-L_{root}^{-1}\operatorname{Re}
   \{Z_f[C]+Z_{ff}[A,A]+2Z_{fv}[A,\eta]+Z_{vv}[\eta,\eta]\},
                                                               \tag{27}
\]
\[
 O_1=O_f[A]+O_v\eta,\quad
 O_2=O_f[C]+O_{ff}[A,A]+2O_{fv}[A,\eta]
                              +O_{vv}[\eta,\eta]+O_v\zeta.
                                                               \tag{28}
\]
The derivatives here are in the actual coefficient chart if ambient compositions overlap. No mixed Schur/field term is discarded on the ground that supports are disjoint.

Let eta_N=-L_root^-1 Re Z_f[h_N]. The actual smooth kernels give
\(|eta_N|\le E_L\tau_0^2N^{-L}\); E_L includes the actual inverse root Jacobian and derivatives through L. Accordingly the retuned first-jet leakage constant is
\[
 M_L^{rt}=M_L+\|O_v\|E_L\tau_0^2,
 \quad \epsilon^{-1}t\|O_f[h_N]+O_veta_N\|
       \le M_L^{rt}\epsilon^{-1/2}N^{1/2-L}.             \tag{29}
\]
One cannot substitute the old unretuned m_N for this first jet. Retuning the SAME prescribed amplitude does not authorize choosing a different sequence to hide it.

The limiting inner target for the graph convention (12) is
\[
 T_{rt}=\operatorname{Obs}E_D(q fhat)+V_{rhat}
       +O_vL_{root}^{-1}\operatorname{Re}Z_f[fhat]
       -\tfrac14O_vL_{root}^{-1}\mathcal H_{root}(K).
                                                               \tag{30}
\]
The plus sign of the ordinary correction follows from the actual graph -epsilon fhat. The outer ordinary response still uses its own current q_B. Thus root restoration changes the ordinary slot too, unless its particular root derivative vanishes. For two signs K^±=lambda K0±L_rhat, the last term has the common drift -(lambda/4)O_v L_root^-1 H_root(K0). Neither physical-area balance nor an unproved optical/moment cancellation removes it. No vanishing of any of these quantities for the actual R4 pair is asserted. Formula (16) does not transfer to (30) without a new approximation estimate for this changed target.

Here is the full frequency substitution into Budget R4's CURRENT C2 retuned Taylor ledger. Put y=tN2=sqrt(epsilon)N^(5/2), H=H2, G=Gtilde2, F=||fhat||C2, and keep x=tN. Let B2rt,B3rt be its entire retuned-map caps, including implicit-control derivatives. After the averaged phase and root terms, the pure-phase errors divided by epsilon are bounded by
\[
 \tfrac12B2rt HG\sqrt\epsilon N^{13/2},\quad
 \tfrac18B2rt G^2\epsilon N^8,\quad
 B3rt\sqrt\epsilon N^{15/2}(H+Gx/2)^3.                   \tag{31}
\]
The first/second-knob mixed corrections left after (26) add
\[
 D_1N^{3-L}+D_2N^{1-2L},\quad
 D_1=C_{mix,1}H2 E_L\tau_0^2,
 \quad D_2=C_{mix,2}E_L^2\tau_0^4,                        \tag{32}
\]
with exactly the full U_fv/U_vv and Z_fv/Z_vv combinations from P31, increasing constants for factors 1/2. Their order-u2 path factor is retained. The phase/root averaging error is C_av,rt/N with
\(C_{av,rt}\ge C_{av}+\|O_v\|\|L_{root}^{-1}\|C_K\tau_0^2/2\), allowing the actual (26) convention. Ordinary mixing adds
\[
 C_{H,rt}\sqrt\epsilon N^{5/2}
       +C_{G,rt}\epsilon N^4+C_{O,rt}\epsilon,           \tag{33}
\]
where C_H,rt=B2rt F H2, C_G,rt=B2rt F Gtilde2/2, and C_O,rt includes inner/outer ordinary quadratic terms. Equation (30) already includes the first ordinary knob change; (33) pays its finite mixing through the full retuned map.

For x<=1, N>=1, (31) is at most C_R,rt sqrt(epsilon)N^(15/2), with
\(C_{R,rt}=B2rt H2 Gtilde2/2+B2rt Gtilde2^2/8+B3rt(H2+Gtilde2/2)^3\).
The exact retuned sufficient normalized test is therefore
\[
\begin{split}
 \mathcal D_L^{rt}={}&C_{av,rt}/N
       +M_L^{rt}\epsilon^{-1/2}N^{1/2-L}
       +D_1N^{3-L}+D_2N^{1-2L}\\
 &+C_{R,rt}\sqrt\epsilon N^{15/2}
       +C_{H,rt}\sqrt\epsilon N^{5/2}
       +C_{G,rt}\epsilon N^4+C_{O,rt}\epsilon.            \tag{34}
\end{split}
\]
For the whole path, the first term in the first jet has u, averaging/root mixed terms u2, h,g u3, g,g u4, cubic u3(H2+uGtilde2 x/2)^3, and ordinary terms u3/u4/u4. These bounds are uniform after division by fixed epsilon.

This is a positive finite quantitative retuned test for its CHANGED target, conditional on that whole interface. If a future proof supplies C1 retuned caps on the same neighborhood, then s=1 may replace s=2: in a Cs Taylor norm the mixed, pure-g quadratic and cubic powers are respectively sqrt(epsilon)N^(2s+5/2), epsilon N^(2s+4), sqrt(epsilon)N^(3s+3/2); the mixed-knob power is N^(s+1-L). That explains exactly what additional regularity interface would justify N^(9/2) for retuning. It is not assumed by reusing unretuned constants.

Root geometry is also retained. Conditional S23 adds the entire tuning displacement debit
\[
 T_j^{tune}\le C_{tune,j}C_{root}(\tau_0^2 A_1+B_1)
 \le C_{tune,j}C_{root}\{\tau_0^2[
 A_{H,1}\sqrt\epsilon N^{3/2}+A_{G,1}\epsilon N^3
       +\epsilon F_{ex,1}]+\epsilon F_{gen,1}\}.          \tag{35}
\]
This is added to every order's ambient cost, with the actual composition constants, and its C1 size joins the general-motion b in (23). Bounded tuning profiles do not remove their amplitude price. All full field/conormal/source costs must use the retuned path and its complete loads. The first-H prefix costs, when consumed in a longer path, remain separate paid costs.

For clarity (34) also has an explicit all-small selector: take L>max{8,J+1}; in (19) replace 6 by 8, M_L by M_Lrt, and include in N_a the lower bounds (8D1/eta)^(1/(L-3)) and (8D2/eta)^(1/(2L-1)), besides 8C_av,rt/eta and N0. Then (20) uses 8, exponents 15/2,5/2,4 and the positive powers 1/2-(15/2)beta, 1/2-(5/2)beta,1-4beta. The x test is unchanged. Add (35), all root-ball/S22 tests, and (23) to the finite geometry allowances. Splitting each remaining allowance among its finitely many displayed monomials gives positive thresholds by the same rule as (21). Required profile order is at least max{L,J+3,24}. This certifies sufficiently small prescribed amplitudes conditionally for (30), not a useful actual residual reduction or moment-free return.

**8. What the sharper estimate settles.**

The complete-operator proof establishes (1) and improves the SAME unretuned conversion certificate from N^(13/2) to N^(9/2), the g,g term from epsilon N^10 to epsilon N^6 before absorption, ordinary/compensator mixing from epsilon N^5 to epsilon N^3, and displacement from epsilon N^(j+4) to epsilon N^(j+2). Leakage and averaged second-jet prices remain unchanged. All losses for actual wall geometry, conormal, charts and reference changes are displayed rather than erased.

It does not supply the unevaluated useful-amplitude intersection, a root/optical/moment cancellation, a favorable full cavity-response price, or a Gevrey growth law for the same smooth R4 pair. R18's separate Gevrey entrance and output-order/width requirements are unchanged. No full inverse proof, scalar divisor calculation, source signed-price proof, initial qualification, renewal or endpoint theorem is duplicated or claimed. Originals and prior reading scopes are preserved; main owns any later worker conversion or gate decision.
