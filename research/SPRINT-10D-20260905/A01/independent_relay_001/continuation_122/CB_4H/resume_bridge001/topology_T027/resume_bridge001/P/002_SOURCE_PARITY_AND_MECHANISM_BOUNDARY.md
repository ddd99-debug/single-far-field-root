# P002 — actual parity test and bounded mechanism boundary

This completes the one selected attempt begun in RESUMABLE_FRONTIER.md and P001. Same endpoint q*, same q0, same original coefficient-one p, and no radius or preconditioner variant.

## Question actually tested

Can the paid conservation sign

    Q0=integral_Gamma0 w0 |zeta0|^2
      =2k^2 integral_S2(1-mu)|f0|^2 >0

combine with 0<alpha=G/(7/2)<=3/7 to control the source moment

    A=integral_Gamma0(1-alpha)w0|zeta0|^2

or its coherent feedback correction B_E in P001 strongly enough to separate the full responses?

The field is the actual base solution. Neither zeta0 nor E may be replaced by an arbitrary density to answer this question.

## Exact source-symmetry calculation

Use the actual isometry

    S:(rho,phi,z) -> (rho,phi+pi/3,-z).

It preserves BOTH endpoint materials and their own fluids. On their wall labels S sends (chi,phi) to (-chi,phi+pi/3). The plane p is taken to exp(-ikz); C3 symmetry gives S^2 equal to identity on the actual C3-invariant fields.

On the base wall define the determined traces

    zeta_c=(zeta0+zeta0 o S)/2,
    zeta_s=(zeta0-zeta0 o S)/(2i).

These are the normal derivatives of the even and odd incident-parity fields obtained from the actual U0 exactly as in A2/002. They are not new adjustable sources. Their parities are zeta_c o S=zeta_c and zeta_s o S=-zeta_s, and zeta0=zeta_c+i zeta_s.

The actual area measure is S-invariant. Further,

    w0 o S=-w0,
    alpha o S=alpha.

The latter follows directly from rho_j=L+a_j cos chi and
N_j^2=1+[3b_j sin chi sin(3phi)/rho_j]^2: both sine factors change sign and cos chi is unchanged. Thus the even square terms cancel under integration, leaving

    Q0=2 integral_Gamma0 w0 Im(zeta_c conj(zeta_s)) dS0,   (P8)

    A=2 integral_Gamma0 (1-alpha)w0
                         Im(zeta_c conj(zeta_s)) dS0.    (P9)

This explicitly retains the actual source's two parity components and their Hermitian cross phase. It is not the bilinear forward reciprocity moment of B2 A8 and is not a free two-phase loading. The original plane fixes both components. Every allowed angular order in each component remains.

Because Im(zeta_c conj(zeta_s)) is S-odd while w0 is S-odd, both integrands in (P8)–(P9) are S-even. Therefore this physical symmetry does NOT force A to vanish. It also does not make its integrand pointwise positive. We have not proved that the integrand changes sign; its actual pointwise sign is unknown. What is proved is that the available symmetry supplies no cancellation and the conservation law fixes only the UNWEIGHTED value (P8). The additional nonconstant factor 1-alpha in (P9) must still be paid on these actual fields.

This is the nonautomatic deduction attempted: the actual source, rather than an abstract radiation operator or freely prescribed normal density, has been reduced to a specific parity cross moment whose sign is still unknown. The standard positive momentum flux supplies a real constraint, but it does not pay the weighted one needed after this finite deformation.

## A sharp description of what the new constraint would and would not certify

Set Z=||zeta0||_L2(Gamma0) and e=||E||_L2(Gamma0). From |w0|<=1 and alpha<=3/7,

    |B_E| <= (3/7)(2 Z e+e^2).

Hence exact matching, which requires B_E=A, would force

    e >= sqrt(Z^2+(7/3)|A|)-Z.                          (P10)

This is an actual-source necessary condition, not a numerical bound: A and Z have not been evaluated or bounded usefully. There is no certified positive lower bound on |A|, and no upper bound on the actual coherent E contribution. It cannot be promoted to a useful feedback obstruction or a near-root certificate.

Even a positive value of |A| and a paid feedback lower bound would not by itself reject matching: the actual feedback could supply it. A separation certificate would require a paid nonzero bound for |B_E-A|, or another full-response quantity, using the SAME actual fields. Conversely, a proof of B_E=A would only pass one necessary moment; it would not solve F17 for every direction.

The potential use of a total normal reduction remains blocked for the precise same reason. The signed weight is part of the physical force; replacing it by |w0| would give a different moment and remove the coherence required by (P7). No positivity or stability of an unevaluated forward inverse is invoked.

## Bounded outcome

Paid in this attempt:
- The complete original-plane momentum law (P1), including the exact incident-scattered Wronskian cancellation.
- Its true finite normal/area transport, whose weight is alpha=G/(7/2), not omega.
- The complete residual pairing (P7), including its quadratic term and all directions.
- The actual-source parity expression (P9), which identifies why the new conservation sign does not propagate automatically.

Not paid:
- The actual value/sign or useful bound of A.
- The correlated value/range of B_E.
- A complete-response gain, mismatch bound, original-p root or near-root, or a certificate that q* avoids every old screen.

The first unsupported arrow remains: a useful signed estimate on the ACTUAL coherent feedback and geometry/radiation pairing in F17. In this attempted mechanism it appears concretely as control of B_E-A in (P7); the old paid sign Q0>0 does not supply that control.

This is a mechanism boundary, not a proof that the physical endpoint or the torus family can never match. No arbitrary-density counterexample is asserted to describe the actual source. There is no mathematical reason supplied here for another radius adjustment, preconditioning loop, or automatic continued search.

## Four axes and reproduction

Correctness: AUTHOR_DERIVATION; the preceding algebra and Green identity are supplied for checking. No independent reviewer or verifier has accepted this version.

Targeted novelty: P001–P002 add this exact finite-feedback momentum/parity calculation relative to the fully read A1/A2/B2/M007 source set. The underlying momentum law is standard conservation, independently derived here; no global or world-first novelty is claimed. The old source correlation and the 3/7 bound remain old.

State delta: an additional explicit necessary actual-source constraint and a resolved failed implication. ZERO new p-matching state, protected gain, controlled near-root, or excluded enlarged endpoint.

CB terminal contribution: preparatory diagnostic/failed estimate only. No CB or SC terminal conclusion.

Reproduce P8–P9 using the stated actual S action, expanding |zeta_c+i zeta_s|^2, and changing variables by S. Reproduce P10 by Cauchy–Schwarz on the displayed actual feedback term. No numerical experiment, parameter search, or external retrieval is used.
