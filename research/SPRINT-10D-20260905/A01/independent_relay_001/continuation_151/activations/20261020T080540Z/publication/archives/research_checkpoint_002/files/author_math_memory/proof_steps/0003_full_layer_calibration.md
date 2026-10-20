# Full layer calibration at an accessible nonreal contact

AUTHOR_RESEARCH. This is a mechanism calculation, not a new ambient-field theorem.
The fixed physical data and both phases are those of ACTUAL_CAUCHY_INPUT.md.

## 1. Precise one-sided hypotheses

Let V be an ACTUAL open target domain on which the original layer has a continuous physical root R(Z,S), smooth in the real source S and holomorphic in Z. Assume a compact nonreal limiting target set is reached from V, that all its q_D contacts are contained in finitely many source charts, and that on chart j a real coordinate u and a constant phase omega satisfy

    |partial_u Re(omega q_D)| >= c_j > 0.

Away from these charts require the actual root clearance, not merely absence of an atlas entry. Such hypotheses hold at the original supported contact approached through T, by the exact old source argument. They have NOT been established at a new missing inner-disk interface. If the root cover is cut, all bank faces are part of the integration domain.

Write each local layer as integral A(Z,u,v) Phi_sigma(q) du dv; A includes the actual density, cutoff and surface Jacobian. Set

    c_j = q_Zj/q_u,
    T_j A = partial_Zj A - partial_u(A c_j).

On a root-consistent patch with fixed parameter boundary, ordinary differentiation and integration by parts give the EXACT formula

    partial_Zj integral A Phi
      = integral (T_j A) Phi + integral_boundary A c_j Phi n_u d ell.

Here n_u d ell is the u-component of the oriented conormal in the parameter plane. For an interior compactly supported chart its term is zero. For a cut patch it is retained. This identity uses Phi only as a local holomorphic function of q and therefore respects either original phase and either continued sheet.

Iterating transfers every fixed number of target derivatives to smooth amplitudes. The resulting amplitudes involve derivatives of gamma_sigma, the chart, Jacobian, cutoffs and q_u^{-1}. Their finite norms are paid by smoothness and the displayed positive denominator. No analytic growth bound for these norms follows.

## 2. General double layer gives the SAME weak kernel

For a general smooth Cauchy value f on the same actual real wall, put

    d = q_nu/q_u,  q_nu = -2(Z-S).nu(S).

The source normal derivative is an ambient derivative of the kernel; the source parameter derivative is tangential. Their ratio identity is nevertheless exact:

    partial_nu Phi = d partial_u Phi.

Consequently

    integral A partial_nu Phi
      = -integral partial_u(A d) Phi
        + integral_boundary A d Phi n_u d ell.              (DL)

The derivatives of nu are retained in partial_u(A d). Applying the previous transfer operator to the volume term in (DL), and differentiating the explicitly retained edge terms, treats every fixed derivative order. This calculation applies to the full artificial-wall expression

    Phi partial_nu U - U partial_nu Phi

with A chosen separately for BOTH actual traces. It also applies separately to D_sigma p_sigma and S_sigma partial_nu p_sigma before using their exterior compensation.

Thus weakening the apparent q^{-3/2} double-layer singularity to q^{-1/2} is NOT a distinction between actual Dirichlet-D data and a general full Cauchy pair. The historical raw-kernel comparison cannot supply a new analytic-radius argument.

## 3. Uniform integrability and what it actually controls

On a compact root lift, exp(sigma i kappa R) is bounded. For a chart of bounded v-width and bounded Jacobian, change u to t=Re(omega q). Since |q|>=|t| and |du/dt|<=c_j^{-1},

    integral_{|q|<epsilon} |q|^{-1/2} du dv
       <= C_j sqrt(epsilon).

This is uniform integrability, stronger than a bounded L1 norm. Away from |q|<epsilon, convergence of the ACTUAL roots gives convergence of Phi. The bound therefore permits a one-sided limit for each transferred volume integral.

It does not automatically control edge integrals: a cut edge has one less real integration variable, may itself meet q=0, and must have its own integrability or compensating-chain proof. The original supported-contact application uses a compactly supported source patch on the uncut real wall and a cut-free complement, so these edge terms vanish there. No such global cancellation has been proved at an arbitrary new continued contact.

For the smooth one-sided original application, one obtains bounds of the form

    |partial_Z^alpha S_sigma gamma_sigma| <= C_alpha,

where C_alpha depends on finitely many smooth seminorms at order depending on |alpha|. There is no deduction

    C_alpha <= M alpha! rho^{-|alpha|}, rho>0.

Neither M nor rho may be defined using a norm on the unknown new domain.

## 4. Seams, cuts and plane terms

Two patch edges cancel only if they carry the SAME source map, density, actual root and phase, with opposite induced orientation. For a genuine root cut,

    Phi_sigma(-R) = -Phi_{-sigma}(R),
    Phi_sigma(R)-Phi_sigma(-R)
      = cos(kappa R)/(2 pi R).

Thus replacing opposite root banks by a single bank drops a generally nonzero edge contribution. It does not produce a smooth removable seam. Differentiation of a moving cut also contributes its ordinary moving-boundary term, in addition to the displayed fixed-boundary formula. No use here suppresses it.

The initial exterior identity is

    U_sigma-p_sigma
      = -D_sigma p_sigma-S_sigma gamma_sigma
        +S_sigma(partial_nu p_sigma).

The continued identity Dp-S partial_nu p=0 may be used only as the continuation of its exterior germ, including accumulated terms. Its raw interior evaluation is -p. Changing evaluation domains therefore changes precisely a nonzero plane compensation; the next alternative test keeps this difference explicitly.

## 5. First analytic improvement line in the old proof, and missing new line

In SRC_003 lines1525-1530 the old Q-open label and one-sided continuity give ZERO boundary values on the actual Q/tube interface. Lines1538-1595 construct an analytic real slice with a strongly elliptic pulled-back operator and that zero boundary condition. Only then do lines1597-1679 derive factorial estimates from a paid one-sided L2 norm. The gain is supplied by the analytic elliptic boundary problem, not by the weak-kernel integration by parts.

For the next complete translated inner-disk slice, no corresponding Q interface, open physical approach and analytic elliptic real slice have been established. A general source Z need not satisfy P(Z)=0, even though its evaluation target Y(B) does. The actual trace/normal compatibility on Gamma_D does not enter T_j or (DL) in a way that bounds their high-order norms.

The primary route therefore has a concrete failed implication:

    actual finite-order tangential regularity
        => new holomorphic crossing at the required next source interface.

This implication is not justified, and a generic noncharacteristic theorem cannot be applied to the simple first incidence front calculated in proof_steps/0002. This is not a noncontinuation theorem for the actual field.

## Reproduction and dependency boundary

Differentiate the local root kernel as a function of q, apply the real one-variable integration-by-parts formula, retain conormals and then use the indicated real change of variable. The calculation imports no spectral inverse, analytic-D assumption, convex-D assumption or external theorem. It does not claim the as-yet unspecified new interface satisfies section1.
