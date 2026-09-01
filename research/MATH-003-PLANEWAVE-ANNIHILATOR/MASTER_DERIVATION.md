# Master derivation — singleton plane-wave annihilator campaign

## 1. Contract and normalization

Fix a nonempty bounded sound-soft obstacle \(D\subset\mathbb R^3\), a
connected exterior \(X_D\), \(k>0\), and \(d\in\mathbb S^2\).  The physical
coefficient-one field is
\[
p_d(x)=e^{ikd\cdot x},\qquad
u=p_d+u^s,\qquad
u|_{\partial D}=0,
\]
with
\[
u^s(x)=\frac{e^{ikr}}r
\big(f(\widehat x)+O(r^{-1})\big).
\tag{M.1}
\]
The normal \(\nu_D\) points from \(D\) into \(X_D\), and
\(q_D=\partial_{\nu_D}u\).  For the interior pocket Green identities, a
proposed closed regular zero wall is written \(\Sigma=\partial G\) with the
source-free fill-in \(\overline G\Subset X_D\); \(\nu_G\) points out of \(G\)
and \(q=\partial_{\nu_G}u\).  A separated candidate surface that encloses
\(D\) remains allowed in Lane C, but its shell Green formula has an
additional \(\partial D\) boundary and is not an isolated-pocket identity.

For real \(b\in\mathbb R^3\), define the common scalar annihilator
\[
D_b=b\cdot\nabla-ik(b\cdot d).
\tag{M.2}
\]
Then \(D_d=L_d\), \(D_a=L_a\) for \(a\perp d\), and the three Cartesian
components of \(P_du=(\nabla-ikd)u\) are \(D_{e_j}u\).

The four mathematical derivation/model lanes and the independent Lane E
primary-source audit were developed against the frozen predecessor record
before this synthesis.  No numerical residual, finite jet, or
computer-assisted certificate is used.

## 2. Predecessor gate

The mandatory overlap audit gives the following exact classification.

- ROUND009 already contains the pocket translation Ward identity, the
  translation/rotation/Pohozaev family, and the plane-wave radiation-force
  cone.
- ROUND024 contains the base Dirichlet Hessian wall jet and the exact
  concentric physical phase-crossing transfer, but no general phase sign.
- ROUND026 contains the real single-layer radiation Gramian and separates
  its positivity from the coefficient-one cross-wall gate.
- MATH-001 supplies D1 (no fixed real-line wall phase) and the unavailable
  frequency-jet identity.
- MATH-002 supplies the stress traction and explicit conditional
  corollaries C1--C5; its Herglotz pocket is not singleton incidence.
- ROUND027, additionally audited because it is directly load-bearing,
  already proves Poisson descent, \(T\ker V=0\), and the coefficient-one
  Schur residual/atomic-separator formulation.

The exact candidate-by-candidate table and primary-source cards are in
`PRIOR_OVERLAP_AND_ART.md`.  In particular, the annihilator is the negative
constant-translation shape derivative.  Its Gramian is therefore measured,
frozen translation-response content, not an independent observable.

## 3. Exact annihilation and radiation

Since \(D_b\) has constant coefficients,
\[
[\Delta+k^2,D_b]=0,\qquad D_bp_d=0.
\tag{M.3}
\]
Thus \(v_b=D_bu=D_bu^s\) is outgoing and
\[
\boxed{
(D_bu)^\infty(\widehat x)
=ik\,b\cdot(\widehat x-d)f(\widehat x).
}
\tag{M.4}
\]
Consequently
\[
(P_du)^\infty=ik(\widehat x-d)f,\qquad
(L_du)^\infty=ik(\widehat x\cdot d-1)f,
\tag{M.5}
\]
and
\[
\mathcal G_{\rm ann}
=k^2\int_{\mathbb S^2}
(\widehat x-d)(\widehat x-d)^T|f|^2\,dS
\tag{M.6}
\]
is positive definite for a nonzero physical far field.  For the vector
annihilator,
\[
\boxed{
\|P_du^\infty\|_2^2
=2k^2\int_{\mathbb S^2}(1-\widehat x\cdot d)|f|^2\,dS
=-2d\cdot P_D.
}
\tag{M.7}
\]
The factor \(\widehat x-d\) vanishes at the forward point.  This automatic
pointwise zero has no unique-continuation content; only a zero weighted
\(L^2\) norm would force \(f=0\).

Translation covariance gives
\[
\left.\frac{d}{dt}f_{D+tb}(\widehat x)\right|_{t=0}
=ik\,b\cdot(d-\widehat x)f(\widehat x)
=-(D_bu)^\infty(\widehat x).
\tag{M.8}
\]
The boundary value of the shape derivative is
\(-b\cdot\nu_D\,q_D=-D_bu|_{\partial D}\), so exterior uniqueness identifies
the full shape derivative with \(-D_bu\).  Equations (M.4)--(M.7) are a
translation compiler for frozen ROUND009 content.

## 4. Complete regular-wall jet and flux

Use
\[
B\tau=\nabla_\tau\nu,\qquad
\mathrm{II}(\tau,\eta)=\langle B\tau,\eta\rangle,\qquad
H=\operatorname{tr}B,
\tag{M.9}
\]
so an outward sphere has positive curvature.  On a \(C^2\) zero wall,
\[
\nabla u=q\nu,\qquad
\partial_\nu^2u=-Hq,\qquad
\nabla^2u(\tau,\eta)=q\,\mathrm{II}(\tau,\eta).
\tag{M.10}
\]
Writing \(\gamma_b=b\cdot\nu\) and
\(b_T=b-\gamma_b\nu\), the full first Cauchy jet is
\[
\boxed{
\begin{aligned}
D_bu&=\gamma_bq,\\
\nabla_\Sigma(D_bu)&=\gamma_b\nabla_\Sigma q+qBb_T,\\
\partial_\nu(D_bu)
&=b_T\cdot\nabla_\Sigma q-H\gamma_bq-ik(b\cdot d)q.
\end{aligned}}
\tag{M.11}
\]
For \(W=P_du\),
\[
\boxed{
W=q\nu,\qquad
D_\tau W=(\tau q)\nu+qB\tau,\qquad
\partial_\nu W=\nabla_\Sigma q-Hq\nu-ikqd.
}
\tag{M.12}
\]

The complex phase cannot be discarded.  With
\[
j_q=\operatorname{Im}(\overline q\,\nabla_\Sigma q),
\tag{M.13}
\]
one obtains
\[
\boxed{
\operatorname{Im}
\big(\overline{D_bu}\,\partial_\nu D_bu\big)
=\gamma_b\,b_T\cdot j_q
-k(b\cdot d)\gamma_b|q|^2.
}
\tag{M.14}
\]
Polarization over \(b,c\), followed by Green's identity with the exterior
inner-boundary orientation, gives
\[
\boxed{
\int_{\partial D}\mathcal J(b,c)\,dS
=k^3\int_{\mathbb S^2}
[b\cdot(\widehat x-d)]
[c\cdot(\widehat x-d)]|f|^2\,dS.
}
\tag{M.15}
\]
For a closed pocket wall with \(\overline G\Subset X_D\),
\[
\boxed{\int_\Sigma\mathcal J(b,c)\,dS=0.}
\tag{M.16}
\]
Summing \(b=e_j\) cancels \(j_q\), leaving
\[
\int_\Sigma(d\cdot\nu_G)|q|^2\,dS=0,
\qquad
-\int_{\partial D}(d\cdot\nu_D)|q_D|^2\,dS
=\|P_du^\infty\|_2^2.
\tag{M.17}
\]
These are exactly the frozen translation Ward and axial force identities
for an isolated source-free pocket and the obstacle.  If a zero wall
\(\Sigma=\partial G\) instead strictly encloses \(D\), Green's identity on
\(G\setminus\overline D\) gives
\[
\int_\Sigma\mathcal J(b,c)\,dS
=\int_{\partial D}\mathcal J(b,c)\,dS,
\tag{M.17N}
\]
with physical normals; for general topology the oriented sum over every
boundary component vanishes.  The nested outer matrix is therefore
positive, not zero, but this integrated equality controls neither the local
phase current nor the affine target.

The real scalar identity is
\[
\boxed{
\operatorname{Re}\int_\Sigma
\overline{D_bu}\,\partial_\nu D_bu\,dS
=-\frac12\int_\Sigma
\left[\mathrm{II}(b_T,b_T)+H\gamma_b^2\right]|q|^2\,dS.
}
\tag{M.18}
\]
Strict convexity signs the boundary expression, but its interior partner
\(\int_G(|\nabla D_bu|^2-k^2|D_bu|^2)\) is indefinite at a Dirichlet
eigenfrequency.  Star-shapedness controls a dilation multiplier rather than
\(d\cdot\nu\); graph patches have edge terms; nesting changes orientations
but supplies no phase sign.  The exact componentwise stress calculation in
Lane B likewise retains \(j_q\).

## 5. Simultaneous affine trace and exact dual

Let \(\Gamma=\partial D\) and let \(\Gamma,\Sigma\) be separated \(C^2\)
surfaces.  With the outgoing fundamental solution, define
\[
B^+q=(V_{\Gamma\Gamma}^+q,V_{\Sigma\Gamma}^+q).
\tag{M.19}
\]
The physical representation \(u=p_d-S_\Gamma^+q_D\) gives
\[
V_{\Gamma\Gamma}^+q_D=p_d|_\Gamma,\qquad
u|_\Sigma=p_d|_\Sigma-V_{\Sigma\Gamma}^+q_D.
\tag{M.20}
\]
Hence a regular zero wall is exactly the coefficient-one membership
\[
(p_d|_\Gamma,p_d|_\Sigma)\in\operatorname{Ran}B^+.
\tag{M.21}
\]

Put \(V=V_{\Gamma\Gamma}^+\), \(T=V_{\Sigma\Gamma}^+\), and
\(N=\ker V\).  Exterior Dirichlet uniqueness proves
\[
\boxed{TN=0.}
\tag{M.22}
\]
Thus resonance cannot tune the cross trace.  On the quotient,
\(K=\overline T\,\overline V^{-1}\), and
\[
\boxed{
\operatorname{Ran}B^+
=\{(f,Kf):f\in\operatorname{Ran}V\},
}
\tag{M.23}
\]
a closed graph.  This is the frozen ROUND027 Poisson/Schur gate.

For the no-conjugation transpose, a kernel pair \((\alpha,\beta)\) produces
the combined outgoing potential
\[
Z^+=S_\Gamma^+\alpha+S_\Sigma^+\beta,
\qquad Z^+|_\Gamma=0,
\tag{M.24}
\]
and
\[
[\alpha,p_d]_\Gamma+[\beta,p_d]_\Sigma
=4\pi Z^{+,\infty}(-d).
\tag{M.25}
\]
Equivalently, the Hilbert anti-dual uses the incoming fundamental solution
and
\[
\langle p_d,\alpha\rangle_\Gamma+
\langle p_d,\beta\rangle_\Sigma
=4\pi\overline{Z^{-,\infty}(-d)}.
\tag{M.26}
\]
Therefore
\[
\boxed{
(p_d|_\Gamma,p_d|_\Sigma)\notin\operatorname{Ran}B^+
\iff
\exists Z^-\in\mathcal Z^-_{\Gamma,\Sigma}
\text{ with }Z^{-,\infty}(-d)\ne0.
}
\tag{M.27}
\]
The source on \(\Sigma\) prevents continuation through that surface.

The annihilated physical field is not an adjoint-kernel field:
\[
D_bu|_\Gamma=(b\cdot\nu_D)q_D\ne0
\tag{M.28}
\]
in general.  At the required sample,
\[
(P_du)^\infty(-d)=-2ikd\,f(-d),\quad
(L_du)^\infty(-d)=-2ikf(-d),\quad
(L_au)^\infty(-d)=0.
\tag{M.29}
\]
The optical theorem controls the forward value \(f(d)\), not \(f(-d)\).
More fundamentally, \(\mathcal G_{\rm ann}\) is a full-aperture quadratic
norm of physical translation derivatives, whereas (M.27) asks for one
linear fixed-direction sample of a different combined field.

An exact concentric spherical-harmonic adjoint mode with azimuthal number
\(m\ne0\) has nonzero far-field norm but vanishes at \(\pm d\).  Thus
positive Gramian norm does not imply the required sample.  This test rejects
the proposed inference, not the physical pocket problem.

## 6. Exact-model pressure test

Four model classes isolate the logical gates.

1. The MATH-002 ball--annulus Herglotz eigenfield has a smooth
   \(H_0^1\) pocket, but its spherical zero walls are regular only on the
   patches where \(Y_{\ell m}\ne0\); the conormal derivative vanishes on the
   angular nodal set.  Moreover, \(D_bh\) remains an entire
   generalized-incidence field and is not outgoing.  It is not a matched
   singleton countermodel.
2. The exact physical sound-soft sphere has coefficient-one incidence and
   verifies all constants, but frozen partial-wave asymptotics exclude a
   second concentric spherical zero wall.
3. Cylinder and smooth torus Dirichlet eigenfields realize complex
   phase-current cancellation without physical exterior provenance.
4. A finite-rank positive Gramian with surjective affine operator refutes
   only the abstract claim “positive Gramian implies range exclusion.”

No exact coefficient-one physical pocket and no matched annihilator
countermodel is constructed.

## 7. First unproved implication

Define
\[
\mathcal Z^-_{\Gamma,\Sigma}
=\left\{
S_\Gamma^-\alpha+S_\Sigma^-\beta:
V_{\Gamma\Gamma}^-\alpha+
V_{\Gamma\Sigma}^-\beta=0
\right\}.
\tag{M.30}
\]
The first unsupported step is
\[
\boxed{
\Sigma\text{ is an admissible distinct separated regular candidate surface}
\Longrightarrow
\exists Z^-\in\mathcal Z^-_{\Gamma,\Sigma}
\text{ with }Z^{-,\infty}(-d)\ne0.
}
\tag{M.31}
\]
Here “candidate” does not assume \(u|_\Sigma=0\); the conclusion would prove
that such a surface cannot be a second zero wall.  This is precisely the
general coefficient-one affine range exclusion.  It would require a new
two-surface observability/intertwining theorem; none of the frozen Ward,
force, Gramian, phase-crossing, stress, or frequency-jet records proves it.

## 8. Outcome adjudication

Exactly one Issue #13 outcome is selected:

```text
FINAL_OUTCOME = PLANEWAVE_ANNIHILATOR_ROUTE_REDUCES_TO_FROZEN_WARD_GRAMIAN
VERDICT = CHECKPOINT
NEW_THEOREMS = NONE
NEW_EXPLICIT_COROLLARIES = NONE
```

- `UA_GLOBAL_001_PROVED` is rejected at (M.31).
- `UA_GLOBAL_001_REFUTED_BY_EXACT_PHYSICAL_POCKET` is rejected because no
  exact coefficient-one physical pocket was constructed.
- `NEW_SCOPED_ANNIHILATOR_THEOREM_WITH_EXACT_BLOCKER` is rejected because all
  proved annihilator formulas are frozen, standard corollaries, or
  repackagings.
- `PLANEWAVE_ANNIHILATOR_ROUTE_REFUTED_BY_EXACT_MATCHED_COUNTERMODEL` is
  rejected because every countertest fails a load-bearing physical
  hypothesis.
- `CHECKPOINT_NO_NEW_THEOREM` is too weak: the sharper required outcome is
  the demonstrated reduction to the frozen translation Ward/Gramian route.

The theorem remains open.  No Rethlas handoff is required: the blocker is a
new analytic implication rather than an exact deterministic certificate.

## 9. Regularity and reproducibility firewall

Classical curvature and surface formulas are asserted only for regular
\(C^2\) walls; isolated-pocket Green identities additionally require
\(\overline G\Subset X_D\).  A surface enclosing \(D\) uses the shell balance
(M.17N).  Second normal jets require the extra regularity stated in Lane B.
Exposed patches retain edge terms.  Touching surfaces lose off-diagonal
smoothing.  Merely capacitary pockets retain only the frozen weak
\(H_0^1\) formulation.

This campaign is reproducible by checking, in order:

1. (M.3)--(M.8) directly from the far-field expansion and translation
   covariance;
2. (M.10)--(M.18) from the Dirichlet jet and Green identities with the
   stated normals;
3. (M.19)--(M.27) on the Fredholm quotient, never using an unconditional
   inverse at resonance;
4. each exact model against the load-bearing singleton, outgoing, and
   coefficient-one hypotheses;
5. the candidate table and primary-source scope map in
   `PRIOR_OVERLAP_AND_ART.md`.

No code or numerical computation underwrites a claim, so no source program,
raw log, archive, or computational checksum is part of the output contract.
