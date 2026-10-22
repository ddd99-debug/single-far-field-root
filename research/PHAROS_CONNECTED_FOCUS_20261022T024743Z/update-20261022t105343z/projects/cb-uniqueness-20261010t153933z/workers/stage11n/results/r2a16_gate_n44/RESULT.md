# Whole R2A16 native result — rejected

execution_backend: PHAROS. Worker stage11n, continuation round44.
Status: **WHOLE_NATIVE_REJECTED — no fact and no accepted fragment.**
Source: 58d4591043c22a62.
Run: 20261022T080054Z_4f01f5c85aea.
Native verification entry: 5f04d18d9ca763ee.
Exactly one fact_submit; verdict wrong, 1 critical error, 0 gaps.
No retry, repair, alternative theorem or automatic successor.

## What was submitted

The ENTIRE original S.md and P.md of the R2A16 moving local Gevrey
input theorem, unchanged. All four conclusions and every limitation
were retained: independent graph ball at one fixed actual finite CB
body; actual conormal; complete nonhomogeneous outgoing DtN with
remote H1/2 trace dependence; complete separated Green/FF4 kernels
and observer derivatives; and actual real q inverse, metric, physical
area density transport and division with positive output widths.

The complete full inverse K*, fixed s>1 and input widths, real/complex
gaps and chart margins remain. This is not an h-uniform, paid
target/scalar-control, quadratic carrier, self-map, iteration or
complete second-zero-wall theorem. It gives no original CB pair.

Request metadata and the actual mathematical text both identify
710f3a7e2925744b, 9c6765dbbdd8695f and edce6d1507222d53. The only new
external reference is the exact Murthy 1961 paper, with its actual
theorem/recurrence locations, primary source and reading/grounding
scope. REQUEST.json preserves all metadata.

Fresh source GM evidence equals WHOLE.md exactly. All five original
files were individually bound. The actual verifier user payload
contains the entire submitted S/P exactly, including their single
terminal LFs. Native response, verification.json, and the fresh
verification GM entry agree on the full report and verdict.

Statement SHA256:
4f01f5c85aea1faa5c9d4fa7cd3cb3a8b183171e84d89da21aa725d5307f37ed

Proof SHA256:
a305fb32a4e6dc36f7f31904b9a2ac8b3427ace01bf6371904d639375b949a39

Request SHA256:
a6747487eb312189012950df8f32d4e5eac13b9866591fac7a4444f1158aa05a

## Entire native terminal diagnostic

The following is the complete native diagnostic, not only its verdict.
The repair suggestions are the verifier's advice; no repair has been
performed or verified in this round.

```json
{
  "verification_report": {
    "summary": "Sequential review of P.0–P.8 found one critical quantitative error: equation (14) is false for the stated vector norm, leaving the subsequent vector/matrix norm budgets unjustified. This does not refute the qualitative local Gevrey conclusions. The three native citations fit their used scopes and contain no inherited P3 narrowing premise. Following the required arXiv search, the cited theorem and recursions were verified against [Murthy's original paper, pp.359–370](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0.pdf).",
    "critical_errors": [
      {
        "location": "P.1, equation (14); subsequent applications in P.7, equations (70) and (73)",
        "issue": "The conversion from a Frechet-derivative pair measured in induced ell^1 norms to the specified sum of component Gevrey norms loses an output-dimension factor. For a concrete counterexample, take V=(-1,1) and v(x)=((1+x)/2,(1-x)/2). Its pointwise ell^1 norm is 1, its first derivative has induced ell^1 norm 1, and every higher derivative vanishes. Thus it has pair (A,B)=(1,1) for every s>1 under the stated pair definition. However, the sum of its component Gevrey norms is 2+r. At r=1/4 this is 9/4, whereas (14) asserts the upper bound (1-r)^(-1)=4/3. The error is interchanging a supremum of a component sum with a sum of component suprema. In particular, the tensor estimate (69) does not yield the advertised C_Z=4A_Z by the stated application of (14), and the analogous vector/matrix budgets in (73) have the same defect. A stronger componentwise definition of pairs would require corresponding changes to the preceding derivations."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Retain the induced tensor-norm definition and replace (14) by |v|_{s,r} <= m A(1-Br)^(-d) for an m-component output; for matrices, a safe factor is the number of scalar entries. Propagate these factors through every conversion to the required component-summed norms. For example, the current inverse pair safely gives C_Z=8A_Z at the width in (70), and (73) gives 4m_i A_i for an m_i-component object on the two-dimensional domain. Alternatively, redefine pairs using sums of component supremum bounds and rederive the inverse and calculus constants consistently. Update the complete explicit transport budget after making this correction."
}
```

## Implication and recommended next step

The critical issue is the distinction between the supremum of an
ell1 component sum and the sum of component suprema. It invalidates
the advertised conversion and the dependent explicit vector/matrix
budgets in this complete submitted proof. The native report expressly
does not refute the qualitative local Gevrey conclusions, but that
qualification accepts no portion of the theorem.

My whole-object preflight and sub62's earlier advice did not catch
this error. Both remain historical opinions; the native rejection is
the controlling correctness outcome. The existing accepted native
predecessors and be009316fe50f7a8 are not changed.

Route worth continuing: **yes**, for a separately assigned correction
of this same complete object's norm convention and every dependent
budget, followed by full review if main authorizes it. The verifier
proposes an output-dimension factor or a consistently stronger pair
definition. Its suggestions must be propagated through the entire
inverse/metric/transport calculation; they are not an accepted patch.
Main retains all successor and gate decisions. R2A17 and other
downstream tasks receive no accepted input from this round.

## Preservation and actual reading boundary

Packet: workers/stage11n/results/r2a16_gate_n44/.
REQUEST.json, SUBMITTED_S.md, SUBMITTED_P.md, source copies and full
fresh source/predecessor objects are preserved there. NATIVE_RESPONSE.json
is the exact tool-return object; VERIFICATION_TERMINAL.json is the
original native terminal file copied unchanged.

VERIFY_LOG_FULL.md is the byte-identical 9,435-line, 542,455-byte
native log. SHA256:
ccb7096d28f8a3925f901d53fda5db0a7c0cafaf45fb07f513beed89b23f7cbe

The entire terminal diagnostic and final log section were personally
read, as was the log header. The actual user payload was extracted and
bound by exact string comparisons. The entire raw 9,435-line execution
log was preserved but was NOT personally read in full. See
READING_SCOPE.md and ACTUAL_PAYLOAD_AND_TERMINAL_BINDING.json.

The native log identifies OpenAI Codex v0.153.4 and the existing
gpt-6-astra/max verifier configuration. No model or account was changed.
A read-only pharos --version attempt exposed no package version; the
worker-scope rejection of CLI status was respected without bypass.
Neither probe started a gate or modified project state.

No mathematical computation, helpers, extra gates, source edits,
sibling-private-memory access, root strategy/fact edits, external
message/upload, Git action, model/account/Goal change or 2D action.
The required natural report is the terminal deliverable of this round.

