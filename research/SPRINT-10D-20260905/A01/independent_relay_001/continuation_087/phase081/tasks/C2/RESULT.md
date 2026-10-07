# C087 C2 — direct finite-channel/full-wall realization test

**Correction after smooth-cap follow-through and exact C033 reading:** the attached-cap scheme with fixed outside wall is already excluded by C033 exposed-component rigidity. Its former interface-kernel “open arrow” was misclassified. See SMOOTH_CAP_FOLLOWTHROUGH.md for the concrete finite C-infinity cap family, exact complete-field Taylor bound, the full C033 dependency statement/application, and the scope correction. RESULT_v1_before_C033_read.md preserves the first packet unchanged. The only remaining unclosed extension would move an entire affected boundary component, thus also changing the formerly fixed exterior operator and plane-wave forcing, or replace a separate complete component.

Terminal verdict: **CHECKPOINT**.

Original fixed-plane-wave problem: **UNRESOLVED**. Mathematical status of the new arguments: **AUTHOR_RESEARCH**, independently verified: **NO**, formalized: **NO**. No admissible same-data pair has been constructed. No general uniqueness claim is made.

RH_MODE=RETHLAS_ONLY; exposure=HISTORY_AWARE NEW_CONTEXT. Required model is gpt-6-astra / ultra; effective backend is UNVERIFIED. C2 read the original input and the current common packet before working. The initial packet used no other current author draft or old carrying proof. After the lead identified overlap in the smooth-bump follow-through, C2 read the complete finite-order/contact/component modules of the designated C033 proof; actual order is documented in the addendum. Native memory was initialized and appended. No descendants, new model sessions, verifier calls, Goal/Git/service/configuration operations, or installations were performed. Only C2's directory was written, apart from the explicitly required native shared memory calls.

## 1. Proposed actual geometry and the intended new arrow

The direct construction attempted here is a bounded smooth solid with an open dimple consisting of a finite straight neck and a smooth closed cap. The mouth opens into the unbounded exterior. The dimple is fluid connected to infinity, not an isolated hidden cavity. Every physical wall is sound-soft. There is no artificial complex loading and the incident field is always the original coefficient-one

\[
p(x)=e^{ikx\cdot d}.
\]

The cap depth and cap shape are design variables; neither a same-data seed nor an equality-preserving path is assumed. Both terminal bodies must remain finite, distinct, smooth, and have connected exterior. A smooth body containing such a dimple is an ordinary embedded smooth cup-like solid. One can choose its outer body asymmetric and large, so no rotation-generated extra incidence or global small-obstacle envelope is silently introduced. These are **actual unmatched physical geometries**, not purported matching candidates.

The hoped-for arrow was: tune a finite cap displacement through an integer guided phase period, then obtain two different complete physical obstacles with the same full complex far field. Sections 3–5 defeat the pure separated-channel version. Section 6 records the complete smooth-cap interface formulation; the follow-through addendum explains why C033 already excludes its distinct fixed-body realization.

## 2. Applicable uniqueness envelopes checked first

### Public source and exact scope

Source: Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*, Inverse Problems 28 (2012), 035007; paper_id=`Ikehata-2012-positive-supersolutions`; arXiv=`1912.05139v1`; theorem_id=`Theorem 1.2`, with `Corollaries 1.2–1.3` and `Lemma 2.1`. The full seven-page PDF was downloaded into this directory, extracted with the existing pdftotext, and read, including the proof.

The source's obstacle setting is a bounded domain in R^m, m=2 or 3, with C2 boundary and connected complement. Within the class whose obstacle closures lie in a common connected open set O, suppose a real v in C2(O) is positive everywhere and satisfies

\[
\Delta v+k_0^2v\leq0\quad\hbox{in }O.
\]

For k<=k0, the complete complex far field for one fixed incident plane wave determines the obstacle within that class. In particular, for O=R times Sigma, with Sigma a bounded connected planar domain and k²<=lambda_1(Sigma), the corresponding cylindrical containment class is unique. For O=R² times an interval J, the analogous condition is k²<=lambda_1(J).

**Definitions and applicability.** O contains all compared obstacle material, with closure contained in O. It is not the fluid neck. Thus a narrow channel in a large body does not by itself satisfy the theorem. The proof divides a zero-boundary defect solution by positive v; the resulting divergence-form equation has nonpositive zeroth-order coefficient and the maximum principle forces it to vanish. The method fails beyond the containing-domain spectral threshold, where the required positive supersolution need not exist. This is a genuine partial result, not a route to the full original class merely by relabeling a neck.

### A defect-size check derived directly for this attempted mechanism

For a hypothetical nested cavity change, assume the complete fluid difference Omega is bounded, its original physical total field belongs to H0^1(Omega), and Omega lies in Sigma times (a,a+H). This is the actual field of the larger fluid cavity, not a compactly supported difference asserted to be a homogeneous mode. If complete exterior data match, both real and imaginary parts vanish on the entire defect wall. They are linearly independent: a constant phase relation on Omega would, by unique continuation, hold throughout the connected physical exterior; on x=td at infinity it would force a fixed real linear combination of cos(kt) and sin(kt) to be O(1/t), which is impossible unless both coefficients are zero.

Hence k² is a Dirichlet eigenvalue of Omega with multiplicity at least two. Let mu1<mu2 be the first two transverse Dirichlet eigenvalues, counted with multiplicity. Domain monotonicity and separation on the containing product give the necessary inequality

\[
k^2\geq\lambda_2(\Omega)\geq
\min\{\mu_1+4\pi^2/H^2,\ \mu_2+\pi^2/H^2\}.
\]

This follows directly from the two-dimensional real eigenspace, the Rayleigh min-max characterization, and product eigenvalues mu_j+n²pi²/H². It is a screening envelope, not a novel general rank argument. In particular, if k²<mu2, such a defect requires H>=2pi/sqrt(k²-mu1), and if k²<=mu1 no finite H is possible. The same conclusion can be obtained with a positive transverse supersolution. The assumption that the whole defect fits the product is essential.

## 3. A complete physical finite-mode obstruction

### Statement C2.1

Let D be an admissible original obstacle and U=p+u^s its physical total field. Use orthonormal coordinates x=y+t e, where e is any unit axial vector and y is in e-perp. Let Sigma be a nonempty bounded smooth connected planar domain. Assume

\[
\mathcal T=\{y+t e:y\in\Sigma, t>t_0\}\subset G_D.
\]

Thus the tube *core* is unobstructed from a collar to infinity; its lateral boundary need not remain physical outside the collar. Let phi_j be transverse Dirichlet eigenfunctions on Sigma. There cannot exist a finite set J and an open axial interval I subset (t0,infinity) such that

\[
U(y,t)=\sum_{j\in J}a_j(t)\phi_j(y)
\quad(y\in\Sigma,\ t\in I).
\]

### Proof

The Helmholtz equation on the product interval and orthogonality imply

\[
a_j''+(k^2-\mu_j)a_j=0.
\]

The assertion may be understood distributionally first; the coefficients are smooth by projection. Extend each scalar ODE solution to all real t. The resulting finite sum W solves the Helmholtz equation throughout the connected half-tube T, and W=U on the nonempty open subset Sigma times I. Interior unique continuation gives W=U on T.

Set V=span{phi_j:j in J} in L²(Sigma). For every t>t0, U(.,t) lies in V. Writing d=d_perp+(d dot e)e, the incident profile is

\[
p(y+t e)=e^{ikt(d\cdot e)}g(y),\qquad
g(y)=e^{ikd_\perp\cdot y}.
\]

We have g notin V. Indeed each element of V has zero Dirichlet trace on partial Sigma, whereas the smooth function g has modulus one there. Equality in L² would give equality as H1 functions and hence equality of their traces, a contradiction. Since V is finite dimensional and closed,

\[
\epsilon_J=\operatorname{dist}_{L^2(\Sigma)}(g,V)>0.
\]

Therefore for every t,

\[
\|U(\cdot,t)-p(\cdot,t)\|_{L^2(\Sigma)}\geq\epsilon_J.
\]

On the other hand, outgoing three-dimensional obstacle scattering gives u^s(x)=O(1/|x|) uniformly in direction. Sigma is bounded, so the left side is O(1/t) as t tends to infinity. Contradiction. This uses the original plane wave, with no added incidence and no arbitrary cavity loading. QED.

### Scope and first limitation

This rules out exact finite transverse support in a physical straight exit collar. It does not rule out an infinite expansion with small evanescent coefficients, and does not assert that an arbitrary channel core continues unobstructed. No physical field is evaluated through solid material. The proof only uses the interior PDE and the physical far-field asymptotic, so it also applies to the standard well-posed bounded Lipschitz configurations used in the following auxiliary test.

## 4. Hostile test of two flat termination depths

### Statement C2.2 — auxiliary geometry, complete physical exterior test

Let E be a fixed connected unbounded fluid region with artificial mouth Gamma=Sigma times {0}, containing Sigma times (0,infinity) and the complement of some large ball. For i=1,2, attach precisely the neck Omega_i=Sigma times (-L_i,0) to E across Gamma, where 0<L1<L2; all lateral neck walls and the entire end wall Sigma times {-L_i} are physical Dirichlet walls. Require the resulting configurations G_i=E union Gamma union Omega_i to be connected open exteriors of bounded Lipschitz sound-soft solids, with no other fluid chamber. Then their complete complex far fields for the original p cannot be equal. The mouth and shared collar belong to the common unbounded exterior component.

The termination edge makes the simplest geometry nonsmooth. Accordingly this is an **auxiliary geometric obstruction**, not a theorem covering all original smooth caps. The exterior field and data in the test are nevertheless complete physical scattering fields, not modal scattering coefficients.

### Proof, including all resonances

Suppose the data match. Rellich and unique continuation identify a common physical U in the shared collar. Expand it in the complete transverse Dirichlet basis. The coefficient u_j(t) satisfies

\[
u_j''+(k^2-\mu_j)u_j=0.
\]

The coefficient belonging to the longer cavity continues the common collar coefficient down to -L2 and vanishes there. The shorter physical solution makes the same coefficient vanish at -L1. Therefore the common scalar ODE has zeros at both distinct depths.

If mu_j>k², write alpha_j=sqrt(mu_j-k²). The determinant for the two homogeneous boundary equations is a nonzero multiple of sinh(alpha_j(L2-L1)); hence u_j is identically zero. If mu_j=k², the ODE is linear and two distinct zeros again force u_j=0. If mu_j<k², set beta_j=sqrt(k²-mu_j); a nonzero coefficient is possible only when beta_j(L2-L1) is an integer multiple of pi. There are only finitely many such propagating indices. Thus U has finite transverse support on the collar, contradicting C2.1.

This proof does not divide by sin(beta_j L_i), so it retains cap and neck resonances. It does not assume that real and imaginary fields are proportional or discard high channels. QED.

### What failed in the proposed realization

Matching a guided phase after a finite wall displacement only matches finitely many propagating channels. Exact full physical matching also requires the evanescent channels. In this separable geometry they are forced to vanish, which is incompatible with the actual incident plane wave. This is a **false finite-channel-to-physical bridge** with a complete proof of failure in its stated geometry. It is not evidence that every smooth-cap pair is impossible.

## 5. Exact tail and repair cost

Away from the finite set of cylinder Dirichlet resonances, the closed flat tube Dirichlet-to-Neumann map at its mouth has coefficients

\[
\lambda_j(L)=
\begin{cases}
\beta_j\cot(\beta_j L),&\mu_j<k^2,\\
1/L,&\mu_j=k^2,\\
\alpha_j\coth(\alpha_j L),&\mu_j>k^2.
\end{cases}
\]

Here the outward normal from the cavity at the mouth is +e. These formulas follow by solving each ODE with u_j(-L)=0 and u_j(0)=f_j, and differentiating at 0. For delta=L2-L1>0 and an evanescent index,

\[
\begin{aligned}
\Delta_j&=\lambda_j(L_1)-\lambda_j(L_2)\\
&=\frac{2\alpha_j e^{-2\alpha_j L_1}
(1-e^{-2\alpha_j\delta})}
{(1-e^{-2\alpha_j L_1})(1-e^{-2\alpha_j L_2})}>0.
\end{aligned}
\]

Thus Delta_j~2alpha_j exp(-2alpha_j L1) as j tends to infinity. The inverse on an individual normalized evanescent mode costs Delta_j^{-1}~exp(2alpha_j L1)/(2alpha_j). There is no bounded inverse on the evanescent L² space. The same conclusion holds between fixed Sobolev orders because polynomial weights cannot cancel the exponential.

For the explicit **auxiliary operator test** Sigma=(0,pi)², k²=3, L1=5, L2=5+pi, the sole propagating mode (1,1) has beta=1 and matches exactly by cot periodicity. Every other mode has positive mismatch. For mode (1,n), alpha=sqrt(n²-2). The actual Decimal script reports, for example,

| Mode | Positive mismatch (evaluation) | Reciprocal cost (evaluation) |
|---|---:|---:|
| (1,3) | 1.7109e-11 | 5.8448e10 |
| (1,5) | 1.4252e-20 | 7.0168e19 |
| (1,10) | 2.0123e-42 | 4.9696e41 |
| (1,20) | 9.1095e-86 | 1.0978e85 |

No physical aperture trace is prescribed in this arithmetic test. In particular, a chosen high eigenmode is an operator conditioning probe, not an actual incoming field or a counterpair. Numerical evaluations are not interval certificates and carry no CERTIFIED_NUMERIC verdict; positivity is established by the exact formula.

There is also a complete, non-truncated operator tail bound. If all modes with 1<=m,n<=N are retained, every omitted evanescent alpha is at least a_N=sqrt((N+1)²-2). Since alpha exp(-10alpha) decreases for alpha>=a_N,

\[
\| (\Lambda_{L_1}-\Lambda_{L_2})P_{\mathrm{omitted}}\|_{L^2\to L^2}
\leq\frac{2a_Ne^{-10a_N}}{(1-e^{-10a_N})^2}.
\]

The bound follows coefficientwise from the exact Delta formula, replacing 1-exp(-2alpha delta) by 1 and each denominator by 1-exp(-10a_N). It includes every omitted mode, not a sampled tail. It proves that arbitrarily small positive discrepancies are possible for unit-norm abstract loading; it does not make an actual physical pair into a controlled near root.

**Rejected repair inference.** Because these singular values tend to zero exponentially, a small norm perturbation caused by rounding a cap does not preserve injectivity by a bounded-inverse argument. Conversely, smallness does not establish a kernel either. The assertion “smooth the flat geometry and correct a small error by the implicit function theorem” is unsupported without a right inverse in specified spaces and nonlinear geometric bounds. Missing such a proof is not a counterexample to smooth-cap existence.

## 6. Complete smooth-cap equation with the original forcing retained

This section keeps the attempted physical realization honest; it is an exact formulation, **not an existence theorem**.

Let a fixed bounded smooth cap C have artificial mouth Sigma and physical Dirichlet wall everywhere else. Require its interface collar to join a straight neck smoothly. Its interior Dirichlet-to-Neumann map T acts on the appropriate H_{00}^{1/2}(Sigma) trace space, with values in its dual; the normal points from the cap into the neck. Assume k² is not a Dirichlet eigenvalue of C so T is a single-valued real self-adjoint operator. If it is an eigenvalue, use the full Cauchy relation instead; the operator formula below is explicitly not asserted at a pole.

Put a straight neck of length L between C and a fixed exterior mouth Gamma. Let A_L and B_L be diagonal in the transverse basis:

\[
A_L=\sqrt{A-k^2}\coth\!\bigl(L\sqrt{A-k^2}\bigr),\qquad
B_L=\sqrt{A-k^2}\operatorname{csch}\!\bigl(L\sqrt{A-k^2}\bigr),
\]

where A=-Delta_Sigma with Dirichlet boundary, and the expressions for propagating/threshold modes are defined by their real analytic continuations: A_j=beta cot(beta L), B_j=beta csc(beta L), and A_j=B_j=1/L at threshold. Exclude cylinder poles sin(beta L)=0 when using these formulas.

If f is the exterior mouth trace and h the cap-interface trace, the cylinder solution has outward fluxes

\[
q_{\rm mouth}=A_Lf-B_Lh,\qquad
q_{\rm interface}=A_Lh-B_Lf.
\]

These follow directly from the two-end scalar ODE solution and extend in the natural trace spaces. Transmission at the interface is (A_L+T)h=B_Lf. If the glued bounded cavity also has no Dirichlet pole, this yields the exact effective map

\[
\boxed{\Lambda_L=A_L-B_L(A_L+T)^{-1}B_L.}
\tag{6.1}
\]

As a sign and domain check, if the cap itself is an extra straight Dirichlet tube of length l, then T=A_l and (6.1) gives Lambda_L=A_{L+l}, directly by the coth addition identity (and its trigonometric continuation). In general T does not commute with the transverse operator A. Replacing it by a scalar reflection phase would remove the very smooth-cap mode coupling being tested.

Now let E be the fixed unbounded outside region cut off at Gamma, with all its other physical walls kept. Let U0 be the total field with the original incident plane wave p, outgoing scattered field, zero on all physical walls and zero on the artificial Gamma. Let q0=partial_nu_E U0 on Gamma. For boundary trace f on Gamma, let P_E f be the unique outgoing field with trace f on Gamma and zero on E's physical walls, and let N_E f=partial_nu_E P_E f. The total exterior field is exactly

\[
U_E=U_0+P_Ef.
\]

Normal flux matching with a physical smooth cavity gives

\[
(N_E+\Lambda_L)f=-q_0.\tag{6.2}
\]

This includes the coefficient-one plane wave through U0 and q0 and includes the entire outgoing response through P_E and N_E. It is not permissible to choose f freely. At the indicated non-pole configurations, exterior uniqueness makes the coupled physical solution unique.

For two finite admissible smooth cap/neck geometries with maps Lambda_1,Lambda_2, complete data equality is equivalent, within this fixed-mouth geometry class, to the simultaneous conditions

\[
(N_E+\Lambda_1)f=-q_0,\qquad
(\Lambda_1-\Lambda_2)f=0.\tag{6.3}
\]

Necessity follows by Rellich and unique continuation in the common E, then equality of both traces. For sufficiency, solve each interior cavity with the same f; (6.3) matches normal derivatives to the single U_E on Gamma. The glued fields solve the actual Helmholtz problem with zero value on every physical wall and the same prescribed p plus outgoing scattered field. Exterior uniqueness identifies them as the physical solutions, and their entire exterior fields, hence full complex far fields, agree. All glued bodies must separately satisfy the original geometry requirements; the interface equation does not certify those requirements.

**Corrected status of this attempted arrow:** in the fixed smooth body class where a changed cap and a common exposed outside patch belong to the same connected physical boundary component, distinct actual cap geometries satisfying (6.3) are already excluded by C033. The first packet incorrectly called this a genuinely open arrow; its original wording is preserved in RESULT_v1_before_C033_read.md. The exact dependency/application is in SMOOTH_CAP_FOLLOWTHROUGH.md. The genuinely unclosed extension must change the entire affected boundary component, hence also E, N_E and q0, or concern a separate complete component.

**Why the proposed smooth-cap repair fails in this class:** (6.1) has infinitely many coupled evanescent channels, and the flat-cap coefficients do not diagonalize their difference. Nevertheless the complete geometric gluing implication plus C033 excludes the simultaneous forced-trace equations for distinct attached caps. No commutation, spectral cutoff, smallness, or scalar reflection-phase replacement is needed for that exclusion. The operator formulation itself remains valid at its stated non-pole configurations.

## 7. Targeted primary-literature hostile comparison

Source read: Lucas Chesnel and Vincent Pagneux, *Simple examples of perfectly invisible and trapped modes in waveguides*, paper_id=`Chesnel-Pagneux-2017`; arXiv=`1709.08710`; theorem_id=`Theorem 2.1`. The local PDF/text are retained. Sections 1, 2.1–2.5 and the proof of Proposition 2.1 were read. No theorem from this paper is imported into a proof of original uniqueness or existence.

The source works in the two-dimensional Neumann domain Omega_L=(R times (0,1)) union ((-ell,ell) times [1,L)), with 0<k<pi, ell=pi/k, and L>1. Its incident piston mode is normalized by 1/sqrt(2k). In the limiting half-waveguide, let S_infinity be the two-channel scattering matrix defined in its equation (15). Under the explicit coupling assumption S12_infinity nonzero, Theorem 2.1 states that the complex transmission coefficient T(L) equals 1 for infinitely many L tending to infinity. Conservation then gives zero reflection. This is the exact theorem in its stated setting.

The proof uses a symmetry decomposition, an exactly fixed reflection phase in one sector, unitarity, and a Mobius-transform asymptotic reflection curve that winds around the unit circle; exponentially small remainder control preserves crossings. Its definition of invisibility retains an exponentially decaying scattered field in the unbounded leads. Thus it does not make the field identically equal to the incident field on an exterior open set.

All four differences matter for the original problem: Neumann rather than Dirichlet physical walls; an unbounded waveguide rather than a bounded obstacle in R³; guided piston incidence rather than the original whole-space p; and finitely many propagating-channel data rather than a complete free-space far field whose zero difference implies exact exterior equality by Rellich. The transferable idea is tunable resonant phase; the nontransferable step is dropping the evanescent near field. C2.2 is a direct hostile test of that transfer.

Native theorem searches were actually made for the original uniqueness setting, positive-supersolution envelope, complete waveguide response, and rotational-body applicability. They returned no directly applicable new terminal result. Raw retained searches are native_search_2.json and native_search_3.json; other query/result summaries are recorded in memory. Unproved broad claims surfaced by web search were not adopted.

## 8. Reproducibility, status, and terminal meaning

Run the already-installed interpreter, without adding packages:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_081/tasks/C2/channel_tail_test.py'
```

The script writes channel_tail_output.json. The original execution stdout is channel_tail_raw.log. It uses only Decimal and the standard library; the rounded decimal pi input and non-certified arithmetic status are explicitly recorded. The exact proofs of positivity, complete tail bounds, and the finite-support contradiction do not depend on those numbers. The installed interpreter lacked pypdf, numpy, scipy, sympy and mpmath; the existing pdftotext successfully extracted both public papers. No runtime was changed.

The substantive outcome is an exact failure of a direct resonant channel-wall construction, with a physical plane-wave obstruction and exponential repair cost retained. Follow-through additionally shows that the attached smooth-cap repair is already ruled out by the exact older C033 theorem, a direct reuse rather than new terminal progress. Neither the auxiliary theorem, operator equation nor arithmetic log solves the original problem. No fresh verifier request was made by C2.

The earlier recommendation to continue cap-only matching with more active channels is withdrawn: it stays in the C033-excluded class. The correct decision for this precise scheme is to retire fixed-body attached-cap repair. Any further selected construction must move the whole affected boundary component and recompute the actual exterior forcing, or construct a separate complete zero wall. No controlled candidate for either is supplied here; see the addendum for the exact remaining arrow.
