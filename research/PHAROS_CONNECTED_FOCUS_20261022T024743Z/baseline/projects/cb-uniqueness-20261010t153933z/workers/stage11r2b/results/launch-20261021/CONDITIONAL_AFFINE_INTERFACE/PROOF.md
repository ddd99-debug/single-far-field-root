# Proof of the conditional affine-source interface

Every geometric and field hypothesis is the one in the statement,
including (H). We do not invoke an existence theorem for a two-wall
pair. The one external analytic input is recorded first with its
precise hypotheses; the layer jump, outgoing uniqueness, conjugation
factor, and Gram estimate are established below.

## 1. Regularity input, full shell, and angular uniqueness

The external input is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, Section 4.12, Theorems 4.30 and 4.31, printed
pp.115--116, author-hosted 2014 chapter,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
Use only the following specialization. For each nonnegative integer
\(m\), if \(O\subset\mathbb R^3\) is bounded with \(C^{m+2}\)
boundary, \(z\in H^1_0(O)\), and \(-\Delta z=b\in H^m(O)\)
weakly, then
\[
 z\in H^{m+2}(O),\qquad
 \|z\|_{H^{m+2}(O)}\le C\bigl(\|b\|_{H^m(O)}+\|z\|_{L^2(O)}\bigr).
 \tag{10}
\]
Here \(C\) depends on \(m,O\), not on \(z,b\). The source uses
divergence-form uniformly elliptic coefficients \(a^{ij}\); our
specialization is \(a^{ij}=\delta_{ij}\). Its weak formulation is
\(\int_O\nabla z\cdot\nabla\varphi=\int_O b\varphi\) for
\(\varphi\in H^1_0(O)\). Applying the real result to real and
imaginary parts gives the complex result. The \(L^2\) term in (10)
is retained: this is a regularity estimate, not an invertibility or
nonresonance assertion. The source's boundary flattening and
tangential-difference proof of Theorem 4.30 and the higher-order
statement 4.31 were read directly.

The shell \(\Omega\) is bounded with smooth boundary equal to the
disjoint union of the two whole original walls. Thus (10), starting
with \(b=k^2v\in L^2\) for \(v\in E\), iterates to every Sobolev
order. Sobolev embedding gives \(v\in C^\infty(\overline\Omega)\).
This justifies the two smooth conormals for the full \(E\).
No eigenspace has been projected out. The embedding used here can
be seen by extending a Sobolev function from each smooth boundary
chart and applying the Fourier Cauchy--Schwarz estimate
\(\|\partial^\gamma z\|_\infty\le C\|z\|_{H^a}\) for
\(a>|\gamma|+3/2\). Each finite order has such an extension by
reflection in a flattened boundary with finitely many reflection
coefficients matching that many derivatives.

A distribution on the compact sphere has finite order. Consequently
its pairing with \(e^{ik\omega\cdot x}\) extends holomorphically to
\(x\in\mathbb C^3\), by locally uniform differentiation. For real
\(x\), each fixed derivative has at most polynomial growth: an
order-\(N\) distribution is bounded by finitely many test-function
derivatives, which are bounded by \(C(1+|x|)^N\). Also
\((\Delta+k^2)H_k\beta=0\). These fields are tempered. For the
particular \(\alpha=t\delta_d+h\), all fixed real derivatives are
bounded since \(h\) is integrable and the sphere is compact.

To prove uniqueness of the profile, push a distribution \(\beta\)
forward to the radius-\(k\) sphere in \(\mathbb R^3\):
\[
 \langle T_\beta,\psi\rangle
       =\langle\beta,\omega\mapsto\psi(k\omega)\rangle.
\]
For the Fourier convention
\(\widehat\psi(\xi)=\int e^{-ix\cdot\xi}\psi(x)\,dx\), the
inverse Fourier transform of \(T_\beta\) is
\((2\pi)^{-3}H_k\beta\). Fourier inversion on Schwartz tests
therefore gives \(T_\beta=0\) if \(H_k\beta=0\).
Every smooth sphere test extends to a compactly supported smooth
test near the radius-\(k\) sphere, using a radial cutoff, so
\(T_\beta=0\) implies \(\beta=0\). If two such entire fields
agree on \(D_+\), their real analytic difference vanishes everywhere:
its Taylor series vanishes at each point of that nonempty open set,
and continuation through overlapping balls along paths in
\(\mathbb R^3\) gives the assertion. Thus \(\alpha_v\) is unique.
Linearity of the conormals, layers, and \(H_k\), together with this
uniqueness, proves that \(E_{\rm ent}\) and \(K\) are complex vector
spaces and that \(v\mapsto\alpha_v\) is complex linear.

## 2. Fundamental solution and complete single-layer jumps

For \(z\ne0\), radial differentiation gives
\((\Delta+k^2)\Phi_k(z)=0\). Near zero,
\(\Phi_k(z)=1/(4\pi|z|)+O(1)\) and its outward radial derivative
is \(-1/(4\pi|z|^2)+O(1)\). Integrating against a smooth test over
the complement of a small ball, then letting the ball shrink,
gives
\[
 (\Delta+k^2)\Phi_k=-\delta_0.                                \tag{11}
\]
Indeed the flux through a sphere with its usual outward normal
tends to \(-1\); the zero-order term has vanishing integral over
that shrinking ball. Hence, for a smooth density \(\rho\) on a
complete smooth wall \(\Gamma\), its single layer obeys
\[
 (\Delta+k^2)S_\Gamma\rho=-\rho\,\delta_\Gamma.                \tag{12}
\]
Here \(\delta_\Gamma\) is area measure as a distribution. The
interchange of integrations in (12) is justified by local
integrability of \(1/|x-y|\).

We also spell out the trace signs. Let \(\nu\) point out of the
bounded material and let \(+\) and \(-\) denote the exterior and
interior limits. A single layer is continuous across \(\Gamma\):
in a smooth surface chart its near-diagonal integral is bounded
uniformly by \(C\varepsilon\) over a disk of radius
\(\varepsilon\), whereas the complementary integral is continuous.
With
\[
 K'_\Gamma\rho(x_0)=\int_\Gamma
       \partial_{\nu(x_0)}\Phi_k(x_0-y)\rho(y)\,dS_y,
\]
the normal limits are
\[
 \partial_\nu^+ S_\Gamma\rho=K'_\Gamma\rho-\tfrac12\rho,
 \qquad
 \partial_\nu^- S_\Gamma\rho=K'_\Gamma\rho+\tfrac12\rho.
 \tag{13}
\]
The integral defining \(K'\) is locally integrable for a smooth
wall and smooth density. To verify (13), take \(x_0=0\),
\(\nu(x_0)=e_3\), write the surface as
\(y=(z,\eta(z))\), with \(\eta(0)=D\eta(0)=0\), and approach
along \(x=\varepsilon e_3\). The derivative of the singular part
of the kernel is
\[
 -\frac{\varepsilon-\eta(z)}
        {4\pi(|z|^2+(\varepsilon-\eta(z))^2)^{3/2}}.
\]
Subtract the tangent-plane term with density \(\rho(0)\). Its
integral over \(|z|<a\) equals
\[
 -\frac{\rho(0)}2
    \left(\operatorname{sgn}\varepsilon
                   -\frac{\varepsilon}{\sqrt{a^2+\varepsilon^2}}\right).
\]
The subtracted remainder has the same limit from both sides.
For detail, \(|\eta(z)|\le C|z|^2\), the density difference is
\(O(|z|)\), and the surface-area factor differs from one by
\(O(|z|^2)\). The derivative in the numerator variable of
\(a/(|z|^2+a^2)^{3/2}\) has magnitude at most \(C|z|^{-3}\);
the function itself is at most \(C|z|^{-2}\). These bounds make
the subtracted terms at most \(C/|z|\), independently of
\(\varepsilon\), which is integrable in two dimensions. The
Helmholtz kernel minus \(1/(4\pi|x-y|)\) has bounded first
derivatives near the diagonal. Dominated convergence gives the
common remainder limit \(K'_\Gamma\rho(0)\) and proves (13).
In particular exterior-minus-interior derivative is \(-\rho\).

The same kernel also gives the outgoing condition by expansion at
infinity, with all integration points on a compact wall. We will
use its more precise expansion in Section 5.

## 3. A globally homogeneous outgoing field is zero

Here is a direct uniqueness argument that does not invert any
interior boundary problem. Suppose \(Z\in L^2_{\rm loc}(\mathbb R^3)\)
solves \((\Delta+k^2)Z=0\) distributionally and is smooth and
outgoing outside a ball. First it is smooth everywhere. For a
compactly supported smooth cutoff \(\chi\),
\[
 (1-\Delta)(\chi Z)=(1+k^2)\chi Z
                -2\nabla\chi\cdot\nabla Z-(\Delta\chi)Z.
 \tag{14}
\]
Initially the right side is in \(H^{-1}\). The Fourier multiplier
\((1+|\xi|^2)^{-1}\) puts \(\chi Z\) in \(H^1\).
On a smaller cutoff it is then in \(H^2\), and successive nested
cutoffs give every order. The Fourier embedding estimate in
Section 1 gives smoothness.

For a spherical harmonic \(Y_{\ell m}\) let
\[
 a_{\ell m}(R)=\int_{\mathbb S^2}Z(R\theta)
                                    \overline{Y_{\ell m}(\theta)}\,d\theta.
\]
The polar form of the Laplacian and integration by parts imply
\[
 a_{\ell m}''+\frac2R a_{\ell m}'
       +\left(k^2-\frac{\ell(\ell+1)}{R^2}\right)a_{\ell m}=0.
 \tag{15}
\]
The two radial solutions are the spherical Bessel functions
\(j_\ell(kR),y_\ell(kR)\). This can be checked starting with
\(j_0(z)=\sin z/z\), \(y_0(z)=-\cos z/z\) and applying
\(b_{\ell+1}=\ell b_\ell/z-b_\ell'\). Their behaviors at zero
are a nonzero multiple of \(z^\ell\) and a nonzero multiple of
\(z^{-\ell-1}\), respectively, so their Wronskian is nonzero
and boundedness at the origin excludes \(y_\ell\). Thus
\(a_{\ell m}(R)=A_{\ell m}j_\ell(kR)\).
The same recurrence, for each fixed \(\ell\), gives
\[
 j_\ell(z)=\frac{\sin(z-\ell\pi/2)}z+O(z^{-2}),\qquad
 k j_\ell'(kR)-ikj_\ell(kR)
       =\frac{e^{-i(kR-\ell\pi/2)}}R+O(R^{-2}).               \tag{16}
\]
Uniform outgoing radiation for \(Z\) implies
\(a_{\ell m}'-ik a_{\ell m}=o(R^{-1})\). Multiplying by
\(R e^{i(kR-\ell\pi/2)}\) in (16) gives \(A_{\ell m}=0\).
Completeness of the spherical harmonics now gives \(Z(R\theta)=0\)
for every \(R>0\), and continuity gives zero at the origin.

For clarity, the harmonic facts used here and below concern the
restrictions of homogeneous harmonic polynomials of degree \(\ell\)
in three variables. The polar Laplacian gives eigenvalue
\(\ell(\ell+1)\); different degrees are orthogonal by integration
by parts. Decomposition of each homogeneous polynomial into a
harmonic polynomial plus \(|x|^2\) times lower degrees gives
dimension \(\binom{\ell+2}{2}-\binom{\ell}{2}=2\ell+1\).
For a direct induction, decompose \(\Delta P\), whose degree is
two lower, into terms \(|x|^{2j}Q\) with \(Q\) harmonic. Each
such term has a preimage proportional to \(|x|^{2j+2}Q\), since
\(\Delta(|x|^{2j}Q)=2j(2\deg Q+2j+1)|x|^{2j-2}Q\) for
harmonic \(Q\), with nonzero coefficient for \(j\ge1\).
Subtracting these preimages leaves a harmonic polynomial.
The same nonzero coefficients and the induction's independence
show that a harmonic polynomial divisible by \(|x|^2\) is zero,
so the decomposition is direct. Restrictions of
polynomials are dense in continuous functions on the sphere,
for instance by extending continuously to a cube and applying
the multivariable Bernstein polynomial approximations. The
homogeneous decomposition therefore gives completeness in
\(L^2(\mathbb S^2)\), as used in (15).

## 4. Full shell membership and both actual source identities

The field \(U=f+s\) is smooth on the whole shell and up to both
walls. Strict nesting puts the outer wall in the open domain of
the same \(s\). It satisfies Helmholtz and has zero trace on both
whole walls. In a boundary collar, \(|U|\le C\rho\) and
\(|\nabla U|\le C\), where \(\rho\) is distance to the boundary.
Multiply by a cutoff equal to zero for \(\rho\le\varepsilon\)
and one for \(\rho\ge2\varepsilon\), with gradient at most
\(C/\varepsilon\). The squared \(H^1\) norm of the difference
from \(U|_\Omega\) is \(O(\varepsilon)\), since the collar
volume is \(O(\varepsilon)\). Smoothing inside \(\Omega\)
produces compactly supported smooth approximants. Thus
\(e=U|_\Omega\in H^1_0(\Omega)\), and \(e\in E\).
Its \(q_e,r_e\) are exactly the normal derivatives of this
single actual total field. In particular its derivatives on
the two sides of the outer wall coincide.

For any \(v\in E\), apply Green's second identity to \(v\) and
\(\Phi_k(x-\cdot)\) over the shell. If \(x\in\Omega\), remove
a ball about \(x\); (11) accounts for its limiting contribution.
Since \(v\) is zero on the boundary, the result is
\[
 v(x)=\int_{\partial\Omega}\Phi_k(x-y)\partial_{n_\Omega}v(y)\,dS_y.
\]
If \(x\notin\overline\Omega\) the same integral is zero, since
there is no pole. The shell outward normal is \(\nu_+\) on
\(\Gamma_+\) and \(-\nu_-\) on \(\Gamma_-\). This proves
(2) for the entire \(E\), with its complete sources.

Now let \(D,\Gamma,\nu\) denote either \(D_-\) or \(D_+\)
and its material boundary and normal, and set
\(\rho=\partial_\nu U\) on that wall. Define
\[
 W=f\text{ in }D,\qquad W=-s\text{ in }\mathbb R^3\setminus\overline D.
\]
This is continuous across \(\Gamma\) because \(f+s=0\) there.
For a compactly supported smooth test \(\psi\), integration by
parts on the two sides gives
\[
 \langle(\Delta+k^2)W,\psi\rangle
  =\int_\Gamma\psi(\partial_\nu W^+-\partial_\nu W^-)\,dS
  =-\int_\Gamma\psi\,\partial_\nu U\,dS.                    \tag{17}
\]
The terms involving \(\partial_\nu\psi\) cancel because the
two traces agree; the exterior domain has boundary normal
\(-\nu\). Thus (17) is exactly the same equation as (12) for
\(S_\Gamma\rho\). Their difference is locally bounded, hence
locally \(L^2\), and globally homogeneous. Outside a large ball
it is outgoing, because both \(-s\) and \(S_\Gamma\rho\) are
outgoing. Section 3 makes the difference zero. Consequently
\[
 S_\Gamma\partial_\nu U=f\text{ in }D,\qquad
 S_\Gamma\partial_\nu U=-s\text{ in its whole exterior}.      \tag{18}
\]
For the inner wall \(\rho=q_e\), and for the outer wall
\(\rho=r_e\). Formula (18) proves all four identities in (1).
In particular the interior branch \(S_+r_e=f=H_k\alpha\) on
\(D_+\) proves \(e\in E_{\rm ent}\) and \(\alpha_e=\alpha\).
The exterior branch is \(-s\); the two branches are never
interchanged. Neither (12), (17), nor the global uniqueness
argument assumes interior Dirichlet uniqueness.

## 5. Exact FF4 normalization and same-geometry time reversal

For \(y\) on a fixed compact wall,
\[
 \Phi_k(R\theta-y)=\frac{e^{ikR}}{4\pi R}e^{-ik\theta\cdot y}
                                      +O(R^{-2}),             \tag{19}
\]
uniformly in \(\theta,y\); this follows from
\(|R\theta-y|=R-\theta\cdot y+O(R^{-1})\).
The differentiated expansion also verifies the outgoing condition
for the single layer. Applying (19) to the two exterior identities
in (1) proves (3). These two integrals agree because both represent
the same \(s\) outside \(D_+\). Differentiation under either
compact surface integral gives \(F\in C^\infty(\mathbb S^2)\).

Let \(S_\Gamma^{\rm in}\) have kernel
\(e^{-ik|x-y|}/(4\pi|x-y|)\), and define
\[
 \mathcal R_\Gamma\rho(\omega)
       =\int_\Gamma e^{-ik\omega\cdot y}\rho(y)\,dS_y.
\]
Polar integration on the sphere gives
\[
 \int_{\mathbb S^2}e^{ik\omega\cdot z}\,d\omega
           =4\pi\frac{\sin(k|z|)}{k|z|}.
\]
The difference of the outgoing and incoming kernels is
\(i\sin(k|z|)/(2\pi|z|)\). Comparing the two formulas yields
\[
 (S_\Gamma-S_\Gamma^{\rm in})\rho
       =i\frac{k}{8\pi^2}H_k(\mathcal R_\Gamma\rho).          \tag{20}
\]
The formula includes \(z=0\) by its regular limit; both sides
extend as an entire Helmholtz field. This explicitly determines
the FF4 factor and sign.

For real \(x\), the definition of \(\mathcal C\) gives
\(H_k\mathcal C\beta=\overline{H_k\beta}\). Also
\(\mathcal C\delta_d=\delta_{-d}\) and
\(\mathcal C\mathcal R_\Gamma\rho
                          =\mathcal R_\Gamma\overline\rho\).
Since Helmholtz and the zero boundary conditions have real
coefficients, \(\overline e\in E\),
\(q_{\overline e}=\overline{q_e}\), and
\(r_{\overline e}=\overline{r_e}\).
Conjugate the outer interior identity in (1) and use (20):
\[
 \begin{split}
 S_+\overline{r_e}
  &=\overline f+i c_k H_k(\mathcal R_{\Gamma_+}\overline{r_e})\\
  &=H_k(\mathcal C\alpha-i c_k\mathcal C F)
    =H_k\alpha^\sharp \quad\text{on }D_+ .                  \tag{21}
 \end{split}
\]
The sign uses \(F=-\mathcal R_{\Gamma_+}r_e\). Formula (21)
proves (5). Performing the same substitution with the inner
interior identity in (1) gives
\(S_-\overline{q_e}=H_k\alpha^\sharp\) on \(D_-\), since
\(F=-\mathcal R_{\Gamma_-}q_e\) as well.

On the whole \(G_-\), the original identity \(s=-S_-q_e\)
gives
\[
 \begin{split}
 \overline U
  &=\overline f-S_-^{\rm in}\overline{q_e}\\
  &=\overline f+i c_k H_k(\mathcal R_{\Gamma_-}\overline{q_e})
                               -S_-\overline{q_e}\\
  &=H_k\alpha^\sharp-S_-\overline{q_e}.                     \tag{22}
 \end{split}
\]
On \(G_+\) the identical calculation uses \(r_e\) and the outer
layer. Thus the two outgoing representations in (6) agree on
\(G_+\); their FF4 field is
\(-\mathcal R_{\Gamma_-}\overline{q_e}=\mathcal C F\).
The total field is exactly \(\overline U\), so it has both
complete zero walls on the unchanged geometry. The smooth term
\(-i c_k\mathcal C F\) remains present. Nothing asserts that
\(\overline s\), an incoming field in general, is outgoing.
No reality or smallness of \(t\) was used: conjugation sends its
coefficient exactly to \(\overline t\).

## 6. Atomic surjectivity and the critical Gram determinant

The atomic decomposition is unique. If
\(a\delta_d+b\delta_{-d}+w=0\), with \(w\) smooth, choose
smooth tests of sup norm at most one, equal to one at \(d\),
supported in successively smaller caps about \(d\), disjoint
from \(-d\). Their \(w\)-integrals tend to zero, forcing
\(a=0\). Tests near \(-d\) give \(b=0\), then \(w=0\).
Thus \(A_d\) is well-defined and linear. Equations (1) and
(21) put \(\alpha,\alpha^\sharp\) in this same \(K_d\),
with columns \((t,0)\), \((0,\overline t)\). Since \(t\ne0\),
these span \(\mathbb C^2\), proving (7).

We give the full harmonic normalization. The degree-\(\ell\)
space has dimension \(2\ell+1\) as described in Section 3.
Rotations preserve it and its area inner product. Therefore
\(\sum_m|Y_{\ell m}(d)|^2\) is constant in \(d\): a rotated
orthonormal basis is obtained by a unitary change of basis.
Integrating that constant over the sphere gives
\[
 \sum_m|Y_{\ell m}(d)|^2=\frac{2\ell+1}{4\pi},\qquad
 Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d).                      \tag{23}
\]
The second identity is homogeneity. With
\(w_\ell=[1+\ell(\ell+1)]^{-1}\), the equal-atom and
opposite-atom pairings are respectively
\[
 A_L=\sum_{\ell=0}^L\frac{2\ell+1}{4\pi(\ell^2+\ell+1)},
 \qquad
 B_L=\sum_{\ell=0}^L(-1)^\ell
                       \frac{2\ell+1}{4\pi(\ell^2+\ell+1)}.
\]
For \(\ell\ge1\),
\[
 \frac{2\ell+1}{4\pi(\ell^2+\ell+1)}-\frac1{2\pi\ell}
             =-\frac{\ell+2}{4\pi\ell(\ell^2+\ell+1)}.
\]
This is summable. Integral comparison for \(\sum_{\ell=1}^L1/\ell\)
gives
\[
 A_L=\frac{\log L}{2\pi}+O(1),\qquad B_L=O(1).              \tag{24}
\]
For the second bound the positive terms decrease to zero:
the difference before division by \(4\pi\) between the
\(\ell\)-term and \((\ell+1)\)-term has numerator
\(2\ell(\ell+2)\ge0\) over the positive product of their
denominators. Alternating partial sums are consequently bounded.

For any smooth \(w\), integration by parts with
\(-\Delta_{\mathbb S^2}\), followed by Bessel's inequality,
gives for every integer \(N\ge1\) and \(\ell\ge1\)
\[
 \left(\sum_m|w_{\ell m}|^2\right)^{1/2}
 \le[\ell(\ell+1)]^{-N}\|(-\Delta_{\mathbb S^2})^Nw\|_{L^2}.
 \tag{25}
\]
The zero degree is bounded separately. By Cauchy--Schwarz in
each degree, (23) and (25) bound the absolute value of an
atom/smooth pairing's degree contribution by
\(C_N(1+\ell)^{-2}(1+\ell)^{1/2}(1+\ell)^{-2N}\).
The series converges. The smooth/smooth pairings also converge
absolutely by (25). Therefore, for any two fixed profiles
\(a_i\delta_d+b_i\delta_{-d}+w_i\),
\[
 G_L(i,j)=(a_i\overline{a_j}+b_i\overline{b_j})
                   \frac{\log L}{2\pi}+O(1).                \tag{26}
\]
Opposite atoms contribute the bounded \(B_L\); no such term
was omitted. Here \((a_1,b_1)=(t,0)\) and
\((a_2,b_2)=(0,\overline t)\). Thus
\[
 G_L=\frac{|t|^2\log L}{2\pi}I_2+M_L,
 \qquad \sup_{L\ge2}|(M_L)_{ij}|<\infty.
\]
Taking its two-by-two determinant proves (8), with the stated
dependence of the error constant. This does not place a delta
in \(H^{-1}(\mathbb S^2)\); the logarithmic divergence is kept.

## 7. Exact pure-plane membership and scope

Linearity gives \(\alpha/t=\delta_d+h/t\in K\). If
\(\delta_d\in K\), subtraction puts \(h/t\) in \(K\), and
its smoothness puts it in \(K_0\). If \(h/t\in K_0\),
subtraction from \(\alpha/t\) puts \(\delta_d\) in \(K\).
This proves (9) for complex \(t\ne0\).

All arguments used one fixed pair and one supplied actual \(s\)
on its full inner exterior. No geometric existence, family in
\(t\), cancellation of \(h/t\), or compatibility transported
from a different pair was proved. The conclusion is precisely
the conditional implication stated, with all wall sources and
all resonant eigenspaces retained.
