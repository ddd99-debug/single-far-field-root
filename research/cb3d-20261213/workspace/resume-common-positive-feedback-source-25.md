# A separating measurement for common hard inclusions and the equation on an enclosing surface

## Statement

Fix the three-dimensional wavenumber \(k>0\), unit direction \(d\), and plane \(p(x)=e^{ikd\cdot x}\). Use the physical reference \(A_0=A_c\cup C,\ B_0=B_c\cup C\) from [the two-dimensional shell eigenspace construction](./resume-arbitrary-angular-functionals-23.md). Its finitely many remote common components \(C\) and the central bodies are smooth solids, \(\overline A_c\subset B_c\), and the exterior of each configuration is connected. Denote its common far field by \(F_0\) in the convention \(e^{ikr}F/(4\pi r)\). Write \(G_X\) for the outgoing Dirichlet Green function of \(X\), \(\mathcal O_X=\mathbb R^3\setminus\overline X\), and \(U_X(\cdot;\omega)\) for its total field under \(e^{ik\omega\cdot x}\). Write \(U\) for \(U_{A_0}(\cdot;d)\), which equals \(U_{B_0}(\cdot;d)\) on \(\mathcal O_{B_0}\). Put \(\Omega=B_c\setminus\overline A_c\).

For a finite Borel measure \(\mu\) supported on a compact \(K\Subset\mathcal O_{B_0}\), set
\[
 (\mathcal T\mu)(\theta)=
 -\int_K U(y)\,[U_{A_0}(y;-\theta)-U_{B_0}(y;-\theta)]\,d\mu(y).
                                                                  \tag{1}
\]
Assume first that the component of \(\mathcal O_{A_0}\setminus K\) containing \(\Omega\) is unbounded.

1. For positive \(\mu\), the entire angular function (1) vanishes precisely when \(\mu\) is supported on \(\{U=0\}\). For a finite sum of point masses at distinct common-fluid points, the same conclusion holds for complex weights after the zero-weight terms are omitted.
2. For any \(h>0\) for which the following class of measures is nonempty, there are a complex spherical polynomial \(g\) and \(\delta>0\), depending on \(K,h\) and the reference, such that
\[
 \Re\int_{S^2}\overline g\,\mathcal T\mu\,d\sigma\ \ge\delta
 \quad\text{if}\quad
 \mu\ge0,\quad \mu(K)=1,\quad \int_K|U|^2\,d\mu\ge h.              \tag{2}
\]
Here and below a spherical polynomial is a finite sum of spherical harmonics. For **actual smooth common hard inclusions** \(E\subset K\), let \(m=\operatorname{cap}_N(E)>0\), with Newtonian kernel \(1/(4\pi|x-y|)\), and \(\mu_E\) be the equilibrium probability. Assume both augmented configurations have connected exteriors. If \(\int|U|^2d\mu_E\ge h\), then for all sufficiently small \(m\), uniformly in the number, shapes and gaps of the inclusions,
\[
 \Re\int_{S^2}\overline g\,[F_{A_0\cup E}-F_{B_0\cup E}]\,d\sigma
       \ge \tfrac12\delta m .                                      \tag{3}
\]
It suffices for smooth positive-width reconnections to approximate these two far fields to combined \(o(m)\) in \(C(S^2)\) to retain the bound with \(\delta/4\). In particular the connected strict-nesting constructions with fixed remote centers in [the common-ball interpolation](./resume-common-ball-second-return-22.md) and its [arbitrary angular measurement extension](./resume-arbitrary-angular-functionals-23.md) have \(\|F_{A_t}-F_{B_t}\|_{L^2(S^2)}\asymp t\) when their widths are chosen sufficiently small. A single spherical polynomial works for each fixed design, uniformly on its compact parameter family.
3. More generally, fix any compact \(K\Subset\mathcal O_{B_0}\), allow it to separate the shell from infinity, and take \(E_n\subset K\) with \(m_n\to0\). If the full angular differences are \(o(m_n)\) in \(L^2\), each weak limit of the \(\mu_{E_n}\) with positive \(\int|U|^2d\mu\) has support separating \(\Omega\) from infinity in \(\mathcal O_{A_0}\). This also applies after reconnections whose combined far error is \(o(m_n)\).

There is an explicit condition at a smooth separating surface. Let \(Q\) be a bounded smooth solid containing \(\overline B_0\) in its interior, with connected \(\Sigma=\partial Q\), connected exterior, and connected interior fluids \(Q\setminus\overline X\) for \(X=A_0,B_0\). Let \(T_\Sigma\) denote the outgoing exterior Dirichlet-to-Neumann map, with normal pointing out of \(Q\), and put
\[
 J_\Sigma[I]=\partial_n I-T_\Sigma(I|_\Sigma),\qquad
 I^\#(x)=e^{-ikd\cdot x}
     -ic\int_{S^2}\overline{F_0(-\omega)}e^{ik\omega\cdot x}\,d\sigma(\omega),
 \qquad c=\frac{k}{8\pi^2}.                                           \tag{4}
\]
For \(\gamma\in L^\infty(\Sigma;\mathbb C)\) the first common-inclusion variation obeys
\[
 \mathcal T(\gamma\,dS)=0\quad\Longleftrightarrow\quad
 \gamma U=\alpha J_\Sigma[p]+\beta J_\Sigma[I^\#]\ \text{on }\Sigma
 \quad\text{for some }\alpha,\beta\in\mathbb C .                       \tag{5}
\]
In particular a positive surface measure with bounded density requires a real nonnegative \(\gamma\) solving this boundary identity. For the related transmission problem with real bounded surface potential \(\lambda\delta_\Sigma\), the two configurations have exactly equal full far fields under the prescribed \(p\) precisely when constants \(\alpha,\beta\in\mathbb C\) satisfy
\[
 \lambda(\alpha U+\beta\overline U)=
       (1-\alpha)J_\Sigma[p]-\beta J_\Sigma[I^\#]\ \text{on }\Sigma .   \tag{6}
\]
Both identities hold in trace sense including zeros of \(U\). Equation (6) concerns a transmission surface. The physical hard-body conclusion is (3). Existence of an exact connected sound-soft CB pair remains open.

## Proof

**Continuation from the central shell.** Form the individual outgoing fields
\[
 W_X(x)=\int_K G_X(x,y)U(y)\,d\mu(y),\qquad X=A_0,B_0 .
\]
Their far fields are the integrals with reciprocal kernel \(U_X(y;-\theta)\) by Green symmetry and its far limit, so their difference is \(-\mathcal T\mu\). The point singularities cancel in \(G_{A_0}-G_{B_0}\) throughout \(\mathcal O_{B_0}\times\mathcal O_{B_0}\). Equivalently the distributional equations for both fields there have the same right side \(U\mu\). Hence \(W_{A_0}-W_{B_0}\) solves the homogeneous Helmholtz equation even across \(K\). If (1) vanishes, Rellich's lemma and continuation in the connected \(\mathcal O_{B_0}\) give equality there. As \(K\) has positive clearance, the equality up to the central outer wall gives \(W_{A_0}|_{\partial B_c}=0\).

On \(\Omega\) the inner field \(W_{A_0}\) solves the homogeneous equation and has zero trace on both walls. The full eigenspace there is \(\operatorname{span}_{\mathbb C}\{U,\overline U\}\) by the cited reference. Thus \(W_{A_0}=\alpha U+\beta\overline U\) in \(\Omega\). The identity continues throughout the component of \(\mathcal O_{A_0}\setminus K\) containing \(\Omega\). When this component is unbounded it contains the exterior of a large sphere. There \(W_{A_0}=O(r^{-1})\), \(U=p+O(r^{-1})\), and \(\overline U=\overline p+O(r^{-1})\). Along the positive \(d\)-ray, take \(kr=2\pi j\) and \(kr=2\pi j+\pi/2\). The two limits give \(\alpha+\beta=\alpha-\beta=0\). The individual far field \(F(W_{A_0})\) therefore vanishes.

Physical time reversal gives, in the inner fluid,
\[
 \overline U(y)=U_{A_0}(y;-d)
      -ic\int_{S^2}\overline{F_0(\theta)}U_{A_0}(y;-\theta)\,d\sigma(\theta).
                                                                    \tag{7}
\]
Indeed the total field for the incidence \(I^\#\) in (4) equals \(\overline U\), by subtracting its incoming spherical component and applying exterior uniqueness. This is the time-reversal identity in the reference cited above. Combining its mixed Green pairing with \(F(W_{A_0})=0\) gives the exact identity
\[
 0= F(W_{A_0})(d)-ic\int\overline{F_0}\,F(W_{A_0})\,d\sigma
   =\int |U|^2\,d\mu .
\]
Positivity proves assertion 1, including the converse by (1). For a finite atomic measure take \(K\) to be its finite support. Removing finitely many points from the connected three-dimensional open fluid leaves it path connected. Now \(W_{A_0}=0\) in the punctured fluid, and the singularity at \(y_j\) has coefficient \(U(y_j)\mu(\{y_j\})/(4\pi)\). Each coefficient is zero separately.

**Uniform sign for positive hard solids.** The probabilities in (2) form a weakly compact convex set. The kernel of (1) and all its angular derivatives are continuous on \(S^2\times K\), uniformly on that compact set. In particular (1) is continuous on these probabilities from weak convergence to \(L^2(S^2)\). Their image is a compact convex set excluding zero by assertion 1. Its element of smallest real Hilbert-space norm supplies a strictly positive separating real inner product by the projection inequality. Approximation of this element in \(L^2\) by a complex spherical polynomial preserves the strict lower bound, since the image has bounded norm. This gives (2).

The positive-capacity expansion for a fixed smooth obstacle gives
\[
 \|F_{A_0\cup E}-F_{B_0\cup E}-m\mathcal T\mu_E\|_{C(S^2)}\le C_Km^2 . \tag{8}
\]
To apply [the uniform Newton-capacity expansion, Eq. (1)](./uniform-nonlinear-capacity-angular-escape.md) to either finite reference configuration, the only background inputs in its layer proof are unique exterior radiation, smooth bounded walls, a fixed inverse for the exterior Dirichlet problem, and bounded derivatives of \(G_X-\Phi\) at positive clearance. All hold on these connected exteriors with finitely many smooth mutually separated boundary components: the fixed radiating Dirichlet estimate on their union gives the regular Green correction by loading all the walls with \(-\Phi(\cdot-y)\). The auxiliary Newtonian charge coercivity and the equilibrium and remainder estimates are on \(E\) itself and independent of the number of background components. Applying that expansion individually and subtracting the common \(F_0\) gives (8), with \(C_K\) independent of the auxiliary geometry. Pairing (8) with \(g\) proves (3) and its stated stability.

In the cited common-ball construction, take \(K\) to be finitely many disjoint small closed balls around the remote centers disjoint from the reference. Choose the centers sufficiently distant that \(|U|\ge1/2\) throughout these neighborhoods. Paths in the open background fluid can detour around these clearance balls, so the component condition holds. The radii \(r_i=tR_i b_i\) have \(R_i\) fixed and \(b_i\) bounded above and below by positive constants over the compact parameters. Monotonicity of capacity for a single ball and subadditivity over their finite union give \(m\asymp t\). Equations (3) and (8) provide the lower and upper bounds in \(L^2\). For every fixed \(t\) uniform far-field convergence under the strict positive-width reconnections permits an additional width restriction with error \(o(t)\), for example \(t^3\); it preserves the original finite-dimensional degree boundary margin. Thus the bounds apply to the actual connected zero of the finite measurement map. For assertion 3 take any weakly convergent subsequence in the original fixed compact housing. Equation (8) implies \(\mathcal T\mu=0\). Apply assertion 1 with \(K\) replaced by \(\operatorname{supp}\mu\) if this support fails to separate \(\Omega\) from infinity. This forces \(\int |U|^2d\mu=0\), which proves the claim.

**A full enclosing surface.** For \(\mu=\gamma\,dS\), the Green potentials are continuous across \(\Sigma\), have zero trace on the original hard bodies, and satisfy
\[
 \partial_n^{\rm int} W_X-\partial_n^{\rm ext} W_X=\gamma U .
\]
This sign follows from \((-\Delta-k^2)\Phi=\delta_0\). If the far difference vanishes, the first continuation argument still gives equality everywhere in \(\mathcal O_{B_0}\), with the source singularities canceled. The shell expansion gives \(W_{A_0}=\alpha U+\beta\overline U\) throughout \(Q\setminus\overline A_0\) by the connected interior-fluid hypothesis. The same formula holds for \(W_{B_0}\) in its interior fluid. On the exterior the common solution with trace \(V=(\alpha U+\beta\overline U)|_\Sigma\) is outgoing, with normal derivative \(T_\Sigma V\). Since \(U-p\) and \(\overline U-I^\#\) are outgoing outside \(Q\), the interior derivative minus \(T_\Sigma V\) equals the right side of (5). Conversely, given (5), place \(\alpha U_X(\cdot;d)+\beta\overline{U_X(\cdot;d)}\) in the respective interior fluid and the common outgoing extension of \(V\) on the exterior. The continuous traces and derivative jump give a global outgoing solution with distributional right side \(\gamma U\,dS\) in each hard-background fluid. Uniqueness after subtracting its Green solution identifies this field with \(W_X\). The exterior fields coincide, proving (5).

For the transmission problem, a total field is continuous and has
\(\partial_n^{\rm ext}u-\partial_n^{\rm int}u=\lambda u|_\Sigma\).
If the two total far fields coincide, the exterior totals agree. Their differences across \(\Sigma\) have the same trace and exterior conormal; the shared jump condition gives equality of the interior conormals there as well. Extending their difference by zero across \(\Sigma\) and using continuation recovers agreement in \(Q\setminus\overline B_0\). The shell argument again gives the same interior form with two constants. The exterior total with trace \(V\) is the total field of the hard solid \(Q\) under \(p\), plus the outgoing Dirichlet solution with trace \(V\). Its exterior derivative is \(J_\Sigma[p]+T_\Sigma V\). Subtraction of the interior derivative gives precisely the right side of (6). Conversely glue the same two interior combinations and this exterior total. Equation (6) gives the required real transmission condition, so both fields solve their prescribed physical problems and have the same full far field. For uniqueness, a homogeneous outgoing solution satisfies the real Green flux identity across the shell because \(\lambda\) is real. Rellich gives zero outside \(Q\); continuity and the jump give zero interior Cauchy data on \(\Sigma\), then continuation gives zero on each connected interior fluid. This establishes both directions of (6).
