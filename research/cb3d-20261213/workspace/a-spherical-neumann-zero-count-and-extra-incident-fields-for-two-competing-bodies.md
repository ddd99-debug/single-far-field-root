# A spherical Bessel count and common incident fields of two physical candidates

## Statement

Use the original sound-soft CB experiment at \(k>0,d\in S^2\), with whole complex FF4 and the one unit plane. For any actual body \(A\), let \(S_A\) be its physical scattering matrix on \(L^2(S^2)\). Write \(D_A(k)\) for the number, with multiplicities, of interior Dirichlet eigenvalues of its material \(-\Delta\) that are at most \(k^2\). If \(\overline A\subset B(c,R)\), then
\[
 D_A(k)+\dim_\mathbb C\ker(I+S_A(k))
 \ \le\
 {\cal Y}(kR)=\sum_{\ell=0}^\infty(2\ell+1)
       \#\{z\in(0,kR): y_\ell(z)=0\} .                                \tag{1}
\]
Here \(y_\ell\) is the spherical Bessel function of the second kind. The radius endpoint is excluded. All material and exterior topologies allowed in CB are included.

Suppose the genuine prescribed scattered field continues off a finite set \(E\) of actual real nonremovable points, with outgoing constituent patterns \(F_q\). If a physical candidate \(A\) has an algebraic wall patch \(Y_A\), form the partition by equality of \([(z-q)^2]\) in \(\mathbb C(Y_A)^*/\mathbb C(Y_A)^{*2}\). For each nontrivial class \(T\) form \(f_T=\sum_{q\in T}F_q\) and \(Jf_T(\omega)=\overline{f_T(-\omega)}\). The dimension of their combined span is at most \({\cal Y}(kR)-D_A(k)\). In particular equality \(D_A(k)={\cal Y}(kR)\) forces every actual center to be a square center of \(Y_A\).

If two *different* such bodies \(A,B\) have the same prescribed data, put an edge between any two points in the same nontrivial class for either wall. Mark each point that belongs to the trivial class for at least one of the two walls. For each connected component \(C\) of the resulting finite graph containing no marked point let \(v_C=\sum_{q\in C}F_q\), and let \(r\) be the rank of \(\{v_C,Jv_C\}\) taken over all such components. The actual distributional common-incidence kernel of \(\mathsf F_A-\mathsf F_B\) has dimension at least \(2+r\). Consequently the bounded private open region in the full-class Dirichlet comparison has an eigenvalue \(k^2\) of multiplicity at least \(2+r\). In the strictly nested case this holds on the actual shell. Each unmarked component contributes at least one independent mode to \(r\). These tests use the single measured column and the proposed geometries.

## Proof

It suffices in (1) to use a radius \(R'<R\) that still encloses \(\bar A\) and at which \(j_\ell(kR')y_\ell(kR')\ne0\) for all \(\ell\). The excluded radii are countable. On any compact positive argument interval the large-order spherical Bessel estimates imply that \(j_\ell>0,\ y_\ell<0\) for all sufficiently large \(\ell\), uniformly also down to zero by their power series. Thus the count on the right is finite and monotone in radius. Work with this smaller radius and call it \(a\). Translations of the body only conjugate the scattering matrix by unit-modulus multiplication of incoming and outgoing angular densities in the same convention, so center the sphere at zero.

On \(\partial B_a\) let \(Y\) be the real selfadjoint angular multiplier with eigenvalues \(k y_\ell'(ka)/y_\ell(ka)\). These are \(-(\ell+1)/a+O(1/\ell)\) at large degree. Form on \(H^1(B_a)\) the continuous Hermitian form
\[
   Q(v,w)=\int_{B_a}(\nabla v\cdot\overline{\nabla w}-k^2 v\bar w)
               -\langle Y\gamma v,\gamma w\rangle_{\partial B_a}.
\]
The pairing is the extension of the \(L^2\) boundary integral, with the usual surface measure. Decompose its argument as a zero-trace function plus the regular free interior Helmholtz solution with its trace. The latter extension exists and is bounded \(H^{1/2}(\partial B_a)\to H^1(B_a)\) because all \(j_\ell(ka)\ne0\). The two spaces are \(Q\)-orthogonal by Green's identity. On \(H_0^1(B_a)\), no eigenvalue equals \(k^2\) and the negative index is the sum of the multiplicities of the positive zeros of \(j_\ell\) below \(ka\). On the regular extension of boundary data the multiplier of the form is
\[
  k\left(\frac{j_\ell'(ka)}{j_\ell(ka)}
             -\frac{y_\ell'(ka)}{y_\ell(ka)}\right)
   =-\frac{1}{k a^2 j_\ell(ka)y_\ell(ka)} .
\]
There is no null direction in its kernel. The multiplier is negative exactly when the two functions have the same sign. In each degree their positive zeros are simple and interlace, with the first zero that of \(y_\ell\). Indeed \(j_\ell/y_\ell\) is strictly decreasing between zeros of \(y_\ell\) by the Wronskian, starts negative just above zero, and the independent radial solutions oscillate with interlacing zeros; equivalently on intervals between successive zeros of \(j_\ell\), the ratio \(y_\ell/j_\ell\) is strictly increasing from minus to plus infinity, including its first interval from the origin. These facts give
\[
   \#\{j_\ell\text{ zeros in }(0,ka)\}
       +{\bf1}_{j_\ell(ka)y_\ell(ka)>0}
   =\#\{y_\ell\text{ zeros in }(0,ka)\}.
\]
Thus \(Q\) has negative index \(\mathcal Y(ka)\), and has a positive definite complement to its finite negative spectral subspace. See the spherical Bessel identities and zeros in [NIST DLMF §10.50](https://dlmf.nist.gov/10.50) and [§10.58](https://dlmf.nist.gov/10.58).

For \(S_A h=-h\), the physical total \(v_h\) outside \(B_a\) has only \(y_\ell(kr)\) radial terms in every angular harmonic. In fact the incoming coefficient of \(h_\ell^{(2)}\) is that of the incident Herglotz wave and the outgoing coefficient of \(h_\ell^{(1)}\) is its negative, by \(S_A h=-h\). The difference is proportional to \(y_\ell\). Equality is mode by mode outside the containing sphere. Elliptic regularity through the sphere identifies its Cauchy data by \(\partial_r v_h=Y\gamma v_h\). The density \(h\) is smooth because \(S_A-I\) has smooth kernel. Extend \(v_h\) by zero through the smooth Dirichlet body into \(B_a\). The extension is in \(H^1\); the map is injective since zero field on the connected fluid would have zero incoming amplitude. Green's identity with the zero inner trace gives \(Q(v_h,v_{h'})=0\) for all these modes. Add the zero-extended interior eigenfunctions of \(A\) at energies \(\le k^2\). They have disjoint open supports from the \(v_h\), are \(Q\)-orthogonal to them and give a nonpositive subspace of dimension \(D_A(k)\). The direct sum is nonpositive, so it projects injectively onto the finite negative subspace of \(Q\). This proves (1) including exact interior resonances.

The independent focal character theorem in square-roots-of-focal-distances-select-minus-one-eigenfunctions-of-the-physical-scattering-matrix.md (20261203T164148Z_ad1228996462) places every stated nontrivial class and its \(J\)-conjugate in \(\ker(I+S_A)\), giving the one-body test. Different nonempty disjoint sums of \(F_q\) are independent since their respective outgoing potentials have separate true singularities. In particular vanishing rank requires the absence of all nontrivial classes.

For the two-body assertion let \(\mathcal N=\ker_{\mathcal D'(S^2)}(\mathsf F_A-\mathsf F_B)\), using \(S=I+2ib\mathsf F,\ b=k/(16\pi^2)\). Each unmarked graph component is a union of whole nontrivial blocks for either partition. Thus \(v_C\) and \(Jv_C\) lie in the \(-1\) eigenspaces for both physical matrices and therefore in \(\mathcal N\). The pure direction mass \(\delta_d\) lies in \(\mathcal N\). Reciprocity on either real obstacle gives \(S_i J S_i=J\), valid on distributions by extending the smoothing kernels and identity by duality. Therefore
\[
              J S_A\delta_d=J S_B\delta_d
                       =\delta_{-d}-2ib\,JF
\]
is also in \(\mathcal N\). These last two elements have independent singular parts modulo smooth functions since \(d\ne-d\). This yields \(2+r\). The full-class fixed-pair theorem M70 (native run 20260909T052534Z_f52194a13078) injects that kernel, after choosing the order of the distinct bodies, into the weak \(H_0^1\) Dirichlet eigenspace on \(G_j\setminus\overline{G_\infty}\), where \(G_\infty\) is the unbounded common-fluid component and \(G_j\) is the selected own exterior. Its proof handles rough private frontiers and does not require connected joint exterior. For a strict nesting choose the inner body's exterior; the region is then the shell. This proves the multiplicity assertion.

Inequality (1) is a fixed-frequency enclosure comparison. The common-incidence conclusion uses the actual eigenfunctions selected by the singularities of the single data column. It is compatible with the preexisting finite-dimensional distributional-kernel examples for other illuminations.

