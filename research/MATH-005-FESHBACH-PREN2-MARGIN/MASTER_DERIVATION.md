# Master derivation

## Result

\[
\boxed{\texttt{NEW\_SYMMETRY\_NEUTRAL\_PREN2\_NONCOLLISION\_FAMILY}}
\]

For every authority-fixed \(k>0\) and \(d\in{\mathbb S}^2\), the
ROUND013 thin toroidal seed lies on a nonconstant real-analytic
one-parameter curve

\[
 (D_-^0,D_+(t)),\qquad |t|<\epsilon,\qquad D_+(0)=D_+^0,
\tag{M.1}
\]

such that, for every sufficiently small \(t\ne0\):

1. \(D_-^0\Subset D_+(t)\), both boundaries are embedded real analytic,
   and both physical exteriors are connected;
2. \(k^2\) is isolated in the Dirichlet spectrum of
   \(\Omega_t=D_+(t)\setminus\overline{D_-^0}\), with
   \(\dim_{\mathbb C}E_k(\Omega_t)=2\) exactly;
3. the common Euclidean stabilizer of the pair is trivial; and
4. for the fixed coefficient-one incident wave \(e^{ikd\cdot x}\),

\[
 \operatorname{dist}_{L^2(\Gamma_+(t))}
 \left(q^+_{+,d}(t),T_+E_k(\Omega_t)\right)
 \ge c>0.
\tag{M.2}
\]

Here \(q^+_{+,d}(t)\) is the physical outer-obstacle Neumann trace.  The
already-established corrected membership bridge turns (M.2) into
noncollision.  It is invoked only after PRE-N2 membership has been tested.

## Statement audit

### Hypotheses and quantifiers

- The frequency \(k>0\) and direction \(d\in{\mathbb S}^2\) are fixed
  before any domain is chosen.
- The incident wave is exactly \(p_d=e^{ikd\cdot x}\), with coefficient
  one.
- The only movable wall is the outer wall; the inner solid torus remains
  \(D_-^0\).
- The starting eigenvalue is the isolated complex-multiplicity-two
  Dirichlet eigenvalue from the thin-shell construction, scaled exactly to
  \(k^2\).
- The conclusion is required for every sufficiently small nonzero \(t\).
  The symmetric seed at \(t=0\) is retained as the analytic base point, as
  required by the task, but is not called symmetry-neutral.

### Meanings fixed in the proof

\[
 E_k(\Omega)=
 \ker(-\Delta_\Omega^D-k^2),\qquad
 T_+u=\partial_{\nu_+}u|_{\Gamma_+}.
\tag{M.3}
\]

The normal \(\nu_+\) points from the bounded outer obstacle into its
physical exterior.  On the outer wall of the shell it is also the outward
normal of \(\Omega\).  Symmetry neutrality is proved in the strongest
allowed form:

\[
 \operatorname{Stab}(D_-^0,D_+(t))=\{\operatorname{id}\}.
\tag{M.4}
\]

The distance in (M.2) is compared across moving walls only after applying
the exact surface-Jacobian unitary (C.1).

### Dependency boundary

The following are imported, not re-proved:

- the audited G-001--G-004 bridge in its merged scope;
- the ROUND027 identity
  \(T_+E_k(\Omega)=\ker S_\Omega\);
- the corrected coefficient-one implication
  \(q^+_{+,d}\in T_+E_k(\Omega)\) if and only if collision holds; and
- the historical definitions and chronology in ROUND024--ROUND027.

The toroidal eigenvalue isolation, Hadamard matrix, analytic constraint
curve, stabilizer calculation, and two continuity statements are proved
inside this directory.  No status label from a historical record is used
as evidence.

### Conclusion boundary

This is an existence theorem for a local family outside the collision
locus.  It neither proves that all PRE-N2 pairs are noncolliding nor
settles OPEN-18.2 globally.  It proves no terminal uniqueness theorem and
constructs no counterexample to one.

## Concrete seed and edge cases

The seed and normalization are in
[BASE_TOROIDAL_SEED.md](BASE_TOROIDAL_SEED.md). The \(\ell\)-sector is
not a formal differential expression: it is the operator associated with
the closed form on
\(L^2(A_\varepsilon,r\,dr\,dz)\), with form domain \(H_0^1\) and exact
operator domain \(H^2\cap H_0^1\). On the fixed annulus \(A\), min--max
gives
\[
 \frac{R-b\varepsilon}{R+b\varepsilon}\lambda_j(A)
 \le\varepsilon^2\mu_{0,j}\le
 \frac{R+b\varepsilon}{R-b\varepsilon}\lambda_j(A).
\tag{M.4a}
\]
Consequently the first gap is at least
\[
 \varepsilon^{-2}\left[
 \frac{R-b\varepsilon}{R+b\varepsilon}\lambda_2(A)
 -\frac{R+b\varepsilon}{R-b\varepsilon}\lambda_1(A)\right],
\tag{M.4b}
\]
whose bracket tends to the positive simple-principal-eigenvalue gap.
This direct estimate supplies (B.3), separates the \(j=1\) angular bands
from all \(j\ge2\) bands, and replaces the former thin-annulus
norm-resolvent slogan. Strict form ordering in \(|\ell|\) isolates the
\(\ell=\pm n\) pair, and a global dilation pins its eigenvalue to \(k^2\).
The real eigenbasis is

\[
 \phi_c=F_n\cos(n\theta),\qquad
 \phi_s=F_n\sin(n\theta).
\tag{M.5}
\]

The construction works already for \(n=1\): the trace products have
frequencies \(0,\pm2\), while the free velocity uses
\(\pm1,\pm3\).  These sets are still disjoint.

Several nearby-looking choices expose why both pieces of the selected free
mode are needed.  A free velocity supported at \(2n\) would enter the
Hadamard matrix and cease to be free.  A lone
\((2+\sin\alpha)\cos\theta\) removes rotations and equatorial reflection
but retains the meridional reflection \(\theta\mapsto-\theta\).  The
\sin((2n+1)\theta)\) term removes precisely that last symmetry.  Conversely,
at \(t=0\) the full circular symmetry remains; this is expected and is why
the theorem is stated for nonzero \(t\).

## Three proof plans considered

### Plan A: exact three-entry Riesz reduction

Pull the operator to a fixed domain, construct an analytic orthonormal
frame for its rank-two Riesz range, and solve the three scalar entries of

\[
 M-k^2I_2=0
\tag{M.6}
\]

with three explicit controls.  Put a fourth, Feshbach-invisible direction
in the kernel of the derivative and use it to break symmetry.  This plan is
selected because its linearization is an explicit isomorphism, it pins the
spectral value rather than only the multiplicity, and it leaves an actual
one-dimensional solution curve.

### Plan B: trace and discriminant constraints

One could try to impose
\(\operatorname{tr}M=2k^2\) and vanishing discriminant.  At a scalar
matrix, however, the discriminant has zero first derivative.  That
coordinate system is singular exactly where an implicit-function theorem
is needed; it hides the two traceless matrix equations rather than proving
their solvability.  It was therefore rejected.

### Plan C: abstract multiple-eigenvalue codimension

Strong-Arnold-transversality results suggest that double eigenvalues form a
codimension-two set for broad self-adjoint families.  Adding a level
constraint heuristically raises this to three.  Such a count does not
exhibit a surjective shape derivative, does not pin \(k^2\), does not
guarantee a free symmetry-breaking tangent, and says nothing about the
physical trace margin.  It was retained only as prior-art context, not as a
proof step.

## Selected proof

### 1. The exact matrix derivative

For \(p=(t,a_0,a_c,a_s)\), the collar formula (H.1a) defines
\(\Phi_p:\Omega_0\to\Omega_p\). With
\(J_p=\det D\Phi_p\), \(G_p=D\Phi_p^{-1}D\Phi_p^{-T}\), and
\((U_pv)\circ\Phi_p=J_p^{-1/2}v\), direct change of variables gives
\[
 A_pv=-J_p^{-1/2}\operatorname{div}
       [J_pG_p\nabla(J_p^{-1/2}v)].
\tag{M.6a}
\]
The exact common domain is
\({\cal D}=H^2(\Omega_0)\cap H_0^1(\Omega_0)\), and
\(p\mapsto A_p\) is real analytic in
\({\cal B}({\cal D},L^2)\). For \(z\) on the fixed contour, the
factorization of \(z-A_p\) around \(A_0\) has a uniformly convergent
Neumann series in
\({\cal B}(L^2,{\cal D})\). Thus the resolvent and Riesz projection are
analytic all the way into \(H^2\), not merely in \(L^2\). Norm-close
projections preserve rank two. Projecting the base vectors and applying
their analytic Gram inverse square root gives a real orthonormal
\(H^2\)-analytic frame \(e_c(p),e_s(p)\).
The matrix

\[
 M(p)_{ij}=\langle A_pe_j(p),e_i(p)\rangle
\tag{M.7}
\]

is the exact restriction of the full operator to the exact spectral
subspace.

The multiple-eigenvalue Hadamard formula is

\[
 DM(0)[h]_{ij}
 =-\int_{\Gamma_+^0}h\,
   \partial_{\nu_+}\phi_i\,\partial_{\nu_+}\phi_j\,dS.
\tag{M.8}
\]

Frame derivatives cancel because \(A(0)=k^2I\) on the cluster and the
frame is orthonormal.  Thus (M.8) is gauge-independent at the scalar base.

### 2. Exact surjectivity and a free tangent

The three control velocities

\[
 1,\qquad\cos(2n\theta),\qquad\sin(2n\theta)
\tag{M.9}
\]

map respectively to a nonzero scalar matrix and the two standard
traceless symmetric matrices.  The common coefficient

\[
 C_+=\rho_+\int_0^{2\pi}
 (\partial_{\nu_+}F_n)^2
 (\mathcal R+\rho_+\cos\alpha)\,d\alpha
\tag{M.10}
\]

is strictly positive because a vanishing outer Neumann trace, together with
the Dirichlet condition, would let the zero extension invoke the accepted
`UCP-SELF-001` component and annihilate the normalized shell eigenfunction.
The exact derivative matrix has
determinant \(\pi^3C_+^3/2\), so it is an isomorphism onto
\(\operatorname{Sym}(2,\mathbb R)\).

The free velocity

\[
 h_*=(2+\sin\alpha)\cos\theta+\sin((2n+1)\theta)
\tag{M.11}
\]

has support disjoint from the frequencies \(0,\pm2n\) of every product in
(M.8).  Therefore \(DM(0)[h_*]=0\) exactly.

### 3. Nonlinear closure at the prescribed value

For

\[
 H(t,a)=th_*+a_0+a_c\cos(2n\theta)+a_s\sin(2n\theta),
\tag{M.12}
\]

apply the analytic implicit-function theorem to the three independent
entries of \(M(t,a)-k^2I\).  It yields analytic \(a(t)\) with
\(a(0)=a'(0)=0\) and

\[
 M(t,a(t))=k^2I_2
\tag{M.13}
\]

for all small \(t\).  A fixed contour continues to have Riesz rank two.
Every eigenfunction at \(k^2\) belongs to that contour, so (M.13) supplies
two eigenfunctions and the rank excludes a third.  This simultaneously
proves exact multiplicity and isolation.

### 4. Geometry and stabilizer

Smallness in \(C^1\) keeps the normal graph embedded, inside its tubular
neighborhood, and separated from \(D_-^0\).  Ambient isotopy preserves the
solid-torus topology and connected exteriors.

Any rigid symmetry of the pair must preserve the fixed inner torus.  Its
centroid and second-moment tensor reduce the full possibility to

\[
 (\alpha,\theta)\mapsto
 (\sigma\alpha,\eta\theta+\beta),
 \quad \sigma,\eta\in\{\pm1\}.
\tag{M.14}
\]

The frequency-one part of (M.11) forces
\(\beta=0\) and \(\sigma=1\).  The unmatched odd frequency \(2n+1\)
then forces \(\eta=1\).  The nonlinear controls cannot alter either
comparison because their support is only \(0,\pm2n\).  Hence the common
stabilizer is exactly trivial for every small \(t\ne0\).

### 5. Physical margin

Surface-Jacobian pullback puts all trace spaces on
\(L^2(\Gamma_+^0)\). If \(F_t=D\Phi_t\), then
\[
 \nu_t\circ\Phi_t=\frac{F_t^{-T}\nu_0}{|F_t^{-T}\nu_0|},
 \qquad J_{\partial,t}=J_t|F_t^{-T}\nu_0|,
\tag{M.14a}
\]
and the complete transformed eigentrace is
\[
 {\cal N}_tv=J_{\partial,t}^{1/2}
 \left[
 \frac{F_t^{-T}\nu_0}{|F_t^{-T}\nu_0|}
 \mathbin{\cdot}F_t^{-T}\nabla(J_t^{-1/2}v)
 \right]_{\Gamma_+^0}.
\tag{M.14b}
\]
The \(H^2\to H^{1/2}\) trace theorem makes
\({\cal N}_te_j(t)\) real analytic in \(H^{1/2}\). Same-wall Cauchy
uniqueness makes the two columns independent; their exact Gram formula
then gives a norm-continuous real-analytic orthogonal projector \(\Pi_t\)
on the fixed \(L^2\) space.

For the exterior field, truncate by a fixed sphere and impose the exact
outgoing Dirichlet-to-Neumann map
\[
 \Lambda_RY_{\ell m}^R
 =k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)}Y_{\ell m}^R.
\tag{M.14c}
\]
The finite positive Bessel square identity proves every denominator
nonzero and \(\operatorname{Re}\lambda_\ell<0\); the Wronskian proves
\(\operatorname{Im}\lambda_\ell>0\); the fixed-argument order asymptotic
gives \(|\lambda_\ell|\le C(1+\ell)\), including all low modes.

On \(V=\{u\in H^1(G_0):\gamma_{\Gamma_0}u=0\}\), the form
\[
 a(u,v)=\int_{G_0}(\nabla u\cdot\nabla\bar v-k^2u\bar v)
 -\langle\Lambda_R\gamma_Ru,\gamma_Rv\rangle
\tag{M.14d}
\]
becomes coercive after adding \((k^2+1)(u,v)_{L^2}\). Compactness of
\(H^1\hookrightarrow L^2\) makes the unshifted map Fredholm of index zero.
An element of its kernel glues to its outgoing sphere continuation; the
imaginary flux identity gives zero far field, and the instantiated Rellich
theorem gives a zero kernel.

For arbitrary
\((f,g)\in L^2(G_0)\times H^{1/2}(S_R)\), the full \(H^2\) Cauchy-trace
right inverse supplies a lift with zero value and outer normal \(g\).
Subtracting it leaves a homogeneous DtN condition; gluing across \(S_R\)
and local interior and boundary regularity yield \(H^2(G_0)\). Hence the
strong map

\[
 {\mathscr L}_0:
 \{v\in H^2:v|_{\Gamma_+^0}=0\}
 \longrightarrow L^2\times H^{1/2}.
\tag{M.15}
\]

is a bounded isomorphism. An explicitly written exterior-collar
diffeomorphism equal to the identity near \(S_R\) gives
\({\mathscr L}_t\in{\cal B}(X,Y)\) on the same \(X,Y\). Its
Neumann-series inverse is analytic. Applied to the fixed datum
\((0,(\partial_r-\Lambda_R)e^{ikd\cdot x})\), it is exactly the pullback
of the coefficient-one physical total field. The normalized
inverse-transpose normal formula (C.9a) then proves real analyticity of the
physical \(q^+_{+,d}(t)\) in \(H^{1/2}\).

At the axial seed, \(q^+_{+,d}(0)\) has angular weight zero and the
eigentrace plane has weights \(\pm n\).  They are orthogonal.  The physical
trace is nonzero by same-wall Cauchy uniqueness and the impossibility that
the negative incident plane wave be outgoing.  Hence

\[
 \delta(0)=\|q^+_{+,d}(0)\|_2>0.
\tag{M.16}
\]

Continuity of \(\widehat q_t\) and \(\Pi_t\) now yields

\[
 \delta(t)=\|(I-\Pi_t)\widehat q_t\|_2
 \ge\tfrac12\delta(0)
\tag{M.17}
\]

after shrinking the parameter interval.

### 6. Chronology and rotation back

Equations (M.13) and the fixed contour establish PRE-N2 before any
membership statement.  Equation (M.17) then proves nonmembership for the
corrected physical trace.  Only now is the imported corrected bridge used,
giving noncollision.

Finally, apply the rigid rotation \(Q\) with \(Qe_3=d\) to both domains.
The plane wave, spectrum, trace distance, strict nesting, exterior
connectedness, and trivial stabilizer are covariant under this rotation,
so the theorem holds for the originally fixed direction \(d\).

## Reproducibility

No executable, numerical, symbolic, or interval assertion is load-bearing.
The exact proof can be replayed in this order:

1. verify the weighted realization, fixed-annulus min--max gap, and
   positive factor in
   [BASE_TOROIDAL_SEED.md](BASE_TOROIDAL_SEED.md);
2. verify the collar pullback, common \(H^2\) domain, strong resolvent,
   then repeat the three elementary angular integrations and determinant in
   [HADAMARD_FESHBACH_SURJECTIVITY.md](HADAMARD_FESHBACH_SURJECTIVITY.md);
3. apply the stated analytic IFT and fixed-contour rank argument in
   [ANALYTIC_IFT_AND_SPECTRAL_GAP.md](ANALYTIC_IFT_AND_SPECTRAL_GAP.md);
4. compare the two unmatched Fourier coefficients after the complete
   rigid-motion reduction in
   [SYMMETRY_NEUTRALITY.md](SYMMETRY_NEUTRALITY.md); and
5. follow the transformed \(H^{1/2}\) eigentrace/projector calculation and
   the variational Fredholm, strong-isomorphism, and physical-pullback
   argument in
   [CO1_MARGIN_CONTINUITY.md](CO1_MARGIN_CONTINUITY.md).

The hostile replay is recorded separately in
[HOSTILE_COUNTERMECHANISM.md](HOSTILE_COUNTERMECHANISM.md).  Repository
serialization is checked by parsing [STATE_DELTA.json](STATE_DELTA.json)
with the standard JSON module and by the mandated policy unit tests.  Since
there is no computational proof object, the authority's conditional
certificate directory is not created.

## Proof firewall

- No collision fact is used to construct or recognize the PRE-N2 pair.
- No alternate outer-wall trace is used as a membership datum.
- No Herglotz wave, arbitrary boundary datum, or altered frequency appears.
- No generic simplicity or codimension slogan replaces (H.12).
- No norm-resolvent slogan replaces the fixed-annulus bounds (B.3b)--(B.3c).
- No finite residual replaces the exact analytic equation (M.13).
- No principal-symbol/index slogan replaces the complete fixed-domain
  transparent-boundary derivation (C.6a)--(C.10).
- The G-001--G-004 bridge is consumed as a dependency and is not re-proved.

The detailed calculations and the hostile audit are distributed among the
other ten exact artifacts in this directory.
