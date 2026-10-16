# Separate actual total fields, the plane term, and the absolute correction

AUTHOR_RESEARCH. This develops the coordinator's nonaccepted suggestion by a direct calculation. It does not assert a new holomorphic successor or a strict endpoint budget. The all-height extension below is an author lemma under checking, not a fresh accepted dependency.

## 1. Actual zero extensions and signs

For E=D or K define V_E=u_E on its real exterior and V_E=0 on its material. Values on the wall are zero. The same original coefficient-one plane p is used for both obstacles. Smooth up-to-boundary regularity, the zero trace, and the fixed outgoing expansion give a globally bounded, globally Lipschitz V_E with bounded weak first derivatives. They are the actual exterior derivatives times the exterior indicator. The full reflected field is treated separately as V_E^sharp=conjugate(V_E) on real space; its entire incident term is p^-.

With the material-to-fluid normal and L=Delta+kappa^2,

    L V_E=q_E delta_GammaE.                              (A1)

Indeed the outward normal of the exterior domain on its inner boundary is -nu_E. Testing against a compactly supported smooth function and using zero Dirichlet trace leaves +q_E times that test function. This is compatible with the shell equation, since

    V_D-V_K=e 1_(K\closure D)=E_shell,
    L(V_D-V_K)=q_D delta_GammaD-q_K delta_GammaK.          (A2)

The exact real-space identity on BOTH sides of the original wall is

    V_E=p-S_E,+ q_E.                                    (A3)

Here the interior equality S_E,+q_E=p follows from the complete Green identity with both plane compensation terms, not from unique solvability of an interior Dirichlet problem. Thus (A3) includes interior resonances. It is a piecewise real identity; it is not an analytic continuation through the original wall. The incoming/sharp identity is V_E^sharp=p^- -S_E,- conjugate(q_E).

## 2. Cauchy propagation of the noncompact data

Write real source coordinates (X,h), X in R^2, and fix a height a. For the moment use a regular height on Gamma_E. Set

    F_E,a(X)=V_E(X,a),  G_E,a(X)=partial_h V_E(X,a).

For bounded Lipschitz F and bounded G define

    W[F,G](X,t)=partial_t(K_kappa(t)*F)(X)+i(K_kappa(t)*G)(X),
    K_kappa(t,rho)=1_(rho<t) cosh(kappa sqrt(t^2-rho^2))
                                      /(2 pi sqrt(t^2-rho^2)).   (A4)

The time derivative includes the complete cone rim and is defined by differentiating after V=X+t w, |w|<1. The resulting integrals contain only bounded F, grad_X F, and G against integrable disk weights. Thus no compact support or decay at spatial infinity is required. The formula is a local finite-propagation construction and has initial data (F,iG) for partial_t^2-Delta_X-kappa^2.

For a single real source v=(V,h) with h!=a, the principal-root function Phi_sigma((X,a+it)-v) is smooth for all real X and t>=0: for t>0 its squared distance has imaginary part 2t(a-h), which never vanishes. It satisfies the Wick equation and has the physical kernel and i partial_a kernel as initial data. Uniqueness on each finite cone identifies it with (A4) applied to those data. This uniqueness follows by the usual positive energy with an added |w|^2 term; the negative mass contributes at most a fixed multiple of that energy. No condition at infinity is used. Integrating this identity over the compact actual source wall, with the limiting prescription below at h=a, yields

    p_sigma(X,a+it)-S_E,sigma^sym q_E^sigma(X,a+it)
           =W[F_E,a^sigma,G_E,a^sigma](X,t).           (A5)

One can first integrate over |h-a|>epsilon and pass to distributions; the complete original source wall is restored in the limit. No original source is permanently omitted. Formula (A5) contains the exterior outgoing/incoming tails through F_E,G_E themselves. It is not obtained by throwing away a remote boundary term in an integration by parts on V_E.

The plane contribution is exact. For F=p_sigma(X,a), G=sigma i kappa delta_3 F, the spatial frequency is kappa delta_parallel and eta^2=kappa^2 delta_3^2. Hence

    cosh(eta t) F+i sinh(eta t)G/eta
           =exp(-sigma kappa delta_3 t) F
           =p_sigma(X,a+it).                            (A6)

The eta=0 limit is included. In particular the noncompact incident term has not been replaced by a compact datum, bounded by a decaying norm, or silently removed.

## 3. Symmetric vertical traces at arbitrary smooth-wall heights

There is a useful refinement of the regular-height restriction in DERIVATION_003. Define G_E,a^sym pointwise by averaging the two vertical limits of partial_h V_E. These limits exist at every real point. Away from Gamma_E this follows from smoothness. At a wall point with nu_3!=0 the vertical line crosses the wall transversely: one limit is q_E nu_3 and the other is zero. At a wall point with nu_3=0, all exterior limits of partial_h u_E tend to q_E nu_3=0, while interior values are zero. Even an oscillatory tangential intersection therefore gives both limits zero. Consequently

    G_E,a^sym=partial_3 u_E outside E,
    G_E,a^sym=0 inside E,
    G_E,a^sym=(1/2)q_E nu_3 on Gamma_E.                 (A7)

These are real physical traces, not complex continuation values. They retain a planar wall patch rather than selecting one side of its derivative jump.

For the tangential gradients, the restrictions F_E,a are uniformly Lipschitz. At almost every X in the planar wall intersection, nu_parallel=0. To check this last assertion, cover the smooth wall by coordinate patches. Where nu_parallel!=0, its intersection with the plane h=a is locally a smooth one-dimensional curve by the implicit theorem and hence has planar measure zero. A countable cover suffices. At the remaining wall points the tangential derivative of u_E is q_E nu_parallel=0. Therefore, for almost every X, the tangential gradients of F_E,a+epsilon converge from either sign to the same weak grad_X F_E,a. The functions themselves converge uniformly on compact sets. The vertical gradients converge to the one-sided limits just described and are uniformly bounded.

Apply dominated convergence to the disk-rescaled expression (A4), using these bounded derivatives and integrable weights. For each t>0, the mean of the upper and lower height limits is precisely

    W[F_E,a,G_E,a^sym](X,t).                            (A8)

This also gives convergence locally in distributions. We DEFINE the all-height sym source evaluation in (A5) by this symmetric height limit of the complete wall integrals; this avoids an unproved exchange at a tangential kernel incidence. It agrees with the ordinary principal integral on any target/source product avoiding both incidence and the cut, and with the literal symmetric root values on planar source atoms whenever direct dominated convergence applies. No claim that every possible pointwise branch prescription at a critical source height is identical is needed.

Under this precisely specified limiting definition, (A5) holds for every smooth-wall height. Thus the corresponding extension of the relative formula uses the difference of the actual traces (A7), and its finite-propagation statement is available at a=0 without assuming a generic D. This resolves a trace-prescription issue in the distributional cut calculation only. It supplies no new holomorphic branch label.

## 4. Complete absolute equation on a paid wall patch

Let U_sigma be the same actual mixed-problem field on the paid005 lens. Set W_E,sigma equal to the right side of (A5) and

    H_E,sigma=U_sigma-W_E,sigma.                         (A9)

On the Wick lens H solves the homogeneous Wick equation in the distribution sense. On its timelike quartic face M it satisfies

    H_E,sigma|M=-W_E,sigma|M,                           (A10)

and on the paid initial spacelike face Sigma it has BOTH Cauchy traces

    (H_E,sigma, partial_n H_E,sigma)|Sigma
       =(U_sigma-W_E,sigma,
                         partial_n U_sigma-partial_n W_E,sigma)|Sigma.
                                                               (A11)

This includes every boundary/initial contribution. For the strictly nested first-contact construction, the forward original-D sources of005 are absent because its entire forward arc lies outside K. The deformation there is therefore the identity. On its entire paid initial face and its collar the original-D principal expression is the actual incoming germ. Hence the TWO initial traces in (A11) vanish for E=D at that first construction. The wall forcing (A10) remains. For E=K one cannot replace (A11) by zero: its difference from the D data is the already computed shell evolution.

In particular the absolute correction is a causal boundary response driven by actual V_D data on that PAID patch, with zero initial correction there. This is a statement about that fixed construction and its finite causal lens. It does not give a global retarded solution on all of M, which is not everywhere timelike. It also does not make H analytic by itself: the nonsmooth source fronts of W and H may cancel in the actual analytic U.

Subtracting the two exact identities gives

    H_D,sigma-H_K,sigma
       =-W[E_shell|a, (partial_3 E_shell)^sym|a],        (A12)

including every cone-rim term. On a distant escape slice where the causal disk misses K this is zero. Equation (A10) there would instead require the common trace -p_sigma+S_E,sigma q_E if actual U had already been continued there. This may have the full incident size. A relative zero therefore gives no small absolute estimate.

## 5. Scope and first open arrow

The precise new input is an all-height symmetric trace formulation of the actual separate total-field cut, with noncompact data and full plane coefficient paid, and the full initial/boundary data of its correction on the already paid005 lens. No new successor region is asserted here. DERIVATION_004 shows why a single global timelike mixed evolution cannot be presumed to supply one.

First unproved arrow: construct a genuinely larger full holomorphic successor region of the SAME U_+,U_- with a noncircular control of the common absolute correction. Standard wave representation and finite propagation alone do not do this. No routine interface is submitted for fresh acceptance as the main result.

Dependencies: packet002 complete physical Green/plane/sharp identities and actual fixed positive problem; packet005 complete actual initial-face construction and mixed lens; DERIVATION_003 kernel with full rim; elementary trace geometry and dominated convergence above. No external-paper theorem or new independent density is used.
