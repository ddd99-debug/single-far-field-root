# Lane A — exact annihilator and far-field calculus

## Isolated setup

Let \(D\subset\mathbb R^3\) be a nonempty bounded smooth sound-soft obstacle
with connected exterior \(X_D\).  Fix \(k>0\), \(d\in\mathbb S^2\), and

\[
p_d(x)=e^{ikd\cdot x},\qquad
u=p_d+u^s,\qquad u|_{\partial D}=0,
\]

where
\[
u^s(x)=\frac{e^{ikr}}r\left(f(\widehat x)+O(r^{-1})\right),
\qquad r=|x|,\quad \widehat x=x/r.
\tag{A.1}
\]

The far-field convention is exactly the frozen convention.  The normal
\(\nu_D\) points from \(D\) into \(X_D\), and
\(q_D=\partial_{\nu_D}u\).  For a real constant vector \(b\), set

\[
D_b=b\cdot\nabla-ik(b\cdot d).
\tag{A.2}
\]

Thus \(D_d=L_d\), \(D_a=L_a\) when \(a\perp d\), and the vector \(P_du\)
has components \(D_{e_j}u\).

```text
LANE_A_VERDICT = CHECKPOINT
LANE_A_NOVELTY = COROLLARY_OR_REPACKAGING
```

## A1 — Helmholtz equation and radiation

Because \(D_b\) has constant coefficients,
\[
[\Delta+k^2,D_b]=0.
\]
Moreover,
\[
D_bp_d
=\big(ik\,b\cdot d-ik\,b\cdot d\big)p_d=0.
\]
Consequently
\[
v_b:=D_bu=D_bu^s
\]
solves \((\Delta+k^2)v_b=0\) in \(X_D\) and is outgoing.  Componentwise this
proves the same statements for \(P_du,L_du,L_au\).

This conclusion is singleton-specific: applying \(D_b\) to a general
Herglotz incident field does not remove its incoming part.

## A2 — exact far fields and weighted norms

Differentiating (A.1), uniformly with one angular derivative, gives
\[
\nabla u^s
=\frac{e^{ikr}}r\left(ik\widehat x\,f(\widehat x)+O(r^{-1})\right).
\]
Therefore
\[
\boxed{
(D_bu)^\infty(\widehat x)
=ik\,b\cdot(\widehat x-d)f(\widehat x).
}
\tag{A.3}
\]
In particular,
\[
\boxed{
(P_du)^\infty=ik(\widehat x-d)f,
\qquad
(L_du)^\infty=ik(\widehat x\cdot d-1)f,
}
\tag{A.4}
\]
and, for \(a\perp d\),
\[
(L_au)^\infty=ik(a\cdot\widehat x)f.
\tag{A.5}
\]

The exact scalar norm is
\[
\boxed{
\|(D_bu)^\infty\|_2^2
=k^2\int_{\mathbb S^2}
|b\cdot(\widehat x-d)|^2|f(\widehat x)|^2\,dS.
}
\tag{A.6}
\]
For an orthonormal frame \((d,a_1,a_2)\),
\[
\|P_du^\infty\|_2^2
=\|L_du^\infty\|_2^2
+\sum_{\ell=1}^2\|L_{a_\ell}u^\infty\|_2^2,
\tag{A.7}
\]
where
\[
\|L_du^\infty\|_2^2
=k^2\int(1-\widehat x\cdot d)^2|f|^2,
\]
\[
\sum_{\ell=1}^2\|L_{a_\ell}u^\infty\|_2^2
=k^2\int\big(1-(\widehat x\cdot d)^2\big)|f|^2.
\tag{A.8}
\]

Define the real symmetric translation Gramian
\[
\boxed{
\mathcal G_{\rm ann}
=k^2\int_{\mathbb S^2}
(\widehat x-d)(\widehat x-d)^T|f(\widehat x)|^2\,dS.
}
\tag{A.9}
\]
Then \(b^T\mathcal G_{\rm ann}b=\|(D_bu)^\infty\|_2^2\).
For every \(b\ne0\), the zero set of
\(\widehat x\mapsto b\cdot(\widehat x-d)\) has surface measure zero.
Since a nonempty sound-soft obstacle has \(f\not\equiv0\), (A.9) is positive
definite for each fixed physical scattering problem.

This does **not** permit a pointwise forward-direction inference.  Every
annihilator weight vanishes at \(\widehat x=d\); that single automatic zero
says nothing about \(f(d)\) or the field.  Only vanishing of the complete
weighted \(L^2\) norm implies \(f=0\) a.e. and then, by Rellich, \(u^s=0\).

## A3 — exact trace and normal jet on a regular zero wall

Let \(\Sigma\Subset X_D\) be an oriented \(C^2\) zero wall of \(u\), with
unit normal \(\nu\), and put \(q=\partial_\nu u\).  Write
\[
\alpha_b=b\cdot\nu,\qquad b_T=b-\alpha_b\nu.
\]
With
\[
\mathrm{II}(\tau,\eta)=\langle\nabla_\tau\nu,\eta\rangle,
\qquad H=\operatorname{tr}_\Sigma\mathrm{II},
\tag{A.10}
\]
a sphere with outward normal has positive \(\mathrm{II}\) and \(H\).
Since \(u=0\),
\[
\nabla u=q\nu,\qquad
\partial_\nu^2u=-Hq,\qquad
\nabla^2u(\tau,\eta)=q\,\mathrm{II}(\tau,\eta).
\tag{A.11}
\]
It follows that
\[
\boxed{
D_bu=\alpha_bq,
\qquad
\partial_\nu(D_bu)
=b_T\cdot\nabla_\Sigma q-H\alpha_bq-ik(b\cdot d)q.
}
\tag{A.12}
\]
In vector form,
\[
\boxed{
P_du=q\nu,\qquad
\partial_\nu(P_du)=\nabla_\Sigma q-Hq\nu-ikdq.
}
\tag{A.13}
\]
Taking \(b=d\) or \(b=a\perp d\) gives the required \(L_d,L_a\) traces.
The full tangential jet, including the second fundamental form, is recorded
in Lane B.

The same formulas hold on \(\partial D\) with \(\nu=\nu_D,q=q_D\).

## A4 — Green identity with all orientations and constants

Put
\[
j_q:=\operatorname{Im}(\overline q\,\nabla_\Sigma q).
\]
From (A.12),
\[
\boxed{
J_b:=
\operatorname{Im}\!\left(
\overline{D_bu}\,\partial_\nu D_bu
\right)
=\alpha_b\,b_T\cdot j_q
-k(b\cdot d)\alpha_b|q|^2.
}
\tag{A.14}
\]
The curvature term is real and therefore absent from (A.14).

For real \(b,c\), real polarization gives
\[
\begin{aligned}
J_{b,c}
=\frac12\{&
\alpha_b\,c_T\cdot j_q
+\alpha_c\,b_T\cdot j_q\\
&-k[(c\cdot d)\alpha_b+(b\cdot d)\alpha_c]|q|^2\}.
\end{aligned}
\tag{A.15}
\]

### Exterior obstacle orientation

Apply Green's identity in \(B_R\setminus\overline D\).  The outward normal of
that truncated exterior is \(-\nu_D\) on \(\partial D\) and \(+\widehat x\)
on \(\partial B_R\).  The far-field limit is
\[
\lim_{R\to\infty}
\operatorname{Im}\int_{\partial B_R}
\overline{v_b}\,\partial_rv_b\,dS
=k\|(D_bu)^\infty\|_2^2.
\]
Hence
\[
\boxed{
\int_{\partial D}J_b\,dS
=k\|(D_bu)^\infty\|_2^2,
}
\tag{A.16}
\]
and
\[
\boxed{
\int_{\partial D}J_{b,c}\,dS
=k\,b^T\mathcal G_{\rm ann}c.
}
\tag{A.17}
\]

Equivalently, with
\(\operatorname{sym}(a\otimes b)=(a\otimes b+b\otimes a)/2\),
\[
\boxed{
\int_{\partial D}
\left[
\operatorname{sym}(\nu_D\otimes j_{q_D})
-k|q_D|^2\operatorname{sym}(\nu_D\otimes d)
\right]dS
=k^3\int_{\mathbb S^2}
(\widehat x-d)\otimes(\widehat x-d)|f|^2\,dS.
}
\tag{A.18}
\]

### Closed pocket orientation

If \(\Sigma=\partial G\) is a closed \(C^2\) wall,
\(\overline G\Subset X_D\), and \(\nu=\nu_G\) points out of \(G\), ordinary
interior Green identity gives
\[
\boxed{
\int_\Sigma J_b\,dS=0,\qquad
\int_\Sigma J_{b,c}\,dS=0.
}
\tag{A.19}
\]
Thus the same phase-current matrix that equals the positive translation
Gramian on the obstacle is exactly zero on an isolated source-free pocket
wall.

If instead \(\Sigma=\partial G\) strictly encloses \(D\), so the source-free
domain is the shell \(G\setminus\overline D\), Green's identity has both
boundary components.  With \(\nu_G\) on the outer wall and \(\nu_D\) on the
obstacle,
\[
\boxed{
\int_\Sigma J_{b,c}\,dS-\int_{\partial D}J_{b,c}\,dS=0.
}
\tag{A.19N}
\]
The outer-wall matrix then equals the positive obstacle matrix (A.18),
rather than zero.  With more boundary components, the oriented sum over
every component is zero.  These integrated balances transfer no pointwise
sign for \(q\) and still supply no affine range separator.

### Vector trace and the frozen axial force cone

Sum (A.14) over \(b=e_1,e_2,e_3\).  Since
\[
\sum_j\nu_j(e_j-\nu_j\nu)=0,
\]
the phase-current term cancels:
\[
\sum_jJ_{e_j}=-k(d\cdot\nu)|q|^2.
\tag{A.20}
\]
Therefore
\[
\boxed{
\|P_du^\infty\|_2^2
=-\int_{\partial D}(d\cdot\nu_D)|q_D|^2\,dS
=-2d\cdot P_D,
}
\tag{A.21}
\]
where
\[
P_D=\frac12\int_{\partial D}|q_D|^2\nu_D\,dS
=k^2\int_{\mathbb S^2}(\widehat x-d)|f|^2\,dS.
\]
On an isolated regular pocket
\(\Sigma=\partial G,\overline G\Subset X_D\),
\[
\boxed{
\int_\Sigma(d\cdot\nu_G)|q|^2\,dS=0.
}
\tag{A.22}
\]
For a strictly nested outer wall, (A.19N) instead gives
\[
\boxed{
-\int_\Sigma(d\cdot\nu_G)|q|^2\,dS
=\|P_du^\infty\|_2^2=-2d\cdot P_D>0.
}
\tag{A.22N}
\]
Equations (A.21), (A.22), and (A.22N) are exactly the axial \(d\)-component
of the frozen ROUND009 force/translation Ward family in the obstacle,
isolated-pocket, and nested-shell topologies.

## A5 — real Green/Rellich boundary term

The real part of (A.12) is
\[
\operatorname{Re}\left(
\overline{D_bu}\,\partial_\nu D_bu
\right)
=\frac{\alpha_b}{2}b_T\cdot\nabla_\Sigma|q|^2
-H\alpha_b^2|q|^2.
\tag{A.23}
\]
For a closed wall,
\[
\operatorname{div}_\Sigma(\alpha_bb_T)
=\mathrm{II}(b_T,b_T)-H\alpha_b^2.
\]
Surface integration by parts yields
\[
\boxed{
\operatorname{Re}\int_\Sigma
\overline{D_bu}\,\partial_\nu D_bu\,dS
=-\frac12\int_\Sigma
\big[\mathrm{II}(b_T,b_T)+H\alpha_b^2\big]|q|^2\,dS.
}
\tag{A.24}
\]
When \(\Sigma=\partial G\) and \(\overline G\Subset X_D\), this equals
\(\int_G(|\nabla D_bu|^2-k^2|D_bu|^2)\), an indefinite Helmholtz energy.
Thus convexity can sign the boundary term but does not give a contradiction
at an eigenfrequency.

## A6 — translation-shape identification

Translate the obstacle to \(D_t=D+tb\), keeping the laboratory incident wave
fixed.  Translation covariance gives
\[
f_t(\widehat x)
=e^{ik(d-\widehat x)\cdot tb}f(\widehat x),
\]
so
\[
\dot f_0
=ik\,b\cdot(d-\widehat x)f
=-(D_bu)^\infty.
\tag{A.25}
\]
The sound-soft shape derivative has boundary value
\(-b\cdot\nu_D\,q_D=-D_bu|_{\partial D}\).  Exterior uniqueness therefore
identifies the whole derivative field with \(-D_bu\).

This independent check fixes the sign in (A.3) and proves that
\(\mathcal G_{\rm ann}\) is the translation-shape derivative Gramian already
implicit in the frozen translation response.

## Regularity and topology ledger

| geometry | valid conclusions |
|---|---|
| smooth physical obstacle | A1–A6, classical traces, all far-field limits |
| separated closed \(C^2\) surface inside \(X_D\) | pointwise A3 and the surface calculus A.14/A.24; the pocket Green identity A.19 and volume interpretation of A.24 additionally require \(\Sigma=\partial G\) with \(\overline G\Subset X_D\) |
| closed surface enclosing \(D\) | local traces remain valid; the shell balance A.19N includes both \(\partial D\) and the outer surface |
| analytic wall | same identities; analyticity adds no sign or affine closure |
| open regular patch | pointwise A3 and A.14; integration by parts has an edge term and A.19/A.24 may not be asserted |
| exposed collision patch | local trace identities only unless a full closed reduced boundary is justified |
| arbitrary \(u|_G\in H_0^1(G)\) pocket | A1–A2 remain properties of the physical field; no classical \(q,\nu,H\), or wall flux is inferred |
| touching/source wall | no continuation through the wall and no separated cross-trace smoothing |

## Adversarial proof plans

1. **Direct commutator and asymptotic differentiation:** ACCEPT; it proves
   (A.1)–(A.9) with exact constants.
2. **Exterior/interior Green comparison:** ACCEPT only separately on each
   domain; REJECT any unproved equality between obstacle and pocket fluxes.
3. **Positive Gramian implies no pocket:** REJECT.  Positivity is quadratic
   and already measured, whereas affine nonmembership requires a linear
   separator in \(\ker B^*\).
4. **Forward weight has a zero, so the field vanishes:** REJECT pointwise;
   ACCEPT only the full-norm equality case stated after (A.9).

## Overlap classification and first blocker

The far-field formulas are exact corollaries of constant translation
differentiation; (A.21)–(A.22) are frozen ROUND009 identities; (A.9) and
(A.18) are their polarized weighted-Gramian repackaging.  No new theorem is
claimed.

```text
FIRST_UNPROVED_IMPLICATION = positive translation Gramian plus the physical obstacle trace implies exclusion of the coefficient-one target on every admissible second candidate surface
```

That implication is Lane C's coefficient-one two-surface observability gate.
