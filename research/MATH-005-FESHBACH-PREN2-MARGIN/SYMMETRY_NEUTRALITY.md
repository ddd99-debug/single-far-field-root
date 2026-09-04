# Symmetry neutrality

## Common stabilizer

For a pair of bounded domains define

\[
 \operatorname{Stab}(D_-,D_+)
 =\{g\in\operatorname{Isom}(\mathbb R^3):
       gD_-=D_-,\ gD_+=D_+\}.
\tag{S.1}
\]

We prove that the pair constructed in (I.7) has

\[
 \operatorname{Stab}(D_-^0,D_+(t))=\{\operatorname{id}\}
 \quad\text{whenever }0<|t|<\epsilon.
\tag{S.2}
\]

This is stronger than the absence of an axial symmetry or of a prescribed
finite subgroup.

## Rigid motions allowed by the fixed inner torus

The centroid of the solid ring torus \(D_-^0\) is the origin.  If a rigid
motion \(x\mapsto Ax+b\) preserves \(D_-^0\), covariance of the centroid
gives \(b=0\).  Its normalized second-moment tensor is diagonal, with

\[
 {\mathbb E}[x_1^2]={\mathbb E}[x_2^2]
 =\frac{\mathcal R^2}{2}+\frac{3\rho_-^2}{8},
 \qquad
 {\mathbb E}[x_3^2]=\frac{\rho_-^2}{4}.
\tag{S.3}
\]

The third eigenspace is therefore the unique one-dimensional eigenspace.
Consequently \(A\) preserves the unoriented \(x_3\)-axis and its orthogonal
plane.  Every such orthogonal map acts on toroidal coordinates as

\[
 (\alpha,\theta)\longmapsto
 (\sigma\alpha,\eta\theta+\beta),
 \qquad
 \sigma,\eta\in\{1,-1\},\quad
 \beta\in\mathbb R/(2\pi\mathbb Z).
\tag{S.4}
\]

Conversely, (S.4) describes the full rigid stabilizer of the circular inner
torus.  Thus no unclassified translation, screw motion, or tilted-axis
rotation remains.

## Fourier comparison on the outer graph

The height selected by the implicit-function theorem is

\[
\begin{aligned}
 H_t(\alpha,\theta)
 &=t\bigl[(2+\sin\alpha)\cos\theta
          +\sin((2n+1)\theta)\bigr]\\
 &\quad+a_0(t)+a_c(t)\cos(2n\theta)
                  +a_s(t)\sin(2n\theta),
\end{aligned}
\tag{S.5}
\]

where \(a_j(t)=O(t^2)\).  Because the reference outer torus and its normal
field are equivariant under (S.4), a rigid motion preserving \(D_+(t)\)
must satisfy

\[
 H_t(\sigma\alpha,\eta\theta+\beta)
 =H_t(\alpha,\theta).
\tag{S.6}
\]

Here the analytic curve is the exact one produced from the explicit
common-domain operator (H.1d), its
\({\cal B}(L^2,H^2\cap H_0^1)\) contour resolvent (H.1g), and the
entrywise equation \(M(t,a(t))=k^2I_2\). Thus the symmetry calculation is
attached to the repaired exact spectral curve; it does not rely on an
unsupported domain-perturbation slogan.

The angular frequency one part occurs only in the first term of (S.5).
Since \(t\ne0\), its equality in (S.6) is

\[
 (2+\sigma\sin\alpha)\cos(\eta\theta+\beta)
 =(2+\sin\alpha)\cos\theta.
\tag{S.7}
\]

Comparison of the \(\sin\theta\) coefficient gives \(\sin\beta=0\).
Comparison first of the constant-in-\(\alpha\) coefficient and then of the
\(\sin\alpha\) coefficient gives

\[
 \cos\beta=1,\qquad \sigma=1.
\tag{S.8}
\]

Thus \(\beta=0\) modulo \(2\pi\).  The still-unmatched frequency
\(2n+1\) in (S.5) now transforms as

\[
 \sin((2n+1)\eta\theta)
 =\eta\sin((2n+1)\theta).
\tag{S.9}
\]

No control term has that frequency, so (S.6) forces \(\eta=1\).
Equations (S.8)--(S.9) reduce (S.4) to the identity and prove (S.2).

## Why the constraint correction cannot restore symmetry

The conclusion above is exact, not asymptotic.  The implicit controls use
only frequencies \(0\) and \(2n\), while the decisive terms use frequencies
\(1\) and \(2n+1\).  Fourier uniqueness prevents any values of
\(a_0(t),a_c(t),a_s(t)\), including their nonlinear values, from cancelling
the comparisons (S.7) and (S.9).  The estimate \(a(t)=O(t^2)\) confirms
that \(h_*\) is the tangent of the curve, but triviality of the stabilizer
does not depend on a perturbative dominance argument.

After the final rotation \(Qe_3=d\), the stabilizer is conjugated by \(Q\);
triviality is unchanged.
