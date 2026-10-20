# R013 B002 result

**CHECKPOINT**

Same author B, RH_MODE=RETHLAS_ONLY, after independent B001 freeze and authorized cross-reading. Original \(k,d,p=e^{ikd\cdot x}\), legal geometry, source/radiation conventions, and hard end remain unchanged. Backend weights UNKNOWN.

The complete new calculation is in `PERSONAL_DERIVATION_002.md`.

1. **Actual shape work, with the endpoint term retained.** For a supplied smooth geometric path and the fixed original input, the Eulerian derivative has trace \(-h_tq_t\). With ordinary angular measure and \(S=I+i\mathcal F/(4\pi)\), the exact generator is
   \[
   (iS_t^*\dot S_tg,a)=\frac1{4\pi}\int_{\Gamma_t}h_tq_{t,g}\overline{q_{t,a}}.
   \]
   Equality of the original endpoint columns yields
   \[
   \int_0^T\int_{\Gamma_t}h_t|q_t|^2
   =\frac{i}{4\pi}\int_0^T(\dot f_t,f_t)\,dt.
   \]
   The smooth-loop area on the right remains. The known B001 nodal-path test checks the formula and defeats deleting the area in general; no further nodal variant was constructed. No independent opposing bound for the original column was found, so the positivity route is stopped explicitly.

2. **Different original-input calculation: the plane-wave gauge.** Setting \(v=U/p\) gives \(\operatorname{div}(p^2\nabla v)=0\). Full exterior Green and the computed oscillatory infinity term give
   \[
   \lim_{R\to\infty}\int_{G\cap B_R}p^2|\nabla(U/p)|^2=-F(-d).
   \]
   Here \(-d\) is an observation in the original column. The corresponding unweighted energy diverges linearly with an explicitly positive coefficient. On every complete comparison cell, however,
   \[
   \int_Cp^2\nabla(\xi/p)\cdot\overline{\nabla(\eta/p)}=0
   \quad\text{for all }\xi,\eta\in\mathcal E_k(C).
   \]
   Thus the entire form, including both-phase cross-pairings, annihilates the full resonant space. The attempted coercivity inference is false. Removing the complex weight instead gives the exact cell form \(2k^2(\xi,\eta)_{L^2(C)}\); its two-wall energy difference retains the full stored-mass difference. Hidden common fluid is retained separately in each color's full-cell decomposition.

**One first open arrow, scoped to the path route:** derive an independent original-source restriction on the retained loop area that contradicts its actual wall cost. No such restriction is proved. Path existence with positive speed is not asserted for arbitrary original pairs. The gauge route has an exact demonstrated failure, not an extra unproved inverse estimate.

New actual configuration exclusions: **0**. Full CB2D/N2/X2/X0/M remain unproved. No finite-fiber claim is promoted. The old R009 and R012 compensation routes remain frozen.

The three targeted R012 proof bodies were read completely. Relative novelty is limited to those checked bodies and the recorded R013 inputs; broader novelty is UNKNOWN. All B001 artifacts remain byte-identical. The supplied cross-input files and 22 inherited input identities also match their recorded hashes.

No whole-problem verifier, new model, memory/search API, direct store write, Git, Goal, or service/configuration operation occurred. This is a stage handoff for coordinator challenge, not a whole-round stop or canonical claim promotion.
