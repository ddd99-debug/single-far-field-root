# Preserved attempts and failure boundaries

1. **Direct normalized full-series diagnostics.** diagnostic01.jsonl uses
   240 decimal places and orders0..700 at t>=5. Individual terms at t=5
   reach~1e68 while the negative-axis answer is~1e24. Values were not
   initially called certificates. Their normalization and derivatives are
   derived independently in DERIVATIONS.md.
2. **Insufficient angular cutoff.** diagnostic02.jsonl uses800 decimal
   places but only orders0..1800. Its t<=1 outputs are invalid as estimates
   of the whole field: the analytical tail can dominate. All such outputs
   remain preserved. diagnostic03.jsonl raises the cutoff to7600 and
   changes the t<=1 answers drastically; it is still marked diagnostic.
   Later point certificates validate the t=1,1/2 values with rounding and
   all tails. This is truncation failure, not mathematical refutation.
3. **Implementation syntax caught before execution.** The initial
   interval.cjs had malformed `case0` labels. That source is preserved in
   evidence/interval_initial_syntax.cjs. The labels were repaired before
   executing any interval certificate; no numerical output exists for
   that syntax draft.
4. **First generic point driver failed.** At t=1/2 with delta=0 the generic
   disk driver unnecessarily requested a huge exp(3200) majorant and hit
   its explicit10000-term cap. inner_point_certificate01.json contains
   only the configuration. The actual exception is preserved in
   evidence/inner_point01_error.txt. A separate point-only driver omitted
   the unnecessary disk remainder, leaving all rounded finite arithmetic
   and infinite derivative tails intact. Its successful outputs are
   inner_point_certificate02.jsonl; its stderr is empty. No false success
   was assigned to the first run and the earlier successful scan code
   was never edited.
5. **A direct zero cell at the outer boundary fails as expected.**
   outer_point_interval01.json records the interval test containing40,
   where F=0 exactly. It is not an interior near-root. The separate
   quotient collar removes the known zero analytically and succeeds.
6. **Termwise endpoint asymptotics rejected.** ENDPOINT_ATTACK.md gives an
   exact entire-function counterexample to promoting small high-l
   coefficient errors into small summed errors on an imaginary ray.
   A formal cubic-factorial scale(E5) is explicitly not an asymptotic
   theorem and is not used by any certificate.
7. **Targeted retrieval.** The native theorem search returned unrelated
   magnetic-Schrodinger and hyperbolic transform propositions. Web
   searches found complex-angular-momentum and scattering references but
   no read, applicable theorem proving this center assertion. No result
   from these abstracts was used. Exact DLMF identities were downloaded,
   extracted and reconstructed in the applicable integer-order setting.
8. **Missing-path inventory.** The first attempted rg inventory found that
   this assigned output directory did not yet exist. It was then created
   by the normal file writes. No outside workspace read or install was
   attempted. Node was available and was the only numerical runtime used.

These failures do not negate the successful[5,40) certificate and do not
prove or disprove the whole inner-wall seed. The single open arrow remains
the full interval0<t<5 with its summed center endpoint.
