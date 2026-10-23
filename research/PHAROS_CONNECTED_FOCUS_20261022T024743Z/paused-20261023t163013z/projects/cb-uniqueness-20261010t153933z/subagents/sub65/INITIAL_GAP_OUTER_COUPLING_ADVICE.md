**Initial-gap outer coupling: bounded architecture advice**

2026-10-23 UTC · sub65 · execution_backend: PHAROS · **ADVICE_ONLY / NOT A FACT**.

**Assessment.** Main's UNTRIED plan **ad8310e22f05e9f1** can be turned into a precise, narrowly scoped worker probe. I find no structural obstruction to its proposed initial-gap coupling mechanism. The limiting odd target has a stronger property than merely being nonzero: it is the observation-norm limit of responses to explicitly real, signed, two-lobe controls on the actual B. That gives a definite real pairing. The actual conormal also supplies one fixed meridional angle satisfying both affc conditions for every sufficiently small initial gap.

The conclusion depends on establishing the moving-point Poisson limit in the actual master norm. The accepted complete inverse, fixed-collar estimates and Green/FF4 formulas give a specific route to that estimate; the statement about continuity of the original physical conormal alone is not the entire required assertion. The proof obligations are described below, rather than being silently credited as a new accepted lemma.

**Parameter verdict:** the initial choice is legitimate at the family/existence level of be009/affc and the pinned task's initial-qualification clause. It is a different member of that family. It is not an update of the current frozen member, does not prove anything new about R26's existing delta or leading L, and does not authorize replacing that instance in a progress ledger. The present task makes no such change. No escape, first H reentry, full H, or exact pair follows.

**Sources and notation.** B.S/B.P mean the fresh accepted be009316fe50f7a8 statement/proof; A.S/A.P mean accepted affc6ad13adab66d; Q.S/Q.P mean accepted 9c6765dbbdd8695f. R.S/R.P are R25's AUTHOR_RESEARCH packet, GM 517130d73d83847e. Their exact snapshots, line scopes and hashes are recorded at the end. Historical AUTHOR headings in a native accepted proof do not reverse its fact-graph status. R25's new arguments remain author work.

Keep the original axes, k, d, coefficient-one plane p, B with major radius R0=32/k and minor radius a=8/k, and the exact master X:

\[
 H^2(\{50/k<|x|<52/k\};\mathbb C)\oplus H^2(\mathbb S^2;\mathbb C),
\]

with each Cartesian multiindex through order two counted once, and the second component the full complex FF4. Y_plus uses the annulus 46/k<|x|<54/k. All inner products below use this unchanged X and are conjugate-linear in their first argument. Write \((u,v)_{\mathbb R}=\operatorname{Re}\langle u,v\rangle_X\). No azimuthally averaged or equivalent replacement norm is used.

Let \(\Sigma=\partial B\), with material-to-fluid normal N. Set

\[
 Y_\delta(\theta,\phi)=
 ((R_0+(a-\delta)\cos\theta)\cos\phi,
  (R_0+(a-\delta)\cos\theta)\sin\phi,
  (a-\delta)\sin\theta).
\]

Thus \(Y_\delta=Y_0-\delta N(Y_0)\), \(C_\delta\) is the corresponding inward parallel torus, and
\[
 J_\delta(\theta)=(a-\delta)(R_0+(a-\delta)\cos\theta),\qquad
 dS_{\partial C_\delta}=J_\delta\,d\theta\,d\phi .
\]
The unit material normal at corresponding points is unchanged. The actual quantities are
\[
 q(\theta)=q_B(Y_0(\theta,0)),\quad
 g_\delta(\theta)=W(Y_\delta(\theta,0)),\quad
 \kappa_\delta(y)=\operatorname{Obs}P^{C_\delta}_{\Psi_\delta y},
\]
where \(\Psi_\delta Y_0=Y_\delta\), and \(\kappa_0(y)=\operatorname{Obs}P^B_y\). The kernels are normalized with respect to their **own physical surface area**. W is the actual accepted continuation of U_B, not an independently chosen field.

The real outer response operator, with sign separated from its definition, is
\[
 K_B f=\operatorname{Obs}E_B^+(q_B f)
      =\int_\Sigma \kappa_0(y)q_B(y)f(y)\,dS_B(y).
\]
For a positive material-outward height w, the derivative of \(U_B-U_D\), with D fixed, is **minus** \(K_Bw\). This is Q.P:260–337 and R.P:150–185.

**Why the initial width can be chosen.** B.S:22–24 says the actual field has a positive complete inward analytic collar and to “fix one width” epsilon_B, reduced below the tubular radius, then set
\[
 \delta=\min(\varepsilon_B/4,1/(2k)).
\]
B.P:41–49 constructs a single-valued continuation on that collar and all G_C. No maximal, canonical or numerically prescribed epsilon_B is specified. Restricting a valid continuation collar to a smaller positive width preserves its assertion. If epsilon_0 is one available width, then any chosen
\[
 0<\delta_*<\min(\varepsilon_0/4,1/(2k))
\]
is realized by taking epsilon_B_new=4 delta_*. This respects the exact displayed min formula; it does not replace it by an independently varying parameter after construction.

The other early geometry is consistent with this restriction. B.P:53–66 proves full-layer nonresonance for delta<1/k; shrinking delta preserves that inequality. The fixed cavity fits more comfortably when C expands towards B. W remains defined on all G_C. The fixed positive complex collar K/eta used in be009 can be chosen for the selected delta_* before quadrature; it is then fixed. Its possible degeneration during an auxiliary delta-to-zero argument does not change the common master X, which is held fixed throughout.

A.S:34–40 makes the same initial choice, and A.S:145–151 chooses theta_* before the grid and geometry. A.S:76–82 expressly allows constants to depend on the fixed housing and initial theta_*, with no uniformity across designs. Therefore the needed structure is
\[
 \text{initial admissible }\delta_*
 \ \longrightarrow\ \text{its source data and constants}
 \ \longrightarrow\ n,\text{ finite routes/boxes}
 \ \longrightarrow\ h_*>0 .
\]
It is not a claim of uniform thin-tube transmission as delta tends to zero.

This agrees with the pinned long-term task, section 3.1, line 63: one may search for the finite design while proving initial qualification; once entry into H is claimed, its initial design, channel count, illumination and h_* are frozen. Sections 3.2–3.3 and 5 still require all costs and the same-instance qualification. Thus a newly qualified smaller-gap seed is mathematically allowed in that initial search, but it is not a measured improvement from an earlier seed. R25.P:666–685 correctly declined this change under its own fixed-delta assignment. This backup changes that quantifier prospectively, not the verdict on that attempt.

**One angle for all sufficiently small gaps.** The needed phase fact is about the actual q_B, not merely q_B being nonzero.

The accepted continuation makes q real analytic in the meridional variable; uniqueness and the original axial plane make it independent of phi. If q had one constant complex phase modulo sign on the entire circle, choose chi with
\[
 \operatorname{Im}(e^{-i\chi}q)=0.
\]
The real Helmholtz field \(v=\operatorname{Im}(e^{-i\chi}U_B)\) would have zero Dirichlet and zero Neumann data on the complete Sigma. Zero extension through a wall patch has no distributional interface source; local uniqueness/analytic continuation, then connectedness of G_B, force v=0 outside B. But on x=t d, for t tending to positive infinity,
\[
 v(td)=\sin(kt-\chi)+O(t^{-1}),
\]
which is impossible along a sequence where the sine is one. The same Cauchy argument excludes q identically zero. This uses the actual Dirichlet condition and original plane at infinity; no free conormal is substituted.

Now put \(j_q(\theta)=\operatorname{Im}(\overline q\,q')\). If this real analytic function vanished identically, on a nonzero interval q'/q would be real and q would have constant phase there. The real analytic function \(\operatorname{Im}(e^{-i\chi}q)\) would then vanish on the entire circle, contradicting the preceding paragraph. Hence
\[
 O_q=\{\theta:j_q(\theta)\ne0\}
\]
is nonempty and open. The zeros of the nontrivial analytic q have empty interior (indeed are isolated on this circle). Choose once
\[
 \theta_*\in O_q,\qquad q(\theta_*+\pi)\ne0.                 \tag{1}
\]
These are separate conditions. If a preassigned nonzero-q meridional band is desired for the outer support, the zeros of the nontrivial analytic j_q are also isolated, so theta_* can be selected with theta_*+pi in that band.

Taylor expansion of the **same** W in its normal collar gives, on the fixed parameter circle,
\[
 \|g_\delta+\delta q\|_{C^1}\le C\delta^2.                 \tag{2}
\]
The minus sign is from inward displacement. Consequently
\[
 \delta^{-2}\operatorname{Im}
       (\overline{g_\delta(\theta_*)}g'_\delta(\theta_*))
       \longrightarrow j_q(\theta_*),\qquad
 \delta^{-1}g_\delta(\theta_*+\pi)
       \longrightarrow-q(\theta_*+\pi).
\]
After reducing a single delta_0>0, for every 0<delta<delta_0 the magnitudes are respectively at least
\[
 \tfrac12|j_q(\theta_*)|\delta^2,\qquad
 \tfrac12|q(\theta_*+\pi)|\delta .
\]
This is the required simultaneous affc phase/nonzero selection with **one fixed theta_***. Applying affc's pointwise-in-delta existence statement alone would not establish this stronger common-angle assertion. The short Cauchy/analyticity argument must be included in a worker proof.

**The exact kernel limit to establish.** A sufficient version is
\[
 \sup_{y\in\Sigma}
 \|\kappa_\delta(y)-\kappa_0(y)\|_{Y_{\rm plus}}
       \le C\delta                                             \tag{3}
\]
for small delta; only the two selected labels are essential. This concerns the undrilled housing. No moving aperture, transmission normalization, six-root derivative, or compact family of physical drilled bodies occurs in (3).

Here is a concrete proof route using the accepted interfaces.

1. Realize Psi_delta on the wall by one smooth ambient Fermi map, identity outside |x|<41/k, with displacement O(delta) in every fixed seminorm. Use a fixed collar for this auxiliary B-to-C_delta family, and delta smaller than that collar. Truncate at the unchanged sphere |x|=45/k. Q.P:186–253 and 864–1004 give the complete outgoing inverse, coefficient perturbation and Neumann-series bounds. Q.P:1006–1233 gives the uniform fixed-collar H4 estimates and differences. These use the full sphere DtN, including all angular modes and any interior material resonances.

2. For x in the closed Y_plus annulus, view
\[
 G_{C_\delta}(x,z)=\Phi_k(x-z)
       -E_{C_\delta}[\Phi_k(x-\cdot)|_{\partial C_\delta}](z)
\]
as a zero-wall total field in z on the truncated domain. Its pole x lies outside the sphere 45/k, at positive distance. Its fixed sphere load is
\[
 (\partial_r-\Lambda_{45})\Phi_k(x-\cdot).
\]
It is independent of delta, smooth in x, and uniformly bounded together with all x derivatives through order two (and any finite additional order needed). Apply the inverse and collar-difference estimates to this compact smooth family of loads and its x derivatives. The proof of Q.P's operator estimates applies to these loads; one must write this specialization rather than citing only the original-plane conormal statement.

3. Recover \(P^{C_\delta}_{\Psi_\delta y}(x)\) as the physical material-normal derivative in z of this Green field at Psi_delta y. For a zero-wall pulled-back field u, the exact factor is
\[
 \partial_{\nu_{C_\delta}}G_{C_\delta}(x,\Psi_\delta y)
   =|D\Psi_\delta(y)^{-T}N(y)|\,\partial_N u(y).
\]
This is Q.P:1236–1257. The zero-wall hypothesis matters: this simplified formula is not valid for the correction E_C Phi alone with its nonzero wall trace. H4-to-C1 normal-trace control, applied after each x derivative, gives the volume H2 part of (3) at the **moving** source point.

4. For the full FF4 component use Q.P:339–414, particularly
\[
 F_{P^C_z}(\omega)=\partial_{\nu_C}U_C(z;-\omega).
\]
Equivalently use A.P:(1.5). The incident plane functions indexed by omega here are a mathematical kernel formula, not extra physical data or controls. Their sphere loads and angular derivatives through order two form a compact smooth family. Applying the same operator and trace estimates gives the full sphere H2 convergence. There is no 4pi loss: Q's displayed kernel is already FF4, while A's ordinary far field has to be multiplied by 4pi.

This route proves continuity with a quantitative O(delta) bound if its displayed estimates are carried through. It does not require a lower bound for an unrelated composed covariance. The observer remains separated from every housing by at least 6/k on Y_plus, and the ambient map is identity there. No convergence through a source singularity or a shrinking observation collar is used.

The physical-area bookkeeping is independent of the normal factor. For a scalar trace pulled back from C_delta,
\[
 \operatorname{Obs}E_{C_\delta}[\tilde f]
   =\int_\Sigma \kappa_\delta(y)
       \tilde f(\Psi_\delta y)
       \frac{J_\delta(\theta)}{J_0(\theta)}\,dS_B(y).       \tag{4}
\]
Thus a fixed-reference kernel for this integral includes the surface Jacobian. The point kernel in (3), defined per physical area on C_delta, does not acquire an extra area multiplier. Using the Green derivative avoids ambiguity about pulling back a Dirac density. The J_delta in affc's deleted row remains exactly once.

**The limiting odd field and the sign of a real profile.** Let
\[
 T(x_1,x_2,x_3)=(-x_1,-x_2,x_3),\quad
 \bar\theta=\theta_*+\pi,\quad
 \bar y=Y_0(\bar\theta,\pi),\quad
 \bar y_\delta=\Psi_\delta\bar y .
\]
The two points bar y and T bar y are distinct, since the torus stays away from its rotation axis. T preserves every term of the stipulated Cartesian H2 norm: each derivative picks up only a sign. It also preserves the full covariant sphere H2 norm. Hence its pullback is a unitary self-adjoint involution on the actual X. This is only the discrete symmetry needed in R.P:301–354; general rotational orthogonality is unnecessary.

Let L_delta be the **complete** affc(S5) leading residual for this housing and angle, with its actual original load, full Gram and real passive derivative retained. Axisymmetry gives \(P_{C_\delta}g_\delta\) exactly even under T. Therefore
\[
 L^-_\delta=\frac{L_\delta-TL_\delta}{2}
 =\frac{J_\delta(\bar\theta)g_\delta(\bar\theta)}2
       \left(P^{C_\delta}_{\bar y_\delta}
              -P^{C_\delta}_{T\bar y_\delta}\right).       \tag{5}
\]
The entire passive term is removed from this pairing exactly, whatever its size. This is not an estimate that r_D is small or uniformly bounded as delta tends to zero.

Equations (2)–(3) give in the unchanged X
\[
 Z_\delta:=\delta^{-1}L^-_\delta\longrightarrow
 Z_0:=-\alpha\,q_B(\bar y)
              \left(\kappa_0(\bar y)-\kappa_0(T\bar y)\right),
 \qquad \alpha=\tfrac12J_0(\bar\theta)>0.                 \tag{6}
\]
The real multiple is specifically **negative**: minus J_0/2. No conjugate of q appears in the field.

Z_0 is nonzero. If the two point Poisson columns had identical observation, their difference would vanish on an exterior open annulus and hence throughout G_B. Their boundary distributions are deltas at different points. More concretely, Q.P:500–703 gives the actual physical-area off-diagonal conormal singularity \(1/(2\pi r^3)+O(r^{-2})\) on any fixed smooth wall: near bar y the conormal of its point column diverges with this leading coefficient, whereas the column from T bar y is smooth. This contradicts an identically zero difference. It is the mechanism used in A.P:331–342 and R.P:327–334. A worker should include this argument, not infer real coupling solely from nonvanishing.

Choose a small fixed patch about bar y on which |q_B| stays positive, disjoint from its T image. Take a nonnegative smooth mollifier eta supported there and normalized by
\[
 \int_\Sigma\eta\,dS_B=1,\qquad \eta_T(y)=\eta(Ty).
\]
Both lobes have mass one in **physical B area**. With the width chosen sufficiently small, the real, fixed profile
\[
 f=\alpha(\eta_T-\eta),\qquad V=K_B f                     \tag{7}
\]
satisfies \(\|V-Z_0\|_X\le\|Z_0\|_X/4\). This follows directly from continuity of \(y\mapsto q_B(y)\kappa_0(y)\) in X, supplied by the separated kernel estimates; it is a Bochner-integral approximate identity. No complex multiplier, phase division, or freely chosen complex density is used. The sign in (7) is the one giving positive coupling with (6). Reversing the lobes gives the opposite pairing.

The chosen f is smooth, real, T-odd, has zero physical mean, and has finite Cj norm for every fixed j. Its width, support and seminorms are fixed **before delta is frozen**, hence before n and h. It is not an n-dependent or h-dependent concentrating control.

Since q_B is T-even, K_B commutes with T, so V is odd. In particular
\[
 (L_\delta,V)_{\mathbb R}=(L^-_\delta,V)_{\mathbb R}.
\]
We have \((Z_0,V)_{\mathbb R}\ge3\|Z_0\|_X^2/4\). Reducing delta_0 using (6) gives the proposed positive bound
\[
 (L_\delta,V)_{\mathbb R}
       \ge \tfrac12\delta\,\|Z_0\|_X^2>0,
       \qquad 0<\delta<\delta_0.                         \tag{8}
\]
There is no assumption that the drilled body D or its error has T symmetry. Only the exact leading term is decomposed; the complete physical remainder is still paid in X.

This also addresses R25's diagnostic for a new initial support choice. Choose a fixed T-even cutoff chi equal to one on the two supports and supported where q_B is nonzero. With R25's real adjoint b, Cauchy–Schwarz gives
\[
 J^-_\delta=\int_\Sigma\chi\,b_{L^-_\delta}^2\,dS_B
       \ge \frac{(L_\delta,V)_{\mathbb R}^2}
                    {\|f\|_{L^2(\Sigma)}^2}>0.           \tag{9}
\]
It then also makes the unprojected R25 diagnostic positive. These are the newly specified theta, support and initial-gap data, not a positive result for R26's frozen ones.

The distinction from R25's abstract countertest is exact: the present limiting target is shown to lie in the closure of the image of these real controls, with an explicit approximating family. Analytic q, complex Poisson solvability and a single optical scalar by themselves never supplied that property.

**A precise proposed worker claim.** For the fixed original B,k,d,p and exact X, establish the existence of theta_*, two fixed physical support patches, one real smooth T-odd f, and numbers delta_0,c>0 such that for every 0<delta<delta_0:

- the accepted collar choice can realize delta, W is defined on all G_C_delta, and the two affc(S1) conditions hold at that same theta_*;
- the actual moving-point physical-area kernels obey (3), including full FF4 H2;
- the full affc leading residual obeys \((L_\delta,K_Bf)_{\mathbb R}\ge c\delta\).

All constants and this entire statement precede n,h. Keep the complete definitions of H0, G0, E0, b_load and r_D; no unused tuning controls or deleted third coefficient are supplied by this statement. This is a proposed claim and proof architecture, not an accepted result.

The decisive obligations are: the actual Cauchy/phase argument and uniform C1 trace expansion; the Green-load specialization of the full inverse and moving normal in (3); the source nonvanishing and physical-area mollifier normalization; the exact symmetry and conjugation/sign checks in (5)–(8); and a literal order-of-choices ledger tying this member to be009/affc. No thin-tube moving-family proof is needed for this claim, and it duplicates neither N54's actual moving-family data nor R42's normalized transfer.

**What a subsequent physical consumer would still have to pay.** Freeze one delta_* in that interval, then all its source data and the chosen f. Write
\[
 \ell=\|L_{\delta_*}\|_X,\quad
 \lambda=(L_{\delta_*},V)_{\mathbb R}>0,\quad
 \eta_{\rm ang}=\lambda/(\ell\|V\|_X)>0,\quad
 p_j=\lambda\|f\|_{C^j}/\|V\|_X^2 .
\]
The angle may be very small. The passive even term, a small Gram eigenvalue, or other constants can make the price poor. None has to be bounded uniformly as delta tends to zero for this one-time initial choice. Positivity of the full fixed-delta Gram and passive/source branches comes from the actual be009/affc data, not from q being nonzero. Their constants must be retained.

For an early affc parameter tau with 1-tau bounded below, put \(A_s=(1-\tau)s^2\), and take the actual height
\[
 w=A_s\,\lambda f/\|V\|_X^2 .
\]
The R25 ledger can be reconstructed for this f using only its positive pairing; f need not equal an adjoint-squared test. It needs, at that same design,
\[
 C_Rs^3+E_{\rm phys,n}(h)\le A_s\ell\eta_{\rm ang}/4,\qquad
 A_s p_6\le\varepsilon_{\rm out},\qquad
 C_BA_s^2p_6^2\le A_s\ell\eta_{\rm ang}^2/32.             \tag{10}
\]
With the complete quadratic full-X Taylor remainder, these are the conditions behind R25's fixed fractional squared-norm gain. They must be imposed together with all affc source, phase-chart, route, full Gram/load/root, physical error, reach and gap inequalities **before** the new n and positive h are qualified. Accepted affc's existing error allowance alone need not meet the stronger angle-dependent allowance.

There is one useful geometric dependency to record accurately. The surface profile f can be fixed independently of delta, but an ambient extension which fixes C_delta uses a normal cutoff of width rho<delta_*/8, as in R.P:36–104. Its Cj extension and inverse-map constants can grow as delta_* decreases. For a frozen positive delta_* they are finite, independent of n,h, and enter epsilon_out and C_B. Choose the physical height small enough to preserve the gap, for example |w|<=delta_*/4, and the complete outer tubular reserve. The ambient support stays inside |x|<41/k, fixes the entire inner D and every channel/root, and is disjoint from all observation sets. All inverse-map, normal and area factors must be retained.

Thus a proved claim (8), followed by this complete initial qualification, could give a new actual finite instance with a precision-independent fractional ordinary outer decrease. It would not be merely a positive derivative along successively vanishing precision-dependent controls. The fraction is allowed to depend on the once-fixed delta_*; no lower fraction uniform over all small gaps is claimed.

This still gives no paid route out of the known nonzero housing region, no continuation of the newly moved B field through the old G_C, no closed input class, and no next-target qualification. R.P:236–245 and 423–429 explicitly preserve those gaps, as do pinned task sections 3.2–3.3 and 4.1. A local outer step cannot be relabeled as escape or full H. Repeating small-gap initializations would be seed replacement, not iteration.

For the **actual current instance**, the only valid output is this architectural distinction. Its original delta, theta, L, n,h and controllers are untouched. Unless that existing delta is independently proved to lie in the new bound with the required same data, (8) supplies no lower bound for its coupling. R26 remains the independent fixed-instance investigation and receives no success credit from this report.

**Actual read scope and source bindings.** All line references above are to the following reader-owned snapshots, identical to the identified native strings or original public R25 files. Native fact_get(with_proof=true) succeeded for all three accepted facts. R25 S and P were also checked as exact substrings of GM 517130d73d83847e's evidence, and their original-file/snapshot hashes agree. The fresh be009 and affc S/P hashes equal the previous moving-junction audit's hashes.

| Body | Fresh text read for this bounded audit |
|---|---|
| [B.S](INITIAL_GAP_READBACK/be009316fe50f7a8.S.md) | Lines 1–60; initial width, fixed objects/norm and cavity setup. |
| [B.P](INITIAL_GAP_READBACK/be009316fe50f7a8.P.md) | Lines 1–208; actual continuation, nonresonant layer, Poisson normalization, source/Gram/passive mechanism. |
| [A.S](INITIAL_GAP_READBACK/affc6ad13adab66d.S.md) | Lines 1–84 and 145–316; exact master norm, initial parameters, phase point, full leading residual, finite physical and obstruction scopes. |
| [A.P](INITIAL_GAP_READBACK/affc6ad13adab66d.P.md) | Lines 1–115 and 300–355; full norm kernel bounds, initial phase choice, actual leading residual. |
| [Q.S](INITIAL_GAP_READBACK/9c6765dbbdd8695f.S.md) | Lines 1–120; physical conventions and actual finite-norm regularity statement. |
| [Q.P](INITIAL_GAP_READBACK/9c6765dbbdd8695f.P.md) | Lines 169–414, 500–703 and 864–1301; complete inverse, physical derivative, Green/FF4 kernels, actual conormal singularity, full Part II estimates through the conormal/family conclusion. No whole-proof review claimed. |
| [R.S](INITIAL_GAP_READBACK/R25.S.md) | Whole statement. |
| [R.P](INITIAL_GAP_READBACK/R25.P.md) | Lines 34–429 and 518–710: physical support/Taylor module, requested sections 2–4 and 6, and outcome. Section 5's finite-endpoint proof was not reviewed. |
| [Main plan](INITIAL_GAP_READBACK/MAIN_PLAN.json) | Entire GM ad8310e22f05e9f1 entry, timestamp 2026-10-23T05:57:24.819867+00:00. |

Additional context reads: the complete project PROBLEM.md; current OPERATOR.md lines 1–60; targeted R25/initial-gap search hits in ROUTES.md and GUIDANCE.md; the prior MOVING_JUNCTION_SOURCE_AUDIT opening and task-relevant available output, without claiming a new whole reread; pinned PHAROS_LONG_TERM_TASK.md lines 55–119 and 175–211, plus targeted initial-design/escape search hits. That pinned task is at commit dc4f365a51aa19b283172bfefb050ddf2ba50858 and has SHA-256 d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5. Project PROBLEM.md has SHA-256 5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb.

| Frozen body | SHA-256 |
|---|---|
| B.S | 9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a |
| B.P | dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838 |
| A.S | 72ade9f5a102004c020783abd9b8339eb3dc6f8ea66f00271022fa1389a09305 |
| A.P | 5cfbe9d4f87c64858e016b09c99b540006d3c8953419b2c55b4f63e7f4390787 |
| Q.S | 43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b |
| Q.P | 10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07 |
| R.S | 12ff3a1dfd92576d9428c044809cf01f310ace2c37dda471ef6ea83b698c0149 |
| R.P | 1c3ea54b3accff2cc8c3632d7bcc364a1ecbd0007688d497b311ca54da2db4e8 |
| Main-plan JSON | 85d857e45b1cf15980664c034bb7f0ec0fc5c54bf5841b99c687028415e73e43 |
| R25 source-binding JSON | 5dbf88d810921edfba7be0aed13dd2ca6087bbca457e86eddf9a0699376f1789 |

Search-result retrieval or whole-body byte matching is not counted as a whole mathematical read. Truncated aggregate outputs were not used to claim additional reading scope. No current R26 proof, N54/R42 work, worker-private memory, sub67's external-paper advice, or new external source was read for this audit. There was no mathematical computation, actor launch, assignment, native submission, truth-store mutation, Goal/account/model action, protected or other-project edit, or outward publication. Only this advice and reader-owned source snapshots were written. Main retains the decision whether and when to ask a worker for the proposed probe after R26's natural return. This bounded task ends here.
