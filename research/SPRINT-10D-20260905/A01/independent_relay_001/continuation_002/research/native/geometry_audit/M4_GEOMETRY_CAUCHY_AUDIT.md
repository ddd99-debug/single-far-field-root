# Independent comparison with frozen M4

RH_MODE=RETHLAS_ONLY. This helper reconstructed the geometry and Cauchy
arguments before reading the M4 candidate. This comparison is scoped to
those arguments and their interface with the affine counting step; it is
not a native verification or an independent authoring of that counting
argument. No candidate file was edited.

The examined files are
`../candidates/M4_trace_count_v1/statement.md`, SHA256
`c0fd589f1c5b704ff931441bda125ecfcdb60451d6093a26a011bdbf7c003c78`,
and `../candidates/M4_trace_count_v1/blueprint.md`, SHA256
`00f65fa60dfcf144933629954f8d3d3915f496336e048a2a34fcc45a96736a86`.

No concrete mismatch or unsupported implication was found in the assigned
parts:

1. The geometry lemma uses connectedness of each individual exterior and
   regular openness, exactly the hypotheses needed by the independent
   proof. It includes empty and disconnected obstacles. It makes no claim
   that the pair's common exterior is connected.
2. The support inclusion follows by analytic continuation on a ball
   avoiding the finitely many basis boundaries. The regular-patch lemma
   removes only relative frontiers and claims an open subpatch, avoiding
   the false assertion of all-point regularity at fat-Cantor contact.
3. The Cauchy proof glues zero across a smooth patch using both zero
   traces. Interior harmonic regularity then supplies analyticity. The
   reasoning does not assume an analytic obstacle boundary or put the
   outgoing total field in global H^1.
4. Both derivatives use the same chosen normal. Physical extensions
   satisfy the quadratic and cubic products for the stated local reasons.
   The affine-piece hypothesis imposes them for every coefficient point
   of the piece and every point of every regular patch. These are exactly
   the strong quantifiers used to conclude w_E=0 and B=0 on an open patch.
5. Shrinking to A!=0 before or after finite-frontier extraction is valid:
   the extraction works inside any nonempty open candidate patch.
6. Normalization compares each member with the finite basis outside a
   member-dependent ball. It does not require a uniform ball containing
   the entire family.

The final proof's sentence about a nonempty open difference of distinct
regular-open domains can be made explicit without a new assumption:
if D is not contained in E=int(cl E), the open set D cannot be contained
in cl E, so D minus cl E is nonempty and open. Otherwise interchange
D,E. Equality of the two zero extensions would make the other physical
field zero on that exterior open set, a contradiction. Thus counting
coefficient vectors counts obstacles. This is an expansion, not a flaw.

The finite-dimensional-span premise remains conditional. This comparison
does not establish it or derive unrestricted uniqueness. The independent
proof and hostile tests are in `GEOMETRY_CAUCHY_PROOF.md`.
