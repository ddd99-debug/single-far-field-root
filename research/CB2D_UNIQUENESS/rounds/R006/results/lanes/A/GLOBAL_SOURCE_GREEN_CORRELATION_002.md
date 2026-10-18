# R006 A002 — A full original-source Green correlation for the mixed normal ratio

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is the second concrete computation after A001's failed boundary-uniqueness mechanism. It uses a physical Green correlation of the actual source, rather than the already canceled product double jumps. It retains every cutoff and bulk term and does not prove M.

## Hypotheses, notation and actual domain

Use the original actual U=p-Sq on G, p=exp(ik d.x), the full physical outgoing kernel Phi=(i/4)H0^(1), material-to-fluid nu, q=partial_nu U, and the exact normalization F(theta)=-integral exp(-ik theta.a)q(a)ds. Sq=p throughout D and on its physical trace. No inverse of the boundary layer operator, nonresonance assumption, new density or new scattering experiment is used.

From the same positive-mu mixed collar take h(z)=U#_w/U_w as in A001. Shrink to a chart where h is holomorphic on the genuine physical exterior z side and smooth up to its source arc. The actual integer n and full source kernels determine h; it is not replaced by another branch. Its definition on this chart does not assert global descent from S to G or continuation across the source.

Let chi be a real C-infinity cutoff on the closure of G, supported in this finite chart, and put H=chi h there and zero outside. Choose the support away from artificial chart endpoints so H is smooth up to the entire source wall and compactly supported on cl(G). H is a mathematical test multiplier. No field is solved with H as a physical illumination. All formulas below remain valid for any such smooth H, with the special formula for H=chi h stated separately.

Full bearing source definitions, jumps, physical normalization and inner identity were read in the restored R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md and I/INTERFACE_CHECK.md. A001 lists the complete mixed-ratio dependencies and exact C scope. Their hashes are in the A read ledger.

## 1. Global Green identity with the actual compact source

Define the exact boundary mismatch

    r_H(a)=bar(q(a))-H(a)q(a),
    L_H=Delta H+2ik d.grad H.

Then

    -bar(F(d))
       = integral_Gamma p r_H ds + integral_G p U L_H dx.    (1.1)

Proof. The test T=pH is compactly supported, and (Delta+k^2)T=p L_H. Apply Green's second identity to U,T on G intersected with a large disk containing the support. On the outer circle both T and its normal derivative vanish. On Gamma, the outward normal of G is -nu and U=0, so

    integral_G U(Delta+k^2)T dx
       = integral_Gamma T q ds
       = integral_Gamma pHq ds.

The relation Hq=bar(q)-r_H and the actual far-field formula give

    integral_Gamma p bar(q) ds
       = conjugate(integral_Gamma p^-1 q ds)
       = -bar(F(d)).

Substitute these exact formulas to obtain (1.1). Boundary regularity and compact support justify the identity directly; equivalently use H1 traces followed by the already paid smooth regularity. No comparison-domain field is extended through material. QED.

The original unit plane enters both the test equation and the precise forward far-field scalar. For a general incident field neither the displayed first-order drift nor this single scalar is obtained unchanged.

## 2. The optical term has a genuine sign, while the full right side does not

The complete source kernels satisfy Phi-Phi^c=iJ/2. Using the exact original Sq=p and Sc bar(q)=p^-1 on the physical source wall, reciprocity and Fubini give

    integral_Gamma [p bar(q)-p^-1 q] ds
      = (i/2) integral_Gamma integral_Gamma
                    bar(q(a))J(|a-b|^2)q(b)ds_b ds_a
      = i ||F||_L2(S1)^2/(4pi).

For the last equality expand J(|a-b|^2) as the angular mean of exp(ik theta.(a-b)); its double pairing is ||F||^2/(2pi). Consequently

    Im F(d)=||F||^2/(8pi)>0.                              (2.1)

The positivity is strict since F=0 would force s=0, contradicting p=0 on the original wall. Taking imaginary parts in (1.1) therefore yields the full original-source correlation

    ||F||^2/(8pi)
      = Im integral_Gamma p r_H ds
           + Im integral_G p U L_H dx.                    (2.2)

This is not a new optical theorem; the new attempted coupling is the substitution of the actual mixed normal ratio into H. Neither summand on the right has an established sign.

## 3. Exact bulk and artificial-boundary cost of the mixed ratio

Write eta=(ik/2)exp(i alpha), d=(cos alpha,sin alpha), and

    B_chi=h Delta chi
           +2h'(chi_x+i chi_y)+2ik h d.grad chi.

Because h is holomorphic, Delta h=0 and d.grad h=exp(i alpha)h'. Thus

    L_H=4eta chi h'+B_chi,

and (1.1) is exactly

    -bar(F(d))
      = integral_Gamma p[bar(q)-chi hq]ds
        +4eta integral_G chi h' pU dx
        +integral_G B_chi pU dx.                           (3.1)

On a subset of E where Delta=0 and chi=1, the boundary integrand vanishes. It is not zero on the rest of the source wall. A measurable set of positive mu need not admit a nonzero smooth cutoff supported inside that set. Replacing chi by its indicator introduces uncontrolled distributional derivatives and does not preserve (3.1) as a legitimate holomorphic or smooth test identity.

Even when phase matching holds on a complete source arc, the forcing 4eta chi h' remains in its collar, and B_chi remains near the artificial chart exits. At the good actual points h' is nonzero. These terms are the global form of A001's explicitly nonzero quadratic jet. They cannot be suppressed by calling the boundary mismatch zero.

No source remainder is hidden inside an alleged harmless term. Set T_H=L_H. Inserting the same exact U=p-Sq into the bulk gives

    integral_G pU T_H dx
      = integral_G p^2 T_H dx
        -integral_Gamma q(a)
              [integral_G p(x)T_H(x)Phi_k(x,a)dx]ds_a.       (3.2)

All integrals have compact x support. The smooth source, bounded coefficients, and locally integrable logarithmic kernel permit this Fubini interchange. The whole outgoing Hankel kernel, including its entire regular part, is retained. Formula (3.2) is a full volume-source correlation with the actual q, not a finite source approximation. The integer n enters through h and is never reselected; the physical kernel in (3.2) is the original physical branch.

## 4. A maximally favorable annular continuation test still retains a complex bulk moment

For this paragraph only, add a conditional hypothesis stronger than the proved local collar input: h descends to a single holomorphic function throughout the real annulus A=D_+ minus cl(D_-), smooth up to both walls, and its physical outer trace is the normal ratio bar(q_+)/q_+. No global descent is asserted for the actual S.

With T=ph, Green's identity on the actual annulus, using U=0 on both walls and the correct inner orientation, gives

    integral_Gamma- p h q_- ds
       -integral_Gamma+ p h q_+ ds
        =4eta integral_A h' pU dx.                        (4.1)

If one additionally assumes phase matching h=bar(q_-)/q_- on the entire inner wall (with continuous interpretation at zeros), then both boundary integrals are -bar(F(d)), since the two original far fields are equal. They cancel exactly, leaving

    integral_A h' pU dx=0.                               (4.2)

This step does not leave a positive optical term: the same original scalar occurs once on each wall. The integrand h' pU is complex and has no established sign. It cannot be replaced by |h'|^2|U|^2, |q|^2, or an outgoing radiation norm. If phase matching or global descent fails, the corresponding mismatch or artificial cut terms from (3.1) remain. Root collisions, corners and other-coordinate infinity are therefore not removed by this conditional annular calculation.

This is a concrete second test using the same original source and the actual two-wall physical domain. It is not the earlier mixed product-jump cancellation: it is a Green correlation with the prescribed plane, and its unpaid term is the displayed volume integral or the explicit cutoff terms.

## 5. Outcome and exact first open arrow

Equations (1.1), (2.2), (3.1), (3.2), and the conditional (4.1) are exact. They show where the original unit-plane optical positivity enters and where a proposed global closure would need an additional sign. The calculation has not supplied that sign. In the strongest conditional phase-matched annular setting the two optical scalars cancel and a complex bulk moment remains.

First open arrow: the full same-source system excludes positive original-mu mixed arrivals while retaining the boundary mismatch off E, the h' forcing, and any cut/continuation terms. Neither A001's homogeneous boundary-uniqueness shortcut nor this full Green pairing pays it. This is a failure of two specified mechanisms, not evidence that M is false or impossible.

M, general N2, X2 and original CB2D remain unproved. No whole-target verifier or formalization is used.

## Reproduction

Apply Green with T=pH and outward fluid normal -nu on the source; compute the forward scalar directly from the given F convention; derive the physical optical identity with K-Kc=iJ/2; expand Delta(chi h)+2ik d.grad(chi h) without deleting derivatives of chi; insert U=p-Sq only after that expansion. For the annulus retain the opposite signs of its two outward normals before using equality of F.

Terminal verdict: CHECKPOINT.
