# C136 — fixed-plane source separation, working proof

Verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY.
This is the sole author's evolving manuscript. It is not an independently accepted proof.

## 1. Frozen statement, hypotheses, and physical bridge

The exact target is Section 3 of `data/c136.md`: for every stated smooth strictly nested pair, with fixed k>0, d in S² and p(x)=exp(ik d·x), exclude an e in the **whole** complex space E=ker(Delta+k²) intersect H¹_0(D_+\closure(D_-)) for which S_+r_e=p throughout D_+. Normals nu_± point from each material into its own fluid. Both q_e and r_e are conormals of this same e. All multiplicities, kernels, both complete walls, hidden fluid and outgoing responses are retained. No analyticity, convexity, simple-spectrum or small-frequency assumption is added.

C135/PROOF.md Sections 1–4 were read in full. Its physical bridge has the correct signs: e=S_+r_e-S_-q_e in the whole shell and the difference is zero off its closure. If S_+r_e=p in D_+, then U_±=p-S_±(q_e or r_e) in the **own** exteriors are the physical Dirichlet solutions, equal on G_+, with U_-=e in the shell. Conversely, equal full far fields give equality on connected G_+ by Rellich and continuation, and restriction of U_- to the shell supplies e and its actual correlated conormals. For a single obstacle, the piecewise function p in the material and -u^s in its exterior has source -(partial_nu U)delta_Gamma and equals the outgoing single layer. This proves the converse interior reproduction. It does not continue a physical homogeneous field through material.

The checked C135 packet001 establishes only the stated first-order Dirac-derivative construction. Its native `correct` is bound to three immutable files and is not inherited by C135's other calculations or this manuscript. No derivative countertest is repeated here.

## 2. Selected implementation and explicit predecessor correction

The coordinator supplied three exact C134/B1 antecedents, bound by `data/c136.refs/SOURCE_BINDINGS_002.json`; all three were read completely. FIRST_DERIVATION_001 already contains (2.1) below, DERIVATION_002 contains the complete 3-by-3 source/radiation matrix and its strict positive definiteness, and PRIOR_DELTA_004 identifies these as B29 REUSE. Accordingly **all first-order annihilator, full-wall source, phase-current, force-sign and radiation-matrix calculations in this section are reused preparation and contribute zero new coverage**. The earlier selection of this route was made before that targeted source delivery. It is not an assertion that the mechanism is false; any continued use must supply a genuinely new elimination or nonzero pairing.

Put A_d=d·grad-ik. The intended new constraint will be sought from the **actual outgoing fields** A_d U_±=A_d u^s_±, keeping their full wall sources. A_d p=0 is specific to the original fixed plane. This is an exact operator on the original fields, not a change of incidence or an additional observation.

For a general complete smooth wall Gamma bounding material D, let nu be material outward, H=div_Gamma(nu), a=d·nu, d_T=d-a nu, and t=partial_nu U. On a zero Dirichlet wall, the exact Cauchy traces are

    V:=A_d U,   V|Gamma=a t,
    partial_nu V=div_Gamma(d_T t)-ik t.                 (2.1)

Indeed grad U=nu t; the boundary Helmholtz equation gives partial_nu²U=-H t, and Hess U(nu,tau)=partial_tau t for tangential tau. Consequently partial_nu(d·grad U)=d_T·grad_Gamma t-aHt. Since div_Gamma d_T=-aH, (2.1) follows. These derivatives are taken in the actual fluid collar; no wall portion or grazing set a=0 is removed.

For the full shell apply the same formula to q_e on Gamma_- and r_e on Gamma_+, with the displayed material normals (the shell integration normal on Gamma_- is their negative). The standard Green pairings are already fully paid in B1. In its FF4 convention, with J_t=Im(conjugate(t) grad_Gamma t),

    integral_Gamma [sym(nu tensor J_t)-k|t|² sym(nu tensor d)]
      = k³/(16pi²) integral_S² (omega-d) tensor (omega-d)|F(omega)|² >0. (2.2)

The matrix equality holds on both complete walls with the same F. Subtracting it gives zero. Its joint two-wall radiation matrix has the diagonal kernel (a,a), so separate positive definiteness supplies no injectivity for the actual matched pair. The exact exterior DtN equation Lambda(at)=div_Gamma(d_Tt)-ikt is likewise an existing necessary condition. None of these reused identities is being prepared for a new review packet.

## 2A. Source distribution retained by the selected operator

For any actual obstacle, let U^0 be U in its own fluid and zero in its material. Then L U^0=t delta_Gamma. Since U has zero trace, A_d U^0 is exactly the zero extension of V=A_d U, without a first-derivative delta. Its full source is

    L(A_d U^0)=A_d(t delta_Gamma).                       (2.3)

In weak form, for a compactly supported smooth test phi,

    <A_d(t delta_Gamma),phi>
      = integral_Gamma t[-d·grad phi-ik phi]
      = integral_Gamma [div_Gamma(d_Tt)-ik t]phi
          - integral_Gamma a t partial_nu phi.          (2.4)

Thus (2.4) retains the monopole and normal dipole, including all curvature in the surface divergence; omitting either does not give the actual outgoing V. For the compact shell extension e^0, the source is the exact difference A_d(q_e delta_Gamma- -r_e delta_Gamma+). This distributional rewriting is also preparation, not a new independent constraint.

## 3. First unproved line

It remains unproved that the correlated two-wall source equations for A_d U, including their outgoing response, force a contradiction with S_+r_e=p in all D_+. No sign, separation functional, or uniqueness conclusion is asserted at this checkpoint.

## 4. Scope and reproducibility

All steps above are exact smooth PDE/Green calculations. Reproduce (2.1) by the tangential/normal Hessian decomposition and the boundary Helmholtz equation. No floating-point scattering, optimization, geometric scan, finite-mode truncation, or Lean run has occurred. Further checkpoints must retain the actual source formulas and update this first gap.
