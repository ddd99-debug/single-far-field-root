# Cross-weight block: source-sensitive feasibility audit

2026-10-21. Advisory follow-up to [weight_transform_architecture.md](weight_transform_architecture.md). **New algebra and estimates below are unverified research advice, not native facts or a worker proof.** No actors, computations, physical constructions, submissions, or worker-task changes were made.

**Verdict.** No independent source-sensitive sign mechanism survives this audit. The two-weight block enlarges the *inequality test family* beyond the diagonal W inequalities, but its exact correction is the already paid one-weight mismatch correction evaluated at the sum of the weights. Once that correction is included, the block is a Gram matrix for every actual inner field. A negative uncorrected block could exclude matching for a particular pair; neither its occurrence for an actual pair passing W nor a universal source estimate forcing it has been established.

The smallest missing ingredient is a signed, geometry-sensitive estimate for a particular **real pairing of the actual outer source with the full trace response**, strong enough to dominate the annular derivative energy and the quadratic trace remainder. The same-source DtN equation and passivity do not supply that estimate. The precise threshold is located below. There is no recommendation for a worker round merely to certify this algebra.

## Exact nonzero-trace defect

Use the strictly nested planar setting and notation of native `f6548348a72fbee7`: $A=\Omega\setminus\overline D$, $\Gamma=\partial D$, $\Sigma=\partial\Omega$, and $\Phi=(\Re U_D,\Im U_D)^T$. All phases refer to the same original coefficient-one plane. Write
\[
s=a\cdot x,\quad T=\Phi|_\Sigma,\quad N=\partial_{\nu_\Omega}\Phi,
\quad Q=(\Re q_\Omega,\Im q_\Omega)^T,\quad S=\partial_\ell T,
\quad\alpha=a\cdot\nu_\Omega,\quad\beta=a\cdot\ell.
\]
Thus, with the material-to-fluid normal,
\[
E_a=\alpha(NN^T-QQ^T-SS^T+k^2TT^T)+\beta(NS^T+SN^T).
\]
Assume the exact zero rows Z. Set
\[
L(r)=\frac{\Delta P(r/2,a)}r,\qquad
\rho_r(s)=\frac{e^{rs}-1}{r},\qquad \rho_0(s)=s,
\]
with the removable value $L(0)=K(a)$. Define the actual volume matrices
\[
C(r)=\int_Ae^{rs}\Phi\Phi^Tdx,\qquad
J(r)=\int_Ae^{rs}(\partial_a\Phi\,\Phi^T-\Phi\,\partial_a\Phi^T)dx.
\]
For $r=u+v$, the previously proposed, uncorrected matched kernel is
\[
K^0(u,v)=\tfrac12L(r)-\tfrac{(u-v)^2}{4}C(r)+\tfrac{v-u}{2}J(r).
\tag{1}
\]
The full defect is
\[
\boxed{\mathscr D(r)=\frac12\int_\Sigma
\left\{\rho_r(s)E_a+e^{rs}\operatorname{sym}(TN^T)
       +\frac r2e^{rs}\alpha TT^T\right\}ds_\Sigma,}
\tag{2}
\]
where $\operatorname{sym}M=(M+M^T)/2$. The audited identity is
\[
K^0(u,v)+\mathscr D(u+v)
=G(u,v):=\int_A\partial_a(e^{us}\Phi)
                 \partial_a(e^{vs}\Phi)^Tdx.
\tag{3}
\]
These formulas retain the tangential term, the source cross terms inside $NN^T-QQ^T$, both phases, the mass, and the skew current. At $u=v=\tau$, multiplication by $4\tau$ gives the correction
\[
\int_\Sigma e^{2\tau s}
 \{E_a+2\tau\operatorname{sym}(TN^T)+2\tau^2\alpha TT^T\}ds_\Sigma.
\]
Its trace is exactly the expansion of MAIN003 (3.6)–(3.7); the centering uses only $\int_\Sigma E_a=0$. This diagonal check fixes the factor and sign in (2). Without Z one must instead center the pressure numerator by subtracting $\Delta P(0,a)$; the uncentered quotient need not have a zero-parameter limit.

There is also a useful check on the current, not an extra source sign:
\[
J(r)=\int_\Sigma\rho_r(s)(NT^T-TN^T)ds_\Sigma.
\tag{4}
\]
It follows from the divergence-free bilinear Helmholtz current, with the inner trace zero. At a match, $T=0$, hence $N=Q$, $S=0$, $\mathscr D=0$, and $J=0$. Away from a match, (4) retains the actual exterior response and cannot be replaced by zero. Vanishing of these weighted *integrated* currents does not mean pointwise phase alignment.

Equation (3) answers the main counterpressure. Every finite matrix of the **corrected** kernel is positive semidefinite automatically. A negative direction must belong to $K^0$, and the correction in (2) accounts for the discrepancy. The defect depends only on $u+v$. Thus the full one-weight balance for all weights already determines this correction; the lift contributes no independent PDE or source equation. This does **not** prove that diagonal W inequalities imply block positivity. Those inequalities contain less information than the full balance, and an off-diagonal block can in principle be a stronger screening test.

In particular, if $A_1=K^0(u,u)\succ0$, $A_2=K^0(v,v)\succ0$, and $X=K^0(u,v)$, the exact algebraic target for a negative block is
\[
\|A_1^{-1/2}XA_2^{-1/2}\|_{\rm op}>1.
\tag{5}
\]
No available source estimate forces (5). Positive *definiteness* of every block is not a necessary condition being asserted here; coincident weights already give null directions.

## The first unpaid source estimate, precisely

For two real phase vectors $b_1,b_2$, let
\[
w(s)=e^{us}b_1+e^{vs}b_2,\qquad
\Psi_w(s)=\int_0^s w(t)w(t)^Tdt,\qquad
\mathcal E_w=\int_A|w^T\partial_a\Phi+(w')^T\Phi|^2dx.
\]
Contracting (2) over this block gives
\[
\mathscr D[w]=\frac12\int_\Sigma
 \{\operatorname{tr}(E_a\Psi_w)+(w^TT)(w^TN)
             +\alpha(w^TT)((w')^TT)\}ds_\Sigma,
\quad K^0[w]=\mathcal E_w-\mathscr D[w].
\tag{6}
\]
Consequently negativity requires the **full correction to exceed the energy**, not just a positive correction.

To isolate the unpaid part, put $R=N-Q=\mathcal R(\Lambda_{\Omega,\mathrm{out}}T_c)$, where $T_c=U_D|_\Sigma$ and $\mathcal R z=(\Re z,\Im z)^T$. The source-linear part of (6) is
\[
\boxed{\mathcal I_w=\int_\Sigma
 Q^T\Psi_w(\alpha R+\beta S)\,ds_\Sigma
 +\frac12\int_\Sigma(w^TT)(w^TQ)\,ds_\Sigma.}
\tag{7}
\]
This is a splitting at one fixed actual pair; $Q$ and $T$ are not independent physical controls. The primitive in (6) is fixed throughout. Z permits a constant change of that primitive in the *total* defect, but need not cancel it in the source-linear and quadratic pieces separately.

The remaining part $\mathscr D_2[w]$ is quadratic in the trace:
\[
\begin{split}
\mathscr D_2[w]=\frac12\int_\Sigma\{&\operatorname{tr}(E_2\Psi_w)
 +(w^TT)(w^TR)+\alpha(w^TT)((w')^TT)\}\,ds_\Sigma,\\
E_2={}&\alpha(RR^T-SS^T+k^2TT^T)+\beta(RS^T+SR^T).
\end{split}
\tag{8}
\]
For a fixed smooth outer wall and fixed weights, let $C_\Lambda$ bound the full outgoing map $H^1(\Sigma)\to L^2(\Sigma)$, and let $M_\Psi,M_0,M_1$ be the suprema of $\|\Psi_w\|,|w|,|w'|$ on the height interval. The routine unsigned remainder estimate gives
\[
|\mathscr D_2[w]|\le C_{\rm rem}\|T_c\|_{H^1(\Sigma)}^2,
\quad C_{\rm rem}=M_\Psi(C_\Lambda^2+1+k^2/2)
 +\tfrac12M_0^2C_\Lambda+\tfrac12M_0M_1.
\tag{9}
\]
This is a diagnostic bound, with no uniformity over the allowed geometries claimed. It supplies an explicit sufficient **hypothesis on the actual source** for a negative block:
\[
\boxed{\mathcal I_w>\mathcal E_w+
 C_{\rm rem}\|T_c\|_{H^1(\Sigma)}^2.}
\tag{10}
\]
All quantities in (10) come from the original forward problems:
\[
q_j=(\partial_{\nu_j}-\Lambda_{j,\mathrm{out}})p,
\qquad U_D=p-S_\Gamma q_D,\qquad T_c=(p-S_\Gamma q_D)|_\Sigma.
\]
Thus (10) introduces no illumination or freely chosen density. But **nothing read supplies its signed lower bound**. Ordinary continuity bounds for $\Lambda$ and layer potentials estimate magnitudes; they do not align the two terms in (7) or make them exceed $\mathcal E_w$. Equations (7)–(10) locate the obstruction, not a new promising theorem. In particular, a bound that merely vanishes with $T_c$, or is assumed only when $T_c\ne0$, does not exclude a matched pair. A universal separator would have to use strict geometry and the complete source equation to force a contradiction even for a hypothetical zero outer trace.

The radiative passivity identity, with this normal and the project's far-field normalization, is
\[
\Im\int_\Sigma\overline{T_c}\Lambda_{\Omega,\mathrm{out}}T_c\,ds
 =k\int_{\mathbb S^1}|F_D-F_\Omega|^2d\theta\ge0.
\tag{11}
\]
It controls an unweighted imaginary pairing of the outgoing difference. Equation (7) is a weighted real pairing against the original source $q_\Omega$, includes tangential transport, and permits distinct phase vectors. Polarizing (11) controls the corresponding radiative form, not (7). Moving a spatial weight through the nonlocal DtN map also introduces a commutator. Real and imaginary parts of the DtN response must be coupled by realification; the real phases separately are not outgoing solutions. No sign is gained by suppressing this coupling.

The previously read Spence–Kamotski–Smyshlyaev coercivity theorem does not bridge this gap: it estimates a combined-field operator at sufficiently high frequency under a global vector-field condition, not (7) for an arbitrary Jordan wall at the original fixed $k$. Its Lemma 5.1 explicitly precludes those particular vector-field conditions on nonconvex smooth obstacles. This limits that technique, not all possible source estimates.

## Limits, localization, and scope

- **Zero weight:** $\mathscr D(0)=\frac12\int_\Sigma[sE_a+\operatorname{sym}(TN^T)]ds$. Z removes $\int E_a$, not this moment or the trace-normal term. Coalescing weights and rescaling their difference produces derivatives of $\partial_a(e^{us}\Phi)$, including $\partial_a(se^{us}\Phi)$; it gives another energy-minus-defect form. Without rescaling both terms shrink together. This is not a free negative or zero-energy direction.
- **Signed profiles:** Two weights give only the displayed two-exponential class. It permits signed $w$, but (6) pays $w'$. A phase rotation $w=\rho(\cos\vartheta,\sin\vartheta)$ pays both $\rho'$ and $\rho\vartheta'$. It also depends only on height, so cannot align phases independently at points on the same transverse slice. Even enlarging to arbitrarily many exponentials, uniform approximation alone does not control this derivative cost. Granting approximation with derivative control merely extends (6); it supplies no sign for its boundary term. The Gram kernel still contains $C,J$, and is not the Hankel kernel of $L$. Nothing here upgrades the previous note's signed cumulative Laplace-order condition to positivity of the cumulative measure or to Bernstein derivative inequalities.
- **Paid positive window:** Native `0535d8ff0f63926f` gives, for each fixed $S>0$, actual nested pairs satisfying Z and strictly positive full pressure for all directions and $0<\tau\le S/L$, with positive first moments. The shapes and constants may depend on $S$. This defeats a universal first-moment exclusion. It neither proves block positivity for those examples nor gives one pair passing all weights. No joint $S,L$ or glancing limit was investigated here.
- **Connectedness:** The annular balances and current identity use the complete boundary and homogeneous PDE; their derivation contains no sign-producing use of *one* Jordan source component. The source equation itself has the same form for other boundary topologies. An estimate such as (10) must use the actual single-component geometry at an identifiable step. Merely writing $\Lambda_{\Omega,\mathrm{out}}$ beside the word “connected” does not do so. This note addresses the nested W interface, not the separate nonnested comparison-domain problem.

## Historical reuse and dimension checks

P002's actual two-phase Gram and nonzero-trace/body corrections are retained, with the original R003 review limits. MAIN002's translated-sheet and recomputed-density compensations explain why testing a modified field is not testing the original homogeneous zero-trace problem. MAIN003's expanded outer response is retained exactly; its author cross-check is not retrospectively assigned R003's review status. Native `f6548348a72fbee7` now supplies the accepted full stress version used here. The extra block algebra remains advisory.

C093–C095 contributes a **positive mechanism**, not merely a warning: the same original unit plane can produce flexible local effective illumination through the full response of actual common remote material, and a jointly solved feedback equation can close the entire walls. This is why treating the source-linear part (7) as absent or independent of the geometry would be substantive. That high-confidence historical construction is three-dimensional, has disconnected material/complete boundary and shared remote components, and is not a strictly nested planar example or a counterexample to (10) in the present class. No construction, connection of components, or planar transfer is attempted.

All new expressions are bounded-annulus planar formulas. Sources use $\Phi_k^{(2)}=iH_0^{(1)}/4$, $r^{-1/2}$ outgoing decay, $ds$ on complete curves, $dx$ in the planar annulus, and the same coefficient-one incident phase. Equation (11) uses $F_{\rm new}=c_kF_{\rm old}$, $c_k=e^{i\pi/4}/\sqrt{8\pi k}$. The exterior DtN map is the forward map of a candidate geometry, not additional measured data; no interior nonresonance is assumed. No three-dimensional FF4, spherical mode estimate, remote-torus scaling, or interior eigenvalue inverse has been imported.

**Assessment for main:** retain the lift as a precise diagnostic, but it does not currently justify a separate source-sensitive route allocation. Revisit only when an independent planar full-source estimate controls (7) relative to (8) and the energy, or supplies another actual-source restriction on the block entries. No automatic native-gate request or candidate worker theorem is warranted by this audit alone.

## Actual reading ledger for this follow-up

- Read fixed `PROBLEM.md`, current `expert_guidance/GUIDANCE.md`, `materials/launch-20261021/USER_AUTHORIZATION.md`, and current language/preferences in `OPERATOR.md` (lines 1–46; historical operating instructions were not adopted).
- Read `literature/notes/weight_transform_architecture.md` in full, including its earlier primary-source reading ledger. Read `literature/notes/c093_c095_positive_interfaces.md` in full through two targeted segments. Its original C093/C095 proofs and review packets were **not** independently reread in this follow-up; their positive mechanisms and evidence boundaries are reused from that note.
- Native `fact_graph/facts/f6548348a72fbee7.md`: complete statement and proof A–D. Native `0535d8ff0f63926f.md`: statement and concluding Scope; the construction was not rederived or reassessed. Direct read only; no graph modification.
- Historical prefix `materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/`, preserved source commit `a3331d9111f12cbdccee1ec8171929016b26866d`: `P_002/P002/PERSONAL_DERIVATION.md` §§3–4, lines 44–137; `MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md` §3 through (3.8), lines 155–242; `MAIN_002/MAIN002/PERSONAL_DERIVATION.md` §3, lines 145–227, and §§5.1–5.2, lines 249–339; `R_003/R003/REVIEW_MATRIX.md` in full. Existing bindings and wider prior coverage remain in the previous architecture ledger and `history_r017_interfaces.md`; no fresh whole-corpus verification is claimed.
- Previously saved primary text `literature/papers/spence-kamotski-smyshlyaev-2015-coercivity.txt`: reread Condition 3.1, Conditions A/B, Theorem 3.2 (text lines 1110–1190), and Lemma 5.1 with proof (2171–2248). [Author manuscript](https://people.bath.ac.uk/eas25/SpKaSm13.pdf), published CPAM 68 (2015), 1587–1639. Used solely to check the exact mismatch of the available coercivity technique. Bernstein, Buescu–Paixão and the matrix-moment texts were not reread; their earlier hypothesis audit is preserved, not upgraded.
- No new external search: the exact defect did not identify an applicable additional primary theorem. No worker-local memory, sibling investigations, angular-kernel countertest, original-cover analysis, or finite-isofield construction was read or duplicated.
