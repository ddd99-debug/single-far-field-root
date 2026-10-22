# B006 — exact failure of the specified uniform-norm rank certificate

AUTHOR_RESEARCH. This is the bounded follow-through requested by the lead after its author-side reproduction of B004. The lead's reproduction is reported by the human; it is not independent mathematical review and is not a premise below. This record closes the named estimate attempt without adding a variant.

## Statement, hypotheses and dependencies

Let h1=T^-1 V1 be the ACTUAL complete response to the second phase -if, let J=L T^-1 V, and let z12=ell h1=(R^-1 J)12 as in B004. Use the old uniform estimates ||L||<1, ||T^-1 T'||<407 and B004's new ||R^-1||<13. All norms here are the consistent maximum-row/ell-infinity operator norms; h1 is the full infinite coefficient sequence. The particular proposed certificate expands z12'' term by term and bounds every resulting factor by these fixed uniform constants and by a uniform H>=sup_I||h1||.

That certificate cannot prove the sufficient chord condition sup_I|z12''|<450719626.16. This is a statement about THAT upper-bound expression, not a lower bound on actual |z12''| and not failure of actual rank one.

## Exact calculation

Write B=T^-1 T'. Since V1''=0, differentiate the FULL high equation T h1=V1:

    h1'=T^-1 V1'-B h1,
    h1''=-T^-1 T''h1-2B h1'
          =2B^2 h1-T^-1 T''h1-2B T^-1 V1'.

Also z12''=ell''h1+2ell'h1'+ell h1''. The specified triangle majorant therefore contains the nonnegative summand

    2*(13)*(407)^2*H,

obtained from 2 ell B^2 h1, because ||ell||<=||R^-1|| ||L||<13. No cancellation with the other displayed terms is kept in this certificate.

B004's actual complete feedback interval at u=.08 gives

    J_(row2,phase1)(.08) in (-729.652385,-729.652384).

Since J_(row2,phase1)=L_row2 h1 and ||L_row2||<1, this implies ||h1(.08)||>729. Thus every valid such H is >729, and the already present summand is strictly larger than

    2*13*407^2*729 = 3,139,711,146
                       > 450,719,626.16.

The exact difference is 268899151984/100=2,688,991,519.84. Literal BigInt arithmetic and output are recorded in RANK_MAJORANT_ARITHMETIC.json. Consequently additional nonnegative terms cannot make THIS triangle majorant fit below the sufficient chord threshold.

The inequality does not say that ||ell|| is at least13, that ||B|| is at least407, that the actual product is large, or that actual z12'' is large. 13 and407 are the chosen valid upper constants in the specified method. Using smaller source/row-specific estimates or preserving signed cancellation would be a different certificate, whose success or failure is not settled by this test.

## Scope and precise remaining calculation

The actual signed expression remains

    z12'=ell' h1+ell T^-1(V1'-T'h1),

or, for the weaker sufficient rank-one test of B005,

    B_rank=ell0 T^-1 P_(n<35)W1-ell1 hslope1-ell2 hbar1
                     +ell0 T^-1 W1_tail.

Here the full inverse, the particular true phase source, and the tail feedback are unchanged. The tail contribution has the B005 bound; the displayed finite-source pairing through the full inverse has no established signed lower bound. A uniform B_rank>=-4,520,000 would suffice to prove rank one at an actual odd-order seed root. That inequality has not been proved. The failure above is not a proof it is false.

No rank-one root, simple root, non-Lipschitz correction, positive-t transverse real inverse, or enlarged protected state region is obtained. C's separate actual d_t pairing is not duplicated here and is not assumed nonzero. B002 remains an OLD_SECTION consequence. Original fixed-plane CB and SC remain unresolved.

Reproduction: reconstruct the two derivative identities from T h1=V1 with affine V1; use B004's saved endpoint J and uniform source normalization; evaluate the literal integer product. No new solve, scan, interval exhaustion, floating arithmetic, model test, service, or memory request is involved. This is author work, NOT_SUBMITTED for verification. First open arrow: the actual signed finite-source/full-inverse pairing in B005 (5.4), with its explicit tail allowance, sufficient to exclude C(u*)=0 at an actual odd-order seed root.

Terminal verdict: CHECKPOINT
