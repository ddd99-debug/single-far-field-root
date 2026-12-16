# NRG45-1. No infinite limiting fiber of ordinary inverse roots

Use the actual one-sheet signed continuation, the limiting test profiles of NUC44-1, and the scaled sector extraction of NUC44-4 §1. In particular $L\Subset K^\circ$ in the application, $h=k/2>0$,
\[
 j(t)=h^2(t-a_*)-\frac1{4(t-a_*)},\qquad
 V(a,t)=h^2+\frac1{4(t-a)^2}.
\]
On a regular scaled base chart the ordinary limiting reduced inverse germs in NUC44-4 form a **finite** family. In fact the argument below needs the local genuine scaled convergence and bounded trace of §1 there, not the periodicity of NUC44-8 or even the global transport in §§2–3 of NUC44-4.

Consequently the alternative in NUC44-4 is impossible. On a straight access to $a_*$ one cannot have two genuine reduced opposite germs in a fixed ordinary compact at every sufficiently late point, even by completely arbitrary changes of the germs and with ties at arbitrarily low levels. There is no assumption of real periods, gaps, finite active count, or a common compact set for **all** active roots.

## 1. The full second variation at a common low point

Use $\delta_\ell\to0$ with $x=a-a_*=\delta_\ell w$, allowing the fixed complex direction in $\delta_\ell$. Write
\[
 F(x)=Z^0(a_*+x,T_0),\quad
 N(x)=\int_0^x F(s)\,ds,\qquad T(x)=\int_0^x s F(s)\,ds.
\]
Here the argument of $F$ has been shifted by $a_*$. Both integrals start by the actual radial access, continuing in a sector where $F$ is bounded. Uniformly on smaller sectors $N=O(|x|)$ and $T=O(|x|^2)$. Pass to the compact holomorphic limits
\[
 F(\delta_\ell w)\to-G(w),\qquad
 n_\ell(w)=N(\delta_\ell w)/\delta_\ell\to n(w),\qquad
 \theta_\ell(w)=T(\delta_\ell w)/\delta_\ell^2\to\theta(w).
\]
Then $n'=-G$ and $\theta'=-wG$. The limiting $G$ is nonconstant and not confined to an affine line, as follows from any one nonconstant inverse germ and the two growing planes of NUC44-1.

In fixed buffered opposite charts let $M_i=Z_i-F$, with the physical mark included in $Z_i$. Put $p(t)=j(t)$, $q(t)=j'(t)$, $p_0=j(T_0)$, $q_0=j'(T_0)$. The expansion on any **fixed finite** collection of these test charts is
\[
\begin{split}
 M_i(x,t)={}&\Gamma_i(t)+xK_i(t)+(p(t)-p_0)N(x)+x^2 L_i(t)\\
  &+\tfrac12(p(t)-p_0)^2\big(xN(x)-T(x)\big)
                 -(q(t)-q_0)T(x)+O(|x|^3),                         \tag{1}\\
 K_i'(t)={}&p'(t)\Gamma_i(t),\qquad
           2L_i'(t)=p'(t)K_i(t)-q'(t)\Gamma_i(t).
\end{split}
\]
The index $i$ here and below can specify the chosen inverse germ and the corresponding determination. No bound uniform over escaping test positions is required.

For verification choose the test determination by a fixed path from $T_0$ and the appropriate sign of the weighted half-sum. At $T_0$ the difference $M_i(x,T_0)$ is a known analytic function of $x$, since the marked correction is $s_i\sqrt{T_0-a}\,H(a,T_0)$ and $T_0\ne a_*$. The mixed equation gives
\[
 \partial_x M_i(x,t)=\partial_xM_i(x,T_0)
       +\int_{T_0}^t V(a_*+x,z)(F(x)+M_i(x,z))\,dz .
\]
Use $V=p'(z)-xq'(z)+O(x^2)$ and the first expansion
$M_i=\Gamma_i+xK_i+(p-p_0)N+O(|x|^2)$ of NUC44-2 and NUC44-4. The coefficient of $N$ in this derivative is $\int p'(p-p_0)=(p-p_0)^2/2$, and that of $xF$ is $-(q-q_0)$. Integrating in $x$, use $\int_0^x N(s)\,ds=xN(x)-T(x)$. Terms at the anchor supply the constants of $K_i,L_i$. This proves (1), with compact derivative estimates by the buffers. One uses only paths with length $O(|x|)$ from the limiting endpoint and the bounded forcing, never $F'$ at the vertex. All constants of the test primitives are those of the actual paths.

## 2. The affine data at first order

Work at an ordinary scaled base point, away from $w=0$, where $g=G'\ne0$ and
\[
                 U=n+wG,\qquad P=\det(U,g)\ne0.
\]
Such points are generic, since $U'=wg$ and the affine-line alternative is excluded. In the event of infinitely many inverse germs use a generic common base with countably many such germs as provided by NUC44-4. The following computations are identities of holomorphic germs there; only finitely many at a time need share the same disk. Take reference $b$ among them. Each is a regular graph $t_i(w)$ with $\Gamma_i(t_i(w))=G(w)$ and $t_i'\ne0$. From now on $p_i,q_i,K_i,L_i$ denote the corresponding functions evaluated at $t_i(w)$, primes on such functions denoting $d/dw$.

The first comparison in NUC44-4 §2 yields constants $A_i,C_i$, zero for the reference, with
\[
 \begin{split}
 p_i-p_b&=w(A_i+C_i\Lambda),\\
 K_i-K_b-(p_i-p_b)G&=C_iD_0-(A_i+C_i\Lambda)U,\qquad D_0=g/P .
 \end{split}                                                       \tag{2}
\]
Here $\Lambda'=\lambda$ on the ordinary chart, where $D_0'=\lambda U$. In particular both $p_i$ and the vector $K_i$ are affine functions of $(A_i,C_i)$ with holomorphic coefficients. To recall the reason, the difference $E=K_i-K_b-(p_i-p_b)G$ has $E'=-(p_i-p_b)g$, and the first variation gives $\det(g,wE+(p_i-p_b)U)=0$. Thus $C_i=\det(U,E)$ is constant. Decompose in $U,D_0$ and differentiate to get (2). This uses no continuation outside a regular base chart.

We must compare actual approximants with a **common** low parameter. For a chosen finite collection, shrink the chart about a regular point as necessary. The approximating true graphs $t_{i,\ell}(w)$ converge to $t_i(w)$, since at ordinary simple scalar roots the local monic limits of NUC44-4 §1 give those true graphs. They are all taken at the same scale $\delta_\ell$. Use $w$ as a new parameter by choosing the actual scaled low coordinate $w_\ell(w)$ so that
\[
                         t_{b,\ell}(w_\ell(w))=t_b(w).
\]
This inverse exists locally and $w_\ell\to w$ by simple holomorphic inversion. At every other root write
\[
                t_{i,\ell}(w_\ell(w))=t_i(w+\delta_\ell v_{i,\ell}(w)).
\]
The $v_{i,\ell}$ are bounded locally: subtract the equations for the two true roots, so the anchor cancels, and use (1) to obtain $G(w+\delta_\ell v_{i,\ell})-G(w)=O(|\delta_\ell|)$. One locally invertible entry of $G$ suffices. Divide the difference by $\delta_\ell$ to obtain
\[
 g v_i=-w(K_i-K_b)-n(p_i-p_b)=-w C_i D_0,\qquad
                 v_{i,\ell}\longrightarrow v_i=-w C_i/P .         \tag{3}
\]
No first-order convergence speed of the common $w_\ell$, $n_\ell$ or $\theta_\ell$ is asserted.

## 3. A finite-dimensional constraint on the opposite radial derivative

Let $\alpha_i$ be any finitely supported complex coefficients annihilating the six entries of
\[
                   (1,A_i,C_i,A_i^2,A_i C_i,C_i^2).
\]
Combine with these coefficients the actual zero equations at the one low point $x=\delta_\ell w_\ell(w)$. Take the determinant with $g(w)$ and divide by $\delta_\ell^2$. The following cancellations take place.

* $F(x)$ and $G(w)$ disappear by the constant condition. The first displacement $g(w)\delta_\ell v_{i,\ell}$ disappears **exactly** by the determinant, without a rate in (3). The remaining Taylor term $G'' v_i^2/2$ cancels by the quadratic conditions.
* In the first-order term the common coefficients $w_\ell$ and $n_\ell(w_\ell)$ multiply sums of the undisplaced $K_i,p_i-p_0$ which vanish identically by (2). The first displacement of this term has limit $v_i(w K_i'+n p_i')$, also quadratic in $A_i,C_i$.
* The term $(p_i-p_0)^2$ cancels at second order by (2). In the remaining terms the common scalar and vector factors converge, and no displacement survives at this order.

Thus, writing
\[
             B=2\sum_i\alpha_i L_i,\qquad q=\sum_i\alpha_i q_i ,
\]
we obtain the two equations
\[
            \det(g,B-2\theta q/w^2)=0,\qquad B'=-G q'.              \tag{4}
\]
For the last one use (1) on the moving limiting arguments, $2L_i'=p_i'K_i-q_i'G$; the first product is quadratic by (2). The small terms in these calculations are compactly uniform for each chosen finite relation.

Put $W=G+2\theta/w^2$. Since $(w^2 W)'=w^2 g$, $\det(W,g)$ is not identically zero by the nonaffinity of $G$. Restrict temporarily to a regular subdisk with this determinant nonzero. For a scalar holomorphic germ $\beta$ equations (4) give
\[
       B-2\theta q/w^2=\beta g,\qquad
                 \beta' g+\beta g'=(2q/w-q')W.                     \tag{5}
\]
Here $(2\theta/w^2)'=-2W/w$ was used. Resolving in the frame $g,W$ gives a homogeneous linear system for $(\beta,q)$ of order one, with coefficients independent of the relation $\alpha$. Thus all residual $q$ belong to one space of dimension at most two. One may choose the generic base with $\det(W,g)\ne0$, or use holomorphic identity from such a subdisk. In particular the family $q_i$ spans a finite-dimensional space of dimension at most eight, by taking the kernel and image of the map on the finitely supported coefficients to the six moments.

## 4. The nonzero physical frequency and both reciprocal squares

Write $z_i=t_i-a_*$. They are nonzero. The actual radial potential, including its three-dimensional weight, gives
\[
      q_i=h^2+\frac1{4z_i^2},\qquad
            p_i^2=h^4 z_i^2-\frac{h^2}{2}+\frac1{16z_i^2}.           \tag{6}
\]
Since $h>0$, both $z_i^2$ and $z_i^{-2}$ belong to fixed finite-dimensional spaces of holomorphic germs. Indeed on the moment kernel $p_i^2$ sums to zero and so do the constant terms. There the combined reciprocal square is four times the residual $q$ and the combined square is $-q/(4h^4)$. Hence the span of the **pairs** $(z_i^2,z_i^{-2})$ itself has dimension at most eight. The two terms in (6) are indispensable for this conclusion.

We record the elementary reciprocal-space fact used here. Let $E_1,E_2$ be finite-dimensional complex spaces of holomorphic germs at a point. There are only finitely many projective classes $[f]\in\mathbb P E_1$ with a reciprocal in $E_2$. Indeed the condition $fg\in\mathbb C\cdot 1$ defines a closed projective algebraic subset of $\mathbb P E_1\times\mathbb P E_2$, using the finite-dimensional span of all products and the constant. For nonzero germs the product is not identically zero, so every such pair has $f,g$ both nonzero at the base point. The entire projective subset lies in the product of the two affine evaluation charts there. A compact complex algebraic subset of affine space is finite: on each irreducible component all coordinate functions are constant by the maximum principle on a compact complex space. Equivalently a positive-dimensional projective variety in its Segre embedding meets every hyperplane, whereas evaluation of the product never vanishes here. This proves the fact.

Apply it to the spaces in (6). If the distinct ordinary marked germs were infinite, two would satisfy
\[
                        t_i-a_*=\sigma(t_j-a_*)                     \tag{7}
\]
with a nonzero constant $\sigma$, by identity of the projective classes of their squares.

## 5. Excluding a constant dilation of two genuine profiles

Use $b=t_j$ as the test variable and $c=a_*+\sigma(b-a_*)$. The ordinary profile germs satisfy $\Gamma_j(b)=\Gamma_i(c)$. Continue $b$ along any ordinary path in $D$. The affine $c$ cannot reach $a_*$ while $b\in D$, and a first hit of any other point of $L$ would give a through analytic continuation of $\Gamma_i$ there by the inverse affine map and the regular $\Gamma_j$. This contradicts NUC44-1 naturality. Thus the two determinations continue together all the way to the ordinary exterior, without any independent extension through $L$.

At infinity compare the actual signed planes of NUC44-1 (1). On an open set of rays with $\Re b$ positive of order $|b|$ and $\Re(\sigma b)$ of fixed nonzero order, the growing component on the two sides must be the same. Therefore $\Re(\sigma b)>0$ and comparison of its log modulus divided by $|b|$ gives $\Re(\sigma e^{i\vartheta})=\Re(e^{i\vartheta})$ on an open interval of angles. This forces $\sigma=1$. Two opposite marks at identical nonconstant arguments cannot agree, since the weighted half-sum would vanish identically, again contradicted by the planes at infinity. Identical arguments and marks are identical reduced analytic germs. This contradicts the choice in (7), proving the asserted finiteness.

Only the ordinary charts and the actual fixed-frequency pure incident planes have been used. Arbitrary mixed incidences need not have the two directed growing entries with subexponential errors, so this last step and the nonaffinity uses cannot be applied on the strength of a mixed double wall. The conclusion excludes the whole switched-ray alternative by NUC44-4, and hence its NUC44-8 return configuration. It does not assert the existence of two compact opposite labels along every low access.
