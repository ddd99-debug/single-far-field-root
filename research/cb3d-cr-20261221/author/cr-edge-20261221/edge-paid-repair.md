# Author repair after review-paid

The original HT and HZ files are retained. In the submitted proof replace the whole of `edge-prefix-threshold.md` by `edge-prefix-threshold-v2.md` and `edge-moving-gap.md` by `edge-moving-gap-v2.md`. Each original text occurs exactly once in review-paid/manuscript.md under UTF-8 newline normalization. The old review remains a rejection. A new full independent review is needed.

## Missing field estimate

HT1a proves (HT.16) on each physical side. It starts from the unmodified true exterior and chamber fields on uniform real boxes, uses a localized one-variable reparametrization, verifies the weighted Hermitian lower bound in the complex rectangle and obtains holomorphic conormal evaluations via a local Dirichlet inverse. The larger positive meridian domain is used in this argument. The signed complex radius is not used. HT1b proves the compact route estimate with an analytic chart translation and uniform overlaps. HT5 gives the Robin comparison directly.

HT1c checks the real, positive-sector and compact margins of the small HE choices, HQ and HI. For the separate angular coefficient argument at fixed negative physical parameter it specifies the cutoffs of HQ3, with the buried profile at fixed physical parameter as in HQ2. A smooth cutoff cannot simply be assumed holomorphic after an angle-dependent change of its argument. The real negative bounds suffice for (HT.16) itself. HZ2 requires all the uniform initial field and propagation estimates independently when the initial members vary.

## Source comparison

The following comparisons are of mathematical inputs. The local arguments are included in the revised proof, so no historical verdict is being used as a lemma.

1. In the parent result directory, pressure-disk.md, PD2–PD4, gives the tangential shift with the real opposite arm, the complex principal matrix and evaluation at the flat boundary. HT1a uses the cubic exponent only, swaps the reflected coordinate names to the F1 convention, puts $R_c=1+(q+u)/\sqrt2$ and keeps the mass $b^2R_c$. The shift has size $\kappa\sqrt t$, and the uniform real derivative estimates require only the finite orders written in HT1. The source occurs in full in review-pressure-disk/manuscript.md. Its manuscript SHA-256 matches the submitted proof digest `72258a22ca3fa214b2f49b9e3fabbe2a950bb79d85365db23459bafb0fe95625`. The independent return on that original source was correct.

2. In the parent result directory, finite-cost.md, FC3–FC4, uses a second angular displacement for a stronger joint estimate. HT1a requires only real-angle evaluation and omits that displacement. HT1b spells out the local propagation used in FC4 for a common cover on moving geometries. It does not use the fixed-envelope energy normalization or high jet assumptions of the larger theorem FC. The source occurs in full in review-real-price/manuscript.md. Its manuscript SHA-256 matches `3a7d4ea4d11da6b50e647a21ede4c4b9f0a67d66fd839357a38978fcd5d8c48f`. The independent return on that manuscript was correct. The earlier review-finite-cost manuscript was rejected for a separate unproved edge expansion. No such expansion is invoked in the repair.

3. The given true chamber modes can have arbitrary mass, with $L_*$ explicitly carrying local energy in (HT.16). No inversion of the full resonant room enters this continuation proof. Neither continuity of pressure from a moving far field nor extrapolation from the graph alone is assumed.
