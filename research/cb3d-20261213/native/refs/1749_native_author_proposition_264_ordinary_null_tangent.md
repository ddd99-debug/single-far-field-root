# Proposition 264. Removability at an ordinary tangent of the common surface to a null ruling

## statement

Consider two holomorphic Helmholtz germs \(Y_1,Y_2\) in coordinates \(a,b,z\) of Proposition 261, smooth with all jets to a smooth local face of their domain. Center at a point of that face. Suppose the face contains the complex ruling \(a=z=0\) for \(|b|<B_0\), with the open side containing
\[
    \Re a>C\big((\Im a)^2+|z|^2\big)
\]
locally, uniformly for \(b\) in a smaller disk. Assume the face has normal \(d\Re a\) on this ruling. Suppose \(Y_1=0\) at the center, \(\partial_zY_1\ne0\), and its regular zero graph approaching this point from within the open side is a common graph. Suppose
\[
 A_1(b)=Y_1(0,b,0)\quad\text{has order two at zero},\qquad
 \rho(b)=Y_2(0,b,0)/A_1(b),\qquad \rho'(0)\ne0 .
\]
Here the quotient is removable at zero. Then **both fields extend holomorphically through the face near the center**.

This applies to an ordinary single nonfocal real-source grazing front of the physical incoming and outgoing pair on the arriving lift, at any contact with the stated null tangency and quotient condition. It does not require a uniform analytic transverse disk at the front.

## proof

The values \(A_j(b)=Y_j(0,b,0)\) are holomorphic by taking the limit from \(a>0\). The zero graph can be described by solving for \(z\) in a smooth extension of \(Y_1\) to a neighborhood, since the limiting differential in \(z\) is complex linear and invertible. Its open-side portion near the center is connected after local shrinking, since the restriction of the defining function of the face to this graph has nonzero real \(a\)-derivative there. Thus if an open piece in this chart is common, the identity theorem gives the common graph on this portion. At interior points near it \(Y_2\) is divisible by \(Y_1\), and the gradients are proportional on the graph. Passing to the limit gives \(A_2(0)=A_2'(0)=0\). This proves the assertion about the quotient.

We use the products from Proposition 262 on a short \(b\)-disk. The relevant scale improvement is
\[
        B r\le c\epsilon^2,\qquad |b|\le B,\quad 0<B\le1.              \tag{1}
\]
Indeed in the estimate for the \(t\)-th contribution the small factor is \(C r|\beta|/\epsilon^2\) with \(|\beta|=|b|/4\). The constant-part exponential only costs \(\exp(C B r)\). For \(r,\epsilon\le1\) this gives uniform bounds and analyticity in bilinear norm on a slightly larger disk if \(c\) is small. The ordinary analytic disk embedding still uses radii \(r,4\epsilon\). In particular a bounded norm element \(f\) gives \(E_b f\) holomorphic for \(|a|<r/2,\ |z|<\epsilon,\ |b|\le B\) by the simplex estimate in Proposition 261, shrinking the absolute \(c\) in (1) if necessary. These conclusions use the actual \(T=-(\partial_z^2+k^2)/4\).

Translate the \(a\) origin to \(a=\delta>0\), writing \(s=a-\delta\). Take
\[
        r=6\delta,\qquad \epsilon=\alpha\sqrt{\delta}.
\]
Choose the fixed \(\alpha>0\) so small that \((\delta,b,z)\) for \(|z|\le 20\epsilon\) stays on the open side for small \(\delta\). Now choose a sufficiently small but **fixed** \(B>0\) so (1) holds, \(A_1\) has no other zero on the closed \(b\)-disk and the graph description applies there. All constants in the rest of the argument may depend on this disk. Put \(A^\delta(b,z)=Y(\delta,b,z)\) and
\[
 K(b)=\int_0^b E_{-t}\partial_b A^\delta(t,z)\,dt .
\]
The propagators now integrate in \(s\). In the space from Proposition 262,
\[
       K(b)\longrightarrow A(b)-A(0)
\]
uniformly on \(|b|\le B\). In fact the initial first \(b\)-derivatives tend uniformly to \(A'(b)\) on the specified shrinking disk in \(z\) by continuity. The simplex estimate on this disk, using \(Br\ll\epsilon^2\), gives the same convergence of the propagated derivatives on \(|s|\le 4r,\ |z|\le 18\epsilon\), since \(E_{-t}\) on a scalar constant differs from it by \(O(Br)\) there. Choose the absolute constant in (1) small enough for this estimate, leaving \(2\epsilon\) for Cauchy derivatives. Ordinary Cauchy series then give convergence in the series norm. Explicitly \(\|s\|\le e r,\ \|z\|\le 6e\epsilon\) in the original quotient norm, the latter by taking frequency radius \(1/(6\epsilon)\) in the circle representation. Under the original quotient norm ordinary products are submultiplicative by the \(t=0\) bound in (1) of Proposition 262 at \(b=0\). This proves the claimed norm convergence.

Solve for two series \(f_1,f_2\) and a function \(R(b)\) in the space of continuous Banach-valued functions on the closed \(b\)-disk holomorphic inside, with the supremum norm. The equation is
\[
   f_2+K_2(b) - (f_1+K_1(b))*_b R(b)=0.                              \tag{2}
\]
It expresses divisibility after transporting the quotient as well as the fields. At \(f_j=A_j(0)=0,\ R=\rho\) the residual tends to zero. The derivative tends in operator norm to
\[
            (u,v,W)\longmapsto v-\rho(b)u-A_1(b)W(b).
\]
Here the scalar functions of \(b\) alone act by ordinary multiplication at each \(b\). This limiting map has bounded inverse uniformly in the changing series spaces. Given right side \(g\), use \(u=-g'(0)/\rho'(0),\ v=g(0)+\rho(0)u\), then divide \(v-\rho u-g\) by \(A_1\). The numerator has a double zero, and the circle estimate bounds the quotient. The bilinear part of (2) is uniformly bounded. Contraction with the limiting inverse now gives a solution tending in norm to the indicated center.

Set \(Y^{\rm new}_j=E_b(f_j+K_j(b))\); it is holomorphic for \(|s|<3\delta,\ |z|<\epsilon,\ |b|<B\). The product identity makes \(Y^{\rm new}_2=Y^{\rm new}_1 E_b R(b)\). We verify agreement with the actual profile. At \(s=z=0\) the genuine data admit ordinary divisibility on the disk, since all zeros of the first component are near the center and belong to the common regular graph. This holds also for \((s,z)\) near \((0,0)\) for each positive \(\delta\), with a jointly holomorphic quotient by local division in \(z\). On the \(b\)-circle the genuine quotient at \(s=z=0\) tends to \(\rho\), hence also on the disk. At \(s=0\), equation (2) is the ordinary equation. By the same local inverse, the genuine initial values \(f_j(0,z)=Y_j(\delta,0,z)\) and initial quotient are the unique nearby solution at \(z=0\) and then as germs in \(z\). At higher orders in \(s\), the genuine solution yields a formal solution of (2) by applying \(E_{-b}\) to its quotient and the integrated Helmholtz equation. Any first difference enters by the same ordinary division map using the genuine initial profiles, invertible for small \(\delta,z\) by the fixed inverse bound and continuity. Thus the germs agree by induction. The new polydisk crosses \(a=0\), giving the asserted extension by uniqueness on the adjacent side.

For the physical application choose a real anchor \(y\), outward normal \(\nu\), unit tangent \(\tau\), and the ruling \(y+\lambda(\nu+i\tau)\) at a nonzero \(\lambda_0\). Use \(x,y'\) on \(\nu,\tau\) centered at the target, \(a=x+i y',\ b=x-i y'\), and the remaining orthogonal coordinate \(z\). The ordinary single nonfocal assumption means the signed fluid-side distance of the characteristic circle has there a unique zero minimum at the anchor, with strictly positive second derivative along the circle. Compactness off that point and the implicit function theorem give a smooth minimum for nearby targets. This minimum vanishes all along the nearby ruling. Differentiating the circle equation \((Z-y)^2=0\) at the minimizing point gives \((\nu+i\tau)\cdot dy=(\nu+i\tau)\cdot dZ\), so the first variation of clearance is \(d\Re a\) there. Taylor bounds give the stated open side. Smooth one-sided jets of the genuine layer at an ordinary fold follow by the local real-source integration by parts of the single-contact calculation in the native records (branch 37-current). In particular the integration variable \(\Im((Z-y')^2/(2\lambda_0))\), with \(y'\) here a source point, has nonzero differential along the wall at the anchor. Any target derivative of the kernel as a function of its squared distance can be traded for integration by parts along a real wall direction with complex distance derivative bounded away from zero. After the transfers the worst singularity is \(C|\Im((Z-y')^2/(2\lambda_0))|^{-1/2}\) in this chart, uniformly integrable with smooth coefficients. The same branch is used from the open side throughout. This proves the required smoothness and applies to both signs. No principal integral beyond the cut was used.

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
