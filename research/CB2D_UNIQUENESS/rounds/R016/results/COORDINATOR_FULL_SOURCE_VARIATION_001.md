# Complete source cost on a truly spectrum-locked geometry

R016 coordinator author calculation, 2026-10-21 UTC. CHECKPOINT; no independent acceptance. This is a mathematical first-variation calculation, not a new original-pair exclusion, near-root, paid nonlinear step or replacement main. Numerical probes are discovery only. It is withheld from P/C's independent first drafts.

## Fixed object and dependencies actually read

Keep the original fixed unit plane and the original normalization. Let a smooth strictly nested pair have walls Gamma, Sigma and annulus A. Material normals point into fluid. Assume a particular smooth real deformation path preserves the COMPLETE Dirichlet kernel at k^2, of locally constant finite real dimension r, with its complement separated. This is a hypothesis on this construction path, never a restriction on general N2. It is not supplied by approximate eigenvalues.

Full carrying reads: R015 MAIN003 (entire source/Poisson/kernel-jump proof), MAIN004 (entire proof, including a separate read of the section omitted from the first tool's truncated display), R001_FULL_SOURCE and ERRATA, original PROBLEM, R015 REPORT/INVENTORY/REVIEW_SCOPE, R016 TASK/MATH_START/SOURCE_MAP/MANIFEST. R015 C003 section 9 was located by a targeted search; it is not represented here as a full numerical certificate read. MAIN004 remains author-only. None of its acceptance is inherited from MAIN003.

The following uses the standard smooth exterior Dirichlet shape derivative, derived by differentiating the equation and the actual zero trace. Let phi_j be a real smooth basis of the COMPLETE kernel, psi_j its outer normal derivative, N its complex span, and q=q_Omega the ACTUAL outer normal source of the original plane. Set

    n = P_N q = sum a_j psi_j,  e=q-n,
    E = integral_Sigma |e|^2 ds.

The coefficients a are determined by the full Gram equation, not additional physical controls. The trace of every kernel function is zero on BOTH walls. Its full outer normal restriction is injective by zero-Cauchy unique continuation, so the Gram is positive definite at this fixed rank. All modes in the kernel and the full infinite-dimensional source remain.

Let h,g be the inner/outer material-normal velocities, and kappa=div_tau nu on Sigma (a circle has kappa=1/R). Let u_a=sum a_j phi_j and j=partial_nuD u_a on Gamma. In Eulerian variables choose the derivative z of this kernel combination with the coefficients frozen at the current a. Because the path is exactly locked,

    Lz=0 in A,  z|Gamma=-h j,  z|Sigma=-g n.       (1)

A change in the basis gauge or in the minimizing coefficients adds a kernel function; its outer normal lies in N and disappears when paired with e. The full kernel compatibility of (1) is part of exact locking, not an automatic solution of arbitrary boundary data.

## Full moving-wall derivative

The actual exterior Eulerian derivative U' is outgoing, solves L U'=0, and has trace -g q on Sigma, since the incident p is fixed in physical coordinates. Hence

    qdot = -Lambda_out(g q) - kappa g q.            (2)

Indeed the normal-variation term pairs with tangential grad U=0, and L U=0 plus the full zero boundary trace gives partial_nu^2 U=-kappa q. For the shell combination the corresponding derivative is

    ndot = partial_nu z - kappa g n,

up to the annihilated kernel gauge/Gram-coefficient contribution. Differentiating both the integrand AND ds in the full physical norm gives

    E' = -2 Re int_Sigma bar(e)[Lambda_out(gq)+partial_nu z]
         -int_Sigma kappa g |e|^2.                 (3)

In particular the curvature/transport term is not optional. With the unitary reference-wall pullback, its same contribution is distributed between the half-Jacobian source derivatives. Dropping it would give a different objective.

Because e is perpendicular to ALL outer kernel normals, the reduced annular solution w=P_A e from MAIN003 exists: Lw=0, w|Gamma=0, w|Sigma=e, w perpendicular to the complete kernel. Green's identity for z and bar(w), remembering nu_A=-nu_D on Gamma, yields

    int_Sigma bar(e) partial_nu z
      = int_Gamma h j partial_nuD bar(w)
        -int_Sigma g n partial_nuOmega bar(w).     (4)

The complete adjoint exterior map is Lambda_out*=Lambda_in. Thus the actual shape gradient is

    E' = int_Gamma h G_Gamma + int_Sigma g G_Sigma,

    G_Gamma = -2 Re[j partial_nuD bar(w)],
    G_Sigma = 2 Re[n partial_nuOmega bar(w)]
              -2 Re[q overline(Lambda_in e)]
              -kappa |e|^2.                       (5)

The incoming solution is only an adjoint mathematical test; it is not a second physical incident wave. Every term is evaluated from the same geometry and the original q. No interior or exterior source remainder has been removed.

For an exactly fixed doublet (or general r), tangent velocities obey the COMPLETE real symmetric matrix constraint

    int_Gamma h alpha_i alpha_j
       -int_Sigma g psi_i psi_j = 0 for all i,j,   (6)

where alpha_i=partial_nuD phi_i. When the derivative of these independent spectral constraints is onto, stationarity of E on the locked path family would imply a real symmetric multiplier matrix C such that

    G_Gamma=sum C_ij alpha_i alpha_j,
    G_Sigma=-sum C_ij psi_i psi_j.                 (7)

The pairing convention absorbs redundant off-diagonal coefficients. Without an onto constraint chart, (7) is NOT inferred merely from a formal tangent kernel. Equations (5)-(7) are a computable actual-source restriction on constrained critical points, not a proof that critical points are roots or that roots exist. They do not supply a global descent path, an error bound, a shape budget, or convergence.

## An exact harmonic test before numerical evaluation

At k=1, d=(1,0), a=j_(1,1), b=j_(1,2), use the proposed complete doublet only once its full-spectrum claim is justified. On the exact circular geometry,

    q_m=-2 i i^m/[pi b H_m^(1)(b)],
    f_m=J_m(b)Y_m(a)-Y_m(b)J_m(a).

The actual q has q_-m=q_m. The projection onto modes +/-1 is n=2q_1 cos(theta). For m!=1 define

    B_m=-2q_m/[pi a f_m], B_1=0,
    A_1=2q_1 J_1'(a)/J_1'(b).

Then j=A_1 cos(theta) and partial_nuD w=B_0+2 sum_(m>=1) B_m cos(m theta). For the single inner velocity h=cos(ell theta), g=0,

    E'=-2 pi Re[A_1 overline(B_(ell-1)+B_(ell+1))], ell>=1. (8)

Every source mode is retained in the analytic calculation. Only two Fourier modes contribute to THIS first variation by exact full-circle orthogonality, not by truncating the actual field. Velocities with ell!=0,2 satisfy the first-order doublet constraint. A genuinely exact locked path then requires actual higher-order compensators and their geometry budget.

The separately preserved standard-library floating probe evaluated (8) at numerically approximated exact zeros and found values about 26.2641 for ell=1 and -11.2284 for ell=3. These values are NOT interval-certified signs, and no new geometry was evaluated. Its 100-term J/Y evaluation has no published tail certificate. The first mpmath script failed because that package was absent; the failure is retained, no environment was modified. No certified nonlinear decrease follows from these observations.

## Cheap symmetry filter changes the interpretation

R015 C003 section 9 already observed the relevant parity issue. It must not be renamed a new discovery: if both nested materials are invariant under reflection about the incident axis, the actual fields are even. If the COMPLETE even real shell kernel is one-dimensional, any hypothetical same-data shell field is one complex multiple of a real eigenfunction. A fixed phase then makes one real component vanish on the open shell; unique continuation makes it vanish on the connected original exterior. At infinity this contradicts the original coefficient-one plane plus a scattered term tending to zero. Thus this complete symmetry/multiplicity class is excluded. If other even resonances exist, the rank-one premise fails and they cannot be deleted.

In particular the cosine-only tangent tests above preserve that symmetry at first order. They cannot be used to recommend optimizing a symmetry-preserving locked family once its complete even rank is one. All sine velocities have zero first variation at the circular base by exact parity; a symmetry-breaking route must pay second-order or genuinely finite-amplitude source effects, not just re-label a cosine descent. A combined asymmetric direction can have a cosine descent contribution, but that alone gives no evidence of a root.

First unproved step: produce an actual symmetry-breaking, exactly locked finite geometry change with paid FULL source/physical-response improvement and a usable continuation budget, or derive a full original-source obstruction beyond this symmetry class. Neither (5) nor a negative formal derivative pays it. U/B, certified near-root and general N2/X2/X0/M remain unresolved.
