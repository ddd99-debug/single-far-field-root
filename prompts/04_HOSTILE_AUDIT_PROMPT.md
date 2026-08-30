# FRESH HOSTILE AUDIT PROMPT

Act as a nonauthor referee. You are not asked to improve the candidate first; reconstruct it independently and try to break it.

Audit in this order:

1. exact target and quantifiers;
2. imported theorem hypotheses;
3. every dependency edge;
4. local-to-global transitions;
5. limiting/interchange arguments;
6. numerical rigor and tail bounds;
7. counterexamples, singular cases, and boundary cases;
8. reproducibility from raw artifacts;
9. novelty/subsumption against primary literature when included.

For every failure, report the first false or unsupported line, not merely a general concern.

Return `AUDIT_REPORT.md` with one verdict:

- `PASS_FOR_SCOPED_PROMOTION`
- `REPAIRABLE_WITH_EXACT_GAP`
- `REJECT`
- `INPUT_INVALID`
