# Narrow radial-width antecedent lookup

Requested by lead during L1, within the original deadline. No current author drafts read.

## Exact source and read scope

Primary source: Plamen Stefanov and Gunther Uhlmann, *Local uniqueness for the fixed energy fixed angle inverse problem in obstacle scattering*, Proc. AMS 132(5) (2004), 1351–1354, DOI 10.1090/S0002-9939-03-07363-5; paper_id=StefanovUhlmann2004; theorem_id=Theorem 1, Proposition 1, Lemma 1. No arXiv id used. Entire three-page author manuscript, including the proofs, was downloaded and read from https://www.math.purdue.edu/~stefanop/publications/obst.pdf. Local files: downloads/StefanovUhlmann2004_alt.pdf and .txt.

Theorem 1 states: fix k0>0 and θ0∈S^(n−1), n≥2. If compact C² obstacles O−⊂O+ have connected complements and Vol(O+\O−)<ω_n k0^(−n), then any two obstacles O−⊂O_j⊂O+ with equal full complex far-field functions at this fixed k0,θ0 coincide. Here ω_n is unit-ball volume. Proposition 1 uses instead Vol(Ω_int\O_i)<ω_n k0^(−n) for i=1,2, where Ω_int is the complement of the closure of the unbounded common exterior; the proof says one may replace those volumes by the largest connected-component volume. Its proof first makes the nonempty discrepancy component a Dirichlet eigendomain and then invokes a volume-based Poincaré inequality.

This source does not display the radial-width <π/k criterion. Neither does the fully read Ikehata1912.05139 text. A targeted theorem-search query and nine focused web queries (saved in arxiv_query_shell.json and web_query_shell*.json) did not locate a primary theorem explicitly stating the arbitrary common-origin star-shaped pair criterion. One search hit, Liu–Zou2007 DOI10.1093/imamat/hxm013, concerns balls/discs and one observation in the resonance regime; its publisher abstract was enough to exclude it from this particular width antecedent question. Its proof was not imported.

Recommended attribution: **a raywise Poincaré refinement of the Schiffer/Stefanov–Uhlmann discrepancy-domain argument.** A current β2 verification is a new application in this work if actually executed. No claim of literature priority or exhaustive absence is warranted.

## Independent mathematical check of the proposed refinement

Let D_j be positive smooth radial graphs about the SAME origin, with radii ρ_j(ω). The unbounded common exterior is precisely r>max(ρ1,ρ2), so every exterior side of the larger radial wall is exposed to it.

For a nonempty oriented defect
Ω_12={rω:ρ1(ω)<r<ρ2(ω)},
let w_12=sup_ω(ρ2−ρ1)_+>0.
For every φ∈C_c∞(Ω_12), put v(r,ω)=rφ(r,ω). Along each occupied radial interval (a,b),
\[
 \int_a^b r^2|\partial_r\phi|^2dr
 =\int_a^b|\partial_rv|^2dr
 \ge\frac{\pi^2}{(b-a)^2}\int_a^b|v|^2dr.
\]
The equality is integration by parts with zero endpoint traces; it is specific to dimension 3. Integrating over ω and adding the nonnegative angular gradient energy yields
\[
 \int_{\Omega_{12}}|\nabla\phi|^2
 \ge \frac{\pi^2}{w_{12}^2}\int_{\Omega_{12}}|\phi|^2.
\]
Density extends this to H0¹, with no smoothness assumption on the defect's pinching boundary.

Under equal far fields, Rellich and continuation in the radial common exterior force U1=U2 there. Thus U1 vanishes on the two walls of Ω_12. Here is a direct justification of its H0¹ membership, so no unread Colton–Kress approximation lemma is needed: the smooth exterior solution has a smooth extension across the smooth boundary of D1 on a bounded neighborhood of the defect closure. On that compact neighborhood its gradient is bounded, and zero boundary values therefore give |U1(x)|≤C dist(x,∂Ω_12). Multiply U1 by a Lipschitz cutoff that is zero when this distance is at most ε and one when it is at least 2ε. The difference tends to zero in H¹: its gradient is bounded on the boundary strip, and the strip's volume tends to zero. Each cutoff function is in H0¹ by interior mollification. Thus U1|Ω_12∈H0¹(Ω_12), regardless of tangential pinches. Unique continuation in the connected exterior G_D1 shows that U1 is nonzero in every open defect component. Testing its Helmholtz equation with U1 gives k²≥π²/w_12². Hence a nonempty oriented defect with w_12<π/k is impossible.

In particular, if ||ρ1−ρ2||∞<π/k, equality of far fields forces D1=D2. A bound only on one positive part requires checking that the corresponding oriented defect is nonempty; a zero-width empty defect gives no eigenfunction contradiction. This refinement does not require a small total volume and can apply when the entire common container has many eigenvalues below k².

The first new application step is the exact global radial-width certificate for the current two endpoints about the same origin. L1 did not inspect current author drafts or evaluate current β2 coefficients and makes no assertion that this criterion is triggered there.
