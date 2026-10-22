# 002 — reciprocity test on the same actual source, and the remaining adjoint load

Author research; no new region or accepted carrying theorem. This continues 001, within the exact attained family whenever its full real response is paid. All controls remain free real unknowns. No source law or phase-average argument is imposed.

## 1. Direct physical Green test

Let Omega=B\closure(A), and write the SAME phase-normalized exact current total field as U_R+zeta U_I, with real Helmholtz fields U_R,U_I vanishing on both whole walls. For any genuine entire source f, W_f=e^(-i chi)(f+P_A[-f|A]) is the actual source response and vanishes on A, but generally not on B. Green's bilinear identity, applied to U_R or U_I and W_f, gives separately

    integral_B b_R W_f dS=0,
    integral_B b_I W_f dS=0.                          (G1)

Each equality is complex: apply the real identity to each component of W_f. The shell's inner outward normal is opposite the material normal; its contribution vanishes because BOTH inner values are zero. No outer value of W_f is set to zero. In particular (G1) applies to the complete q0 source response at the actual changed geometry, and to BOTH Q_j source responses.

For an inner datum g, let E g be actual outgoing propagation. The same Green calculation instead gives

    integral_B b_R E g dS=integral_A a_R g dS,
    integral_B b_I E g dS=integral_A a_I g dS.          (G2)

Consequently inserting g=a H_A yields

    integral_B b_R A H_A dS=0,
    integral_B b_R e(f)dS=0.                          (G3)

For the first equality, its determinant is a_R a_I-a_I a_R; for the second use (G1). These are the precise weighted constant redundancies from the reused proof, reconstructed without treating the reports as premises.

## 2. What the physically positive flux cannot do here

The antisymmetric flux functional F -> integral Im(conj(b)F)dS equals v integral b_R JF dS. By (G1) it vanishes on ALL genuine source mismatches, including the actual q0 and Q1,Q2. It cannot be the signed control functional for any nonzero n: the latter must take values n_j on Q_j because Pi(Q_j)=e_j. Thus substituting the available shell flux for the signed adjoint pairing in 001 would erase precisely the two actual control coordinates.

This is a failure of that particular reciprocity-to-sign substitution, not a theorem that no source-specific sign estimate can exist. The physical outgoing energy form is diagonal/Hermitian in a scattered field, whereas 001 pairs one particular mismatch with the moving current normal and the full compatibility adjoint. No equality between these forms has been proved. The total U and the auxiliary W_f are not homogeneous outgoing fields.

There may be additional shell eigenfunctions. No completeness, eigenvalue simplicity or assertion that U_R,U_I span the eigenspace is made. Their two directly available Green identities prove (G1)–(G3), and no further sign.

## 3. Exact source-specific shape cancellation

Let H_S(f) denote the inner speed in the complete augmented response to the explicit source rate f, with its control rate -Pi(f). From 001's full high solve,

    H_S(f)=h(f)-sum_j Pi(f)_j h(Q_j).

It is real-linear, H_S(Q_j)=0, and H_S(I)=0 because M I=0. At an actual differentiable fixed-label family, H_S(p-q0)=H_A,t. Write the COMPLETE current incidence as I=q0+t V(d), V(d)=p-q0+sum d_jQ_j. Therefore

    H_S(q0)=-t H_A,t.                                (G4)

This is an exact actual-source cancellation with all high and control feedback, not a norm bound for a truncated source. It is only a reuse consequence of the same full response and family. It shows why bounding the q0 correction by an arbitrary large source norm can be wasteful. It does not bound H_A,t on a new domain.

## 4. First concrete dual-residual estimate and its unpaid term

Take any two continuous real high-dual trial rows Psi on the current normalized high space, retaining every actual coefficient. Define

    D=L-Psi T,
    Chat(f)=Psi N_Q P_ge3 e(f)-P_12 e(f),
    Khat=[Chat(Q1),Chat(Q2)].

Here D is an infinite-column defect, even if Psi has finite support. Then the full exact response gives

    Khat Pi(f)=Chat(f)+D H_S(f).                      (G5)

Proof: C(f)=Chat(f)+D h(f), K=Khat+D[h(Q1),h(Q2)], and K Pi=C. In particular, on the same actual family,

    Khat Pi(q0)=Chat(q0)-t D H_A,t.                   (G6)

Whenever Khat is invertible, the genuine signed source estimate is

    |n dot Pi(q0)-n dot Khat^-1 Chat(q0)|
       <= t ||n^T Khat^-1 D||_(X*) ||H_A,t||_X.       (G7)

This is source-specific: its error uses the actual physical speed, not the generally large free q0 load. It is a useful candidate only if Khat, the ENTIRE weighted dual defect, and the actual speed have independently paid bounds. No finite-support defect is claimed at deformed walls. C111's exact finite seed defect had finite support because its original seed operator is banded; the current operator has deformed multipliers and full off-diagonal return. A one-sided output tail is insufficient to bound this D.

After division by t^2 the error is ||n^T Khat^-1 D|| ||H_A,t||/t. A frozen approximate seed dual with a nonzero defect does not automatically make this uniformly small. Even an exact seed dual still needs the quantitative moving-state defect and actual velocity bounds. This is the first nonautomatic computation of this route; no missing bound is filled by declaring a forward complex inverse to be the complete real inverse.

## 5. Scope and source reading

G1–G4 reconstruct old local implications. G5–G7 are an elementary exact dual-defect organization of the actual forcing, related to C111 PROOF 2–4; no full-corpus-firstness claim. No new interval, zero-control state or terminal control evidence is established. Their useful extension must be compared to the WHOLE C105 complex/state/source/section neighborhood, not merely tau_old or u=.09.

Hostile substitution constraint retained: q0 and V(d) separately need not vanish on B. Their individual geometry derivatives always retain tangential trace transport, full inner-normal outgoing response, moving normals/area, chart acceleration and mixed sources. G4–G7 use the complete current zero field only; they do not delete any such term from a separate q0/V Hessian.

Reproduction: Green on the actual shell for G1–G3; substitute the full real response for G4; multiply the exact high/low decomposition for G5–G7. No numerical solve, finite proxy, service call or public search was used.
