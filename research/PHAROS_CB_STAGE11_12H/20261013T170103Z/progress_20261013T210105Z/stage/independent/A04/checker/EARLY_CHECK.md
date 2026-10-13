# Early concrete check — saved 2026-10-13T20:20:37.923 UTC

Advice only. Checker sub42. The live fact_get(49bf9327e2f93d1d,
with_proof=true, project=cb-uniqueness-20261010t153933z) returned only
`Error executing tool fact_get`. No repeat attempted. Source used instead:
actual project fact_graph/facts/49bf9327e2f93d1d.md, copied and fully read
in two untruncated ranges, lines 1–520 and 521–1007. Initial author snapshot
has no PROOF.md. Hash manifest is INITIAL_SHA256SUMS.txt.

The following algebraic consumer is independently checked CONDITIONAL
on the claimed two-term formula, which is not yet certified here.
Put Q(n)=(n+1)(n+5). For n>=2, Q'(n)=2n+6>0, so two distinct
positive even zeros n1,n2 of F(n)=C0+Cminus/Q(n) imply
Cminus(1/Q(n1)-1/Q(n2))=0, hence Cminus=C0=0.
Conversely P(n)=(n+1)(n+3)(n+5)F(n) is identically zero exactly
when both constants vanish. This treats Cminus=0, C0=0 and n=2
without division by either constant. Since Q(2)=21 and Q(4)=45,
F(2)-F(4)=8 Cminus/315, and
C0=(15F(4)-7F(2))/8. These constants in the proposed statement are correct.

A needed clarification for the high-coefficient notation: since E_n is
rational, e_j=[n^j]E_n must mean coefficients of its Laurent expansion
at n=infinity (equivalently its polynomial part for j>=0), not Taylor
coefficients at n=0. The reconstruction below will use that meaning.

No claim yet about the reflection, the high-coefficient cancellation,
the complete final manuscript, or the separate P=0 source test.
