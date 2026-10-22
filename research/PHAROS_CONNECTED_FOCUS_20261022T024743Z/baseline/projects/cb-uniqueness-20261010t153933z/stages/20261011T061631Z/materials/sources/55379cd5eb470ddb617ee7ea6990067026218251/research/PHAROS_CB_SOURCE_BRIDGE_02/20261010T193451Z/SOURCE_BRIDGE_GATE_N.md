# N source-bridge gate: NO_MATURE_BRIDGE

Author: max. Execution backend: PHAROS. Prepared 2026-10-10 20:01:18 UTC. This is the single authorized bounded author round for stage 20261010T193451Z. No fact_submit was authorized or performed. The derivation is an unverified method note, not an accepted result. General N/X/CB/SC remain UNRESOLVED.

## 1. Quantified candidate and geometric scope

The selected sufficient endpoint is **(N4b), normalized harmonic-block decay**, not H^-1 membership. Fix arbitrary k>0 and d in S^2 first. The unique physical incidence is p(x)=exp(ik d.x), with coefficient one. For every original legal strictly nested CB pair, with closure(D_-) compactly contained in D_+, write Gamma_±=boundary(D_±), put Omega=D_+ minus closure(D_-), and E_C={v in H_0^1(Omega;C):(Delta+k^2)v=0}. Both materials, both complete C-infinity one-sided embedded boundaries, and their own exteriors retain the fixed problem's connectivity. No added symmetry, analytic boundary, star shape, nonresonance, or simple spectrum is assumed.

For v in the **complete** E_C, define D=-i grad/k and

 L_v(f)=(1/(2i)) integral_Sigma [conjugate(v) partial_n(f(D)v)-f(D)v partial_n conjugate(v)],

where Sigma is a closed inward parallel surface homologous to the complete outer wall and its normal points outward. Let I_d be the sphere polynomials R with R(d)=0. The candidate K_CPP,b says:

 If L_v(conjugate(R)R)>=0 for every R in I_d, then
 sum_{m=-l}^l |L_v(Y_lm)|^2/(2l+1) ->0.

The Y_lm are orthonormal for ordinary sphere area. Same-field/source matching is **not** a premise of the candidate. No equivalence between (N4a) and (N4b) is asserted. Neither endpoint is proved or refuted here.

## 2. Where the second wall, unit source, and outgoing condition enter

Write nu_± for normals from each material toward its fluid and q_±=partial_nu± v from the shell. The shell outward normal is nu_+ on Gamma_+ and -nu_- on Gamma_-. Put a=S_Gamma+q_+, b=S_Gamma-q_-, using Phi_k(z)=exp(ik|z|)/(4pi|z|).

The two complete zero traces, including the SECOND wall, remove both Dirichlet double-layer terms and give the exact distributional representation

 v_extended_by_zero=a-b,
 a=b in all D_- and in all G_+.

This proves equality Q_+=Q_- of the full outgoing layer far fields. It uses no interior inverse. The complete second wall also gives the second expression in (4.2) of the detailed note. These are the known Green/source consequences, not a new angular estimate.

For each original obstacle let U_±=p+s_± be its zero-Dirichlet total field, with outgoing s_±(r theta)=exp(ikr)F_±(theta)/(4pi r)+O(r^-2). Under hypothetical matching F_+=F_-=F only, the physical outer source satisfies a=p throughout D_+. The **coefficient-one** source enters through Dp=dp and |p|=1. Outgoing behavior supplies the positive self-flux k||F||_2^2/(16pi^2), far-field uniqueness, and the impossibility of zero scattering for p. Finite-order transfer gives precisely

 L_v(f)=k/(16pi^2) integral f|F|^2-Mf(d),
 M=k||F||_2^2/(16pi^2)>0.

Consequently actual matching implies the candidate's conditional positivity and gives normalized blocks tending to M^2/(4pi), contradicting the desired endpoint if that endpoint could be proved. No extra incidence is used.

## 3. Completed derivation and exact imports

The complete written reconstruction is [N_FINITE_FLUX_AND_CROSS_WALL.md](results/max/N_FINITE_FLUX_AND_CROSS_WALL.md), Sections 1-10. It reconstructs finite-order Hermitian transfer, independence of the sphere-polynomial representative, L_v(1)=0 via the complete outer wall, all FF4 constants/signs, the harmonic tail, every self/cross wall term, and their reduction to

 L_v(f)=k/(16pi^2) integral f|Q|^2-C_v(f),                 (G1)
 X_v(f)=integral_Gamma- integral_Gamma+ conjugate(q_-(x))q_+(y)
                      f(D_x)Phi_k(x-y)dS_y dS_x,
 C_v(f)=[X_v(f)-conjugate(X_v(conjugate(f)))]/(2i).        (G2)

The outer self-potential has zero flux through Sigma because it solves Helmholtz throughout Sigma's interior; the inner self-potential contributes the smooth outgoing density. Weak Green identities evaluate both mixed terms exactly. The atom, if present, is entirely in C_v after this reduction. In the matching case C_v(f)=Mf(d).

The diagonal self terms were not treated as ordinary smooth kernels or dropped. The note retains their one-sided traces; the first normal jump is exterior-minus-interior partial_nu S q=-q. The first-order check is L_v(omega_j)=(1/(2k))integral_Gamma± nu_{±,j}|q_±|^2 with equal values on the two walls. Higher self derivatives retain their distributional/contact terms.

Actual fact_get(with_proof=true) readbacks of **4438cebb4584682f** and **2abf707933a28273** are saved in results/max/fact_readbacks/. Their complete proofs/source addenda were read. Their statements are used only within their actual scopes described in Section 5. No lemma buried only in an old proof is treated as a supplied statement-level predecessor.

Precise primary imports checked: Chandler-Wilde--Graham--Langdon--Spence, Acta Numerica 21 (2012), DOI 10.1017/S0962492912000037, Lemmas 2.5-2.8, Theorems 2.14-2.15 and 2.19-2.21, and (2.41), with full layer definitions and material-outward normals; Hunter, Notes on PDE, Chapter 4, Theorems 4.30-4.31 (a priori smooth-boundary Dirichlet regularity, no resonant inverse); NIST DLMF 10.47.10, 10.51.3, and 10.49.17-18 (exact spherical Hankel identities). The detailed note gives complete specializations, links, reading limits, and hypothesis checks. No generic literature sweep or numerical computation was performed.

## 4. First OPEN arrow and the failed estimate mechanism

After the smooth density in (G1) is separated, the precise first OPEN estimate is

 sum_m |C_v(Y_lm)|^2/(2l+1) ->0                          (OPEN)

for the actual compatible q_± of the same v in E_C, under CPP. Merely calling (OPEN) source separation would not prove it.

The direct kernel test makes the issue concrete. For the solid harmonic representative of Y_lm,

 Y_lm(D_z)Phi_k(z)=[ik i^l/(4pi)]h_l^(1)(k|z|)Y_lm(z/|z|).

Its normalized pointwise block square is k^2|h_l^(1)(k|z|)|^2/(64pi^3). The exact positive finite sum for |h_l^(1)(t)|^2 contains the term [(2l)!/(2^l l!)]^2 t^(-2l-2). Thus absolute kernel estimates grow at fixed separated points; the spatial gap does not provide angular decay. This does not rule out cancellation after integration.

A second direct attempt used all coupled trace/source identities. It recovered a=b in the two complementary regions, Q_+=Q_-, and equality of wall fluxes, but left C_v untouched. No new cancellation of its high-degree part was found. Therefore these formulas **do not yet provide an estimate mechanism justifying GO**. The next smallest mathematical obligation is an integrated cancellation for these compatible eigentraces, uniform in l, which is unavailable for unconstrained smooth separated densities. No such theorem or new controlling identity has been identified in this gate.

## 5. Distinction from old limitations and the logical test

Fact 4438cebb4584682f classifies abstract CPP functionals as drift, diffusion, and compensated positive measure. Even C0 continuity forces a negative atom for a nonzero functional. Here the actual wall kernel was exposed, but its possible atom has not been eliminated. The old representation is not being relabeled as endpoint regularity.

Fact 2abf707933a28273 retains the nonzero adjoint coordinate eta_d=T*delta_d=W*p under matching, with Q_c eta_d=0 and (T eta_d)(d)=||eta_d||_J^2>0. Its strict-coercivity exceptional spaces obstruct approximation of p. This note makes no such projection and never identifies eta_d with q_±. It supplies no new bound on eta_d and therefore does not bypass that limitation.

The supplied cylindrical local Bessel model concerns X local phase rank. No phase-rank claim is made here, and no physical counterpair is constructed. Spherical Hankel functions above only evaluate the differentiated free-space kernel; they are not chosen shell modes or a new obstacle family.

A minimal auxiliary test in Section 9 of the detailed note refutes the **weakened smoothness shortcut**, not K_CPP,b: on the same fixed original walls take the physical single-obstacle q_+ for unit p, so S_+q_+=p in D_+, and for this test alone set q_hat_-=-ip on Gamma_-. Then C_hat(f)=|Gamma_-|f(d), whose normalized blocks equal |Gamma_-|^2/(4pi). These smooth densities are deliberately NOT asserted to be the traces of one shell eigenfield; neither simultaneous zero walls nor CPP is asserted for them. This exact missing compatibility is what any future two-wall proof must use. No radius, donor, mode, shape, or target-counterexample search is opened.

## 6. Kernels, full sources, and fluid accounting

The entire complex shell eigenspace remains, with all multiplicities. Every integral is over a complete original wall. No real-frequency single-layer, material Dirichlet, or shell inverse is taken; no nullspace is projected away. Material equalities follow from the distribution identity, not false uniqueness at resonance.

In strict nesting the common exterior is G_+ itself and is connected. Thus this N calculation has no omitted bounded common-exterior component. All fluid between the walls is retained as Omega; the proof does not discard a component or use a PDE inside material. It makes no assertion about equality of X fields in hidden fluid, and supplies no N/X exhaustiveness theorem. The source is the fixed complete unit plane; all derivative tests concern the given field and do not add physical measurements.

## 7. Decision and release

**NO_MATURE_BRIDGE.** The completed derivation locates the obstruction and rejects a concrete smooth-kernel shortcut, but it does not establish a new cancellation caused by the second complete zero wall. It would be inaccurate to label the existing Green/source identities or the explicit OPEN kernel estimate as a mature general bridge.

Proved/verified this round: no new graph fact. Completed written derivations: finite-order flux and FF4 interfaces, four-term wall accounting, the cross-functional formula, and the narrow logical test, all still UNVERIFIED as new method notes. Unproved: K_CPP,b, its H^-1 alternative, the integrated two-wall cancellation, and general N/X/CB/SC. Logical-test failure: smooth separated kernels/densities alone do not give angular decay. Next smallest step, only upon a future concrete authorized proposal: supply and verify an actual compatibility-based cancellation for C_v; do not rerun automatic smoothness, finite-dimension, or projection arguments.

Paths: this actual gate file; results/max/INTERFACE_SELECTION.md; results/max/N_FINITE_FLUX_AND_CROSS_WALL.md; results/max/fact_readbacks/{4438cebb4584682f,2abf707933a28273}.json. Completed native report: [worker_report/max/20261010T200309Z.md](../../worker_report/max/20261010T200309Z.md).

**No submission was requested or performed. No verifier request from this worker is in flight. No submission turn is held; it is explicitly released to main. This author round ends here without a helper or automatic next round.**
