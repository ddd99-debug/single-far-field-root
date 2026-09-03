# Prior-art delta

## Search scope

The targeted comparison covered four narrow interfaces: analytic domain
perturbation of multiple Dirichlet eigenvalues, matrix-valued Hadamard
derivatives, accidental multiple-eigenvalue sets, and shape dependence of
sound-soft exterior scattering.  Sources are used only for the claims
their stated hypotheses support; none is substituted for the explicit
calculations in this record.

## Spectral perturbation sources

1. M. Teytel, [How rare are multiple
   eigenvalues?](https://doi.org/10.1002/%28SICI%291097-0312%28199908%2952%3A8%3C917%3A%3AAID-CPA1%3E3.0.CO%3B2-S),
   Communications on Pure and Applied Mathematics 52 (1999), 917--934.
   Under a strong-Arnold-type transversality hypothesis, it describes the
   codimension of multiple spectra for differentiable self-adjoint
   discrete-spectrum families and includes domain Laplacians.  It does not
   verify that hypothesis for the three toroidal controls, pin a doublet
   to a prescribed \(k^2\), leave a symmetry-breaking tangent, or transport
   a scattering trace margin.  Accordingly, it supports only the context
   rejected as Plan C.

2. P. D. Lamberti and M. Lanza de Cristoforis, [An analyticity result for
   the dependence of multiple eigenvalues and eigenspaces of the Laplace
   operator upon perturbation of the
   domain](https://doi.org/10.1017/S0017089502010157), Glasgow Mathematical
   Journal 44 (2002), 29--43.  Its stated analytic dependence is on the set
   of perturbations that already preserve multiplicity.  Using that result
   to create the multiplicity-preserving set here would be circular.  Our
   fixed-contour projection is analytic in an ambient neighborhood, and
   the exact scalar-matrix locus is instead produced by the explicit IFT.

3. T. Suzuki and T. Tsuchiya, [Hadamard variation of eigenvalues with
   respect to general domain
   perturbations](https://arxiv.org/abs/2309.00273), arXiv:2309.00273
   (2023).  It rigorously characterizes derivatives of multiple
   eigenvalues through associated finite-dimensional eigenvalue problems.
   This supports the legitimacy of a matrix-valued Hadamard reduction, but
   it does not contain the toroidal angular matrix (H.9), its positive
   meridional factor, or the four-parameter exact closure.

4. D. Buoso and P. D. Lamberti, [Eigenvalues of polyharmonic operators on
   variable domains](https://doi.org/10.1051/cocv/2013054), ESAIM: COCV 19
   (2013), 1225--1235.  It establishes analytic dependence of symmetric
   eigenvalue functions and Hadamard-type differentials for a broad
   variable-domain class.  Symmetric functions are useful around a
   multiple cluster, but they do not remove the singularity of a
   discriminant-based IFT at a scalar \(2\times2\) matrix.  The present
   proof instead solves all three matrix entries.

## Scattering shape-dependence sources

5. A. Kirsch, [The domain derivative and two applications in inverse
   scattering theory](https://doi.org/10.1088/0266-5611/9/1/005), Inverse
   Problems 9 (1993), 81--96.  It proves existence and characterization of
   the domain derivative of the far-field pattern for Dirichlet obstacle
   scattering.  Its truncated-domain method is compatible with (C.7), but
   a far-field derivative alone is not the asserted
   \(H^{1/2}\)-continuity of the moving-wall physical Neumann trace.

6. R. Djellouli, C. Farhat, J. Mandel, and P. Vaněk, [Continuous Fréchet
   differentiability with respect to a Lipschitz domain and a stability
   estimate for direct acoustic scattering
   problems](https://doi.org/10.1093/imamat/63.1.51), IMA Journal of
   Applied Mathematics 63 (1999), 51--69.  This gives continuous
   Fréchet differentiability of scattered fields and far fields for
   Lipschitz deformations.  The present proof requires and supplies the
   more specifically instantiated smooth-boundary \(H^2\) solution and
   \(H^{1/2}\) normal-trace dependence.

7. J. Dölz and F. Henríquez, [Parametric Shape Holomorphy of Boundary
   Integral Operators with
   Applications](https://doi.org/10.1137/23M1576451), SIAM Journal on
   Mathematical Analysis 56 (2024), 6731--6767.  It proves parametric
   holomorphy of boundary integral operators and solution maps and treats
   sound-soft Helmholtz scattering as a concrete application.  This is
   strong independent support for analytic scattering dependence on
   parametrized boundaries.  It does not couple that dependence to an
   exact prescribed double Dirichlet shell eigenvalue or to the toroidal
   coefficient-one trace-space margin.

## Exact delta

The targeted primary sources support the individual analytic-perturbation,
finite-dimensional derivative, and scattering-dependence tools.  No source
located in this targeted search subsumes their conjunction here:

\[
\begin{gathered}
\text{fixed \(k^2\) exact multiplicity two}
+\text{ explicit three-control surjectivity}\\
+\text{ a Feshbach-invisible symmetry-breaking tangent}
+\text{ trivial common stabilizer}\\
+\text{ a uniform corrected coefficient-one trace margin}.
\end{gathered}
\]

The new scoped contribution is therefore the explicit synthesis and proof
of that local symmetry-neutral PRE-N2 noncollision family.  This delta is
not a claim of an exhaustive survey and is not a claim that OPEN-18.2 has
been settled for all pairs.
