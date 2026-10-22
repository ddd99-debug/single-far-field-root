# Actual mixed-source continuation and analytic free-boundary regularity

2026-10-21 · sub1 advisory continuation · fixed problem and current guidance unchanged.

**Finding.** The standard analytic free-boundary mechanism does not presently supply the missing singular continuation interface. A precise candidate is Kinderlehrer–Nirenberg–Spruck (KNS), *Regularity in elliptic free boundary problems II*, Appendix Theorem A, with its Definitions 3.1 and 4.1. Its applicability would require a closed analytic elliptic boundary system for the **complete physical response and the moving graph**, with a covering linearization. The historical equations below have not been put in that class. Their known singular reduction retains an uncontrolled derivative with an instantaneous feedback coefficient exactly one. Neither an invertible auxiliary two-row matrix nor the actual one-sided source quotient supplies the missing covering/coercive estimate.

This is a precise nonapplicability finding for the currently available formulation, **not** a theorem that every possible elliptic reformulation fails. No new continuation result is claimed. In particular, the already reviewed Δ≠0, good open-sector, and full open-P=0 theorems remain paid. No physical construction, new mathematical computation, fact submission, actor, or route selection is part of this note.

## 1. Paid interface and the residual being examined

Historical paths in this note are relative to `research/CB2D_UNIQUENESS/rounds/` at the supplied tree **a3331d9111f12cbdccee1ec8171929016b26866d**, read from `materials/rethlas-history-20261021/repository.git`. E07/E08P refer to `planar_positive_history_coverage.md`. These complete originally reviewed results are high-confidence research baselines; lack of a new native registration is not a reason to doubt or repeat them.

| Historical input | Paid scope retained here | What is outside that scope |
|---|---|---|
| R007 B002 and R1_B_CONTINUATION_003 | On an actual regular mixed collar, Δ≠0 gives analyticity of the original wall, extension of the original graph, endpoint histories, actual densities, both mixed phases and physical field. The proof includes fixed Banach spaces, boundary-initial Picard, actual trace uniqueness and correct-side Schwarz gluing. | Singular Δ=0 points; any assertion that continuation removes original-μ mass. |
| R007 A004 as retained by E07 and reconstructed in MAIN004 | Qualified frozen quadratic/cubic type and specified **open** singular-sector continuation. | A regular selector for generally moving singular histories; replacement of measurable sets by intervals. This note does not re-review A004's complete original body. |
| R007 B003 + final MAIN004, reviewed by **R007 C_SOURCE_CLASS_005** | Complete source normalization, corrected reflection, exact actual-trace numerator factorization, fold/cubic drift and the limitations of those implications. | Holomorphic dependence of the source-boundary evaluation on a neighborhood of states. This C005 is distinct from R005's singular-measure C005. |
| R008 OPEN_P_ZERO_THEOREM_002 + its R2 report | An actual **whole open interval** with P≡0 and q,A,v,ρ nonzero at the base point gives the full local continuation conclusion. No open-Δ=0 or h′ condition is additionally required. | Nonisolated, flat or positive-measure P-zero sets with gaps. |
| R008 SINGULAR_REACH_RESIDUAL_002, included in that R2 review | The exact missing derivative, its second-phase projection, full-state comparison bounds and coefficient-one feedback identity. | Homogeneous moving-history uniqueness. |

The original bounded-double-coordinate R estimate is also paid, but is not a premise of a local analytic regularity theorem. Native `e4c1af8963ee1d40` and `0e9e4b0317bb0e20` were fetched **with statements only**: they preserve the complete canonical source, S/R and original-cover interfaces at their stated hypotheses. Neither produces the collar or the new source correlation sought here. No original endpoint-tail or common singular-mass estimate is attempted.

## 2. Exact unknowns, domains and complete source response

### 2.1 Physical problem and global response

Use the actual hypothetical nested equal-data pair relevant to this mixed-source interface. For each original obstacle D_j, let Γ_j be its **complete** smooth Jordan boundary, G_j its complete exterior, and ν_j the normal from D_j into G_j. The two physical fields satisfy

\[
 (\Delta_x+k^2)U_j=0\quad\hbox{in }G_j,\qquad
 U_j|_{\Gamma_j}=0,\qquad U_j-p\ \hbox{outgoing},\qquad
 q_j=\partial_{\nu_j}U_j.
\]

Here p(x)=exp(ikd·x) has its original coefficient one. An exact way to **name**, rather than approximate, the unknown nonlocal source response is

\[
 q_j=\mathscr Q_k[\Gamma_j]
 :=\partial_{\nu_j}p+
 \Lambda^{\mathrm{out}}_{\Gamma_j,k}(-p|_{\Gamma_j}),                 \tag{2.1}
\]

where Λ takes the boundary value of the unique outgoing exterior Helmholtz solution to its derivative in the specified ν_j direction. This is a definition through the original forward problem, not an extra Neumann datum, an analytic boundary law, or a claimed shape estimate. It retains the response of the entire boundary. No inverse of a resonant interior single-layer operator is assumed. The second physical phase uses the conjugate actual density; it is not a second independently outgoing scattering experiment with incident p⁻¹.

For the local history take D=D_−, Γ=Γ_−, G=G_− and q=q_−. Let b:[0,T]→Γ be the original positive arclength parameter, τ=b_t, |τ|=1, ν_D=−iτ. A star on a domain means conjugation. Independent complex characteristic coordinates are z,w, with the physical plane w=bar z. Set κ=k²/4 and

\[
 p(z,w)=e^{\lambda z+\eta w},\qquad
 \lambda=\frac{ik}{2}(d_1-id_2),\quad
 \eta=\frac{ik}{2}(d_1+id_2),\quad \lambda\eta=-\kappa,\qquad
 J(\zeta)=\sum_{m\ge0}\frac{(-\kappa\zeta)^m}{(m!)^2}.
\]

The planar physical kernel is Φ_k(r)=iH₀⁽¹⁾(kr)/4. Its exact logarithmic split is E(t)−J(t)Log(t)/(4π); E is the entire regular part, and Eᶜ=E−iJ/2. Thus, for f₁=q, f₂=bar q, with (p₁,p₂)=(p,p⁻¹) and (E₁,E₂)=(E,Eᶜ), the **complete** fixed-cut source is

\[
 U_f^{\sigma\varrho}(z,w)=p_f(z,w)
 -\int_0^T E_f(t_r)f(r)\,dr
 +\frac1{4\pi}\int_0^T J(t_r)
       [\ell_z^\sigma(r;z)+\ell_w^\varrho(r;w)]f(r)\,dr,
 \quad t_r=(z-b(r))(w-\bar b(r)),                              \tag{2.2}
\]
\[
 \ell_z(r;z)=\log(z-a_*)+\int_0^r\frac{b'(s)}{b(s)-z}\,ds,
 \qquad
 \ell_w(r;w)=\log(w-\bar a_*)+
              \int_0^r\frac{\bar b'(s)}{\bar b(s)-w}\,ds.       \tag{2.3}
\]

The signs/sheets are the original ones. The interior zero identity is an actual source identity on D×D*, not the value of a continued exterior branch. Both distinct outer-wall densities and their own complete formulas remain in the common-exterior comparison.

### 2.2 Mixed collar and function-valued histories

The consumer is an actual regular collar of the **same normalized S**. In the canonical notation of the two fetched native statements, S normalizes the physically selected component of VHᶜ−VᶜH=0; H=−∫ΓJq and V is the complete source with the ratio logarithms ℓ_a(z)=log((z−a)/(z−a₀)), ℓ_a*(w). Its canonical R=4πV/H, extended over removable points, satisfies

\[
 e^R=(z-a_0)(w-\bar a_0).
\]

Keep the original based cover π:𝔻→S and, when its supplied endpoint map is used, μ=(Z_b,W_b,R_b)_*(dθ/2π), with Z=z∘π and W=w∘π. No cap measure replaces this μ. On a genuine exterior cap Ω_e⊂G, the original graph

\[
 X(z)=(z,\phi(z)),\qquad g(t)=\phi(b(t))\in G^*
\]

is holomorphic and smooth to its source edge. Both arriving phase zero equations hold on that entire one-sided graph. This open domain comes from the collar hypothesis; it is not inferred from positive original-μ mass. A mixed point has ρ=g−bar b≠0. It is not a physical point (b,bar b), and is not a two-source-face corner.

Write the full-wall vector as **𝓑**, to distinguish it from the derivative B_m below:

\[
 \mathcal A_t(\xi)=\int_t^T
    J((\xi_1-b(r))(\xi_2-\bar b(r)))(q(r),\bar q(r))^T\,dr,
 \qquad \mathcal B=\mathcal A_0,
\]
\[
 F_t(\xi)=\mathcal X_0(\xi)-\frac i2\mathcal A_t(\xi)
                           +\frac{in_*}{2}\mathcal B(\xi).      \tag{2.4}
\]

𝓧₀ is the actual entire-in-first-coordinate continuation of the ie reference. It contains both incident phases, both E terms and both source logarithms from (2.2). Its domain is ℂ×the specified exterior w-cover, not all ℂ². The integer n_* includes the actual comparison transport; it is not selected to make a root zero. The complementary component 𝓨₀ is holomorphic on the exterior z-cover×ℂ, and U₀=𝓧₀+𝓨₀ on matched refinements. Each component has its actual coordinate periods.

At a mixed point one can choose a **fixed full field bidisk** B_x around (b,g), with its second disk compactly inside G*. Consequently F_t is analytic in ξ even across ξ₁=b. This paid frozen-field analyticity does **not** assert analyticity of t↦F_t or of b(t).

Let

\[
 C_t(\zeta)=\overline{F_t(\bar\zeta)},\quad
 Y(t)=(\bar b(t),\bar g(t)),\quad
 \Pi=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 L=DF_t(X)(1,v)^T,\quad v=\phi'(b).
\]

C is coefficientwise reflection, not the physical phase operation at a mixed point. The exact endpoint/field equations are

\[
 F_{j,12}=-\kappa F_j,\qquad F_t(X)=C_t(Y)=0,\qquad
 L=-\frac{i}{2\tau}(q,\bar q)^T,                              \tag{2.5}
\]
\[
 \dot F(\xi)=-J((\xi_1-z)(\xi_2-Y_1))L,\qquad
 \dot C(\zeta)=J((\zeta_1-Y_1)(\zeta_2-z))\Pi L,
 \qquad DC(Y)\dot Y=-\Pi L.                                  \tag{2.6}
\]

A dot means τ⁻¹d/dt on the actual trace, until a holomorphic endpoint state has been constructed. The existing state space is

\[
 H^\infty(B_x;\mathbb C^2)\times
 H^\infty(\bar B_x;\mathbb C^2)\times\mathbb C^2.             \tag{2.7}
\]

Its bounded interior field evaluations do not include evaluation across the second-coordinate physical source boundary. Equivalently, the exact boundary operator one would have to regularize is

\[
 \mathfrak B[b,\phi](t)=F^{\,b}_t(b(t),\phi(b(t)))=0,
 \qquad q=\mathscr Q_k[\Gamma_b],\quad
 \partial_{\bar z}\phi=0\ \hbox{on the actual exterior cap}.   \tag{2.8}
\]

This notation does not discard 𝓧₀, 𝓐_t, 𝓑, their dependence on the entire original source, or the actual sheet. In particular the conjugacy sum still contains the integral with kernel
J((b(t)−b(s))(g(t)−bar b(s))) minus its complex conjugate. Its diagonal vanishing is an integration gain, not an analytic smoothing estimate for an unknown smooth wall.

## 3. What the exact degeneracy says

Put P=F₁,₁(X), A=F₁,₂(X), B_m=F₂,₂(X), Δ=qB_m−bar q A. The already-paid determinant and frozen exterior Hardy block are

\[
 \det DF(X)=-\frac{i\Delta}{2\tau},\qquad
 \begin{pmatrix}-q&A\\-\bar q&B_m\end{pmatrix}.               \tag{3.1}
\]

At qA≠0, Δ=0, the actual phase ratio h=B_m/A=bar q/q has modulus one. The reflected zero equations are compatible, but the kernel of DC has a direction (bar A,−bar P) with nonzero first component. Thus the undetermined direction moves Y₁, which is the physical Schwarz coordinate. This is the historical actual-system calculation, not a new symbol proof.

### 3.1 The stronger actual-source quotient remains a trace

Subtract only the specified period: F̂_t=F_t−in_*𝓑/2. The complete source gives

\[
 \widehat F_t(\zeta,\bar b(t))|_{G^*}=0,\qquad
 K:=\widehat F_{t,2}(\zeta,\bar b(t))|_{G^*}
      =-\frac{i}{2\bar\tau}(q,\bar q)^T.                     \tag{3.2}
\]

For j=C₂,₂/C₁,₂ and δ=C₂,₁−jC₁,₁ at Y, R007 C005 verifies

\[
 N:=jL_2-L_1=\delta\frac{L_1}{K_1},\qquad
 \frac{L_1}{K_1}=\frac{\bar\tau}{\tau}\quad(q\ne0).           \tag{3.3}
\]

This is valuable actual-source information, valid without an open Δ-zero interval. But K₁ is evaluated at w=bar b∈∂G*, outside the interior evaluation domain in (2.7). The alternative

\[
 K_1=-C_{2,1}(Y)-(\phi^c)'(Y_1)C_{2,2}(Y),\qquad
 \phi^c(w)=\overline{\phi(\bar w)}                            \tag{3.4}
\]

uses φᶜ only known on the conjugate exterior. A Schwarz lift of exterior base points would put Y₁ in the conjugate **interior**. Thus (3.4) needs the very continuation sought. Adding K as a state only yields dot K=H₂ dot Y₁ with the next unclosed one-sided transverse jet H₂. The full reflection relation has zero evolution independently of dot Y and supplies no extra velocity equation. The exact two-wall entire transition cancels between its two source components; it does not make the two fixed-end histories equal.

The first missing state-level claim is therefore a holomorphic, locally controlled extension of K₁ on an invariant neighborhood of **complete actual-source states**, or an equivalent uniqueness estimate. The smooth nonzero value of K₁ and |N|=|δ| on the actual trace are not that claim.

### 3.2 The regular matrix does not remove moving-history feedback

R008 isolates this more sharply. At a good point with q,A,v,ρ≠0 and P=dot P=0, define on the actual neighborhood

\[
 p_c=C_{1,1}(Y)=\bar P,\quad a=C_{1,2}(Y),\quad
 s_c=C_{1,11}(Y),\quad j=C_{2,2}(Y)/a,\quad
 \delta=C_{2,1}(Y)-jp_c.
\]

p_c is not the incident plane. The full matrix uses C₁,₁₂ off the constraint set, and only on the actual trace simplifies to

\[
 M=\begin{pmatrix}p_c&a\\s_c&0\end{pmatrix},\quad
 r=\binom{-L_2}{\kappa(Y_2-z)L_2},\qquad
 M\dot Y=r+\binom0{\dot p_c}.                                \tag{3.5}
\]

The determinant −a s_c stays nonzero locally. With u=M⁻¹r and H=M⁻¹(0,1)ᵀ, the second phase gives exactly

\[
 \dot Y=u+H\dot p_c,\qquad
 0=R_2+\frac{\delta}{s_c}\dot p_c,\qquad
 R_2=L_1+DC_2(Y)u.                                           \tag{3.6}
\]

At δ=0 it does not determine dot p_c. On the actual trace its cancellation is precisely the same unknown derivative rewritten. For the auxiliary analytic flow omitting the last forcing, the reviewed comparison yields, with Z denoting the full state,

\[
 \|Z_a-Z_{\rm aux}\|(t)
 \le C\left(|p_c(t)|+\int_{\operatorname{between}(t_0,t)}|p_c(s)|ds\right),
 \qquad
 D\chi(Z)[\mathcal H(Z)]=1,                                  \tag{3.7}
\]

where χ(Z)=C₁,₁(Y) and 𝓗=(0,0,H). Shortening the interval cannot absorb the instantaneous term. The still uncontrolled auxiliary quantity satisfies

\[
 \widehat P'(z)=\widehat F_{1,11}^{z}(X(z))
       +\kappa(\phi(z)-\widehat Y_1(z))\widehat L_1(z).         \tag{3.8}
\]

The auxiliary reflected constraint does not make (3.8) zero without the missing actual trace matching. Open P≡0 makes the forcing vanish on the whole interval and is precisely the already-paid R008 regime. Positive mass or flat jets do not. The coefficient one in (3.7) is an exact evaluation identity; its significance is not an estimate extracted from the incident wave's coefficient one.

## 4. Exact primary-theorem interface

### 4.1 KNS: the applicable kind of theorem, with an unpaid input

[KNS 1979, Definitions 3.1/4.1 and Appendix Theorem A, pp. 645, 650–651, 680–682](https://www.numdam.org/article/ASNSP_1979_4_6_4_637_0.pdf): on a real half-neighborhood, consider finitely many unknowns u¹,…,uᴺ and analytic local equations Φ_r(y,D^αu)=0, with analytic boundary equations Χ_q=0. Assign integer weights s_r,t_j,r_q, max s_r=0; orders are at most s_r+t_j and r_q+t_j. The linearized principal interior matrix must have rank N for every nonzero real covector. For every nonzero tangential covector, the frozen homogeneous boundary problem must have **no nonzero exponentially decaying mode**. With ℓ=max(0,max_q(r_q+1)) and uʲ∈C^(ℓ+t_j) up to the edge, Theorem A gives local analyticity there. The proof bootstraps using linear overdetermined Lᵖ/Hölder estimates and then uses a boundary L² coercive estimate for analytic derivative bounds. Section 8 shows why a moving-boundary covering test must retain normal displacement; covering for a fixed wall is insufficient.

**Conditional match being proposed, not established:** if (2.1)–(2.8), with both physical phases and all histories, admit an equivalent finite local analytic system after a legitimate hodograph, and its complete linearization satisfies that covering condition, Theorem A could give analyticity of the wall variables in that system. The matching/reconstruction must also recover the original φ and arriving lift, rather than select another frozen root. The known history ODE is not itself such a finite local elliptic boundary system. No Banach-valued/nonlocal extension of Theorem A is asserted.

The first unpaid work is the **equivalent closed system and its covering/coercive estimate on actual physical source variations**. The theorem assumes those properties. It does not manufacture them from a smooth wall, an analytic kernel, or M⁻¹ in (3.5).

### 4.2 Scalar hodograph regularity does not add an extra physical datum

[Kinderlehrer–Nirenberg 1977, Theorem 2, p. 377, and its proof pp. 386–387](https://numdam.org/item/ASNSP_1977_4_4_2_373_0.pdf) requires a C¹ free boundary, a C² scalar solution of a nonlinear elliptic equation, u=0 and an additional law g(x,Du)=0 there, with ∇u≠0 and g_{p_n}≠0 at the base point. Analytic equation and law imply an analytic boundary. The hodograph y′=x′, y_n=u fixes the boundary, and the extra law becomes a noncharacteristic derivative condition for the inverse height. Theorem 1′ instead treats zero Cauchy data with a nonzero equation value at the zero jet.

For the actual source, q≠0 permits choosing a noncritical real phase locally. This supplies a possible hodograph coordinate, **not** a prescribed analytic g. Its Neumann trace is (2.1). Naming that unknown trace does not add the independent analytic boundary law required by Theorem 2. Theorem 1′ is likewise not a homogeneous Dirichlet Helmholtz theorem. A fixed-wall Dirichlet problem plus its unknown Neumann trace cannot force an arbitrary smooth wall to be analytic.

### 4.3 Analytic nonlocal response is a different statement

[Dalla Riva–Luzzini–Musolino, arXiv:2110.05393v2, Props. 3.1–3.4, Thm. 4.3 and Cor. 4.4](https://arxiv.org/abs/2110.05393v2) gives real analytic dependence of the pulled-back exterior response/DtN map on the boundary embedding, frequency and Dirichlet datum. The setting is **ℝ³**, C¹,α embeddings, and the kernel −e^(ik|x|)/(4π|x|) in their convention. Its mechanism is analytic dependence and inversion of the complete combined-layer operator. It is not a spatial analytic-free-boundary conclusion and is not a planar Hankel-kernel theorem.

Even a separately established exact planar counterpart would concern Γ↦𝒬_k[Γ] in function spaces. It would not turn a C∞ parametrization t↦b(t), the moving evaluation in (3.2), or the singular inverse in (3.6) into an analytic function of the endpoint coordinate. Analytic dependence on an infinite-dimensional input is compatible with nonanalytic individual input functions. This distinction is independent of the parameter-uniform high-frequency question assigned to sub2.

## 5. Full matching table

| Required part of a regularity application | Actual available object | Match / first missing part |
|---|---|---|
| Domain fixed by legitimate coordinates | Real exterior cap Ω_e, field bidisks B_x and bar B_x, plus the complete Γ and its exterior covers | These are different domains. No equivalent common-domain finite local system for their coupled unknowns has been supplied. |
| All boundary unknowns included | Wall b; exterior holomorphic φ; actual U_− and U_+ and q_−,q_+; F,C and reflected root Y | F,C are function-valued histories. Treating them as finitely many prescribed coefficients loses actual state dependence. |
| Bulk ellipticity | Physical Δ_x+k² is elliptic in ℝ² | F₁₂+κF=0 in independent complex field coordinates is not by itself a real elliptic boundary system in the endpoint variable. A proposed realification/CR augmentation needs its own symbol and weights. |
| Nondegenerate hodograph | q≠0 at a good point; the actual collar has its specified regular graph | Enough for a local noncritical real physical phase, not for covering the new boundary unknown. |
| Analytic coefficients near all evaluation arguments | J,E,Eᶜ,p and fixed-end F_t on the actual mixed bidisk are analytic | The moving endpoint dependence and K₁ at the transverse source face are not analytic-neighborhood data. Exterior φ,φ′ cannot be declared already extended coefficients. |
| Complete boundary conditions | Both F(X)=0 and C(Y)=0, actual density conjugacy, source normalization and full reflections | The reflected row loses the derivative in (3.6) at δ=0. Reflection and two-wall component transitions already cancel in the existing equations. |
| Covering linearization for a moving boundary | The paid block (3.1) and the exact residual (3.5)–(3.7) | Δ=0 defeats the old nonsingular block. Invertibility of M does not control p_c. No full augmented covering estimate is known here; none has been newly calculated. |
| Honest treatment of nonlocal terms | 𝒬_k[Γ]; complete 𝓧₀; moving 𝓐_t; full-wall 𝓑 and actual n_*; both source logs and their jumps | They must remain in an enlarged system or in a proved analytic nonlocal calculus with a coercive estimate. Smoothness, compactness, a one-order integration gain or a frozen reference alone does not provide that calculus. |
| Equations valid on an open neighborhood | Full collar zero equations are valid on an open one-sided domain | P=0/Δ=0 identities may hold only on sets with gaps. Their differentiated augmented equations cannot be imposed on those gaps. |
| Uniqueness identifies the actual branch | Same initial full histories and actual root | The missing homogeneous estimate for p_c is exactly the missing interval trace matching. Frozen root multiplicity two/three does not fill it. |
| Consequence uses the original geometry | Continuation, if obtained, must extend the original b and φ with their specified integers | It gives no original-μ nullity. The original S ends and original covering measure are not changed by adding a local germ. |

## 6. Where the complete single-Jordan source actually enters

Neither primary local free-boundary theorem has a complete single-Jordan/source-support assumption. Its global topology is not the reason its covering hypothesis holds: that must be verified from the equations. Thus these theorems cannot themselves supply the desired distinction from separated-source compatibility.

The complete Jordan condition is used concretely in the **actual source normalization**. All a∈Γ and the common interior point a₀ have the same winding index against loops in G. This permits the single-valued logarithms log((z−a)/(z−a₀)) normalized at infinity for the **entire** source support, and their conjugate-coordinate partners. The actual interior zero on D×D* and the connected source domains support the cross-domain source-component continuation used in (2.4). These inputs are already part of the restored history and the native canonical source interfaces. They do not establish (3.4) at conjugate-interior arguments or a new boundary row in (3.6).

With separately enclosed source components, one common interior a₀ need not cancel the index of every source point against every exterior loop. Conversely, in the present single-Jordan case remote portions of that same Γ still contribute to (2.1)–(2.4); connected support does not make their response vanish. Any proposed source-specific rank improvement must identify how that complete support condition constrains the retained response, beyond the already-paid logarithm normalization.

C093–C095 remains the positive benchmark supplied by the project: the reviewed three-dimensional local analytic-input section, finite original-plane remote-material response and joint closure show that local two-phase compatibility and nonlocal compensation can coexist. That history uses three-dimensional kernels, axisymmetric domains and separated complete material components. Here the kernel is iH₀⁽¹⁾/4, the sources are planar Jordan curves, and both characteristic logarithms remain. No three-dimensional counterexample or source formula is imported. In particular “the incident plane is fixed” is not an independent local boundary law and does not remove the complete response. This comparison uses the supplied mechanism card, not a new read or review of the entire C093–C095 proof package.

## 7. One bounded next probe, only as unproved advice

If main elects a proof-worker probe, make it the following **full-response covering test**, rather than another proof of (3.1) or the open-P=0 theorem.

At an actual good stationary P-zero point with q,A,v,ρ≠0 and Δ=P=dot P=0, retain a whole actual neighborhood with P and Δ allowed to vary. Use the exact boundary operator (2.8), with q determined by (2.1), both original phase equations, and the actual full histories. Fix the tangential reparametrization freedom. Derive the linearized equations for a normal wall displacement and an exterior graph variation, with the density variation obtained from the **complete outgoing physical response**, not varied freely or held fixed.

The precise question is: **after the nonsingular M variables are eliminated, does any independent boundary equation control the residual direction 𝓗 p_c in (3.7), with a covering/coercive estimate at δ=0?** The derivation must retain variations of 𝓧₀, the full arc endpoints/kernel/density/arclength, 𝓑 and its fixed actual integer, the physical normal, both E/Eᶜ/log terms, and the complete two-wall equal-field constraints. Do not assume that the equal-data pairs already form a smooth parameter manifold: write their linearized constraints explicitly. A representation using layer inversion must preserve resonant kernels or use an actually justified exterior formulation.

The output should name the full unknown vector, domain, operator orders/weights and decaying-mode test. Recovering the old Δ block is a check, not progress. If differentiated source equations are proposed to supply a higher-order row, prove that they are equivalent on the whole neighborhood and pay their analytic coefficient/evaluation domains; do not differentiate P=0 off its zero set. An estimate just on the actual trace, a nonzero coefficient without control of the coupled right side, or an absorption coefficient one is insufficient. If the derivation produces only (3.6) again, record that exact failure and stop this probe. No such calculation or estimate has been performed or accepted in this advisory note.

This probe concerns a local continuation interface. It would not settle existence/coverage of collars, the original-μ exclusion, the global joint-exit integral, or the full uniqueness problem.

## 8. Reading and provenance ledger

The eight specified historical bodies were extracted directly from the fixed supplied Git tree into `subagents/sub1/reading_inputs/`. Their full mathematical portions were read, including the residual and scope sections; truncated tool windows were followed by reads of the omitted portions. The original runtime instructions inside those frozen texts are historical. No worker-local memory or unrelated round corpus was read.

| Fixed-tree path | Read scope | SHA256 of extracted body |
|---|---|---|
| R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md | §§1–9, complete body | `8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb` |
| R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md | Complete report, including reconstructed proof and exclusions | `5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b` |
| R007/results/frozen/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md | §§1–10, complete body | `e1b800c05e1d31de7f75836e4a1180452966b66c48de6b7e520c7259fa7f96e0` |
| R007/results/frozen/MAIN_004/PERSONAL_DERIVATION_004.md | Final version §§1–9, including fold/cubic drift and actual-source limitations | `707a755834287d7b28b44f31a20f40581faa19319d5b7a2315df7847343fe75c` |
| R007/results/frozen/C_SOURCE_CLASS_005/FIRST_REPORT_005.md | Complete report §§1–11 | `08a156fb299064096347f1d460adeb5d9668d4f2d19d9b79990753bc83051ade` |
| R008/results/frozen/B_SINGULAR_002/OPEN_P_ZERO_THEOREM_002.md | §§1–9, complete body | `d5373fad84b5d187128b842472ddd1db52ee6674e79c22b8b4d0601f56216b96` |
| R008/results/frozen/B_SINGULAR_002/SINGULAR_REACH_RESIDUAL_002.md | §§1–8, complete body | `ae41c00c7825a3b80a9c5aad150e7d268e7f32e6865665f8e4a3a4f70d6cfd21` |
| R008/results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/FIRST_REPORT_002.md | Complete report | `49f545ff0b1249347d1717a5d156852af88dff77ce975d41e5c438beb863564b` |

Context: fixed `PROBLEM.md`, current `GUIDANCE.md`; current checkpoint/route material for task placement; `planar_positive_history_coverage.md` E07/E08P and their scope entries; complete `C093_C095_MECHANISM_REUSE.md`. Native fact reads were the two statements specified in §1, without their proofs. The preceding crossing-germ inquiry was not reopened.

| Public primary text saved in literature/papers | Version and actual reading |
|---|---|
| `kinderlehrer-nirenberg-1977-free-boundary.pdf` and `.txt` | Published *Ann. Scuola Norm. Sup. Pisa* 4(2), 1977, 373–391. Read hypotheses/examples needed for Theorems 1′/2, statements p.377, §3 transformation/Lemma 3.1 and Theorem 2 proof pp.386–387. Formula images checked on pp.377 and 387. The other free-boundary examples are not invoked. |
| `kinderlehrer-nirenberg-spruck-1979-free-boundary-II.pdf` and `.txt` | Published *Ann. Scuola Norm. Sup. Pisa* 6(4), 1979, 637–683. Read Definitions 3.1/4.1, their linearization/covering definitions, §8 and Appendix Theorem A/proof; formula images checked on pp.645, 650, 680–681. The specialized higher-order models elsewhere in the paper are not imported. |
| `2110.05393v2.pdf` and `.txt` | arXiv v2, 15 March 2022, *Multi-parameter analysis of the obstacle scattering problem*. Official version history checked. Read geometric hypotheses, exterior BVP, kernel convention, complete §3 operator/density mechanism, Thm.4.3 and Cor.4.4 with proofs. Not a read of the whole paper, and not a planar theorem. |

Searches: shared memory first; one Matlas query for analytic nonlinear elliptic systems with complementing boundary conditions; public primary-source searches for KN/KNS, exact hodograph/free-boundary hypotheses, and analytic Helmholtz response operators. The Matlas hits did not supply the moving-source interface; in particular an analytic-Dirichlet theorem on an already analytic boundary does not apply. KN/KNS corrigendum searches did not locate a correction to the used statements; this is a search record, not an exhaustive certification. A planar Helmholtz shape-holomorphy thesis appeared as a lead, but its public ETH download returned HTTP 429; it was not read, saved, or relied on. The later surface/screen and open-arc search hits were also not imported. No search failure was treated as a mathematical absence result.

The primary theorem is a conditional tool, and the proposed new covering calculation is unproved advice. All established mathematics attributed to the restored history retains its original scope. The complete-source singular continuation interface remains unpaid.
