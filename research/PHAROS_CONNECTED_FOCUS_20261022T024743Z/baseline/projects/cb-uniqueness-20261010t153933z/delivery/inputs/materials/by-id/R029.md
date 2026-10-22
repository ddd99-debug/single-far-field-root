# B007 — complete hidden-cell energy pairing does not turn support into positivity

AUTHOR_RESEARCH. This is the concrete next calculation for M's all-wall-support challenge. It uses BOTH actual original-p responses and their complete source system on the hypothetical matched pair, not a Schur matrix or an arbitrarily loaded example. The identities are standard Green identities; the contribution here is the exact test of the proposed additional support constraint and its failure point.

## Hypotheses and spaces

Retain the hypothetical actual distinct matched CB pair, with no shared relatively open wall, and the explicitly scoped finite transverse/Lipschitz comparison chart. Let H range over ALL bounded common-fluid components. Let Y1,H=Gamma1 intersect boundary H away from seams, Y2,H=Gamma2 intersect boundary H away from seams. Their material-to-fluid normals are nu1,nu2, while the outward normal of H on Yj,H is -nuj.

W_j and V=W1-W2 are H1_loc mathematical zero extensions. Under equality on E, V is compactly supported and hence in H1(R3). Actual q_j is smooth on its whole original wall. All boundary pairings below can be read as H^{-1/2},H^{1/2} dualities. At finitely many transverse seams the weak formula retains the full traces and produces no deleted or invented edge source.

Set

    Q_X(v)=integral_X (|grad v|^2-k^2|v|^2).

This is the Helmholtz energy form, NOT a positive norm on an arbitrary large cell.

## 1. Complete original source identity

Testing (Delta+k^2)V=q1 delta_Gamma1-q2 delta_Gamma2 against conjugate(V) gives

    Q_R3(V) = -<q1, gamma1 V> + <q2, gamma2 V>
            = <q1, gamma1 W2> + <q2, gamma2 W1>.    (B7.1)

Both signs in the final sum are PLUS: gamma1 V=-gamma1 W2 and gamma2 V=gamma2 W1. The dual pairing is linear in the normal and conjugate-linear in the value.

The paired cross value is zero on exposed wall portions because of actual exposed equality and the opponent zero wall. It is zero on buried wall portions because of OWN-material zero extension, not physical continuation. Thus only the actual hidden parts remain:

    Q_R3(V)=sum_H [I1,H+I2,H],
    I1,H=integral_Y1,H q1 conjugate(U2),
    I2,H=integral_Y2,H q2 conjugate(U1).            (B7.2)

Every density here is the actual coefficient-one-p normal. There is no independent choice of a real phase, trace or flux on a cell.

## 2. Both actual hidden Cauchy datasets

Green's second identity on each H, for U1 and conjugate(U2), gives

    0=integral_boundary H
          (partial_nH U1 conjugate(U2)
                 -U1 partial_nH conjugate(U2))
      =-I1,H+conjugate(I2,H).

Therefore

    I1,H=conjugate(I2,H),
    Q_R3(V)=2 sum_H Re I1,H.                      (B7.3)

This retains the complete VALUE and NORMAL datasets. The identity says that the two hidden cross fluxes are conjugate; it does not say either is zero or positive. The actual p has already fixed them through the two full forward problems, but gives no extra sign in this calculation.

## 3. Compatibility with complete aperture matching

Suppose the exact completion B6.1 is realized, only as a conditional test. Each whole true-fluid pocket Omega_j has a Dirichlet eigenfield phi_j, so

    Q_Omega_j(phi_j)=0.                            (B7.4)

This zero includes the hidden H contributions. Partitioning the pockets into the discrepancy regions and all H gives

    Q_R3(V)
      =sum_H [Q_H(U1-U2)-Q_H(U1)-Q_H(U2)].         (B7.5)

On H the only nonzero own-field boundary contribution for U1 is on Y2,H, and for U2 on Y1,H. Expanding Q_H(U1-U2), or directly using Green's first identity with the two zero own-wall traces, shows that the bracket in B7.5 is exactly I1,H+I2,H. Thus B7.5 and B7.3 are the SAME constraint. No extra energy equation is supplied by all-wall support.

If the actual fields happened to agree on a hidden H, their common restriction would have zero trace on all boundary H, and would itself have zero Helmholtz energy. In that case the corresponding hidden term vanishes. The discrepancy cells can still carry nonzero resonant fields with zero value traces and nonzero source jumps. Their CLOSED support may be connected through original-wall seams. None of this proves such a pair exists; it shows support connectedness does not contradict the complete equations.

## 4. First unsupported positivity step

Trying to infer V=0 from B7.3 would require a sign/coercivity inequality for Q on the actual full comparison geometry, or a new source-specific sign/vanishing theorem for every Re I1,H. A004 provides neither. Full support of q_j and connected support of V say that certain distributions are not locally zero; they do not give a sign to these complex cross pairings.

The positive incident energy cannot simply be inserted on the right: the shared incident p cancels in V, and its remaining information is encoded in the actual q_j. Replacing the hidden component pairing by the full obstacle optical theorem would remove part of the original wall. FULL C088 R2 already rejects this type of component-versus-complete-source substitution for a common background; its general actual substitution remains equivalent to the matching problem.

For the fixed B001 stress geometry, the explicit coercivity B4.5 DOES apply and rejects matching. For the legitimate unspecified full-size possibility under attack here, it has not been established, and no scaled version of the B001 seed is introduced. Resonance and hidden coupling remain intact.

## Outcome and reproducibility

The complete actual-source energy relation is B7.1–B7.3. The full aperture system satisfies it exactly by B7.4–B7.5. Hence all-wall support and exact aperture matching coexist at the level of the complete equations; no extra coefficient restriction or physical contradiction has been derived from support alone.

First open arrow: obtain a new actual-p constraint on these full hidden cross pairings / resonant completions, beyond the standard identities, or construct the two legal full completions. No complete carrying result exists, so verifier NOT_SUBMITTED and no independent acceptance is claimed.

Reproduce the signs with nu_j directed solid-to-fluid, n_H=-nu_j on its own boundary portions, and source equation with PLUS q1 and MINUS q2. Derive B7.1 globally before restricting to H; this is what prevents losing a whole-wall source. No floating computation, new illumination, local free field, source repair, hidden-cell deletion, finite mode selection, or physical monodromy is used.
