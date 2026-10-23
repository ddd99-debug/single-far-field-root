ADVICE_ONLY — sub66, same native home — 2026-10-23 UTC. execution_backend: PHAROS.

**The physical Hessian does not give the proposed elliptic bootstrap at an interior stationary point. Its order-one coefficient vanishes there. After real symmetrization, the order-zero term vanishes too; the first possible nonsmoothing term has order minus one and is given explicitly below.** Positive multipliers of finite Sobolev constraints do give a different, artificial elliptic equation. Those multipliers need not be positive, and genuine active contact constraints can introduce nonsmooth reactions. This is a precise alternative for a declared compact relaxation, not a counterexample to regularity of every physical minimizer or a variational impossibility theorem.

The earlier [direct-minimization report](DIRECT_MINIMIZATION_ADVICE.md) and its countertest remain unchanged. Their scope was arbitrary actual residual sublevels. No such sequence is repeated here. The [six-return synthesis](SIX_RETURNS_SYNTHESIS_1248.md) was read in full; its documentary reception is not promoted to proof. The attached [read/hash ledger](MINIMUM_STATIONARITY_READ_HASH_LEDGER.md) records the exact sources and limits of this new derivation.

**One finite-order compact relaxation.** Fix the very same actual finite-design, positive-h member used in the prior direct-minimization report: the reference pair (D*,B0) furnished by ac6edaca56e3ddfa. All of its original parameters remain fixed. In particular this is not the separately selected N58 or radial-access instance. The following construction changes the admissible wall graphs, not the incident field, member, observation or objective.

On each complete smooth reference wall Γ_E^0, E=D,B, choose its fixed normal collar extension, supported inside |x|<44/k. Write the independent real height as h_E and the resulting complete material as E(h_E). Set

\[
 P_{E,r}=(I-\Delta_{\Gamma_E^0})^r,\qquad
 \|h\|_{E,r}^2=\langle h,P_{E,r}h\rangle_{L^2(\Gamma_E^0)},
 \quad r=4,12.                                                   \tag{1}
\]

Fixed length units can be inserted into these auxiliary geometric norms. They do not change X. Choose positive τ_E so that the embedding H⁴(Γ_E^0)→C² and the fixed collar extension imply, on \(\|h_E\|_{E,4}\le\tau_E\), less than half of a certified finite C² safety radius. This radius is chosen using the reference reach, entire channels/mouths, D/B gap, support clearance and the complete weak inverse, as in native 51343 and native 9c Part II.1. Thus even equality in this artificial guard lies strictly inside the physical safety neighborhood. The two extensions act on their respective materials independently. No fluid component or resonant mode is omitted.

Choose finite M_E>0 and define, before minimization,

\[
 \mathcal K=\{(h_D,h_B)\in H^{12}(\Gamma_D^0;\mathbb R)
                 \times H^{12}(\Gamma_B^0;\mathbb R):
   \|h_E\|_{E,12}\le M_E,\quad \|h_E\|_{E,4}\le\tau_E\}.          \tag{2}
\]

For a convenient nondegenerate constraint description, choose
\(M_E^2/\tau_E^2\notin\operatorname{spec}(I-\Delta_{\Gamma_E^0})^8\).
Only a discrete set of ratios is excluded; this is a choice of the artificial bounds, not of new physical parameters. When both bounds are active, their derivatives are then independent. Indeed dependence of P₁₂h and P₄h forces h into an eigenspace of (I−Δ)⁸ and forces exactly the excluded ratio. A single active bound has nonzero derivative. Constraints on different walls have separate variables.

The reference h=0 is strictly feasible. The set is weakly compact in H¹² and compact in C^{10,α} for each fixed 0<α<1. The physical fixed-domain weak problem, with its complete outgoing sphere DtN and unchanged plane-wave load, extends to these finite-regularity graphs. Its actual observations depend continuously on the compact topology. Consequently the unchanged functional

\[
 R(h)=\operatorname{Obs}(U_{B(h_B)}-U_{D(h_D)}),\qquad
 J(h)=\tfrac12\|R(h)\|_X^2,\quad
 X=H^2(50/k<|x|<52/k)\oplus H^2(\mathbb S^2)                    \tag{3}
\]

attains a minimum on (2). The second component is the complete complex FF4, with exactly the frozen weights and derivative convention. The closure in (2) has finite-regularity walls; it is a relaxation of the smooth problem, not already a class of legal C∞ endpoints. Physical topology, positive separation and the full inverse survive the closure. Smoothness is the question being tested. No root or descent-preserving property of this particular neighborhood is asserted.

**The actual residual dual and complete physical operators.** At a candidate minimum, suppress h. Let ν_E point from material into its own exterior, q_E=∂_{ν_E}U_E and H_E=div_{Γ_E}ν_E. Let \(\mathcal P_E\) be the full outgoing Dirichlet solver in that entire exterior and \(\Lambda_E=\partial_{\nu_E}\mathcal P_E\). Write

\[
 A_E=\operatorname{Obs}\mathcal P_E,\quad
 \sigma_B=1,\quad\sigma_D=-1,\quad
 Lf=-\sum_{E=D,B}\sigma_E A_E(q_Ef_E).                         \tag{4}
\]

Both f_E are real functions on their complete current walls. Thus (4) is exactly E_D(q_Df_D)−E_B(q_Bf_B) after observation. In particular the outer conormal is the actual q_B, not a trace of U_D.

Use the complex inner product conjugate-linear in its first argument, and define one bounded real dual, determined by this same R,

\[
 \lambda_R(w)=\operatorname{Re}\langle R,w\rangle_X,
 \qquad a_E=A_E^*R,\qquad
 \lambda_R(A_Eb)=\operatorname{Re}\int_{\Gamma_E}b\overline{a_E}\,dS.
                                                                    \tag{5}
\]

For clarity, if P_{E,y} is the complete Poisson column and Q_E(ω,y) its full FF4 coefficient, (5) means precisely

\[
 a_E(y)=\sum_{|\alpha|\le2}\int_A
       \partial^\alpha R(x)\overline{\partial^\alpha P_{E,y}(x)}\,dx
   +\sum_{j=0}^2\int_{\mathbb S^2}
       \nabla^jF_R(\omega):\overline{\nabla^jQ_E(\omega,y)}\,d\omega.
                                                                    \tag{6}
\]

Here R(x) denotes the field component of (3), and the contractions in (6) are those of the frozen norm. Both a_D and a_B come from this one R. They are not selectable boundary densities. Differentiating a dual in the next calculation includes variation of R; that contribution is the full L*L term below. The observation sources in the adjoint are separated from both walls. Their H² Riesz derivatives can be distributional in the observation region; near a wall the corresponding adjoint satisfies homogeneous Helmholtz with zero Dirichlet trace. This is why finite-order boundary regularity applies to a_E without replacing λ_R by an L² far-field dual.

All inverses retain the entire outgoing sphere operator at radius 45/k,
\(k(h_\ell^{(1)})'(45)/h_\ell^{(1)}(45)\), for every ℓ≥0, in the scaled notation kR=45. Their fixed physical load is ∂_r p−T_Rp. No interior nonresonance condition is used. Native 9c supplies, with these material normals,

\[
 \sigma_1(\Lambda_E)(y,\xi)=-|\xi|_g,
 \qquad
 \Lambda_E=S_E+iT_E,\qquad
 T_E=\frac{k}{16\pi^2}\mathcal F_E^*\mathcal F_E.               \tag{7}
\]

Here \(\mathcal F_Eb=F_{\mathcal P_Eb}\) is the full FF4 map into unweighted L²(S²). Transpose reciprocity makes S_E real symmetric; the entrywise imaginary part T_E is real symmetric and has a smooth kernel on smooth walls. Formula (7) is an identity about Λ, not a replacement of the master observation norm by L²(S²). At finite-regularity walls the same kernels have the corresponding finite regularity. The radiation term is retained below.

**Full first and second variations.** Use the additive current normal graph y↦y+t f(y)ν(y)+s g(y)ν(y). The first physical field derivative and material conormal derivative are

\[
 U'_{E,f}=-\mathcal P_E(q_Ef),\qquad
 \dot q_{E,f}=-\Lambda_E(q_Ef)-H_Eq_Ef.                         \tag{8}
\]

The identity ∂_{νν}U_E=−H_Eq_E follows from the zero entire wall trace. Differentiating that zero trace twice, in physical coordinates, gives

\[
 U''_{E;f,g}=\mathcal P_E\!\left[
        f\Lambda_E(q_Eg)+g\Lambda_E(q_Ef)+H_Eq_Efg\right].        \tag{9}
\]

Indeed the boundary value is
−f∂_νU'_{E,g}−g∂_νU'_{E,f}−fg∂_{νν}U_E. The second physical field solves the homogeneous outgoing equation; the fixed plane has no parameter derivative. Equation (9) keeps the complete DtN feedback rather than a local |D| surrogate.

Put \(c_E=\operatorname{Re}(q_E\overline{a_E})\). The full physical normal Hessian is

\[
 \begin{split}
 J'[f]&=-\sum_E\sigma_E\int_{\Gamma_E}c_E f_E\,dS,\\
 \mathcal H_J[f,g]
 &=\operatorname{Re}\langle Lf,Lg\rangle_X\\
 &\quad+\sum_E\sigma_E\operatorname{Re}\int_{\Gamma_E}\overline{a_E}
 \{f_E\Lambda_E(q_Eg_E)+g_E\Lambda_E(q_Ef_E)
                           +H_Eq_Ef_Eg_E\}\,dS .              \tag{10}
 \end{split}
\]

In particular its quadratic form contains 2f_EΛ_E(q_Ef_E), not one copy. The D/B cross term is exactly the cross term in \(\|Lf\|_X^2\). There is no mixed field derivative between two independently moved obstacles, and no missing cross-wall principal DtN block. Their interaction in the objective and actual dual is still fully present.

For use in the fixed reference chart of (2), one must also retain the chart acceleration at a nonstationary point. A reference variation v_E moves the current point with V_E=v_Eν_E^0=f_Eν_E+T_E^{tan}, where f_E=(ν_E^0·ν_E)v_E. For the straight reference-graph path its second physical trace equals (9), with f=g, minus q_Eβ_E, where

\[
 \beta_E=\mathrm{II}_E(T_E^{tan},T_E^{tan})
                   -2T_E^{tan}\cdot\nabla_{\Gamma_E}f_E,
 \qquad\mathrm{II}(T,T)=D_T\nu\cdot T.                        \tag{11}
\]

This follows by expanding −2V·∇U'−D²U[V,V] and using
D²U[n,T]=Tq and D²U[T,T]=q II(T,T). Thus
\(D_h^2J[v,v]=\mathcal H_J[f,f]+J'_{shape}[\beta]\).
The last term is zero at physical stationarity. At a constrained nonstationary minimum it must not be dropped. The symmetric bilinear version follows by polarization. Equations (5), (9)–(11) give the full Hessian interface, including all lower terms, in either chart.

**Interior stationarity cancels the apparent ellipticity.** If both signs of arbitrary real supported normal variation are feasible, first stationarity is

\[
 c_D=0\text{ on }\Gamma_D,\qquad c_B=0\text{ on }\Gamma_B.     \tag{12}
\]

The diagonal wall principal symbol of (10), before imposing (12), is

\[
                 -2\sigma_E c_E(y)|\xi|_g.                    \tag{13}
\]

The Gauss–Newton term L*L has a smooth kernel on smooth walls: both observation regions are separated from the walls and all angular data are retained. It has no positive-order principal symbol to replace (13). At our finite regularity it is still sufficiently regular to be lower than the term computed next. The curvature multiplier H_Ec_E in (10) also vanishes under (12).

There is a further cancellation. On one wall write
q=u+iv, a=s+it, c=su+tv. Let M_b denote real multiplication and use real L² pairing. The symmetric operator associated with the S part of 2 Re∫\bar a fΛ(qf) is exactly

\[
 \begin{split}
 \mathcal L_S
 &=M_sSM_u+M_uSM_s+M_tSM_v+M_vSM_t\\
 &=M_cS+SM_c+[M_s,[S,M_u]]+[M_t,[S,M_v]].                     \tag{14}
 \end{split}
\]

At c=0, only the two double commutators remain. Since S has order one, they have order minus one. Thus an order-zero elliptic Euler equation cannot be recovered merely by retaining the subprincipal DtN term. The exact radiation remainder is

\[
 \mathcal Q_{rad}(f)=2\int_\Gamma f\{t\,T(uf)-s\,T(vf)\}\,dS. \tag{15}
\]

Combining (10), (12), (14) and (15), the stationary Hessian is L*L plus, with sign σ_E on each wall, the double-commutator quadratic form and (15). None of these terms has been discarded on the grounds that it is small or smoothing.

In orthonormal surface coordinates at a point, let
\(\Pi_\xi=I-\widehat\xi\otimes\widehat\xi\). The first possible nonsmoothing symbol is

\[
 h_{E,-1}(y,\xi)
 =-\frac{\sigma_E}{|\xi|_g}
   \{\nabla s\cdot\Pi_\xi\nabla u+
                         \nabla t\cdot\Pi_\xi\nabla v\}.       \tag{16}
\]

The sign can be checked directly: with [A,B]=AB−BA, the principal symbol of [M_s,[S,M_u]] is
\(\partial_{\xi_i\xi_j}(-|\xi|)\partial_i s\partial_j u\).
In particular (16) includes the physical exterior sign in (7) and the residual sign σ_E.

These cancellations do not assume the relaxed minimum was smooth. Equations (8)–(15) are finite-regularity trace/operator identities. For (16), the usual smooth-symbol statement also has a finite-jet verification. At c=0 the symmetrized coefficient of the real DtN kernel vanishes to second order on the diagonal; its quadratic term is
−[(∇s·z)(∇u·z)+(∇t·z)(∇v·z)]. Multiplying the leading |z|⁻³ kernel in two surface dimensions gives an order-minus-one kernel. The next kernel terms and the cubic Taylor remainder are one order lower. The C^{10,α} boundary and the corresponding C^{9,α} conormals supplied by the declared relaxation suffice for this finite expansion and its localized oscillatory test. No all-orders pseudodifferential calculus on a merely finite-regularity wall is being assumed.

**What positivity actually tests.** On any open patch where q≠0, (12) is equivalent to a=i b q for a real function b. Choose a local phase q=ρe^{iφ}, and write the actual conormal phase current as
\(j_q=\operatorname{Im}(\bar q\nabla q)=\rho^2\nabla\phi\).
Equation (16) becomes

\[
 h_{E,-1}(y,\xi)
       =-\frac{\sigma_E}{|\xi|_g}\nabla b\cdot\Pi_\xi j_q
       =-\frac{\sigma_E\rho^2}{|\xi|_g}
                          (\partial_\tau b)(\partial_\tau\phi),\quad
                     \tau\perp\xi,\ |\tau|=1.                \tag{17}
\]

No division by q is used at its zeros; there (14)–(16) remain the applicable undivided formulas.

For an interior minimum, put a real oscillatory test
f_N=χ cos(Nψ) on only this wall, with dψ≠0 on the support. The localized quadratic form has

\[
 \mathcal H_J[f_N,f_N]
   =\frac1{2N}\int\chi^2 h_{E,-1}(y,d\psi)\,dS+o(N^{-1}).     \tag{18}
\]

The other wall is not changed. Smooth observation/radiation kernels contribute below this scale; the finite regularity specified above is enough for that comparison. These are Hessian tests with a separate sufficiently small path parameter for each fixed N, not a new sequence of sublevel geometries.

At a merely H¹² graph, a chart made from its current normal need not itself preserve H¹² regularity. To perform the test in (2), use smooth oscillatory reference heights v_N instead. Their physical normal component is f_N=(ν_E^0·ν_E)v_N. This positive, finite-regularity factor is absorbed into the cutoff amplitude in (18); the first-variation correction (11) vanishes when c_E=0. Thus the symbol is multiplied by a positive square and the sign test is unchanged. No unrestricted H¹² current-normal chart at a nonsmooth minimizer is being assumed.

Nonnegativity therefore requires

\[
          -\sigma_E(\nabla b\cdot\tau)(j_q\cdot\tau)\ge0
                     \quad\hbox{for every tangent }\tau.       \tag{19}
\]

This is a concrete discriminator: nonparallel nonzero ∇b and j_q at a point make the symmetric product indefinite and rule out that stationary minimum. If j_q≠0, condition (19) forces
\(\nabla b=\mu j_q\) with \(-\sigma_E\mu\ge0\).
The allowed sign is μ≥0 on D and μ≤0 on B. Its symbol still vanishes when ξ is parallel to j_q. If j_q=0, the symbol vanishes in every direction. Thus even the sign-compatible principal form is not elliptic on the two-dimensional wall. It supplies neither a positive-order jet bound nor an everywhere elliptic negative-order equation. The actual R-dual has not been shown to satisfy or violate (19); this is not a global phase/kernel classification.

For example, if b is constant on a whole wall, its S contribution vanishes exactly by self-adjointness, while (15) becomes

\[
       2b\,\frac{k}{16\pi^2}
                         \|F_{\mathcal P_E(qf)}\|_{L^2(\mathbb S^2)}^2.
                                                                    \tag{20}
\]

This nonzero complete-radiation term survives with sign σ_E in the Hessian. It is smoothing, not a higher-jet energy. A constant b is an illustrative specialization of the exact formula, not an assertion about the actual residual dual. Neither the radiation term nor L*L may be silently set to zero when assessing finite or low frequencies.

**Active finite-norm constraints produce a different equation.** Let ĥ minimize (2). Define the four inequalities as half squared norms minus half squared bounds. Their convex constraint set has the strictly feasible point 0; the nonexceptional ratio choice above also gives independent active derivatives. The usual normal-cone equation can be obtained directly by separating the feasible tangent cone. It gives λ_E,μ_E≥0 with

\[
 \lambda_E(\|\hat h_E\|_{E,12}^2-M_E^2)=0,\qquad
 \mu_E(\|\hat h_E\|_{E,4}^2-\tau_E^2)=0.                       \tag{21}
\]

Let J_E^{surf} be the surface Jacobian from Γ_E^0 to the current wall and
\(w_E=J_E^{surf}(\nu_E^0\cdot\nu_E)>0\). Pull c_E back to the reference wall. The exact stationarity equation in H⁻¹² is

\[
       \lambda_E P_{E,12}\hat h_E+\mu_E P_{E,4}\hat h_E
                           =\sigma_E w_E c_E.                 \tag{22}
\]

An active inequality does not imply a positive multiplier. When λ_E=μ_E=0, (22) is the physical condition c_E=0. Conversely a positive multiplier on this wall cannot coexist with c_E≡0: pairing (22) with ĥ_E makes its positive left side impossible. Thus (22) distinguishes genuinely constrained nonstationarity from physical stationarity, even if a zero-multiplier cap happens to be touched.

There is a real regularity gain in the positive-multiplier branch. If λ_E>0, (22) is an elliptic equation of order 24 with fixed smooth reference coefficients. If λ_E=0 and μ_E>0, its order is eight. The right side is made from the actual state, actual R-adjoint and graph geometry. At a C^{r,α} wall, r≥4, their pulled conormals and w_E have C^{r−1,α} regularity: use the zero-Dirichlet homogeneous equation in a wall collar, the full inverse for the global bound, and local boundary estimates. The adjoint observation sources are outside this collar. Consequently:

* starting from C^{10,α}, the λ_E>0 equation gives C^{33,α};
* starting from C^{10,α}, the λ_E=0, μ_E>0 equation gives C^{17,α}.

Iteration gives C∞ on that wall. This is an actual bootstrap from (22), not an assumed smooth Euler equation. The observation residual on the distant annulus and sphere stays smooth even if the other wall has only the relaxed regularity, so the argument is wallwise. Both walls are smooth if each has at least one positive multiplier.

The estimates depend on the positive multiplier and the complete physical inverse. For example in the μ-only case,
\(\|\hat h_E\|_{C^{r+7,\alpha}}\le C_r\mu_E^{-1}
 \|w_Ec_E\|_{C^{r-1,\alpha}}\).
There is no supplied lower bound for λ_E or μ_E as the caps change, and no resulting uniform all-order envelope for a family of minimizers. Positivity of J alone implies neither multiplier positivity nor such a bound.

For reference-graph variations v, the Lagrangian quadratic form is exactly

\[
 D_h^2J[v,v]+\sum_E
       \{\lambda_E\|v_E\|_{E,12}^2+\mu_E\|v_E\|_{E,4}^2\},    \tag{23}
\]

with D_h²J given by (10)–(11). It is nonnegative on the critical cone: linearized active inequalities are nonpositive and J'[v]=0. Independence of the active derivatives lets one add a second-order correction keeping every tangent active constraint satisfied; this proves the usual second-order test here rather than assuming feasibility of a straight step. The new principal terms in (23) are λ_E|ξ|²⁴ and μ_E|ξ|⁸, in the reference chart. They dominate the physical order-one Hessian whenever present. That positivity is supplied by the imposed bounds; it is not an uncancelled elliptic term of J.

If a wall has λ_E=μ_E=0 but touches one or both finite-norm caps, the corresponding physical Hessian can still be tested on the intersection of their linearized tangent hyperplanes. These are at most two scalar restrictions. A finite collection of localized oscillatory packets in a patch with a negative symbol has a negative quadratic form on its span for large frequency; intersecting this span with the at-most-two hyperplanes leaves a nonzero negative direction. An inward second-order correction makes the path feasible and has zero first J-variation on this wall. Hence the sign restriction (19) remains necessary in this zero-multiplier branch. Finite scalar constraints do not restore the lost symbol. This reasoning does not apply to an infinite family of pointwise contact restrictions.

**Genuine active geometry constraints require their own reactions.** The declared class (2) intentionally keeps reach, separation, channels and the complete inverse strictly inside their physical margins. Its H⁴ guard is an artificial sufficient geometry constraint, and its multiplier is already μ_E in (22). There are no hidden contact multipliers in that class.

If instead a relaxation allows an actual gap, obstacle or curvature threshold to be reached, (12) and (22) must change. For smooth finite scalar geometry constraints G_α(h)≤0 satisfying a constraint qualification, stationarity reads

\[
 -\sigma_Ew_Ec_E+\lambda_EP_{E,12}h_E+\mu_EP_{E,4}h_E
                         +\sum_\alpha\eta_\alpha D_EG_\alpha=0,
 \qquad\eta_\alpha\ge0,                                      \tag{24}
\]

and the Hessian has the additional \(\sum\eta_\alpha D^2G_\alpha\) on the critical cone. A joint gap constraint has reactions on both walls; it cannot be inserted on just one. For a genuine nonsmooth reach/minimum-gap functional one must use its actual normal cone or establish the required qualification, not invent smooth multipliers.

An explicit model of the issue is a fixed pointwise height guard h≤b_+(y), −h≤b_−(y). Its reaction is ν_+−ν_−, with nonnegative measures supported on the contact sets, rather than a smooth scalar multiple of h. Bounds on derivatives through order two can instead introduce distributions \(\sum_{|\alpha|\le2}(-1)^{|\alpha|}\partial^\alpha\nu_\alpha\). Even a positive Sobolev multiplier then solves an equation forced by these contact distributions; the smooth bootstrap following (22) is unavailable without regularity or absence of the reactions. Merely noting a positive order-24 symbol does not remove this right-hand-side defect. This is an exact missing multiplier term, not evidence that the actual safe class (2) has such contacts.

**Delivered interface and remaining implication.** For the explicitly occupied finite-order class (2), a hypothetical positive minimum has the complete KKT/Hessian system (10), (11), (21)–(23). A positive multiplier regularizes its wall. A wall with both multipliers zero instead satisfies the undivided physical stationarity equation and the degenerately signed order-minus-one condition (16)–(19). No positive-order elliptic term remains in that branch. A negative value of (16) is a concrete second-order exclusion test; a nonnegative value supplies no bound on higher jets. At conormal zeros use (14), not a phase quotient.

The current inputs do not prove that every positive relaxed minimum lies in the positive-multiplier branch on both walls, or give a separate regularity mechanism for the zero-multiplier branch. Even when both walls bootstrap to smoothness, active caps still require an inward residual-decreasing path; smoothness alone does not make the known physical controls feasible in (2). Therefore this probe supplies a usable physical Hessian, its exact cancellation and remaining term, and the precise constraint-regularity alternative. It supplies no zero-residual minimizer, exact pair, general variational no-go, source-price estimate or kernel classification. All new reasoning here remains advice, with no gate or proof promotion.
