# Proposition 279. A compact directional countertest with a regular enclosing real wall

## statement

In Proposition 278 compactness of a complexified closed surface throughout the exterior of a smaller ball, even in **all** plane directions, is not sufficient for an angular lower bound by the number of transverse real radial intersections at the same angle. There is a real analytic enclosing surface with this compactness and positive real count, yet ordinary ruling count zero on an open set of test frames and levels. This is a geometric example only.

## proof

Write \(Q_D(Z)=(Z-D)^2,\ D=(1/2,-1/2,0)\). Take the polynomial
\[
           F(Z)=Q_D(Z)^2-2Q_0(Z)+2 Z_1-\tfrac12 .
\]
On a ray from \(D\) in real direction \(\eta\) it is
\[
            F(D+s\eta)=s^4-2s^2+2s\eta_2-\tfrac12 .
\]
At every critical point in \(s\) the value is
\(-3s^4+2s^2-1/2\le-1/6\).
Starting at \(-1/2\) it has exactly one positive crossing and the derivative there is positive. Hence the real boundary of \(F<0\) is analytic, smooth, strictly star shaped about \(D\), and a connected embedded sphere. Both the open interior and exterior are connected. It contains a closed ball of some radius \(\epsilon>0\) centered at \(D\), chosen with \(|D|+\epsilon<1\).

Every escaping sequence of complex zeros has \(|Q_D|=O(\sqrt{|Z|})\), with a uniform constant by the polynomial equation. Write \(Z=X+iV\), and let \(s\) be the length of the projection of \(D-X\) onto \(V^\perp\), \(t\) its signed component along \(V\). For large escaping points \(|V|\) is comparable to \(|Z|\) since \((Z-D)^2=o(|Z|^2)\). As in Proposition 269,
\[
    |Q_D|^2=(t^2+(s-|V|)^2)(t^2+(s+|V|)^2).
\]
Thus the distance of \(D\) from the characteristic circle is \(O(|Z|^{-1/2})\). In particular the entire zero divisor restricted to circles avoiding the open source ball is bounded, and the corresponding closed restriction is compact. This holds independently of any choice of section.

Use test center zero, plane \(Z_3=0\), \(a=Z_1+iZ_2,\ b=Z_1-iZ_2,\ z=(1-i)/2\). Here
\[
       F=(a-z)^2(b-\bar z)^2-2ab+a+b-\tfrac12,
       \qquad F(1,b)=\tfrac i2 (b-z)^2 .
\]
Every ruling root over \(a=1\) lies strictly inside \(|b|=1\). But on the positive real ray \(a=b=s\), writing \(u=s-1/2\), the equation is \(u^4-\tfrac32u^2+1/16=0\). The simple real crossing
\[
                    s=\tfrac12+\sqrt{3/4+1/\sqrt2}>1
\]
has positive radial derivative. All these strict conditions persist in nearby frames and levels: the restriction to a null line is at most quadratic, its quadratic coefficient here is nonzero, and the two roots remain in a small disk around \(z\). The count of zero on this face therefore persists even when choosing regular levels for the Stokes computation. On the two lifts the lifted polynomial surface obeys the same counting proof as in Proposition 278 by the established compactness and real symmetry; hence negative terms really must occur. The example does not give a Helmholtz pair. In particular it imposes neither the prescribed incident atom nor the physical radiation condition on a defining function.

# Proposition 280. A strict physical flux on rotated real slices, including arbitrary zero-set separations

## statement

Let \(A\) be any original body. Write \(F\) for its actual FF4 column, \(F(d)=|F(d)|e^{i\beta}\) with \(0<\beta<\pi\). At any real center \(c\), take \(0<\phi<\pi,\ \sigma=e^{i\phi},\ K=k\sigma\). Rotate the **same** physical first component into \(Z=c+\sigma X\) with central root \(\sigma |X|\). In a real exterior \(|X|>R\) carrying this continuation set
\[
 W(X)=e^{-ikd\cdot c}U_A^+(c+\sigma X),\qquad
                         w(X)=e^{-iK d\cdot X}W(X).
\]
One may always use \(R=\max_{\bar A}|x-c|\), or a smaller radius when this continuation exists. Define the real current
\[
        J=-\Im(\bar w\,\nabla w/K)-d\,|w|^2 .
\]
It vanishes on the entire zero set, with
\[
  \nabla\cdot J=(\sin\phi/k)|\nabla w|^2,\qquad
  \lim_{T\to\infty}\int_{|X|=T} J\cdot\hat X\,dS
                       = k^{-1}\Im(e^{-2i\phi}F(d)).                \tag{1}
\]
In particular no subset of the zeros separates the core from infinity in this exterior whenever
\[
                 \beta/2\le\phi\le(\beta+\pi)/2 .
\]
Here separation means that the unbounded component of the nonzero set stays outside some sphere of radius strictly greater than \(R\). In the other angles, if it does stay outside such a sphere, that component \(D\) satisfies the exact identity
\[
                \sin\phi\int_D|\nabla w|^2=\Im(e^{-2i\phi}F(d))>0.   \tag{2}
\]
For every angle in the stated open half-turn no bounded component of the nonzero set can have closure compact in this exterior. No regularity of the zero sets is assumed. All conclusions apply also in any larger connected real region to which this rotated branch continues, using the corresponding separation away from the boundary and the same end.

## proof

First, the real optical identity with these normalizations is
\(\Im F(d)=k\int_{S^2}|F(\theta)|^2d\theta/(16\pi^2)>0\).
Indeed the imaginary part of the outward spherical flux of \(\overline{U_A}\nabla U_A\) is zero by Green's formula and the Dirichlet condition. The plane has zero integral flux, and the purely scattered term tends to the right side. The cross term equals the imaginary part of the integral of \(\bar p\partial_r s_D-s_D\partial_r\bar p\), which equals \(-\Im F(d)\) by the exterior Green representation tested at \(d\) (or by inserting the layer and integrating the plane against its source). The column cannot vanish identically by radiation uniqueness and the unit plane trace.

The characteristic circle for \(c+\sigma X\) lies on the sphere of radius \(|X|\) centered at \(c\). On choosing the indicated lift the root at a bounded source \(y\) is
\(\sigma T-\theta\cdot(y-c)+O(1/T)\) for \(X=T\theta\). The layer expansion gives, uniformly in \(\theta\) at each fixed angle \(\phi\),
\[
 w(T\theta)=1+v(T\theta),\qquad
 v(T\theta)=\frac{e^{iK T(1-d\cdot\theta)}}{4\pi T}
         \big(A(\theta)+O(T^{-1})\big),\quad
 A(\theta)=\sigma^{-1}e^{ik(\theta-d)\cdot c}F(\theta).
\]
The amplitude error has the same order after fixed angular differentiation and gains an inverse power under radial differentiation by the convergent large-radius kernel expansion. The rotated equation is \((\Delta+K^2)W=0\), hence
\(\Delta w+2iK\,d\cdot\nabla w=0\).
Taking divergence in the formula for \(J\), the convective term gives \(\partial_d |w|^2\) cancelling that from the drift, with the remaining term as in (1).

For the end flux, \(s=1-d\cdot\theta\) has angular measure \(2\pi\,ds\) after integration around the axis. The radial derivative of \(v\) is \(O(e^{-\Im K\,T s}(s+T^{-1})/T)\); thus the entire gradient term in the spherical flux is \(o(1)\), as is the quadratic drift. The constant drift integrates to zero. The remaining integral is
\[
 -2\Re\left[\frac T{4\pi}
        \int_{S^2} (d\cdot\theta)e^{iKT s}\big(A(\theta)+O(T^{-1})\big)
                                                    d\theta\right].
\]
Substituting \(t=Ts\), using the uniform continuity at \(d\) and integrating \(e^{iKt}\) on \(t\ge0\) gives the limit \(-2\Re(iA(d)/(2K))=\Im(A(d)/K)\), exactly (1).

We justify integration even at an irregular zero set. For any component \(D\) of \(\{w\ne0\}\), the vector \(1_D J\) is locally Lipschitz in the region of analyticity. Indeed in a compact ball there \(J\) is Lipschitz and zero on the relative boundary of \(D\), so compare inside and outside points using the first exit of their segment. The distributional divergence is \(1_D\operatorname{div}J\) almost everywhere: inside and off the closure this is immediate, and on the boundary a Lipschitz function constant on a set has zero derivative at almost every point of that set, by differentiability and density. Equivalently this last assertion follows by restricting to coordinate lines and using the one-variable absolutely continuous derivative. In the separated case extend the truncated current by zero past the unused inner sphere. In the bounded case use compact support. Integration gives (2) on the end, and zero energy for a compactly contained bounded component. In either case the energy cannot vanish on a nonempty component, since that would force \(w\) constant there and then everywhere by analytic continuation, contrary to \(F\ne0\). Finally \(\sin(\beta-2\phi)\le0\) on the indicated closed interval, proving the exclusion.

At \(\phi=\pi/2\) one has an additional conclusion. The real part of \(W-e^{-k d\cdot X}\) is a decaying solution of \((\Delta-k^2)h=0\) with strictly positive leading coefficient in direction \(d\) by the optical identity. Its positive component containing the far forward ray cannot be separated from the core, by the maximum principle and decay. Thus even a barrier of \(\Re W\le e^{-kd\cdot X}\) is impossible there.

This is an obstruction using the sign of a datum of the actual experiment. A family of joint contacts of varying angles, or a patch at a single angle which fails to separate the domain, is not a zero enclosure in (2).

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
