# Append-only clarifications

1. DERIVATION_003 S5 has a typographic extra `>` in `<c,c_t>>=`. Read it as the ordinary real inequality `<c,c_t> >= (2/(7t))|c|^2`. The derivation and subsequent use already have this meaning; the original bytes are retained.

2. DERIVATION_002 section4 describes source and material terms in the normal derivative. For avoidance of any omission, the Eulerian field for BOTH wall-normal derivative calculations is

       W_A[f]-P_A[partial_nuA U h_A].

   Thus the inner normal derivative, as well as the outer, includes the derivative of the actual outgoing inner-normal source. The source-only term displayed there was one term, not the whole variation. At a full zero, dot(nu).grad U=0 because dot(nu) is tangent; all material normal/tangential terms remain. The fixed-state formulas R1--R8 are unchanged.

3. No source-distance or homogeneous-rescaling formula is registered as new. Root's exact supplemental C100 A section7 explicitly precedes those observations. The complete sources replaced the initial C100 proof index for this provenance check.

4. Draft003's r/4 disk is its specified countertest domain. It need not equal the smaller label disk chosen in root's lead/002 damped-family construction. The latter permits lambda to vary and is valid within its stated old domain. No inference from fixed-lambda failure to all-parameter failure is permitted.

5. Draft004's forward derivatives are complete chart derivatives. Along its off-zero geometry segment the outer tangential trace term is retained. Its constants have only OLD-domain finiteness; their useful new-domain values/signs are not established. Draft005 is an explicitly specified source path with no claimed new zero-wall realization.
