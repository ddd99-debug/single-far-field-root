# Two different vertically confocal elliptic ring tori cannot match one original axial plane

## Statement

Fix the actual coefficient-one plane \(e^{ikz}\), \(k>0\), and the full complex outgoing FF4 with Dirichlet data on each complete physical wall. Fix a common axis, meridian center \((R,0)\), and vertical focal length \(c>0\). Consider the genuine three-dimensional solid ring tori with meridian
\[
   \frac{(\rho-R)^2}{c^2\sinh^2 p}+\frac{z^2}{c^2\cosh^2 p}<1,
               \qquad p>0,\qquad R>c\sinh p .
\]
Their complete physical data at this one plane distinguish *every* two different \(p\), without a size, aspect ratio or frequency restriction. The same holds after axial translation with its known incident phase. Together with recovery of the two vertical focal circles, the previously verified all horizontal/circular elliptic-meridian theorem, and unrestricted identification of nonaxially illuminated bodies of revolution, this gives identification among the family of all elliptic meridian solid ring tori, with arbitrary positive vertical semiaxis and radial semiaxis less than the ring radius. The confocal comparison below needs none of the other three statements. A general smooth axial competitor need not belong to this family.

## Proof

Assume two parameters \(0<p_1<p_2\) give the same complete original datum. Their axisymmetric total fields agree on the unbounded common fluid by Rellich and unique continuation. Scale no physical parameter. Write \(\alpha=\rho+iz,\ \beta=\rho-iz\), and \(\psi=\sqrt{\rho}U\). Away from the axis
\[
        \psi_{\alpha\beta}=-\tfrac14(k^2+(\alpha+\beta)^{-2})\psi .
\]
Use a horizontal meridian chart
\[
        X=\alpha=R+c\sinh s,\qquad Y=\beta=R+c\sinh t,\qquad
        P=(s+t)/2,\quad Q=(s-t)/2.
\]
The real physical meridian of parameter \(p\) is \(s=p+i\theta,t=p-i\theta\); at \(\theta=0\) it meets the outward equatorial vertex. For real \(s,t\) in the full halfplane \(P>0\) the coordinate sum is \(X+Y=2R+2c\sinh P\cosh Q>0\). The pulled-back field \(B\) satisfies
\[
 B_{st}=W B,\quad W=-\tfrac14 c^2\cosh s\cosh t\{k^2+(X+Y)^{-2}\},
 \quad B_{QQ}-B_{PP}-V B=0,
\]
where \(V=c^2(\sinh^2P+\cosh^2Q)\{k^2+(2R+2c\sinh P\cosh Q)^{-2}\}\).

We justify that either physical torus supplies a real analytic \(B\) on this whole halfplane with zero values on the complete straight line \(P=p\). Its real analytic wall and homogeneous Dirichlet condition allow true analytic continuation into a fixed interior collar and a smooth equivalent compact source strictly inside the solid, by cutting the continued scattered field off inside the collar. In particular its maximum horizontal radial coordinate is strictly below \(R+c\sinh p\). For \(s\ge p,t=p\) or \(t\ge p,s=p\), the real characteristic circle of the complex target \(( (X+Y)/2,0,(X-Y)/(2i))\) is horizontal at height zero and has least \(x_1=\min(X,Y)=R+c\sinh p\). Thus it misses this source. Both outward characteristic data from the vertex are actual analytic continuations for every finite offset. The zero identity \(B(p+x,p-x)=0\) holds locally by analytic continuation from purely imaginary \(x\).

To extend its normal Cauchy data globally without crossing the axis divisor, consider only the triangle \(x\ge l\ge0\), with \(T(x,l)=B(p+x,p-l)\), \(F_1(x)=B(p+x,p)\). It stays in \(P\ge p\). The integrated equation and wall zero give
\[
   T(x,l)=F_1(x)-F_1(l)-\int_l^x\!\int_0^l
                   W(p+v,p-h)T(v,h)\,dh\,dv .                       \tag{1}
\]
All sampled points have \(v\ge l\ge h\). On every finite triangle iteration converges by a factorial bound from the ordering of the successive inner variables. This extends the locally correct solution on the whole triangle. The diagonal normal derivative exists real analytically for all \(l\): one may scale \(x,l\) by the diagonal parameter \(u\) on a fixed unit triangle and complexify \(u\) near each finite positive real value; (1) converges there uniformly. On the diagonal \(g(l)=B_P(p,l)=2T_x(l,l)\), and \(T_x(l,l)=F_1'(l)-\int_0^l W(p+l,p-h)T(l,h)\,dh\). Interchange \(s,t\) to obtain \(g(Q)\) for \(Q<0\); the two definitions coincide with the initial germ near zero. Now pose the ordinary one-space-dimensional wave Cauchy problem in \(P\) with zero displacement and velocity \(g(Q)\) at \(P=p\). It has a single real analytic solution on \(P>0\): each finite characteristic cone between \(P=p\) and a target stays in \(P>0\), where the coefficient is analytic and bounded on the compact cone. The d'Alembert–Volterra iteration converges there and on a complex neighborhood by deforming the finite segments affinely, using the holomorphic neighborhoods of the finite initial interval and cone. This solution agrees with the original physical germ near the vertex. Along \(s=t\ge p\) it agrees with the physical outer equatorial meridian by continuation along the real exterior radial path. The two tori therefore give identical germs at a common far diagonal point, and one identical real analytic solution on the connected halfplane \(P>0\). In particular it vanishes at both \(P=p_1,p_2\) for every real \(Q\).

On this fixed strip \(p_1\le P\le p_2\) the normal data \(g(Q)=B_P(p_2,Q)\) obey the sharp exponential-rate upper bound
\[
               |g(Q)|\le C\exp(kc\sinh Q+C Q),\quad Q\ge1.           \tag{2}
\]
Indeed \(m(Q)=kc\cosh Q>0\) gives \(V=m^2+O(1)\), \(|V_Q|\le C m^2\), uniformly on the strip as \(Q\to+\infty\) since \(p_1>0\). For \(v=B\) use the positive energy \(E[v]=\tfrac12\int_{p_1}^{p_2}(|v_Q|^2+|v_P|^2+m^2|v|^2)dP\). Both endpoints have \(B=B_Q=0\). Differentiation and the equation give \(E'[B]\le(2m+C)E[B]\): in particular \(\int|B B_Q|\le E[B]/m\) and the coefficient there is \(V+m^2\). Thus \(\sqrt{E[B]}\le C\exp(kc\sinh Q+CQ)\). For \(v=B_Q\) the same Dirichlet endpoints hold and the inhomogeneity is \(V_QB\), with norm at most \(Cm\sqrt{E[B]}\). The square-root energy inequality for this inhomogeneous equation has homogeneous coefficient \(m+C\). Integration gives the same exponential-rate bound with an enlarged \(CQ\) term, since the integral of \(m\) grows only exponentially in \(Q\). Now \(B_{PP}=B_{QQ}-VB\) has this bound in \(L^2_P\), with polynomial factors in \(\cosh Q\) absorbed into \(CQ\). The one-dimensional \(H^1\) trace of \(B_P\) at \(p_2\) proves (2).

Put \(p_0=p_2\), choose \(p_0<t_0<2p_0\), \(s_0=2p_0-t_0\) and \(Y_0=R+c\sinh t_0\). For real \(s\ge s_0\) the zero line and its normal velocity give the retarded formula
\[
 B(s,t_0)=\tfrac12\int_{s_0}^s g(\sigma-p_0)
          {\cal R}(X-X',\,Y_0-Y';\,X'+Y')\,d\sigma ,               \tag{3}
\]
where \(X=R+c\sinh s,\ X'=R+c\sinh\sigma,\ Y'=R+c\sinh(2p_0-\sigma)\). The group of rectangles above each line vertex in the d'Alembert–Volterra expansion is precisely the Riemann kernel
\[
 {\cal R}_{xv}=-\tfrac14\{k^2+(L+x+v)^{-2}\}{\cal R},
 \qquad {\cal R}(x,0;L)={\cal R}(0,v;L)=1,\quad L=X'+Y'>0.        \tag{4}
\]
Indeed each iteration integrates \(W\) on successively nested characteristic rectangles; the monotone changes \(s\mapsto X,t\mapsto Y\) absorb their two Jacobians. Grouping the absolutely convergent integrals on any finite cone gives (3), including the factor \(1/2\) from the free wave solution at zero displacement. Notice \(v=Y_0-Y'\ge0\): both coordinate maps really are monotone through zero in this horizontal chart. For \(\sigma\to\infty\) set \(\lambda=e^{-2p_0}<1\). Then
\[
 v_0:=Y_0-Y'=\lambda X'+O(1),\quad
 L=(1-\lambda)X'+O(1),\quad
 |g(\sigma-p_0)|\le C(1+X')^C e^{k\sqrt\lambda X'} .              \tag{5}
\]
The last inequality follows from \(c\sinh(\sigma-p_0)=e^{-p_0}X'+O(1)\).

We prove an exponential attenuation statement for the *Laplace transform* of (4). For \(z\) in the right halfplane put
\[
  H(z,v;L)=\int_0^\infty e^{-zx}{\cal R}(x,v;L)\,dx .
\]
For finite \(v,L>0\) this is holomorphic there by the Volterra estimate \(|{\cal R}|\le\exp(\sqrt{k^2+L^{-2}}\sqrt{xv})\). Direct transformation of (4) gives
\[
 \partial_v H=-\frac{k^2}{4z}H-\frac1{4z}
       \int_0^\infty a e^{-a(L+v)}H(z+a,v;L)\,da,\qquad H(z,0;L)=1/z .
                                                                    \tag{6}
\]
Here \(\partial_v{\cal R}(0,v)=0\) and \((L+x+v)^{-2}=\int_0^\infty a e^{-a(L+x+v)}\,da\); all exchanges are absolutely convergent for fixed \(v\). Choose \(z_{\min}<k/2\) close enough to \(k/2\) that for the large \(\sigma\) in (5)
\[
             L+v(1-k^2/(4z_{\min}^2))\ge L/2,\quad 0\le v\le v_0 .
\]
This is possible because \(v_0/L\) is bounded for the fixed \(p_0>0\). For \(G(z,v)=z e^{k^2v/(4z)}H(z,v;L)\), (6) has integral coefficient
\[
 -\frac{a}{4(z+a)}
  \exp\{-a(L+v)+(k^2v/4)(1/z-1/(z+a))\}
\]
against \(G(z+a,v)\). On \(\Re z\ge z_{\min}\) its modulus is bounded by \(a e^{-a L/2}/(4z_{\min})\), since \(\Re(1/z-1/(z+a))\le a/z_{\min}^2\). Apply Grönwall to the supremum over the real shifts \(z+a\) of the fixed starting \(z\), starting with \(G=1\). This supremum is finite on finite \(v\)-intervals by the defining Laplace integral, uniformly as the real shift tends to infinity (bound \(|z+a|\int e^{-\Re(z+a)x}|{\cal R}|dx\) using the preceding square-root Volterra bound). It follows that for all sufficiently large \(\sigma\)
\[
 |H(z,v_0;L)|\le |z|^{-1}
    \exp\{C v_0/L^2-(k^2/4)\Re(1/z)\,v_0\}.                      \tag{7}
\]
The constants can depend on \(k,p_0,t_0,R,c\). The signed plus in \(z+\lambda k^2/(4z)\) below is essential.

Consider \({\cal B}(z)=\int_{X(s_0)}^\infty e^{-zX}B(s(X),t_0)\,dX\). At first take \(\Re z\) sufficiently large. Equation (3), Fubini and (4) give
\[
 {\cal B}(z)=\tfrac12\int_{s_0}^\infty
       g(\sigma-p_0)e^{-zX'}H(z,v_0;L)\,d\sigma .                  \tag{8}
\]
For this initial exchange, absolute integration of the elementary \(\exp(\sqrt{k^2+L^{-2}}\sqrt{xv_0})\) bound against \(e^{-\Re z x}\) costs at most \(C_z\exp(Cv_0/\Re z)\) at large \(\sigma\); the strict \(e^{-\Re z X'}\) factor dominates (5). For bounded \(\sigma\) the kernel transform in (8) is holomorphic for \(\Re z>0\). By (5) and (7) the large-\(\sigma\) integral is locally uniformly holomorphic wherever, in a neighborhood of the positive real ray from \(k/2\) to infinity,
\[
        \Re z+(\lambda k^2/4)\Re(1/z)>k\sqrt\lambda .
\]
This strict inequality holds on the *whole* real ray \(z\ge k/2\): at its left endpoint the excess is \(k(1-\sqrt\lambda)^2/2>0\), and the function is increasing thereafter. Taking small overlapping discs with real part at least \(z_{\min}\) yields a holomorphic continuation of \({\cal B}\) across \(k/2\), in particular a finite limit there from above.

On the other hand this outer characteristic is physical for \(s\ge t_0\): \(Y_0>R+c\sinh p_0\), so the least \(x_1=Y_0\) of its real characteristic circles stays beyond all actual outer-wall sources. Uniformly on a fixed compact source inside that wall, the squared distances have real part at least \(c_1 X\) for large \(X\) and magnitude \(O(X)\); this follows directly by expanding \(((X+Y_0)/2-y_1)^2+y_2^2+((X-Y_0)/(2i)-y_3)^2\). The weighted scattered field is therefore \(O(e^{C\sqrt X})\). The actual single incident plane contributes exactly
\[
             \sqrt{(X+Y_0)/2}\,\exp\big(k(X-Y_0)/2\big).
\]
Its Laplace integral diverges in modulus like a positive constant times \((z-k/2)^{-3/2}\) as real \(z\downarrow k/2\), whereas the scattered remainder has a transform analytic for \(\Re z>0\). The finite initial segment is entire. On \(\Re z>k/2\) the physical transform agrees with (8) by continuation from large positive \(z\). This contradicts its finite continuation through \(k/2\). Therefore two distinct confocal parameters cannot have matched.

For the family conclusion the vertical focal-circle recovery, proved in elliptic-ring-tori-all-aspects-vertical-focal-circle-recovery.md, determines \(R,z_c,c\) and separates vertical from horizontal/circular axial rings by the two height values. The complete comparison of two horizontal or circular sections was verified in native 20261129T114259Z_ddc4eae9afef. If either ring is illuminated nonaxially, the unrestricted smooth-competitor body-of-revolution theorem from independent run 20261129T093242Z_511638d98218 applies. In the remaining axial case the axes are common by rotational covariance of the plane and unique continuation, as in the focal-circle proof. This proves the stated exact class result.

