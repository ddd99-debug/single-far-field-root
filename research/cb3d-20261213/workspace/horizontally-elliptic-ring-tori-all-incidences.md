# Identification of horizontally elliptic solid ring tori at one prescribed plane, including axial incidence

## Statement

A material in the following family is the solid swept out by revolving
\[
       \frac{(\rho-R)^2}{a^2}+\frac{(z-z_c)^2}{b^2}<1,\qquad
                    R>a\ge b>0
\]
about the \(\rho=0\) line, in some rigid cylindrical coordinate system. The horizontal meridian semiaxis is at least the axial semiaxis; the circles \(a=b\) are included. The line, position, \(R,a,b\), and incidence relative to the line are unknown. All are original smooth three-dimensional CB sound-soft materials, with connected material, entire compact smooth embedded one-sided boundary and connected own fluid.

For every preassigned \(k>0\) and every single preassigned coefficient-one incident plane \(e^{ikd\cdot x}\), its complete complex FF4 uniquely identifies a member **among this whole family**. The two compared ellipses may have different focal lengths, shape ratios, centers and scales. At a nonaxial incidence the previously established conclusion is stronger and permits every smooth CB competitor. The new assertion concerns the axial comparison, including a circular versus a strictly elliptic section. It does not assert general axial or unrestricted CB uniqueness.

## Proof

If either material is illuminated nonaxially, apply the whole smooth-competitor theorem nonaxial-body-of-revolution-singleton.md, native 20261129T093242Z_511638d98218. It suffices to handle axial incidence. Put \(d=e_z\). The reference datum is invariant under rotations about its actual axis after centering the observed far-field phase there. On the competitor's connected fluid the corresponding angular Killing derivative of its total vanishes: it is zero in the common far region by Rellich, commutes with Helmholtz, and hence is zero everywhere in that fluid. Its wall trace is \((X\cdot\nu)\partial_\nu U=0\); the conormal is nonzero on a dense set by Cauchy uniqueness on open patches. The Killing flow preserves the whole compact smooth wall and its bounded material. The axes of the two axially illuminated rings are parallel to \(d\); if two different parallel lines preserved the same compact body, their two half turns would supply a nonzero translation symmetry. Thus the axes coincide. Both physical fields are azimuth independent.

Write \(c=\sqrt{a^2-b^2}\) for a strictly elliptic section and \(p_0>0\) for the unique number satisfying \(a=c\cosh p_0,\ b=c\sinh p_0\). Set \(f=R+c\), its right focus radius. For a circle set \(c=0,f=R\). We first recover the common right focus circle including its height. We then compare the two full complexified zero boundaries on a common set of real characteristic coordinates. The branch at the focus will matter in this comparison.

**Continuation of one elliptic ring.** Work for now with \(c>0\), \(z_c=0\), restoring the height by translation and its constant plane phase. With \(\alpha=\rho+iz,\ \beta=\rho-iz\), the weighted total \(\psi=\sqrt{\rho}\,U\) obeys
\[
 \psi_{\alpha\beta}=-\tfrac14\{k^2+(\alpha+\beta)^{-2}\}\psi .
\]
Take the signed characteristic coordinates
\[
           \alpha=R+c\cosh s,\qquad \beta=R+c\cosh t.                 \tag{2}
\]
Their pullback \(B\) has mixed derivative \(B_{st}=W(s,t)B\), where
\[
 W=-\tfrac14 c^2\sinh s\sinh t\{k^2+
                   (2R+c\cosh s+c\cosh t)^{-2}\}.                    \tag{3}
\]
There is one real-analytic field \(B(s,t)\) on the **entire real \((s,t)\) plane** reached from the physical branch \(s,t>p_0\). It vanishes on \(s+t=2p_0\). Negative values of a coordinate specify analytic continuations across its fold; their two signs must not be identified as field branches.

Here are the continuation details. Analytic Dirichlet regularity at the real analytic wall and the analytic Cauchy problem give a uniform real interior collar. Use both actual Cauchy data of the continued scattered field on the smaller confocal ellipse \(p_0-\delta>0\), rotated around the same axis, in its outgoing Green representation. Fix a real angle \(\vartheta\) with \(\cos\vartheta>0\), including zero. Initially use \(s=p_0+i\vartheta+x,\ t=p_0-i\vartheta+y\), near the real \(x,y\) axes with \(\Re x,\Re y>-\delta\) (shrinking \(\delta\) slightly if needed). On any compact interval of these real offsets we can take narrow complex rectangles so that \(\Re\alpha,\Re\beta>0\). Neither independent coordinate meets the positive signed smaller source ellipse: its exterior is parametrized by \(R+c\cosh(\sigma+i\theta)\), \(\sigma>p_0-\delta\), with the usual unique positive elliptic radius off its focal segment. Nor does either coordinate meet any negative-radius mirror of the smaller source ellipse, since all its radii are positive. The axisymmetric angular source integral therefore continues holomorphically on these simply connected initial rectangles. Explicitly at source meridian \((r',z')\) its angular-distance polynomial is
\[
   \rho^2+r'^2+(z-z')^2-\rho r'(\eta+\eta^{-1}).
\]
Its two roots on \(\mathbb C^*\) collide only when \(\alpha=\pm r'+iz'\) or \(\beta=\pm r'-iz'\), and \(0,\infty\) stay distinct from them for \(\rho r'\ne0\). Along a compact parameter path transport the original angular contour and its square root by local isotopies of the two separated roots fixing \(0,\infty\). The contours may be chosen uniformly on small patches of the real source meridian by compactness and a partition of unity. At an endpoint they can be held fixed for nearby target values. The resulting integrals, including the source-normal derivative, are holomorphic. Homotopy continuation on the initial rectangles gives their physical branch. This is the period argument also used in round-torus-axial-rigidity.md; it does not treat a mere contour crossing as a singularity.

On \(y=-x\) the true physical wall for small purely imaginary \(x\) gives \(B=0\); the one-complex-variable identity theorem gives the full local identity. The coefficient (3) on the rectangles can be continued as far as desired in both real offsets since \(R+c\cosh(\Re s)\cos\vartheta>0\), and likewise for \(t\), with sufficiently narrow widths for each finite range. To continue the solution inward, write \(\Psi(x,y)=B(s,t)\), \(F(x)=\Psi(x,0)\), \(G(y)=\Psi(0,y)\), using the corresponding translated coefficient \(W_0\). For positive real \(u\), solve on \(0\le r,l\le1\)
\[
 T_u(r,l)=F(ru)-F(lu)+
           \int_l^r\!\int_0^l(-u^2)W_0(vu,-hu)T_u(v,h)\,dh\,dv.
\]
Near zero this is exactly the integrated equation for \(\Psi(ru,-lu)\) from its zero wall. The \(n\)-fold iterates on compact \(u\)-sets have norm at most \(M^n/n!\) because the inner variables are ordered and all signed outer intervals have length at most one. Hence \(G(-u)=T_u(0,1)\) continues holomorphically along all such real \(u\). Interchanging \(x,y\) gives \(F(-u)\). The ordinary rectangle Volterra equation with these two characteristic data, whose iterates are bounded by \((M|xy|)^n/(n!)^2\), now gives the continuation on any prescribed finite pair of offset intervals. The continuations on overlapping rectangles agree from the original germ. At \(\vartheta=0\) this gives (2)–(3) on all real \(s,t\) with the claimed full zero line.

At general \(\cos\vartheta>0\) the same construction at real equal offsets gives the physical continuation to the interior point
\[
      \rho+iz=R+c\cosh(\tau+i\vartheta),\qquad \tau>0,\quad \rho>R .
\]
The point is off the real focal segment; these positive elliptic coordinates are unique modulo the ordinary angular period. Neighboring angular charts agree by continuing along their real elliptic radial paths from the common exterior collar: equivalently take overlapping narrow complex rectangles along a compact radial interval and match their germs successively from the exterior. This gives a single-valued real analytic field wherever \(\rho>R\) off the focal segment, coinciding with the true exterior there, as the path outwards in \(\tau\) remains on that side. Together with the true fluid it therefore continues outside the compact set
\[
 K=\bigl(\bar A\cap\{\rho\le R\}\bigr)\ \cup\
              \{z=0,\ R\le\rho\le f\}.
\]
Here all sets are rotated in three-space. Cutting the continued scattered field off to zero near \(K\), keeping it at all points outside any prescribed neighborhood of \(K\), produces a compact smooth equivalent source within that neighborhood. The maximum of any horizontal linear coordinate, say \(x_1\), on \(K\) is \(f\), attained only at the corresponding point \((f,0,0)\). For a circular section the already proved flat-annulus support theorem round-torus-planar-annulus-and-support-nonattainment.md supplies an analogous compact set with maximum \(f=R\), attained only at the same height.

**Recovering the common right focus and height.** Consider the actual strictly elliptic wall arc
\[
 Z(q)=(R+a\cosh q,0,z_c-i b\sinh q),\qquad q\ge0 .
\]
Near zero, continuation of the real wall identity from purely imaginary \(q\) makes the total field zero along this path whenever there is an equivalent source avoided by the path's real characteristic circles and the start is reached from the common far germ. The circles are horizontal at \(z=z_c\), with minimum \(x_1\) equal to \(R+a\cosh q-b\sinh q\ge f\). This minimum equals \(f\) at just \(q=\operatorname{arctanh}(b/a)\), at the point \((f,0,z_c)\); it tends to infinity at large \(q\). A compact set whose \(x_1\)-maximum is \(<f\), or is \(f\) only at a point of another height, thus has a fixed small neighborhood avoiding all the circles. At \(q=0\) the starting wall cap is reached from the exterior in \(x_1>f\), away from such a sufficiently small source neighborhood. The physical kernel's roots continue there and down the whole path. At large \(q\), uniformly on any fixed compact source neighborhood, the squared distance has real part \(c^2 e^{2q}/4+O(e^q)\) and imaginary part \(O(e^q)\). Either continued square root has bounded imaginary part there, and finitely many source derivatives of the kernel have at most polynomial growth in \(e^q\). They cannot cancel the incident plane of modulus \(\exp(kb\sinh q)\). This excludes such an equivalent source. In particular comparison with the upper sets of the two rings first forces \(f_1=f_2\), using the elliptic arc for a larger elliptic focus; for a larger circular focus use its established convex-support disk of radius \(R\). If the heights differ and at least one section is strictly elliptic, apply its arc and the other's upper set with this now common maximum. Hence the heights also coincide. The two-circle case is already covered by the complete round torus theorem. For the rest take the common height as zero.

**A circular section cannot substitute for an elliptic one.** Use the elliptic ring's real signed chart (2), writing \(X=c\cosh s\). Fix \(t_0>p_0\). Along \(s\to+\infty,\ t=t_0\), the original scattered field on this chart, weighted by \(\sqrt\rho\), is \(O(e^{C\sqrt X})\). Indeed \(\beta=R+c\cosh t_0>R+a\); the true wall is in \(x_1\le R+a\), the real part of squared distance is at least \(c_1 X\) and its modulus is \(O(X)\) there. This branch is physical: start on the diagonal \(s=t_0\) in the exterior and vary \(s\ge t_0\); the physical roots stay separated there since the real characteristic circles have minimum \(x_1=\beta\). The same argument works with any fixed \(t_0>p_0\). In the strip \(0\le t\le t_0\) that same subexponential bound holds uniformly for the weighted **scattered** field. Subtract from \(B\) the explicit weighted plane; each solves (3). Its characteristic data on \(s=S_0\) are bounded for all \(t\) in the compact interval, and on \(t=t_0\) the bound has just been proved. The rectangle Volterra formula from these two sides has absolute iterates bounded by
\[
 \frac{\{C(\int_{S_0}^s c|\sinh u|\,du)(\int_0^{t_0}c|\sinh v|\,dv)\}^n}
      {(n!)^2}.
\]
Taking the supremum of the data up to \(s\) gives \(O(e^{C'\sqrt X})\).

A circular meridian with the same focus \(f\), height and radius \(a'>0\) would give the zero trace on \((\alpha-f)(\beta-f)=a'^2\) in the chart \(s,t>0\). To see the physical starting identity, continue the common diagonal exterior germ down to its rightmost point \(\alpha=\beta=f+a'\); the ellipse chart exists all the way there, and the circle has an actual analytic collar. Continue the zero trace on the connected positive real graph by the identity theorem. As \(s\to\infty\), this graph has \(\beta\downarrow f\), hence \(t\downarrow0\). The weighted plane there has modulus \(\sqrt{\rho}\exp(k(\alpha-\beta)/2)\), which exceeds \(e^{C'\sqrt X}\). This contradiction handles the mixed case.

**Two noncircular ellipses.** Choose the first ellipse's \(c,R,p_0\) as coordinates. For the other ellipse, write \(c_i>0,p_i>0\). Because its right focus is the same \(f\), its signed parameter for \(\alpha\) is
\[
 s_i=g_i(s)=2\,\operatorname{arsinh}\!\big(\sqrt{c/c_i}\sinh(s/2)\big),
\]
and likewise \(t_i=g_i(t)\). This is a real-analytic increasing odd diffeomorphism of the whole line. It matches both physical positive branches; the two continued weighted fields therefore coincide on the entire connected real \((s,t)\) plane by real analytic identity. In \(P=(s+t)/2,\ Q=(s-t)/2\) the common \(B\) solves
\[
 B_{PP}-B_{QQ}+V B=0,\quad
 V=c^2(\sinh^2P-\sinh^2Q)
       \bigl\{k^2+(2R+2c\cosh P\cosh Q)^{-2}\bigr\}.               \tag{4}
\]
One zero line is \(P=p_0\). The other is \(P=l(Q)\), the unique root of
\[
       g_i(l+Q)+g_i(l-Q)=2p_i.
\]
It is even and real analytic. Its slope has magnitude bounded strictly below one, by differentiating and using upper and positive lower bounds for \(g_i'\). At positive infinity \(l(Q)\to p_i\) and it is real analytic in \(\tau=e^{-Q}\) near \(\tau=0\): for positive large \(s\), \(g_i(s)=s+\log(c/c_i)+H(e^{-s})\) with \(H\) analytic near zero and \(H(0)=0\), by the displayed square root and logarithm formula for \(\operatorname{arsinh}\). Oddness cancels the constants in the two terms of the equation, whose derivative in \(l\) at \(\tau=0\) is 2. If \(l\) is identically \(p_0\), the two real physical meridian ellipses share an arc: complexify the local identical curves at their diagonal rightmost point and take \(s=\bar t\) there. The discrete parameters describe the same real ellipse, hence the same torus. Assume otherwise. For sufficiently large \(Q\) the signed difference \(w(Q)=l(Q)-p_0\) is nonzero and has a convergent expansion with some nonzero leading term \(c_0 e^{-mQ}\), integer \(m\ge0\). Thus \(w,w'\) are bounded and \(a_0=w'/w,\ a_0'\) are bounded even when the strip narrows exponentially.

**The normal data on the fixed line grow at most exponentially in integral mean.** On the strip between the lines set \(P=p_0+w(Q)y\), \(0\le y\le1\), and call the pulled-back field \(b(Q,y)\). In these variables (4) in its \(Q\)-time direction is
\[
 b_{QQ}-2a_0y\, b_{Qy}-D b_{yy}+(a_0^2-a_0')y b_y+M b=0,\quad
 D=w^{-2}-a_0^2 y^2,\qquad M=-V(p_0+w y,Q).
\]
Both fixed endpoints have \(b=b_Q=0\). For all large \(Q\), \(D\) is bounded below by a positive constant, \(D\asymp w^{-2}\), \(|D_Q|\le C D,\ |D_y|\le C\), and \(M\asymp e^{2Q}\) is real positive with \(|M_Q|+|M_y|\le C M\). These follow from (4), bounded \(P,w'\) and \(|w'|<1\) uniformly. Multiplication by \(\bar b_Q\) and integration in \(y\) bound the derivative of
\[
 \mathcal E(Q)=\tfrac12\int_0^1(|b_Q|^2+D|b_y|^2+M|b|^2)\,dy
\]
above by \(C\mathcal E\). In particular the mixed real part \(2a_0y\Re(b_{Qy}\bar b_Q)\) is integrated in \(y\) and has zero endpoint contribution. All other spatial endpoint fluxes vanish as well. Gronwall gives \(\mathcal E\le Ce^{CQ}\).

To bound the fixed-line normal data use a smooth multiplier \(m_0(y)\bar b_y\), \(m_0(0)=1,m_0(1)=0\), and integrate its real part in \(y,Q\) with a smooth nonnegative time cutoff equal to one on \([L,L+1]\), supported in \([L-1,L+2]\), with uniformly bounded derivative. The term \(-D b_{yy}\) yields \(D(Q,0)|b_y(Q,0)|^2/2\) at the boundary. Integrate \(b_{QQ}\) once in \(Q\) then its \(\Re(b_Q\bar b_{Qy})\) in \(y\); \(b_Q=0\) on the endpoints. The mixed term is a bounded multiple of \(\partial_Q |b_y|^2\), so integrate it in \(Q\). The potential term is integrated in \(y\), using \(b=0\) at both ends and \(|M_y|\le C M\). All volume and cutoff terms are bounded by a constant times the time integral of \(\mathcal E\). As \(D(Q,0)|b_y(Q,0)|^2=|B_P(p_0,Q)|^2\), we obtain
\[
          \int_L^{L+1}|B_P(p_0,Q)|^2\,dQ\le C e^{C L}\quad(L\gg1). \tag{5}
\]
On bounded intervals the trace is analytic. Only the positive end of (5) is needed. The proof did not assume a noncollapsing strip.

**Propagation to the actual axial plane.** Fix \(p_0<t_0<2p_0\) and let \(s\to+\infty,\ t=t_0\). Treat \(P\) as the time in (4). The zero value on \(P=p_0\) and the velocity \(g(Q)=B_P(p_0,Q)\) give
\[
 B(s,t_0)=\tfrac12\int_{2p_0-t_0}^{s}g(\sigma-p_0)\,
       {\cal R}(s,t_0;\sigma,2p_0-\sigma)\,d\sigma .                \tag{6}
\]
Here \({\cal R}\) is the solution of the characteristic rectangle equation with mixed derivative (3) and data 1 on its bottom and left sides from the indicated vertex. To derive (6), start with the one-dimensional d'Alembert formula with zero displacement and add the cone integral for \(4W B\); in \(s,t\) variables its coefficient is \(W\). Iterating and interchanging the finite integrals groups the rectangles above each emitting vertex into the ordinary Volterra series for \(\mathcal R\). Compact-cone absolute convergence follows from bounded coefficients on each finite cone. Thus no stability assertion about a sideways elliptic problem is being used.

Set \(X=c\cosh s,\ X'=c\cosh\sigma\). The lower endpoint in (6) is positive. On a rectangle emitted at \(\sigma\), if \(K_\sigma\) bounds the square root of the brace in (3), its absolutely summed Volterra series gives
\[
 |{\cal R}|\le\exp\!\left(K_\sigma
        \sqrt{(X-X')\int_{2p_0-\sigma}^{t_0} c|\sinh t|\,dt}\right).
\]
Indeed each \(n\)-term is bounded by \((K_\sigma^2\,A B'/4)^n/(n!)^2\), where \(A,B'\) are the displayed two nonnegative coordinate variations. For \(\sigma\) on a fixed compact interval the bound is \(e^{C\sqrt X}\). For all larger \(\sigma\), the second variation is at most \(e^{-2p_0}X'+C\). This follows by integrating across \(t=0\) and using \(c\cosh(\sigma-2p_0)=e^{-2p_0}c\cosh\sigma+O(e^{-\sigma})\). The maximum over \(X'\) of \((X-X')X'\) is \(X^2/4\). Also \(K_\sigma\to k\) as \(\sigma\to+\infty\), uniformly on each whole emitted rectangle: \(2R+c\cosh u+c\cosh v\ge 2R+c\cosh\sigma\) there. Choose a fixed splitting threshold sufficiently large that some \(K_*>k\) bounds every remaining \(K_\sigma\) and satisfies \(K_*e^{-p_0}<k\). The exponential for those rectangles is bounded by
\[
           \exp\{K_* e^{-p_0}X/2+O(1)\}.
\]
The uniform additive constant follows by taking the square root of \(e^{-2p_0}X^2/4+CX\). By (5) and Cauchy–Schwarz on unit intervals the integral of \(|g(\sigma-p_0)|\) in (6) is at most \(Ce^{Cs}\), a polynomial bound in \(1+X\). Equations (5)–(6) therefore bound the growth on this line strictly below \(\exp(kX/2)\) in exponential rate.

But \(t_0>p_0\) is precisely a physical exterior branch as proved above. There \(\beta=R+c\cosh t_0\) is fixed, \(\alpha=R+X\), and the weighted true scattered field is \(O(e^{C\sqrt X})\). The weighted unit incident plane has modulus \(\sqrt{\rho}\exp\{k(\alpha-\beta)/2\}\). It has exponential rate \(k/2\) in \(X\), a contradiction. The second zero line must have coincided with the first, completing the axial comparison and the stated family identification.