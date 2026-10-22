# Literal change note from the preserved a15 packet

Worker stage11a, round16. Status AUTHOR_UNVERIFIED.
Baseline: GM 803799a7ddf6fe32 and
results/launch-20261021/N_ONE_BODY_CAPACITY_FULL_FIBER/.
The original packet is unchanged. Exact copies of all eight published
files are in sources/a15/. EXACT_DIFF.patch is the literal unified diff
of old versus new STATEMENT.md and PROOF.md; it is not a mathematical
verification.

1. STATEMENT replaces everywhere nonvanishing of \(U_0\) by (W):
every connected component of \(\{U_0\ne0\}\subset G_0\) is unbounded.
The second eigenvalue condition is separated into an optional addition.
The first conclusion leaves precisely \(\overline B\Subset D\);
the second gives the singleton fiber when the gap is supplied.

2. PROOF §1, the response/capacity spaces and full outgoing load, and
§§3–4, all-competitor confinement and full one-sided restriction, are
reproduced unchanged. §2's original complete spectral proof is unchanged
except for an explicit sentence restricting it to the extra gap.

3. §5.1 replaces pointwise reference nonvanishing by a fully written
real-analytic zero-volume argument. The original support-volume,
material-error and unnormalized mass inequalities remain.
This zero-volume argument is not a topology or source-removability claim.

4. §5.2 identifies the binary mask on \(Q\setminus Z_0\), assigns a
representative on \(Z_0\), and explicitly accounts for the ENTIRE
gradient in \(L^2\). Material-side field/gradient zero and positive
exterior mass are made explicit. Neither a gradient defect nor a
distributional source is removed.

5. §5.3 defines \(w/U_0\) only on the nonzero exterior, proves
componentwise constants and complete component selection, and uses
each component's unboundedness plus compact support. It never
propagates a reciprocal through a zero. Countability of open
components closes the a.e. conclusion.

6. §§6–7 remove the invocation and threshold of accepted
0ba9435267191a4a under the now weaker assumption. Its stronger
statement remains accurately attributed for comparison.
The full independent smaller-competitor proof is retained and
explicitly conditional on the second-spectrum gap. Both conclusions
have their own quantified positive radius.

7. STATEMENT appends the exact complete C139 P1/P2 premises and a
fixed-sphere capacity corollary. PROOF §8 incorporates b7 §§1–5
in full as internal mathematics. Section/equation references are
renumbered; \(O_0\) becomes \(\mathcal O_0\), the reference ball is
\(A_0\), and the local far radius becomes \(R_{\rm far}\) to avoid
rebinding the fixed ambient \(R\). The previous b7 §6 prospective
interface discussion is replaced by the completed actual application
in §8.6. The original four b7 files remain exact in sources/b7/.

8. RESULT and SOURCE_SCOPE are rewritten around this completed
integrated object, its two native dependencies, exact source/read
boundaries, and actual C139 review binding. EXTERNAL_REFS preserves
the CHHMB identity and distinguishes this round's primary-text reading
from a15's earlier search. No historical statement, proof, review,
GM entry or fact is edited.

The change does not claim all-frequency control of the smaller branch,
a uniform spherical radius, moving-field nonvanishing, general CB,
or a new reference geometry/certificate.

