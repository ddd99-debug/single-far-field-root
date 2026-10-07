# Independent nonauthor physical review of frozen R1

Terminal verdict: CHECKPOINT.

**Scoped finding:** no mathematical gap or physical-data error found in the frozen R1 conditional classification. This is an independent nonauthor audit finding, not verification-service acceptance and not a solution of the original problem. No reviewer-authored carrying theorem is promoted here.

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Requested model gpt-6-astra/ultra; hidden backend UNVERIFIED. The reviewer formed FIRST_AUDIT_CARD.md before reading any current author work. R1 was then assigned explicitly. No other current author proposal was read for this review; no descendants, model sessions, verifier, Git, Goal or service changes were used.

## Exact read-byte binding

Full contents of all four files below were read. PROOF.md matched the hash supplied by the lead both before and after the full read. The source diagnostic was then replayed with the installed permitted interpreter. R1_INPUT_BINDING.json contains machine-readable paths and hashes.

| R1 file | SHA256 |
|---|---|
| PROOF.md | 04c734d72a6a55802487848562382a62de4c3107bcce483e81c879783875391d |
| HOSTILE_TEST.md | 6b49190d15bd00b7cbce5847f0a2e8b351b509e121f073eb7e6b7f611c186794 |
| exact_checks.py | aed6af6659a230f631df34f0b7eb4cc34f8e0c7f2a7fc0e46b6707759c900ab6 |
| exact_checks.stdout.json | b0bbcd283567a61837528a054fc35bc0417e0edb5cf4a335505055714e32fb7e |

## Exact statement being reviewed

The input is a hypothetical original physical same-data pair D1,D2 at the same k,d and unit plane p. A is separately supplied and must already be bounded, open, one-sided smooth, and have connected exterior G. In addition its exterior obeys COVER: G subset G1 union G2. On Oj=G intersect Gj, a component is forced if it is unbounded or meets the other original open material. Vj is the union of such components. Q is the union of original common-fluid components on which the two actual fields agree identically.

The theorem classifies C2 homogeneous static selections from the available actual Uj. It says V1 union V2=G, every such selection must use Uj on Vj, and it exists as a homogeneous field exactly when MATCH holds: V1 intersect V2 subset Q. It is the physical sound-soft field of A exactly when the complete trace condition WALL also holds: Uj=0 on Sj=partial A intersect closure(Vj). It additionally describes retained disagreement components as non-forced containment leaves of the rejected branch domain and records the full material sources.

This includes the endpoints A=D1 and A=D2. It does not assert a nonendpoint A exists, that every other same-data obstacle admits such a selection, or that every original pair can be excluded through this criterion.

## Independently reconstructed proof checks

### Lemma 1: true-domain boundary points

A connected component C of the open set Oj is open in R3. If C contains a point of partial D_ell, it contains a ball around that point and hence open material of D_ell by one-sidedness. Thus absence of material points forces C subset G_ell, including exclusion of the other wall itself. Connectedness then places it in a single O_ell component. This is correct. Availability is not inferred merely almost everywhere at a wall point.

### Lemma 2: forced cover and containment leaves

Suppose a point in both true domains belongs to two non-forced components C1,C2. Lemma 1 gives both inclusions and hence C1=C2. This common component is relatively closed in each Oj, and O1,O2 form an open cover of G. Its complement in G is therefore open. It is also open in G. Connectedness forces it to be all of G, contradicting its boundedness. The unique unbounded component of each Oj is justified because the exterior of a large common ball is connected and lies in Oj, and every unbounded component must meet it.

For a non-forced component C, its single opposite component must consequently be forced. This reasoning does not assume a finite number of intersection components, a finite cell graph, or regular boundaries of those components. The finite graph experiment is only a sanity check.

### Lemma 3: physical branch forcing and open-cover sufficiency

On an open piece inside the other original material, only Uj is actually available. The almost-everywhere selection condition and continuity enforce F=Uj pointwise there. Both are analytic on the connected component, so identity continuation fixes the whole component. On each unbounded component the common exterior field instead provides the initial open equality region. These two mechanisms establish FORCE without assuming radiation of the total field.

If forced components of opposite labels overlap, their intersection is open. An overlap inside an original common-fluid component H consequently makes the actual difference vanish throughout H. This proves the stated necessity of MATCH; isolated equality or nodal points of the difference do not suffice. Conversely, MATCH makes the Uj definitions agree on the open cover V1,V2. The glued field is locally exactly one original Helmholtz field, so it is globally smooth and homogeneous. No coefficient smoothing or unexamined interface remains. Uniqueness follows from the forced cover.

### Lemma 4: the separator's actual escape topology

On a connected retained portion K of a disagreement component H, K intersect V1 and K intersect V2 are disjoint relatively open sets covering K. Exactly one label therefore occupies all K. The rejected-label Oj component through K cannot be forced and, by Lemma 1, lies in the selected true domain. Since it is connected and meets H, it lies wholly in H; maximality on both sides identifies it exactly with K.

Its relative boundary in G is nonempty because a bounded proper open component cannot be both open and closed in connected G. At such a boundary point the rejected true domain is unavailable; COVER makes the selected true field available on an entire neighborhood. A one-sided smooth wall chart yields a genuine open old-wall mouth into the rejected obstacle's original material. This is an ordinary fluid continuation for the selected field, not a new material face. Using a flattened half-ball chart makes the local connectedness statement precise.

Finally a point of closure(K) on the selected original wall cannot lie in G: COVER would place it inside the rejected true domain, and relative closedness would then put it in K, a contradiction. Thus closure(K) intersect partial D_selected lies inside closure(A), as claimed.

The resulting route-cut description is conditional on MATCH and the candidate geometry. It is not evidence that the required material trace can be realized. The proof states this limitation.

### Lemma 5: complete trace, including accumulating branch assignments

Because there are only two branch indices, every sequence approaching partial A through G has a subsequence from one Vj; hence S1 union S2 covers the whole wall. Each Uj has bounded derivatives of every order on bounded portions of its closed true domain, using the original smooth physical-wall regularity. Each derivative of the glued F is locally one such derivative and has a common bound.

Near a smooth boundary point of A, a smaller flattened exterior half-neighborhood is locally quasiconvex: any two sufficiently close points can be joined inside a slightly larger half-neighborhood by a path of length bounded by a fixed multiple of their distance. The bound on the next derivative thus makes every derivative of F uniformly Lipschitz there. This supplies unique one-sided limits and compatible smooth boundary jets. This detail validates the author's trace argument even if the sets Vj have infinitely many components or their assignments accumulate near the wall; no regularity of their individual boundaries is needed.

Along sequences in Vj the trace is the actual closed-domain value of Uj. Consequently WALL is exactly the full zero trace condition, including points in both Sj. It does not silently omit a cap or a joining point.

With the normal from material into fluid, the outward fluid normal is its negative. Green's identity for the zero extension therefore gives +partial_nu_A F times the wall delta. The signs in SOURCE-A and SOURCE-DIFF are correct. WALL removes the double-layer value term, while the genuine normal source remains. Compact test support eliminates any infinity boundary term.

On a removed original wall now lying in G, COVER places the other actual field on a full neighborhood. That component is forced by its open intersection with the original material, so F equals that other field there. If the first branch is retained on an adjacent fluid collar, actual analytic equality on the overlap supplies both trace matches. This confirms that the explanation after SOURCE-DIFF does not delete a nonzero original wall source while keeping the old field fixed.

### Main theorem: radiation, incident coefficient and uniqueness

The necessary direction uses only the actual physical selected field and the proved forcing and trace statements. For sufficiency, the constructed F is homogeneous throughout G and zero on all of partial A. Outside a common large ball it equals U1=U2 exactly. Thus F-p equals the original outgoing scattered field there, with the original coefficient-one p; it is homogeneous on G as well. Standard exterior Dirichlet uniqueness identifies it as A's physical solution. The field F itself is never required to be outgoing.

The explicit standard dependencies are interior analyticity/identity continuation, smooth physical-wall regularity, same-far-field equality on the unbounded common exterior, and uniqueness of the smooth exterior Dirichlet problem. The analytic lift proof is correct: multiplying a Helmholtz solution by exp(kt) makes it harmonic in one extra variable. The staged B4 carrying foundations read before this assignment supply the relevant regularity and outgoing uniqueness arguments. No stronger spectral nonresonance, connectivity of either original obstacle, or hidden-pocket field equality is introduced.

## Independent attack results

1. **Almost-everywhere label escape:** fails because the private-material or near-infinity equality is on an open region and continuity/identity continuation enforce the label.
2. **Non-forced component missed by the cover:** fails by the open-and-closed argument. Non-forced components themselves can exist and are correctly retained as containment leaves.
3. **A source on a removed original wall gets dropped:** no such deletion occurs; the other actual field is forced on a whole neighborhood, and SOURCE-DIFF still subtracts the entire original source.
4. **Boundary assignment accumulation destroys WALL:** all-order uniform true-field derivative bounds and the smooth candidate half-neighborhood give unique full traces.
5. **Resonance invalidates an interior DtN step:** no interior DtN inversion or nonresonance assumption is used.
6. **A local separator example is promoted to a physical pair:** HOSTILE_TEST explicitly rejects that inference and identifies nonzero cap traces and the absent radiation/incident data.
7. **The classification secretly excludes the endpoints:** for A=D1, V1=G1, V2=E, so MATCH and WALL hold and the theorem returns U1; the other endpoint is symmetric. This required control case passes.

These are documented unsuccessful attacks on the scoped theorem. They do not establish the original alternatives by consensus or exhaustive search.

## Auxiliary hostile test and diagnostic replay

The angular lifts and their domains were checked directly. With nu=9/2 and t=9theta/pi, the angular phase is pi t/2. The original endpoint lifts (-7,9) and (1,17), and candidate lifts (-3,13), are all odd; their sines are all +1. The radial and angular Laplacian coefficients cancel exactly. A change of lift by 2pi changes the cosine sign because 2pi nu=9pi. Hence the claimed agreement on Q, disagreement on H and the two retained H pieces are correct.

For a material wedge, the low-angle normal is -e_theta and the high-angle normal +e_theta. The stated densities +nu r^(nu-1) exp(ikz) and -nu r^(nu-1) exp(ikz) are therefore correct, including which lifted endpoint represents each physical face. Test functions compactly supported in the ambient annular cylinder see every relative wall and no artificial seam source.

This is strictly a local model. The radial and axial caps required in R3 have nonzero value traces, and the proposed fields do not have the prescribed global plane-plus-outgoing behavior. No cap or radiation repair is supplied. The example validly defeats the overstrong local/topological prohibition, but it is neither an admissible original pair nor a physical separator construction.

The permitted installed Python interpreter replayed the fully read exact_checks.py successfully (exit 0). Parsed output agrees exactly with the author's saved JSON. Across n=3,...,9 the script checks 2373 admissible finite-cycle cover assignments and 1704 non-forced components; these counts and the rational coefficient/wall checks are diagnostics only. It checks sampled integer-phase identities as a sanity test, while the full analytic phase identity is proved directly in the text. No numerical Helmholtz solve or error certificate is claimed. Raw replay and command status are preserved in R1_INDEPENDENT_REPLAY.stdout.json and R1_REPLAY_STATUS.json.

## Scope, first unsupported line and disposition

No unsupported implication was identified inside the frozen conditional theorem. Its substantive physical consequence is that for a separately specified covered geometry A there is no residual arbitrary branch-label choice: geometry forces the field on a global open cover, and disagreement can survive only through the stated containment leaves. The full zero-wall condition remains an independent carrying requirement. This is a reading of the proved candidate, not an additional reviewer theorem.

The first unsupported original-problem arrow is exactly:

    a hypothetical distinct original same-data pair
      -> a new nonendpoint admissible A satisfying COVER, MATCH and WALL,
         or a necessary intrinsic contradiction excluding that original pair.

The theorem neither supplies this arrow nor needs it for its scoped correctness. In particular, excluding all nonendpoint candidates in this selected class would not alone exclude the original endpoints or prove original uniqueness.

No correction is required for the reviewed proof bytes. If used in a later service submission or carrying result, bind these exact bytes or have substantive edits reviewed again. The present finding permits scoped use subject to the project's separate verification gate; it does not inherit C082 acceptance and is not service acceptance itself. Original problem remains UNRESOLVED.

## Reproducibility

Verify R1_INPUT_BINDING.json, read the four bound inputs in full, repeat the arguments above using only their exact hypotheses, and run the recorded installed-interpreter command from this workspace. The local source model must remain labeled auxiliary. Read R1_STATUS.json for the machine-readable review scope and R1_CHECKSUMS.sha256 for this review packet's hashes.
