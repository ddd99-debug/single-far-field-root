# stage11r2n — controlled round05 natural report

UTC: 2026-10-14 12:12:49 UTC
Stage: 20261014T075449Z. Execution backend: PHAROS.
Assignment: actual spatial vorticity and the complete canonical source.
Status: AUTHOR_UNVERIFIED / CHECKPOINT. General N/X/CB/SC OPEN.
This is a bounded author return for main-controlled continuation, not
whole-stage closure or an automatic next round.

## Work completed

One complete statement/proof/source comparison is saved in
stages/20261014T075449Z/authors/N/round05/. The proof has 680-plus lines;
its scope and hypotheses are stated in full. FIRST_FORMULA.md is the
real early factor-and-source calculation, preserved before the proof.
Full statement/proof versions 01 and 02 are preserved, and the current
files equal version 02. The frozen N04 object was not edited or reviewed
again; only its carrying source entrance was read and reconstructed
internally for this distinct calculation.

The actual simple outer divisor of accepted e1a550f65eb9c368 has

    curl beta_e -> (-nu_+ cross grad_Gamma arg b_0)dS
                     +pi sign(gamma) tau_c dH1|Z_c.

The proof pays the full nonconstant unit b, real root displacement,
metric conversion, fixed cutoffs, uniform variation, and all error
moments. The coefficient pi is restricted to the actual simple-divisor
and |gamma|>0 patch. No global critical-vorticity classification is
asserted or borrowed from the amplitude measure.

For the SAME canonical w=R_-^out(a Q_a p), the complete source identities
include the outer t_a bar r delta term in div C0 and no curl wall delta.
Both Hodge terms have explicitly calculated original-source test loads.
Their sum is

    h_e=epsilon^2 J.grad S/[U(S+epsilon^2)^2]
                      -2i a bar(vartheta) S/(S+epsilon^2).

The regulator remainder tends to zero against every fixed H1 function,
with a uniform all-H1 bound proved from the accepted amplitude
regularization. Hence the WHOLE scalar pairing, including all unresolved
critical strata, is exactly

    lim [int A_w.omega_e-int V_w div beta_e]
           =-2i (Q_a p,Q_a R_-^in(a vartheta))_a.

On the actual critical patch the longitudinal scalar contains the SAME
half-line and regular-wall pairing, with every cutoff correction. This
shows the full Hodge equality is a dependent forced Green row, not a
new annihilation equation.

The further original-source comparison requested after that dependence
was actually executed. The line coefficient equals

    (Q_a p,Q_a conjugate(R_-^out h_lambda))_a,
    h_lambda=2grad bar U.curl N(lambda tau_c dH1).

The source h_lambda is bounded because grad U vanishes on the actual
critical wall curve, and its coefficient is bounded by
C delta_a ||lambda||_infinity. The proof uses the canonical response
throughout, not a freely chosen trace.

A second exact comparison proves

    ||Q_a R_-^in(a vartheta)||_a>0.

On an actual noncritical inner-wall phase box, the incoming dual source
is nQ|grad theta|^2!=0. Phase-plus-resonance membership and its zero
inner trace would instead force the response to equal a homogeneous
shell eigenfield on that whole box, contradicting its forced PDE.
Thus canonical source orthogonality cannot delete that dual response
by subspace membership. The scalar correlation with the prescribed
Q_a p still has no established sign or vanishing value.

## Published evidence and exact binding

- Whole proof attempt: GM 4257d8ebcbfd9a8f, status unverified, fact_id null.
  Its COMPLETE current statement, proof and source comparison were
  published together. Native gm_get returned exactly the same evidence
  string (47491 characters). GM_BINDING.json, GM_RECEIPT.json,
  GM_READBACK.json and GM_EVIDENCE.md preserve this binding.
- Concrete route limit: GM d201945bfb4b986e, kind dead_end, explicitly
  author-level and linked to the whole proof. It does not claim the
  uniqueness problem is refuted.
- Statement SHA256:
  06d00face4f4f546ef7887c1a89d478151343677464fb8e4f4c7d062306d2024
- Proof SHA256:
  92f8805c6dcc848c3562b01486d1f6bf92ca24c57b168b60203e99467798e50d
- Source comparison SHA256:
  ea98ed20f2bb049ad0720f0c6239f137ccfcbe3ca3322b0aa403877f77295b9a
- Early formula SHA256:
  21e313fd602c2b63c3a31338c42b035b28e86aa81f83f92720b1ad500880002d

Accepted inputs used at their stated interfaces: a47c11bc04d476f2,
ccec61f8b1a236b2, 2abf707933a28273 and e1a550f65eb9c368.
SOURCE_READINGS.md states exactly which proof sections were freshly
read and which long unrelated sections were not reread. There is no
new external theorem import. MAIN19 and N04 remain exposed author
material, not accepted predecessors.

## Route assessment and recommendation

Continue: uncertain.

The actual half-line calculation and the complete Hodge/source
factorization are finished at author level. Repeating them, deleting
the longitudinal term, or moving source orthogonality through the
resolvent will not supply a new opposite-source bound. The nonzero
projected dual response is a precise obstruction to that proposed
implementation, not an exclusion of an original pair.

The next potentially useful step is an independent original-source
estimate on (Q_a p,Q_a R_-^in(a vartheta))_a or its full-boundary
representation. A nonzero dual representer alone is insufficient:
one must control its correlation with THIS plane residual and retain
all outer response, wall, cutoff and other critical terms. Main may
instead redirect to a mechanism that supplies such a restriction.
No canonical nonradiation, opposite inner-plane return, or N exclusion
has been proved by this round.

## Operational and review status

Zero fact_submit authority; zero native theorem calls. No new fact_id.
No independent review or formalization; all new mathematics remains
AUTHOR_UNVERIFIED. No child/helper, computation, private-memory read or
write, Git action, new measurement, physical-pair/parameter/root/radius
search, or original-field PDE continuation through material occurred.
All new public files are in the current N/round05 directory, apart from
this mandatory report and the native global-memory entries. No Goal,
account, model, activation clock, or actor lifecycle was changed.
The natural return is earlier than the 13:15UTC guidance because this
specific complete calculation and additional source comparison are
ready; it does not close the protected N seat or the active stage.

