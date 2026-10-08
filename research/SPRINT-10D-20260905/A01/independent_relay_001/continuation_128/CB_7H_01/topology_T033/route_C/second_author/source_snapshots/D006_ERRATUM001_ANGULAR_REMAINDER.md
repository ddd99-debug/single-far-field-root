# D006 erratum001 — angular derivatives of the remote remainder
2026-10-07, AUTHOR correction. Original D006 bytes preserved.

The complete vector line in D006 claims an O_Cm(r^-2) remainder uniformly as r grows. This is too strong for m>0: the incident angular factor exp(ikr theta.d) multiplies the O(r^-2) remainder of U1-U2, so angular differentiation costs powers of r. The justified estimate is O_L2(r^-2) (also C0), and for integer m>=0 a bound C_m(1+r)^m/r². Fixed-center small-ball O_Cm(epsilon²) remains valid with its center-dependent constant.

D006 scalar backward-ray identity is unaffected. D007's exact averaging and stated L2 summed remainder use only m=0 and are unaffected. Neither argument supplies a uniform strong angular norm or a wall correction inverse. Strong norms in a later combined proof must retain this r^m loss. This is an author mathematical scope/estimate error, not a tool failure or changed historical input; no independent verdict had covered it.

