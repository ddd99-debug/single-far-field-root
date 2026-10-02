# Final R2 T/P/G/F binding: submission03_TP_repaired

Assessment: **CORRECT** for the complete revised scoped theorem. This is the final T/P/G/F binding for R2. The independent full reconstruction is in REPORT.md. Its underlying topology, contact selection, boundary regularity, reflection/GL86, all-mode radiation, resonant relations, energy gluing, and finite geometry arguments remain valid.

The revision was assigned directly in this same bounded R2 context. No new reviewer, model, or verifier was spawned. Neither R1 nor any verifier output was read. Both old and new input versions are preserved unchanged under `frozen/` and `frozen_TP_repaired/`.

## Exact revised hashes

| File in submission03_TP_repaired | SHA256 |
|---|---|
| STATEMENT.md | e6e22f3a570cfc983cb152254141d750e07fba5ae60b0130f9f996ea2735e2ea |
| PROOF.md | b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319 |
| BINDING.json | ef1f39d85e0324584c59d1927c1c6bd467a46420f9a0d4e5291abb5c018161c5 |

These were independently recomputed from the actual files; the statement/proof values agree with the submitted binding. The binding's claims about changes were not taken on trust: the old and new statement/proof lines were compared directly and every changed mathematical passage was read. `DELTA_CHECK.json` records exact substring checks for the unchanged carrying component and gluing section.

## Checked changes and their effect

1. **Boundary energy is explicit.** E_p now requires H1 energy on every bounded boundary collar in addition to interior H1_loc. This is exactly the class used by the quotient trace, weak conormal, zero extension, and H1 gluing arguments. Singular infinite-energy edge fields are therefore unambiguously excluded. No additional scattering uniqueness claim was smuggled in through an informal trace convention.
2. **Squared norm is correct.** The sum of the H^(1/2) norm squared and the edge integral is now said to be equivalent to the squared quotient norm. The earlier literal equivalence of a norm with this quadratic expression was dimensionally incorrect. The space and all continuity/Fredholm/gluing implications use the correct quadratic norm, so the repair changes no mathematical object.
3. **Locality is scoped to the comparison shell.** The false global statement about individual complete materials differing from round balls only near K was removed. The revised statement concerns only D2 minus closure(D1), because the outer tube and remote completion are identical. To check it directly: the inner profile is at least the inner sphere and at least epsilon; where the outer profile exceeds epsilon it is at most the outer sphere. Differences from the shell occur only at the two positive-epsilon smoothing zones and along the intervening epsilon cylinder, hence within C epsilon of K. The global remote nodes are not hidden inside that neighborhood.
4. **Resonance is not overclaimed.** For the reference round shell with a=1/k and b=(1+2pi)/k, sin(k(r-a))/r is a nonzero radial Helmholtz mode with zero values at both spherical boundaries. This verifies the stated reference-shell eigenmode. The revised proof explicitly makes no resonance claim for the modified finite comparison region. T and P hold at all k without such a claim.
5. **Topology quantifiers are explicit.** A tree of ball and m solid-torus nodes is CB for every m and SC exactly when m=0. This agrees with the independently reconstructed F_m fundamental group and genus-m boundary. The original ambiguous wording is gone.
6. **Complement connectivity uses the valid argument.** The revised remote-torus paragraph uses the collar Mayer-Vietoris proof for connected material with connected boundary. It does not presume that a knotted handlebody has a handlebody complement. The unused phrase claiming the same spectral comparison was replaced by the already proved full port obstruction.

The complete statement in the final theorem section matches the revised STATEMENT.md. The original fixed coefficient-one plane, entire complex far field, every physical wall, every angular mode, connected actual exteriors, proper nesting and common open wall, transverse positive-radius port, and complete resonant relation remain unchanged. The T proof itself is unchanged.

No unsupported implication remains in the revised scoped carrying theorem under these now-explicit definitions. This is not a result for arbitrary SC or CB pairs. The single first open research arrow remains **extension beyond the nested shared-open-wall class to exact original-plane matching or a general obstruction**.

The SC report stays separately bound to submission02_SC. No precision change in this T/P addendum changes that assessment. Original CB=UNRESOLVED and SC=UNRESOLVED; canonical state is untouched.
