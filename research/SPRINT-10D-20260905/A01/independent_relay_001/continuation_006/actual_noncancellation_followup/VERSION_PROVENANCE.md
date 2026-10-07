# Submitted bytes and separate wording clarification

Record written 2026-09-08 UTC. The canonical mathematical submission
is the root's M35 request, not a subsequently edited working file.

The submitted main proof is TRIPLE_FACTORIAL_DECOMPOSITION.md,
SHA256 c31e8ec896c57355bd94135cb20a3cc98fff9a04a1123ab69ec6e7b1fb48a03f.
The root's complete submitted proof snapshot is
../verification/M35_exact_radiation_decomposition/proof.md; it appends
the complete earlier proof dependencies. The canonical statement is
../root_statements/M35_EXACT_RADIATION_DECOMPOSITION.md,
SHA256 c0d6ca07f94e7cf477c5738ee966558bf591040f5d476022269ca58297f45a56.
A byte-identical copy is stored here as STATEMENT.md.

Before this worker received the root's submission notification, the
worker made four wording refinements to the working main file, after
notifying the independent reviewer that such refinements were underway:

1. Correct the initial positive-carrier locator from Section 7 to
   Section 6 and remove the misleading phrase about deriving that
   first-order tail again in the new proof.
2. Make the sufficiently large integer convention explicitly L≥4.
3. State explicitly that low-degree comparison differences remain
   in the exact quadratic cross terms, including when they are polynomials.
4. Replace the stray '(2) of Section 7' cross-reference by the displayed
   formula defining Q in that section.

No mathematical formula, asymptotic constant, or result was changed.
The root then directed the worker to keep the submitted bytes as the
main file and preserve the wording clarification separately.

At 2026-09-08T19:16:32.345121Z the worker saved the clarified version
as TRIPLE_FACTORIAL_DECOMPOSITION_WORDING_V2.md,
SHA256 700c9d7845c0e0314e61f80944092bcf638261f4422fc6cfc95bd22066aa81aa,
then restored the exact submitted main bytes. The restoration script
asserted the original c31e8e… SHA256 and asserted that this source,
after universal-newline normalization only, equals the main prefix
of the actual submitted complete proof snapshot. The exact request
remains authoritative. Both versions are retained; the accompanying
diff records precisely the four refinements.

The root reported the M35 request had been dispatched at
2026-09-08T19:15:15Z, with request SHA256
527b74074b4cbfc02eb378a504af83fad7f65631aa9efe3b4121e8aea7910f55.
This worker did not dispatch or rerun a native request and does not
record a native result in this author-side provenance note. The wording
clarifications were not a response to a native mathematical rejection.

The independent hostile review binds the exact submitted main proof
and root statement. The separately frozen research boundary states
the unresolved actual N endpoint problem. All old frozen files outside
this new packet remain untouched by this work.
