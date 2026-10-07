M1–M4 and the assigned mathematical mechanism claims check out under their stated scope. I found no definite critical error or proof gap.

- **M1:** The monopole satisfies the stated Sommerfeld sign and coefficient-one normalization. Modulus comparison forces \(r=R\), then \(e^{ikz}=1\), giving precisely the finite circles/possible poles stated. The transverse derivative is
  \[
  \begin{pmatrix}1/R&0\\-k&k\end{pmatrix},
  \]
  so the local degree is \(+1\) in the ordered transverse coordinates \((s,t)=(\text{outward radial},\text{axial})\). Rotational symmetry gives the same computation around the ring. Its zero set cannot contain a smooth two-dimensional boundary patch.

- **M2:** The degree-one radial equation, entire extension, first two simple positive roots, fixed radial sign between them, and connected nonzero shell all hold. The current equals \(j_1(kr)^2\sin\vartheta\,e_\varphi/r\). Latitude winding is \(+1\) for increasing \(\varphi\). Since \(Z=O(r^{-1})\), \(Z-e^{ikz}\) cannot be an outgoing Helmholtz field. The incidence distinction is explicit and correct.

- **M3:** The projected radial ODE extends regularly to \(a>0\), despite initially assuming only continuity there. The energy identity kills every degree with \(\ell(\ell+1)>k^2b^2\). Completeness leaves finitely many modes, each uniformly \(O(r^{-1})\); this works for every \(0<a<b\), without a resonance assumption. The contradiction with the sine quadrature follows. The deformation corollary correctly transfers the real trace at \(b\) from \(V_2\) to \(V_1\) and applies this obstruction.

- **M4:** \(w_0'(j\pi/k)=(-1)^j/r_j\neq0\). The analytic implicit-function theorem, compactness, and uniqueness produce global analytic radial graphs with a common parameter interval. Their radii remain positive and separated. The enclosed obstacles are admissible and have exactly zero scattering for the real entire auxiliary incidence.

Two interpretive details merit explicit recording, rather than treating them as established errors:

1. The sign in M1 uses the proof’s ordered transverse coordinates. An independently chosen ring orientation could reverse the corresponding meridian sign; the statement does not separately orient the ring.
2. The corollary’s “first exterior total-field variations” must have their conventional PDE meaning, including Helmholtz regularity and the asserted traces. Mere pointwise differentiability would not independently justify commuting differentiation with \(\Delta\). The statement’s outgoing scattered variations and domain-differentiability example support the conventional reading.

**RESEARCH.md:** The derivative-kernel argument, boundary Cauchy uniqueness by zero extension, distinction between local derivative injectivity and global injectivity, identity
\[
\Delta|U|+k^2|U|=|U||\nabla\theta|^2,
\]
and the comparison with the opposite supersolution inequality are correct. The auxiliary examples establish only the proper-subset failures claimed. None excludes the remaining physical winding configuration or proves original uniqueness.