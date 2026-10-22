# Actual fixed-plane resonant load attack at the surviving model boundary

AUTHOR_RESEARCH. This continuation responds to root's instruction to test the actual return arrow rather than polish another generic neck estimate. Complete DtN/Schur/radiative loading methods are credited to the project history indexed by C072/C073. No new method, accepted theorem or terminal bridge is claimed.

## A positive-size no-shared-wall variant

Replace the north-opening straight indentation by an unknotted blind indentation with a side entry and an L-shaped fluid route. Keep a positive-radius straight segment deep inside, then a smooth positive-width bend before the mouth. The outer material is still an ambiently deformed ball. A sufficiently small positive normal offset gives a second strict nested smooth ball-like material; choose the offset below both neck radius and reach so all ports stay open and all walls differ. Neither material has a common exposed open wall with the other.

A straight continuation of the deep cylindrical segment now meets the solid end of the bend before reaching infinity. Thus the hypothesis of CYLINDRICAL_ESCAPE_TEST.md fails. This is only a geometric escape from that particular test, not a proof that this variant passes every possible historical exclusion or can have equal data. One can arrange a planar transverse end patch at a right-angle intersection with the continued cylinder; no irrational-angle contradiction is presumed. Every fluid compartment is connected to the same exterior by the positive-width side route.

The exact straight-segment block of PROOF.md remains valid; the bend and side mouth are included in its outer region E. For each actual material, q_p is recomputed as the coefficient-one plane response in that E with the artificial port capped. The two candidates have different actual E, q_p, chamber spaces and port spectra. There is no replacement of one by the other's denominator.

## Named attempted scheme

The tested idea is: tune a real chamber geometry until the closed-port chamber is resonant, then choose the resonant coefficients to produce the second entire zero wall, using the small neck coupling to leave the exterior load unchanged. The last two clauses are the nonautomatic arrows. Here is their full algebra at an exact chamber resonance; it shows why kernel amplitudes are not free even before testing the second wall.

Keep the notation T,S,P of B2 for the actual finite segment. Write H for the chamber energy space and B=I-(k^2+1)J. Let Z=ker B with its entire finite dimension m (possibly zero), using a real energy-orthonormal basis z_1,...,z_m. Write tau for the trace into P and Ztau:alpha -> sum alpha_j tau(z_j). No bound on m and no simplicity are assumed. On Z-perp the spectral inverse R_perp is well-defined at this fixed geometry; let L:P*->H be the boundary-load Riesz map.

The complete chamber solution and its compatibility are

    u=R_perp L(S b)+sum_j alpha_j z_j,
    Ztau* S b=0.                                         (R1)

Here R_perp is understood to act on the orthogonal projection of its input. The compatibility is what removes that projection from the full equation. All quantities are complex in a real basis. Put A_perp=tau R_perp L, a REAL self-adjoint boundary response in the dual pairing. The outer equation becomes

    H_E b-S Ztau alpha=-q_p,
    H_E=Lambda_E+T-S A_perp S.                            (R2)

Equations (R1)--(R2), together with all new/old zero-wall conditions, are the actual source-specific resonant system. They include every hidden chamber mode, every transverse mode and every exterior coupling. The mere scalar equation 'one eigenvalue equals k^2' does not solve them.

## What the actual plane fixes

If H_E has its complete inverse at the selected geometry, define

    M=Ztau* S H_E^(-1) S Ztau,
    f_p=Ztau* S H_E^(-1) q_p.

Then compatibility is exactly

    M alpha=f_p,
    b=H_E^(-1)(S Ztau alpha-q_p).                        (R3)

This is not a freely chosen modal input. H_E inverse existence is not silently assumed if this elimination is used. Equations (R1)--(R2) remain the primary formulation if it is unavailable. There is no model-backed or numerical evaluation of H_E or q_p in this role.

Conditional on that inverse, M has no real-frequency kernel. The direct proof retains the entire Z. If alpha is nonzero then Ztau alpha is nonzero: otherwise the chamber eigenfunction has zero value and zero normal derivative on the port, since its Robin equation is q+T a=0. Extending zero across that port gives a local weak Helmholtz solution, and interior unique continuation forces the chamber eigenfunction to vanish. Since every multiplier of S is strictly positive, S Ztau alpha is nonzero. Put b=H_E^(-1) S Ztau alpha. It is nonzero.

The only imaginary part of H_E is that of Lambda_E, because T and S A_perp S are real self-adjoint. For a nonzero port b the outgoing exterior field P_E b has strictly positive far-field flux: zero flux would force it zero by the full outgoing expansion and continuation, hence b=0. In the present normal convention,

    Im integral_port (Lambda_E b) conj(b) <0.

It follows, by writing H_E b=S Ztau alpha and taking the conjugate dual pairing in the opposite order, that

    Im[ alpha* M alpha ] >0.                             (R4)

Thus M alpha cannot vanish for alpha nonzero. This is an actual finite-neck radiative constraint with all chamber multiplicities kept. It is not a uniform lower bound: the minimum can be very small, and no geometry-uniform estimate or plane-coupling lower bound is asserted.

Consequently, wherever the elimination is legitimate, the actual plane fixes alpha uniquely as M^(-1) f_p. One cannot tune a real chamber eigenvalue and then assign complex alpha independently to meet another wall while holding the physical load fixed. Any use of alpha as an independent control changes the physical problem. At a geometry where H_E elimination fails, retaining (R1)--(R2) is mandatory; failure of this coordinate elimination is not a physical impossibility.

## Actual second-wall test and researched boundary

For strict nested D1,D2, define U1 by its own entire physical scattering problem. The second-wall equation remains

    F(D1,D2)=U1|partial D2=0.                            (R5)

The coefficients determined by (R1)--(R2) for D1 must make (R5) vanish on its COMPLETE surface, including its bent-neck, blind-chamber and outer portions. They are not variables that can be set again in (R5). On nonnested designs even this trace notation is not licensed where D2 lies inside D1; this file uses strict nesting only. Actual U2 and its own port system are still required for any approximate-data comparison; no small-F stability is asserted.

No identity derived here forces (R5) for the bent side-entry pair, and no sign/positivity argument makes its entire complex residual nonzero. Radiation constrains the homogeneous modal equation but does not prohibit the nonzero forced vector M^(-1)f_p. This is the strongest countertest of the tempting overclaim: injectivity of M cannot establish a general exclusion, nor can large resonance establish attainment of F=0.

The precise failed arrow is 'real resonance retuning -> independently assignable complete complex chamber field at fixed p'. The precise still-open arrow is 'the unique actual fixed-plane coupled field, while both whole walls change, attains F=0 with legal distinct SC geometry'. The present role has no source-specific control of that latter arrow. Continuing to derive standard Schur or neck estimates would repeat C072/C073 and does not address it.

This is a researched mechanism boundary. Both positive dimensions and original incidence remain intact; no limiting sealed cavity, free Green load, scalar-only physical field, shared exposed wall or floating computation has been introduced.
