# A005 — actual-source corrected action: exact full-response test

AUTHOR_RESEARCH. M003 has been read FULL. This supersedes the queued prescribed-pressure test in A004 section6; that test is not pursued as the primary route. All A003/A004 bytes remain unchanged. No new stationary point is assumed.

## 1. Shared corrected physical object

Use the same lawful strictly nested materials and all-mode outer sphere as A003/A004. Let Uj be the ACTUAL fixed-p field on its own exterior; write qj=partial_nuj Uj. In particular U1 is legally defined in the full shell Omega. Let v be an arbitrary complex H1_0(Omega) trial field, smooth at a field-stationary configuration. No eigenvalue is dropped.

The tested corrected action is exactly M003's

    J = E_shell(Omega,v) + E_ext(D2,U2) - E_ext(D1,U1).   (5.1)

Here each E_ext has its OWN entire truncated exterior, full Lambda_out and g=(partial_r-Lambda_out)p. No field is evaluated in an opponent's solid. For all trial geometries, the actual exterior fields separately provide the internal-p single-layer identities. The additional equality of their complete exterior fields has NOT been assumed.

At a field-stationary triple, the whole shell equation is (Delta+k^2)v=0 with both zero walls. Independent real material velocities give, as checked from A004's oriented calculation,

    delta J = (1/2) integral_Gamma1 (b^2-q1^2)h1
              +(1/2) integral_Gamma2 (q2^2-a^2)h2.       (5.2)

The actual inner-response term exactly removes A004's artificial unforced-inner-wall obstruction. A004's no-critical-point conclusion MUST NOT be applied to J.

## 2. Criticality is physically complete, but only a criterion

If both complex components of (5.2) vanish for all real h1,h2, then b^2=q1^2. The actual q1 cannot vanish on a whole nonempty open wall patch, since its zero value and zero normal would give a zero actual exterior field by local Cauchy gluing and continuation. Choose a patch where q1 is nonzero. On a smaller connected patch b/q1 is one of +1,-1 and is constant by continuity. Therefore v and that signed U1 have both identical Cauchy data on the patch, from the same true-fluid side. Cauchy uniqueness and continuation in connected Omega give v=+U1 or v=-U1 throughout the shell.

Since v has zero trace on all Gamma2, the actual U1 does also. Restricting U1 to G2 gives a field with the fixed p, complete zero wall, and outgoing scattered part; exterior uniqueness makes it U2. Thus the whole exterior equality and every actual source are paid. Conversely a true nested pair gives v=U1 in Omega and makes both field and shape derivatives zero.

This argument uses only ONE nonzero q1 patch and includes every other normal zero. It does not require a global sign lemma, C033, a simple eigenvalue, or a field continuation through material. The equivalence is REUSE/INTERFACE: it does not supply existence, correction, compactness or degree.

## 3. Exact on-shell scalar content: backscattering only

Define the far-field convention for this note by

    sj(r theta) = exp(ikr) fj(theta)/(4 pi r) + O(r^-2).

At an exterior field critical point, integration by parts and the complete outer condition give

    E_ext(Dj,Uj) = -(1/2) integral_Sigma g Uj.            (5.3)

At any shell field critical point, including every vector in the complete resonant kernel, E_shell=0 by its full zero Dirichlet traces. Put w=U2-U1 on the far exterior. This is a legitimate outgoing difference, with whole far field f2-f1. Symmetry of the full Lambda_out and partial_r w=Lambda_out w give

    integral_Sigma g w
      = integral_Sigma (w partial_r p - p partial_r w)
      = (f2-f1)(-d).                                    (5.4)

For the last equality, the complete outgoing Green formula is

    f_w(theta) = integral_Sigma
          (w partial_r exp(-ik theta.x)
           -exp(-ik theta.x) partial_r w).

Taking theta=-d gives exactly p. The sign can be checked on the outgoing fundamental solution: its coefficient f_w is1. No moment truncation has been made; (5.4) identifies which scalar the whole action chooses.

Consequently at every field-stationary trial, resonant or not,

    J = -(1/2) (f2(-d)-f1(-d)).                          (5.5)

This exact relation is a substantive diagnostic of the corrected action: its VALUE records one complex backward observation, while its full shape gradient records the wall/source system. A small/zero value cannot be substituted for a paid small/full gradient or for complete far-field agreement. Calling the action a full-mode formula does not change its scalar information content.

## 4. Source-specific sign countertest using exact physical translations

Translate BOTH actual materials by the same vector t. The exact unit-plane response is

    Uj^t(x)=exp(ik d.t) Uj(x-t),
    qj^t(x+t)=exp(ik d.t) qj(x),
    fj^t(theta)=exp(ik(d-theta).t) fj(theta).             (5.6)

The coefficient of the incident wave is still one, because exp(ik d.t)p(x-t)=p(x). Define v^t in the translated shell by the same phase and translation. This keeps every interior zero, phase period, kernel dimension, resonance, wall, source and smooth geometry parameter. It preserves nesting, separation and all CB topology, and leaves the L2 norm of the COMPLETE far-field difference unchanged.

By (5.5), the field-stationary action obeys

    J^t=exp(2ik d.t) J.                                  (5.7)

The fixed auxiliary sphere can be chosen at the start large enough for the finite translations in this test. It is an analysis surface, not a physical constraint.

Thus if J is nonzero at a trial, an allowed common translation rotates its value to any chosen complex phase. If J is zero, that value supplies no strict positive estimate either. In particular no fixed real projection Re(exp(-i alpha)J) can give a translation-invariant positive lower bound for a nonzero complete matching defect on a translation-closed family. Its prospective right side is invariant by (5.6), while its left side can be made nonpositive. This uses ACTUAL fields of the same unit plane, not an arbitrary indefinite matrix, a free density, or a surrogate incidence.

It does not prove that there are no critical points. A genuine matched pair has J=0, and its translated pairs also have J=0. The calculation rejects a sign/coercivity argument based on the scalar action value; it cannot reject saddle-point, degree or other mechanisms which would pay their own hypotheses.

## 5. Exact range and first unpaid step

Paid: corrected inner work; all-mode boundary forcing; physical completeness of complex stationarity; exact scalar far-field content; actual-source translation covariance; failure of the proposed fixed-phase scalar sign estimate wherever a nonzero full mismatch is to be controlled.

Unpaid: any actual stationary point of (5.1) with distinct walls; an invertible correction, compactness, a minimax/degree construction, or an exclusion of its full stationary system. The next test examines whether the full resonance variables supply a variational principle despite this sign failure. No scalar zero is called a root, and no matched state/range is claimed.

## Dependencies and reproduction

A004 contains the full varied action and normal sign calculation; M003 specifies the actual-source correction. Equations (5.3)-(5.7) are proved here from the whole outgoing Green identity and the exact translated physical field. The only PDE facts are smooth Dirichlet regularity, boundary Cauchy uniqueness by zero extension, interior continuation and full exterior uniqueness. No C033/C084/C088/C097 theorem, no search snippet and no historical verdict is used. Reproduce (5.4) with theta=-d and (5.6) by substituting directly into the PDE and the plane-wave expression.
