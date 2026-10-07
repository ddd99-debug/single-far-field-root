# Full physical compatibility after centering

Status: author research, not a completed continuation theorem. The complete real adjoint and nonradiating/radiating distinction were already derived in C099 B, PROOF.md §§2–4. This note applies them to the explicit C100 source slope and new centered control rather than counting those formulas as new results.

## 1. Actual spaces and source

At one exact nested double-wall state let Sigma=boundary A, Gamma=boundary B and Omega=B\closure(A). All boundaries are smooth, the full exteriors are connected, and the relevant shell is connected. U=g+w is the actual inner response with U=0 on both complete walls. Put a=partial_nuA U, b=partial_nuB U, E=Tr_Gamma P_A and M f=f|Gamma-E(f|Sigma). The normals point outward from each material; the shell normal is -nuA on Sigma.

For real velocities h,t the full differential is

    L(h,t)=-E(a h)+b t.

The L² real Hilbert spaces used next are completions for a range test, not an assertion that L² shapes are legal material deformations. Any final solution needs the specified smooth/analytic velocity regularity, all q-zero divisibility and a cumulative legal geometry estimate.

The actual forcing on the unaugmented affine path is e=-M f, where

    f=p-q0+(1-t)partial_lambda q0 dot lambda.

At an original-plane exact endpoint M p=0, so e=M q0. No near-root or such endpoint is asserted to exist.

## 2. Every shell resonance is retained, and its source compatibility is automatic

Let E_shell={phi in H1_0(Omega):(Delta+1)phi=0}, with its entire eigenspace, arbitrary multiplicity. For any entire Helmholtz f, the actual V_f=f+P_A[-f|Sigma] solves Helmholtz in Omega, has V_f=0 on Sigma and V_f=M f on Gamma. Green's second identity with conjugate phi gives

    integral_Gamma conjugate(partial_nuB phi) M f dS=0.             (R1)

Indeed both values of phi vanish, the inner value of V_f vanishes, and the only remaining boundary term is the displayed outer normal trace. Smooth regularity, or weak Green traces followed by density, justifies the identity. No extension through A and no Dirichlet inverse at resonance is used.

R1 holds for f=q0, p, the actual Q_j, R_lambda, translated regular modes and every genuine incident derivative. Thus no incident control can independently prescribe the corresponding shell-normal moments. They are constraints of the actual exterior response already, not free finite compatibility equations.

For comparison, applying the same identity to the inner shape field gives the exact full normal moment

    integral_Gamma conjugate(partial_nuB phi) L(h,t) dS
      =-integral_Sigma conjugate(partial_nuA phi) a h dS
         +integral_Gamma conjugate(partial_nuB phi) b t dS.         (R2)

These are the true two-Cauchy-data shell constraints, including all modes. The translation velocity satisfies them by its actual covariance field. Spectral multiplicity alone supplies no complete range theorem.

## 3. What centering actually changes in the adjoint

Use the real pairing (u,v)_R=Re integral conjugate(u)v. The complete complex adjoint E* yields

    L*psi=(-Re(conjugate(a) E*psi), Re(conjugate(b)psi)).

Let ell(h)=integral_Sigma m h with m=(x3-z(A))/|A|, the exact barycenter derivative. On the centered domain ker ell × L²(Gamma;R), the first adjoint component is its orthogonal projection to ker ell. Hence a centered annihilator is exactly a psi satisfying

    Re(conjugate(b)psi)=0 on Gamma,
    -Re(conjugate(a)E*psi)=rho m on Sigma for some real rho.       (R3)

At zeros of a or b these equations are retained as written. No division by either is used. In particular the centered annihilator need not be the old uncentered one.

If Q1,Q2 and R_lambda are admitted as three real incident controls, their response columns are M Q1,M Q2,M R_lambda. The actual annihilator further satisfies

    (psi,M Q1)_R=(psi,M Q2)_R=(psi,M R_lambda)_R=0.                (R4)

These are complete response pairings. No finite spherical truncation of psi, E or M is permitted.

For ANY proposed source forcing e, exact Hilbert range membership is equivalent to the existence of a finite constant C_e such that

    |(psi,e)_R| <= C_e [ ||Pi_(ker ell)(-Re(conjugate(a)E*psi))||²
                     +||Re(conjugate(b)psi)||²
                     +sum_j |(psi,M Qj)_R|²
                     +|(psi,M R_lambda)_R|² ]^(1/2)              (R5)

for every complex L² psi. The third-control term is omitted when that incident control is forbidden. Necessity is Cauchy-Schwarz; sufficiency is the bounded functional on the adjoint range, Hahn–Banach and Riesz argument already recorded in C099 B. Vanishing of the left side only on the nullspace proves closure-of-range membership, not R5 or an admissible analytic solution.

The C100 actual target at a plane endpoint is e=M q0; along the path it is the displayed -M f. No C_e has been established for either in a new distant geometry. The old local analytic isomorphism is a much stronger result in its specified weighted spaces, and cannot be replaced by this L² criterion.

## 4. Nonradiating modes do not exhaust the problem

The old incoming sourced representation constructs z_psi with zero inner trace, an outer jump -psi and incoming radiation. When its incoming far field vanishes, z_psi is zero outside Gamma and its shell restriction is an element phi of E_shell, with psi=partial_nuB phi. For such psi, R1 makes (psi,M f)_R=0 for every true incidence f. These source compatibilities are automatic even if the complete shell eigenvalue is multiple.

The additional centered condition R3 and old pointwise phase conditions still matter for whether such a phi is an annihilator. The argument does not say every centered or uncentered annihilator is nonradiating. For a radiating adjoint state, R1 does not apply, and its pairing with M q0 or with the new R_lambda may be nonzero or zero. No sign, lower bound or finite-dimensional spanning statement follows from the known two-control seed calculation.

Therefore the attempted repair 'center the geometry, add the translation-generator incidence, and invoke the same inverse' has an exact missing step: prove R5 in the required stronger analytic class for the actual forcing, or prove a complete Fredholm/radiating-adjoint characterization and the needed nonzero control pairings with quantitative bounds. The new incident coefficient must also tend to zero at the plane endpoint. This note supplies none of those facts by assumption.

## 5. Interpretation

The translation diagnostic is not a general uniqueness argument. The centering calculation is not a global construction. R1 rules out using arbitrary shell-normal moments as independent source knobs, while showing why those same moments do not obstruct the actual incidence variation by themselves. The unresolved issue is the remaining full real range and its geometry-compatible cost. CB and SC remain unresolved.
