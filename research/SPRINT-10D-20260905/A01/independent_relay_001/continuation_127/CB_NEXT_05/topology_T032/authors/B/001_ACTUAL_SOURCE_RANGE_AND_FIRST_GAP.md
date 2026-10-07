# B001 — actual-source two-phase range calculation and first gap

AUTHOR_RESEARCH. This is a counterattack on a proposed correction arrow, not
an exclusion of a physical pair. No root or near-root is assumed in sections
1–2. The root-conditioned statement in section 3 is explicitly conditional.

## 1. Exact object, normals and complete output

Use the shared separated nested pair, with nu_A,nu_B pointing out of the
respective materials. Let f=U_A|Gamma_B, q_j=partial_nu_j U_j, and Lambda_B
be the full outgoing DtN in the OWN exterior of B. The outgoing physical
difference w=U_A-U_B is evaluated only in G_B. Write its complete far field
as w(r theta)=exp(ikr) F(theta)/(4 pi r)+O(r^-2). No angular projection occurs.
The exact identity partial_nuB U_A=q_B+Lambda_B f is M001's interface.

## 2. Nonlocal actual-source constraint, including its exact limitation

Green's identity for the actual U_A in the whole shell gives

    Im integral_GammaB conjugate(f) (q_B+Lambda_B f) = 0,

because U_A vanishes on its entire own wall Gamma_A and k is real. For an
outgoing solution of trace f the exterior flux identity in this normalization is

    Im integral_GammaB conjugate(f) Lambda_B f
       = k/(16 pi^2) integral_S2 |F|^2.

The sign uses the material-outward normal on Gamma_B: the outward normal of
the truncated exterior at its inner boundary is -nu_B. Consequently

    Im integral_GammaB conjugate(q_B) f
       = k/(16 pi^2) ||F||_L2(S2)^2.                       (B1)

Every quantity comes from the same two ACTUAL original-plane problems.
This is not a free boundary-source relation. It retains both phases and the
complete radiation tail. In particular the left side cannot be arbitrarily
assigned independently of the whole outgoing difference.

(B1) is a standard Green/radiation consequence and is classified PREPARATION,
not the requested new physical obstruction. Its positivity does NOT imply
F=0, does NOT exclude F=0, and supplies no coercive lower estimate on f.
It must not be sold as new CB uniqueness. This first derivation alone changes
no realization question. The changed substantive input below is REAL inner
wall movement and the range of the induced missing outer phase.

## 3. Exact first nonautomatic range check at a hypothetical matched pair

Assume only for this section that the selected pair is exactly matched, so
f=0 and U=U_A in Omega has BOTH complete zero walls and normals q_A,q_B.
Let h_A be any smooth REAL inner material-normal velocity; hold B fixed.
Let psi be the actual Eulerian shape derivative of U_A. It is outgoing,
solves the homogeneous Helmholtz equation in G_A and has full trace

    psi|Gamma_A=-h_A q_A.

There is no derivative of p: the original k,d and coefficient are fixed.
Put t=psi|Gamma_B. Applying Green's second identity to psi and conjugate(U)
in the shell, with shell normal (-nu_A,+nu_B), gives

    integral_GammaB t conjugate(q_B)
       = - integral_GammaA h_A |q_A|^2.                  (B2)

The right side is real for every allowed control, WITHOUT division by a
normal, a simple eigenvalue, or a finite spectrum. Therefore the complete
phase-control operator

    K h_A = Im(conjugate(q_B) t)

satisfies

    integral_GammaB K h_A = 0.                          (B3)

Thus constants lie in its real adjoint kernel. Real outer wall motion adds
h_B q_B to the trace derivative at the matched pair and does not change
(B3). Both walls together still have this scalar restriction. A claimed
surjection onto arbitrary complex outer traces, or arbitrary missing-phase
functions, is false at a root. This is a concrete actual-source cokernel,
not a dimension count or an arbitrary matrix example.

At a nonroot, t still denotes the actual inner derivative with B fixed.
The SAME Green calculation now gives

    Im integral_GammaB conjugate(q_B) t
      = Im integral_GammaB [conjugate(f) Lambda_B t
                            -t conjugate(Lambda_B f)]
      = 2 k/(16 pi^2) Re integral_S2 conjugate(F) T,     (B4)

where T is the full far field of psi. The last equality is the polarized
outgoing flux identity. This is also the derivative of (B1) with B fixed.
The source-specific target's scalar component is quadratic in F, whereas
the adjoint defect in (B4) is linear in F. Therefore (B3) is NOT a proof that
the actual nonlinear correction is impossible: (B1) already restricts its
target. Generic lack of surjectivity and failure for the actual target are
different statements.

## 4. First unpaid quantity and change of route

The exact unpaid quantity for A's next proposed phase-control step is a
source-specific solution of its complete real correction equation, with
the actual target satisfying its radiation constraint, plus the associated
strong norm and nonlinear remainder bound. The standard source identity
(B1) and the cokernel test (B3) do not pay or disprove that quantity.

My independent static dilation/pressure trial was stopped as a novelty route:
the targeted C107 statement 0a4e0aa72763f3a27e66b89891d84f405558cff7 already
states stronger original-class pressure, dilation and first-contact results.
Only that statement was read; its proof and acceptance are not being imported.
No new theorem is claimed from that abandoned direction.

Next substantive attack: inspect A's actual proposed inner-to-outer correction
against (B2)–(B4), then examine its NONLINEAR source-specific compatibility
instead of replacing the problem by an arbitrary range-surjectivity test.

## 5. Scope, costs and reproduction

No new physical state, protected range or terminal CB contribution is obtained.
No claim of a bounded inverse, finite correction, reach/gap control, cumulative
C-infinity convergence or analytic-width control is made. The equations use
only smooth fixed geometries and the supplied smooth exterior shape derivative
interface. Reproduce the signs by retaining n=-nu_A on the inner wall in
Green's identity; reproduce the constant by integrating |exp(ikr)F/(4 pi r)|^2
over the complete large sphere. No numerical computation is involved.

Evidence remains AUTHOR_RESEARCH; NOT_SUBMITTED; NOT_FORMALIZED.
