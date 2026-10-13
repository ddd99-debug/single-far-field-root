# Sole-review rejection and exact unsubmitted repair

The sole native call returned accepted=false, verdict="wrong".
There is one critical error and no listed gaps. No fact was written.

The omitted condition is in the abstract monodromy statement:
periodic coefficients do not imply a periodic solution. For
A''-A'=0 and A(s)=1+i exp(s), the real constant coefficients are
periodic with every L>0, but
W(s)=exp(s)[[0,1],[-1,0]], so W(L)=exp(L)W(0) differs from W(0).
This is the verifier's explicit counterexample. The submitted proof
Section 8 already says "Periodic coefficients and actual periodic Y";
the abstract statement did not impose periodicity on Y.

The repaired full statement replaces exactly this one paragraph:
"If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve."

The proof is byte-for-byte the submitted canonical proof, and all
other statement content, predecessors and external_refs are unchanged.
REPAIRED_PAYLOAD_NOT_SUBMITTED.json carries the complete repaired
statement and full proof. It has NOT been submitted or accepted.
The original STATEMENT.md, PROOF.md, PAYLOAD.json, source finding
5135aacd7f60973e and native terminal response remain immutable.

The verifier's summary reports that the other carrying arguments
check out, but the complete verdict is wrong. No part of this result
has been promoted to the fact graph, and no partial acceptance is
inferred from that summary. General uniqueness remains open.

TASK.md explicitly authorized one call and says no retry or second
call without a later main decision. That allocation is exhausted.
No resubmission, automatic next round or extra research is performed.
Recommended next action: main reviews this exact correction and,
if desired, authorizes a fresh whole-payload native review.

