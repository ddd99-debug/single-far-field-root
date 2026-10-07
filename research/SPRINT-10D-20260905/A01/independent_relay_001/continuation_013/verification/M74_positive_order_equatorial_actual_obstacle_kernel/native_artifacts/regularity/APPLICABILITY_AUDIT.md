# Smooth Dirichlet eigenfunction boundary regularity

Run: `20260909T072120Z_1d2715097039`. Supporting independent audit; `RH_MODE=AUDIT_RH`. Required model policy remains native `gpt-6-astra` / `ultra`; no backend attestation or fallback is claimed. No parent memory or canonical files were edited.

**Finding:** the standard boundary regularity input used in proof sections 5 and 7 is supported by a directly accessible primary-author source, with its complete relevant argument read. No reference mismatch, critical error, or applicability gap was found for this input.

## Source and actual reading

[Leon Simon, *Lectures on PDE*, Stanford University](https://math.stanford.edu/~lms/lecs-on-pde.pdf), Lecture 9, Theorem 1, printed pp. 88–90, proves local Sobolev regularity up to a sufficiently differentiable Dirichlet boundary for coercive elliptic equations with differentiable coefficients. The theorem concerns zero Sobolev trace, rather than an independently assumed classical boundary value. Its proof flattens the boundary, uses tangential difference quotients, and invokes the preceding half-space lemma to recover normal derivatives. Sobolev embedding supplies the stated classical regularity consequence.

The full relevant reading was:

- Definition of boundary regularity and the entire Dirichlet theorem proof, printed pp. 87–90 (PDF pages 45–47, zero based).
- The equation convention, energy lemma and complete difference quotient proof through its conclusion, printed pp. 57–62 (PDF pages 30–33).
- The constant-coefficient auxiliary theorem and its entire Fourier/mollification proof, printed pp. 79–81 (PDF pages 41–42).
- The half-space lemma, its extension operators, and complete proof including the odd-order case, printed pp. 81–85 (PDF pages 42–44).

The subsequent interpolation improvement in Lecture 6 is unnecessary for `m=1`. Fundamental calculus, weak compactness, Sobolev embedding and basic functional analysis were not recursively re-proved, consistently with the assigned boundary. These descriptions are of actual retrieved text, not search snippets alone. Full PDF, two complete text extractions and selected page extracts are preserved here.

The theorem and its final proof page were additionally rendered and visually checked in `simon_boundary-047.png` and `simon_boundary-048.png`. The difference-quotient display on printed p. 90 has typographical omissions and its next estimate does not display all coefficient-commutator terms. Those terms cannot literally be discarded; the following reconstruction retains and bounds them. This caveat is preserved rather than describing every source display as error-free.

## Exact specialization and independent applicability check

Let `Omega` be a bounded smooth domain and `u in H_0^1(Omega)` satisfy `-Delta u=k^2 u` weakly. For a complex `u`, first apply the real-coefficient argument separately to its real and imaginary parts.

In Simon's Lecture 9 notation choose the differential order parameter `m=1`, principal coefficients `a_(e_i,e_j)=delta_ij`, zero-order coefficient `a_(0,0)=k^2`, all other coefficients zero, and all forcing components `f_beta=0`. His operator has the overall factor `(-1)^m`; consequently these choices give precisely `-Delta u-k^2u=0`. In weak form they give `integral grad u·grad eta - k^2 integral u eta=0`. This sign convention is material and has been checked.

The principal coercivity condition holds with constant one and zero defect, independently of the sign of the zero-order contribution. All coefficient derivatives are bounded, and the smooth compact boundary has a finite collection of smooth flattening charts. For each integer `r>=1`, the theorem with regularity index `r` gives local `H^(1+r)` membership up to every boundary point. The interior result supplies the same membership on interior balls. A finite cover of the compact closure gives global `H^s(Omega)` for every integer `s`. Sobolev embedding then gives a representative in `C^ell(closure(Omega))` for every finite `ell`, which is exactly the needed smoothness up to the boundary.

There is no circular assumption that `k^2u` was already smooth: it is placed in the smooth zero-order coefficient, while the forcing is zero. Alternatively the source's one-order gain can be iterated with forcing `k^2u`, starting with `u in H^1`.

More explicitly, write the flattened second-order equation as `-partial_i(a_ij partial_j u)+c u=0`. For a tangential difference quotient `delta_h`, the exact shifted-coefficient equation is

`-partial_i(a_ij^h partial_j(delta_h u))+c^h delta_h u = partial_i((delta_h a_ij) partial_j u) - (delta_h c)u`.

All coefficients and their difference quotients are uniformly bounded on a smaller chart; the principal matrix remains uniformly positive. The energy estimate therefore controls `||delta_h u||_(H^1,smaller)` by a constant times `||delta_h u||_(L^2,larger)+||u||_(H^1,larger)`. The former term is bounded by an existing tangential first derivative. Passing to a weak limit gives the tangential derivative in `H^1`. Repeating with higher tangential difference quotients produces only already controlled lower-order coefficient commutators. The initial local `H^1` norm is controlled by the preceding cutoff energy estimate and a local `L^2` norm. This is the precise reason the omitted terms do not invalidate the regularity conclusion.

For clarity, the normal-derivative recovery in this second-order specialization can also be checked directly. After flattening, the coefficient of the pure second normal derivative is smooth and bounded away from zero. Tangential difference quotients control derivatives with at most one normal differentiation. Differentiate the equation in distributions and solve for the remaining pure or mixed normal derivative. At fixed total order, each other highest-order term contains fewer normal differentiations; coefficient-derivative terms involve lower derivatives of the solution. Induction on the normal count, followed by the total order, therefore supplies all derivatives in `L^2`. This confirms that the cited argument delivers boundary regularity, rather than merely interior regularity.

## Uses in the submitted proof

In section 5, the two analytic radial boundaries make the annulus a smooth bounded domain. Every Dirichlet eigenfunction `phi` is therefore smooth to both boundary components. Since the explicit `w` has nonzero gradient there, `t=w` is a boundary coordinate. The quotient identity already displayed in the submitted proof then makes `phi/w` smooth up to the boundary, which is sufficient for its weighted integration by parts.

In section 7, `H^2` regularity and zero trace suffice: multiplying an eigenfunction by `x_v` preserves both properties. Thus the multiplication lies in the usual smooth-domain Dirichlet Laplacian operator domain, as required by the self-adjointness calculation.

This theorem does not require that `k^2` avoid the Dirichlet spectrum. It also does not produce an entire Helmholtz extension through the boundary, so it supplies no missing physical extension in section 8.

The local version also gives smooth boundary regularity for the standard exterior Dirichlet solution once its defining energy-space theory supplies local `H^1` up to the boundary. Subtract a smooth extension of the prescribed smooth trace. The difference has zero trace and smooth Helmholtz forcing, so the local zero-trace form in the source's Remark (2) applies. This provides, in particular, `C^1` boundary regularity. Initial `H^1` membership is an explicit input from the exterior existence theorem, not a consequence inferred from bare continuity. `REGULARITY_AUDIT.md` records the exact weak difference-quotient equation and this local exterior specialization in full.

## Retrieval order, unsuccessful leads and reproducibility

The exact requested statement was first submitted to `search_arxiv_theorems`. The five returned results are preserved in `arxiv_search_raw.json`; `reference_check.json` records why none was accepted solely from that extract. A built-in web query with the same statement then led to primary university notes. Simon's source was downloaded successfully and extracted using the installed `pdftotext`; the exact URL, headers, byte count and extraction status are in `download_log.json`.

A Hunter-note download failed with `SSLEOFError`; that failure is preserved and is an access limitation, not evidence of mathematical falsity. Built-in web access to Hunter succeeded, but its higher-order theorem was not chosen as the complete-proof source because that location states the higher-order consequence without the full induction.

To reproduce the reading, open the preserved Simon PDF at the zero-based pages listed above, or read the corresponding `simon_page_*_read.txt` files. The raw PDF extraction contains font-encoding artifacts, so the original PDF is the definitive formula reference. No numerical calculation or numerical PDE certificate is claimed. `reference_check.json` contains the structured record for the parent to persist in its own reference-check channel.

Supporting-lane handoff status: `CHECKPOINT`. The regularity input has been discharged; full-run adjudication remains with the parent.
