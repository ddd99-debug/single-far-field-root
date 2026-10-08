# R2 initial independent cold review — T033 / CB-7H-01

## Object, role and disposition

I independently reconstructed the complete declared object in `final_candidate002`: S1, S2, S3, F1, F2, and the actual-source supplement. All six `PROOF_*` files and all three copied `DEP_*` originals were read in full. The input SHA-256 values and byte sizes agree with both frozen manifests. Exact input hashes, complete line ranges and tool receipts are recorded in `READ_SCOPE.json`, `BYTE_CHECK_INITIAL.json`, `BYTE_CHECK_FINAL.json`, and `INITIAL_BINDING.json`.

**No unsupported mathematical line was found in the declared scoped chain.** This is a conclusion of this native reconstruction, not a service verdict, formal proof, publication decision, or vote. The argument establishes neither a general CB/SC theorem nor an exact distinct equal-data finite pair. No new reviewer-authored carrying proof or substitute argument is supplied: the calculations below reconstruct the arguments already present in the frozen packet.

The requested role is a new NONAUTHOR R2, with `gpt-6-astra`, effort `ultra`, and `fork_context=false`. Backend identity remains **UNKNOWN**; I did not inspect or probe model configuration or a spawn receipt. I created no descendants and read no other review context. Historical author labels and stage comments embedded in the required originals were visible and are recorded in `EXPOSURE.json`; none was used as a premise. The source-copy metadata was read, but its upstream paths were not opened. Thus the byte and semantic review binds the copied originals here, not an independently checked upstream repository.

| Clause | Disposition within the frozen hypotheses | First unsupported line |
|---|---|---|
| S1 | The written all-radius signed-moment argument closes. | NONE |
| S2 | The written compact-wall-source exclusion closes, including all azimuthal orders and common zeros. | NONE |
| S3 | The written qualitative finite-descent consequence closes. | NONE |
| F1 | The written solved-sheet and full finite-positive-ball realization chain closes. | NONE |
| F2 | The individual radiation constant and own-fluid local limits follow for the same diagonal realization. | NONE |
| Actual-source supplement | The actual new-wall normal identity, signed-charge limit and individual mass lower bound follow. | NONE |

## Common physical and analytic foundations reconstructed

The materials are bounded smooth one-sided sound-soft obstacles with connected **own** exteriors. Every physical problem uses the same real (k>0), unit direction (d), and coefficient-one plane (p(x)=e^{ikd\cdot x}). The normal nu points from material into fluid. Every own wall has total trace zero; only the scattered part is outgoing. The convention is

\[
\Phi(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},\qquad
(\Delta+k^2)\Phi=-\delta_y,\qquad
s(r\theta)=\frac{e^{ikr}}{4\pi r}F(\theta)+O(r^{-2}).
\]

Here and below the material-outward normal is denoted by (\nu). The full sphere outgoing operator has multipliers (k h_l'(kR)/h_l(kR)). Their denominators are nonzero by the Bessel Wronskian, and their imaginary parts are positive. Their difference from the exterior Laplace multipliers (-(l+1)/R) is compact on the trace scale. The coercive reference form, compact perturbation, and zero homogeneous kernel give the fixed full exterior Dirichlet inverse. The homogeneous kernel vanishes because imaginary flux annihilates every outer trace coefficient, followed by continuation in the connected exterior. For total fields the outer condition is

\[
(\partial_r-\Lambda_{\rm out})U=(\partial_r-\Lambda_{\rm out})p,
\]

not a homogeneous outgoing condition on (U). Interior eigenvalues of an old material are not excluded or divided out. This reconstructs the used argument in `DEP_C090_C091.md` L267–320 and `DEP_FULL_SPHERE_SPACES_AND_FORWARD.md` L165–180.

The compactly supported smooth graph pullbacks preserve the outer forcing and give a norm-small perturbation of that fixed inverse. The uniform local elliptic estimates justify smooth finite-parameter variation, normal traces, and differentiation of the incident-direction family. The graph-normal and surface-Jacobian factors in the copied C090 argument are retained. S3 needs ordinary differentiability, not a real control inverse or a frequency-uniform lower bound.

Green representation with the fluid's inner normal (-\nu), together with the interior identity for the known entire plane, gives

\[
s(x)=-\int_\Gamma\Phi(x,y)q(y)\,dS_y,
\qquad F(\theta)=-\int_\Gamma q(y)e^{-ik\theta\cdot y}\,dS_y.
\]

The layer is a mathematical object globally; its equality to the physical field is needed only in that field's own exterior. Hidden wall portions relative to the other obstacle remain in these integrals. No unknown physical field is evaluated in its opponent's solid.

The outgoing/outgoing **bilinear** Green identity gives, for an outgoing solution with wall datum (f),

\[
F_f(\theta)=\int_\Gamma f\,\partial_\nu U(\,·,;-\theta)\,dS.
\]

It also gives (F(\omega;\alpha)=F(-\alpha;-\omega)) and the Green far-field kernel (U(y;-\theta)). These formulas have no Hermitian conjugation. By contrast, the radiation identity is **sesquilinear**, linear in its first entry. For the complete outgoing positive layer (w), its jump is (partial_\nu w|_+-partial_\nu w|_-=-mu). Adding the interior and exterior Green identities leaves no old-wall term, since (w=0) on every old wall, and yields

\[
\operatorname{Im}\int w\overline\mu\,dS
=\frac{k}{16\pi^2}\|w_\infty\|_2^2.
\]

Thus (c_{\rm rad}=k/(16\pi^2)), with a positive sign. This is the used content of `DEP_COMPLETE_FLUX_RECIPROCITY.md` L88–116, L140–168, and the copied C090 reciprocal argument L333–343. The axial Hilbert-matrix estimate is not a transverse estimate and is not imported.

Finally, on each unit sphere the full spaces (X=H^{-1/2}), (Y=H^{1/2}) have squared harmonic weights ((2l+1)^{-1}), (2l+1). The Laplace layer has eigenvalues ((2l+1)^{-1}), so ([S_0v,v]=\|v\|_X^2). Separate first derivatives of a bounded kernel give (L^2\to H^1) and, by the adjoint, (H^{-1}\to L^2); interpolation gives (X\to Y). This verifies the full-mode kernel estimate used in realization. It does not replace the density by its constant mode.

## S1 — signed complete sphere moment

**Exact hypotheses and conclusion.** The receiver is the actual ball (B_R(0)), with any (R>0), the fixed unit plane, and material-outward normal derivative (q(t)), (t=d\cdot\nu). The claim is

\[
\int_{\partial B_R}(1/2-t^2)\operatorname{Im}(q(t)q(-t))\,dS<0.
\]

There is no excluded radius and no assumption that (q) has no zeros.

**Independent reconstruction.** Put (z=kR), (Q_l=-ik/(z^2h_l(z))), (T_l=|j_l/h_l|^2), (w_l=2l+1), and (Delta_l=(2l-1)(2l+3)). The full zero-wall radial solution gives (q=\sum w_li^lQ_lP_l). The Wronskian gives

\[
T_l'=-\frac{2j_ly_l}{z^2|h_l|^4},\qquad
\operatorname{Im}Q_l^2=-\frac{k^2}{z^2}T_l'.
\]

The finite Hankel polynomial is positive coefficient by coefficient; its last coefficient is ([(2l-1)!!]^2). Together with the regular Bessel series this pays absolute and locally uniform convergence, all differentiated sums, and all angular products. The proof is not a finite-mode computation.

The Legendre product calculation has diagonal coefficient (-w_l/(2\Delta_l)) and degree-difference-two coefficient (2(l+1)(l+2)/(2l+3)). The adjacent Wronskian converts the latter into a difference of the (T_l). For (b_l=(l+1)(l+2)/(2l+3)^2=1/4-1/[4(2l+3)^2]), the resulting difference weight is (2w_l/\Delta_l^2); the first two indices agree separately with the stated zero-endpoint convention. Consequently, with (W=\sum(w_l/\Delta_l)T_l) and (V=\sum(w_l/\Delta_l^2)T_l), the physical moment is exactly (2\pi(W'-8zV)). In particular the surface factor (R^2) and the (k^2/z^2) radial factor cancel as written.

I checked the full derivative majorant and the sign intervals in `PROOF_S_MOMENT.md` L191–317. For (0<z\le1), the entire higher-degree tail gives (W'<-103z/700). For the remaining intervals the proof uses the full bound (W'\le-\sin(2z)/3+(89/180)z) and only a **lower bound** for the positive sum (V), namely (T_0/9+3T_1/25). The intervals ([1,\pi/2]), ([\pi/2,2]), ([2,9/4]), ([9/4,3]), and ([3,\infty)) all give strict negativity. The last uses the smallest eigenvalue (1-1/\sqrt{1+z^2}) of the displayed two-by-two quadratic form. These are exhaustive analytic inequalities, not sampled values. The resulting nonreal-product identity is exactly what S2 later needs.

**First unsupported line: NONE.** Genuine error: none found. Missing proof: none found for the stated moment. Wording/scope: the separate total-cost interpretation mentioned at L352–355 is unnecessary here and receives no additional coverage from this review.

## S2 — exclusion for actual compact-wall residual sources

**Exact hypotheses and conclusion.** (D_1,D_2) are any two fixed bounded smooth one-sided materials with connected own exteriors and the same (k,d,p). Set (g=\overline{F_1-F_2}). The receiving ball is independently specified, with arbitrary positive radius. Let (a) be the complete zero-wall response's material-outward normal for incident (H_g(x)=\int g(\theta)e^{-ik\theta\cdot x}\,d\theta). Only the difference between that total response and (H_g) is outgoing. If (operatorname{Re}(qa)=0) on the whole sphere, then (g=0), hence (F_1=F_2). This is not asserted for arbitrary (L^2) densities.

**Independent reconstruction.** The own-wall representation bounds the entire spherical-degree vector of (g) by (C\sqrt{2l+1}K^l/(2l+1)!!), with (K=kL) for a ball enclosing both own walls and (C) depending on their actual finite source masses. The exact receiving multiplier is (a_{lm}=4\pi(-i)^lQ_lg_{lm}). Its second factorial gives an entire azimuthal coefficient (A_m(t)) of order at most (1/2) after extracting ((1-t^2)^{|m|/2}e^{im\varphi}). This is done for every fixed (m), with no common finite cutoff.

Taking the Fourier coefficients of the undivided real condition gives (qA_m+q^*A_{-m}^*=0). The stated real combinations of opposite azimuths therefore furnish a nonzero entire (b) of order at most (1/2), if (a\ne0), satisfying (qb+q^*b^*=0).

The singular Frobenius series of (y_l) gives (-y_l=(2l-1)!!z^{-l-1}(1+O_z(l^{-1}))). Its denominator bound is valid for every series index at sufficiently large (l), so it is not a truncated asymptotic guess. At imaginary (t=i\tau), the Rodrigues signs make the sufficiently high terms in (operatorname{Re}q^*(i\tau)) positive and exponentially large. This proves order exactly one for (q). In contrast, (e=q^*-q(-t)) has three factorials and order at most (1/3).

Reflecting and eliminating the two equations yields precisely

\[
q(bb_- -b^*b_-^*)=-e b^*b_-+e_-b^*b_-^*.
\]

If its bracket were nonzero, Jensen's formula bounds the mean negative logarithm of that bracket by its mean positive logarithm plus a constant, after removing origin zeros. The Poisson majorant then bounds the entire quotient (q) by order at most (1/2), a contradiction. This argument retains common zeros; it is not pointwise division at a zero of (q). The zero-bracket alternative, multiplied into the original and reflected equations, implies (qq_-=q^*q_-^*), which S1 excludes. Thus every azimuth vanishes, and the nonzero (Q_l) recover (g=0).

For a ball centered at (x_0), I checked the phase (q_c=e^{ikd\cdot x_0}q_0) and testing density (g_0(\theta)=e^{ikd\cdot x_0}e^{-ik\theta\cdot x_0}g(\theta)). This is also the conjugate residual of the commonly translated unit-plane problems: (F'_j(\theta)=e^{ik(\theta-d)\cdot x_0}F_j(\theta)). Common rotation transforms the directions and walls together. No physical incident coefficient is silently changed.

**First unsupported line: NONE.** Genuine error: none found. Missing proof: none found within the actual compact-source class. Wording/scope: the compact support supplies essential growth control; arbitrary (L^2) annihilator claims or a zero-residual uniqueness theorem would go beyond this proof.

## S3 — actual qualitative finite descent

**Exact hypotheses and conclusion.** An actual distinct CB pair has a ball as one member and (r=F_1-F_2\ne0). After relabeling that member as 1, a smooth real whole-wall normal deformation of arbitrarily small positive parameter decreases (\|r\|_2^2), preserves lawfulness and distinctness, and leaves the other obstacle unchanged.

**Independent reconstruction.** The complete shape datum is (-hq). Bilinear reciprocity therefore gives

\[
J'[h]=-2\int hG\,dS,\qquad
G=\operatorname{Re}\bigl(qN_{D_1}\overline r\bigr).
\]

S2 implies (G\not\equiv0). The smooth real choice (h=G) makes (J'[h]=-2\|G\|_2^2<0). The copied forward pullback argument gives (J(\varepsilon)=J(0)+\varepsilon J'[h]+o(\varepsilon)). A sufficiently small smooth radial graph is an ambient diffeomorphic deformation of the ball; a compact positive-clearance witness of the original symmetric difference, or the corresponding Hausdorff margin, preserves distinctness. Every sufficiently small positive parameter therefore gives the claimed actual step.

**First unsupported line: NONE.** Genuine error: none found. Missing proof: none for this one-step statement. Wording/scope: the parameter being positive does not require the real normal speed to have one sign. No uniform relative efficiency, affordable inverse, or continuation is proved. The moved receiver generally ceases to be a sphere, and (r=0) supplies no contradiction.

## F1 — solved transverse source and finite physical realization

**Exact hypotheses and conclusion.** Fix two actual smooth bounded backgrounds with connected own exteriors and the same original unit plane. For fixed positive real (sigma,A), let (R\to\infty), (L=A\sqrt R), and place sphere centers at (-Rd+z_i), where the square cells of side (h) are contained in (|z|<L), (z\perp d). Each radius is the positive real (b=\sigma h^2). There is a choice (h(R)\to0) for which all balls are separated and in both old exteriors and the exact full residual tends in (L^2(S^2)) to

\[
\alpha(F_1-F_2),\quad
\alpha=\frac{1+i\gamma e^{i\phi}}{1+i\gamma},\quad
\gamma=\frac{2\pi\sigma}{k},\quad\phi=\frac{kA^2}{2}.
\]

**Independent reconstruction of the analytic source.** The mathematical disk operator has free kernel (sigma e^{ik|z-z'|}/|z-z'|). Fourier transformation at (k+i\epsilon) gives (i/(2\kappa)) for the fundamental solution's transverse trace, with (operatorname{Re}\kappa,operatorname{Im}\kappa>0). Its real part is positive. On every finite disk the damped kernels converge in operator norm, so (operatorname{Re}\langle H_0a,a\rangle\ge0). The full old return is (O(L^2/R^2)=O(R^{-1})). Therefore (A_j^s=I+H_j) and its Hilbert adjoint have the stated lower bound, giving an actual inverse of norm at most 2 for large (R). No grazing-frequency multiplier is bounded away or discarded.

The exact original-plane source is (f_j=e^{-ikR}+O(R^{-1})). Writing (T=(1+i\gamma)^{-1}), the constant trial's residual is controlled by the exact disk boundary integral (J_L(u)). Its center exception is correctly retained: (J_L(0)) does not tend to zero. For every other interior point, splitting off the stationary endpoints and integrating by parts gives convergence to zero; bounded convergence gives (E_L=\|J_L\|_{L^2(|u|<1)}\to0). The inverse then gives

\[
\|a_j-e^{-ikR}T\|_2\le CL(E_L+R^{-1}).
\]

The actual source-difference equation gives both its right side and (a_1-a_2) size (O(L/R)). Applying the **complete Hermitian flux identity** to this solved difference gives (\|Q_1^s(a_1-a_2)\|_2=O(L/R)), without requiring a uniform operator bound on arbitrary disk densities.

For the other output term, the auxiliary far-field family at direction (-d) is (F_1(\theta;d)-F_2(\theta;d)) by bilinear reciprocity. Its full angular derivatives and radial remainder give the separate error (O(L^3/R^2+L^2/R^2)). The retained phase is (e^{ik(\sqrt{R^2+|z|^2}-R)}\to e^{ik|\zeta|^2/2}). The actual solved scalar thus tends to

\[
t_\infty=\sigma T\int_{|\zeta|<A}e^{ik|\zeta|^2/2}\,d\zeta
=\frac{i\gamma}{1+i\gamma}(1-e^{i\phi}).
\]

Hence (1-t_\infty=\alpha), with the stated absolute, full-angle errors. In particular (sigma=k/(2\pi), A^2=\pi/k) makes (alpha=0). This uses solved sources, not prescribed complex charges.

**Independent reconstruction of the physical realization.** At fixed (R), use the plus sphere parametrization (y_i=x_i+b\xi), physical density (	au_i/b), and (v_i=\sqrt b\tau_i). The exact free cross block is (b\Phi(y_i-y_l)). Its constant-mode matrix is compared to the cell compression (4\pi\sigma h^{-2}\int_{C_i}\int_{C_l}\Phi), including self-cell entries. This compression inherits planar accretivity. All nonconstant sphere modes still carry the positive (S_0) energy.

The full (X\to Y) block error tends to zero with the stated bound (C[kb+\sigma hV_h+\sigma bV_h]). The annular sums of (k/s+1/s^2), the separate sphere derivatives, and the directly rescaled neighboring/self-cell singular integrals give this bound. The old reflected blocks cost (C_DNb/R^2). First large (R), then small positive (h), give a lower bound (1/2) for the complete sphere system. Every old wall is zero by (G_j); every new wall is zero by the solved boundary equation. Exterior uniqueness identifies the resulting field with the actual original-plane solution.

Cell projections converge strongly on the fixed disk. The coercive Galerkin solutions converge in (L^2). Their constant sphere-space trials have norm squared (4\pi\sigma\|a_j^h\|_2^2), but the actual solutions are full densities. The trial residual (ho_j(R,h)\to0) gives full density error at most (2\rho_j). The exact flux identity bounds its full far-field error by (sqrt{2/c_{\rm rad}}\rho_j). Smooth fixed-(R) auxiliary kernels pay the remaining cell/sphere output error. Thus **individual** physical outputs converge to the sheet outputs before the diagonal limit is taken. Selecting (h(R)\le R^{-1}) and the realization error at most (R^{-1}) proves F1. No uniform-in-(R) homogenization rate is needed or claimed.

**First unsupported line: NONE.** Genuine error: none found. Missing proof: none for the stated disconnected realization. Wording/scope: this is an analytic existence selection of (h(R)), not a computed geometry certificate or an exact finite root. The sheet is an intermediate mathematical source, not a zero-thickness sound-soft material. The earlier unpaid arrow in the copied setup is resolved by the later main proof, rather than inherited as an assumption.

## F2 — individual radiation and own-fluid local limits

**Exact hypotheses and conclusions.** Use the same backgrounds, parameters and a simultaneous diagonal realization of F1. Put (mathrm{area}_R=\pi A^2R). Then

\[
\frac{\|F_{j,R}\|_2^2}{\mathrm{area}_R}\longrightarrow
C_\sigma=\frac{4\pi\sigma\gamma}{c_{\rm rad}(1+\gamma^2)}>0.
\]

On every fixed compact subset of each **true old exterior**, the actual total field tends to (alpha U_j) in every fixed finite smooth norm. Its own-side old normal traces have the analogous limit on fixed wall collars. For the (alpha=0) parameters, (|F_{j,R}|_2^2\sim16\pi^4R/k).

**Independent reconstruction.** Since the pairing is linear in the first entry, (\langle f_j,a_j\rangle/\mathrm{area}_R\to\overline T), with imaginary part (gamma/(1+\gamma^2)). The sheet flux identity has the extra source factor (4\pi\sigma), so it gives exactly (C_\sigma). The fixed old far field has only an (O(\sqrt{\mathrm{area}_R})) cross term; dividing by area removes it. The selected individual realization error transfers the limit. At (gamma=1), (C_\sigma=16\pi^2) and (mathrm{area}_R=\pi^2R/k), so the product is (16\pi^4R/k). I recomputed this from the displayed factors; the historical erratum is not a premise.

For local fields, expanding the **source** variable gives (G_j(x,x_z)=e^{ikr_z}U_j(x;-\omega_z)/(4\pi r_z)+O_{C^m(K)}(R^{-2})). It follows from the explicit fundamental solution, its complete old-wall load, and the same own-exterior solution map. Differentiating the incident-direction family gives the separate (O(|z|/R)) error. Integration against the solved source has error (O(L^3/R^2+L^2/R^2)), and the already computed scalar tends to (1-\alpha). Boundary regularity gives the same result on the own side of the unchanged old wall.

At fixed (R), full density and quadrature errors tend to zero when evaluated on a separated compact set or old wall collar. A countable exhaustion for both own exteriors and increasing derivative orders permits one diagonal (h(R)) to pay those errors together with the full far-field error. This makes the simultaneous assertion legitimate. It is not uniform on growing sets or across added material. At (alpha=0), local vanishing and diverging individual radiation are compatible because the domains and their remote sources change with (R); each finite problem still has coefficient-one incidence.

**First unsupported line: NONE.** Genuine error: none found in the frozen corrected coefficient. Missing proof: none for the diagonal local limits. Wording/scope: these costs belong to this family, not a universal obstruction to all possible constructions.

## Actual-source supplement — full layer jump to the physical normal

**Exact hypotheses and conclusions.** Use the same finite balls and further shrink the same diagonal (h(R)) as necessary. Let (q_{j,R}) be the actual material-outward total normal on each new sphere. Then

\[
\frac{e^{ikR}}{\mathrm{area}_R}\sum_i\int_{\partial B_i}q_{j,R}\,dS
\longrightarrow\frac{4\pi\sigma}{1+i\gamma},\qquad
\liminf\frac{\sum_i\int_{\partial B_i}|q_{j,R}|\,dS}{\mathrm{area}_R}
\ge\frac{4\pi\sigma}{\sqrt{1+\gamma^2}}.
\]

**Independent reconstruction.** The mathematical expression (U_{\rm old}-\sum b\int G\tau) is defined inside each future ball because those balls lie in the true old fluid. It has zero trace there and solves Helmholtz in its interior. The already imposed small-radius condition implies (kb<\pi); the first ball Dirichlet eigenvalue is (pi^2/b^2>k^2). Its auxiliary interior value is therefore zero. This is not extension of an unknown physical field through its material.

The positive layer has derivative jump (-\tau/b); the subtracted layer in the total field has jump (+\tau/b). With zero interior derivative the actual exterior material normal is consequently (q_{\rm new}=\tau/b). The surface factor (b^2) gives exactly (\sum\int q=\sum\sqrt b\int v_i). Duality against the constant harmonics in the **full** (X) product space has norm (sqrt{4\pi Nb}), so the complete density error gives (2\sqrt{4\pi Nb}\rho(R,h)), as written. Galerkin convergence supplies the remaining signed-charge error at fixed (R). It can be paid with all previous errors by the same diagonal selection.

The solved profile (e^{-ikR}T+o_{L^2}(\sqrt{\mathrm{area}_R})) now yields the first limit. The second is the triangle inequality for the actual smooth normal traces. No (H^{-1/2}\to L^1) estimate is inferred. The special mass coefficient is (sqrt2\pi^2R) for each individual problem. The two new-wall source distributions can cancel in their difference; this is not a bound for a minimal paired-residual representation.

**First unsupported line: NONE.** Genuine error: none found. Missing proof: none for the signed limit or stated liminf. Wording/scope: the conclusion concerns individual actual source mass, not all possible representations and not a CB/SC endpoint exclusion.

## Four distinct assessment axes and inspected-prior boundary

| Clause | Correctness of the scoped argument | Targeted increment over the actually inspected prior | Actual physical state/range increment | Original CB/SC contribution |
|---|---|---|---|---|
| S1 | Complete all-radius proof with all tails. | The included C090/C091 radial facts do not contain this fixed signed moment. This is a precise difference, not a worldwide priority claim. | An exact identity/sign restriction for every actual receiving sphere. | Supplies a sphere-only obstruction needed by S2; no arbitrary-material endpoint. |
| S2 | Complete actual-source annihilator exclusion. | C091 treats selected actual near-diagonal residuals and nonstationarity; it does not give this compact-source/all-radius receiver exclusion. | Restricts residual-generated adjoints at a sphere, not arbitrary physical incident controls. | Excludes positive-residual stationarity at a ball member; says nothing contradictory at zero residual. |
| S3 | Correct qualitative finite-step corollary. | The differentiation argument is ordinary; the broader ball-member scope comes from S2. C091 already gives selected actual nonstationary pairs. | A genuine lawful real deformation with strictly smaller residual, but no useful uniform rate. | No preserved spherical class, protected correction range, or continuing match follows. |
| F1 | Full solved-source and finite-positive-ball proof. | The included axial originals provide full inverses/flux and a return relation while leaving useful actual scalar attenuation open. This packet solves the different transverse disk source and realizes its multiplier. | Exact finite original-plane multicomponent obstacles with full residual converging to the stated multiplier. | No connected-material result, exact finite equal-data pair, controlled near-root, or new protected CB matching region. |
| F2 | Correct normalized radiation and local-limit consequences. | The old flux identity is reused; this family's positive asymptotic constant and local field multiplier follow from its solved source. | Individual radiation diverges while old local fields may vanish. | Explains this mechanism's cost and noncompact limit, not a universal impossibility theorem. |
| Supplement | Correct identification of actual normals and individual source cost. | The complete old jump is reused; the same realization now has an explicit actual signed-charge limit. | A lower source-mass cost for each physical finite-ball family, not free charges. | No lower bound on paired-source differences and no endpoint exclusion. |

For the C091 comparison I reconstructed its exact azimuthal response, positive (alpha_n), factorial adjoint bound, and amplitude choice that controls the full nonlinear remainder. Both obstacles converge to the same sphere. Thus it supplies an inspected warning against a uniform relative gradient bound while preserving safe geometry, but it does not address a protected non-diagonal region. C090 supplies the forward variation bounds; it supplies no control inverse. The copied axial results are not silently reused for transverse coercivity or transverse radiation estimates.

`CLAIM_DIFFERENCE.md` was treated as a comparison proposal. This review has not inspected phase037 or the full historical/public literature corpus, so it does not establish novelty of shielding or zero-infimum results. The public papers named in the copied C090 provenance were not opened or used as theorem premises: the needed forward arguments are reproduced locally. Worldwide priority remains unassessed.

## Geometry, limitations, and exactly one first open arrow

Every finite added ball has a disjoint collar in the common old fluid. Paths in each connected own exterior can detour through these collars, so removing the finite balls preserves connectedness of that exterior. It does **not** connect the material. All old walls and all new sphere walls are retained in the exact solve. The identical new walls are exposed in both problems.

With (h(R)\le R^{-1}), (b=\sigma h^2\to0), the number of new components diverges, and (\sum b_i\sim\sigma\pi A^2R). The centers have axial coordinate (-R), so support escapes; retaining a nonempty fixed old background gives the stated linear diameter lower bound. A new sphere center has multiple closest boundary points at distance (b), hence the whole boundary reach is at most (b). Small total added area or volume does not repair either failure. Attaching material would introduce new walls and change the actual field, so it is not covered by these estimates.

**First open arrow beyond this declared object:** obtain a nonvanishing complete residual correction in the original connected-material class while controlling the new-wall response, cumulative support/reach, and a positive distinctness margin. The present escaping disconnected realization and the one-step sphere argument do not supply that arrow. Its absence is a terminal-scope limitation, not a false line inside S1–S3/F1–F2 or the supplement.

## Reproduction, evidence state and closeout

Reproduce the read audit by the numbered ranges in `READ_SCOPE.json`; recompute the input hashes with the saved `verify_packet.ps1`, directing any rerun to a **new** output filename. Reconstruct S1 through its Hankel polynomial, contiguous identity and interval inequalities; S2 through the compact-source factorial bounds and entire quotient argument; S3 through the complete bilinear shape formula; F1 through accretivity, the disk residual, flux, full sphere-space realization and ordered limits; and F2/supplement through the same source, Hermitian flux, own-fluid Green expansion and layer jump. No floating computation, numerical scattering, scan, optimization, rational test program, or Lean run was performed. The hash-check program and its actual outputs are saved; the initial optional-directory lookup failure is separately recorded in `TOOL_FAILURES_001.json` and has no mathematical significance.

All input bytes are unchanged. No peer report was consulted before freezing this initial report. No input, source, canonical file, or other role's output was edited. No Goal, Git, GitHub, account, configuration, database, model-probe, denied memory/search/fresh, or verification-service call was made. There are no descendants and no pending owned asynchronous requests. No later stage or background action is promised.

Service state remains **NOT_SUBMITTED** under the declared boundary; formalization remains **NOT_FORMALIZED**. This completed native review is neither fresh-service nor formal acceptance. Any subsequent edit to a mathematical input requires a new byte binding and appropriate review; it cannot inherit this report automatically.

**Terminal verdict: CHECKPOINT.** The requested full-chain initial review is complete; original CB/SC and external acceptance remain separate unresolved matters.

## Append-only typesetting clarification before the initial freeze

The first common-foundations paragraph (line 22 of the original report prefix) contains an accidental U+0005 character immediately before the letters `nu`. Read that symbol as the material-outward unit normal **nu**, explicitly defined again immediately below. The original prefix is preserved to respect the append-only requirement. Several inline TeX expressions appear inside ordinary parentheses, with a few TeX command backslashes missing: `operatorname{Re}` means real part, `partial` means the indicated partial derivative, and named Greek symbols retain their stated meanings. The layer jump is **exterior normal derivative minus interior normal derivative equals minus the positive-layer density mu**; the subtracted layer in the actual total field has the opposite jump. In the reciprocal formula, `U(., -theta)` denotes the testing total field with incident direction minus theta; the dummy-point punctuation does not add an argument. These are typesetting clarifications only. No mathematical conclusion, input byte, hypothesis, scope, or assessment has changed. The saved output-format record binds the preserved original prefix and this appended clarification.