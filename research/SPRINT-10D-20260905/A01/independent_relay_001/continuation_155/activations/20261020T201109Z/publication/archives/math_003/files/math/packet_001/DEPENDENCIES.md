# Exact dependency boundary for packet 001

Status: AUTHOR_RESEARCH; no acceptance tag is a mathematical premise.

1. **Original experiment and actual real layer foundation.**
   Local body data/c155.refs/c154_proof.md, fully read, 52251 raw bytes,
   SHA256 4833e2893fe52475c9baa7a6c723922d2830766c514dc613d7eea558d033c592,
   original commit f1f1a023014b1b9318a0a351afb61b9e78dc48f4.
   Its final FIXED_PHYSICAL_FOUNDATION sections 1-2 state and reconstruct:
   exterior radiating uniqueness/Rellich for the full far field;
   existence for a smooth bounded obstacle at every real k>0 through
   1/2+K-i eta S; real H^s->H^(s+1) weak-layer mapping for every finite s;
   smooth trace jumps with (Delta+k^2)Phi=-delta and obstacle-outward nu;
   smoothness of the actual normal trace for an entire plane; Green flux
   and analytic UCP. The new proof explicitly instantiates these on K,
   rho K and the representation sphere. The whole original body is copied
   unchanged into carrying/c154_proof.md and appended in PROOF.md.

2. **Old exact geometry and energy.**
   The same complete c154_proof.md body, Lemmas 1-2, contains the smooth
   complex quartic, radial bounds, exact escape curve, unique global minimum
   c_*, and c_*>9/20. The new proof reconstructs the needed path/minimum.
   The old stronger angular corollary (the first proof portion of that
   body) proves only for a component forced by physical collision that
   k^2 Rmax^2>pi^2/(1-rho)^2+6, with all multiplicities. This exact theorem
   is reused solely for the k_new corollary. It is not inferred from an
   old acceptance and is not promoted to a bound for arbitrary shell data.
   C153 is NOT a carrying dependency.

3. **Exact spherical functions and complete harmonic analysis.**
   Paper/source id NIST DLMF, sections 10.47, 10.49, 10.50; arXiv id NONE.
   Used statements: spherical addition coefficient ik for the outgoing
   fundamental solution; j_l h_l'-j_l' h_l=i/t^2; the exact entire series
   of normalized J_l and finite polynomial for H_l written in PROOF;
   sum_m |Y_lm(theta)|^2=(2l+1)/(4pi). Every required tail bound is derived
   in the new proof. The complete degree-l representation of SO(3) is
   irreducible, with axial generator eigenvalues -l,...,l; its averaged
   matrix is scalar by commutation with the usual raising/lowering matrices.
   No Rayleigh expansion on the obstacle boundary is assumed.

4. **Bernstein finite interpolation.**
   Paper id Queffelec--Zarouf, On Bernstein's inequality for polynomials,
   arXiv:1903.10801, Theorems 1.1-1.2, pp.3-5.
   Complete used statement: if T(t)=sum_(j=-n)^n a_j exp(ijt), n>=1,
   then sup_R |T'|<=n sup_R |T|. The proof gives fixed nodes
   x_r=(2r-1)pi/(2n) and coefficients
   c_r=(-1)^(r+1)/(4n sin^2(x_r/2)), with T'(t)=sum_r c_r T(t+x_r)
   and sum|c_r|=n. The new proof reproduces this identity, extends it by
   scalar duality to vectors, and iterates it for degree four. All
   hypotheses are verified for A(L_t theta)-3/5 and grad_S A(L_t theta).
   Full PDF and extracted text were downloaded and completely read,
   including the proof; copies are in carrying/1903.10801.*.
   Source: https://arxiv.org/abs/1903.10801 .

5. **Regularized determinant conventions and their reconstruction.**
   Paper id Koutsonikos-Kouloumpis--Lesch, The product formula for
   regularized Fredholm determinants: two new proofs,
   arXiv:2202.12923v2, equations (1.1)-(1.5), Lemma 5.
   Complete used content: for a separable Hilbert space and A in Schatten
   S_m, integer m>=1, (I+A)exp(sum_(j=1)^(m-1)(-A)^j/j)-I is traceclass
   and defines det_m(I+A) by its Fredholm determinant. For ||A||<1,
   log det_m(I+A)=-sum_(j>=m)Tr((-A)^j)/j. It is invariant under unitary
   conjugation and zero exactly when I+A is not invertible. For a
   holomorphic S_m family the determinant is holomorphic; the new proof
   explicitly derives this from the traceclass exponential and exterior
   power series. Its nonzero criterion is reconstructed by finite-rank
   splitting and a small infinite block. The hypotheses are paid by the
   elementary full-kernel S3 approximation in PROOF, not asserted by
   pointwise kernel analyticity. No result about holomorphic obstacle
   densities is imported from this paper.
   Full PDF and extracted text were downloaded and completely read,
   including its proofs; copies are in carrying/2202.12923.*.
   Source: https://arxiv.org/abs/2202.12923 .

6. **New author proof, not old reuse.**
   Explicit global complex chord and tangent-metric domain for every axis;
   operator-norm/S3 holomorphy on fixed L2(S2); determinant invariance
   throughout precisely that domain; actual mass-density continuation
   through the bilinear transpose; full-row average including R^l and
   both Bessel phases; ROT; complete continued-field/two-term sphere
   representation and unchanged-plane contradiction; joint polynomial
   dual construction with infinite tail and DC-ROT; expanded range and
   its all-ratio frequency/pairing corollaries. These require independent
   review as one package and inherit no old correctness status.

7. **Read but not carrying new success.**
   All three C154 AUTHOR_RESEARCH notes were read in full. Their exact
   identities, negative diagnostics and unproved W were retained as such.
   c154_post_contact's local premise L, any global finite-cycle hypothesis,
   and a frequency-independent radius theorem are not assumptions here.
   Khavinson--Lundberg arXiv:1309.2042 was retrieved for diagnostic context;
   only the relevant section was read, and no theorem from it carries
   this proof. Coordinator NST1998 source and parked angular source were
   not accessed outside this workspace and do not carry the proof.

All local source bytes, original commit/path bindings and actual read
records are distinct evidence. FIXED_SOURCE_MAP.json and INPUT_BYTE_AUDIT
check bytes only; neither substitutes for a proof. Copy hashes are recorded
in packet CHECKSUMS.sha256 and SOURCE_BINDINGS.json.
