# R1 addendum: complete corrected submission02_shifted

Terminal verdict: PROVED

This verdict is the independent informal mathematical finding of R1 for the exact corrected statement and complete integrated proof identified below. The revised boundary-intersection and positive-overlap assertions are true; the normalization correction is correct; the complete all-scale exclusion and affine matching argument remain valid. No first unsupported implication or remaining false mathematical assertion was found in the operative revised statement/proof. This is not service verification or a conclusion about general CB/SC uniqueness.

## Identity, immutable history, and exposure disclosure

Same NONAUTHOR R1 context; requested gpt-6-astra / ultra, fork none; backend UNKNOWN; RH_MODE=AUDIT_RH. No runtime identity attestation is claimed. No nested agent, other model, verifier, Goal, Git, Device-B, outside-workspace, service, account, or installation action was taken. No shared memory search or other reviewer report/directory was read. No request remains pending.

The required REPAIR_DIFF.md unexpectedly disclosed lead metadata containing the two original reviewer disposition labels. I encountered that metadata while performing the explicitly requested complete diff read. My original independent reconstruction and original report predate this disclosure. I did not inspect the other review, did not use either label as mathematical evidence, and do **not** claim this addendum is blind to the disclosed metadata. The exposure is limited to those packet metadata labels. The mathematical assessment below rests on the exact revised text, a complete byte-difference reconstruction, and R1's own derivation and exact algebra. This limitation is also recorded in the append-only R1 memory event and the v2 audit output.

The first report and all files bound by its original binding are unchanged. Their prior disposition remains historical and is not rewritten. In particular:

| Original R1 artifact | Preserved SHA256 |
|---|---|
| REVIEW.md | 0e989c78d94530f938ec8eb2928af9a69eae552ca8be0ca472443c995458c009 |
| BINDING.json | bf217a551edb8c7b7b7d0fe784c76c58fc5e72a9764db2000f795eec394eac64 |
| CHECKSUMS.sha256 | b37a637c822d8b9f00b83b9d81a6843f18a4bf10c3dd6bcd421a07aa128bd1c3 |

All new artifacts are confined to this v2 subdirectory and role-tagged append-only native memory. The v2 binding is separate from the original binding.

## Exact revised object and complete byte audit

Packet: results/c018_topology/T002/evidence/submission02_shifted/.

| Entry | Bytes | SHA256 |
|---|---:|---|
| STATEMENT.md | 2523 | b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d |
| PROOF.md | 79417 | e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841 |
| REQUEST.json | 84044 | c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049 |
| REPAIR_DIFF.json | 3661 | c1ae105e02a7e226a9628a5580ff641c6a7ce03b0d958ee8571bd7ffe7f5aaec |
| REPAIR_DIFF.md | 2647 | 9ba8fc92c7e75f1f2b1a76cb336588bc6cc0e20b523540fb7886c022f90d3de8 |
| C033_COMPLETE_SOURCE.md | 20691 | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c |

READ_HASHES_V2.json records the exact complete bytes, sizes, and hashes of every file read from both permitted packets and the original R1 artifacts. I checked all packet binding entries and all checksum entries against actual file contents, not just against the supplied hash strings.

The independently written audit_v2.js defines five explicit expected replacements and applies them to the **complete original statement and proof in memory**. Every old span occurs exactly once in its designated file. The resulting UTF-8 buffers equal the complete corrected files byte for byte. Thus there are no unreported line-ending, trailing-text, source, formula, hypothesis, or scope changes in either operative file. The five replacements consist of:

1. The target geometry paragraph in STATEMENT.md, line 15.
2. The identical target paragraph repeated in PROOF.md, line 1340.
3. The geometry lemma statement in PROOF.md, line 107.
4. The far-field normalization sentence in PROOF.md, line 11.
5. The source-restatement disclosure in PROOF.md, line 7.

REPAIR_DIFF.json's entire edit array equals these independently specified replacements. Every before/after quotation in REPAIR_DIFF.md matches the same complete list. The historical metadata paragraph is recorded as metadata, not evidence. The diff's old/new hash and size entries were checked against the real old/new files.

The only changed pre-existing packet files are STATEMENT.md, PROOF.md, REQUEST.json, BINDING.json, and CHECKSUMS.sha256. The only new files are the two repair-diff records. Nothing was deleted. Every other file, including the entire author source tree and complete C033 source, is byte-identical between packets. The request has exactly the keys statement and proof; their strings equal the complete revised files. The final theorem's statement reproduces the complete revised STATEMENT.md, with no dropped hypotheses or clauses.

Large exact section bindings additionally confirm the complete mathematical text preserved within the proof:

| Unchanged integrated section | Bytes | SHA256 |
|---|---:|---|
| Full finite-order lemma | 5180 | 5e1f4c53f2b23b82cde50842b2763cbaddb674ec9d4acc90260cad86b90c088e |
| R2 through complete matching | 27842 | e1af9b34b8bcdd9b4f4ecc3e07a044534aecb49d0ebd5ae7f1a4ef61611e04ca |
| All exact computation source and outputs | 34844 | 4e1e73161034c2fa8037e92e9b69178999ad462bf06bc1156472ff9a2f2ae2d7 |

This is a complete content comparison, not acceptance inferred from a label or hash alone. The mathematical obligations of the changed and unchanged text are assessed next.

## Revised geometry is true with the original quantifiers

The corrected assertion concerns the boundaries, while positively asserting overlap of the open materials. For every finite a>0, tau in [1/40,1/20], and smooth real eta supported in {|omega1|>=1/4} with norm at most 1/10, put t=|omega1|. Then

\[
1-t+t^2/2\ge1/2,\quad
0\le\omega_1^2(1-\omega_1^2)\le1/4,\quad
|\omega_1^2\omega_2\omega_3|\le1/8.
\]

The lower bound is consequently

\[
\rho_\pm/a\ge1/2-(2/5)(1/4)-(1/20)(1/8)-1/10=47/160.
\]

The upper bound 417/160<3 remains valid. If |x|<47a/160, then its radius is strictly below either profile; the origin is included explicitly. Hence

\[
B_{47a/160}(0)\subset D_+\cap D_-.
\]

There is no strict-versus-nonstrict endpoint problem: the claimed ball is open. This proves the added positive-overlap clause at every allowed parameter value, without a derivative bound on eta.

The radius difference divided by a is 2omega1+eta(omega)-eta(R omega). In |omega1|<1/4 the error is zero; elsewhere its absolute value is at most 1/5<2|omega1|. Thus the difference vanishes exactly on omega1=0. On that equator both radii equal a. Radial uniqueness then proves the corrected boundary equality

\[
\partial D_+\cap\partial D_-=
\{x_1=0,\ x_2^2+x_3^2=a^2\}.
\]

The normal vectors there are (omega-e1)/sqrt(2) and (omega+e1)/sqrt(2), so their angle is pi/2. The two assertions about boundary intersection and material overlap are compatible and now unambiguous in all three operative occurrences.

Positivity and smoothness give embedded spherical walls and one-sided materials; radial contraction proves path and simple connectivity. Radial escape proves the connectivity of each own exterior and of the entire common fluid r>max(rho+,rho-). The two opposite witnesses are still actual points of one material outside the other's closure: the pole radii lie in [2.4a,2.6a] and [0.4a,0.6a]. Thus nonnesting, no shared relatively open wall, complete fluid connectivity, and the entire SC/CB geometry follow with the same quantifiers. Positive overlap was already a geometric fact of this family; stating it does not alter any PDE domain or introduce a new surrogate object.

The immutable historical author_sources/PROOF.md retains its original abbreviated lemma wording, as expected for a preserved source snapshot. Its operative replacement is explicit in the integrated revised proof. The included author_sources/STATEMENT.md already specifies boundary intersection correctly. No historical abbreviated assertion is adopted as a material-intersection premise in this review or the revised carrying proof.

## Corrected normalization and exact dependency scope

For the outgoing expansion a_lm*h_l^(1)(kr)*Y_lm, the asymptotic h_l^(1)(kr)=(-i)^(l+1)e^(ikr)/(kr)+O(r^-2) gives the coefficient (-i)^(l+1)a_lm/k multiplying e^(ikr)/r. Since the frozen physical convention is s=e^(ikr)f/(4pi r)+O(r^-2), the corresponding coefficient of f is exactly 4pi*(-i)^(l+1)a_lm/k. The revised sentence states both quantities correctly. Multiplication by this nonzero constant does not change the all-mode zero-far-field implication. Neither the incident plane nor the total/scattered-field distinction is renormalized.

The source-restatement notice correctly identifies the sole edited sentence in the elementary PDE context. The complete original C033 source is unchanged. The actual imported lemma—local:C033/phase070, Lemma1, no arXiv identifier—has unchanged statement and proof: a nonzero real Helmholtz solution smooth up to and zero on a C-infinity one-sided graph has some nonzero finite-order derivative at every boundary point, with no uniform order asserted.

The independent signed-frequency reconstruction from the original review continues to apply without a changed premise. Specifically, the graph boundary term in sI' is +B, with B=integral(X dot nu)|grad v|^2 w^2; moving the center by Ar^2 toward the fluid gives B>=0. Cauchy--Schwarz yields frequency monotonicity, the exact shifted-weight comparisons give a dyadic doubling bound with factors 1+O(r), and the convergent product gives a finite-power lower bound. Flat one-sided jets contradict that bound. The harmonic lift e^(kt)u in four dimensions proves the Helmholtz version. The normalization correction does not enter this argument.

No broader C033 exposed-contact claim or historical verdict is a premise. The original C033 normalization wording remains only in its unchanged provenance copy; the current convention is explicitly corrected in the integrated argument. C096's all-mode and energy-relation principles are reconstructed in the integrated proof itself; no additional historical theorem is imported merely by name or status.

## Complete continued proof reconstruction

The complete revised hypotheses remain k>0, d in S2, the coefficient-one p=exp(ik*d.x), the same reflection preserving p, all finite a>0, every real tau in the full interval, and every allowed smooth real eta. No pointwise order, eigenvalue, symmetry, smallness-in-ka, or mode-truncation assumption has been added. The optional no-axis claim remains restricted to eta=0.

Reflection covariance follows by exterior uniqueness on the actual reflected geometry. Equal full far fields would imply equal fields on the connected common fluid by the complete outgoing spherical expansion and interior continuation. Every seam jet is even in X by differentiated equality on the real common wedge and smooth own-side limits. This uses neither a physical PDE extension through a solid nor values of a field in its own excluded material. Nonvanishing of Re U follows from the unchanged coefficient-one incident plane along (2pi n/k)d. The finite-order lemma therefore guarantees a globally least nonzero transverse coefficient function. It does not force constant pointwise vanishing order. Even harmonicity and the tangent-wall trace give N=2 mod 4, N>=2, with a smooth complex periodic A that is not identically zero.

I reassessed the whole five-jet recurrence in that same scope. The coordinate transformation remains

\[
\Delta_{XT}W+[\lambda+(1+T)^{-2}(\partial_\psi^2+1/4)]W=0,
\quad W=\sqrt{1+T}\,U,\quad\lambda=(ka)^2.
\]

All wall coefficients, the general-b calculation, and the free harmonic terms are unchanged. My own independent reconstruct.js, SHA256 bbc2b77e52c1aa28eacb816223f62aa69b7bfdedf87487a23e72f7c084e86541, was rerun without modification, author imports, or sampled interpolation. It differentiates in z=T+iX,w=T-iX with Delta=4*d_z*d_w, retains the complete even harmonic freedom at every degree, and derives the wall trace using exact Gaussian rational binomial arithmetic. B1,B2,B3 are fixed by nonzero tangent traces -2,-4,-4; B4 remains free with zero tangent trace and cannot cancel the first compatibility.

With M=(N+1)(N+3), the independently derived condition is still

\[
b(1+2b)A''-(N+1)(1+4b)b'A'+[\lambda(1-b+2b^2)+V_N]A=0,
\]

\[
V_N=-M/8+b/4+(N+2)^2b^2/2-5Mb^3-2Mb^4
+(N^2-1)(b')^2/2-(N+1)(1+4b)b''/2.
\]

In particular b'' remains independent in the derivation. The actual shifted relation b''=-4(b+2/5) is not confused with the unshifted relation. The derivative variables are not artificially discarded. The N=2 endpoint, including the repeated complex monomial corresponding to H0, remains covered.

The denominator argument remains exact for every order: only N+1,N+2,N+3 occur; the twice-integrated term uses N+1 then N+2; B3 is never inverted again. Therefore the common denominator divides Q=(N+1)(N+2)(N+3). Wall substitution across j degrees has binomial degree at most j, so the Q-cleared final polynomial has degree at most 7. My direct symbolic computation actually obtains degree 4 after simplification. Its residual minus N(N+2) times the displayed operator is exactly zero in the full polynomial ring. All divisions have zero exact remainder. The v2 raw output equals the original independent raw output, and this establishes continued validity of the same algebra under the demonstrably unchanged geometry and PDE, not acceptance inherited from an old verdict. The packet's thirteen checks are consequently legitimate as an additional identity certificate; they never truncate physical modes.

For actual b=-2/5+tau*cos(psi)*sin(psi), the unchanged inequalities give a0=b(1+2b)<0, c=1-b+2b^2>1, and

\[
V_N\ge347(N+1)(N+3)/2048-23/640-7(N+1)/200>12/5.
\]

The last strict inequality follows by writing n=N-2>=0 and obtaining positive coefficients plus constant 12/5+29/51200. The positive periodic weight mu=(-a0)^(-(N+2)) turns the equation into the exact complex energy identity

\[
0=\int(-\mu a_0)|A'|^2+\int\mu(\lambda c+V_N)|A|^2,
\]

which is impossible for nonzero A. This excludes equal actual full far fields at all scales. Arbitrary eta derivatives away from the collar cannot alter any step, because eta vanishes on the entire open collar; no small-field or uniform stability estimate is asserted.

The same rerun independently rechecks the eta=0 moment calculation. The exact T23 polynomial is positive throughout the tau interval, and both centered e1-versus-transverse moment gaps have the positive rational lower bounds recorded in the original independent report and current raw output. The symmetry fixes the centroid and diagonalizes the covariance in the stated frame. Three distinct centered eigenvalues rule out any continuous axis-rotation group for each eta=0 body, including axes not initially presumed to pass through the origin. This optional claim remains supported.

Finally, I checked the complete actual-domain and resonance argument against the revised geometry. Common fluid and difference lobes have the same radial formulas. U- is used on the plus difference lobe and U+ on the minus one; both actual zero faces are kept. The Lipschitz lobe restrictions include all Dirichlet eigenspaces. The sphere at 3a remains entirely in fluid. The interior Cauchy relations are defined by H1 weak fields and conormals, include every zero-outer-trace Dirichlet kernel, and use no Dirichlet inverse. The outgoing exterior DtN uses every spherical harmonic and nonzero real-positive Hankel denominator. The forcing is still precisely

\[
b_p=(\partial_r-\Lambda_{out})p,
\qquad (b_p)_{lm}=-4\pi i^{l+1}\overline{Y_{lm}(d)}/[kR_0^2h_l(kR_0)].
\]

This is consistent with the corrected normalization. Common trace and conormal produce H1_loc gluing across the sphere, with opposite interface normals cancelling the weak distributional flux. Exterior uniqueness identifies the glued fields as the actual physical fields. Conversely equal data supply those traces. Thus nonempty full affine matching is equivalent to equal full far fields, including every interior resonance, and the energy contradiction makes the matching set empty. No kernel is removed; a difference with zero trace and conormal extends by zero and vanishes by continuation. H1 on each bounded annulus and H1_loc for the unbounded total field have their usual distinct scopes.

## Conclusion, limitations, and reproduction

The exact revised target has been fully assessed, with the corrected clauses proved and the entire dependency chain, jet identity, energy, geometry controls, moment assertion, and original-plane matching checked for continued applicability. The first original error is repaired in all operative occurrences. The incidental far-field normalization ambiguity is also repaired explicitly and correctly. There is no first unsupported implication identified in this corrected scoped result.

The metadata exposure does limit any claim of addendum blindness, as disclosed above. It does not supply a premise of this mathematical finding. No service result exists or is claimed here. General CB/SC uniqueness, construction of an equal-data pair, global novelty, formalization, and root-level acceptance/archiving remain outside the conclusion. Later edits would require their own binding and assessment.

Reproduce from the generation workspace with the existing Node executable:

```text
node results/c018_topology/T002/reviewers/R1/v2/audit_v2.js
```

This checks the complete packet and diff, verifies preservation of the original R1 artifacts, and reruns the unchanged independent symbolic reconstruction. Saved audit_v2.stdout.json records every check and full read manifest; audit_v2.stderr.txt is empty. The independent rerun is in reconstruct_v2.stdout.json, with empty reconstruct_v2.stderr.txt. Node exited zero. The v2 BINDING.json and CHECKSUMS.sha256 bind these exact new review artifacts without altering the original binding or checksums. No pending requests remain.
