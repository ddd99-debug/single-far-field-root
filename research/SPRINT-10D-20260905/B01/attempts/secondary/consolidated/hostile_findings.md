# Hostile findings and their exact dependency boundaries

The original terminal problem remains unresolved. Every example below tests a stated intermediate implication; none is substituted for alternative B. Earlier full hostile calculations remain in research_core.md and the unchanged checkpoint_v1.

# example ex:toroidal_phase_circulation

## statement

A bounded smooth Dirichlet Helmholtz chamber can have a complex eigenfunction with independent real and imaginary parts, no interior complex zeros, and nonzero phase winding.

## proof

In cylindrical coordinates $(\rho,\phi,z)$ choose a disk $B$ of radius $b$ centered at $(R,0)$ in the $(\rho,z)$ half-plane, with $R>b>0$. Fix an integer $m\ne0$. On $L^2(B,\rho\,d\rho\,dz)$ consider the Dirichlet quadratic form
\[
\int_B\left(|\partial_\rho f|^2+|\partial_z f|^2+\frac{m^2}{\rho^2}|f|^2\right)\rho\,d\rho\,dz.
\]
Because $\rho$ stays bounded above and away from zero, this is a uniformly elliptic Dirichlet problem on a smooth connected disk with positive potential. The variational first eigenfunction can be taken nonnegative by replacing it with its absolute value; the strong maximum principle makes it strictly positive in $B$. Smooth boundary regularity gives a smooth eigenfunction $f$ up to the boundary and a positive eigenvalue $\lambda$.

Revolve $B$ around the $z$ axis to obtain a solid torus $V$. Then
\[
U(\rho,\phi,z)=f(\rho,z)e^{im\phi}
\]
satisfies $(\Delta+\lambda)U=0$ in $V$ and $U=0$ on its smooth boundary. It never vanishes inside $V$. Its real and imaginary parts are independent, and a longitudinal circle has winding $m$. Its current is
\[
\operatorname{Im}(\overline U\nabla U)=\frac{m f^2}{\rho}e_\phi.
\]
Dilation by $\sqrt\lambda/k$ gives the originally prescribed wavenumber. This is an interior auxiliary eigenfunction, with no required plane-wave exterior attached. It refutes any assertion that Dirichlet walls alone prohibit circulating current, or that phase independence always forces an interior complex zero without a topology condition.

# example ex:target_plane_wave_with_vortex_ring

## statement

The exact coefficient-one incident plane wave plus an outgoing monopole can have a transverse complex vortex ring. Thus the incident and radiation conditions alone do not preclude winding.

## proof

Fix $R>0$, write $r=|x|$ and $z=x\cdot d$, and let
\[
U(x)=e^{ikz}-R e^{-ikR}\frac{e^{ikr}}r.
\]
It solves Helmholtz outside the origin and has precisely the required incident wave plus an outgoing correction. On the equatorial circle $r=R,z=0$ it vanishes. In the two transverse coordinates $(r,z)$,
\[
U_r=R^{-1}-ik,\qquad U_z=ik.
\]
The real Jacobian of $(\Re U,\Im U)$ is $k/R>0$. Therefore small positively oriented transverse loops have winding one. The already verified finite-multipole theorem proves that this field cannot vanish on any compact closed $C^1$ surface. It supplies a radiation-compatible vortex, not a physical obstacle example.

# example ex:annular_vortex_control

## statement

The preserved auxiliary degree-zero/degree-three annular seed supports interior vortex rings even though its complex normal derivative never vanishes on either spherical boundary. It retains the wrong illumination and is not terminal B.

## proof

Use exactly $a,b=a+2\pi$, $f_0,f_3$ and the auxiliary field from degenerate_shell_seed.md and the authorized frozen supplied annular proof. In its normalized $k=1$ variables,
\[
U=f_0(r)+i f_3(r)P_3(\mu),\qquad
f_0(r)=-\frac{\sin(r-a)}{ar},\qquad \mu=\widehat x\cdot d.
\]
The supplied first-ground-radial property makes $f_3$ nonzero inside $(a,b)$. At $r_0=a+\pi$,
$f_0(r_0)=0$ and $f_0'(r_0)=1/(ar_0)>0$. The polynomial $P_3(\mu)=(5\mu^3-3\mu)/2$ has exactly the three simple roots $0,\pm\sqrt{3/5}$. Hence $U$ has three transverse zero circles at those latitudes on $r=r_0$: the Jacobian in $(r,\mu)$ is $f_0'(r_0)f_3(r_0)P_3'(\mu)\ne0$. Each circle carries nonzero transverse winding. On the two boundary spheres the real part of $\partial_r U$ is $f_0'(a)$ or $f_0'(b)$, both nonzero; thus the complex derivative is nowhere zero there.

This is a check of the already constructed auxiliary field, not the annular prescribed plane-forcing calculation assigned to the other lead. It shows that interior phase vortices and nonvanishing boundary normal derivatives are compatible with two smooth closed zero boundaries under an altered incoming field.

# example ex:physical_boundary_need_not_admit_analytic_continuation

## statement

Analytic continuation of a physical total field through an arbitrary smooth obstacle boundary cannot be assumed. This remains a false shortcut even with the exact original incident plane wave and connected exterior.

## proof

For a small $\varepsilon>0$ put
\[
\beta(t)=\begin{cases}e^{-1/t^2},&t>0,\\0,&t\le0,\end{cases}
\qquad h(\omega)=1+\varepsilon\beta(\omega\cdot d),
\]
and define the star-shaped obstacle $D=\{r\omega:0\le r<h(\omega)\}$. Its boundary is a smooth embedded radial graph and its exterior is connected. At every equatorial point this graph is nonanalytic: it agrees to infinite order with the sphere but differs on the northern side. If the surface itself were analytic, its locally invertible radial projection would make the radial graph function analytic, contradicting that flat nonconstant perturbation.

The external statement used here is Lebl's Theorem 2.1: a $C^\infty$ embedded submanifold $Y\subset\mathbb R^N$ contained in a subanalytic set $S$ of the same dimension is real analytic. `paper_id=Lebl2008_LeviFlatAnalyticBoundary`; `theorem_id=Theorem 2.1`; `arXiv id=0710.3801v3`; source https://arxiv.org/pdf/0710.3801. The paper's embedded manifold need not be globally closed; its assertion is local. Real analytic zero sets are subanalytic, and dimension is their local real geometric dimension. The full statement, definitions and proof through the Puiseux lemmas were read locally.

If the physical $U_D$ admitted an analytic continuation through an equatorial boundary point, at least one real component of the continuation would be a nonzero real analytic Helmholtz function. Its zero set near that point would contain the smooth boundary patch and have dimension exactly two: it has dimension at least two because of that patch, and at most two because a nonzero analytic function on a three-dimensional open set has no open zero set. Lebl's theorem would make the patch analytic, a contradiction. Nontriviality of the real components follows from unique continuation to the prescribed incident behavior at infinity, as in the physical independence lemma.

This refutes a general continuation assumption, not a claim of nonuniqueness. The verified contact proof uses one-sided boundary jets and reflected strong unique continuation instead.

# Summary of the failed universal bridges

- Spectral multiplicity permits two independent real Dirichlet eigenfunctions; it does not exclude a physical disagreement cell.
- Current conservation forces nontrivial phase topology in such a cell; the torus and annular controls show that such topology is possible in auxiliary fields.
- Sommerfeld radiation and the prescribed traveling wave permit vortices; the point-source control lacks a compact zero boundary.
- A smooth-obstacle covering does not alone justify global gluing: the complete verified complex-source branch example preserves outgoing exterior Helmholtz behavior while violating the physical zero trace.
- Analytic reciprocal unitary angular operators do not force a smooth distributional kernel, or a fixed outgoing column merely because an intertwiner fixes its input.
- Visible tangency rigidity and finiteness under a component bound still allow isolated candidates with separated or transverse boundaries.

The first original-terminal implication remains unchanged: either exclude every distinct admissible physical pair sharing the single traveling plane-wave input and full output, or construct and check one exact pair. None of the auxiliary hostile tests supplies that pair.


# example ex:finite-source-obstruction-does-not-pass-to-limits

## statement

The absence of a compact smooth zero surface for the target plane wave plus finite outgoing multipoles is not preserved by locally smooth convergence of the total fields. Thus approximating an arbitrary physical scattered field by finite sources does not turn the verified finite-source theorem into alternative A.

## proof

Take a physical sound-soft ball of radius $a>0$ centered at the origin and put $\mu=\widehat x\cdot d$. Separation into Legendre harmonics gives its outgoing field
\[
w(r,\mu)=-\sum_{\ell=0}^{\infty}i^\ell(2\ell+1)
\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}h_\ell^{(1)}(kr)P_\ell(\mu).
\tag{FL}
\]
Here $j_\ell,h_\ell^{(1)}$ are spherical Bessel and outgoing Hankel functions. This normalization follows by expanding the coefficient-one plane wave as $\sum i^\ell(2\ell+1)j_\ell(kr)P_\ell(\mu)$ and canceling each boundary coefficient at $r=a$. The nonzero real-argument Hankel denominator follows from the radial Wronskian. These are the same separated functions used in the existing single-center and concentric-ball arguments.

Let $w_N$ be the finite partial sum in (FL). Each $p_d+w_N$ is the target plane wave plus finitely many outgoing multipoles at the origin, so the already actually verified finite-multipole obstruction excludes a compact smooth zero surface for it.

For fixed positive $r$, the large-order spherical Bessel series gives
\[
j_\ell(ka)=\frac{(ka)^\ell}{(2\ell+1)!!}(1+O(\ell^{-1})),\qquad
\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(ka)}
=(a/r)^{\ell+1}(1+O(\ell^{-1})),
\]
uniformly on a fixed positive radial compact interval. Consequently the series in (FL) and every spatial derivative converge uniformly on a small closed annular neighborhood of $r=a$: differentiation only contributes a polynomial factor in $\ell$ and fixed powers of the positive lower radius, while $(2\ell+1)!!$ dominates every fixed exponential. Thus $p_d+w_N\to p_d+w$ in $C^\infty$ near the sphere. The exact sum vanishes on that sphere by the boundary coefficient identity. In particular it has the compact zero surface that every finite partial sum lacks.

The usual outgoing separated ball solution (FL) is also a physical example with the stated incident wave; only its one boundary is needed for this hostile test. No second equal-data obstacle has been constructed. The conclusion refutes the limiting inference about zero surfaces, not the finite-source obstruction itself.


# Substantive hostile attack on the toroidal continuation bridge

The exact Herglotz seed has passed the actual scoped verifier. The cylindrical first-variation theorem is separately frozen. This document investigates the next implications, including their failures. Author-derived statements here are not silently promoted to independently verified results.

# lemma lem:cylinder-second-variation-equation

## statement

Use the notation of `cylindrical_first_variation.md`. Choose its first-order velocities
\[
h_j(\theta,\phi)=f_j(\theta)e^{im\phi}+\overline{f_j(\theta)}e^{-im\phi},\qquad j=a,b.
\]
For radial graphs $r=j+t h_j+t^2H_j$ and scattered field $t w_1+t^2w_2+O(t^3)$, a necessary second-order zero-longitudinal-sector condition is
\[
\operatorname{Im}T_m(\gamma_a H_{a,0})
=\mathcal R:=\operatorname{Im}(C_b-T_mC_a),
\tag{H1}
\]
where $H_{a,0}$ is real and
\[
C_j=f_j\partial_r A|_j+\overline{f_j}\partial_r B|_j-\frac{\gamma_j}{j}|f_j|^2.
\tag{H2}
\]
Here the first total variation is
\[
V_1=p-q_0+w_1=A(r,\theta)-e^{im\phi}J_0(\kappa_m r)+e^{2im\phi}B(r,\theta),
\]
and $A|_j=-\gamma_j\overline{f_j}$, $B|_j=-\gamma_j f_j$. The radial fields satisfy $(\Delta_{\mathbb R^2}+\kappa_0^2)A=0$ and $(\Delta_{\mathbb R^2}+\kappa_{2m}^2)B=0$ in the annulus; $A$ is a plane wave plus outgoing field, and $B$ is outgoing.

## proof

Taylor expansion at each fixed reference radius gives, with no factorials in the definitions of $H_j,w_2$,
\[
w_2|_j+\gamma_je^{im\phi}H_j+F_j=0,\qquad
F_j=h_j\partial_rV_1|_j+\tfrac12h_j^2\partial_r^2q_0|_j.
\]
Since $J_0(\kappa_mj)=0$, the radial ODE gives $\partial_r^2q_0|_j=-(\gamma_j/j)e^{im\phi}$. The coefficient of $e^{im\phi}$ in $F_j$ is exactly (H2). The derivative of the middle mode $-q_0$ only produces longitudinal modes $0,2m$ after multiplication by $h_j$, so it makes no contribution to (H2). Eliminating $w_2$ with the outgoing transfer from the inner boundary gives
\[
F_b-TF_a-T(\gamma_ae^{im\phi}H_a)=-\gamma_be^{im\phi}H_b.
\]
Taking the imaginary part after multiplication by $e^{-im\phi}$, and then taking its zero longitudinal coefficient, gives (H1). Other longitudinal sectors impose additional equations. Thus (H1) is necessary, not by itself sufficient for the full second variation.

# lemma lem:cylinder-constant-compatibility

## statement

The zeroth meridian Fourier coefficient of the actual forcing $\mathcal R$ in (H1) is exactly zero. Consequently the kernel at the constant meridian mode does not obstruct this second variation.

## proof

For a transverse Helmholtz solution $Z$ at a real effective wavenumber, the radial flux $r\int_0^{2\pi}\operatorname{Im}(\overline Z\partial_r Z)d\theta$ is independent of $r$ in the annulus. This follows by multiplying its PDE by $\overline Z$, taking imaginary parts and integrating over a subannulus. Put
\[
\mathcal F=r\int_0^{2\pi}\operatorname{Im}(\overline A\partial_r A+\overline B\partial_r B)d\theta.
\]
Each summand is constant in $r$, even though their real wavenumbers differ. The boundary identities and (H2) give
\[
\frac1{2\pi}\int_0^{2\pi}\operatorname{Im}C_jd\theta=-\frac{\mathcal F}{2\pi j\gamma_j}.
\tag{H3}
\]
The remaining term in (H2) is real. At meridian order zero, the transfer $T_m$ is the real number $\tau=Y_0(\beta)/Y_0(\alpha)$. The Wronskian at the two zeros of $J_0$ gives
\[
a\gamma_a=-\frac2{\pi Y_0(\alpha)},\qquad b\gamma_b=-\frac2{\pi Y_0(\beta)},\qquad
\frac1{b\gamma_b}=\frac{\tau}{a\gamma_a}.
\]
Substituting (H3) in $\operatorname{Im}(C_{b,0}-\tau C_{a,0})$ proves the assertion. This argument uses the actual plane-forced first variation, not an arbitrary replacement forcing.

# proposition prop:analytic-range-counterexample

## statement

In the same cylindrical model, there is a real entire periodic, zero-mean function $F(\theta)$ for which
\[
\operatorname{Im}T_m h=F
\tag{H4}
\]
has no real distributional periodic solution $h$. Here $\operatorname{Im}T_m h$ means the imaginary part of the output for real input; equivalently it is the real operator $(T_m-\overline T_m)/(2i)$. In particular, analyticity of the second-order forcing together with its constant compatibility condition is insufficient to solve (H1).

## proof

The integer-order Bessel series, with their normalization and remainder proof in Lemma lem:cylinder-all-multipliers, give for $n\to\infty$
\[
\sigma_n:=\operatorname{Im}\frac{H_n^{(1)}(\kappa_mb)}{H_n^{(1)}(\kappa_ma)}
=\frac{\pi}{n!(n-1)!}\left(\frac{\kappa_m^2ab}{4}\right)^n(1+O(n^{-1})).
\tag{H5}
\]
Indeed the numerator of its imaginary part is
\[
\frac1{\pi n}\bigl((b/a)^n-(a/b)^n\bigr)(1+O(n^{-1})),
\]
and the denominator is $[(n-1)!/\pi]^2(2/(\kappa_ma))^{2n}(1+O(n^{-1}))$. This proves (H5). At order zero $\sigma_0=0$; at every positive order it is positive by the radial ground-state argument already given.

Let $F=e^{\cos\theta}-(2\pi)^{-1}\int_0^{2\pi}e^{\cos s}ds$. Multiplying the convergent series of $\exp(e^{i\theta}/2)$ and $\exp(e^{-i\theta}/2)$ gives for every $n\ge1$
\[
F_n=\sum_{j=0}^\infty\frac{(1/2)^{n+2j}}{j!(n+j)!}\ge\frac{(1/2)^n}{n!}>0.
\]
The function is real on real $\theta$, entire and periodic, and has zero mean. Any solution of (H4) would satisfy $h_n=F_n/\sigma_n$. Formula (H5) forces
\[
|h_n|\ge c\,(n-1)!\left(\frac{2}{\kappa_m^2ab}\right)^n
\]
for all large $n$. These coefficients grow faster than every polynomial, whereas the Fourier coefficients of a distribution on the circle have polynomial growth (apply its finite-order continuity bound to $e^{-in\theta}$). Thus no such real distribution exists. The same coefficient obstruction applies to complex distributions if the left side is explicitly interpreted as the complex-linear operator $(T_m-\overline T_m)/(2i)$.

This is a counterexample to the universal range implication. It does not say that the actual special function $\mathcal R$ of (H1) equals this $F$, or that $\mathcal R$ lies outside the range. Testing its exact high-order coefficients remains necessary.

# lemma lem:local-torus-reduction

## statement

For an actual axisymmetric Euclidean geometry, the longitudinal Fourier mode $e^{ij\phi}u_j(\rho,z)$ satisfies
\[
\left(\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2+k^2-j^2/\rho^2\right)u_j=0.
\]
Putting $s=\rho-R$ and $u_j=\rho^{-1/2}v_j$ transforms this, exactly, into
\[
\left(\partial_s^2+\partial_z^2+k^2+\frac{1/4-j^2}{(R+s)^2}\right)v_j=0.
\tag{H6}
\]
On any fixed bounded tube in $s,z$, the difference between the $2m$ and zero potentials is $-4m^2R^{-2}+O(R^{-3})$. Common first-derivative curvature is absent after this conjugation.

## proof

Differentiate $\rho^{-1/2}v$ twice and collect terms. The coefficient of $\partial_\rho v$ cancels, and the remaining additional zeroth-order coefficient is $1/(4\rho^2)$. Expanding $(R+s)^{-2}$ on bounded $s$ proves the local estimate. This exact cancellation repairs the overly crude thought that an unavoidable local $O(R^{-1})$ drift automatically dominates the potential splitting. It gives no global exterior transfer estimate: the true half-plane reaches the axis $s=-R$, and its outgoing Green function includes distant parts of the torus.

# lemma lem:diametric-green-term

## statement

Fix a smooth even cutoff $\chi(t)$ supported in $(-\delta,\delta)$ with $0<\delta<\pi$ and equal to one near zero. For the outgoing three-dimensional fundamental solution $\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)$, take $x=(R,0,0)$ and $y(\phi)=(R\cos\phi,R\sin\phi,0)$. Define the explicitly localized difference of even azimuthal modes
\[
K_R=R\int_0^{2\pi}\chi(\phi-\pi)\,[\cos(2m\phi)-1],\Phi_k(x,y(\phi))d\phi.
\]
Then
\[
K_R=-\frac{m^2}{\sqrt\pi}\,(kR)^{-3/2}
e^{i(2kR-3\pi/4)}+O(R^{-5/2}).
\tag{H7}
\]
This is a nonzero distant contribution larger in magnitude than $R^{-2}$. It is a claim about the displayed Green integral, not about the complete Dirichlet transfer or its inverse.

## proof

Write $t=\phi-\pi$. The distance is $2R\cos(t/2)$, and the integral becomes
\[
\frac1{8\pi}\int\chi(t)\frac{\cos(2mt)-1}{\cos(t/2)}e^{i2kR\cos(t/2)}dt.
\]
Its amplitude is $-m^2t^2/(4\pi)+O(t^4)$. Make the smooth odd change $y=4\sin(t/4)$ on the support. The phase is exactly $2kR-(kR/4)y^2$, and the transformed compactly supported smooth even amplitude $b(y)$ satisfies $b(y)=-m^2y^2/(4\pi)+O(y^4)$.

For such an amplitude and $\lambda>0$, elementary Gaussian integration gives
\[
\int b(y)e^{-i\lambda y^2}dy
=\sqrt\pi e^{-i\pi/4}\lambda^{-1/2}
\left[b(0)-\frac{i}{4\lambda}b''(0)+O(\lambda^{-2})\right].
\]
One direct remainder proof is to Fourier-invert $b$, use the regularized Gaussian integral
$\int e^{-i\lambda y^2+i\xi y}dy=\sqrt\pi e^{-i\pi/4}\lambda^{-1/2}e^{i\xi^2/(4\lambda)}$, and expand the last exponential through its linear term. The remainder is bounded by $C\lambda^{-2}\int(1+|\xi|^4)|\widehat b(\xi)|d\xi$, which is finite. The Gaussian identity follows from completing the square with a positive Gaussian damping and then letting the damping decrease to zero. Thus no retrieved stationary-phase theorem is needed as an unexamined dependency.

Here $b(0)=0$, $b''(0)=-m^2/(2\pi)$ and $\lambda=kR/4$. Substitution gives precisely (H7), including its phase and constant.

The factor $R$ is the circle's source arclength weight. The cutoff stays away from the local source singularity. Consequently the calculation is an explicit part of the actual Euclidean outgoing Green kernel that a global cylindrical approximation must handle. It does not preclude cancellation with other contributions in a derived boundary operator; such cancellation must be proved, not assumed.

# What the hostile attack establishes and what remains

1. The scalar mean compatibility at second order is automatic by an exact flux identity. It does not refute the continuation mechanism.
2. Entire analyticity and that compatibility are jointly insufficient for the remaining zero-sector range. The counterexample above has no distributional preimage. The actual plane-forced $\mathcal R$ needs a special cancellation or a proof that the required Fourier ratios have controlled growth; neither has been proved.
3. The local toroidal operator admits a favorable exact conjugation, so a crude local curvature objection is not decisive. The global outgoing problem nevertheless contains the explicit diametric term (H7). A direct perturbation argument based only on the local $R^{-2}$ potential difference does not control it.
4. The actual first-order equation remains
\[
(T_{2m}^{\mathrm{torus}}-\overline T_0^{\mathrm{torus}})(a_{\mathrm{seed}}h_m)=-\overline{(p_b-T_0^{\mathrm{torus}}p_a)}.
\]
The full cylindrical theorem does not prove this equation solvable on either explicit finite-$R$ seed surface. Even such solvability would precede the nonlinear range problem and continuation all the way to $t=1$.

These are precise investigated barriers, rather than a terminal impossibility theorem. The original alternative A/B remains unresolved.
