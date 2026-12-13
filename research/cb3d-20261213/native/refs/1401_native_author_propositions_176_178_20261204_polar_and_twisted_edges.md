# Proposition 176. A moving reflection plane measures a signed work including the full hidden normal trace

## statement

Let \(a\perp d\) be unit, \(P_t=\{a\cdot x=t\}\) and \(R_t\) its reflection. Write \(u\) for the actual total extended by zero in the material, and \(v=\partial_a^*u\) for its ordinary derivative off the wall and its arithmetic mean \((a\cdot\nu)q/2\) on the wall. For every \(t\) the following identity holds with \(F=F_A\):
\[
\begin{split}
4\int_{P_t}|v|^2
 +\int_{\partial A}\operatorname{sgn}(a\cdot y-t)
 \{(a\cdot\nu)|q|^2+2\Re(\bar q\,v(R_ty))\}\,dS_y\\
 =\frac{k^2}{8\pi^2}\int_{\theta\cdot a>0}
    (\theta\cdot a)|F(\theta)-e^{-2ikt\,a\cdot\theta}F(R_0\theta)|^2\,d\theta .
\end{split}
\]
At a reflected match and a regular plane, the signed wall integral is exactly minus four times the squared normal derivative integrated over all hidden planar fluid. The expression on the left has a nonnegative bandlimited dependence on \(t\), with at most one real zero.

## proof

The genuine reflected difference \(w=u-u\circ R_t\) is outgoing and odd. Its source for \(\Delta+k^2\) is \(\mu-(R_t)_*\mu\), where \(\mu=q\,dS\). The divergence of its momentum flux in direction \(a\),
\[
 2\Re(\overline{\partial_a w}\nabla w)-a(|\nabla w|^2-k^2|w|^2),
\]
is twice the real part of this source times \(\overline{\partial_a^* w}\). To verify the trace convention, smooth \(w\) with an even radial approximate identity. In the divergence formula transfer the mollifier of the source onto the test function times the mollified gradient. Moving the smooth test across costs \(O(\epsilon)\) on the compact source. The resulting even double mollifier converges to the arithmetic trace at each genuine smooth wall, including coincident labels. Strong local \(L^2\) convergence of the gradients identifies the flux.

Integrate in the upper half-space. On its planar face the odd field is zero and its upper derivative equals \(2v a\) almost everywhere. At a positive-area common part of the plane and wall their tangent planes agree almost everywhere, giving this same trace. The source difference has zero measure on the plane. The derivative decays quadratically in distance along the free part of the plane, because \(a\cdot d=0\) and the observation is grazing. The two upper-half sources, pulled back to the single true wall, give the asserted signed integral since \(\partial_a^*w\) is even. The far hemisphere gives the displayed power from the FF4 expansion. Only the known single-plane pattern enters. Two zero offsets would give a nonzero translation period on an open angular set. At a zero \(t_0\), the second derivative is \(k^4\int_{\theta\cdot a>0}(\theta\cdot a)^3|F|^2/\pi^2>0\).

Normal data in a hidden plane region can remain large even for a single finite body and its true reflected copy with nearly even far fields. Native record 71-MSX1 gives crossed finite bodies retaining reflected material hemispheres around a fixed hidden disk. Approximation of \(M e^{\pm ik a\cdot x}\) on the hidden ball and of a slightly normally translated sphere's true response on an exterior collar gives either sign of the hidden current. The nonzero odd part of the translated target is kept larger than the exterior approximation error. This supplies a quantitative failure test for the signed term.

# Proposition 177. The next orthogonal edge equation for two independent untwisted walls

## statement

Consider two original candidates with an exposed orthogonal crossing along a closed smooth curve. Use arclength \(s\), unit tangent \(t\) and the two oriented transverse face rays \(E_1,E_2\). Suppose their frame is untwisted, \(E_1'=Xt,\ E_2'=Yt\). In its normal plane let the two wall angles at radius \(r\) be
\[
 \theta_j=j\pi/2+b_jr+c_jr^2+g_jr^3+e_jr^4+O(r^5),\qquad j=0,1 .
\]
The first resonance of reference 147 requires \(c_0+c_1=0\) on surviving untwisted arcs. Suppose this holds and write \(c=c_0\). Set
\[
\begin{split}
 Z&=-2b_0b_1-c,\qquad P=XY/2+Xb_0-Yb_1+Z,\qquad
 G=-Xb_0'+Yb_1'-Z',\\
 L&=e_0-e_1+2(b_0g_1+b_1g_0)-b_0b_1(b_0^2+b_1^2)/3-b_0'b_1',\\
 V&=-L-G'/2+k^2Z+(X^2+Y^2)P/4+
       (XY''+X''Y)/8+5X'Y'/24+(X''b_0-Y''b_1)/4 .
\end{split}
\]
For equal original columns every nonzero quadrature of the common physical wave has a first transverse coefficient \(H(s)r^m\sin(m\theta)\), \(m\ge2\) even, with \(H\) nonidentically zero on the full rim. Writing \(\eta=m+2\), it satisfies
\[
 (PH')'+\eta(GH'+G'H/2)+(V+\eta^2 L)H=0 .
\]
Thus \(P>0\) and \(V+\eta^2 L<0\) on the complete rim for every possible \(\eta\) exclude a match. No mirror or axial symmetry of either body is used.

## proof

The two physical fields agree in the open common wedge. Taking limits there identifies their one-sided smooth jets on the actual edge. Their common jet vanishes on both walls. Boundary finite order for a nonzero real quadrature is as in reference 147 and native record 67-FP1, by boundary normal flattening and strong unique continuation. The first nonidentically vanishing transverse polynomial on the investigating arc is harmonic in its normal plane and zero on both tangent rays, proving its displayed form. The pure plane and outgoing tail give two independent real quadratures.

Put \(S=X\cos\theta+Y\sin\theta,\ K_c=X^2+Y^2,\ h=1+rS\) and conjugate the physical field by \(\sqrt h\). Through two further powers of \(r\) the tangential operators in its equation are
\[
\begin{split}
 T_0&=\partial_s^2+k^2+K_c/4,\\
 T_1&=-2S\partial_s^2-2S'\partial_s-(K_c S+S'')/2,\\
 T_2&=3S^2\partial_s^2+6SS'\partial_s+3K_cS^2/4+3SS''/2+5(S')^2/4 .
\end{split}
\]
These follow from \(h^{-1/2}\partial_s(h^{-1}\partial_s(h^{-1/2}\,\cdot\,))\) and the transverse curvature potential \(K_c/(4h^2)\). Let \(V_j\) be the coefficient of \(r^{m+j}\), starting with \(H\sin(m\theta)\). For \(1\le j\le4\) take the Fourier coefficients of the particular part to be
\[
 -\frac{[T_0V_{j-2}+T_1V_{j-3}+T_2V_{j-4}]_\ell}{(m+j)^2-\ell^2}
 \quad (|\ell|\le m+j-2)
\]
with missing terms zero. Add the two free harmonics of degree \(m+j\). At each step use the first boundary to set the cosine coefficient. Use the second boundary to set the sine coefficient for odd \(j\). For \(j=2\) the other constraint is \(c_0+c_1=0\); its free sine coefficient contributes to the \(j=4\) constraint only through that same first resonance at order \(m+2\), which is zero. It may therefore be set to zero for the calculation. At \(j=4\) multiply the remaining second-face coefficient by \(-(-1)^{m/2}\). The result is \(m/((m+1)(m+3))\) times the displayed operator.

Native record 71-MSE3c gives the exact differential-polynomial computation with arbitrary wall jets. After normalizing the second face, each frequency is \(\pm m\) plus a bounded integer. The only variable denominators from the inversions divide \(D=(m+1)(m+2)(m+3)\). Angular Taylor expansions add degree at most four per stage. After multiplying by \(D^4\) the coefficients have degree at most 32 in \(m\). Exact equality at the 33 distinct even orders from 2 to 66 proves the coefficient formula identically. Integrating the equation times \(\bar H\) gives \(\int P|H'|^2=\int(V+\eta^2 L)|H|^2\), since the real part of the transport term integrates to zero. If \(P\) is nowhere zero, the phase current \(J=\Im(\bar H H')\) also obeys \((PJ)'+\eta GJ=0\). It either vanishes identically or has a fixed strict sign.

In particular near-circular noncircular closed rims can be given \(XY>0,\ b_j=g_j=0,\ c_0=XY/4=-c_1\), and a sufficiently negative constant \(e_0-e_1\). Then \(P=XY/4>0,\ Z=-XY/4<0\), and the sign test works for every \(k>0\). These jets can be prescribed independently in arbitrarily narrow collars of two transversely intersecting smooth closed walls, starting from unequal spheres and registering a nearby oval in the transverse plane. Native records 71-MSE1–3 also give the explicit mirror-graph formula and its pressure winding restriction.

# Proposition 178. Two independent period conditions on a twisted closed crossing

## statement

At the same kind of exposed orthogonal crossing, suppose instead the frame twist \(\omega=E_1'\cdot E_2\) never vanishes. Define \(T=(c_0+c_1)/\omega\) and \(B=\omega'/(2\omega)\). A hypothetical pure match requires \(\oint T=0\). Take a periodic \(\chi\) with \(\chi'=T\) and write \(w=e^{2\chi}/\omega\). The following recursion defines wall functions \(A_0,A_2\) independent of the unknown transverse orders. Both \(\oint w A_0=0\) and \(\oint w A_2=0\) are necessary. Here \(A_2\) is independent of \(k\), and the coefficient of \(k^2\) in \(A_0\) is \((c_1-c_0)/2-2b_0b_1\).

## proof

In Proposition 177's operators replace the arclength derivation by \(\mathcal D=\partial_s-\omega\partial_\theta\), including on \(S\). The conjugated tubular metric gives precisely this replacement. At the first resonance the two-face condition of reference 147 is
\[
 2\omega H'+[\omega'+2(m+1)(c_0+c_1)]H=0 .
\]
A nonzero leading coefficient on the circle is a constant multiple of \(H_m=|\omega|^{-1/2}e^{-(m+1)\chi}\), and periodicity forces \(\oint T=0\). The two independent real physical phases have different even leading orders after a constant real change of basis.

Run the recursion of Proposition 177 on \(H_m\), keeping the actual \(c_0,c_1\) and setting the free sine coefficient at \(m+2\) to zero when computing the higher residual. Let \(R_m\) be the second-face residual at \(m+4\) after multiplication by \(-(-1)^{m/2}\). Define \(E_m=(m+1)(m+3)R_m/(mH_m)\). Interpolate \(A_0,\ldots,A_3\) at \(m=2,4,6,8\) from \(E_m=\sum_{j=0}^3(m+2)^j A_j\). This identity holds for every positive even \(m\). Indeed the only new degree contributions in the preceding certificate arise from \(\mathcal D\) and \(H_m'/H_m=-B-(m+1)T\), adding at most two per stage. After clearing \(mD^4\) the coefficients have degree less than 40. Native record 71-MSE4c checks them as exact differential polynomials at 65 even orders, including positivity-free variable \(\omega\) and arbitrary changing frame curvatures.

For clarity put \(Z=-2b_0b_1-c_0,\ P=XY/2+Xb_0-Yb_1+Z,\ G=-Xb_0'+Yb_1'-Z'\). Directly in that computation, \(w A_3\) is the derivative of \(w\omega(b_0^2-b_1^2)/2\). Likewise \(w A_1\) is the derivative of
\[
 w\left\{\frac{\omega}{2}
 (X^2-Y^2-3Xb_1-3Yb_0-b_0^2+b_1^2-BT-T^2-T'/2)-TP+G/2\right\}.
\]
The computation also gives the stated \(k^2\) coefficient. The previously free coefficient \(v(s)\) at \(m+2\) contributes
\[
 \frac{m+2}{m+3}\,\omega\,[v'+(B+(m+3)T)v]
\]
to \(R_m\). Its periodic integrating factor kills this term in the full rim integral and yields \(\oint w E_m=0\). Both odd powers integrate to zero. The different leading orders of the two real phases give two different values of \((m+2)^2\). The two claimed period equations follow.

For a finite geometric test let the rim be a radius \(R\) circle, and let the face frame turn \(n\ne0\) times at constant speed \(\omega=n/R\) relative to its radial and vertical directions. Choose the independent wall jets \(b_j=g_j=0,\ c_0=c=-c_1\ne0,\ e_0-e_1=e\), all constant. Substitution of \(X=\cos(\omega s)/R,\ Y=-\sin(\omega s)/R\) and integration give
\[
 e=\omega^2c,\qquad k^2=\omega^2-\frac1{4R^2}.
\]
Two swept transverse disks with a short independently shaped arc on each wall realize these jets on two connected embedded solid tori. If their private intervals have angular width at most \(\pi/2+\delta\) in the rotating normal plane and the tube radius is less than \(R/2\), the longitudinal Dirichlet Poincaré bound in each private room exceeds \(\omega^2\) for small \(\delta\). The required frequency then lies below the actual spectrum even when \(e\) is tuned exactly. Native record 71-MSE5 contains the full exposed-port and aperture calculation. Arbitrary smooth bodies need not contain such a crossing or obey its sector bound.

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
