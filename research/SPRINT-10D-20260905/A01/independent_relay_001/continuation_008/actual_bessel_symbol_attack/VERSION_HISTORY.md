# Version history

2026-09-08T21:59:47.177048+00:00

The original complete ACTUAL_BESSEL_SYMBOLS.md is preserved byte-for-byte. Before submission the author and independent reviewer separately identified the same conditional Section 7 cutoff quantifier omission: a bound assumed only for one [delta,1] cannot silently be reused after reducing delta. Version 2 explicitly assumes that the same delta already satisfies the required geometric remainder gap, and uses that delta throughout. The unconditional Sections 2–6 and every algebraic formula remain unchanged. This is not a native verifier failure; no native request was made by this author. The exact complete difference is retained in V1_TO_V2.diff.txt.

Version 3 preserves v2 and clarifies that the independent error in (6.7) is indeed E3 and hence E2, while such membership does not automatically survive a standing product. It also records the full actual W_R corollary using the exact E7 remainder from the complete first-Born theorem, and its conditional ratio analogue. The entire v2-to-v3 diff is retained. These changes were discussed with the independent reviewer and root before freeze; no native result is being repaired.
