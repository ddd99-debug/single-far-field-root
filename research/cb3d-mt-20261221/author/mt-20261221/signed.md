# A sign test directly on a true flat discrepancy

We prove a boundary sign lemma for a Helmholtz field on a curved wall. The *function* may have both signs. The relevant classical comparison is M. S. Baouendi and L. P. Rothschild, [Harmonic functions satisfying weighted sign conditions on the boundary](https://www.numdam.org/article/AIF_1993__43_5_1311_0.pdf), Ann. Inst. Fourier 43 (1993), 1311–1318, Theorem 1. Their half-space theorem for harmonic functions includes homogeneous polynomial weights. Here we need no polynomial weight but the boundary can be nonanalytic, and in applying the lemma it will only be $C^{1,1}$. We give the proof. No general assertion about the boundary sign problem on arbitrary curved hypersurfaces is needed.

## 1. Local lemma

Use Cartesian coordinates $(a,Y)\in\mathbb R\times\mathbb R^2$ at zero. In a neighborhood put $D=\{a>h(Y)\}$ where $h(0)=0$ and $h\in C^{1,1}$. Assume
$$
       |h|+|\nabla h|+|\nabla^2 h|\le C |Y|^{60}                  \tag{S1}
$$
almost everywhere there. Let $w$ be real and $C^{1,1}$ up to the wall locally and solve $(\Delta+k^2)w=0$ in $D$ for fixed $k>0$. Suppose the value and first derivatives are $O_N(|X|^N)$ for every $N$ from the fluid side, and the trace on the graph has one weak sign in a neighborhood. Then $w$ vanishes in an open fluid neighborhood. The exponent in (S1) is just a convenient finite number.

The idea of the argument is to use all odd zonal harmonics at integer singular orders for the sign, and move off the spectrum by a half step to bound the error from the curved wall. Cutting at an order-dependent radius makes this error absorbable. The result gives faster than exponential decay in the inverse radius, which is impossible on an open cone for a nonzero solution.

## 2. The cylinder and its inverse estimate

Replace $w$ by $-w$ if needed for nonnegative trace. Write $a=b+h(Y)$ and in $(b,Y)$ use $r=e^{-t}$, angular variable $\theta\in S^2_+=\{\theta_b>0\}$. Denote the resulting field by $v(t,\theta)$ and its trace on the equator by $g\ge0$. With product measure $dt\,d\theta$ on $\mathcal C=\mathbb R\times S^2_+$ its equation for large $t$ is
$$
       P v=0,\qquad P=P_0+k^2 e^{-2t}+\mathcal E,\qquad
       P_0=\partial_t^2-\partial_t+\Delta_{S^2}.                 \tag{S2}
$$
Here $\mathcal E$ is a divergence form second-order operator plus first-order terms, the coefficients of both being $O(e^{-60t})$ in $W^{1,\infty}$ on each unit slab starting at $t$. In fact the Cartesian matrix in the flattened variables is
$$
        \begin{pmatrix}1+|\nabla h|^2&-\nabla h^T\\
                         -\nabla h&I\end{pmatrix}.
$$
The change from the identity matrix obeys the claimed slab estimates by (S1). The Euclidean measure becomes $e^{-3t}dt\,d\theta$, and the gradient in an orthonormal moving frame becomes $e^t$ times the product gradient with a sign on the $t$ coordinate. Multiplying the equation by $r^2$ yields (S2). In particular $\mathcal E$ itself and its formal adjoint cost at most a constant times $e^{-60t}$ times derivatives through order two of a test on each such slab. This uses only one derivative of the matrix.

Let $n$ be a large odd positive integer, $T=(\log n)/2$, $\tau=n-1/2$. Extend (S2) to the entire cylinder by multiplying the potential and the perturbation coefficients, inside any divergences, by a fixed smooth cutoff shifted to be zero for $t\le T-1$ and one for $t\ge T$. Use $P$ for the extended operator as well. With zero Dirichlet boundary on the equator set
$$
                       P_\tau=e^{\tau t}P e^{-\tau t}.
$$
For the $L^2$ adjoint Dirichlet equation $P_\tau^* z=f$ with smooth compactly supported interior $f$ we have, for all sufficiently large $n$,
$$
            \|z\|_{H^2(\mathcal C)}\le C n\|f\|_2,\qquad
            \|z\|_{W^{2,4}(\mathcal C)}\le C n^3(\|f\|_2+\|f\|_4).
                                                                    \tag{S3}
$$

Indeed use Fourier transformation in $t$ and odd spherical harmonics across the equator for the unperturbed operator. At degree $l\ge1$ the symbol up to conjugation is
$$
                (i\xi-\tau+l)(i\xi-\tau-l-1).
$$
Its modulus is $\ge c n$ and also $\ge c(1+\xi^2+l^2)/n$. For the second bound split at $|\xi|+l=4n$ and use both factors in the large range. The $H^2$ estimate follows by the full-sphere transform of the odd extension, or equivalently the product Dirichlet elliptic estimate. Thus the inverse maps $L^2$ into $H^2\cap H_0^1$ with norm $O(n)$ and into $L^2$ with norm $O(1/n)$. The potential times this inverse costs $O(n^{-2})$ on $L^2$, and the adjoint of the conjugated perturbation composed with it costs at most $C n^2 e^{-60T} n$. The same bounds hold for the direct problem. Neumann series gives the inverse and the first bound of (S3).

For the second bound, the equation with leading Laplace operator on the cylinder has right-hand side consisting of $f$, lower order terms bounded in $L^4$ by $C n^2\|z\|_{H^2}$ by the three-dimensional $H^1$ embedding, and a second-order term bounded by $C n^{-30}\|\nabla^2 z\|_4$. For rigor in obtaining the higher regularity, put the second-order perturbation on the left together with $\partial_t^2+\Delta_{S^2}-1$, using nondivergence form for this step. The Dirichlet inverse of the latter maps $L^p$ into $W^{2,p}$ for $p=2,4$ with a constant independent of $n$. These ordinary elliptic bounds on this product follow from the local interior and Dirichlet $W^{2,p}$ estimates summed on uniformly overlapping slabs, with the $L^p$ bound from testing the shifted equation by $|z|^{p-2}z$ first on smooth bounded truncations, or from the contractive Dirichlet heat semigroup integrated with $e^{-t'}dt'$. The small perturbation is inverted by the same convergent series on both spaces for data in their intersection. Uniqueness in $H^2$ identifies the two solutions. This proves (S3). In particular the boundary conormal derivative in the Green identity for $P_\tau$ is bounded pointwise by the second right-hand side of (S3), by the uniform $W^{2,4}\subset C^1$ bound and zero trace of $z$.

## 3. Positive moments and the perturbation estimate

Let $\chi(t)=\chi_0(t-T)$ be smooth, zero for $t\le T$ and one for $t\ge T+1$, with $0\le\chi\le1$. Define
$$
       Z=e^{\tau t}\chi v,\qquad
       M_n=\int_{\partial\mathcal C}e^{nt}\chi g,\qquad
       A_n=C_0^n n^{n/2}.
$$
The constant $C_0>1$ may be enlarged a fixed number of times below. Each $M_n$ is finite by flatness. The norm of $Z$ in the sum $L^2+L^{4/3}$ obeys
$$
       \|Z\|_{2+4/3}\le C n^3(M_n+A_n).                          \tag{S4}
$$
Indeed pair with any smooth compactly supported $f$ of $\|f\|_2+\|f\|_4\le1$. The Green identity with $z$ of (S3) bounds the pairing by the conormal bound times the $L^1$ boundary trace of $Z$, and the $L^2$ norm of $z$ times the $L^2$ norm of $e^{\tau t}[P,\chi]v$. The trace has norm at most $M_n$ because $g\ge0$ and $t>0$. The commutator is supported on $T\le t\le T+1$ and costs at most $A_n$ by the local value and first derivative bounds. The identity follows first with another cutoff at large $t$ and then by the flatness of the field and first derivatives there. This proves (S4) by duality with $L^2\cap L^4$, using density and the ordinary dual of the intersection, also obtainable by Hahn–Banach on the diagonal in $L^2\oplus L^4$.

Take the odd zonal spherical harmonic $Y_n$ equal to a multiple of the Legendre polynomial $P_n^{\rm Leg}(\theta_b)$ normalized by its inward equatorial derivative one. Use
$$
 \Phi_n=e^{nt} S_n(k e^{-t})Y_n,\qquad
 S_n(z)=\sum_{j\ge0}
 \frac{z^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
$$
This test has zero boundary value and solves
$$
      (\partial_t^2+\partial_t+\Delta_{S^2}+k^2e^{-2t})\Phi_n=0
$$
by the radial recursion. All denominators in the product are nonzero odd integers. Hence $S_n$ is $1+O_k(e^{-2t})$ with the same order for each of its first two $t$ derivatives after subtracting one. We have $\|Y_n\|_{C^2}\le C n^4$: the Legendre polynomial has supremum at most one on $[-1,1]$ (for example by its integral representation), its derivative at zero has magnitude $n!!/(n-1)!!\ge1$ for odd $n$, and the polynomial Markov bound applied twice suffices.

In the Green identity between $P(\chi v)=[P,\chi]v$ and $\Phi_n$, its boundary conormal has a fixed sign and magnitude at least $\tfrac12 e^{nt}$ for $n$ large, since it is the normal derivative multiplied by the normal-normal entry of the leading matrix. Its perturbation term in the volume is $(\mathcal E^*\Phi_n)\chi v$. There is no boundary term involving the unknown normal derivative of the solution. The integral with $[P,\chi]v$ is bounded by $A_n$ after enlargement. Consequently
$$
  \begin{split}
     \tfrac12 M_n
       &\le A_n+C n^6\int_{t\ge T} e^{-(60-1/2)t}|Z|\\
       &\le A_n+C n^6 e^{-(60-1/2)T}\|Z\|_{2+4/3}\\
       &\le A_n+C' n^{9-(60-1/2)/2}(M_n+A_n).
  \end{split}                                                     \tag{S5}
$$
Here derivatives of order at most two in $\mathcal E^*\Phi_n$ suffice, and the decaying exponential has the required $L^2\cap L^4$ norm. Truncation at the upper end is again justified by flatness. Absorbing gives
$$
              M_n+\|Z\|_{2+4/3}\le C_1^n n^{n/2}                \tag{S6}
$$
for every sufficiently large odd $n$. In particular we have not used a uniform inverse exactly on a spherical eigenvalue. Nor have we estimated the moment of an unsigned trace by a signed one without a sign assumption.

## 4. The resulting decay is impossible

In any fixed cone of directions strictly inside the fluid tangent hemisphere, take points at distance $r_0$ from zero. The original field on a ball of radius $c r_0$ there corresponds in the flattened cylinder to a subset of bounded volume where $|\log r_0+t|\le C$ with $C$ fixed. The Jacobian to physical volume is $e^{-3t}$. The local Helmholtz mean estimate (or harmonic mean after adjoining a variable with factor $e^{k x_4}$) and (S6) give, whenever $-\log r_0\ge T+C+1$,
$$
            |w(X)|\le C_2^n r_0^{n-1/2} n^{n/2}.
$$
Choose the largest odd $n\le\epsilon r_0^{-2}$ for a fixed sufficiently small $\epsilon$. The cutoff condition holds and $C_2\sqrt\epsilon<1/2$. Thus on the cone $|w(X)|\le C e^{-c/r_0^2}$.

Here is a local complex-variable verification that this forces vanishing. Work uniformly for directions $e$ sufficiently close to the positive normal. Cut $D$ by a small graph box around zero. Green's representation uses the fundamental solution $e^{ik|X-Y'|}/(4\pi |X-Y'|)$ and its first derivatives with integrable wall data, bounded on the local faces. For the graph sources near zero, after reducing the angular neighborhood and the box, the distance in angle from $e$ to every such source direction is greater than a fixed $\psi>\pi/4$, which we may take less than $\pi/2$. The zeros of
$$
   (\zeta e-Y')^2=(\zeta-e\cdot Y')^2+|Y'-(e\cdot Y')e|^2
$$
have those positive and negative arguments. Hence on any slightly narrower sector of half-angle still greater than $\pi/4$, each factor has magnitude at least $c(|\zeta|+|Y'|)$; the square root is chosen from the positive real axis. The other faces are separated. This gives a holomorphic extension with at most a fixed power loss as $\zeta\to0$. Choose $\alpha<2$ with $\pi/(2\alpha)$ strictly inside that half-angle. Compose with $\zeta=(D_0+z^{1/\alpha})^{-1}$ on $\Re z>0$ for large $D_0$ and divide by $(1+z)^p$ for large integer $p$. The result $F$ is bounded, with $|F(R)|\le C\exp(-cR^{2/\alpha})$ for all large real $R$.

To see directly the impossibility for a nonzero bounded $F$, normalize its bound to one and fix $x_0>0$ with $F(x_0)\ne0$. On a right half-disk of fixed radius 8 cut along $[1,2]$, the harmonic measure of that slit at $x_0/R$ is at least $c x_0/R$ for large $R$. For example the measure is a positive harmonic function off the slit, zero on a smooth straight segment about the origin, with positive normal derivative there by Hopf's lemma. Equivalently one can use a nonnegative continuous nonzero boundary bump on the interior of the slit instead of its indicator. Apply the subharmonic maximum principle to $\log|F(Rz)|$ there. It gives $-\log|F(x_0)|\ge c' R^{2/\alpha-1}$ for large $R$, impossible. Thus the real field vanishes on each of an open cone of rays, proving the lemma.
