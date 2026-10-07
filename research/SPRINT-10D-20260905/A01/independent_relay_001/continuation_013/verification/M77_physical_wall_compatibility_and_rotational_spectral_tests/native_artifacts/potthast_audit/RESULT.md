# Potthast derivative specialization: independent source audit

Run: 20260909T080955Z_2ee7ec0415d4.
RH_MODE=AUDIT_RH. Visibility: current user packet, required local verification skills and public primary literature.
Requested model: gpt-6-astra / ultra. Effective backend: UNVERIFIED.
This is a bounded supporting audit for the root verifier, not the complete eight-item verdict.

## Theorem, hypotheses and scope

For a smooth bounded obstacle D with connected exterior, possibly disconnected, fixed real k>0 and fixed p(x)=exp(ik x.d), the outgoing scattered field restricted to a fixed compact exterior observation set is Fréchet differentiable under sufficiently small real C2 boundary deformations. Its derivative w in a vector direction V solves the outgoing homogeneous Helmholtz equation and has exterior boundary trace -V.grad(U)=-(V.nu_D)partial_nu_D U. Consequently the derivative of evaluation on a separately moving zero surface Sigma, normal speed s, is w|Sigma+s partial_nu_Sigma U.

The current packet uses smooth surfaces, fixed analytic incidence and separated compact observation. No claim about arbitrary C1 incident functions varying in an operator-norm unit ball is required. The derivative result does not supply an inverse or nonlinear wall realization.

Scoped terminal verdict: PROVED.

No unproved arrow remains in this bounded applicability check. The original physical full-wall existence arrow remains outside it.

## Primary source and reading record

The exact cited primary paper was found after the required native theorem search produced five unrelated or differently scoped hits. These were two-dimensional layered phaseless data (2001.10279, Thm 3.1), rough-surface Neumann data (1901.08703, Thm 13), impedance variation (2104.13489, Lemma 3.2), elasticity (1103.1229, Thm 4.4), and multifrequency phaseless data (1610.05879, Thm 2.7). None substitutes for the cited theorem. Raw query and complete result are in native_arxiv_query.json.

Primary PDF: https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf
Original requested hostname: https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf
Bibliographic identification: Roland Potthast, Inverse Problems 10 (1994), 431-447, DOI 10.1088/0266-5611/10/2/016.

The entire extracted paper was read, including the references. The PDF formulas damaged by extraction were read in locally rendered pages 3-17 (article pages 432-446). This includes all notation in Section 2; the elementary operator lemmas in Section 3; Theorem 4, all four steps of its kernel lemma and Corollary 1; Theorem 5 and its kernel lemma; Theorem 6, Corollary 2; and the entire Section 5 Theorem 7 proof through Lemma 3 and its proof. Article pages 431 and 447 were read from extraction. Rendered pages are retained.

The PDF explicitly permits Im k>=0; the extraction's apparent strict inequality was an OCR error. Its normal points out of D. Its R^s denotes scattered field, its h is a vector deformation, and its total u is ui+us. The combined field uses double layer minus i eta times single layer, eta real nonzero. Theorem 7 gives the negative directional derivative of total u as boundary trace. The source treats a bounded C2 domain; the finite-component extension required here is checked below.

## Independent derivation of the necessary operator facts

Write Phi_k(z)=exp(ik|z|)/(4 pi |z|), and let S_0 and K_0 be the unscaled single-layer and double-layer boundary operators. For an embedding F_r=Id+r, their pulled-back kernels include the surface Jacobian J_r, the normal nu_r, and F_r(x)-F_r(y). Uniformly for small C2 r, distances are comparable to |x-y|. The difference V(x)-V(y) is O(||V||_C1 |x-y|). In local surface coordinates the exact tangency identity gives

nu_r(y).(F_r(x)-F_r(y))=O(|x-y|^2).

Differentiating that identity once or twice in the C2 shape parameter retains the quadratic vanishing: subtract the first surface Taylor polynomial, whose normal pairing is exactly zero for every shape parameter, then differentiate its C2 remainder. The surface Jacobian and normal depend smoothly on the first derivatives of F_r. Thus each kernel and each of its first two shape derivatives is bounded by C/|x-y| with the appropriate products of direction norms. This is integrable on a two-dimensional compact smooth surface, uniformly in the observation point. Taylor's formula with an integral remainder proves differentiability of S_0 and K_0 in operator norm on C(Gamma). The same argument with fixed separated observation points has bounded kernels and allows any fixed number of spatial derivatives.

Let B=I/2+K_0-i eta S_0. Its principal part I/2 and compact remainder give Fredholm index zero. To check injectivity at any real k>0, let phi be a null density and set v=DL phi-i eta SL phi. Its exterior Dirichlet trace is zero, so connected-exterior outgoing uniqueness gives v^+=0. The layer jumps, with outward-from-D normal, give v^-=-phi and partial_nu v^-=-i eta phi=i eta v^-. On each interior component D_j, Green's identity has real volume side:

integral_Dj (|grad v|^2-k^2|v|^2)=integral_boundaryDj conj(v)partial_nu v.

The imaginary part is eta integral_boundaryDj |v|^2=0. Hence the interior trace and its normal derivative vanish. Zero-extension unique continuation gives v^-=0, so phi=0. This works for every real eta nonzero and does not exclude an interior Dirichlet eigenvalue.

Continuous invertibility near the reference follows from the Neumann-series argument applied to B_r-B_0. The algebraic identity d(B^-1)[V]=-B^-1 dB[V]B^-1 then gives differentiable densities. For the fixed analytic p,

p(x+V(x))=p(x)+grad p(x).V(x)+O(||V||_C0^2)

uniformly in a compact tubular neighborhood. Thus the pulled-back incidence is differentiable without any uniform C1-input assertion. Composing the differentiated density with the remote potential proves remote differentiability and gives an outgoing Helmholtz derivative.

At a smooth boundary the same density/potential argument has an exterior derivative trace. The source proves this by approaching along a normal strip, differentiating the composed evaluation, and identifying the boundary-potential derivative. Its local double-layer argument subtracts phi(x) from phi(y). The resulting uniform near-diagonal integral is bounded by the modulus of continuity of phi; the complement is uniformly smooth. The first shape derivative of the normal numerator has the same quadratic vanishing as above. These two estimates give the claimed limiting trace; the residual normal-strip evaluation term has a factor equal to the strip width and tends to zero for the smooth data here.

The nonzero-k extension of that endpoint argument follows explicitly from

Phi_k(z)-Phi_0(z)=ik/(4 pi)-k^2|z|/(8 pi)+O(|z|^2).

Its first z derivatives are bounded, second are O(1/|z|), and the factors from C1 shape differences cancel an extra inverse distance in material derivatives. These terms have strictly weaker singularities than the Laplace terms. The same diagonal split therefore proves the endpoint identity for the required real k. No claim that |z| is smooth at z=0 is needed.

Finally differentiating the identity U_r(F_r(x))=0 gives

w(x)+V(x).grad U(x)=0.

Since U has zero boundary trace, its tangential derivatives vanish. This proves the sign and normal form. On a disjoint moving zero surface, ordinary differentiation of evaluation adds s partial_nu_Sigma U.

## Disconnected extension

A compact smooth boundary has finitely many connected components: connected coordinate charts form an open cover, and compactness supplies a finite subcover. Distinct compact components are positively separated. The singular diagonal kernel calculations apply to each component. Every off-diagonal kernel is smooth, so its shape derivatives satisfy easier bounds. The Fredholm compactness remains true for the finite block operator. Exterior uniqueness applies on the assumed connected exterior; the interior impedance argument above applies on every component independently. No assumption of simply connected topology is used. Small smooth ambient diffeomorphisms preserve connectedness of the exterior and positive separation from the observation surface.

## Source caveats checked and resolved

1. The paper's Theorem 6 literally asserts differentiability of r -> R[r] in B(C1(B),C(Gamma)). For unrestricted C1 input functions with the usual norm, this operator-norm assertion is too strong. For a boundary point x_0, u_n(x)=sin(n e.(x-x_0))/n and constant h_n=e/n have bounded C1 norm but the Taylor remainder evaluated at x_0 is (sin(1)-1)/n, comparable to ||h_n||. The needed assertion for the packet is instead for its fixed analytic p; the displayed uniform Taylor expansion proves it directly. This is a resolved source caveat, not a gap in the scoped derivative theorem.
2. Some printed formulas in the source have harmless sign/index/constant typographical inconsistencies. In particular the constant Laplace double-layer values used in Section 5 are shape independent regardless of the normalization; only their zero shape derivative is used. The current packet does not quote those constants. The boundary sign was independently checked from the moving trace and the combined-field jumps.
3. Source regularity should not be enlarged without argument. The current smooth geometry is stronger than the C2 assumptions used for remote differentiability and supports every trace calculation made here. Smoothness at a separated observation surface follows from elliptic regularity and the smooth potential kernel.
4. The failed PowerShell download and failed web screenshots are retrieval failures only. Installed Python and Poppler succeeded; details are retained in retrieval_log.txt. They are not evidence of a mathematical error.

## Reproducibility

No computation establishes this analytic result. The retained PDF, extracted text, rasters, native query/result and web search record establish source access and read locations. Re-extract with the installed Poppler command:

D:/texlive/2023/bin/windows/pdftotext.exe -layout POT94.pdf POT94.txt

Rasters were obtained with installed pdftoppm -f 3 -l 18 -r 110 -png POT94.pdf page.
The source download used only the already installed interpreter at C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe with -B and urllib.request. No packages, runtime, environment, Git state or canonical controls were changed.

The local checksum manifest includes only static files in this subfolder, omits itself, and excludes runtime-owned live memory/logs. It is noncyclic.

