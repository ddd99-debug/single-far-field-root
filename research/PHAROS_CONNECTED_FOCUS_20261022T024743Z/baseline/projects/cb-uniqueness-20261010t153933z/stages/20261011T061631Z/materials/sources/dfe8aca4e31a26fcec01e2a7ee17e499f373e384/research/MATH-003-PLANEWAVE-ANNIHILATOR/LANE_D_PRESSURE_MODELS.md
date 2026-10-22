# Lane D — exact pressure models and route separation

## Isolated remit and verdict

This lane tests proposed sign, coercivity, and affine-range inferences against
exact models.  It does not use a residual, a truncated numerical solve, or a
finite jet as an existence claim.

```text
LANE_D_VERDICT = CHECKPOINT
EXACT_COEFFICIENT_ONE_POCKET_CONSTRUCTED = FALSE
MATCHED_ANNIHILATOR_COUNTERMODEL_CONSTRUCTED = FALSE
```

The exact tests separate four logically different objects:

1. a generalized-incidence Helmholtz pocket;
2. a physical coefficient-one scattering field with no pocket;
3. an interior Dirichlet eigenfield with no physical exterior provenance;
4. a finite-dimensional model used only to refute an abstract inference.

Conflating any two of them would invalidate the route audit.

## D1 — the MATH-002 Herglotz ball–annulus model

Let \(\ell\geq1\), \(1\leq |m|\leq\ell\), let
\(\alpha<\beta\) be consecutive positive zeros of \(j_\ell\), and put

\[
D=B_{\alpha/k}(0),\qquad
G=B_{\beta/k}(0)\setminus\overline{B_{\alpha/k}(0)},\qquad
h(x)=j_\ell(k|x|)Y_\ell^m(\widehat x).
\]

MATH-002 proves exactly that \(h\) is an entire Herglotz incident field, that
\(h=0\) on \(\partial D\cup\partial G\), and that
\(0\ne h|_G\in H_0^1(G)\).  The two boundary spheres are geometrically
smooth, but
\[
\partial_\nu h=k\,j_\ell'(kr)Y_\ell^m(\widehat x)
\]
vanishes on the angular nodal set.  They are therefore not globally regular
level-set walls when regularity includes \(q\ne0\); their regular patches are
the patches with \(Y_\ell^m\ne0\).  The spherical spectrum is
\((4\pi i^\ell)^{-1}Y_\ell^m\), not the singleton \(\delta_d\).

For the present direction \(d\),

\[
P_dh=(\nabla-ikd)h,\qquad
L_dh=(d\cdot\nabla-ik)h
\]

are generally nonzero entire Herglotz fields.  They are not outgoing fields:
the step \(P_dp_d=0\), which removes the unique incoming plane wave from a
physical total field, has no analogue for \(h\).  Consequently they have no
Sommerfeld far field to which the outgoing flux formula can be applied.

On either smooth zero sphere the local trace identities still hold,

\[
P_dh=q\nu,\qquad L_dh=(d\cdot\nu)q,
\]

because these identities use only \(h=0\); they are regular-wall identities
only away from the angular nodal set.  Thus the model passes the smooth
trace algebra and regular-patch jet algebra but fails both global regularity
and the load-bearing singleton/outgoing gate.  It cannot refute either the
annihilator identity for a physical plane wave or a coefficient-one affine
separator.  It continues to refute only the frozen pure-current/Radon plus
homogeneous-kernel subroute.

## D2 — exact physical scattering by a sound-soft sphere

Let \(D=B_R(0)\), \(z=kR\), and let \(\gamma\) be the angle between
\(\widehat x\) and \(d\).  With \(h_\ell^{(1)}\) the spherical outgoing Hankel
function, the exact total field is

\[
u(r,\gamma)=\sum_{\ell=0}^{\infty}i^\ell(2\ell+1)
\left[
j_\ell(kr)-\frac{j_\ell(z)}{h_\ell^{(1)}(z)}
h_\ell^{(1)}(kr)
\right]P_\ell(\cos\gamma).
\tag{D2.1}
\]

The series and its derivatives converge normally away from the sphere.  Under
\(u^s=e^{ikr}f(\widehat x)/r+O(r^{-2})\),

\[
f(\widehat x)
=\frac{i}{k}\sum_{\ell=0}^{\infty}(2\ell+1)
\frac{j_\ell(z)}{h_\ell^{(1)}(z)}
P_\ell(\widehat x\cdot d).
\tag{D2.2}
\]

The Wronskian
\(j_\ell h_\ell^{(1)\prime}-j_\ell'h_\ell^{(1)}=i/z^2\)
gives the exact physical Neumann trace

\[
q(\gamma)
=-\frac{ik}{z^2}\sum_{\ell=0}^{\infty}
\frac{i^\ell(2\ell+1)}{h_\ell^{(1)}(z)}
P_\ell(\cos\gamma).
\tag{D2.3}
\]

Applying a constant-coefficient annihilator term by term yields

\[
(D_bu)^\infty(\widehat x)
=ik\,b\cdot(\widehat x-d)f(\widehat x).
\tag{D2.4}
\]

Hence every weighted radiation norm in Lane A is positive for \(b\ne0\), and
the boundary-flux identities in Lane B hold exactly.  Nevertheless:

- \(d\cdot\nu=\cos\gamma\) changes sign even though the sphere is strictly
  convex and star-shaped;
- the phase-current term
  \(\operatorname{Im}(\overline q\,\nabla_\Sigma q)\) cannot be deleted from
  a scalar annihilator flux;
- positivity of (D2.4) supplies no second zero wall.

The exact partial-wave comparison already audited in MATH-001 shows that a
second *concentric* zero sphere would require the same Bessel/Hankel ratio at
two radii for every \(\ell\); the large-order asymptotics force the radii to
coincide.  This is a frozen spherical exclusion, not a new consequence of
the annihilator.  The sphere therefore verifies the new notation and
constants but supplies neither a pocket nor a route refutation.

## D3 — exact cylinder and toroidal eigenfields

### Finite circular cylinder

On the finite cylinder

\[
C=\{(r,\varphi,z):0<r<R,\ 0<z<L\},
\]

choose a zero \(\zeta_{m,s}\) of \(J_m\) and an integer \(n\geq1\).  The
function

\[
v(r,\varphi,z)
=J_m(\zeta_{m,s}r/R)e^{im\varphi}\sin(n\pi z/L)
\]

is an exact Dirichlet eigenfield when
\[
k^2=(\zeta_{m,s}/R)^2+(n\pi/L)^2.
\]
For \(m\ne0\), its conormal phase rotates with \(\varphi\).  It satisfies the
interior annihilator flux identities, including all phase-current
cancellations.  The rim is not \(C^2\), and the field is neither a
coefficient-one physical total field nor an outgoing field.

### Smooth solid torus

Let \(T\) be a smooth solid torus of revolution.  Rotational invariance
decomposes its Dirichlet Laplacian into exact integer angular sectors.  For
any sector \(m\ne0\), an eigenfunction has the exact form

\[
v(\rho,z,\varphi)=\psi_m(\rho,z)e^{im\varphi},
\]

with real meridional eigenfunction \(\psi_m\).  Its regular-wall Neumann trace
has the same \(e^{im\varphi}\) phase twisting.  This smooth nonconvex model
again passes local jets and interior Green identities but lacks singleton
incidence and exterior radiation.

These two models prove that complex wall phase, curvature terms, and the
zero interior annihilator flux are mutually compatible.  They cannot be
promoted to physical pockets.

## D4 — finite-rank route-separation model

Let \(X=Y=\mathbb C^2\), \(B=I\), and let the proposed “radiation” operator be
\[
A_\varepsilon=\operatorname{diag}(1,\varepsilon),\qquad\varepsilon>0.
\]
Then \(A_\varepsilon^*A_\varepsilon>0\), while every target \(y\in Y\) belongs
to \(\operatorname{Ran}B\).  Thus positivity—even strict positivity—of a
quadratic Gramian does not imply affine nonmembership in the range of an
unrelated linear operator.

This is not a Euclidean scattering model.  Its only legitimate conclusion is
that a proof needs an explicit intertwining relation between the annihilator
Gramian and \(\ker B^*\); positivity alone is logically insufficient.

## D5 — attempts at an exact coefficient-one construction

Four exact construction plans were checked.

1. **Concentric sphere.**  Equations (D2.1)–(D2.3) contain all angular orders
   forced by one plane wave.  A common second radial zero is excluded by the
   frozen large-order comparison.
2. **Replace the plane wave by one spherical harmonic.**  This gives D1 and
   an exact pocket, but changes \(\delta_d\) to an \(L^2\) Herglotz density.
3. **Prescribe a source on the proposed wall.**  This can force a compact
   nodal field, but the source is then on \(\Sigma\), not on \(\partial D\).
   Continuing through that source wall is forbidden.
4. **Solve only finitely many partial waves or jets.**  Any finite match
   leaves the infinitely many plane-wave coefficients uncontrolled and is
   neither a theorem nor a counterexample.

No exact physical pocket and no matched annihilator countermodel results.

## Model ledger

| Model | exact PDE | coefficient-one \(p_d\) | annihilated field outgoing | regular pocket | affine physical trace | legitimate use |
|---|---:|---:|---:|---:|---:|---|
| complex Herglotz ball–annulus | yes | no | no | smooth \(H_0^1\) pocket; regular only off the angular nodal set | no | refutes only generalized-incidence homogeneous route |
| physical sound-soft sphere | yes | yes | yes | no | yes on \(\partial D\) | checks constants and frozen spherical exclusion |
| finite cylinder eigenfield | yes | no | no | interior only | no | tests phase and flux; rim not \(C^2\) |
| toroidal eigenfield | yes | no | no | interior only | no | tests phase and nonconvex geometry |
| finite-rank matrix | algebra only | no | no | no | arbitrary | refutes Gramian-only logic |

## First unproved implication

\[
\boxed{
\begin{gathered}
V_{DD}^+q_D=p_d|_{\partial D},\\
(D_bu)^\infty=ik\,b\cdot(\widehat x-d)f
\quad\text{for all }b
\end{gathered}
\Longrightarrow
(p_d|_{\partial D},p_d|_\Sigma)
\notin\operatorname{Ran}B_{(D,\Sigma)},
}
\]
equivalently the existence of
\((\lambda,\mu)\in\ker B_{(D,\Sigma)}^*\) separating that target, for every
admissible distinct separated regular candidate surface \(\Sigma\).

Every exact model above either fails a load-bearing hypothesis or verifies
only the antecedent identities without an affine exclusion.  The implication
remains unproved, not false.
