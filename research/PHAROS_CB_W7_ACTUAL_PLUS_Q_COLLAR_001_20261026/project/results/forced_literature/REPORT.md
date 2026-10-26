**Bounded forced-channel literature probe — 2026-10-26**

Speculative source advice from sub2. No correctness review, proof submission, or new W7 fact. The frozen problem and the reserved review are unchanged.

**Finding.** Two inspected primary sources contain genuine estimates for general energy-dual forcing, including a complete thin-tunnel/cell/receiver construction. Neither applies directly to the actual three-dimensional Dirichlet collar. A third supplies a useful weighted forced-cell estimate with narrower data. No inspected result supplies the required load conversion, original transmission normalization, and proved range covering the frozen collar interval. The proposed **NO_NEW_CARRYING_ESTIMATE / phase D** assessment is therefore unchanged by this probe; this is advice about source applicability, not a verdict on the assembled candidate.

**1. Strongest mechanism: Chesnel–Nazarov–Taskinen, Theorem 6.6 and Lemmas 6.3–6.4.**

Source: *Surface waves in a channel with thin tunnels and wells at the bottom: non-reflecting underwater topography*, [arXiv:2004.08592v1](https://arxiv.org/abs/2004.08592), the only version listed; published DOI [10.3233/ASY-191556](https://doi.org/10.3233/ASY-191556). The arXiv metadata says “tomography”; the PDF title says “topography.” [Detailed note](../../literature/notes/2004.08592.md).

Theorem 6.6 bounds the outgoing solution in the space (6.26)–(6.28) with detached outgoing waves, tunnel profiles and junction constants by the norm of an arbitrary functional in the dual of the oppositely weighted space (6.24)–(6.25). Lemma 6.3 handles tunnel energy-dual loads; Lemma 6.4 handles dual loads on the complete half-plane/strip junction. Thus the construction is not restricted to homogeneous scattering fields or to \(L^2\) sources. Its proof retains localized forcing and cut-off defects and bounds the parametrix defect by

\[
C\bigl(\varepsilon^{\gamma+1/2}+\varepsilon^{\tau-\gamma}+\varepsilon\bigr),
\qquad -1/2<\gamma<\tau<0.
\]

The hypotheses are a **planar water-wave channel**, Neumann walls, a Steklov free surface, and bulk operator \(-\Delta+k^2\). The tunnels may curve, but the proved construction assumes straight, constant-profile portions near their mouths. Constants are uniform for \(0<\varepsilon\le\varepsilon_0\); the threshold and geometry-dependent constants are not calibrated for W7. Section 6.6 only treats small shifts of its tunnels. Norm equivalence with ordinary energy spaces has thickness-dependent constants.

**W7 relevance:** this is a concrete model for assembling a receiver inverse from full dual forcing and rescaled cell functionals. Transferring it requires new Dirichlet cells, the actual collar geometry and load, and comparison with \(t_h=h^3e^{-\mu_{\rm ch}/h}\). Its polynomial thickness weights and two outgoing channel coefficients do not already control W7's full \(Y\) observation or three resonant columns.

**2. Joly–Tordeux, Lemma 3.4.**

Source: *Matching of asymptotic expansions for waves propagation in media with thin slots II: The error estimates*, published ESAIM: M2AN **42** (2008), 193–221, [original PDF](https://www.numdam.org/item/10.1051/m2an:2008004.pdf). [Detailed note](../../literature/notes/Joly-Tordeux-2008-thin-slots-II.md).

Equations (3.39)–(3.44) give an inverse bounded independently of slot width in physical \(H^1(\Omega_\varepsilon^b)\), with exact outgoing DtN conditions. Through the paper's Riesz identification this is a full \(H^1{}'\to H^1\) estimate, although its original illumination is compactly supported \(L^2\) volume forcing. Boundary functionals are covered when their actual dual norm is bounded.

The geometry is a two-dimensional half-space with a fixed obstacle and a straight semi-infinite **Neumann** slot; the displayed modal regime is \(\varepsilon\omega<1\). The constant \(C(\omega,A,\delta)\) is unspecified, with obstacle geometry fixed. The proof uses compactness, receiver uniqueness and the normalized constant transverse mode. It gives no exponentially normalized Dirichlet transmission estimate. The conclusion explicitly lists Dirichlet walls and three-dimensional geometry among extensions. Applying it to a nonzero Dirichlet collar trace would first require a priced lifting and a new geometric/operator result.

**3. Bunoiu–Cardone–Nazarov, Proposition 3 and Theorem 9.**

Source: *Scalar boundary value problems on junctions of thin rods and plates. I*, [arXiv:1403.6029v1](https://arxiv.org/abs/1403.6029), the only listed version; ESAIM: M2AN **48** (2014), 1495–1528, [publication](https://doi.org/10.1051/m2an/2014007). [Detailed note](../../literature/notes/1403.6029.md).

For its Neumann layer/semi-cylinder cell, Proposition 3 gives \(\|w\|_{\mathcal H}\le C\|RF\|_2\), requiring \(RF\in L^2\), zero total forcing and a mean-zero normalization of \(w\). Theorem 9 supplies thickness-weighted energy inequalities on the finite rod/plate junction. Its asymptotic error theorems require specified rescaled \(L^2\) data; §5.1 explicitly prices additional fast-scale source components. These are elliptic Poisson/mixed-boundary estimates, with \(h_0\) allowed to shrink. They do not supply the outgoing resonant Dirichlet estimate or W7's boundary lifting. Lemma 7 allows compactly supported \(L^2\) Neumann wall loading but is an asymptotic form, not the needed calibrated boundary-to-observation bound.

**What remains missing after stress cancellation.** For the actual wall datum
\(g_\lambda=(W\cdot\nu_{E_\lambda})q_{E_\lambda}\), or the equivalent pulled volume functional, one must price the residual after the *complete* moving-undrilled-housing subtraction in the appropriate weighted energy dual and rescaled cell dual. All surviving non-aperture loads, cut defects and normalizations must be retained. An applicable inverse and its observation composition must then hold on the frozen useful interval and deliver, for example,

\[
\int_0^a\!\|\operatorname{Obs}E^+_{E_\lambda}(g_\lambda)-V_\lambda\|_Y\,d\lambda\le S/48,
\]

or a direct paired secant bound. None of the three sources supplies those W7 bridges. In particular, they do not establish that the aperture-supported gain survives subtraction, or turn a finite inverse constant into the required small loaded response.

**Next-backend recommendation.** For any separately authorized continuation, retain **Pharos** for a single precise actual-load-to-weighted-dual estimate, using the complete forced parametrix above as a method lead. The evidence supplies no reason to expect a backend switch to remove the geometry, load and frozen-range obligations. This recommendation does not extend W7, release its reserved review, or authorize another phase.

**Search and coverage.** Searches varied thin slots, curved tunnels/ligaments, inhomogeneous Dirichlet waveguides, dual forcing, weighted junction estimates and resonator scattering/radiation. The two arXiv-theorem requests failed with timeout/HTTP 502; web fallback and originals were used. Exact queries, source-reading ranges and download hashes are in [the search/read ledger](../../literature/notes/forced_literature_search_and_coverage.md). The Maz’ya–Nazarov–Plamenevskij thin-ligament chapter remains a **preview-only lead**, not an inspected theorem. Unforced resonance widths, generic shape analyticity, Feshbach identities and the already-audited Robin merge estimate were not recycled as answers. No claim of exhaustive coverage or nonexistence of other literature is made.

The required guidance, prior forced-source report, survey inventory and completed max report were read. Three new primary PDFs and their extracted texts are saved under `literature/papers/`. No computation, helper, worker-private-memory read, physical/input change, route change, review, fact submission or publication was performed.

Advice was recorded through `gm_add` as direction `77f21bdcb18ab058` (`verifiable=false`), not a fact.
