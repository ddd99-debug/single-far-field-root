# NEX56-05. Degree-independent quantitative transfer at any two separated angular windows

Fix $\alpha>a_*=(1+\sqrt{\pi\sqrt2})/8$. Use the peaks and normalization $t_j,U_j$ of NEX56-02. At any **fixed** $a,b>0$ with $b\le\lambda a$, take source and target charts
\[
 X_j(z)=\xi_j e^{-a t_j(1+z)},\qquad
 Y_j(v)=\eta_j e^{-b t_j(1+v)},\qquad
                         |\xi_j-\eta_j|/t_j\to\infty ,
\]
with $\Re z,\Re v>0$. Assume a true active output over an interior source parameter converges in target coordinates to an interior value. Denote the normalized limits of any one common signed remote incoming anchor by $F,G$ in these two charts, respectively, along a convergent subsequence. Then
\[
 \begin{split}
 M_F&=\sup_{\Re z>0}(\Re z)^\alpha |F(z)|,\qquad
 M_G=\sup_{\Re v>0}(\Re v)^\alpha |G(v)|,\\
                    M_G&\ge c_\alpha M_F .                           \tag{1}
 \end{split}
\]
Here $c_\alpha>0$ depends only on $\alpha$. In applications with $a,b\ge1$ the norms are bounded by $a^{-\alpha},b^{-\alpha}$. Even for $a,b<1$ both norms are finite by NHQ46-02. The unit translation in these chart definitions keeps the norm away from the uncontrolled rim and allows exact comparison of translated depths without reducing $\lambda$.

## 1. Splitting the actual field in the two windows

At each of the two windows take normalized univalent physical limits as in NEX56-02 §1, normalizing each at its parameter 1. The weighted cosine divided by $U_j$ has a holomorphic limit on the product after subselection. Use the two-leg formula and N357 on compact sets as in NEX56-02. The two source contributions have the following descriptions, up to constant signs. At $(z,v)$ the first contribution $h(z,v)$ is $F(z)$ acted on by (1) of NEX56-01 with $D$ the normalized first chart minus the second position, with the ray to infinity translated to
\[
                 z(s)=i\Im z+(\Re z)e^s,\qquad s\ge0.
\]
The second contribution $g(z,v)$ is the analogous transform of $G$ on its ray with the charts interchanged. Positions and chart derivatives in the first formula are measured at the first chart's scale, and in the second at the second chart's scale. In particular
\[
       |h(z,v)|\le C_\alpha M_F(\Re z)^{-\alpha},\qquad
       |g(z,v)|\le C_\alpha M_G(\Re v)^{-\alpha}.                    \tag{2}
\]

Here is justification for all limiting cases in this split. After extraction the scaled second positions in the first chart converge spherically locally uniformly either to a univalent chart $\omega$ disjoint from the normalized first chart $\chi$, to a constant outside its image, or identically to infinity. This follows by comparing the two derivative scales and central positions. If the second scale dominates the first, an interior finite bounded subsequence of relative positions at a compact parameter would put the first center in the second window by local univalence and Koebe, impossible. If the first dominates, use the second chart's normalized distortion. If comparable and central gap bounded the disjointness follows as in NEX56-04. The same alternatives apply in the reversed direction.

For a finite opposite position the first-leg limit follows exactly as in NEX56-02, this time retaining the other leg as a separate function. Here the backward bent path in the original parameter starts at $1+z$, so after the translation it has real part $(1+\Re z)e^s-1$ and constant bend. Its real part is at least $(\Re z)e^s$. To deform to the displayed ray use equal-real-part connectors as in NEX56-02, of bounded hyperbolic length at large real part. When the opposite position tends to infinity the transform is the identity. The functions are holomorphic. In detail one can take straight horizontal rays, using $\zeta=z+u$ for $u\ge0$. On compacta the logarithmic tails converge normally by (2) of NEX56-01. The kernel is holomorphic in the two variables, since the argument omits $1,\infty$ and the regular starting germ along these rays continues on the product of simply connected parameter domains. The signs at the two remote anchors are constant up to a choice among finitely many possibilities. Equivalently take all sign choices pointwise and use the identity theorem on the product applied to the product of the finitely many holomorphic differences. Thus, absorbing constant signs, the limiting cosine is $h+g$. The omitted Riemann corner is negligible as before. This proves (2), with **only** the uniform constants for the limiting integral operators.

If $\omega$ is nonconstant then $h$ satisfies
\[
 h_{zv}=\frac{\chi'(z)\omega'(v)}{4(\chi(z)-\omega(v))^2}h .           \tag{3}
\]
For completeness, integrate the first transform to a fixed large real endpoint $\zeta=L$ rather than to infinity, subtracting the term $H(1-D_L/D_z)F(L)$, and integrate by parts. The result is
\[
           -\int_z^L H\left(1-\frac{\chi(\zeta)-\omega(v)}
                                      {\chi(z)-\omega(v)}\right)
                                                 F'(\zeta)d\zeta .
\]
This kernel as a function of $(z,v)$ solves (3) by the symmetric Riemann equation, also by direct substitution of the hypergeometric equation. At $\zeta=z$ the kernel is one independently of $v$, so the moving lower endpoint contributes zero to the mixed derivative. The integral converges to $h$ locally uniformly as $L\to\infty$ by NEX56-01 with $\epsilon<\alpha$ and a bounded final connector. Consequently (3) holds. When the opposite position is constant or infinite, $h$ is independent of $v$ and the cross kernel is zero. In all cases the right-side coefficient times $z'(r)$ along a horizontal logarithmic ray has the area estimate (3) of NEX56-04, including if the $v$ domain is restricted to a smaller half-plane.

As in NEX56-04 §1 the reduced holomorphic multiset of true outputs gives zeros of $h+g$ with multiplicities in every fiber, now with
\[
                          \Re v\ge\Re z
\]
by $b\le\lambda a$ and the depth translation. For this statement one can first form the limit multiset on the **untranslated** half-planes using the finite-product Schwarz estimate in the active disk, and then restrict to the translated source half-plane. The expansion puts its targets in the translated target half-plane even if the original central label for forming the cluster was chosen at a smaller parameter.

## 2. A perturbed form of NEX56-03

If $h+g$ is divisible by a finite Blaschke product $B$, $h$ has finite Dirichlet norm, and both $h,g$ are bounded in the disk, then the right side of NEX56-03 (1) with $h$ in the integral may be enlarged by $C_\gamma\|g\|_\infty$ to give a bound for the same left side. Indeed at zero with $B(0)=q\in(0,1)$ the added error before weighting is bounded by
\[
         \|g\|_\infty
         \left(1+\frac{q}{1-q^2}\int_{\mathbb T}|B-q|\,d\ell\right).
\]
Use the coefficient identity there for $h+g$, then bound the correction $\sum_{n\ge1}g_n\bar B_n$ by circle integration. The law of $B$ on normalized length is Poisson measure from $q$, by applying the mean identity to harmonic data. Hence the integral in the last display is at most
$C(1-q^2)(1+|\log(1-q)|)$ by integration of $1/|e^{i\theta}-q|$. Multiplication by $e^{-\gamma P(q)}$ absorbs the logarithm. For $q=0$ use the zero directly. This proves the claim at every point by automorphisms.

## 3. Quantitative comparison

Assume $M_F>0$, choose $z_0=x+i y$ with $x^\alpha |F(z_0)|\ge M_F/2$ and set $z(r)=iy+(x/2)(1+e^r)$ for $r\ge0$. Use the half-planes $\Re v>x/2$ and $\Re z>x/2$ to define $D_r(v)$ as in NEX56-04. All the divisor positions over these $z$ are in the indicated $v$ domain. The inequality $D_s(v)\le D_r(v)+s-r$ holds because $z(r)$ is a logarithmic ray in this translated source half-plane. The area price $1/64$ holds on the restricted charts by their disjoint univalence, as in (3) above.

Fix $\gamma=1/8$ and choose $\sigma\in(a_*,\alpha)$. Put
\[
  M=\sup_{r\ge0,\ \Re v>x/2}
               x^\alpha e^{\sigma r-\gamma D_r(v)}|h(z(r),v)| .
\]
By (2) $M\le C_\alpha M_F$. Conversely choose a divisor position $v_0$ at $r=0$, so $D_r(v_0)\le r$. Then
\[
           x^\alpha |h(z(r),v_0)|\le M e^{-(\sigma-\gamma)r}.
\]
Inverting at this **fixed** position along the translated source ray gives $M_F\le C_\alpha' M$, using NEX56-01 with positive exponent $\sigma-\gamma$. The translated ray is the same horizontal path, with a different increasing parametrization and a univalent map on the translated half-plane. Constants here and below use, for instance, $\sigma=(\alpha+a_*)/2$.

Equation (3) and NEX56-04 (5), with $\sigma$ as exponent, bound the weighted Dirichlet norm of $h(z(r),\cdot)$ by
$M x^{-\alpha}e^{-\sigma r}/[8(\sigma-\gamma)]$. Its unweighted norm is finite by (2), as before. On $0\le r\le R$ apply §2 with (2) for $g$. The expression defining $M$ is bounded there by
\[
   q_* M+C_\alpha e^{\sigma R} M_G,\qquad
   q_*=\frac{\sqrt{\pi/\sin(2\pi\gamma)}}{8(\sigma-\gamma)}<1 .
\]
For $r\ge R$ it is at most $C_\alpha e^{-(\alpha-\sigma)R} M_F$ by (2). Choose $R$ large depending only on $\alpha$ so this is at most $M/2$ by the inverse estimate. Taking the supremum proves (1).

This comparison uses the full modulus of a varying true signed entry. It does not select a single-valued inverse among the active labels. The price $c_\alpha$ is uniform for the indicated limiting problem but need not exceed $\lambda^{-\alpha}$. A large degree alone does not supply a contradiction.
