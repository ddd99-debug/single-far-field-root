# C001 — actual-source radiation constraint and first nonautomatic cost test

AUTHOR_RESEARCH, not a final review. Current task c018_topology/T032 / CB-NEXT-05; same lead reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Requested gpt-6-astra/max, fork_context=false; backend UNKNOWN. RH_MODE=RETHLAS_ONLY, HISTORY_AWARE. No descendants or model requests by C.

## Object and hypotheses

Use precisely shared ACTUAL_OBJECT_AND_SPACES.md v001: smooth bounded actual materials closure(A) strictly inside B, positive separation, connected shell Omega=B\closure(A), and both actual coefficient-one p=exp(ik d.x) sound-soft responses. The entire material, entire boundary and own exterior of each material are connected. Handles are allowed. This is the nested construction subclass, not all CB. All physical fields below are evaluated only on their own exteriors.

Write q_B=partial_nuB U_B, f=U_A|Gamma_B, w=U_A-U_B in G_B. Let E_B be the outgoing Dirichlet solution operator on the WHOLE G_B, Lambda_B its true exterior normal derivative, and T_B its complete far-field operator in the convention

    E_B z(r theta)=exp(ikr) (T_B z)(theta)/(4 pi r)+O(r^-2).

These are analysis operators; z is not a physical source control. In particular w=E_B f and T_B f=F_A-F_B. No interior Dirichlet inverse is used.

## First calculation: an exact signed necessary condition

Green's identity for the actual U_A on the complete shell gives

    Im integral_GammaB conjugate(f) partial_nuB U_A = 0.       (1)

The entire inner wall contributes zero because U_A=0 there. On the outer wall the derivative is q_B+Lambda_B f. The outgoing Green identity for E_B f, with inner exterior normal -nu_B, gives

    Im integral_GammaB conjugate(f) Lambda_B f
      = k/(16 pi^2) ||T_B f||^2_L2(S2).                        (2)

Thus every ACTUAL nested pair satisfies

    Im integral_GammaB conjugate(f) q_B
      = -k/(16 pi^2) ||F_A-F_B||^2_L2(S2).                    (3)

All angles and tails occur in (2)-(3). The sign is fixed by the declared far-field and normal conventions. If the left side is zero, outgoing uniqueness gives f=0 and full matching in G_B. In particular a nonzero actual error cannot equal h q_B on the whole wall for a real h. No division by q_B, nonzero-normal hypothesis, spectral simplicity or artificial phase choice was used.

Classification: (1)-(3) by themselves are a conservation/interface calculation, not a new mechanism or existence/exclusion theorem. They do not contradict a zero and do not supply one. They are saved to make the next genuinely different input precise.

## Changed substantive input: actual plane source versus the radiation Hilbert range

The first nonautomatic test is whether the ACTUAL q_B admits a bounded full-radiation source-work estimate

    |integral_GammaB conjugate(z) q_B|
      <= C ||T_B z||_L2(S2)   for every smooth complex z.       (4)

This is an estimate on the same true exterior and actual source, not a choice of free physical loading. It would be needed by a route that controls all source work using only the complete radiated norm. A missing bounded representer in (4) is not a physical counterexample.

Proposed exact obstruction, to be checked next: mixed reciprocity gives

    T_B z(theta)=integral_GammaB z(y) q_B(y;-theta) dS(y),      (5)

where q_B(.;eta) is the actual response normal to the auxiliary incident plane exp(ik eta.x) on the SAME B. If (4) held, a Hilbert-space extension of its functional would represent q_B by T_B^* a with a in L2(S2). Taking conjugates in (5) would identify conjugate(q_B(.;d)) with the total normal of an L2 Herglotz incidence. Both total fields vanish on the whole wall, so Cauchy uniqueness would identify that field with conjugate(U_B(.;d)) throughout G_B. An L2 Herglotz incidence tends uniformly to zero at spatial infinity, whereas the conjugate of the coefficient-one actual plane response has modulus tending to one. Contradiction.

This is the concrete next derivation: check (5), conjugations, function spaces and infinity argument, then inspect directed nearest priors. It uses no finite angular cutoff and no replacement of p by an L2 incidence.

## First unpaid physical arrow

Transfer a source/radiation range obstruction or a signed constraint to the ACTUALLY ATTAINABLE real-wall correction set with a useful strong-norm bound, retaining both source derivatives and nonlinear/reach/separation budgets. Arbitrary traces z in (4) are diagnostic tests, not shown attainable by A and B. Failure of (4) alone cannot disprove source-specific correction, isolated matching or CB uniqueness.

## Dependencies, limitations and reproduction

Only the complete Green identities, outgoing uniqueness, same-geometry forward linearity and boundary Cauchy uniqueness are used. Reproduce (1) on Omega and (2) on G_B truncated at a large sphere, then let the sphere radius tend to infinity with the stated full far-field convention. No floating computation, spectrum truncation, external-paper result, verifier or Lean call is used. All mandatory T031 files were read as AUTHOR_RESEARCH, never as accepted premises.

Service status NOT_SUBMITTED. Formalization NOT_FORMALIZED. No attained pair, controlled near-root, protected range or terminal conclusion is claimed.
