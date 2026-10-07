# Original-target attack: phase periods of bounded field components

Terminal verdict: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. Mathematical role: configured gpt-6-astra / ultra.
Visibility: the current problem, this lane's instructions, native skills, public
primary sources, and fresh work. No optional old proof or another lane's
mathematical output was read. Preliminary judgment was saved before retrieval.
This is a scoped packet, not alternative A or an exact counterpair for B.

## Exact outcome and first open arrow

A hypothetical distinct pair with the prescribed equal far fields forces a
bounded component of a physical total field's nonzero set. Every such component
carries a closed curve with nonzero phase winding. The proof below allows
nonnested obstacles, disconnected obstacles, pockets of the common exterior,
and nonsmooth discrepancy boundaries.

The one first open arrow for this route is:

> The fixed coefficient-one physical sound-soft scattering conditions, together
> with a second admissible nodal obstacle, imply that at least one bounded
> nonzero component produced below has zero phase period on every closed curve.

That implication is neither proved nor refuted here. It would contradict the
proved phase-period lemma. Imposing zero-freeness, simple connectivity,
smallness, or simple spectrum would give only a restricted theorem.

No full original candidate was assembled. No verifier was invoked by this
worker; the controller may independently verify the complete scoped packet.
No original verified blueprint, formal proof, or numerical certificate is claimed.

## Three mechanisms considered

1. Spectral phase independence: real and imaginary parts give independent
   Dirichlet eigenfunctions in a discrepancy region, forcing multiplicity two.
2. Phase current and topology: a bounded test of a lifted phase gives a positive
   integral whose cutoff error vanishes. This is the selected substantive route.
3. Radiation as an escape principle: test whether the exact plane wave plus
   outgoing condition prohibits that circulation. An exact monopole example
   below disproves this without sound-soft boundary realizability.

## Definitions and dependencies

For a complex field u write
\[
 Z_u=\{u=0\},\qquad J_u=\operatorname{Im}(\bar u\nabla u),\qquad
 \alpha_u=\operatorname{Im}(du/u)\quad\text{where }u\ne0.
\]
On a closed piecewise C1 curve gamma in the nonzero set,
\[
 \operatorname{wind}_\gamma(u)=\frac1{2\pi}\int_\gamma\alpha_u\in\mathbb Z.
\]
It is the winding of u composed with gamma around zero. All periods on a
connected open set vanish exactly when u/|u|=exp(i theta) for a smooth
single-valued real theta. Indeed, local arguments have differential alpha_u,
and integration from a base point is path independent when all periods vanish.

Standard facts used with their exact scope:

- Helmholtz solutions for constant real k on connected open sets are real
  analytic. A real or complex solution vanishing on a nonempty open subset
  vanishes everywhere there. The zero set of a nonzero real analytic function
  has Lebesgue measure zero.
- Smooth exterior Dirichlet solutions with smooth boundary data are smooth up
  to a smooth boundary locally. Their first derivatives are bounded on compact
  portions of the closed exterior.
- The Dirichlet Laplacian defined by the form integral |grad f|^2 on H1_0(Omega)
  has compact resolvent when Omega is bounded and open. On a connected open
  Omega, its first eigenvalue is simple with a strictly positive eigenfunction.
  These form statements do not assume a smooth boundary.

The scattering dependencies are the following complete statements at real k>0
in dimension three.

**Outgoing asymptotics:** If v solves (Delta+k^2)v=0 outside a compact set and
satisfies the outgoing Sommerfeld condition, then
\[
 v(r\omega)=e^{ikr}r^{-1}v^\infty(\omega)+O(r^{-2}),
\]
uniformly in omega, with smooth far field. In particular v=O(1/r).

**Rellich uniqueness:** Such an outgoing solution with zero far field vanishes
for all sufficiently large r. If it solves Helmholtz on a connected exterior
open set, unique continuation gives zero throughout that set.

Source: Plamen Stefanov, *Scattering and Inverse Scattering in R^n*, updated
2023-03-29; paper_id=Stefanov-SCATTERING-2023-03-29;
theorem_id=Chapter II Corollary 1.10 and Theorem 1.11; arXiv id=none listed.
[Author's primary notes](https://www.math.purdue.edu/~stefanop/publications/SCATTERING.pdf).
The downloaded PDF and extracted text are under
data/relay001/continuation_010.refs/original_target_sources/Stefanov_SCATTERING.*.
Definition 1.6 and Theorem 1.7 equate the author's outgoing resolvent condition
to Sommerfeld. Lemma 1.9 and Theorem 1.11 proofs were read: spherical harmonic
and Hankel expansions force every outgoing coefficient to vanish. We apply this
to differences of scattered fields, never to the total field as if it radiated.

The many-data Schiffer theorem in Chapter IV section 3 is diagnostic only:
its finite-eigenspace contradiction uses many independent incidences or
frequencies. Our single complex wave gives the independence below, which does
not prohibit a multiple eigenvalue.

# Lemma 1: no constant phase on a physical open set

## statement

For every admissible D at the prescribed k,d, the real and imaginary parts of
its physical field U=exp(ik x dot d)+u^s are independent over R on every
nonempty open subset of G_D.

## proof

If A Re U+B Im U=0 there for real A,B, unique continuation and connectedness
give this real relation throughout G_D. For sufficiently large t, td lies in
G_D. The outgoing asymptotics give
\[
 A\cos(kt)+B\sin(kt)=O(t^{-1}).
\]
At t_n=2 pi n/k this yields A=0. At s_n=(2 pi n+pi/2)/k it yields B=0.
The coefficient-one plane wave is unchanged. Consequently U cannot be a
constant complex multiple of a real function on any open subset. QED.

# Lemma 2: continuous zero boundary data give H1_0 here

## statement

Let Omega be bounded, connected, and open. Let
u in H1(Omega;C) intersect C(closure Omega;C) be a nonzero analytic Helmholtz
solution with u=0 on boundary Omega. Then u belongs to H1_0(Omega;C).

## proof

Choose a smooth eta:[0,infinity)->[0,1], zero on [0,1], one on [2,infinity),
with |eta'|<=M. Set u_epsilon=eta(|u|/epsilon)u. Continuity and zero boundary
values imply {|u|>=epsilon} is compact in Omega. Thus u_epsilon has compact
support there and lies in H1_0 by interior mollification. It converges to u
in L2. Almost everywhere,
\[
 |\nabla(u-u_\epsilon)|
 \le (1+2M)|\nabla u|\,{\bf1}_{\{|u|<2\epsilon\}}.
\]
A nonzero real or imaginary analytic part shows Z_u has measure zero.
Dominated convergence gives H1 convergence. No regularity of boundary Omega
was used. QED.

# Lemma 3: every nonzero component has nontrivial phase period

## statement

Let Omega and u satisfy Lemma 2, and suppose u is not a constant complex
multiple of a real-valued function. Every connected component C of
Omega minus Z_u contains a closed piecewise C1 curve gamma with
\[
 \int_\gamma\operatorname{Im}(du/u)=2\pi m,\qquad m\in\mathbb Z\setminus\{0\}.
\]
In particular, a zero-free u on a simply connected Omega cannot satisfy these
hypotheses.

## proof

Suppose all periods vanish on some C. Construct a smooth real phase theta there,
u=|u|exp(i theta). No bound on theta is assumed. Direct calculation gives
\[
 \operatorname{div}J_u
 =\operatorname{Im}(|\nabla u|^2+\bar u\Delta u)=0,\qquad
 J_u=|u|^2\nabla\theta.
\]
Use the eta above and chi_epsilon=eta(|u|/epsilon) on C. It has compact support
in C. Indeed boundary points of C in Omega are zeros, and boundary points of
Omega are zeros. More precisely, C intersect {|u|>=epsilon} is closed in the
compact set {|u|>=epsilon} compactly contained in Omega: C is closed in the
nonzero set. Thus it is compact in C.

Testing div J_u=0 with chi_epsilon arctan(theta) gives
\[
 \int_C\chi_\epsilon\frac{|u|^2|\nabla\theta|^2}{1+\theta^2}
 =-\int_C\arctan(\theta)J_u\cdot\nabla\chi_\epsilon.                 \tag{1}
\]
On the derivative's support, epsilon<|u|<2epsilon. Since
|J_u|<=|u||grad u|, |grad |u||<=|grad u|, and |arctan theta|<=pi/2,
\[
 \left|\int_C\arctan(\theta)J_u\cdot\nabla\chi_\epsilon\right|
 \le \pi M\int_{C\cap\{0<|u|<2\epsilon\}}|\nabla u|^2\longrightarrow0. \tag{2}
\]
This is dominated convergence; within C the indicated sets shrink to empty.
Fatou's lemma on the nonnegative left side of (1), with chi_epsilon->1 on C,
implies
\[
 \int_C\frac{|u|^2|\nabla\theta|^2}{1+\theta^2}=0.
\]
Thus theta is constant on C. The real Helmholtz solution
Im(exp(-i theta_0)u) vanishes on the open set C, hence on all Omega by unique
continuation. This contradicts the hypothesis. Some period is therefore
nonzero, and its value is 2 pi times an integer by the winding definition. QED.

## Source audit motivating, but not replacing, Lemma 3

Native theorem search returned Mukherjee and Saha,
*On the effects of small perturbation on low energy Laplace eigenfunctions*,
paper_id=Mukherjee-Saha-2022, arXiv id=2108.13874v3, Appendix Propositions
5.1--5.3. [Primary paper](https://arxiv.org/abs/2108.13874).
The latest PDF was downloaded and extracted; the Appendix statements and
proofs were read. No Appendix proposition is imported as a black box.

Two separate issues were retained:

1. Proposition 5.1's proof asserts that a nodal-domain boundary is connected in
   a simply connected domain. This intermediate assertion fails in dimension
   three: a spherical annulus is simply connected, has two boundary components,
   and is the only nodal domain of its positive radial ground state. This
   identifies a false proof line; it does not itself refute Proposition 5.1.
2. Proposition 5.3, read literally with interior nodal sets, neither excludes
   the first eigenvalue nor requires independent eigenfunctions. Proportional
   positive ground states on a ball have empty interior zero sets and trivial
   first cohomology. That refutes this literal overbroad formulation, not the
   intended independent-pair assertion. Its Dirichlet proof is delegated to
   another paper. Lemma 3 provides the needed argument directly.

H^1 in that Appendix's topological conclusion denotes first cohomology, not the
Sobolev H1 energy space in our proof.

## Exact countermodels for tempting stronger implications

### Local nodal shells permit phase circulation

Let t_1,t_2 be the first two positive roots of
j_1(t)=sin(t)/t^2-cos(t)/t. They are simple, with one root of tan(t)=t in
each (n pi,n pi+pi/2), n>=1. Put a=t_1/k,b=t_2/k. On the spherical annulus
Omega={a<r<b}, set
\[
 u(x)=j_1(kr)\frac{x_1+ix_2}{r}.
\]
The angular factor has spherical eigenvalue 2; the radial equation is
f''+2f'/r+(k^2-2/r^2)f=0. Hence u solves Helmholtz and vanishes on both
boundary spheres, with independent real and imaginary parts. Writing
u=g(r)(x_1+ix_2), with real g, gives
\[
 J_u=g(r)^2(-x_2,x_1,0).
\]
Flux through both spheres is zero. A circle around the x_3 axis between the
spheres has winding one. The shell is simply connected, but its nonzero set
has axial zeros deleted.

Thus two closed smooth nodal surfaces, homogeneous Helmholtz, simple
connectivity of the shell, and zero flux do not force constant phase.
This is auxiliary: u=O(1/r) at infinity and cannot be a coefficient-one plane
wave plus outgoing O(1/r). The two balls are not a physical counterpair.

### Exact coefficient-one plane-plus-outgoing form permits a vortex ring

Use the prescribed k,d directly, and set a=1/k,z=x dot d,r=|x|:
\[
 V(x)=e^{ikz}-\frac a r e^{ik(r-a)},\qquad r>0.                     \tag{3}
\]
The second term is an outgoing monopole solving Helmholtz away from zero.
If V=0, moduli give r=a, and then exp(ikz)=1. Since |kz|<=ka=1<2pi,
the entire zero set is the circle r=a,z=0. Transverse coordinates (r,z)
are independent along it, and
\[
 V_r=1/a-ik,\qquad V_z=ik,\qquad
 \det D_{(r,z)}(\operatorname{Re}V,\operatorname{Im}V)=k/a>0.
\]
The inverse function theorem yields winding +1 on small positively oriented
transverse circles. Radiation alone therefore does not prohibit circulation.

This is not a sound-soft obstacle field: an obstacle containing the singularity
would require its smooth two-dimensional boundary to lie in this one-dimensional
zero set. Leaving the singularity in the exterior fails the PDE, and placing it
on the boundary fails smooth Dirichlet regularity. No admissible boundary is
realized. Its nonzero exterior is connected; the example does not establish a
bounded nodal component or refute the full physical bridge.

### Zero-free eigenfields need a topology or phase-lift hypothesis

Rotate a disk B compactly contained in the half-plane rho>0 about the z-axis,
forming a smooth solid torus. Minimize the Rayleigh quotient
\[
 \frac{\int_B(|\nabla f|^2+\rho^{-2}|f|^2)\rho\,d\rho\,dz}
      {\int_B|f|^2\rho\,d\rho\,dz},\qquad 0\ne f\in H^1_0(B).
\]
Compactness gives a minimizer; taking absolute value preserves the quotient.
The strong maximum principle gives a positive smooth principal eigenfunction,
satisfying
\[
 -f_{\rho\rho}-\rho^{-1}f_\rho-f_{zz}+\rho^{-2}f=\lambda f,\quad\lambda>0.
\]
All coefficients are smooth and uniformly elliptic because rho stays positive.
Then u=f(rho,z)exp(i vartheta) is a Dirichlet eigenfield on the torus with no
interior zeros and phase period one around its central circle. Scaling the
torus by s=sqrt(lambda)/k and setting u_s(x)=u(x/s) fixes the eigenvalue at
k^2. This is an auxiliary eigenfield, not a physical counterpair.

## Computation and reproducibility

An attempted exploratory sphere script required NumPy, which is absent in the
permitted interpreter. SciPy, SymPy, and mpmath are also absent. No package or
runtime was installed. The failed source and actual failure log are preserved.

The replacement exploratory script uses Python's standard library and the
truncated sphere formula at k=1:
\[
 U(r,\mu)=e^{ir\mu}-\sum_{\ell=0}^{L}(2\ell+1)i^\ell
 \frac{j_\ell(a)}{h_\ell^{(1)}(a)}h_\ell^{(1)}(r)P_\ell(\mu).
\]
For L=70, a=1,3,5,10,20, and Newton starts on a 15 by 23 grid with
r in [a+0.1,a+12], mu in [-0.97,0.97], no exterior zeros were found.
A convergence-test ordering improvement, preserved as version 2, likewise
found none. Boundary residual checks were about 10^-16.
These are floating-point observations only: no interval check, rigorous
series-tail bound, exhaustive search, or nonvanishing certificate was obtained.
Non-detection proves nothing about the open arrow.

Files under logs/relay001/continuation_010:
- original_target_sphere_probe.py (failed NumPy-dependent attempt)
- original_target_sphere_probe_failure.txt (actual stderr reproduction)
- original_target_sphere_stdlib.v1.py and original_target_sphere_stdlib.py
- original_target_sphere_stdlib.json and original_target_sphere_stdlib.v2.json
- original_target_search_phase.json, original_target_web_phase.json,
  original_target_search_sphere.json, original_target_search_periods.json

Reproduce the standard-library probe from the workspace:
~~~powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'logs/relay001/continuation_010/original_target_sphere_stdlib.py'
~~~
The analytical arguments do not depend on this computation. Source PDFs were
extracted with installed pdftotext -layout. Native append-only memory records
carry agent=original_target and branch_id=original_target_phase.

# Scoped theorem: every physical ambiguity has bounded phase circulation

## statement

Fix exactly the prescribed k>0,d in S^2. Suppose distinct admissible D_1,D_2
have identical full complex far fields for the same coefficient-one plane
wave exp(ik x dot d). After interchanging indices if necessary, there is a
bounded connected open Omega contained in G_D2 such that:

1. U_2 belongs to H1_0(Omega) intersect C(closure Omega), solves Helmholtz,
   and vanishes on boundary Omega contained in boundary D_1 union boundary D_2.
2. Re U_2 and Im U_2 are independent real Dirichlet eigenfunctions at k^2.
   Its real multiplicity is at least two, k^2 is not the first eigenvalue,
   and lambda_3(Omega)<=k^2, counting eigenvalues with multiplicity.
3. Every component C of Omega minus Z_U2 is a bounded component of the full
   nonzero set G_D2 minus Z_U2. Every such C contains a closed piecewise C1
   curve gamma with wind_gamma(U_2) nonzero.

No regularity of the discrepancy boundary is assumed. This is a necessary
condition on hypothetical ambiguity, not a proof of A or an assertion of B.

## proof

Let G be the unbounded component of
R^3 minus (closure D_1 union closure D_2). The difference u_1^s-u_2^s is
outgoing there with zero far field. Rellich and unique continuation give
U_1=U_2 on G. Set F=R^3 minus closure G. It is bounded and open, contains
D_1 union D_2, and includes any complementary pockets disconnected from infinity.

Smooth domains are regular open, D_j=int(closure D_j). If both
D_1 minus closure D_2 and D_2 minus closure D_1 were empty, taking interiors
in the two inclusions would give equality. Relabel so a small open ball lies in
D_1 minus closure D_2. It lies in F minus closure D_2. Let Omega be its
connected component. It is nonempty, bounded, open, and contained in G_D2.

Components of open Euclidean sets are open and have boundaries in the
boundary of the open set. Hence
\[
 \partial\Omega\subset\partial F\cup\partial D_2
 \subset\partial G\cup\partial D_2
 \subset\partial D_1\cup\partial D_2.                             \tag{4}
\]
For the last inclusion: a point outside both obstacle boundaries has a
neighborhood either in the union's interior or in its open complement. In the
latter case a sufficiently small connected ball lies in a single component of
that complement and cannot be a boundary point of G. Also partial F is
contained in partial G because F is the complement of closure G.

At points in partial Omega intersect partial D_2, the own Dirichlet condition
gives U_2=0. Let x be any other boundary point. Since
closure Omega is contained in R^3 minus D_2, exclusion of partial D_2 means
x is outside closure D_2. By (4), x belongs to partial G intersect partial D_1.
Choose x_n in G tending to x. Exterior continuity of U_1 and its boundary
condition imply U_1(x_n)->0. U_2 is continuous in an open neighborhood of x.
Equality on G yields U_2(x)=0. Shared-boundary points were already covered by
U_2's own condition. Thus U_2 vanishes on every point of partial Omega.

The compact closure Omega lies in the closed exterior of D_2. Interior and
smooth-boundary regularity give bounded U_2 and bounded first derivatives on
that compact set, from the exterior where necessary. Thus U_2 is H1(Omega)
and continuous on its closure. Lemma 1 makes it nonzero; Lemma 2 gives H1_0.
This proves part 1 with no smoothness assumption on partial Omega.

The real and imaginary parts solve the weak real Dirichlet eigenproblem.
Their independence follows from Lemma 1. The first eigenvalue is simple because
Omega is connected. Hence there is at least one lower eigenvalue and two
eigenvalues at k^2 counted with multiplicity, proving part 2.

For part 3, put E=G_D2 minus Z_U2. It is open. Let C be a component of
Omega minus Z_U2 and let C' be the component of E containing C. If C' had
a point outside Omega, path connectivity of C' would give a path inside E
from C to outside Omega. Its first-exit point belongs to partial Omega and
still to E, since the entire path lies in E. This contradicts the zero
boundary values of U_2 proved above. Therefore C' lies in Omega minus Z_U2;
maximal connectedness gives C'=C. It is bounded. Lemmas 1 and 3 give the
nonzero phase period. This proves the scoped theorem. QED.

