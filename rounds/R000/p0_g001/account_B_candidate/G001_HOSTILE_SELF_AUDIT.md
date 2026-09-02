# G-001 hostile self-audit

```text
AUDIT_MODE = AUTHOR_HOSTILE_SELF_AUDIT
CLAIM_ID = G-001
ADVERSARIAL_VERIFIER = ACCEPT
CANDIDATE_VERDICT = SUPPORTED_BY_COMPLETE_DERIVATION
FIRST_FAILED_ARROW = NONE
FIRST_UNPROVED_LINE = NONE
INDEPENDENT_DEVICE_A_AUDIT_STILL_REQUIRED = TRUE
CANONICAL_PROMOTION_AUTHORIZED = FALSE
```

This is deliberately not represented as the required independent nonauthor
audit.  It is the author-side attempt to break every arrow before review.

## A. Arrow-by-arrow reconstruction

| Arrow | Reconstruction | Result |
|---|---|---|
| G001-A | On `\(G_\infty\)` both scattered fields are defined; subtraction preserves `\(H^1_{\rm loc}\)`, the homogeneous PDE, and Sommerfeld radiation. AN-SELF-001 proves interior analyticity/smoothness. | PASS |
| G001-B | Subtraction of two FF1 expansions gives `\(w^\infty=u_1^\infty-u_2^\infty\)`. Pointwise complete complex equality gives `\(w^\infty=0\)`. | PASS |
| G001-C | Boundedness gives one ball containing both closures. Its connected exterior lies in the common intersection and forces the unique unbounded component. | PASS |
| G001-D | REL-SELF-001 is applied only on that exterior-of-a-ball domain. Every incoming Hankel coefficient is removed by Sommerfeld; every outgoing coefficient is removed by the zero FF1 far field. | PASS |
| G001-E | UCP-SELF-001 is applied only to the connected open set `\(G_\infty\)`, using `\(E_R\)` as a nonempty open zero set. Analyticity is proved, not named. | PASS |
| G001-F | The identical coefficient-one incident field is added only after scattered-field equality is established. | PASS |

## B. Required attacks

| Attack | Attempted failure | Defense found in candidate | Verdict |
|---:|---|---|---|
| 1 | Replace `\(G_\infty\)` by the whole possibly disconnected intersection. | `G001_EXACT_STATEMENT.md` defines `\(H\)` separately and restricts every conclusion and UCP application to its unique unbounded component. | RESISTED |
| 2 | Invoke Rellich before producing an exterior-of-a-ball PDE domain. | G001-C is proved before G001-D; `\(E_R\subset G_\infty\)` is an explicit equation and instantiation-map hypothesis. | RESISTED |
| 3 | Assume `\(w=0\)` or a boundary condition for `\(w\)` on `\(\partial B_R\)` or an obstacle boundary. | REL-SELF-001 contains no boundary hypothesis. Radiation plus zero far field alone removes all radial coefficients. | RESISTED |
| 4 | Forget that a difference of radiating fields is radiating. | G001-A subtracts the linear Sommerfeld expressions explicitly in `\(L^2(\mathbb S^2)\)`. | RESISTED |
| 5 | Change FF1 to FF2 and lose a `\(4\pi\)` factor. | FF1 is printed before the proof. The coefficient relation is `\(b_{nm}=(-i)^{n+1}c_{nm}/k\)`, derived from `\(r e^{-ikr}v\to v^\infty\)`; no layer-potential normalization is used. | RESISTED |
| 6 | Quietly weaken “every observation direction” to an unsupported almost-everywhere premise. | The project premise remains pointwise complete complex equality. The proof notes that this stronger premise implies the `\(L^2\)` zero needed for projections. | RESISTED |
| 7 | Continue across `\(D_1\)` or `\(D_2\)`. | Every cutoff ball in the UCP proof is compactly contained in `\(G_\infty\)`. No value of `\(w\)` is defined or used inside either obstacle. | RESISTED |
| 8 | Replace scattered-field equality by total-field equality before invoking the common incident wave. | G001-A--E concern `\(w=u_1^s-u_2^s\)` only. The incident fields cancel for the first time in G001-F. | RESISTED |
| 9 | Add nesting, symmetry, analytic boundary, convexity, smallness, multiplicity, obstacle connectedness, or boundary connectedness. | The statement audit lists and excludes all of them. Smooth boundary is merely retained from admissibility and is not used by REL-SELF-001 or UCP-SELF-001. | RESISTED |
| 10 | Treat a citation, bibliography entry, packet synopsis, or theorem name as evidence. | No external source is load-bearing. ROUND009/ROUND025 are classified as gap/normalization context only. Both Rellich and UCP are fully derived. | RESISTED |

## C. Additional proof attacks

| Attack | Attempted failure | Defense | Verdict |
|---:|---|---|---|
| 11 | Let an incoming spherical Hankel coefficient survive by oscillation. | After projection, `\(r(\partial_r-ik)h_n^{(2)}(kr)=-2i\,i^{n+1}e^{-ikr}+O(r^{-1})\)` has modulus tending to 2, whereas the outgoing term tends to zero. Thus its coefficient must be zero. | RESISTED |
| 12 | Exchange an infinite spherical series with the far-field limit without a uniform bound. | The proof projects the already-given `\(L^2\)` FF1 limit one coefficient at a time. Reconstruction occurs at fixed `\(r\)` by Hilbert-space completeness. No such exchange occurs. | RESISTED |
| 13 | Assume spherical-harmonic completeness as an unexplained black box. | SH-SELF-001 derives harmonic polynomial spaces, Fischer decomposition, coordinate-polynomial density (including the lattice approximation argument), orthogonality, and fixed-radius convergence. | RESISTED |
| 14 | Use “Helmholtz solutions are analytic” as the hidden UCP theorem. | AN-SELF-001 proves the fundamental-distribution identity, cutoff support separation, analytic kernel pairing, and convergent Taylor expansion from the distributional PDE. | RESISTED |
| 15 | Apply a real-valued identity theorem to a complex field without comment. | AN-SELF-001 has complex coefficients, and UCP-SELF-001 works with complex Taylor coefficients (equivalently, separately with real and imaginary parts). | RESISTED |
| 16 | Allow two different unbounded components of the common intersection. | Every unbounded component must contain a point outside the common enclosing ball and hence meet the connected set `\(E_R\)`; distinct components cannot both do so. | RESISTED |
| 17 | Use `\(k=0\)` or divide by an unverified parameter. | The charter fixes `\(k>0\)`. The only division is the explicit `\(1/k\)` in the FF1 Hankel coefficient relation. | RESISTED |
| 18 | Infer anything in bounded components after exterior UCP. | The conclusion and scope-not-used fields explicitly deny this. UCP runs on one connected component only. | RESISTED |
| 19 | Let the cutoff convolution cross a fundamental-solution singularity. | The commutator support lies in `\(B_{3\rho}\setminus B_{2\rho}\)` while the evaluation point lies in `\(B_\rho\)`, leaving positive separation. | RESISTED |
| 20 | Hide a distributional sign error in the analytic representation. | The proof checks `\((\Delta+k^2)\Phi_k=-\delta_0\)` by the small-sphere flux, then computes `\(\Phi_k*Pv=-v\)` and therefore `\(v=-\Phi_k*Pv\)`. | RESISTED |

## D. Byte, artifact, and scope audit

### Sanity models

- The one-mode outgoing field
  `\(h_n^{(1)}(kr)Y_n^m(\omega)\)` has FF1 coefficient
  `\((-i)^{n+1}Y_n^m/k\ne0\)`.  This checks that the proof does not
  accidentally annihilate a nonzero outgoing solution.
- The incoming mode `\(h_n^{(2)}(kr)Y_n^m\)` has a nondecaying projected
  Sommerfeld residual.  This checks that radiation, rather than a hidden
  boundary condition, performs the branch selection.
- On a disconnected open set, a Helmholtz solution can be zero on one
  component and nonzero on another.  This pressure test explains why the
  proof uses connected `\(G_\infty\)` and makes no claim about bounded
  components.
- If the two incident fields were different, scattered-field equality would
  not imply total-field equality.  G001-F therefore checks literal identity
  of the coefficient-one plane wave before cancellation.

- The source ZIP sidecar digest equals
  `c5aa27e26f72a4c432ac23af3ad8b6d0a96d52e5f42fdbbbd842b82ad57a6f6c`.
- All 11 internal checksum entries pass; all 10 metadata path/hash/size
  records pass; the complete 12-member set and ZIP safety/CRC gates pass.
- The member ledger in `README.md` includes every packet member exactly once,
  including the independently hashed checksum manifest.
- Exactly nine candidate UTF-8 text files are present.
- `SHA256SUMS.txt` covers the other eight candidate files exactly once.
- `RESULT.json` has one allowed candidate verdict and parses as strict JSON.
- No path outside
  `rounds/R000/p0_g001/account_B_candidate/**` is changed.
- In particular, `control/**`, `evidence/**`, `inbox/**`, `research/**`,
  `automation/**`, `tests/**`, `scripts/**`, and the frozen input packet are
  unchanged.
- No automation dispatcher, smoke workflow, timer, Rethlas path, downstream
  mathematics, canonical promotion, or merge is used.

## E. Final self-audit verdict

All required attacks fail against the written chain.  The exact candidate
verdict is

\[
\boxed{\texttt{SUPPORTED\_BY\_COMPLETE\_DERIVATION}}.
\]

The author-side verifier returns `ACCEPT` with
`FIRST_UNPROVED_LINE = NONE`.  This author self-audit does not authorize
promotion; a fresh Device-A audit at the immutable PR HEAD is mandatory.
