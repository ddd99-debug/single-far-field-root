# Physical module editorial notes

The owned manuscript files are:

- `manuscript/sections/physical_realization.tex`;
- `manuscript/appendices/torus_operator.tex`;
- `manuscript/appendices/compact_return.tex`.

They contain 19 formal propositions/lemmas/corollaries with proofs, plus the
explicit physical definitions and ordered finite choices. The main section
is reorganized around illumination, feedback, a joint full-function root,
the actual two scattering exteriors, and scaling. Its technical references
point to complete included appendices rather than private reports.

## Interfaces required from the analytic editor

`an:local-section` must supply a continuous selected quadruple for EVERY
small local X_L input: uniformly separated strictly nested real-analytic
central A,B, real c, complete zero traces of g+c·Q+w on both walls, and the
actual outgoing w on the true exterior of A with bounded continuous Cauchy
data on one fixed enclosing sphere. `an:control-loops` must supply the
uniform expansion with the same control convention and the boundary
windings +1 at u=2/25 and −1 at u=9/100. The Q_j vary continuously in one
fixed finite regular-mode span. These were explicitly confirmed by the
parent before the physical draft was written.

The local g is never evaluated at remote tori. Only p, the actual outgoing
w, and c·Q are used remotely. The return equation sets v=T and c=0
simultaneously; local illumination approximation is not called an exact
realization before that root exists.

## E1 elaborations requiring the revision reviewers' attention

1. The explicit logarithmic finite part and concentration calculation are
   written out. The original P1703–1723 contains the needed derivative bound
   and the 1/b concentration; C_TORUS C1–C2 supplies the explicit finite-part
   constant. This does not strengthen diagonal regularity.
2. The original disk flux/jump injectivity proof is retained, together with
   the exact Fourier multiplier already supplied in C_TORUS C4 and
   E_TERMINAL final synthesis §3. The latter makes continuous null-density
   regularity explicit. The operator, function space and fixed positive
   disk radius are unchanged; no nonresonance condition is introduced.
3. The complete integer Y_n formula is displayed from the supplied primary
   formula extract, expanding the series used in P1829. Its uniform
   factorial tail and fixed positive endpoint radius remain essential.
4. The supplied imaginary-sphere coefficient argument is used with
   r*=4L within the prescribed larger 6L ball; the complete norm estimate
   and exact projection tails are kept.
5. The two boundary-avoiding deformations in the frozen degree argument are
   written as one explicit homotopy. Its two boundary inequalities and
   orientation −2 are displayed. The finite physical R is fixed before N.
6. Historical conditional labels are replaced only by explicit references
   to the supplied general local section and control loops, followed by
   the included physical return. Their old scope sentences remain mapped
   to source ranges; they are not silently deleted from the provenance.

All 23 primary source-map blocks, seven exact secondary-provenance rows and
two display-only layout-repair rows are classified E0/E1. The secondary
rows bind the C094-only elaborations to
their actual frozen report/formula-file line ranges. No M1 or newly discovered
carrying issue was identified in this editor's finite revision work. This
is an author/editor assessment, not independent acceptance. If the
assembled analytic section does not meet the stated interfaces, the
affected physical claims must remain conditional; the draft must not be
promoted merely because the frozen audit was positive.

No computational certificate or numerical coordinate set for the final
obstacles was produced here. The proof retains every finite existential
choice and every complete-function endpoint. The lead controls actual
certificate replay, PDF compilation and the two independent revision
reviews. Source/classification CSVs are contributions for the lead to
merge; this role does not edit the global merged ledgers.

## Bounded E0 layout repair after the first assembled build

The lead reported a successful 47-page first build and two overfull
definition displays. Only those displays were split into aligned rows.
The earlier three manuscript files, maps, generator, structural output,
execution log and manifest are preserved in `revisions/pre_layout_v001/`.
`LAYOUT_REVISION_RECEIPT.json` binds the previous and replacement hashes;
`LAYOUT_REVISION.diff` records the exact edits. A token-normalization check
confirms that only alignment, line breaks, whitespace and delimiter/spacing
commands changed. The refreshed maps use the new actual line positions.
The revised assembled build remains the lead's check; this editor does not
claim that its new PDF was compiled or visually inspected here.
