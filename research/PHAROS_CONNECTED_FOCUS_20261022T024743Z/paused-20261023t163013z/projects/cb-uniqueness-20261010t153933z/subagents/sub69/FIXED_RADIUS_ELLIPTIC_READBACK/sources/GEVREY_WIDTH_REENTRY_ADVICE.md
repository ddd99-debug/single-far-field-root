ADVICE_ONLY — sub69, same native home — 2026-10-23 UTC — execution_backend: PHAROS.

**The current sources do not certify one return to the independently declared input width. There is a quantitative obstruction to this particular certificate, before the final recentering.** For the original input width \(\rho\), R18's printed complete-PDE recurrence supplies a conormal width no larger than \(\rho/[4096(1+C_5)]\). Its subsequent physical carrier width is smaller still. Making the physical height tend to zero reduces amplitudes but does not change that certified width. This is a statement about the estimates, **not an upper bound on the actual regularity radius and not a physical impossibility theorem**.

There is a useful positive refinement: the final near-identity inverse/regraph can be estimated with an additive width loss tending to zero with the actual Gevrey norm of its displacement. The direct calculation below replaces that final fixed fractional loss. It does not recover width already spent in the current conormal, actual q inverse, coefficient transport and complete nonhomogeneous DtN. The precise same-width test therefore still fails at its width component for the presently available uniform input-ball estimates.

No new input width is selected after seeing an output, no order is changed, and no later wall is assumed analytic. The [COMPLETE direct ledger](GEVREY_WIDTH_REENTRY_READ_LEDGER.md) records fresh reading and reused evidence. Everything newly derived here remains advice.

**The fixed object and the actual update.** Keep one order \(\gamma>1\), the summed R18 norm
\[
 |a|_{\gamma,r}=\sum_\alpha\frac{r^{|\alpha|}}{(|\alpha|!)^\gamma}
                      \|\partial^\alpha a\|_\infty,
\]
and the original independent base ball
\[
 \mathcal B=\{f:\operatorname{supp}f\subset X_0(S),\quad
                    |f\circ X_0|_{\gamma,\rho}\le\delta_{\rm in}\}.       \tag{1}
\]
The atlas, \(\rho,\delta_{\rm in}\), profile width \(\rho_r\), profile radius \(M\), physical-area mean, support annuli, complete inverse and geometry margins are fixed before the update. In particular the next state must satisfy (1), not the analogous inequality at a smaller width. Original \(k,d,p\), complete fields and full FF4/master \(X\) are unchanged.

For the actual current \(D_f\), retain the single total carrier and full compensator
\[
 h_N=\sum_j a_j\cos(N\kappa_j\cdot Q_f),\qquad
 g_N=H_fh_N^2+2h_N\Re\{(\omega/q_f)\Lambda_f(q_fh_N)\},                 \tag{2}
\]
\[
 u=t h_N+t^2g_N/2+\epsilon f_D^{\rm ord},\qquad
 t=\sqrt{\epsilon N},\qquad u_B=\epsilon f_B^{\rm ord}.                \tag{3}
\]
Every quantity in (2) belongs to the actual current body; \(\Lambda_f\) includes the radiative/global remainder. The neutral carrier, doubled and mixed harmonics, actual annular division and ordinary interactions remain. A finite carrier list does not make \(g_N\) a Fourier polynomial. No retuned response map replaces (2).

Let \(Y=X_f+u\nu_f\), \(F=\Pi_{0,\rm coord}(Y)=\mathrm{id}+v\), \(T=F^{-1}\), and \(d=h_0(Y)-f\), where \(\Pi_0,h_0\) are the original reference collar projection and height. The exact regraph identity is
\[
 f^+-f=d\circ T+f\circ T-f.                                           \tag{4}
\]
Here and below \(f,u\) in a formula for coordinates denote their actual pullbacks. Centering a new coordinate system at \(D_f\) does not make its coefficients analytic or reset any accumulated geometric cost.

**The exponent test at the declared width.** The earlier report establishes, from the actual source kernels,
\[
 M_N\le C_w e^{-cN^{1/\gamma}},\qquad
 c=\frac{\log2}{2}\left(\frac{\kappa_{\min}}{2B_A}\right)^{1/\gamma}.
                                                                        \tag{5}
\]
Here \(B_A\) bounds the supported integrands \(\mu_f q_f a_j K_{\rm obs}\) after actual q-coordinate transport. It includes the complete PDE, inverse-chart and cutoff estimates. It is frozen before choosing the carrier measuring width. At a q-coordinate width \(r_h\),
\[
 b=\gamma(r_h\kappa_{\max})^{1/\gamma},\quad
 |h_N|\le C_h\sqrt\lambda e^{bN^{1/\gamma}},\quad
 |g_N|\le C_g\lambda e^{2bN^{1/\gamma}}.                                \tag{6}
\]
The last two inequalities at a physical width require all intervening estimates; they cannot be transported there by renaming \(r_h\).

There is a sharper comparison than the earlier coarse rounding bound. For \(L=\log(1/\epsilon)\) and \(N=\lceil(aL)^\gamma\rceil\),
\[
 aL\le N^{1/\gamma}\le aL+1.
\]
Thus the first-jet relative error has exponential factor \(e^{-(ca-1/2)L}\), while the leading physical norm has factor \(e^{-(1/2-ba)L}\), times powers of \(L\). For an \(O(\epsilon^\alpha)\) physical cost, \(0<\alpha<1/2\), these sufficient exponential estimates have a nonempty strict window exactly when
\[
 \frac1{2c}<a<\frac{1/2-\alpha}{b},\qquad
                 \frac bc<1-2\alpha.                                  \tag{7}
\]
At equality the polynomial factors prevent this particular estimate from closing. For cost exponent \(3/8\), (7) requires \(b<c/4\); for some positive power it requires \(b<c\). These are feasibility conditions for the displayed upper certificates, not necessary lower bounds on the physical motion.

Equivalently, the q-coordinate measuring width must obey
\[
 r_h<\frac{\kappa_{\min}}{2B_A\kappa_{\max}}
       \left(\frac{(1-2\alpha)\log2}{2\gamma}\right)^\gamma.             \tag{8}
\]
For a fixed declared physical width \(\rho\), this upper bound must be compatible with the width needed to reach \(\rho\) through the actual q/DtN/regraph maps. It is not legitimate just to decrease \(r_h\) until (8) holds and then decrease the input width too.

Already the printed q-to-physical composition gives
\[
 B_h=2B_Q(1+2A_Q/r_h),\qquad
 r_{\rm in}\le\frac{r_h}{4B_Q(r_h+2A_Q)},\qquad
 \rho_+\le\frac{r_h}{8B_Q(r_h+2A_Q)}.                                 \tag{9}
\]
Therefore certification of \(\rho_+\ge\rho\), before the other losses, would require
\[
 8B_Q\rho<1,\qquad
 r_h\ge\frac{16A_QB_Q\rho}{1-8B_Q\rho}.                              \tag{10}
\]
Equations (8) and (10) are opposing restrictions at the *same prescribed* \(\rho\). Improving \(c\) is useful only if the source/kernel estimate giving that improvement is itself paid on the current body.

**A source-specific obstruction in the complete PDE recurrence.** Use R18 P.1/P.3/P.4 exactly, at order \(\gamma\). Write \(\ell\) for its local half-ball radius, avoiding confusion with \(\rho\). Its coefficient construction is
\[
 r_a=\min(\rho/4,r_{\rm ref}),\quad r_c=r_a/2,\quad
 A_{\rm coef}=\max(1,r_c^{-1})\ge8/\rho.
\]
P.3 sets
\[
 C_5=10^6 C_D(1+H),\qquad
 \lambda_P=16(1+C_5)(1+A_{\rm coef}\ell+A_F\ell),
\]
\[
 B\ge2\lambda_P/\ell,\quad \tau\ge2,\quad D=B\tau,\quad
 B_U=2D,\quad B_q=B_\nu+2B_U,\quad r_q=(2B_q)^{-1}.
\]
All constants here are positive and independent of the upcoming actuator amplitude. Direct substitution gives
\[
 B_q\ge256(1+C_5)A_{\rm coef}
      \ge\frac{2048(1+C_5)}\rho,
 \qquad
 \boxed{r_q\le\frac{\rho}{4096(1+C_5)}}.                              \tag{11}
\]
The physical construction then takes
\[
 r_{\rm in}\le r_q,\qquad
 \rho_+=\tfrac12\min(r_{\rm in},r_\Lambda,r_m,r_H,1)
       \le\frac{\rho}{8192(1+C_5)}.                                  \tag{12}
\]
The real-coordinate pair \((A_Q,B_Q)\) in (9) is obtained from this conormal pair, not from an independently better bound. In particular the printed choice also fails the first test in (10).

This obstruction is stronger than observing that the final norm is measured at a smaller width: **the complete uniform source recipe has no output-width certificate reaching its own input width, for any positive \(\epsilon\), even before final recentering**. No actual function is asserted to attain the conservative growth constant in (11). An improved argument might prove a larger actual radius; (11) does not exclude it.

Replacing only the preliminary derivative losses by additive losses does not remove the obstruction. Even if one could take \(r_c=\rho-o(1)\), the same recurrence still has \(A_{\rm coef}\ge1/\rho\), hence
\[
 r_q\le\rho/[512(1+C_5)].                                               \tag{13}
\]
This fixed factor comes from the full elliptic recurrence, normal-derivative induction and conormal extraction, not from a choice of final measuring norm. The coefficient norms entering \(C_5\) may additionally worsen as the preliminary loss tends to zero.

The field amplitude does not fix (11)–(13). P.4 retains
\[
 E_q\le C_{\rm st}C_{\rm pull}\,2K_*\|\ell_p\|,
\]
and P.6 retains
\[
 C_E=C_L(1+2K_*M_B),\quad
 E_G\le C_{\rm st}(H_\Phi+C_{\rm pull}C_E L_\Phi),\quad
 E_{\rm FF}\le C_{\rm st}C_{\rm pull}\,2K_*L_Z.                         \tag{14}
\]
Their amplitudes enter \(A_U,A_q,A_P\). The growth constants in (11) are independent of those amplitudes. Applying the same recurrence to a small field difference changes its amplitude, not its guaranteed width. Observer analyticity in P.6 pays observer derivatives; it does not enlarge the real source width.

The remaining losses are also concrete. P.7 uses the actual lower singular value \(\sigma_q\),
\[
 L_q=\max(1,\sqrt2/\sigma_q),\quad
 a_q=\min\{1/4,[16(1+L_qA_QB_Q)]^{-1}\},\quad
 r_{\rm inv}=a_q/(2B_QL_q),
\]
followed by \(r_Z=\min(r_{\rm inv}/2,\eta_w/4)\), metric/area/reciprocal composition, and the actual annular lower bound for \(|q|\). These constants cannot be replaced by identity-chart constants after the wall moves.

For the complete nonhomogeneous DtN, P.5 uses the **actual** zero-trace forcing
\[
 F_b=-\sum_{a,b=1}^2a^{ab}\partial_{ab}b_0
     -\sum_{a=1}^2b^a\partial_ab_0-k^2b_0,                             \tag{15}
\]
the full global term \(C_E\|b^\#\|_{H^{1/2}}\), and the exact conormal, writing \(v_b\) for the pulled complete Dirichlet solution,
\[
 \Lambda_fb=\sqrt{a^{33}}\,\partial_t(v_b-b_0)
              +\sum_{a=1}^2\frac{a^{3a}}{\sqrt{a^{33}}}\partial_ab_0.   \tag{16}
\]
No term in (15)–(16) vanishes merely because \(t h_N\) is small. The linearity in the trace amplitude is useful, but it is not a width gain. Full cavity/resonant/global inverse costs in (14) remain; a local Schur estimate does not replace \(K_*\).

**An additive recentering estimate, proved directly.** This is the part of the requested alternative that can be obtained without a new elliptic theorem. It concerns the actual maps in (4), on their paid protected coordinate domains.

For the proof only, let
\[
 J_R(a)=\sum_{n\ge0}\frac{R^n}{(n!)^\gamma}
                  \sup\|D^na\|_{\ell^1\to\cdots\to\ell^1}.
\]
For scalar output use absolute value; for vector output use its \(\ell^1\) norm. The original component-summed norm dominates \(J_R\). Conversely, in \(d_0\) source coordinates and \(m_0\) output components,
\[
 |a|_{\gamma,r}\le m_0(1-r/R)^{-d_0}J_R(a),\qquad 0<r<R.              \tag{17}
\]
Indeed there are \(\binom{n+d_0-1}{d_0-1}\) multiindices of order \(n\); summing their geometric majorant proves (17). This pays the component conversion explicitly, rather than reusing the old R16 error.

Suppose the existing source estimates supply \(v,d\) at a common width \(R\), with
\[
 J_R(v)\le H,\qquad J_R(d)\le H,
\]
after enlarging \(H\) by the known two multiplier constants. Keep the actual reference-domain margins. For \(0<\Delta<R/8\) and \(H\le\Delta/4\), (4) satisfies
\[
 \boxed{
 |f^+-f|_{\gamma,R-4\Delta}
 \le m_0(R/\Delta)^{d_0}
       \left[H+2H R^{-1}
       D_1(\gamma,1-2\Delta/R)J_R(f)\right],}
                                                                        \tag{18}
\]
where \(D_1(\gamma,\vartheta)=\sup_{n\ge0}\vartheta^n(n+1)^\gamma\). Finite actual domain displacement and \(C^1\) invertibility are required as in R18 P.13; the stated smallness and the paid domain margins provide them.

Here is the proof, including the inverse. The same factorial inequality used in R18 P.1,
\(k!\prod j_i!\le n!\), majorizes real composition jets by ordinary nonnegative scalar series. If \(V(z)=\sum_{n\ge1}\sup\|D^nv\|z^n/(n!)^\gamma\), then \(V(R)\le H\). The inverse jets are majorized by the solution of
\[
 g=z+V(g).
\]
For \(|z|\le R-2\Delta\), the disk \(|g|\le R-\Delta\) is invariant. Also
\(V'(R-\Delta)\le H/\Delta\le1/4\), so the scalar iteration contracts. Its nonnegative coefficients bound the actual inverse jets. Writing \(T=\mathrm{id}+w\), the nonconstant jet sum of \(w\) at \(R-2\Delta\) is at most \(H\); its zero-order displacement is at most \(H\). Thus \(J_{R-2\Delta}(w)\le2H\).

At \(r=R-3\Delta\), composition of \(d\) with \(T\) costs at most \(J_R(d)\). For the other term use the exact identity
\[
 f\circ T-f=w\cdot\int_0^1 Df(\mathrm{id}+s w)\,ds.
\]
Its composition jets are evaluated no farther than \(r+H<R-2\Delta\). The derivative inequality is
\[
 J_{R-2\Delta}(Df)\le R^{-1}D_1(\gamma,1-2\Delta/R)J_R(f).
\]
The product bound and (17), with target radius \(R-4\Delta\), give (18). Only scalar majorant series are holomorphic; the real Gevrey wall is not being analytically continued.

The loss can genuinely depend on the height. Put \(a_0=1/[2(\gamma+d_0)]\), \(q=H/R\), and \(\Delta=Rq^{a_0}\). For
\[
 0<q<\min\{8^{-1/a_0},4^{-1/(1-a_0)}\},                              \tag{19}
\]
the hypotheses hold. The elementary estimate
\(D_1(\gamma,1-x)\le C_\gamma x^{-\gamma}\) shows that (18) is at most
\[
 C(\gamma,d_0,m_0,R,J_R(f))q^{1/2},
 \qquad\text{with width loss }4Rq^{1/[2(\gamma+d_0)]}\longrightarrow0.   \tag{20}
\]
For the actual R18 map, equation (119) supplies \(v,d\) with norms bounded by the physical height at some already paid common width \(R\). With the earlier \(D\epsilon^{3/8}\) bound this yields an additive final loss of order \(\epsilon^{3/[16(\gamma+d_0)]}\) and a conservative increment bound of order \(\epsilon^{3/16}\). This weaker power comes from explicit derivative/component prices, not a change of Gevrey order. A fixed positive width reserve instead retains the earlier \(3/8\) power.

But the common \(R\) available here is at most the already reduced width (12). Consequently
\[
 R-4\Delta<\rho\quad\text{for every nonzero step covered by this recipe}.
                                                                        \tag{21}
\]
The useful additive refinement therefore cannot by itself prove (1) for \(f^+\). At zero height the physical map is the identity; (21) is not a claim that the unchanged input loses regularity.

**Why a high-width input is additional information.** A true uniform higher-width kernel/geometry estimate could bypass (11). It has not been supplied by these sources. It cannot be inferred solely from small physical height, a fixed-width norm ball, or finitely many small derivatives.

An elementary check distinguishes this issue from the older non-Gevrey counterexample. Let
\(S_\gamma(x)=\sum_{n\ge0}x^n/(n!)^\gamma\). On a fixed real interval,
\[
 u_m(x)=\frac{\eta}{S_\gamma(\rho m)}\cos(mx)
 \quad\Longrightarrow\quad
 |u_m|_{\gamma,\rho}=\eta,
 \quad |u_m|_{\gamma,\rho+\zeta}
       =\eta\frac{S_\gamma((\rho+\zeta)m)}{S_\gamma(\rho m)}.            \tag{22}
\]
For every \(\zeta>0\) the ratio tends to infinity, while every fixed \(C^j\) norm tends to zero. To see the ratio directly, the exponential-series upper bound gives \(\log S_\gamma(x)\le\gamma x^{1/\gamma}\); the single term \(n=\lfloor x^{1/\gamma}\rfloor\) and the elementary factorial bounds give the reverse inequality up to \(O_\gamma(\log(2+x))\). Thus its logarithm has positive leading coefficient
\(\gamma[(\rho+\zeta)^{1/\gamma}-\rho^{1/\gamma}]m^{1/\gamma}\).

This example can be localized wherever a paid compact Gevrey cutoff \(\chi\), equal to one on a smaller interval, has finite \(\rho\)-norm. Divide (22) by \(|\chi|_{\gamma,\rho}\), multiply by \(\chi\), use the algebra estimate for the upper bound, and take derivatives in the plateau for the lower bound. Extra coordinate cutoffs work the same way. Small \(C^6\) norm makes these lawful local graph perturbations in the already paid geometric neighborhood. All test functions use the *same* order \(\gamma\); no order ladder is involved.

Even differentiation has no same-width bounded-operator estimate: on the unlocalized interval
\[
 |\partial_xu_m|_{\gamma,\rho}=m\eta.                                 \tag{23}
\]
The actual source construction contains the derivatives in (15), physical curvature and derivatives of the coordinate maps. Equations (22)–(23) refute an automatic higher-width input package or an amplitude-only replacement for their derivative prices. They do **not** prove that a particular full DtN output or the complete physical update cannot have better regularity through special structure. Establishing that stronger negative assertion would require a genuine lower estimate for the actual complete operator; none is asserted here.

For the actual unperturbed analytic exposed patch, R18 P.1's fixed-body preliminary argument can give better actual q/kernel data. Those data are legitimate for that body, including its remote smooth wall through the full inverse. They are not uniform high-width data for every later element of (1). Taking \(f=0\) at a newly moved Gevrey wall and reusing that analytic preliminary argument would change a hypothesis. A one-off better estimate for the frozen body remains a possible source-specific escape from the present certificate obstruction; it has not been evaluated here against the prescribed width, actual target profiles and spent geometry.

**The exact one-step inclusion ledger, including spent geometry.** At a current reference-based state write
\[
 \delta_G^{\rm rem}=\delta_{\rm in}-|f|_{\gamma,\rho},\qquad
 \xi_{E,j}=\eta_{E,j}^{\rm ref}-S_{E,j},\quad E=D,B,                    \tag{24}
\]
where \(S_{E,j}\) is the charged prefix in the original coordinate/cost convention. A norm estimate for a new increment cannot erase \(S_{E,j}\). If a current inverse is used instead of a reference inverse, its bound must be the actual full current bound and the new perturbation reserve must be based on that bound.

The following tests concern this one actual construction, not an abstract iteration theorem.

| Test fixed before execution | Required check on the same step | Present result |
|---|---|---|
| Width | Physical q/DtN/normal estimates and (4) yield the total graph at the original \(\rho\); for (18), an actual source width \(R\ge\rho+4\Delta\) is needed. | Impossible to certify by the printed uniform recipe, by (12). Additive recentering does not repair it. |
| Exponents | Compute the actual \(B_A,c,A_Q,B_Q\), all widths, then choose \(r_h,a\) satisfying (7)–(10) at that same \(\rho\). | Explicit comparison supplied; no admissible tuple from the present width recipe. |
| Norm ball | The actual bound from (4) at \(\rho\) is at most \(\delta_G^{\rm rem}>0\). | The prior smaller-width \(D\epsilon^{3/8}\) does not estimate this quantity. |
| Complete response | At the same \(N,\epsilon\), retain \(C_w\sqrt{N/\epsilon}e^{-cN^{1/\gamma}}+C_{\rm av}/N+C_{\rm rem}\sqrt\epsilon N^{13/2}+C_{\rm mix}(\sqrt\epsilon N^{3/2}+\epsilon N^5+\epsilon)\), and \(\sqrt{\lambda\epsilon}N^{7/2}\le c_T\). | Earlier reduced-width window pays these for its independently fixed constants; no new fixed-width qualification follows. |
| Physical reserves | Charge complete inner/outer path length, extension, inverse/regraph, reach/channel/gap, observer and \(C^6\) q-chart changes against (24); impose each full weak-inverse perturbation bound \(K_E C_{{\rm pert},E}\|\Delta\Phi_E\|_{C^1}\le1/2\). | Finite remaining positive reserves are required, not replenished. No smaller inverse or unspent original allowance substituted. |
| Actual residual/profile | The normalized ordinary and balanced phase profiles have their declared same-order bounds and fit the actual residual. If price normalization is \(B(e)\), use \(\epsilon=\theta B(e)\) and the required error scale \(e/B(e)\). | Unproved for the frozen residual; \(\epsilon=\theta e\) is valid only after that normalization is actually paid. |
| Recentered physical input | Recompute actual \(q^+,Q^+,Z^+,\mu^+\) and inverse margins from the new full PDE; retain the original reference profile weight and exact transport. | Low-order stability is available for small paid motion. It is not the missing high-width certificate or a selection of the next target profile. |

If the width and source tests were independently paid, a norm bound \(D_\rho\epsilon^\alpha\) would have to fit \(\delta_G^{\rm rem}\). In the fixed chart an explicit norm-to-\(C^j\) converter is
\[
 T_j(\gamma,\rho)=\sum_{|\beta|\le j}(|\beta|!)^\gamma\rho^{-|\beta|}.
\]
Multiply this by the actual finite atlas/ambient extension and regraph constants for each body. The resulting complete physical path bound must fit every \(\xi_{E,j}\), including \(j=1,2,6\) and the full inverse condition in the table. This is where spent geometry enters the amplitude threshold; a new center does not reset those debits. It cannot fix the failed width inequality. The scalar positive phase mean and inherited signed source discrepancy from the previous reports are unchanged.

**Historical and frozen-state scope.** GM **f569858d077dbe41** is a plan record, not a fact: it proposed testing additive/tame loss inspired by reviewed C095. The historical reuse card records \(H^+=H-8\Delta\), \(\|\Xi\|\lesssim\Delta^{-15}e\), and \(e^+\lesssim\Delta^{-40}e^2\) for its own analytic two-wall mechanism and geometry. Here only the final coordinate estimate (18) has been obtained; the complete current-source analogue has not. No C095 residual law or physical inverse has been transferred.

GM **6a8d865ce6dbd5a6** remains the failure of automatic finite-Sobolev/finite-\(C^j\)-to-Gevrey conversion for unrestricted ordinary controls. Its localized smooth non-Gevrey graph is not a refutation of target-specific Gevrey control. The new test (22) is narrower: even within the same Gevrey order, small low-order geometry and a bounded norm at \(\rho\) do not give a uniform norm at \(\rho+\zeta\). Neither test changes the accepted first-H result.

Frozen **ac6edaca56e3ddfa** used a fixed actual inner \(D^*\) and the outer Fourier path \(b=a_Hf\). Its class explicitly required finite smooth bounds, not a whole-wall Gevrey ball. Its actual finite first return and paid costs remain accepted. Its inner exposed analytic patch is useful local data, but its arbitrary smooth junctions and its actual post-H residual are not thereby qualified for the stronger package above. The fixed analytic outer Fourier profile also does not supply a width estimate for arbitrary future whole-wall controls.

**NEWJOINTINITIAL** whole-wall Gevrey recipes remain separate. Choosing quantitative junctions/cutoffs before new finite \(n,h\), roots and entrance could supply additional initial regularity. That changes the initial family; it is not a repair of frozen ac6 and it does not prove that a new seed meets its own source/price/width thresholds. No such new family or seed was selected here.

The new mathematical result is the explicit source-recipe obstruction (11)–(13), the sharper fixed-width exponent comparison (7)–(10), and the proved additive regraph bound (18). They isolate the remaining task precisely: a better estimate for the **actual complete moving-source/q/DtN package at the predeclared width**, or a directly qualified actual state with genuine width reserve. Repeating the small-measuring-width argument does not supply either. No actual fixed-width reentry, invariant class, residual trajectory or endpoint is claimed.
