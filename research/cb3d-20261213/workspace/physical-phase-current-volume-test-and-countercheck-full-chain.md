# A fixed-plane volume exclusion test and the sharp failure of a universal trapped-volume argument

## Statement

For the original smooth bounded connected solids with connected complete smooth walls, material occupying one side locally, connected own exteriors, and a prescribed unit plane and positive frequency, prove the fixed-reference identities and sign/volume criteria (1)–(6) to their exact scope in the source below. Verify in particular the exclusion of an outward protrusion when its volume criterion is strict, and the construction of original identifiable references with arbitrarily large volume in disjoint invariant tori for that same fixed physical experiment. All constants, limiting integrals and dependency scopes are those printed below.

## Proof

# A volume test from one fixed physical field and its failure on identifiable obstacles with arbitrarily large trapped volume

Let \(A\) be any bounded connected sound-soft material in \(\mathbb R^3\) with a smooth complete connected wall and connected exterior \(G=\mathbb R^3\setminus\bar A\). Fix \(k>0\) and \(d\in S^2\). Write \(p=e^{ikd\cdot x}\), \(U=p+s\) for its physical total field, and \(J=\operatorname{Im}(\bar U\nabla U)\). All the tests below use this particular incident plane. Knowledge of the reference and its exact column determines \(U\) throughout \(G\) by the exterior problem or by outgoing uniqueness and continuation. The formulas concern exact fields.

## Fixed-reference test

Set \(w=\bar pU\) in \(G\) and extend \(w\) by zero on the material. For each \(\epsilon>0\) define on \(\mathbb R^3\)
\[
 a_\epsilon=\frac{\operatorname{Im}(\bar w\nabla w)}{|w|^2+\epsilon^2},
 \qquad
 z_\epsilon=\frac{2\epsilon^2\,\nabla\Re w\times\nabla\Im w}
                     {(|w|^2+\epsilon^2)^2},
 \qquad
 b_\epsilon(x)=\frac1{4\pi}\int_{\mathbb R^3}
   \frac{z_\epsilon(y)\times(x-y)}{|x-y|^3}\,dy .
\]
The first two quantities vanish inside \(A\). Put
\[
 K_\epsilon=J\cdot(kd+a_\epsilon-b_\epsilon),\qquad
 m_k=2|B_{\pi/k}|=\frac{8\pi^4}{3k^3}.
\]
For every bounded connected component \(V\) of \(\{x\in G:U(x)\ne0\}\),
\[
 \int_V K_\epsilon=0,\qquad
 \lim_{\epsilon\downarrow0}\int_V J\cdot b_\epsilon
       =\int_V\frac{|J|^2}{|U|^2}>0,\qquad |V|\ge m_k.                 \tag{1}
\]
Each \(K_\epsilon\) takes both signs in \(V\) and tends uniformly to \(k^2\) at infinity. These assertions allow zeros of the conormal on the original wall, singular or multiple nodal sheets in the exterior, and arbitrary material genus.

Suppose an admissible \(C\) gives the same complete complex far-field column and has a material point outside \(\bar A\). For every \(\epsilon>0\) and \(0<t<k^2\),
\[
                \int_G (t-K_\epsilon)_+\,dx\ \ge\ t\,m_k.              \tag{2}
\]
The integrand has bounded support relative to \(\bar G\). One strict inequality in the opposite direction excludes every competitor extending beyond \(\bar A\), including an enclosing one. The left side may be restricted to \(G\setminus E_0\) for any independently identified subset \(E_0\) of the unbounded nonzero component. Alternatively, if for one \(\epsilon\) every point of \(\{K_\epsilon<0\}\) belongs to that unbounded component, no protruding competitor exists. A competitor lying wholly inside \(A\) requires a further argument. In particular, one can combine the test with the known exclusion of strictly interior matches for a reference wall that is nonanalytic at some point and the exclusion of distinct nested contact. [Nonanalytic-wall comparison](./two-trapped-states-for-nonanalytic-wall-imitation.md)

### The phase correction and the exact identities

The zero extension of \(w\) is locally Lipschitz. Interior and exterior expressions for \(a_\epsilon\) have the same zero trace on \(\partial A\), so its distributional curl has no wall term. Differentiating in the fluid gives \(\nabla\times a_\epsilon=z_\epsilon\). The compact-source outgoing expansion gives \(w=1+O(r^{-1})\), \(\nabla w=O(r^{-1})\) and \(J=kd+O(r^{-1})\), uniformly in the observation angle. Thus \(z_\epsilon=O((1+r)^{-2})\) for each fixed \(\epsilon\), including a bounded interior part. Its Biot–Savart integral is absolutely convergent, continuous, and \(O((1+r)^{-1})\). For the decay bound split the convolution of \((1+|y|)^{-2}\) and \(|x-y|^{-2}\) into \(|y|<|x|/2\), \(|x-y|<|x|/2\), and the remainder, scaling the last integral.

In distributions \(\nabla\times b_\epsilon=z_\epsilon\). Indeed truncate \(a_\epsilon\) with a smooth cutoff equal to one on \(B_R\) and zero off \(B_{2R}\), with gradient \(O(R^{-1})\). The curls of the compactly supported truncations equal \(z_\epsilon\) on \(B_R\), and are \(O(R^{-2})\) on the outer annulus. Their Biot–Savart fields converge to \(b_\epsilon\) on compacts with error \(O(R^{-1})\). For each compact truncation the curl identity follows from \(-\Delta(4\pi |x|)^{-1}=\delta_0\), or the Fourier transform and the divergence-free identity for a curl. Passing to the limit proves the claim. The construction also gives \(\operatorname{div}b_\epsilon=0\), and hence \(-\Delta b_\epsilon=\nabla\times z_\epsilon\). The source in this last equation is real analytic on \(G\). Interior analytic elliptic regularity gives real analyticity of \(b_\epsilon\) and of \(K_\epsilon\) on all of \(G\), through the zeros of \(U\).

The continuous field \(kd+a_\epsilon-b_\epsilon\) is a gradient on \(\mathbb R^3\). This follows from its vanishing distributional curl on a simply connected space, equivalently by mollification and locally uniform passage to the limit in path integrals. Write it as \(\nabla\Phi_\epsilon\), with \(\Phi_\epsilon\) locally \(C^1\). In the physical exterior \(\operatorname{div}J=0\). The boundary of \(V\) consists of zeros of the continuous physical field, allowing points of \(\partial A\). If \(\chi_\delta(|U|)\) equals zero at amplitudes at most \(\delta\) and one at amplitudes at least \(2\delta\), integrating \(\operatorname{div}J=0\) against \(\chi_\delta(|U|)\Phi_\epsilon\) in \(V\) gives \(\int_V J\cdot\nabla\Phi_\epsilon=0\) as \(\delta\downarrow0\). The test is compactly supported in \(V\). The cutoff error has magnitude bounded by a constant times the measure of \(\{x\in V:\delta<|U|<2\delta\}\), since \(|J|\le |U||\nabla U|\) and \(\nabla U\) is bounded on \(\bar V\) from the fluid side. This proof does not use regularity of \(\partial V\).

The pointwise formula in \(G\) is
\[
 J\cdot(kd+a_\epsilon)
       =\frac{|J|^2+\epsilon^2 k d\cdot J}{|U|^2+\epsilon^2}.
\]
It is bounded on \(V\), uniformly for \(0<\epsilon\le1\), by \(|\nabla U|^2+k|J|\). Dominated convergence gives the limit in (1). Its right side is strictly positive because \(J\) is real analytic on connected \(G\), and tends uniformly to \(kd\). Likewise \(K_\epsilon\to k^2\) at infinity. The identity theorem and \(\int_V K_\epsilon=0\) force both signs in each \(V\).

### Why (2) excludes a protruding exact match

The two real quadratures of \(U\) give independent Dirichlet eigenfunctions of \(V\) with eigenvalue \(k^2\). Their membership in \(H^1_0(V)\) follows by multiplying each by \(\chi_\delta(|U|)\). The derivative of the cutoff times the quadrature is bounded on the shrinking layer, and the gradients converge in \(L^2(V)\). A real linear relation on \(V\) would extend throughout \(G\) and contradict the varying asymptotic phase of the unit plane at infinity. On connected bounded \(V\) the first Dirichlet eigenvalue is simple. Each nonzero real quadrature therefore changes sign, and testing with its two sign parts gives Rayleigh quotient \(k^2\) on each of their disjoint open supports \(\{u>0\}\) and \(\{u<0\}\) in \(V\). The sign parts belong to their respective Dirichlet spaces by truncating at strictly positive amplitude. Faber–Krahn gives volume at least \(|B_{\pi/k}|\) on each support.

Let \(E\) be the unbounded common exterior. Rellich identifies \(U\) and the physical field of \(C\) on \(E\). On the boundary of \(E\) relative to \(G\), their limit is zero because this boundary is contained in \(\partial C\). Choose \(x\in C\setminus\bar A\) with \(U(x)\ne0\); there is such a point by analyticity. Its nonzero component cannot reach \(E\) and is bounded. The same component avoids every \(E_0\) in the statement. For this \(V\),
\[
 t|V|=\int_V(t-K_\epsilon)\le\int_{G\setminus E_0}(t-K_\epsilon)_+ .
\]
This proves (2) for outer and crossing competitors, including cases with hidden shared fluid.

## No universal bound on physically trapped volume

For every \(k>0,d\in S^2\), and every \(M>0\), there is one admissible real-analytic ball-type body of revolution \(A\) whose true axial experiment \(k,d\) has finitely many disjoint smooth invariant solid tori of total volume greater than \(M\). Every torus is contained in the true exterior. Its boundary is tangent to \(J\) and has nonzero total field. The same \(A\) may be chosen to be identifiable against every smooth admissible competitor, at every individual positive frequency and direction. In particular, for this fixed \(A,k,d\), every \(C^1\) scalar \(\Phi\) on the exterior and every \(t>0\) satisfy
\[
          \int_G (t-J\cdot\nabla\Phi)_+\,dx > Mt .                     \tag{3}
\]
An infinite left side is allowed for a general \(\Phi\). This lower bound holds simultaneously for every phase correction, even one chosen after viewing the full field. It exhibits a physical obstruction to deducing an unconditional sign or small whole-exterior deficit from one unit incoming plane. The punctured tori can all lie in the unbounded nonzero component.

**Persistence of a fixed positive volume.** Rotate so \(d=e_3\). Take the ball-type body of revolution with a transverse meridional zero of its actual axial field at the prescribed \(k\), supplied by the single-window construction. In a positive-radius meridian disk about the zero, the stream function defined by \(\psi_\rho=\rho J_z,\ \psi_z=-\rho J_\rho\) has definite Hessian at its critical point. Shrinking the disk, and replacing \(\psi\) by \(-\psi\) if needed, makes the function strictly convex there. Choose two concentric smaller disks and a level strictly above the maximum of \(\psi\) on the inner disk and below the minimum on the boundary of the outer disk. Such a choice follows by first fixing the outer disk, then shrinking the inner one. Normalize the stream function at the disk center. The level continues to bound a smooth strictly convex sublevel disk under sufficiently small \(C^2\) perturbations of the physical field in the meridian that preserve axial symmetry. The perturbed sublevel contains the inner disk, so its rotation encloses a fixed volume \(c>0\). Its boundary avoids field zeros because its stream gradient is nonzero. For sufficiently small perturbations, the simple zero persists uniquely in the disk, by the inverse function theorem and the positive lower bound of \(|U|\) off its neighborhood. The core and periodic stream curves follow from strict convexity. Multiplication of \(U\) by a unit complex constant preserves the construction. [Single-window physical experiment](./2026-12-02-three-physical-phase-current-tori-one-polar-window.md) and [independent verification](./single-aperture-three-physical-vortices-genus-zero-review-02/verification.json)

**Many cavities with one incident wave.** With this fixed \(c\), first choose \(N\) with \(Nc>M\). Place \(N\) translated copies of the reference on the same axis at spacing \(L\). In coordinates centered at copy \(j\), the incident plane differs by a unit constant. The physical exterior solution for the union, on the meridional target disk of each copy, approaches its translated single-body solution in \(C^2\) as \(L\to\infty\) for this fixed \(N\). To see this, use the invertible outgoing combined single- and double-layer Dirichlet integral equation on each separate smooth wall with coupling \(-i\eta\), \(\eta>0\). Off-diagonal kernels and any fixed finite number of their local derivatives are \(O(L^{-1})\) between distinct copies, since \(k\) is fixed and all the copy diameters are fixed. The simultaneous operator is an \(O_N(L^{-1})\) perturbation of the invertible diagonal system on the product of continuous boundary spaces. A Neumann series gives convergence of the densities after including the actual incident phases. Evaluating at positive wall distance on the fixed disks gives convergence of the fields and their derivatives. Choose \(L\) so the strict inequalities giving the \(N\) volume bounds have a common margin.

Join consecutive copies by thin circular tubes along the symmetry axis, smoothing the attachments while preserving axial symmetry. A ball-type body of revolution in this construction has a meridian boundary arc with two transverse smooth pole caps on the axis, and its material meets the axis in the interval between these caps. Join successive polar caps across their intervening axial gaps. A finite tree of such connections produces a single smooth ball-type body with connected exterior. More explicitly one may round outward in vanishing neighborhoods of the tube and cap joins so that the solid contains the original copies and all added points approach the adjoining closed axial segments. The target disks stay a positive distance from these segments.

For fixed \(N,L\), the physical fields of the joined bodies converge in \(C^2\) on all the target disks to the field of the unjoined union as tube radius goes to zero. In a fixed enclosing ball impose the exact outgoing boundary operator. The Dirichlet spaces, zero extended into each solid, converge in the sense of Mosco to the space for the unjoined union. Weak limits vanish in the original smooth solids because these solids are contained at every stage. For recovery it is enough to approximate smooth tests already vanishing near the original solids. A finite union of bounded axial segments has zero three-dimensional \(H^1\)-capacity, by logarithmic radial cutoffs and small endpoint balls. The tests can thus first be made zero in a neighborhood of these finite segments, then used unchanged for all sufficiently thin joins. The fixed outer variational form has a Gårding bound. An unbounded sequence of physical norms, normalized to one, would have a weak \(H^1\) and strong \(L^2\) subsequence solving the homogeneous limiting exterior problem by the recovery argument. Outgoing uniqueness gives zero, contradicting the norm bound by Gårding's inequality. This also yields convergence in \(L^2\) for the actual solutions and interior \(C^2\) convergence on the disks. Choose the joins thin enough to preserve the margins. This argument is at a single prescribed frequency with possibly very long but fixed joins.

The \(N\) target inequalities remain open under small smooth axisymmetric shape variations by the same outgoing inverse on a fixed domain and interior estimates away from the wall. The density theorem for axis-touching spherical-type analytic profiles supplies a single identifiable analytic body in this neighborhood. It can simultaneously be chosen from the set whose meridional physical zero set has no arcs for every axial experiment. In that case the positive-radius meridian zeros are locally discrete. Their rotated circles together with the axis cannot separate the connected exterior into different nonzero components, as in the physical wall-access proof. [Analytic profile theorem](./axis-touching-analytic-profiles-interior-sector-controls-all-single-planes-v2.md), [independent verification](./axis-touching-analytic-profiles-all-single-planes-review-02/verification.json), and [nonzero-component argument](./2026-12-02-periodic-phase-flow-and-complete-wall-access.md)

Finally, for each smooth solid torus \(T_j\), \(\operatorname{div}J=0\) and \(J\cdot\nu=0\) on \(\partial T_j\) imply \(\int_{T_j}J\cdot\nabla\Phi=0\). Integrating the positive part over their union proves (3). Choosing \(M>m_k\) defeats the unlocalized test (2) even on these universally identifiable single bodies. Equations (1) and (2) and the construction constitute an author proof. The two linked input theorems have independent native verdicts. The general fixed-wall conjecture remains open.


# Three periodic phase-current regions for a simply connected sound-soft obstacle with one incident plane

## Statement

Fix \(k_*>0\) and \(d\in S^2\). There is a single bounded real-analytic sound-soft solid of revolution \(A\), diffeomorphic to a closed three-ball after taking its closure, and an open interval \(I\ni k_*\), with the following property. For each \(k\in I\) and for either incident plane \(e^{\pm ikd\cdot x}\), the true physical current
\[
                     J=\operatorname{Im}(\bar U\nabla U)
\]
has three disjoint bounded invariant open solid tori in the connected physical exterior. In each torus the core is a regular zero circle of the complex field. Every other point is on a periodic, nonstationary current line, with phase gain \(2\pi\) in one positive circuit. The positions of the tori can depend on the frequency and the sign. The two experiment signs are treated separately.

The construction uses a single polar opening in a spherical Dirichlet screen, followed by approximation with positive-thickness smooth spherical-type solids. The chamber field at the first order of the aperture size takes values in a fixed real line in the complex plane, so its phase on its nonzero set is fixed modulo \(\pi\). Its next independent real direction comes from the angular derivative of a single Poisson kernel and the angular variation of the *physical* full-ball conormal. The construction excludes almost-everywhere phase-current escape as an argument for uniqueness even when the material and its wall have trivial fundamental group. An exact competing Dirichlet wall would impose zero field on that additional wall. The invariant tori here have nonzero field on their boundaries.

## Proof

### The physical aperture trace

Rescale and rotate so that \(k_*=1\), \(d=e_3\). Write \(S_R=\partial B_R\), \(p=R e_3\), and \(t=1-y_3/R\) on \(S_R\). Remove a single open geodesic cap \(D_\epsilon\) of radius \(\epsilon\) around \(p\), and write \(\Gamma_\epsilon=S_R\setminus D_\epsilon\). For now fix \(R>0\) such that the unit-wavenumber interior Dirichlet problem on \(B_R\) is nonresonant. The two incident directions have polar conormals \(q(t)\) for the true Dirichlet full ball. Each conormal is real-analytic in \(t\) near zero, with complex values. Write
\[
                  q(t)=q_0+q_1t+O(t^2),\qquad
                  \Delta=\operatorname{Im}(\bar q_0q_1).
\]
We will verify \(\Delta\ne0\) for both incident directions and the same \(R\). Constants below may depend on this fixed \(R\).

Let \(X_\epsilon\) be the closed subspace of \(H^{1/2}(S_R)\) supported on \(\overline{D_\epsilon}\), with its inherited norm. The screen field has common trace \(g\in X_\epsilon\). With radial derivatives on both sides its equation is
\[
          \langle T g,h\rangle=\int_{D_\epsilon}q\bar h,\qquad
          T=T_i-T_e,\quad h\in X_\epsilon,                         \tag{1}
\]
where \(T_i\) is the interior Dirichlet-to-Neumann operator and \(T_e\) the outgoing exterior one. This follows by matching radial derivatives of the interior solution of trace \(g\) and the full-ball physical solution plus the exterior outgoing extension of \(g\). On the screen their traces vanish. The supported trace space for the smooth cap is the closure of compactly supported smooth cap tests in the whole-sphere \(H^{1/2}\) norm. Its smooth rim is a curve of zero three-dimensional \(H^1\)-capacity, by logarithmic tubular cutoffs. Thus (1) enforces the usual Dirichlet screen problem.

In the real spherical harmonic basis decompose \(T=H+iC\) into real operators by splitting its multipliers into real and imaginary parts. The operator \(H\) is real symmetric. It differs from the zero-frequency difference \(L\) by an operator bounded on \(L^2(S_R)\). Indeed the multipliers of \(L\) are \((2\ell+1)/R\), while those of \(T\) are \(j_\ell'(R)/j_\ell(R)-h_\ell'(R)/h_\ell(R)\), \(h_\ell=j_\ell+i y_\ell\). The usual derivative recurrences and fixed-argument large-order estimates give a difference \(O_R(1/\ell)\). The multipliers of \(C\) are \(-1/(R^2|h_\ell(R)|^2)\) by the spherical Wronskian. They decay factorially, hence \(C\) has a smooth kernel.

The embedding \(H^{1/2}(S_R)\hookrightarrow L^4(S_R)\) and the cap area give
\[
          \|f\|_2\le C_R\epsilon^{1/2}\|f\|_{H^{1/2}},\qquad
          \|f\|_1\le C_R\epsilon^{3/2}\|f\|_{H^{1/2}}
                  \quad(f\in X_\epsilon).                           \tag{2}
\]
Since \(L\) induces an equivalent \(H^{1/2}\) energy, the \(H-L\) form on \(X_\epsilon\) is \(O(\epsilon)\) relative to this energy. The restricted real form \(H_\epsilon\) is uniformly coercive and bounded for small \(\epsilon\). Write \(N_\epsilon=H_\epsilon^{-1}\) on the dual of \(X_\epsilon\). By (2) the restricted \(C\) has operator norm \(O(\epsilon^3)\) from \(X_\epsilon\) to its dual, as its kernel is bounded. Thus (1) has a uniformly bounded inverse in these norms.

Let \(w_n=N_\epsilon(t^n)\), interpreting each real density as a surface-integration functional. Since \(t=O(\epsilon^2)\) on the cap, \(\|w_n\|_{H^{1/2}}=O(\epsilon^{3/2+2n})\). Equation (1), the \(O(\epsilon^3)\) imaginary operator and the Taylor remainder in \(q\) give
\[
              g=q_0 w_0+q_1w_1+O_{H^{1/2}}(\epsilon^{9/2}).         \tag{3}
\]
The forcing Taylor remainder has dual norm \(O(\epsilon^{11/2})\). The imaginary operator applied to the two displayed leading terms is \(O(\epsilon^{9/2})\). This proves (3) without assuming a real aperture trace.

Set
\[
 a=\int w_0,\qquad b=\int t w_0=\int w_1,\qquad c=\int t w_1 .
\]
Equality in the definition of \(b\) is the symmetry of \(N_\epsilon\). The real \(2\)-by-\(2\) Gram matrix of \(1,t/\epsilon^2\) through \(N_\epsilon\) has both eigenvalues between \(c_1\epsilon^3\) and \(c_2\epsilon^3\), uniformly for small \(\epsilon\). The upper bound follows from (2). For the lower bound, choose two fixed nonnegative bumps in different radial portions of the unit tangent disk, with different weighted means of the squared radius. Rescale each bump by the geodesic chart \(y=\exp_p(\epsilon \eta)\). Its energy norm squared is \(O(\epsilon)\) by the two-dimensional fractional seminorm scaling. The \(2\)-by-\(2\) matrix of the integrals of \(1,t/\epsilon^2\) against these bumps, divided by \(\epsilon^2\), tends to an invertible real matrix, since \(t/\epsilon^2\to |\eta|^2/(2R^2)\). For each real linear combination of the two functionals with coefficient vector of Euclidean norm one, one of its two tests has absolute pairing \(\ge c\epsilon^2\). The dual energy therefore has squared norm \(\ge c'\epsilon^3\). In particular
\[
      a\asymp\epsilon^3,\quad b=O(\epsilon^5),\quad
      c=O(\epsilon^7),\quad ac-b^2\asymp\epsilon^{10}.             \tag{4}
\]

Let \(M_n=\int t^n g\). For \(n=0,1\), (2) and (3) give
\[
 M_0=q_0a+q_1b+O(\epsilon^6),\qquad
 M_1=q_0b+q_1c+O(\epsilon^8).
\]
When \(\Delta\ne0\), \(q_0\ne0\), \( |M_0|\asymp\epsilon^3\), and
\[
 \operatorname{Im}(\bar M_0 M_1)
      =\Delta(ac-b^2)+O(\epsilon^{11}),\qquad
 \alpha_\epsilon:=\operatorname{Im}(M_1/M_0),\quad
 |\alpha_\epsilon|\asymp\epsilon^4.                                \tag{5}
\]
One also has \(\|g/M_0\|_1=O(1)\) and
\(\|\operatorname{Im}(g/M_0)\|_1=O(\epsilon^2)\). Indeed
\(q_0/M_0=a^{-1}(1+O(\epsilon^2))\), \(w_0/a\) is real and has bounded \(L^1\) norm, and the remaining terms in (3) divided by \(M_0\) have \(L^1\) norm \(O(\epsilon^2)\).

## The two real limits of the chamber field

The solution is axisymmetric. Denote the azimuthal average of the real interior Helmholtz Poisson kernel by \(P(x,t)\), where the boundary point is at colatitude \(\arccos(1-t)\). It is analytic in \(t\) near zero, uniformly with all fixed \(x\)-derivatives on compact interior sets. For example, in the spherical series its angular factor is \(P_\ell(\mu)P_\ell(1-t)\), \(\mu=x_3/|x|\), by the addition theorem. On fixed compact interior sets the radial quotient decays geometrically in \(\ell\), which justifies all fixed derivatives at and near \(t=0\). Put \(P_0(x)=P(x,0)\), \(P_1(x)=\partial_tP(x,0)\). The chamber field is \(U_\epsilon(x)=\int P(x,t)g(y)\,dS_y\). Taylor expansion and (5) give for every fixed \(j\) on such a compact set
\[
 \operatorname{Re}(U_\epsilon/M_0)=P_0+O_{C^j}(\epsilon^2),\qquad
 \frac{\operatorname{Im}(U_\epsilon/M_0)}{\alpha_\epsilon}
                         =P_1+O_{C^j}(\epsilon^2).                 \tag{6}
\]
For the second identity the constant term has exactly zero imaginary part and the linear term is exactly \(\alpha_\epsilon P_1\). The imaginary integral of the quadratic remainder is \(O_{C^j}(\epsilon^4)\|\operatorname{Im}(g/M_0)\|_1=O_{C^j}(\epsilon^6)\), giving the claimed error after division. Thus the variation of the true complex weight across one aperture yields two independently detected real fields.

Up to the common factor \(4\pi R^2\), these fields are
\[
 \begin{split}
 H_0(r,\mu)&=\sum_{\ell\ge0}(2\ell+1)\frac{j_\ell(r)}{j_\ell(R)}
                                      P_\ell(\mu),\\
 H_1(r,\mu)&=-\sum_{\ell\ge1}\frac{\ell(\ell+1)}2(2\ell+1)
             \frac{j_\ell(r)}{j_\ell(R)}P_\ell(\mu).
 \end{split}                                                       \tag{7}
\]
At \(R_0=2\pi\) only the radial denominator \(j_0(R_0)\) vanishes. The finite recurrence at the end verifies nonvanishing in degrees 1 through 8. In all degrees \(\ell\ge9\), and at \(0<x\le2\pi\), the alternating series yields
\[
 \frac{x^\ell}{(2\ell+1)!!}
 \left(1-\frac{x^2}{2(2\ell+3)}\right)
 \le j_\ell(x)\le\frac{x^\ell}{(2\ell+1)!!}.
\]
These bounds remain valid on a fixed small upward enlargement of \(2\pi\) with squared upper radius below \(40\). For \(r\) near \(\pi\) all positive-degree expansions in (7) are therefore regular at \(R_0\), with differentiated convergence on the indicated real angular intervals, by local geometric decay and the standard Bessel and Legendre derivative recurrences. Multiplication of \(H_0\) by \(j_0(R)\) gives a smooth extension with value \(j_0(r)\) at \(R_0\). The radial derivative \(j_0'(\pi)\ne0\). Thus the \(H_0=0\) graph \(r=r_R(\mu)\) tends in \(C^1\) to \(r=\pi\) on each of the three closed intervals below as \(R\to R_0\), \(R\ne R_0\). The radial derivative of \(H_0\) on the graph is nonzero.

On that limiting graph the angular field is \(B(\mu)=\sum_{\ell\ge1}c_\ell P_\ell(\mu)\), with \(c_\ell=-\ell(\ell+1)(2\ell+1)j_\ell(\pi)/(2j_\ell(2\pi))\). It has a simple zero in each of
\[
     [-0.6834,-0.6829],\qquad [0.3088,0.3094],\qquad
     [0.9305,0.9309].                                               \tag{8}
\]
For completeness, truncate at degree 22. The explicit rational test below checks the opposite endpoint signs with a margin exceeding \(1/100\) and the midpoint derivative bound \(|B_{22}'(\mu_{\rm mid})|>5+300000\,|I|/2\). Its signs on the three intervals are respectively negative, positive and negative for the derivative. The bound \(\sum_{\ell\le22}|c_\ell|\ell^4<300000\), together with two applications of the polynomial Markov inequality \(\|P_\ell\|_\infty=1\), controls the variation of \(B_{22}'\) there. For \(\ell\ge23\), the Bessel bounds give \(|c_\ell|\le b_\ell=(2\ell+1)\ell(\ell+1)2^{-\ell}\). Both \(b_\ell\) and \(b_\ell\ell^2\) have consecutive ratios below \(2/3\) starting at degree 23. Hence the full function tail costs at most \(3b_{23}<1/100\) and the derivative tail at most \(3b_{23}23^2<5\). This proves (8). For every sufficiently close nonresonant \(R\), the field \(H_1(r_R(\mu),\mu)\) retains all three transverse zeros. Consequently the two real fields in (7) have three transverse common zeros in the positive-radius meridian.

## The two conormal slopes are physical and nonzero

For the axial incidence sign \(\sigma=\pm1\) the full-ball conormal on the north cap has the expansion
\[
 q(t)=\sum_{\ell\ge0}\sigma^\ell v_\ell P_\ell(1-t),\qquad
 v_\ell=(2\ell+1)i^\ell\frac{-i}{R^2 h_\ell(R)} .
\]
This is the Wronskian formula for the genuine plane plus the outgoing full-ball scattered field. In particular \(q_1=-\sum_\ell \ell(\ell+1)\sigma^\ell v_\ell/2\). At \(R=2\pi\) the rigorous enclosures are
\[
 \begin{array}{c|c}
 \sigma&\operatorname{Im}(\bar q_0q_1)\\ \hline
 +1&(-0.148,-0.147)\\
 -1&(27.52,27.53).
 \end{array}                                                       \tag{9}
\]
The exterior problem is regular at this radius. For the finite sums use degrees \(0,\ldots,25\). The Neumann recurrence gives \(y_{25}/y_{24}>25/R\), \(y_{24},y_{25}<0\), and \(51/(R^2|y_{25}|)<10^{-11}\), checked in the code. The first ratio propagates to \(y_\ell/y_{\ell-1}\ge\ell/R\) for all \(\ell\ge25\). Thus consecutive \(v_\ell\) modulus *majorants* \((2\ell+1)/(R^2|y_\ell|)\) decrease by a factor below \(1/3\) there. After weighting by \(\ell(\ell+1)/2\) their consecutive ratios are below \(1/2\). The total omissions have modulus below \(10^{-11}\) and \(10^{-8}\) for \(q_0\) and \(q_1\), respectively. This proves (9) with the rational arithmetic below. Exterior continuity in \(R\), also immediate from the locally uniform Hankel series, preserves both determinants. Choose a single sufficiently close nonresonant \(R\) satisfying this condition and (8).

For each axial direction, (6) implies all three regular meridional zeros persist in the single-window *physical screen field* for sufficiently small \(\epsilon>0\). Indeed choose pairwise disjoint compact disks about the three limiting points where the Jacobian is invertible and the boundary degree is nonzero. The normalized pair in (6) is an invertible real-linear change of the complex pressure values for each fixed small \(\epsilon\). Its \(C^1\) convergence preserves both conditions on the disks, so there is a true complex zero in each. A common \(\epsilon\) works for both signs.

## A spherical-type thick solid and the phase flow

Fix this \(\epsilon\). A nested family of regular neighborhoods of the screen is obtained by writing \(\mu=z/r,\ c_0=\cos(\epsilon/R)\) and
\[
 \Phi(\mu)=
 \begin{cases}0,&\mu\le c_0,\\ \exp[-1/(\mu-c_0)],&\mu>c_0.\end{cases}
 \qquad
 K_h=\{(r-R)^2+\Phi(\mu)\le h^2\}.
\]
Take this definition on \(R/2<r<3R/2\) at sufficiently small \(h>0\). Both spherical faces close regularly at the south axis. The level boundary is regular by its radial derivative except at \(r=R\), where \(\Phi'\ne0\). The positive-radius meridian has one smooth wall arc between two regular contacts on the south portion of the axis. The meridian section is the disk between this arc and its axis segment. Rotation gives a smooth spherical wall bounding a closed three-ball with connected exterior.

To justify the physical field limit, work in an enclosing ball with the exact outgoing boundary condition. The \(H^1\) spaces of zero extensions through \(K_h\) increase as \(h\downarrow0\), with dense union in the Dirichlet screen space. Indeed smooth functions vanishing in a neighborhood of the screen belong to the solid space for sufficiently small \(h\), and define the screen-space closure. The equivalence to imposing zero trace on the two faces follows since the smooth rim has zero capacity. A common Gårding inequality holds for the enclosing-ball forms. An unbounded sequence of physical norms, after normalization, has a weak \(H^1\), strong \(L^2\) limit solving the homogeneous outgoing screen problem, by testing on the dense union. Rellich uniqueness and the connectedness of the one-window sphere complement give zero, and the Gårding bound contradicts normalization. Applying the same test argument to the bounded solutions gives strong \(L^2\) convergence to the screen field and, by interior elliptic regularity, \(C^j\) convergence near the three fixed meridian disks. Thus the actual positive thickness can be chosen to retain all six incidence-specific regular zeros. The geometry remains exactly rotationally invariant.

Write \(U=u+iv\) near one regular meridian zero \((\rho_0,z_0)\), with \(\delta=\partial_\rho u\,\partial_zv-\partial_z u\,\partial_\rho v\ne0\). Axisymmetry gives no azimuthal current, and \(\operatorname{div}J=0\) gives a local stream function \(\psi_\rho=\rho J_z,\ \psi_z=-\rho J_\rho\). At the zero,
\[
 D(J_\rho,J_z)=\delta
 \begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 D^2\psi=\rho_0\delta I.
\]
The Morse lemma gives a meridian disk foliated, off its center, by regular closed stream curves. Rotation gives an invariant open solid torus. Each regular current orbit inside is periodic, encloses a single complex meridian zero of local degree of absolute value one, and gains exactly \(2\pi\) because \(d(\arg U)(J)=|J|^2/|U|^2>0\). Choose nonoverlapping disks for the three distinct radii or latitudes for each fixed sign.

Both sets of three rank-two zeros persist for every sufficiently small rotational smooth shape perturbation and all frequencies in an open interval about \(k_*\). The genuine total fields on their fixed compact fluid disks vary in \(C^1\) jointly with the frequency and shape. This follows by pulling the truncated exterior variational problem to its original domain by a collar diffeomorphism, using continuity of the inverse with the exact outgoing enclosing-sphere condition and then interior elliptic regularity near the disks. Approximate the smooth meridian by an analytic spherical-type meridian in this neighborhood. For example double the physical meridian by reflection of the radial coordinate across its axis to form a regular smooth closed plane curve. Fourier truncations of a symmetric arclength parametrization preserve reflection and transverse intersections with the axis. They also converge as smooth rotated walls at both poles: the height is an even smooth function of radial distance there, and each fixed Cartesian derivative of its radial extension is controlled by finitely many derivatives of the even height. The resulting analytic solid proves the stated theorem after rescaling and rotation.

The further choice that this *same* real-analytic reference is identifiable among all original smooth obstacles at **every** positive-frequency single-plane experiment follows on applying the existing spherical-type analytic density theorem to this open meridian neighborhood. Its admissible profiles have the same fixed axis. The phase-current construction and the shape and frequency openness above are independent of that density result. [Spherical-type analytic density theorem, revised complete source](./axis-touching-analytic-profiles-interior-sector-controls-all-single-planes-v2.md) and [native verification of the revised result](./axis-touching-analytic-profiles-all-single-planes-review-02/verification.json).

## Reproducible rational coefficient checks

In the stand-alone Python code below all elementary interval operations round their endpoints outward. The analytic tail bounds above extend the finite computations to their full series.

```python
from fractions import Fraction as Q
D = 10**38
class I:
    def __init__(self, a, b=None):
        a, b = Q(a), Q(a if b is None else b)
        self.a, self.b = Q((a*D)//1,D), Q(-((-b*D)//1),D)
    @staticmethod
    def c(x): return x if isinstance(x,I) else I(x)
    def __neg__(s): return I(-s.b,-s.a)
    def __add__(s,t):
        t=I.c(t); return I(s.a+t.a,s.b+t.b)
    __radd__=__add__
    def __sub__(s,t): return s+-I.c(t)
    def __mul__(s,t):
        t=I.c(t); w=[u*v for u in (s.a,s.b) for v in (t.a,t.b)]
        return I(min(w),max(w))
    __rmul__=__mul__
    def __truediv__(s,t):
        t=I.c(t); assert t.a*t.b>0
        return s*I(1/t.b,1/t.a)
    def __rtruediv__(s,t): return I.c(t)/s
def ai(q,n):
    a=sum(Q((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    b=a+Q((-1)**n,(2*n+1)*q**(2*n+1))
    return I(min(a,b),max(a,b))
pi=16*ai(5,40)-4*ai(239,14)
R=2*pi
def rec(x,v0,v1,L):
    a=[I.c(v0),I.c(v1)]
    for l in range(1,L): a.append((2*l+1)*a[l]/x-a[l-1])
    return a
def bounds(x,a,b):
    assert Q(a)<x.a and x.b<Q(b),(float(x.a),float(x.b),a,b)
j=rec(R,0,-1/R,25)
y=rec(R,-1/R,-1/(R*R),25)
for l,lo,hi in [(1,'-.160','-.159'),(2,'-.077','-.075'),(3,'.098','.100'),
               (4,'.185','.187'),(5,'.167','.169'),(6,'.107','.109'),
               (7,'.054','.056'),(8,'.023','.025')]:
    bounds(j[l],lo,hi)
assert (y[25]/y[24]-25/R).a>0
bounds(51/(R*R*(-y[25])),0,'1e-11')
qp=[I(0),I(0)]
qm=[I(0),I(0)]
for l in range(26):
    g=(2*l+1)/(R*R*(j[l]*j[l]+y[l]*y[l]))
    a,b=-g*y[l],-g*j[l]
    for _ in range(l%4): a,b=-b,a
    for n,v in enumerate((a,b)):
        qp[n]=qp[n]+v
        qm[n]=qm[n]+(-1)**l*v
tail=I(Q(-1,10**11),Q(1,10**11))
qp=[v+tail for v in qp]
qm=[v+tail for v in qm]
for v,lo,hi in zip(qp+qm,['.00817','-.07735','.30015','-2.03692'],
                       ['.00818','-.07733','.30017','-2.03690']):
    bounds(v,lo,hi)

# Single-window moments of the two axial illuminations.
dqplus=[I(0),I(0)]
dqminus=[I(0),I(0)]
for l in range(26):
    g=(2*l+1)/(R*R*(j[l]*j[l]+y[l]*y[l]))
    a,b=-g*y[l],-g*j[l]
    for _ in range(l%4): a,b=-b,a
    for n,v in enumerate((a,b)):
        s=Q(-l*(l+1),2)*v
        dqplus[n]=dqplus[n]+s
        dqminus[n]=dqminus[n]+(-1)**l*s
rtail=I(Q(-1,10**8),Q(1,10**8))
for q,dq,lo,hi in [(qp,dqplus,'-.148','-.147'),(qm,dqminus,'27.52','27.53')]:
    dq=[v+rtail for v in dq]
    bounds(q[0]*dq[1]-q[1]*dq[0],lo,hi)

# Zeros of the angular derivative of the single-pole Poisson kernel.
p=rec(pi,0,1/pi,22)
C=[I(0)]+[Q(-(2*l+1)*l*(l+1),2)*p[l]/j[l] for l in range(1,23)]
assert sum(max(abs(v.a),abs(v.b))*l**4 for l,v in enumerate(C)) < 300000
def angular(mu):
    mu=I(mu); p0,p1,d0,d1=I(0),I(1),I(0),I(0)
    val,dval=I(0),I(0)
    for l,c in enumerate(C):
        val,dval=val+c*p1,dval+c*d1
        d0,d1=d1,((2*l+1)*(p1+mu*d1)-l*d0)/(l+1)
        p0,p1=p1,((2*l+1)*mu*p1-l*p0)/(l+1)
    return val,dval
for low,high,sign in [('-.6834','-.6829',-1),('.3088','.3094',1),('.9305','.9309',-1)]:
    low,high=Q(low),Q(high)
    left=angular(low)[0]; right=angular(high)[0]; slope=angular((low+high)/2)[1]
    assert (sign*left).b < Q(-1,100) and (sign*right).a>Q(1,100)
    assert (sign*slope).a > 5 + 300000*(high-low)/2
b23=Q(47*23*24,2**23)
assert 3*b23<Q(1,100) and 3*b23*23**2<5
print('single-window angular signs and both physical phase slopes passed')
```



### Verified background for the all-single-plane selection

Native full-chain binding {
  "run_id": "20261202T121736Z_12a1452adceb",
  "statement_sha256": "12a1452adcebf41f574a03e9ec2bfb54f80871daaa464718ac911b1cdb65cfce",
  "proof_sha256": "e444b1e3bf4f2a3f0c69b12ceb75c73fbee6ec6273a705885b9842c57ea334f5",
  "body_sha256": "2dac675c9e97d87a38d21cf83d8e68703afdb508b6b3c9838ae64636477295f7",
  "service_sources_sha256": {
    "prompt.md": "5f76adccca9057c7f0c8184019f820342e7f9abc270f5b0995a4e815afe9f84d",
    "log.md": "238ebfad35f860651fbfe87e0c818b586b75c27cf32e9c6d7feecf2a6c764192",
    "verification.json": "5087a768776eaa2f0c2373656e0a80fd7acc69ebd189c642da43fc3eae05804d"
  },
  "input_strings_present_in_native_prompt": true,
  "prompt_newline_comparison": "exact request strings after reversing one Windows text-write CRLF translation, raw prompt retained",
  "response_equals_native_result": true,
  "verdict": "correct",
  "gaps": [],
  "critical_errors": [],
  "scope": "Full all-frequency sphere-type chain. The kernel lemma is exactly the two positive-radius wall targets used in the proof."
}


# Axial interior evaluations and all single experiments for analytic spherical-type rotational walls

## Statement

Every smooth CB surface of revolution meeting its axis is approximable in the smooth topology by *one fixed real analytic reference in each neighborhood* that is identified against every original smooth competitor for all positive frequencies and all incident directions, using the complete complex far field of the single unit plane at the experiment in question. The profile chart has a residual subset with this property. Use the original sound-soft boundary, connected material, connected complete wall, connected own exterior, arbitrary allowed competitor topology. The proof uses analytic sectors avoiding the axis for deep evaluations and the physical three-dimensional collar at the real poles. It does not require meridian Schrödinger conjugation on the axis or full real continuation through polar segments inside the material.

## Proof

We use the toroidal interior-control argument, the exterior meridian Hessian and the angular period and Goursat formulas appended below. We detail the modifications at the axis, including the restricted perturbation space. Work with signed meridian coordinate \(u=r+iz\) and physical half-plane \(r>0\). The quotient of the complete connected embedded smooth wall by rotations is a compact connected interval, since its off-axis points are ordinary one-dimensional quotient points and its axis points have invariant perpendicular tangent planes and locally give half-intervals. Near an endpoint the wall is an even smooth graph \(z=z(r)\). Double the quotient by signed reflection \(\sigma u=-\bar u\). It is an embedded smooth Jordan curve bounding the doubled section. Use counterclockwise arclength parametrization with fixed parameters \(\pm i\) at the two poles and the right semicircle in \(r>0\), so that \(f(-\bar w)=-\overline{f(w)}\). Approximate with Laurent polynomials retaining this reflection; every finite smooth order of the rotated surface is approximated even at the poles, since a smooth even height on the meridian has a smooth radial extension, with each finite Cartesian derivative controlled by finitely many derivatives of the even height (Taylor formula at zero). Select a narrow fixed analytic annulus \(r_0\le |w|\le R,\ R>1/r_0\) of positive width on which a chosen polynomial reference is embedded and regular. Use the real closed subspace of the Laurent-polynomial Banach completion of Appendix C retaining the stated reflection, on a small ball of embeddings. The right half-collar remains in \(r>0\) and the left in \(r<0\): by reflection and injectivity only the imaginary parameters map to the axis, and the sign at a positive point persists. The physical unit wall remains smooth real analytic at its poles since the regular symmetric signed curve there has an even analytic graph with transverse radius. Let \(K\) be the closed rotation of the filled positive half of the inner Jordan region.

The natural-boundary residual argument works in this closed subspace. The test perturbation \(i\varepsilon N^{-m}(r_0/w)^N\) for arbitrarily large even \(N\) has the required reflection and preserves the size and oscillation estimates of Appendix C. Its oscillations break any fixed Lipschitz bound on the \(m\)-th derivative on any prescribed subarc. For the residual profiles the inner parametrization has no analytic continuation across any inner arc; the positive-radius inner curve is nowhere smooth on an open subarc by harmonic regularity of \(\log(|f^{-1}|/r_0)\) as in Appendix C. Thus \(K\) cannot be the closure of a smooth original body.

Fix either axial incident. The actual field on its true exterior extends through the physical analytic wall into a real collar including both poles by three-dimensional elliptic boundary regularity. In each positive-radius ray sector \(w=t e^{i\theta}\), \(\cos\theta>0,\ r_0<t<1\), it extends throughout that physical sector by Appendix A. Indeed the characteristic rectangles for its fixed compact radial subsegment have \(\Re\alpha,\Re\beta>0\); angular widths can depend on that segment. In the starting product the actual smaller source meridian can meet the axis, but at source radius \(r'\to0\), on the original unit angular circle \(Q=(\alpha-iz')(\beta+iz')+O(r')\) uniformly on each compact continuation path. This limit stays away from zero because both characteristic coordinates have positive real part. The original circle works throughout for these sources, with its initially physical root continued locally and continuously along the path. For \(r'\) bounded below use the two-root contour transport of Appendix A, including surface source derivatives. The same reasoning applies to compact volume sources. Sector overlap agreement follows as in Appendix A. This constructs a single-valued continuation on the union of the physical outer exterior, its initial real analytic collar, and the positive-radius interior collar away from the polar axis. No assertion about a continuation through the deeper segments of the axis is needed.

No positive-radius inner-circle point can have a local real continuation extending this outer branch. If it did, rotate its neighborhood and add it to this open domain. The compact complement lies strictly inside \(D\), because the initial analytic collar covers the entire unit wall. The complement may include parts of the polar axis. As in Appendix A cut off the continued scattered field to zero near that compact complement, keeping the cutoff one on the tested radial orbit strip \(f(t e^{i\theta}),\,r_0\le t\le1\), its rotations and off a compact subset of \(D\). The resulting smooth volume source can meet the axis. Transport on the paired characteristic path still works by the small-\(r'\) estimate above; the signed candidate target points \(f(t e^{i\theta})\) avoid the source by the radial cutoff and \(f(t^{-1} e^{i\theta})\) by nesting of the doubled circles. Both stay strictly on the positive side on this compact path; negative signed sources cannot meet either. The nonzero holomorphic endpoint germ and the Weierstrass proof in Appendix A force extension of \(f\) across an inner arc, impossible. Hence every competing original \(C\) satisfies \(K\subset\bar C\): otherwise its connected true fluid reaches the open core at a positive-radius point and can be traversed from infinity there by a path avoiding the entire axis (a smooth codimension-two submanifold). First contact with the core is then positive-radius and the just-constructed physical continuation on the positive-radius exterior of \(K\) agrees along the initial path segments. A germ at the first contact would give the forbidden local extension because the exterior side is connected near the \(C^m\) positive-radius inner curve. The reasoning does not assume that the competitor has any symmetry.

It remains to exclude all zero arcs in the positive-radius interior and exterior meridian simultaneously in \(k\). The exterior Hessian/compact-test proof of Appendix D uses controls on any subarc away from the axis. A smooth normal control on the positive side can be doubled by reflection to the signed curve and approximated to arbitrarily high finite real order by symmetric Laurent-polynomial *vector* displacements. Thus the true rotational perturbations in our Banach space retain the exterior Hessian finite-rank tests and give the same residual exterior conclusion. We justify interior surjectivity under the same symmetry, which takes a little more care.

Fix finitely many positive-radius interior receiver points \(x_i=f(w_i)\). Replace the disk coordinate by \((w-ia)/(1+iaw)\) for a small real \(a\) if needed. This Möbius map commutes with signed reflection \(w\mapsto-\bar w\) and with \(w\mapsto1/\bar w\). At a pair of equal initial moduli on the right side, distinct parameters have distinct imaginary parts, and hence different first variations of the modulus under this real family. Thus separate all their depths, retaining positive radii and embedding on a slightly narrower collar with room around the receiver tests. We may work in this reparametrized variable inside the proof of surjectivity.

Deep meridian evaluations need analytic data only on a thin full neighborhood of \(S^1\) together with narrow radial sectors about the finitely many receiver angles. In the positive sectors, include the reflected log-radial depths on both sides, as required by the characteristic rectangle in Appendix A. Include the corresponding negative sectors by signed reflection. More precisely use symmetric compact bands in log polar coordinates of the form \(|\log |w||\le s(\arg w)\) with positive continuous piecewise smooth width. Take \(s\) very small near both imaginary-axis angles and outside the chosen sectors. Inside each test sector it may reach a little past the depth of the receiver there; if several receiver angles agree, keep the largest such depth. All arguments can use successively smaller nested such bands with room on each boundary. The complement in the sphere has exactly two connected components, containing zero and infinity. Holomorphic functions on a neighborhood of such a compact are uniformly approximable there by Laurent polynomials by Runge's theorem; on smaller compacts also with the required derivatives. Reflected conjugation and parameter symmetrizations preserve real speeds and real geometric wall motions. Transporting back by the small Möbius map preserves the same approximation property: the reparametrized bands surround the unit circle with two complementary components still containing the old zero and infinity. Choose the map sufficiently small relative to the original collar and finite receiver tests.

For analytic real-on-the-wall boundary values on such a neighborhood, exterior outgoing Poisson solutions continue to the interior receiver sectors. At the poles only the thin initial neighborhood is used: on the real unit circle evenness under angular wall reflection gives analytic even heights and data at the physical poles, so the ordinary real analytic wall regularity supplies a full initial collar for each solution. In characteristic rectangles away from the poles use the nonzero prescribed diagonal \(\Gamma\) version of Appendix B. From a Banach space of holomorphic data on a slightly larger shaped compact the evaluation is continuous: the closed graph proof of Appendix B applies to the exterior plus the open included receiver sectors and their initial connection to the wall. For real smooth axis-invariant boundary data \(g\), \(\Im P[g]\) has zero physical Dirichlet trace, and hence admits the same continuation and continuous interior evaluation regardless of the analytic width of \(g\), by exterior incoming Herglotz decomposition and homogeneous reflection. The base conormal \(q\) and its reflected conjugate are holomorphic on the shaped domains in the positive and negative sectors, computed by differentiating the continued mixed solution on its analytic zero diagonal. Near the actual poles the true three-dimensional analytic real-wall collar supplies a positive initial complex \(\theta\)-width for \(q\). Thus \(\Re(\lambda q)\) has finitely many zeros on any of the compact subdomains used below, once the domain edges are adjusted off zeros.

For clarity about symmetries, the *scalar* traces on the physical signed unit wall satisfy \(g(w)=g(-1/w)\), which is the equality of the two signed radius representatives extended holomorphically. For real-valued traces they also satisfy \(g(w)=\overline{g(1/\bar w)}\). The signed vector normal obeys the corresponding reflection in physical Cartesian profile coordinates. Any real scalar normal speed retaining these symmetries on the shaped domains times the unit normal is approximable there by allowed Laurent-polynomial vector displacements: apply Runge and average with the signed vector reflection, then project the resulting real displacement to the unit normal. On the real circle projection uses conjugation, continued on the symmetric test compacts by parameter inversion. This realizes the density step used in Appendix B.

Now repeat the deepest-receiver interpolation proof. Let the deepest receiver with nonzero covector weight be at \(w_x\), with depth \(L\). Use a shaped compact with full depth \(L\) only on small sectors containing that angle, all its signed images, and any other test angles where it is convenient and physically allowed, with positive-radius sectors staying away from the polar angles. If several angles are used, all can stay short of the axis. Choose the edges to include a slight margin beyond the receivers and avoid zeros of \(q_0=\Re(\lambda q)\), adding no new zeros in the margin of depth \(L\) around the deepest sector after shrinking it. One may equally take depth \(L\) in fixed smaller neighborhoods around all test angles and the angularly reflected ones, shrinking the core band near the axis. Hermite interpolation at the finitely many complex zeros retains both scalar involutions by averaging a Laurent polynomial over their finite group. The meridian ring kernel \(g_y\) is invariant under changing the signed real target radius to its negative (shift the source azimuth by \(\pi\)); the holomorphic continuation inherits \(w\mapsto-1/w\) by uniqueness. Therefore any exceptional interpolation jets at negative-angle partners of \(w_x,1/\bar w_x\) become fixed linear combinations of jets at the original two parameters. In all remaining regions compact separation from the source characteristics gives analytic dependence on \(y\) as \(y\to x\), including the thin full initial band near the polar angles, where one may directly use the original angular integral with wall targets very close to the real external wall. In the positive sectors use the discriminant separation and the two-root transport; in the negative sectors use their scalar symmetries. Hence the resulting singular-jet identity is exactly the one at the two original complex wall targets of Appendix B. Its logarithm comparison is local to positive radii \(\Re a>0,\Re(a+b)>0\) and contradicts that identity. This proves the same full four real derivatives for any two distinct interior receivers. No continued square root of \(r\) on the entire complex polar neighborhood is invoked.

The parameter compact tests from Appendix C now work on the positive-radius meridian. Require distance at least \(1/j\) from the axis, inner curve and true wall for the interior receiver tests, with slightly enlarged base compacts for density. Uniform smooth dependence near a compact set only uses finitely many positive sectors and the initial three-dimensional physical analytic collar. At the physical poles uniform collar analyticity in finite-dimensional analytic shape families (or convergent Banach profiles with a uniform initial analytic strip) follows in Cartesian analytic graphs \(z=g(r^2)\), using the even regular signed profile and analytic inverse function theorem, then analytic elliptic boundary regularity. Alternatively, for uniform conormal pullback near poles use two small ambient analytic reparametrizations in local surface coordinates extended by analytic nearest-point projection on the fixed signed-symmetric reference surface. The fixed-domain complex pullback argument only needs a small initial width, independent of the deep sector lengths. Intersect over compacts, line pairs and signs and with the rough inner-circle condition. This excludes every regular meridian common zero arc of either axial field for any \(k>0\) off the axis and off the unit wall in the complement of \(K\).

A matching smooth \(C\) contains \(K\) in its closure. Its true exterior minus the axis is connected and the continued field agrees there in all of that exterior by uniqueness from infinity. The portion of any wall patch disjoint from \(K\cup\partial D\) off the axis would therefore be contained in the rotations of a locally discrete zero set, impossible for a surface patch. Wall points on the axis follow by closure, since an open surface patch cannot lie in the axis. Thus \(\partial C\subset K\cup\partial D\), these sets have positive separation, and connectedness plus the roughness of the core exclude a wall wholly in \(K\), exactly as in Appendix C. Consequently \(C=D\). Nonaxial incidences are covered by the independently verified general rotational-reference comparison. This completes the one-reference all-frequency result for rotational spherical-type shapes, subject to the appendix claims used above.


### Appendix A. The exact, generally nonconvex real singular core of one axial plane on analytic toroidal walls



Use the original coefficient-one axial plane at an arbitrary prescribed \(k>0\) and its full complex FF4 on an original material of revolution \(D\). Suppose the positive-radius meridian of its wall is \(f(|w|=1)\). The holomorphic map \(f\) is embedded with nonzero derivative on a collar \(r_0<|w|<r_0^{-1}+\eta\), extends as a regular \(C^2\) embedding on the inner edge, and the closed collar from \(r_0\) to \(r_0^{-1}\) lies in the positive-radius half-plane. All its circles are oriented counterclockwise about the filled section, with the circles of radius \(t<1\) inside the unit wall. No open arc of \(|w|=r_0\) admits holomorphic continuation of \(f\). Let \(K\) be the closed solid obtained by rotating the filled inner Jordan region \(f(|w|=r_0)\), meaning the curve together with its bounded inside. Use \(u=r+iz\) in the meridian.

The set reachable from infinity by real analytic continuation through real Helmholtz germs of the **measured total field**, including through zeros, is exactly \(\mathbb R^3\setminus K\). The continuation there is single-valued. At every individual point of \(\partial K\) even local analytic extension of the genuine nearby exterior branch fails. In particular this generally nonconvex \(K\) is determined by one experiment. The answer is the same for every positive frequency and either axial incidence, measured separately. Every original smooth competitor with the same datum contains \(K\) in its closed material, including competitors intersecting the wall of \(D\). More generally the filled hull of every compact equivalent source contains \(K\); the filled hull is the complement of the unbounded component of its complement. Smooth equivalent volume sources exist in every neighborhood of \(K\), and the minimal convex scattering support in the sense of arbitrarily small carrier neighborhoods is exactly \(\operatorname{conv} K\).

These hypotheses can be achieved in every smooth neighborhood of a positive-radius smooth meridian torus. Take an analytic regular, counterclockwise parametrization approximating that meridian by Fourier truncation. Its holomorphic extension is univalent on a two-sided collar. Choose \(r_0\) sufficiently close to one and add \(i\varepsilon\sum_{j\ge1}2^{-3j}(r_0/w)^{2^j}\). The sum converges through the required first two derivatives up to the inner circle, and on the unit circle an arbitrarily small \(\varepsilon>0\) controls any prescribed finite number of derivatives. Embedding, sides and positive radius persist. The third Euler derivative diverges radially at every dyadic root angle on the inner circle since the tail terms have a common phase and their moduli sum to infinity at the limit. The original wall at \(|w|=1\) remains analytic.

#### Argument

Write \(\alpha=r+iz,\ \beta=r-iz\) as independent complex variables, \(f^\#(u)=\overline{f(\bar u)}\). For the actual axisymmetric total put \(\psi=\sqrt r\,U_D\) off the axis. Direct differentiation gives
\[
 \psi_{\alpha\beta}=-\tfrac14(k^2+(\alpha+\beta)^{-2})\psi .
\]
The physical solution extends into a real collar of the analytic wall by analytic elliptic Dirichlet boundary regularity, analytic Cauchy continuation and compactness. It is single-valued there by Cauchy uniqueness. Choose \(t_0<1\) close enough to one that the artificial torus \(f(|w|=t_0)\) lies in this collar. The actual continued scattered field outside this smaller torus is represented by its ordinary outgoing Green single and double layers there, with its rotation-invariant smooth Cauchy densities. Roots initially have the positive physical determination.

We recall precisely the continuation of an angular period that will be used twice. For a compact rotation-invariant source set with positive source radii \(r'\) and heights \(z'\), the squared target-source distance with source azimuth \(\zeta=e^{i\phi}\) is
\[
 Q=r^2+(z-z')^2+r'^2-rr'(\zeta+\zeta^{-1}).
\]
When \(r\ne0\), its two roots in \(\mathbb C^*\) are distinct if \(\alpha\) and \(\bar\beta\) avoid both signed sets \(\{\pm r'+iz'\}\). Along any compact path satisfying these conditions the physical unit circle and the square root on it can be transported together. For a fixed real source parameter subdivide the path into pieces with small displacements of the two roots in mutually disjoint disks away from zero and infinity. Isotopies supported in these disks transport the contour; lifting its homotopy preserves the closed initial loop on the square-root cover. On a sufficiently small neighborhood of that source parameter the same contour homotopy works by uniform separation from the roots. A finite cover of the source parameter set and a partition of unity suffice for integration. At each target along the path a contour may be fixed locally and the root and integrand varied holomorphically on a target bidisk. Green source derivatives for the double layer are accommodated by differentiating the free kernel prior to period integration, giving the same branch locus. The local holomorphic periods agree under adjacent contour deformations by Cauchy's theorem on the cover. This proves continuation along each indicated path; on simply connected product rectangles it is single-valued by monodromy. We use no analyticity of real source densities in meridian variables.

Fix \(\theta\) and \(0<L<-\log r_0\). Set
\[
 \alpha=f(e^{i\theta+x}),\qquad \beta=f^\#(e^{-i\theta+y}).
\]
Take complex rectangles about \([-L,L]\) in the \(x,y\) planes, slightly enlarged at the ends and symmetric under negation and conjugation. Their transverse widths can be small. The paired \(\alpha,\bar\beta\) have positive real part throughout these rectangles by compactness, so \(r=(\alpha+\beta)/2\) has positive real part. The equation becomes \(P_{xy}=W(x,y)P\) for the pulled back \(\psi\), where \(W\) is the preceding coefficient times \(\alpha_x\beta_y\), holomorphic on the entire product. On the initial subrectangles \(\Re x,\Re y>-\delta\), with \(e^{-\delta}>t_0\), the source coordinates are avoided on both signed copies: the two image points lie on circles of the embedded collar strictly outside the artificial source circle. The angular-period result and the analytic incident plane give the actual physical holomorphic germ throughout that initial product. Its zero wall is \(P(x,-x)=0\) near zero, first for imaginary \(x\) by the real trace and then by holomorphic identity.

For completeness we solve the reflection problem to *the whole prescribed depth* \(L\). Write \(a(x)=P(x,0)\), \(b(y)=P(0,y)\), initially known across zero and up to the positive endpoints. For \(u\) in the positive half of the rectangle recover \(b(-u)\) from \(a\) by the square integral equation
\[
 T(r,s)=a(ru)-a(su)
       -u^2\int_s^r\int_0^s W(vu,-tu)\,T(v,t)\,dt\,dv,\qquad 0\le r,s\le1.
\]
For small \(u\) this is integration of the mixed derivative for \(P(ru,-su)\), using its known diagonal zero. The iterated operator has norm at most \(M^j/j!\) on every compact parameter set, since the inner time variables are ordered and the signed outer integrations have length at most one. Its Neumann series defines \(T\) holomorphically in \(u\). Set \(b(-u)=T(0,1)\) and analogously recover \(a(-u)\) by interchanging \(x,y\) and transposing \(W\). Agreement on initial connected overlaps follows by the identity theorem from zero. Both characteristic data now extend across their rectangles. The ordinary rectangular Goursat integral equation with data \(a(x)+b(y)\) and operator \(\int_0^x\int_0^y WP\) converges by the bound \((M'|xy|)^j/(j!)^2\). It recovers \(P\) on the full product and agrees with the physical initial product. In particular \(x=y=\log t\), for \(e^{-L}<t<1\), yields the real physical continuation into the annulus. Local sectors in \(\theta\) agree: small changes of angle correspond to opposite imaginary shifts in the two rectangle variables, and the overlapping radial strips connect to the initial near-wall strip, where both branches coincide. Finite covers, periodicity of the initial data, and exhaustion by \(L<-\log r_0\) glue these true local solutions to a single Helmholtz field on the whole complement of \(K\). Off the original annulus it is the original physical exterior solution. The axis is already in that exterior for a meridian torus.

Suppose this continuation extended across a point of \(\partial K\), at angle parameter \(\theta\) on its meridian. Rotate the extension to obtain it in a tube about that real azimuthal orbit. Locally the patches agree by continuation from their exterior collar; one can take a single meridian disk and lift using axial invariance, which holds there by analytic uniqueness. Write \(s\) for the continued scattered branch. Multiply it by a smooth rotational cutoff which is one outside \(D\) and on a neighborhood of the entire radial arc \(f(t e^{i\theta})\), \(r_0\le t\le1\), and its rotations, and is zero on a neighborhood of the remaining singular region. More explicitly the compact complement of the extended open domain lies in \(K\) and is disjoint from the compact radial orbit strip including its endpoint. Choose the support of \(1-\chi\) in \(D\), with \(\chi=0\) near that compact complement and \(\chi=1\) near the radial strip and off a compact positive-radius neighborhood of \(K\) in \(D\). A smooth cutoff with these separated closed sets is obtained by partitions of unity and rotational averaging. Then \(\chi s\), extended by zero through the excluded set, is outgoing and has a smooth compact volume source supported in \(D\), avoiding this actual arc, with positive source radii. It represents the same far field; in a neighborhood of the whole original wall it is the same physical scattered field. The uniform real Green convolution with this source is exact by outgoing uniqueness.

Use the paired path
\[
 \alpha=f(t e^{i\theta}),\qquad
 \beta=f^\#(1/(t e^{i\theta})),\qquad 1\ge t\ge r_0 .
\]
The first physical meridian point misses the compact source by the cutoff, and \(\bar\beta=f(t^{-1}e^{i\theta})\) is outside \(D\) or on its boundary. Both have positive radius and avoid the signed source mirrors; the complex \(r\) has positive real part. The angular period of the *actual* volume source transports the scattered germ along this entire path, including its last point. Adding the plane gives a holomorphic germ \(\Psi(\alpha,\beta)\) on a bidisk about the last target; it is a nonzero germ because near the starting real wall the physical total is not identically zero, and a chain of analytic continuations preserves this fact.

Write \(w_*=r_0e^{i\theta}\), \(h(w)=f^\#(1/w)\). On the initial unit-circle arc the physical zero trace gives \(\Psi(f(w),h(w))=0\), first in the starting germ and then in an open \(w\)-neighborhood by holomorphic identity. Continue this identity along the paired path for \(t>r_0\). The last bidisk, continuity of \(f\) up to the circle and regularity of \(h\) put an entire connected one-sided cap about \(w_*\) in this terminal bidisk. On an open subset of the cap the identity already holds by the path transport, hence it holds throughout. The germ \(G(w,v)=\Psi(v,h(w))\) at \((w_*,f(w_*))\) is nonzero since \(h'(w_*)\ne0\) on the reciprocal circle. Divide out any common power of \(w-w_*\) in the germ to make the fiber at \(w_*\) not identically zero. Continuity still gives a zero at \(v=f(w_*)\). Weierstrass preparation gives a monic polynomial in \(v\) with holomorphic coefficients in \(w\) vanishing on the one-sided graph. Over meromorphic coefficient germs take its square-free part. Poles and discriminant zeros form a discrete exceptional set; away from it the roots are the same and simple. At a nearby nonexceptional point on the inner circle the continuous value of \(f\) selects a root. The implicit function theorem extends \(f\) across an open subarc there, contradicting the natural boundary. Thus no selected orbit admits extension.

Any path of real Helmholtz germs starting in the far zone and entering \(K\) must hit its boundary first. Before this contact the branch agrees with the single-valued continuation constructed on the complement, by uniqueness along each initial path segment. A germ at first contact would agree on the whole local exterior side after shrinking the ball, since that side is connected for a \(C^2\) boundary and the germs agree on a nonempty open subset. This is the forbidden extension. Consequently the reachable set, specified completely by the far-field germ and the given plane, is precisely the claimed complement. Every genuine competitor and every compact equivalent source permits true real continuation throughout its own unbounded fluid; for the obstacle this is the entire own exterior by hypothesis. The containment conclusions follow immediately. Conversely, cutting off the continued scattered field near \(K\) inside any prescribed neighborhood gives a smooth compact volume source there. Every enclosing closed convex carrier with sources in all its neighborhoods contains \(K\) by applying the preceding containment to arbitrarily small convex neighborhoods, whose complements are connected. The sources constructed above suffice for every neighborhood of its convex hull. This proves the asserted minimal convex carrier and the theorem.


### Appendix B. Interior real evaluation at several meridian receivers by rotational shape controls



Consider a regular analytic toroidal profile \(f\) as in exact-real-continuation-core-for-analytic-rotational-meridians.md, embedded on a positive-radius two-sided annulus including \(e^{-s}<|w|<e^s\), \(s>0\). The natural-boundary hypothesis is not needed in this lemma. Let the exterior total \(U=e^{\pm ikz}+\mathrm{outgoing}\), \(k>0\), vanish on its wall \(f(S^1)\). Use its real analytic continuation into the collar. For any finite list of distinct positive-radius interior meridian receivers \(x_i=f(w_i)\), \(e^{-s}<|w_i|<1\), the derivative of the complex values of this continued physical total at the **fixed spatial receivers** under real analytic profile movements is surjective as a real map to \(\mathbb C^m\). Laurent-polynomial perturbations of the complex-valued parametrization \(f\) on \(S^1\) suffice. The parameter is a real shape movement; a complex value of a vector displacement just records its two real Cartesian coordinates.

#### Argument

We first collect the continuation and continuity facts used to evaluate interior derivatives. Write \(P[g]\) for the outgoing solution with boundary value \(g(\theta)\) on the wall. For \(0<L<s\), analytic data in a strip wider than \(|\log |w||\le L\) give continuation to the exterior augmented by \(f(e^{-L}<|w|\le1)\). In the integral construction for the axial total in exact-real-continuation-core-for-analytic-rotational-meridians.md replace the zero diagonal in the reflected Goursat square by its prescribed holomorphic boundary value \(\Gamma(x)=\sqrt{(\alpha(x)+\beta(-x))/2}\,g(e^{i\theta+x})\). Thus the square equation has the additional summand \(\Gamma(s_1 u)\), where \(s_1\) is its second integration parameter. Interchange the variables for the other characteristic trace, using \(\Gamma(-s_1u)\). The last rectangular integration uses subtraction of the common corner value. The local starting product comes from the actual solution through an analytic real wall collar by analytic Dirichlet boundary regularity, followed by its Green representation on a slightly smaller torus and angular contour transport. The same construction shows that its physical conormal continued along the complex wall parameter is holomorphic on every smaller strip when the original Dirichlet data are zero. All coefficients and the square roots are regular on the thin rectangles along real log-radial segments because the paired radii have positive real parts. Local sectors agree by continuation from the exterior on overlaps.

These linear continuations into the open augmented exterior are continuous from the Banach space of boundary functions holomorphic and continuous on a slightly wider closed strip, with its uniform norm, to the local smooth topology. Indeed their graph is closed: a convergent sequence of data and convergent local solutions has the usual outgoing Poisson limit in the true exterior by forward continuity (Cauchy estimates on the wall control each finite norm). The two candidate limits therefore agree throughout the connected augmented exterior. Apply the closed graph theorem using the Fréchet space of smooth functions on this open region. A second continuous linear operator, for real smooth boundary data \(g\), is the continuation of \(\Im P[g]\) to this whole collar. It has zero physical Dirichlet trace. Its exterior incoming part can be supplied by an entire Herglotz wave with smooth far density determined by \(P[g]\): for smooth \(g\), the usual difference of an outgoing solution and its conjugate has smooth incoming amplitude, canceled by the incoming part of an entire Herglotz integral, leaving an outgoing solution by the spherical expansion. Both the incident Herglotz part and the outgoing part have the required layer-plus-entire representation on the smaller torus after analytic homogeneous Dirichlet continuation. Thus the zero-diagonal proof applies for each \(g\). The same closed graph reasoning gives continuity from real \(C^\infty(S^1)\); this map can be complexified linearly for testing analytic parameter dependence.

For a real wall displacement of normal speed \(h\), the Eulerian derivative at a fixed receiver is \(-P[hq]\), with \(q=\partial_\nu U\). In the exterior this is differentiation of the actual zero trace. For analytic finite-dimensional shape families the identity continues to the interior receiver by uniqueness. We spell out dependence needed here. On a small neighborhood of the base the real Dirichlet problem pulled back to a fixed exterior is smoothly invertible, and its coefficients are analytic in a wall collar under analytic profile perturbations. Uniform analytic estimates there for the homogeneous boundary problem, on reducing the initial collar width, give uniform analyticity of the real physical fields through that collar, also for each fixed finite number of parameter derivatives (equivalently use analytic pullback in the tangential variable, obtain the analytic conormal by boundary regularity and solve the analytic Cauchy problem). For analytic profiles in finitely many analytic parameters the coefficients and solutions depend holomorphically on small complex parameter variations of the fixed-domain problem by bounded operator inversion. Tangential reparametrization in a small complex strip followed by this same inversion on the fixed real hull gives joint analytic conormal traces for real spatial parameter and shape parameters. The analytic boundary Cauchy problem then supplies the initial collar uniformly. At any interior test point strictly inside the two-sided collar the angular period transport using that initial collar and the remaining convergent Volterra integrals are locally uniform in the parameters; admissible small contours in the source azimuth can be fixed locally. The resulting locally analytic dependence survives inversion of the regular physical coordinate chart at the fixed receiver. This justifies differentiation of the interior values. The preceding linear continuity also shows: if a covector annihilates the derivatives for all Laurent-polynomial movements, it annihilates \(h\mapsto (P[hq](x_i))\) for any real-on-the-circle \(h\) holomorphic on a closed strip strictly wider than all the receivers' depths. Approximate the planar vector \(n(w)h(w)\), \(n\) the analytic unit normal, by Laurent-polynomial complex vector displacements on a slightly narrower strip, still wider than all the depths. Projection of the real displacement to the real unit normal uses the reflected holomorphic conjugate off the real circle and preserves convergence there.

To distinguish radial depths we may precompose the profile with the inverse of a small holomorphic automorphism of the unit disk. Such automorphisms commute with reflection \(w\mapsto1/\bar w\). The receivers can all be made to have distinct moduli: in \(\zeta=(w-a)/(1-\bar a w)\), any pair of distinct equal-modulus nonzero \(w\)'s has different first derivatives of \(\log|\zeta|\) in a suitable real direction of \(a\), because \((1-|w|^2)/w\) is different. Exclude finitely many conditions. The prescribed receiver depths and all compact comparison strips remain strictly inside the old collar under a sufficiently small change, possibly narrowing the old collar first. Analytic normal speeds in the new parameter needed below can be approximated by old Laurent polynomials on a neighborhood of the **new** closed subannulus: explicitly approximate in the new variable first, then approximate each rational composition of a fixed new Laurent polynomial and the disk automorphism by its old Laurent series on the old collar, choosing the small Möbius poles/zeros outside that old closed annulus. For normal vector displacements use the same two-stage approximation applied to the new normal times the speed. No density assumption outside the receiver collar is needed.

Suppose \(\Re\sum_i\lambda_i P[hq](x_i)=0\) for all those real controls. Discard zero weights and choose the receiver \(x\) of greatest depth \(L=-\log|w_x|\), coefficient \(\lambda\ne0\); other depths are strictly smaller. In signed meridian coordinates write \(a=f(w_x)\), with \(\Re a>0\), and \(b=f^\#(1/w_x)\). Thus \(b\ne\bar a\). Set \(q_0=\Re(\lambda q)\), \(q_1=\Im(\lambda q)\) on the real wall, extending by reflected conjugation to the complex strip. The real analytic \(q_0\) is not identically zero: the corresponding true real quadrature of \(U\) would have zero Cauchy data and hence vanish in the exterior, impossible for a nonzero real quadrature of the single plane plus a decaying wave. Choose a closed strip of depth \(L+\epsilon<s\) with no zeros of \(q_0\) strictly between depths \(L\) and \(L+\epsilon\) on either side. Zeros of \(q_0\) there form a finite conjugate-paired list with multiplicities. Here conjugation on wall parameters means \(w\mapsto1/\bar w\).

Let \(y\) move on the real meridian near \(x\) on the strictly deeper side. Let \(G(z,y)\) be the uniform probability azimuthal ring mean of \(\cos(k|z-Y|)/(4\pi |z-Y|)\), where \(Y\) runs over the orbit of \(y\). Its real wall trace \(g_y\) is holomorphic on some closed strip of depth strictly greater than \(L\) (depending on \(y\)): its first possible positive-radius source collisions occur when \(f(w)=y\) or \(f(1/\bar w)=y\). Within the embedded strip this occurs only at the deeper parameter of \(y\) and its reciprocal; the negative meridian and zero complex radius are avoided on the angular wall graph because \(\Re f(w)>0\) and \(\Re f(1/\bar w)>0\). Transport of the physical periods about the wall and their periodicity follow from continuation along the radial parameter and homotopy to the physical unit circle. Choose a real-linear Hermite interpolation \(H\) by Laurent polynomials matching the prescribed jets at every zero of \(q_0\) through multiplicity minus one. Ordinary finite Hermite interpolation followed by symmetrizing with the reflected conjugate works for reflected-real data. Use angular log derivatives or equivalent local derivatives consistently. Then
\[
 h_y=(g_y-Hg_y)/q_0
\]
is an available real control in the above density sense, since the divided zeros are removable on a strip wider than \(L\).

We give precisely the resulting identity as a function of the real source parameter \(y\) approaching \(x\). All coefficients multiplying the finite interpolation jets are constants independent of \(y\). At the deepest receiver the real evaluation is
\[
 \Re P[g_y](x)-\Re P[Hg_y](x)-\Im P[q_1h_y](x).
\]
The middle term is a linear combination of the finitely many jets since the polynomial basis has continued Poisson solutions. In the last term the operator is continuous on the **real smooth wall** data, with no complex width needed. For the other receivers the corresponding operators are continuous on a shallower strip. Choose such a closed strip strictly deeper than the other receivers (or a small strip if there are none), with depth \(<L\) and no zeros on its limiting circles. Interpolate first at just its zeros, and then correct by fixed Laurent polynomial basis functions vanishing to the prescribed multiplicities at all those shallower zeros. Thus on the shallower strip \(h_y\) is an analytic function of two real parameters \(y\) with values in the holomorphic trace space, plus a fixed finite combination of the deeper jet evaluations times fixed holomorphic functions. Indeed the trace \(g_y\) on that smaller strip is jointly holomorphic for \(y\) in a complex neighborhood of \(x\) by compact contour separation. Division after Hermite interpolation at the shallower zeros is continuous on smaller closed strips by removable singularities and Cauchy estimates. All interpolation jets for nodes other than \(w_x,1/\bar w_x\) also continue analytically in \(y\) through the real point \(x\). For nodes of depth \(L\) at other angles transport to them on radial segments at their own angles, staying separated from \(x\) and its signed orbit, and for shallower nodes use the previous argument. This proves the asserted analytic dependence of all the remaining contributions except jets at that single pair.

For the first term, write \(G^+\) for the outgoing ring potential and \(J=\Im G^+\) for the regular entire angular mean of \(\sin(k|z-Y|)/(4\pi|z-Y|)\). Since \(y\) is inside \(D\), \(P[g_y]=G^+(\cdot,y)-iP[J(\cdot,y)|_{\partial D}]\) in the actual exterior. The equality continues to \(x\) without passing the physical source, as \(y\) is deeper. The regular sine trace is holomorphic on every closed substrip in question, locally uniformly in complex \(y\). Consequently \(\Re P[g_y](x)=G(x,y)\) plus a real analytic remainder in \(y\) near \(x\). The supposed annihilator therefore requires an identity there, initially on the open deeper real side, expressing \(G(x,y)\) as an analytic germ at \(x\) plus a finite linear combination of complex tangential jets of the same ring kernel at the two wall points in complexified meridian coordinates
\[
                     (a,b),\qquad(\bar b,\bar a).
\]

We show this identity is impossible. Use independent source coordinates \((\gamma,\delta)=(r_y+iz_y,r_y-iz_y)\). For local singularity calculations conjugate the kernel by \(\sqrt{r_y r_{\rm target}}\); nonsingular target factors modify a finite jet combination triangularly and the common source factor preserves the analytic remainder. The conjugated kernel solves in source variables
\[
  \partial_\gamma\partial_\delta H = V(\gamma,\delta)H,\qquad
  V=-\tfrac14(k^2+(\gamma+\delta)^{-2})
\]
off its characteristics. At a real meridian source collision it has a nonzero logarithmic part
\[
   c\,R_{\alpha,\beta}(\gamma,\delta)
       \log((\gamma-\alpha)(\delta-\beta)),
\]
modulo a holomorphic germ; the constant \(c\ne0\) is independent of the target after the conjugation. Here \(R\) solves \(R_{\gamma\delta}=V R\), with \(R(\alpha,\delta)=R(\gamma,\beta)=1\). To see the logarithmic form directly, in the cosine ring integral put \(A=(\gamma-\alpha)(\delta-\beta)\), \(B=4r_y r_{\rm target}\). The squared distance is \(A+B\sin^2(\phi/2)\). Away from \(\phi=0\) the integral is analytic near \(A=0,B>0\). In the near part put \(t=\sqrt B\sin(\phi/2)\); expand the analytic cosine numerator and angular Jacobian in \(t^2,A\), and integrate \(t^{2j}/\sqrt{A+t^2}\) up to a small positive endpoint. The primitive for \(j=0\) has a nonzero logarithm, and the reduction by integration by parts for higher \(j\) gives a holomorphic function plus a holomorphic coefficient times \(\log A\). Convergence of both parts on a smaller neighborhood follows by geometric bounds of the convergent Taylor expansion on a larger integration interval; equivalently expand the analytic weight on a disk of radius greater than the small endpoint and use the recursion \(I_j=t^{2j-1}\sqrt{A+t^2}/(2j)-(2j-1)A I_{j-1}/(2j)\) at that endpoint. At \(A=0\) its log coefficient is a constant times \(1/\sqrt B\), made constant by the conjugation. Equating log terms in the equation now gives the stated Goursat problem and hence uniqueness by its convergent rectangular integral equation.

The same single \(\gamma\)-characteristic logarithm at the target \((a,b)\), for \(\delta\) near \(\bar a\) but \(\delta\ne\bar a,b\), has this coefficient continued with its second target argument \(b\). This can be seen in the same angular integral: near \(\gamma=a\), \(A\) tends to zero, and \(B=4r_y r_{\rm target}\) stays nonzero; the singular part is the local colliding-root period times a sheet-dependent nonzero constant, or is absent on a branch without that period. Local regular periods contribute analytic terms. For the physical branch one may follow the real radial parameter of the target wall pair from the real wall and approach \(y\) from the deeper side. At \(A=0\) the second singularity \(A+B=0\) is separated, and analytic transport along the positive-radius collar gives the same local logarithmic coefficient up to the constant from the contour. More explicitly the local coefficient after conjugation is an analytic function of \(A,B\), with constant value whenever \(A=0\), determined near the diagonal by the logarithm just computed; transport it at \(A=0\), keeping the nonzero \(B\) on a fixed branch. For a nonvanishing-period branch the coefficient has the same Goursat normalization up to a factor constant on a small target neighborhood. The other complex wall target is analytic in \(\gamma\) at \(a\) when \(\delta\ne\bar a\). One can compare these germs on punctured product neighborhoods: the real identity on the deeper side complexifies on a bidisk avoiding the two characteristic hypersurfaces and continues to a slit neighborhood of \(\gamma=a\) at fixed nearby \(\delta\ne\bar a\). The analytic remainder has trivial monodromy and no poles. Different log determinations differ by holomorphic terms.

If the first complex wall kernel has no log on this branch it cannot supply the physical log. Otherwise each positive-order tangential jet \(m\) of that kernel has a pole of exact leading order \(m\) in \(\gamma-a\) with nonzero coefficient, since \(d f/d\theta\ne0\) there and the log coefficient is a nonzero constant at \(\gamma=a\). Only the highest such jet can contribute that pole, whereas the real target has only a log. Descending eliminates all positive-order jets of this first wall kernel, independent of what happens at the second characteristic. Comparing the remaining log coefficients normalized by their value at \(\gamma=a\) would require
\(R_{a,\bar a}(\gamma,\delta)=R_{a,b}(\gamma,\delta)\).
The first \(\gamma\)-derivatives at \(\gamma=a\) differ by
\[
 \int_{\bar a}^{b}V(a,s)\,ds
     =-\tfrac14(b-\bar a)
        \left(k^2+\frac1{(a+\bar a)(a+b)}\right)\ne0 .
\]
This integral follows from the Goursat data, or by the same local transport at \(A=0\); it has a single-valued rational primitive apart from its elementary linear term. Nonvanishing uses \(a+\bar a>0,\ \Re(a+b)>0,\ b\ne\bar a\). This contradiction removes every putative covector, proving real surjectivity. The argument uses the second term of logarithmic propagation even when the true real conormal vanishes at both relevant complexified boundary parameters.


### Appendix C. Real analytic toroidal obstacles identified among all smooth obstacles for every frequency and every single plane at once



Let \(D_*\) be any smooth bounded three-dimensional solid of revolution with connected material and complete connected smooth one-sided embedded boundary, whose meridian is a regular simple closed curve lying at positive distance from the axis and bounding its solid section. In every prescribed smooth neighborhood of this solid there are real analytic toroidal profiles with the following property: for every \(k>0\) and every unit direction \(d\), the full complex far field at just that one experiment for the plane \(e^{ikd\cdot x}\) uniquely identifies the single fixed solid among all original smooth CB obstacles. The competing material, boundary and own exterior are connected and can have any allowed topology. The chosen analytic profile is independent of both frequency and direction. More precisely a residual set in a complete fixed-width analytic parametrization chart constructed below has this property. This is a reference-shape theorem. General smooth-reference uniqueness is open.

#### Argument

Choose a regular real analytic counterclockwise approximating profile \(f_*(e^{i\theta})\) by truncating the Fourier series in an arclength parametrization of the given smooth meridian. The complex number \(f=r+iz\) records the two real meridian coordinates. Real and imaginary parts on the circle are the actual real coordinates; Laurent coefficients are freely complex. Choose \(r_0<1<R\), \(R>1/r_0\), close enough to one that \(f_*\) is holomorphic and univalent through the closed annulus \(r_0\le |w|\le R\), with positive real part and nonzero derivative. Let \(X\) be the completion of complex Laurent polynomials in the \(C^m\) norm on that closed annulus, for a fixed integer \(m\ge3\), viewed as a real Banach space. Take the analytic approximant to be a trigonometric polynomial so it belongs to this space. In a sufficiently small open ball \(\mathcal B\) about it all profiles are regular \(C^m\) embeddings of the annulus, holomorphic in its interior, with the same orientation and positive real part. Indeed small \(C^1\) perturbations preserve regular injective maps on the compact collar, by local inverse estimates and compact separation away from the diagonal. Every unit-circle profile is real analytic and defines a legitimate rotational torus \(D_f\) of the original isotopy type. For the given smooth neighborhood one may choose the approximation first and then reduce the Banach ball: all derivatives on the unit circle are bounded by the uniform annular norm times Cauchy constants of the fixed interior circle.

For a residual set of \(\mathcal B\), the parametrization of the inner circle \(w=r_0e^{i\theta}\) has no open arc where its \(m\)-th angular derivative is Lipschitz. To see this, for each closed rational subarc of positive length and each integer bound exclude the closed condition that this Lipschitz seminorm is at most the bound. Starting arbitrarily close to any test profile, approximate by a Laurent polynomial. To it add \(\varepsilon N^{-m}(r_0/w)^N\), with \(\varepsilon>0\) as small as needed and \(N\) arbitrarily large. Its \(C^m\) norm on the closed annulus is at most \(C_m\varepsilon\); the \(m\)-th angular derivative on the inner circle has oscillations of magnitude \(2\varepsilon\) on intervals of length \(\pi/N\), which violate the test after accounting for the bounded Lipschitz constant of the polynomial. Hence these closed sets have empty interior. In particular \(f\) has a natural boundary along the inner circle. Its image curve cannot itself be smooth on any open arc there: on the physical image of the annulus the harmonic function \(u(z)=\log(|f^{-1}(z)|/r_0)\) is positive with constant zero value on its inner boundary. On any smooth open subarc local smooth harmonic Dirichlet regularity makes \(u\) smooth up to it, with nonzero normal derivative by Hopf; the local harmonic conjugate is smooth up to it by the Cauchy–Riemann equations. Therefore the holomorphic coordinate \(f^{-1}\), locally \(r_0\exp(u+i\tilde u)\) up to a constant phase, would have a smooth regular inverse up to that arc, a contradiction. The closed inner solid \(K_f\) obtained by filling and rotating this Jordan curve thus fails to be the closure of a smooth original obstacle. Appendix A proves for each such \(f\), for every axial experiment, that the physical total continues on the whole complement of \(K_f\), with actual singularities at every point of its boundary. Every matching smooth realizer \(C\) contains \(K_f\) in its **closed** material.

We next establish for a residual set of the *same* ball that under both axial waves the continued meridian total has no common zero arc in the open collar \(f(r_0<|w|<1)\), simultaneously for all \(k>0\). Natural boundary is not required in establishing these open dense tests. Take two distinct parallel lines, horizontal or vertical with distinct rational transverse coordinates in the positive-radius half-plane. The receiver points have coordinates \(x_i=b_i+t_i e\) in this physical meridian. For a given integer \(j\) restrict \(k\in[1/j,j]\), \(|t_i|\le j\) and each receiver to points of the *open* physical interior collar at distance at least \(1/j\) from its two boundary curves. For the chosen sign of the incident plane require that \(F=(U^{\rm cont}(x_1),U^{\rm cont}(x_2))\) be nonzero throughout this compact configuration set. Here all values are at fixed real spatial receivers, and the configuration parameters \((k,t_1,t_2)\) have dimension three.

These tests are open. To be explicit about continuity of the evaluations, near any compact interior test the inverse meridian parameters stay in a smaller closed subannulus, and the local reflected products from Appendix A can be taken with room on all edges. On the unit profile the real exterior Dirichlet problem has continuous dependence, also for complex parametrized profiles sufficiently close to the real base by a fixed-domain collar pullback and bounded inverse perturbation. To obtain a common initial analytic conormal strip one can shift the real tangential parametrization \(\theta\mapsto\theta+\sigma\) by real small \(\sigma\). The pulled-back conormal is exactly the physical conormal composed with that shift. The shifted Cartesian profile vector and all coefficients extend holomorphically for small complex \(\sigma\), uniformly for converging profiles by the fixed original Banach width about the unit circle. Invertibility on the fixed real hull gives the same extension for the conormal and its finite boundary norms. The analytic noncharacteristic Cauchy problem with that conormal and zero trace supplies an actual common starting collar, with continuous dependence on these analytic data (convergent Cauchy series on a smaller collar). Green representation there and the uniformly convergent Goursat integrals of Appendix A give the claimed continuity at each test. The same argument gives smooth dependence on real finite-dimensional profile changes, \(k\), and the receiver locations. Compactness deals with the change of the test sets. No regularity estimates at \(|w|=r_0\) for the physical waves are used.

At a base profile and each compact configuration, Appendix B proves that Laurent-polynomial perturbations span all four real first-derivative outputs for the two interior points. Choose finitely many directions by compactness, giving full rank on the enlarged base compact with distance at least \(1/(2j)\). Use all of them as a single finite-dimensional real family \(a\) of Laurent-polynomial perturbations inside the ball. Small \(a\) retain the rank on an open neighborhood of this compact, and all configurations of the new test at \(1/j\) belong to this enlarged region, by embedding and compact clearance. Where rank in \(a\) is four, the zero locus in \((a,k,t_1,t_2)\) has dimension \(\dim(a)-1\). Its local projections to \(a\) have Lebesgue measure zero, using countably many smooth charts. Thus arbitrarily small \(a\) avoid the compact test. Intersection over both signs, the rational line pairs and \(j\) excludes every regular zero arc in the collar: a subarc projects onto an interval transverse to one coordinate family and meets two such lines.

For the true exterior meridian use the same compact tests on exterior receivers separated from the wall and axis. Appendix C proves density using the meridian shape Hessian for smooth rotational normal controls. The tests also give density and openness in the present Banach chart, a point which does not follow simply by restriction from a smooth residual set. Each of the finitely many normal vector controls at a base selected for a nonzero first derivative or a nonsingular second-derivative minor can be approximated as Cartesian vector displacements along the physical circle in any prescribed finite smooth norm by complex Laurent polynomials. The exterior evaluation and its first two shape derivatives depend continuously in these norms by forward regularity for straight profile displacements, polarizing the Hessian in the chosen finite directions. For a pure normal vector the straight Cartesian family is exactly the normal graph family used in the computation. For sufficiently close polynomial approximants all nonzero first-derivative tests or Hessian minors remain nonzero on the required neighborhoods of the base configuration and unit covector. Compactness allows finitely many of the tests; equivalently first choose a finite cover with strictly positive margins, then approximate the selected controls together. These finitely many polynomials belong to the fixed-width Banach space even if their norms there are large, so their scalar coefficients can be taken arbitrarily small there. The dimension argument for avoiding loss of rank and simultaneous zeros in Appendix C is unchanged. The resulting residual set has no regular zero arc at any axial experiment in the genuine exterior meridian either.

Intersect the three residual sets in \(\mathcal B\). For any axial experiment the real analytic meridian total on the complement of \(K_f\) has locally discrete zeros off the unit wall in the positive-radius meridian. This follows from real analytic stratification in the plane and exclusion of regular zero arcs; there is no two-dimensional zero component by unique continuation. For any matching original realizer \(C\), \(K_f\subset\overline C\) by Appendix A. Its actual total on its connected exterior equals the constructed continued field there by Rellich and continuation, so the latter vanishes on every open piece of \(\partial C\) outside \(K_f\). If such a piece lies off the wall of \(D_f\), it contains a positive-radius subpatch (the axis alone cannot contain a wall patch). A discrete meridian zero set rotates locally into at most a locally finite collection of circular arcs, which cannot contain a two-dimensional smooth surface patch. Consequently
\[
                   \partial C\ \subset\ K_f\ \cup\ \partial D_f .
\]
The two closed sets are positively separated. Since the whole wall of \(C\) is connected, it lies in one of them. In the first case \(C\) has no boundary in the connected exterior of \(K_f\); since \(C\) is bounded it is absent there. Containment of \(K_f\) in \(\overline C\) would then give equality \(\overline C=K_f\), excluded by the rough inner curve. In the second case compact embedded walls of the same dimension, one contained in the other, coincide by the local submanifold theorem and connectedness. Their bounded one-sided materials then coincide. This proves uniqueness at all axial \(k\) against every original competitor. At nonaxial incidence use the independently verified original comparison for any smooth rotational reference against arbitrary smooth competitors (nonaxial-body-of-revolution-singleton.md, Rethlas 20261129T093242Z_511638d98218). All assertions concern equality of the complete complex column for the same single prescribed unit plane. No second incident direction or frequency is required in any comparison.




### Appendix D. Exterior zero sets for the two axial planes, under perturbations preserving rotational symmetry



Fix a line in three-space and the class of smooth, bounded original sound-soft CB bodies invariant under its rotations. Use the original unit incident plane, full complex far field, connected material, complete connected one-sided embedded wall and connected own exterior. In every smooth profile chart, perturbations may be confined to any relatively open meridian subarc off the axis. A residual subset of this chart has the following simultaneous property for all positive frequencies and both axial planes. Its complex total field has no common zero arc in the positive-radius meridian exterior. Its three-dimensional exterior set where that total is nonzero is connected. In particular, on any prescribed compact positive frequency band, connectedness of these axial nonzero sets for both signs is open dense in the rotational chart. Every different original competitor of such a body at an axial experiment on the band has closure strictly inside it. Moreover a residual subset of the localized rotational chart is uniquely identifiable against all original competitors simultaneously for both axial incidences at all positive frequencies. The proof does not assume a rotational competitor when deriving containment.

#### Argument

Use cylindrical variables \((r,\phi,z)\) and keep the axis fixed. For either axial plane the actual total \(U\) is invariant in \(\phi\). Fix two distinct positive-radius meridian receiver points in the fluid. Their rotation orbits are two disjoint compact circles. Write \(F=(U(x_1),U(x_2))\), evaluated at any representatives of the two orbits. Let \(G_i\) be the outgoing three-dimensional Dirichlet Green function averaged over the uniform probability measure on the \(i\)-th orbit as its first argument. These functions are smooth away from the rings and the wall has smooth Dirichlet traces. Their distributional Helmholtz sources are the two ring measures with a common nonzero normalization. The meridian exterior minus the two points is connected: the actual exterior minus the axis and both rings is path connected by a small path perturbation in an open three-manifold away from finitely many closed smooth curves. Project it to the positive-radius meridian. Write \(q=\partial_\nu U,\ P_i=\partial_\nu G_i\), with normal into the fluid. For real, axially invariant wall normal controls \(h\) supported on the movable subarc, differentiation in a straight normal graph gives
\[
 DF_i[h]=-\int hqP_i\,2\pi r\,ds,\qquad
 D^2 F_i[h,h]=\int P_i\{2h\Lambda(hq)+Hh^2q\}\,2\pi r\,ds .
\]
Here \(s\) is meridian arclength, \(\Lambda\) the outgoing normal derivative for invariant Dirichlet data and \(H=\operatorname{div}\nu\). These follow by differentiating the actual zero boundary value, using \(\partial_\nu^2U=-Hq\), and representing the derivative fields by Dirichlet Green's formula. Smooth dependence in a finite-dimensional smooth graph family, \(k>0\), and receiver positions away from the wall follows by a compactly supported change of variables and smooth inversion of the exterior boundary value problem on a truncated ball with the outgoing DtN boundary condition, followed by regularity.

Let a nonzero real covector \(l(Z)=\Re\sum c_iZ_i\) annihilate all first derivatives. Put \(P=\sum c_iP_i\). Then \(\Re(Pq)=0\) on the subarc. Both traces are nonzero on some common open subinterval because neither can vanish on an open subinterval. Zero Cauchy data on the associated open surface imply unique continuation, conflicting with the incident plane or the ring source. A nonzero ring is nonremovable even in the sense of distributions: its single layer has a nonzero logarithmic coefficient in distance to the ring; this follows by integrating the \(1/(4\pi |x-y|)\) kernel along a regular arclength parametrization locally. The remaining incident-plane and smooth Green corrections are bounded there. On a smaller interval write \(q=|q|e^{i\theta},\ P=ib\bar q\) with real smooth \(b,\theta\). Neither \(b\) nor \(\theta\) is constant on any subinterval. The former would equate the actual ring-field combination with a constant times \(\bar U\) by zero Cauchy data and continuation to a ring with nonzero weight. The latter would force a real quadrature of \(U\) identically zero by the same argument, conflicting at infinity with the true plane and decaying scattered field. Thus \(b'\theta'\ne0\) somewhere in the common interval.

We compute the singular part of the **restricted** Hessian. The meridian unknown \(\psi=\sqrt r\,U\) satisfies \((\Delta_{r,z}+V)\psi=0\), \(V=k^2+1/(4r^2)>0\). Localize on the subinterval away from the axis. Choose boundary conformal coordinates \((s_0,n)\), \(n>0\) in the fluid, with conformal length factor \(a>0\). They can be obtained by taking a positive harmonic function zero on this local boundary with nonzero inward derivative by Hopf's lemma and taking its harmonic conjugate in a small simply connected patch. The functions are smooth up to the smooth arc. Then the Euclidean normal derivative on the arc is \(a^{-1}\partial_n\), meridian arclength is \(a\,ds_0\) and the conjugated equation is \((\partial_n^2+\partial_{s_0}^2+W)\psi=0\), \(W=a^2V>0\). The normal derivative of the conjugating scalar contributes only a real multiplication term to the original map, which vanishes in the covector Hessian because \(\Re(Pq)=0\). The curvature term vanishes likewise. Consequently, up to a common positive factor, the Hessian form is
\[
  2\Re\int i b\bar Q\,h\,T(Qh)\,ds_0,\qquad Q=\sqrt r\,q,
\]
where \(T\) is the localized Dirichlet-to-\(\partial_n\) operator of the conjugated equation. Only the diagonal singularity will be used. Away from the arc endpoints and after local cutoffs, the imaginary part of its kernel is smooth; bilinear symmetry holds modulo smoothing by Green reciprocity, or exactly after taking corresponding cutoffs on both sides. These facts also follow by restriction of the symmetric outgoing three-dimensional kernel with the indicated surface weights, followed by conjugation. Outgoing and incoming boundary parametrices agree modulo smoothing for this real elliptic problem.

For clarity, the real symmetric part \(L\) has symbol in these conformal coordinates
\[
 -|\xi|+\frac{W(s_0,0)}{2|\xi|}+S^{-2}
\]
microlocally at nonzero frequency. Indeed the decaying normal root in the boundary elliptic factorization is \(-|\xi|\); at height \(n\) its tangential symbol \(A\) obeys \(\partial_n A+A\# A-\xi^2+W=0\) to all symbolic orders. The root has no position or height dependence, so the order-one equation gives zero term of degree zero. The order-zero equation gives the displayed degree-minus-one coefficient. This uses just the local elliptic parametrix: solve recursively on each half-cone and use the decaying root for the Poisson extension; interior and outgoing boundary conditions change a localized parametrix only by a smooth kernel. Tangential cutoffs can be taken identically one around the computation point.

Writing \(Q=u+iv\), the symmetric operator of the covector form modulo smooth kernels and a fixed nonzero scalar factor is
\[
  M_v[[M_b,L],M_u]-M_u[[M_b,L],M_v].
\]
This follows by expanding the two real quadratures and transposing multiplication and \(L\). On either one-dimensional half-cone the leading term \(-|\xi|\) is linear in \(\xi\), so its double commutators are smoothing locally. The next coefficient contributes the degree-minus-three symbol, up to sign,
\[
 W(s_0,0)|\xi|^{-3}\,b'(s_0)\,|Q|^2\theta'(s_0).
\]
Indeed \(\partial_\xi^2(1/(2|\xi|))=|\xi|^{-3}\) and \(uv'-vu'=|Q|^2\theta'\). Lower coefficients give order at most minus four. The displayed symbol is nonzero somewhere. A localized symmetric finite-rank form with smooth outputs on smooth inputs would have smooth finite-sum kernel (use a smooth orthonormal basis for its range and symmetry). Hence \(lD^2F\) has infinite algebraic rank on the available real controls. Its symmetric restriction has nonsingular subspaces of arbitrarily large finite dimension by successively selecting vectors of nonzero square in the orthogonal complement of the preceding subspace.

Here are the parameter counts to turn this computation into a simultaneous assertion. In the positive-radius meridian half-plane choose two parallel horizontal or vertical lines with distinct rational transverse coordinates, intersected with that half-plane; take one point on each. For each choice of axial sign the parameters \(z=(t_1,t_2,k)\) have dimension three, where \(t_i\) are receiver coordinates on those lines. Unit real covectors have dimension three. On compact configuration sets separated from the axis and the current wall and lying in the own fluid, at the base graph choose, for each \((z,l)\), either a control with nonzero \(lDF\), or seven controls on which \(lD^2F\) is nonsingular. A finite collection of the ensuing open tests suffices by compactness. Use all these controls in a single straight normal graph family of dimension \(N\); the tests persist near the base. For the seven-control tests the functions \(lD_aF[h_i]\) have full rank seven in the corresponding parameter directions. Their simultaneous zero set in \((a,z,l)\) has dimension \(N+6-7<N\), so its projection to \(a\) has measure zero locally, also over a countable cover. Together with the first-derivative tests this excludes any loss of rank of \(D_aF\) on the compact, for almost all small \(a\). On the open full-rank locus the equation \(F=0\) in \((a,z)\) has codimension four and projects to another measure-zero set. Thus one can avoid all simultaneous zeros on the compact with arbitrarily small controls. Use countably many bounded configuration sets with \(k\in[1/j,j]\), \(|t_i|\le j\), and both radii and distances to the closed body at least \(1/j\). To obtain density for the moving obstacle use the enlarged base compact with clearance \(1/(2j)\), valid for small graph perturbations by Hausdorff continuity and ambient isotopy; openness follows by compactness and smooth dependence. Intersect the open dense conditions, the line choices and the two signs. Any regular meridian zero arc would meet two rational parallel lines by a coordinate projection containing an interval. Thus none exists.

The meridian total is real analytic off the axis in the fluid. The local real-analytic zero set of its two real components in the plane is locally discrete if it contains no regular arc (local real analytic stratification, with two-dimensional strata excluded by unique continuation). Removal of such a set preserves path connectedness of the open meridian fluid. Lifting meridian paths and using rotations yields connectedness of the nonzero positive-radius fluid set. Any nonzero point on the axis joins it in a small fluid ball of nonzero values. For a compact band and both signs, stability now follows from the previously proved open stability of connectedness under smooth graph convergence with varying experiment in stable-connected-nonzero-sets.md, by parameter compactness. The same result gives strict containment of every different competitor, since a portion of the competitor outside the material would trap a nonempty bounded component of the nonzero set, and the original exposed-contact theorem excludes contact for distinct nested realizers.

Finally one can intersect the residual conditions above with the residual local shape condition that a fixed off-axis meridian subarc has no real-analytic open subinterval. In a Cartesian graph chart this follows by excluding countably many bounds \(|f^{(n)}(s)|\le m^{n+1}n!\) for all \(n\) at prescribed dense interior centers \(s\): each closed bound set has empty interior by varying a higher jet with a compactly supported bump preserving the prescribed finite norms. If another realizer were strictly inside, its actual analytic total in a neighborhood of that arc's rotated wall would vanish there by Rellich. Its normal derivative cannot vanish on the whole open wall, by zero Cauchy data and continuation. On a smaller piece a real quadrature has nonzero normal derivative, so the zero wall is analytic by the implicit function theorem. Intersecting the wall with a transverse meridian gives a real analytic subinterval there. This contradiction proves the final claim.




### Direct check restricted to the two wall targets used above



Put \(C=(\alpha+\beta)(\gamma+\delta)\) and \(m=(\gamma-\alpha)(\delta-\beta)/C\). Up to a common nonzero constant the conjugated cosine ring integral is
\[
 2\int_0^1\frac{\cos(k\sqrt{C(s^2+m)})}{\sqrt{(s^2+m)(1-s^2)}}\,ds .
\]
Near the colliding root at \(s=0\), use \(p=s+\sqrt{s^2+m}\), \(v=m/p\). The differential \(ds/\sqrt{s^2+m}=dp/p\) and the analytic coefficient is \(\cos(k\sqrt C(p+v)/2)/\sqrt{1-(p-v)^2/4}\). Its constant and \(pv\) terms give, with normalization of the constant logarithm to \(-1\), the log coefficient \(-1+(k^2 C+1)m/4+O(m^2)\). Indeed a term \(p^jv^j=m^j\) times \(dp/p\) gives the logarithm; all off-diagonal terms integrate to powers. The quadratic numerator contributes \(-k^2 C\,pv/4\) and the denominator contributes \(-pv/4\); the lower endpoint of the integral is \(\sqrt m\). All these expansions converge near \(m=0\) on a fixed choice of sheet. Thus the normalized first derivative in \(\gamma\) is determined using only \(C\) and \(\delta-\beta\), and differs for \(\beta=\bar a,b\) by a nonzero multiple of \((b-\bar a)[k^2+1/((a+\bar a)(a+b))]\). An absent log on a transported branch cannot provide the physical log. Nonzero period multiples cancel in this normalized comparison. All coefficients in the finite Hermite-jet combination in Appendix B are constants; equality up to functions of the source coordinates would not suffice.
