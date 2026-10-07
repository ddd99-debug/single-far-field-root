# A2: full-wall quadratic constraints and their exact localization obstruction

Status: AUTHOR_RESEARCH, independently unverified. RH_MODE=RETHLAS_ONLY. C087 HISTORY_AWARE NEW_CONTEXT. Original terminal problem remains UNRESOLVED. No present result is an alternative-A proof or an alternative-B pair.

## 0. Scope, notation, and dependency boundary

Fix the original k>0 and d in S^2. Each D is a nonempty bounded open subset of R^3 with complete one-sided C-infinity boundary Gamma and connected exterior G. There is no connectedness, convexity, star-shapedness, symmetry, size, analyticity, or spectral assumption. The original incident field is p=exp(ik x dot d), with coefficient one. Its actual sound-soft total field is U=p+s, with s outgoing and U=0 on ALL Gamma. Let n point from material into fluid, q=partial_n U, H=div_Gamma n, and a_T=a-(a dot n)n for a constant real vector a. The far-field normalization here is s(r theta)=exp(ikr)f(theta)/r+O(r^-2). Rescaling any other common normalization changes the displayed right sides by its known positive modulus-square factor, never equality or definiteness.

The proof uses the original smooth-wall regularity, physical zero extension, outgoing expansion/Rellich lemma, and constant-coefficient continuation from the COMPLETE Appendix B, F1-F4, of phase_080/SUBMITTED_PROOF_REQ1.md (lines 719-778 as read on 2026-09-27). Its required content is: U is smooth up to each original wall; the zero extension is locally Lipschitz; outgoing far fields and derivatives have the above expansion; zero far field implies zero scattered field throughout the connected true exterior; a homogeneous Helmholtz field vanishing on an open set vanishes on its connected domain. These are carrying mathematical arguments, not inherited verdicts. For the pair, use only equality on the unbounded connected common exterior E; NO equality is asserted in a bounded common-fluid component.

Primary literature background: P. A. Martin, “On the far-field computation of acoustic radiation forces,” JASA 142 (2017), 2094–2100, DOI 10.1121/1.5007721. The PDF and extracted text are local in this directory. Its Secs. II, IV and Appendix were inspected for the quadratic flux method and omitted far-field terms. Its three-dimensional force calculation is stated under axisymmetry, so it is NOT imported as an arbitrary-geometry theorem. The derivations below are direct, with no reliance on that restricted formula or stationary-phase truncation. paper_id=DOI:10.1121/1.5007721; arXiv id not identified; theorem_id not applicable (background calculation).

## 1. Plane-annihilating derivatives yield a positive matrix known from f

### Statement

For every a in R^3 define v_a=(a dot grad-ik a dot d)U. Then v_a is an outgoing homogeneous Helmholtz field on its TRUE exterior G, with full far field ik[a dot(theta-d)]f(theta). Define the tangential phase current of the complete physical Neumann data by

    j_Gamma=Im(conj(q) grad_Gamma q).

With sym(A)=(A+A^T)/2, the following real symmetric matrix identity holds:

    M_D := integral_Gamma sym(n tensor j_Gamma) dS
           - k sym(d tensor F_D)
         = k^3 integral_S^2 (theta-d) tensor (theta-d) |f(theta)|^2 dtheta,

    F_D := integral_Gamma |q|^2 n dS.                         (1)

For every nonzero a, a^T M_D a>0. Thus M_D is positive definite. In particular

    -d dot F_D = 2 k^2 integral_S^2 (1-theta dot d)|f|^2 > 0. (2)

All surfaces in (1)-(2) are complete original physical boundaries, with all their components retained.

### Proof

The constant-coefficient operator a dot grad-ik a dot d commutes with Delta+k^2 and kills the EXACT original plane p. Hence v_a=(a dot grad-ik a dot d)s is outgoing. Differentiating the outgoing Green representation on a fixed containing sphere justifies differentiating the far-field expansion to the required order; it yields the stated far field and its outgoing radial derivative.

At the physical wall, grad U=q n because all tangential derivatives of the zero trace vanish. Therefore

    v_a|Gamma=(a dot n)q.                                  (3)

Use signed distance coordinates only in an original smooth wall collar, extending n constantly along its normals. The wall Helmholtz equation gives

    partial_n^2 U=-Hq,

because both U and its tangential Laplacian vanish on Gamma. Differentiating q tangentially, or commuting Cartesian derivatives before restricting to Gamma, gives

    partial_n(a dot grad U)=a_T dot grad_Gamma q-H(a dot n)q.

There is no deleted shape term: the derivative of n is tangential and has zero contraction with grad U=q n. Thus

    partial_n v_a=a_T dot grad_Gamma q-H(a dot n)q-ik(a dot d)q. (4)

Green's identity on B_R minus closure(D) gives, with the inner normal -n,

    Im integral_S_R conj(v_a) partial_r v_a
       = Im integral_Gamma conj(v_a) partial_n v_a.

The left side tends to k times the squared L2 norm of the far field of v_a. Substitution of (3)-(4) on the right gives

    k^3 integral [a dot(theta-d)]^2 |f|^2
      = integral_Gamma (a dot n)(a dot j_Gamma)
          -k(a dot d)(a dot n)|q|^2.                       (5)

The curvature term is real and drops from the imaginary part; a_T dot j_Gamma=a dot j_Gamma because j_Gamma is tangential. Polarization in the real vector a proves (1).

The far field f is not identically zero. Otherwise Rellich and continuation imply s=0 in G, and the nowhere-zero plane p would have zero trace on the nonempty wall. A continuous nonzero f is nonzero on an open spherical patch. For a nonzero vector a, theta -> a dot(theta-d) cannot vanish on an open spherical patch. Consequently the nonnegative integrand in (5) is positive on a smaller open patch, proving strict positivity. Finally trace(sym(n tensor j_Gamma))=n dot j_Gamma=0 and |theta-d|^2=2(1-theta dot d). Taking the trace of (1) proves (2), including its strict sign. QED.

### Actual-plane use

The incident p, including its wavevector k d, is used exactly when the operator in the first line kills p. For a general Herglotz or standing-wave incidence the same v_a need not be outgoing, and its sphere flux contains incident terms. Thus the argument is not an illumination-independent wall prohibition.

## 2. A physical hostile test: the positive matrix has unavoidable negative local trace

### Statement

For EVERY nonempty admissible physical D under the original plane, the local density

    B(x)=sym(n tensor j_Gamma)-k|q|^2 sym(d tensor n)        (6)

has strictly negative trace on a nonempty open subset of Gamma. It also has strictly positive trace on another nonempty open subset. Thus M_D>0 does NOT arise from pointwise positive-semidefinite B, and one may not localize (1) by retaining only selected original wall pieces.

### Proof

The trace is exactly

    trace B=-k(d dot n)|q|^2.                              (7)

At a maximum point of x dot d on closure(D), the outward material normal is d. Indeed the tangent plane annihilates d and the interior is on the lower side; the one-sided boundary convention selects +d, not -d. By continuity there is a nonempty wall patch where d dot n>0. The Neumann trace q cannot vanish identically on any nonempty open physical wall patch. To verify this without an analyticity assumption on the boundary, zero-extend U across that patch. Its value trace is zero and, if q=0 on the patch, integration by parts shows that the extension solves homogeneous Helmholtz in a ball crossing the wall, with no surface source. Interior regularity and analytic continuation then make it zero in that ball because it is zero on the material side. Continuation in connected G contradicts the incident field at infinity. Hence some point of the rear-facing patch has q nonzero, and continuity gives a smaller open patch with q nonzero. Formula (7) is strictly negative there.

At a minimum of x dot d, n=-d. The identical argument gives another nonempty open patch where trace B>0. Negative trace excludes positive semidefiniteness. This countertest uses an ACTUAL original physical obstacle, not an auxiliary angular or finite-mode model. QED.

This is a precise obstruction to a proposed localized positivity bridge; it does not contradict (1), whose complete-wall integral is positive definite.

## 3. Exact full-pair stress identity and the missing hidden-domain Gram matrix

### Statement

Suppose the two original physical obstacles D_1,D_2 have equal full complex far fields for the original plane. Let z_j=(Re U_j, Im U_j)^T on G_j and let Z_j be its zero extension through its OWN material only. Put g_j=(Re q_j,Im q_j)^T. For alpha,beta in {1,2}, define on G_j

    T_j^{alpha beta}[r,s]
      = (partial_r z_j^alpha partial_s z_j^beta
         +partial_r z_j^beta partial_s z_j^alpha)/2
        -delta_rs(grad z_j^alpha dot grad z_j^beta
                    -k^2 z_j^alpha z_j^beta)/2,

and zero-extend this tensor through D_j. Each difference Delta T=T_2-T_1 has compact support. For every smooth real vector field X on a neighborhood of all physical walls and that support,

    integral_Gamma2 g_2^alpha g_2^beta X dot n_2
      -integral_Gamma1 g_1^alpha g_1^beta X dot n_1
      = -2 integral_R3 Delta T^{alpha beta}:DX.             (8)

In particular all polarized translation and rotation tractions agree. For dilation X=x, the exact identity is instead

    integral_Gamma2 g_2 g_2^T (x dot n_2)
      -integral_Gamma1 g_1 g_1^T (x dot n_1)
      = -2 k^2 Delta G,                                   (9)

    Delta G=integral_R3 (Z_2 Z_2^T-Z_1 Z_1^T).             (10)

The difference in (10) is compactly supported, so no divergent separate whole-space masses are taken. With H ranging over ALL bounded connected components of G_1 intersect G_2,

    Delta G = integral_(D_1 intersect G_2) z_2 z_2^T
               -integral_(D_2 intersect G_1) z_1 z_1^T
               +sum_H integral_H (z_2 z_2^T-z_1 z_1^T).    (11)

In particular neither hidden common-fluid field may be dropped. No sign for Delta G is asserted for the general pair.

### Proof

Direct differentiation and (Delta+k^2)z_j^alpha=0 show div T_j^{alpha beta}=0 in its actual fluid. On an original wall the gradients are g_j^alpha n_j and g_j^beta n_j; thus

    T_j^{alpha beta} n_j=(g_j^alpha g_j^beta/2)n_j.

Distributional differentiation of the fluid indicator has sign +n_j times surface measure. Integration by parts on the smooth original exterior therefore gives

    div(1_Gj T_j^{alpha beta})
       =(g_j^alpha g_j^beta/2)n_j dS_Gammaj.                (12)

No product of a distribution with a discontinuous trace is needed: (12) is just the original smooth-domain integration formula. Equal far fields give identical fields and first derivatives on the unbounded common exterior E, so the difference of the extended tensors vanishes there and outside a ball. Pair (12) with X times a compact cutoff equal to one on a ball containing all walls and support of Delta T. The cutoff terms vanish. This yields (8). If X is constant, DX=0. If X=A x with A skew, the symmetric Delta T has zero contraction with A. These are the complete force and torque equalities.

For the dilation formula, integrate Green's identity for each z_j^alpha,z_j^beta in B_R minus closure(D_j), choosing a common containing sphere S_R. The original inner trace is zero. The outer Cauchy data are identical for the two fields, so subtraction gives

    integral (grad Z_2^alpha dot grad Z_2^beta
               -grad Z_1^alpha dot grad Z_1^beta)
       =k^2 integral (Z_2^alpha Z_2^beta-Z_1^alpha Z_1^beta). (13)

Again each displayed difference is compactly supported. In dimension three,

    trace T_j^{alpha beta}
      =-(grad z_j^alpha dot grad z_j^beta)/2
          +(3k^2/2)z_j^alpha z_j^beta.

Use (13) in (8) with DX=I; its right side becomes -2k^2 Delta G^{alpha beta}. This proves (9).

For (11), partition the complement of the measure-zero original smooth walls into the common material, each strict material-fluid region, E, and all bounded common-fluid components H. The common material contributes zero, E contributes zero, and the other regions give exactly (11). The bounded common-fluid components form at most a countable family; the summation is absolutely convergent entrywise because the fields are bounded on a containing ball and the regions are disjoint. No finite or regular interface decomposition is assumed. QED.

### Pair consequence for the plane-annihilating tensor

By (1), M_D1=M_D2, determined by the common f. The sum alpha=beta in the translation case of (8) gives F_D1=F_D2. Consequently

    integral_Gamma1 sym(n_1 tensor j_1)
       =integral_Gamma2 sym(n_2 tensor j_2).                (14)

This is a genuine full nonlinear wall identity, but at present it supplies no coercive sign on the changing wall pieces. It does not identify two full response operators from one input.

## 4. Exact two-phase cavity countertest for dropping the dilation mass

This is an AUXILIARY bounded-domain Helmholtz model, not an original scattering pair.

Let rho be any positive root of j_1(rho)=0, for instance the root of tan rho=rho in (pi,3pi/2), and let R=rho/k. In the ball B_R put

    V(x)=j_1(k|x|)(x_1+i x_2)/|x|,
    j_1(t)=sin(t)/t^2-cos(t)/t.

The origin is removable. The radial ODE and the degree-one spherical harmonics show (Delta+k^2)V=0. Its entire sphere trace is zero. Its real and imaginary parts are linearly independent. The outward derivative is

    q_V=k cos(rho)(omega_1+i omega_2),

because j_1'(rho)=j_0(rho)=cos(rho), which is nonzero. Hence the complete boundary dilation integral is strictly positive:

    integral_(|x|=R) |q_V|^2 x dot n
       =(8pi/3) k^2 R^3 cos(rho)^2 >0.                    (15)

The exact radial norm identity gives

    integral_B_R |V|^2=(4pi/3)R^3 cos(rho)^2,

so (15) is exactly 2k^2 times that mass. Alternatively its nonzero sign follows already from the explicit boundary data and needs no norm formula. The translation force vanishes by odd spherical integration, while dilation is nonzero. Thus translation balance and two independent phases do not remove the virial term. This test retains the COMPLETE zero sphere; it is not a finite-mode approximation to an original physical pair.

## 5. No universal first-order scalar repair of the missing dilation term

### Statement

Let O be a connected open subset of R^3, k>0, and let B=X(x) dot grad+c(x), with smooth possibly complex coefficients. Suppose B sends EVERY local solution of (Delta+k^2)u=0 to another local solution of the SAME equation on O. Then

    X=b+A x,  A^T=-A,  c=constant.                       (16)

Conversely every operator in (16) has that property. Such an operator kills the fixed original plane p if and only if

    A d=0,  c=-ik b dot d.                               (17)

For real X, this gives the three shifted translations of section 1 and the one rotation around d. It supplies no spatial dilation or arbitrary normal deformation operator.

### Proof

The commutator is

    [Delta+k^2,B]u
      =2 partial_i X_j partial_ij u
         +(Delta X+2 grad c) dot grad u+(Delta c)u.        (18)

Test on every plane exp(ik theta dot x), theta in S^2. Subtraction of theta and -theta forces Delta X+2 grad c=0. The even part forces the symmetric matrix sym(DX) to be lambda I and Delta c=2k^2 lambda, because its quadratic form is constant on the unit sphere. Thus

    partial_i X_j+partial_j X_i=2lambda delta_ij.          (19)

Take divergence and use div X=3lambda: Delta X=-grad lambda. Taking another divergence gives 3 Delta lambda=-Delta lambda, hence Delta lambda=0. The first relation after (18) gives grad c=(grad lambda)/2, so Delta c=0. Since k>0, Delta c=2k^2lambda implies lambda=0. Thus grad c=0. Differentiating and cyclically combining (19) yields

    partial_ij X_l=delta_jl partial_i lambda
                    +delta_il partial_j lambda
                    -delta_ij partial_l lambda=0.

Therefore X is affine on connected O and its derivative is skew. Conversely translations, rotations and constant multiplication commute with Delta+k^2. Finally

    Bp=[ik(b+A x) dot d+c]p.

This vanishes identically exactly when A^T d=0 and c=-ik b dot d; skewness makes A^T d=0 equivalent to A d=0. QED.

### Exact scope of this obstruction

The universal quantifier over local Helmholtz fields is essential. This theorem does NOT rule out an operator specially adapted to the unknown actual matched pair, higher-order operators, nonlocal methods, or a complete construction. It refutes only a universal first-order commutator repair that would make a dilation or arbitrary boundary vector field preserve both fixed k and the original plane. Differential operators are never asserted to preserve a defect's Dirichlet eigenspace.

## 6. First unsupported arrow and terminal link

The proved identities constrain the unchanged original pair, retain all true fields, and use the original plane in (1). However, the first unsupported implication remains:

    equal complete exterior field + full coupled wall tensors (1),(8),(14)
       ==> the signed hidden Gram/stress contributions cannot cancel
           unless D_1=D_2.

No such cancellation prohibition is proved. Pointwise localization of the positive tensor is FALSE by section 2; deleting the dilation mass is FALSE by section 4; a universal first-order scalar dilation repair is excluded by section 5. The exact original fixed-incidence static matching problem remains unresolved. A serious next test must couple the two actual Neumann phase currents across the complete common exterior/hidden-fluid configuration, not assume positivity of each local wall density or extra actual incidences.

## 7. Reproducibility and actual verification status

Read the original input and the complete carrying F1-F4 module cited in section 0. Check the local wall calculation (3)-(4), apply outgoing Green flux, and polarize to obtain (1). Check the signed original-domain integration (12)-(13) before using the pair identities. The accompanying exact symbolic script checks the elementary matrix and spherical-Bessel formulas; it is not a numerical scattering certificate. No independent verifier was called by A2, no formal proof was built, and no scoped acceptance is claimed.
