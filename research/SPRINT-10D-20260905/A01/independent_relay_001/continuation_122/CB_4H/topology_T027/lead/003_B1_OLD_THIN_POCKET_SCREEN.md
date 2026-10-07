# M003/v1 — actual thin-discrepancy screen for B1-SHELL/v1

ROOT requested this applicability check; the following is the lead's direct reconstruction, not a supplied verdict. Normalized k=1; physical scaling restores k^2. B1/003-004 remain unchanged.

At each z and azimuth, write the first material's radial interval (b,c), width w=c-b, and the second's interval (b+delta,c+delta), delta=1/2. B1's exact profiles have b>=1/4. Each nonempty component of either strict radial difference has length ell<=delta. The first difference is (b,min(c,b+delta)); the second is (max(c,b+delta),c+delta). Each such interval (a,a+ell) has a>=1/4 and consequently a/(a+ell)>=1/3. This remains true in the rounded mouths where w<delta; no fixed-width cap was silently assumed.

Let Q be any actual connected discrepancy pocket under the hypothesis of equal far fields. B1/003 gives connected common fluid, so there is no bounded common-fluid component to add: Q is a component of D_2\cl(D_1) for U_1, or of D_1\cl(D_2) for U_2. The old G002 weak zero-extension argument puts the corresponding actual field in H_0^1(Q), solves the Dirichlet equation at eigenvalue 1, and makes it nonzero by own-exterior unique continuation and the original plane at infinity. Arbitrary edge contacts are handled by that exact H01 source, not a smooth-pocket assumption.

For a compactly supported smooth function in Q, zero extension and each radial slice give

  integral_a^(a+ell) rho |partial_rho u|^2 d rho
  >= a integral |u'|^2
  >= a pi^2/ell^2 integral |u|^2
  >= [a/(a+ell)] pi^2/ell^2 integral rho |u|^2
  >= (4 pi^2/3) integral rho |u|^2.

Integrate in z and azimuth and then use H_0^1 density. The full gradient energy is at least its radial part, so lambda_1(Q)>=4pi^2/3>1. This contradicts the actual weak Helmholtz equation. All azimuthal modes are allowed; axisymmetry and Bessel spectra are unnecessary for this screen.

Therefore B1's fixed pair is already excluded by an OLD thin-comparison-domain argument. Its complete transverse-spectrum proof may be mathematically useful as an alternate source-aware derivation, but gives no new physical geometry coverage here and must not become a terminal main result by being called full-spectrum. No proof has been revoked or silently altered.

To test a surviving finite chamber mechanism, any new profiles must explicitly avoid relying on this rejected thin-pocket configuration and must recompute both actual fields, port loads, whole tail and full geometry. A new drawing, parameter enlargement, or loss of this bound does not establish a matching state.

First open construction arrow remains a genuinely paid source-specific full response correction on a lawful finite nondiagonal device beyond these old screens. This is not a theorem against all handles, chambers or CB.
