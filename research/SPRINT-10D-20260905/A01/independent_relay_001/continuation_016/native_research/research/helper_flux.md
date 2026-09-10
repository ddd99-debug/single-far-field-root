# Independent helper note: physical plane-wave momentum identity

Terminal verdict: `CHECKPOINT`.

RH_MODE = RETHLAS_ONLY. Required model/effort: gpt-6-astra / ultra; effective backend UNVERIFIED. This is a bounded, unverified supporting derivation, not a solution of either original alternative.

## Provenance and stopping point

Read scope: workspace `AGENTS.md`; `data/relay001/continuation_016.md`; the local search-math-results and obtain-immediate-conclusions skill instructions; public primary literature identified below; fresh helper work. No other task results, retained proofs, private history or memory records were read. The parent had initialized the shared task memory before this helper began. All helper reasoning records carry `helper: helper_flux`.

After the identity, its sign and the differentiated-remainder argument had been independently derived and persisted, root disclosed that staged retained spatial-boundary proofs already contain the identical route. Those files were not read. At root's instruction this brief note closes the duplicate route; no additional audit, new claim promotion or verifier request was made.

## Exact supporting statement and hypotheses

Let k>0, d in S^2, and let D be a bounded open set with smooth boundary and connected exterior. Set p(x)=exp(ik x dot d), U=p+w equal to the physical outgoing sound-soft total field, q=partial_n U, with n pointing out of D. Use

\[
w(r\theta)=\frac{e^{ikr}}r A(\theta)+O(r^{-2}).
\]

The identities derived below are

\[
\int_{S^2}|A|^2\,d\omega=\frac{4\pi}{k}\operatorname{Im}A(d),
\tag{1}
\]
\[
\boxed{\int_{\partial D}n|q|^2\,dS
=2k^2\int_{S^2}(\theta-d)|A(\theta)|^2\,d\omega.}
\tag{2}
\]

For nonempty D this implies the strict inequality

\[
-\int_{\partial D}(n\cdot d)|q|^2\,dS
=2k^2\int_{S^2}(1-\theta\cdot d)|A(\theta)|^2\,d\omega>0.
\tag{3}
\]

Thus the boundary vector in (2) has a **negative** d component; its negative is the positive longitudinal momentum transfer. If the empty set is admitted as an obstacle, its integrals vanish and strictness excludes that case. Neither D nor its boundary is required to be connected.

## Derivation, including the surface-integrated remainders

Define the real symmetric tensor

\[
T_{ij}(U)=2\operatorname{Re}(\partial_iU\,\overline{\partial_jU})
-(|\nabla U|^2-k^2|U|^2)\delta_{ij}.
\]

Differentiating and using Delta U=-k^2 U gives partial_j T_ij=0. On the smooth Dirichlet boundary, grad U=q n, and hence T(U)n=|q|^2 n. The divergence theorem in B_r minus closure(D), whose inner normal is -n, gives

\[
\int_{\partial D}n|q|^2=\int_{|x|=r}T(U)\theta\,dS.
\tag{4}
\]

Here is a sufficient justification of the expansions used in evaluating (4). With Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|), Green's identity and the outgoing condition give the exterior representation for w. Substituting w=-p and partial_n w=q-partial_n p on the obstacle, the terms containing p cancel by Green's identity inside D, leaving

\[
w(x)=-\int_{\partial D}\Phi(x,y)q(y)\,dS_y.
\tag{5}
\]

The outer boundary term in this Green representation vanishes: write it using partial_r w-ik w=o(r^{-1}), Phi=O(r^{-1}), w=O(r^{-1}), and partial_r Phi-ik Phi=O(r^{-2}). All estimates are uniform on the enclosing sphere. Classical smooth-boundary elliptic regularity gives smooth q. Compactness of the integration surface in (5) permits differentiating the kernel expansion uniformly in every fixed number of angular derivatives. In particular

\[
\begin{aligned}
w(r\theta)&=e^{ikr}\left[\frac A r+\frac B{r^2}+O_{C^m}(r^{-3})\right],\\
\partial_rw(r\theta)&=e^{ikr}\left[\frac{ik A}r+\frac{ik B-A}{r^2}+O_{C^m}(r^{-3})\right],\\
\nabla w(r\theta)&=e^{ikr}\left[\frac{ik\theta A}r+
\frac{\theta(ikB-A)+\nabla_{S^2}A}{r^2}+O_{C^m}(r^{-3})\right],
\end{aligned}
\tag{6}
\]

where

\[
\begin{aligned}
A(\theta)&=-\frac1{4\pi}\int_{\partial D}e^{-ik\theta\cdot y}q(y)\,dS_y,\\
B(\theta)&=-\frac1{4\pi}\int_{\partial D}e^{-ik\theta\cdot y}
\left[\theta\cdot y+\frac{ik}{2}\bigl(|y|^2-(\theta\cdot y)^2\bigr)\right]q(y)\,dS_y.
\end{aligned}
\]

The radial derivative estimates in (6) follow by differentiating the same kernel expansion, not by differentiating an unspecified big-O bound.

For any smooth scalar or vector amplitude f on S^2, writing t=theta dot d and integrating twice by parts in t gives

\[
\int_{S^2}e^{iK(t-1)}f(\theta)\,d\omega
=\frac{2\pi}{iK}\{f(d)-e^{-2iK}f(-d)\}+O(K^{-2}).
\tag{7}
\]

Indeed the azimuthal average F(t) is smooth up to both endpoints, with F(1)=2pi f(d) and F(-1)=2pi f(-d). This follows in smooth tangent coordinates at a pole by angular averaging, which cancels odd tangent monomials. Then apply ordinary integration by parts to exp(iK(t-1))F(t). The estimates are uniform for amplitudes with uniformly bounded sufficiently many smooth derivatives. Replacing K by -K gives the conjugate-phase version of (7).

First derive (1), including its sign. The current J=Im(conjugate(U) grad U) is divergence-free and has zero obstacle flux. The pure incident sphere flux is k r^2 integral(theta dot d)=0. The scattered sphere flux tends to k integral|A|^2. By (6), the integrated incident-scattered cross current equals

\[
kr\operatorname{Re}\int_{S^2}e^{ikr(1-t)}(1+t)A(\theta)\,d\omega+o(1)
\longrightarrow-4\pi\operatorname{Im}A(d).
\]

The backward endpoint vanishes because 1+t=0 there. The lower-order surface term is an oscillatory integral with a uniformly smooth amplitude and is O(r^{-1}) by (7); the next remainder is directly O(r^{-1}). Therefore conservation of J proves (1).

Next evaluate (4). The pure incident tensor is T(p)=2k^2 d tensor d, so its sphere flux is exactly zero. Formula (6) gives

\[
\lim_{r\to\infty}\int_{|x|=r}T(w)\theta\,dS
=2k^2\int_{S^2}\theta|A(\theta)|^2\,d\omega.
\]

Expanding the bilinear cross tensor gives its leading integrated flux as

\[
2k^2r\operatorname{Re}\int_{S^2}e^{ikr(t-1)}\overline{A(\theta)}(d+\theta)\,d\omega+o(1)
\longrightarrow-8\pi k\operatorname{Im}A(d)\,d.
\]

In this application of (7), f(d)=2 conjugate(A(d))d and f(-d)=0. The order-one surface correction again has a smooth oscillatory amplitude, so (7) makes it O(r^{-1}); the pointwise expansion alone would not justify discarding it. Combining these terms with (1) proves (2).

Finally, the nonnegative weight in (3) vanishes only at theta=d. If its integral were zero, continuity would give A=0 on S^2 minus {d}, then on all S^2. The outgoing zero-far-field uniqueness statement says that an outgoing Helmholtz solution on a connected exterior with vanishing far field is identically zero there. One direct justification is spherical-harmonic projection outside an enclosing sphere: each radial coefficient is an outgoing multiple of h_l^(1)(kr); its far-field coefficient is the same multiple times the nonzero constant (-i)^(l+1)/k. Zero far field annihilates each coefficient, so w=0 outside the sphere; unique continuation extends this into the connected exterior. Then U=p on the boundary, impossible since |p|=1 and nonempty bounded smooth D has a boundary. This proves strictness.

## Dependencies, source scope and limitations

Dependencies used above are Green's identity and the divergence theorem on smooth bounded domains; smooth-boundary regularity for the constant-coefficient elliptic Dirichlet problem; spherical-harmonic completeness and the outgoing radial Helmholtz ODE; and unique continuation for constant-coefficient Helmholtz solutions on a connected open domain. The latter can equivalently be expressed as real analyticity: a Helmholtz solution vanishing in a nonempty open subset vanishes throughout its connected domain. The calculation imports no geometry or spectral restriction.

Public source: P. A. Martin, *Quadratic quantities in acoustics: Scattering cross-section and radiation force*, Wave Motion 86 (2019), 63–78; paper_id `Martin2019-WaveMotion86-63-78`; arXiv id not identified; [DOI](https://doi.org/10.1016/j.wavemoti.2018.12.009). Read equations (15)–(23), Section 3.2, equations (56), (59), and Sections 5.1–5.2 with their derivations. The source's exact relevant claim is that for a real-wavenumber Helmholtz velocity potential in a lossless fluid, the divergence-free radiation tensor is

\[
S=\frac{\rho_0c^2}{4k^2}\left[(|\nabla u|^2-k^2|u|^2)I-2\operatorname{Re}(\nabla u\otimes\nabla\bar u)\right],
\]

and its flux can be transferred from the scatterer to an enclosing sphere. Source equation (56) normalizes its far field f by w~exp(ikr)f/(ikr), so f=ikA here and S=-rho_0 c^2 T/(4k^2). Its warning about integrated cross terms motivated the explicit estimate (7). The source is contextual corroboration; the signs and constants above are independently calculated. Two native theorem-search calls produced no matching theorem; their results were not used. Download and extracted text are `data/relay001/continuation_016.refs/helper_flux_martin2019.pdf` and `.txt`.

First open arrow for the original task: **these exact whole-boundary momentum identities, even with strict longitudinal sign, imply that two arbitrary admissible obstacles with equal complete fixed-incidence far fields have equal boundaries.** No such implication is established here. Equal far fields imply equality of the vectors in (2), but that is not a reconstruction theorem. The identity neither supplies an exact physical counterpair nor excludes one. No claim about normal-derivative nonvanishing at individual boundary points, components or patches follows from (3).

Reproduction: check (5) using exterior Green representation, expand the compact kernel to order r^{-2}, apply the two integrations by parts in (7), and substitute into the displayed current and stress fluxes. This is an analytic derivation with no numerical certificate or executable mathematical claim. No proof-verifier run was made by this helper; root/controller retains that responsibility.
