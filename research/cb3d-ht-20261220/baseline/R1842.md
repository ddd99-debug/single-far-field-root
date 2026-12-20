# Transport at the two exceptional directions of a nonright exposed crossing

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any original pair \(A,B\) with equal full columns, and a regular transverse rim arc with nonorthogonal tangent planes, exposed in the sense that the common fluid sector is in the unbounded common exterior. Use arclength \(s\), point \(p(s)\), unit tangent \(e\), wall \(A\) normal \(e_2=\nu_A\), and the perpendicular tangent \(e_1\) to \(A\) chosen so that the ray of \(B\) into \(G_A\) makes the acute angle \(\alpha\) with \(e_1\). Write
\[
 e'=\kappa_1e_1+\kappa_2e_2,\quad \tau=e_1'\cdot e_2,\quad
 K=k^2+(\kappa_1^2+\kappa_2^2)/4 .
\]
In transverse coordinates \(t,X\) along \(e_1,e_2\), assume two independent real linear combinations of the actual quadratures have respective first transverse terms
\[
             c_j(s) H_{n_j}(t,X),\qquad
 H_n(t,X)=\Im (t+iX)^n,\qquad j=1,2 ,
\]
of constant degrees \(m=n_1\le n_2=l\) with real \(c_j\ne0\) on the arc. As usual the displayed polynomial is extended by its real coefficients for complex arguments. Put \(d_j=c'_j/c_j\). The angle is constant with \(m\alpha,l\alpha\in\pi\mathbb Z\).

The following tests each imply that for every compact subarc on which the test holds, all sufficiently short positive transverse offsets \(y_\delta=p+\delta e_1+O(\delta^2)e_2\) on the actual wall \(A\) are points of local real analyticity of that wall and of continuation of its actual field through it. They need not be exposed points of \(A\).

* **Different orders, \(m<l\).** With \(u\) real put
\[
 T_j(u)=-(n_j-1)u^2+2d_j u-
 \frac{c_j''/c_j+K-\tau^2}{n_j+1}
            -i\left(\tau'+\frac{2\tau d_j+\tau'}{n_j+1}\right).
\]
Require \(T_2(u)-T_1(u)\ne0\) for every real \(u\) at each foot. In particular a nonzero difference of the imaginary parts suffices. This includes constant leading phase, with no assumption on twist. The same test works on exchanging the two walls.
* **Equal orders, \(m=l\), with \(W=c_1c_2'-c_2c_1'\ne0\).** A nonzero \(\tau\) suffices. When \(\tau\) is identically zero on the arc, put \(F=W'/W,\ \zeta=e^{2i\alpha}\) and \(\omega=(\kappa_1-i\kappa_2)/2\). In coordinates \(a=t+iX,\ b=t-iX\), write the formal transverse sections of the two walls at each foot as
\[
              a=b+\gamma b^2+\cdots,\qquad
              a=\zeta b+\eta b^2+\cdots,
 \quad P+Q=-\gamma,\qquad \zeta P+Q=-\eta/\zeta .
\]
These equations define \(P,Q\). Require
\[
 I=\Im\left[(\zeta+1)\left(2P'-\omega'
                   +\frac{F}{m+1}(\omega-P)\right)
                        +\frac{2(m+2)}{m+1}\omega'\right]\ne0.          \tag{1}
\]
Use the test in the recomputed frame for the opposite wall. All conditions on subarcs are understood in the given regular open regime.

The conclusion uses the physical field at the one specified experiment. These are local tests and do not exclude the case of two real walls with dependent data in some tangential directions. Right angles and disjoint walls are not covered.

## Proof


We first detail the estimates invoked in Lemma I for the true complex continuations. Write the two components for \(A\) as \(U^+=U_A,\ U^-=\overline{U_A}\). They have smooth extensions to all real space with Helmholtz residuals flat on the wall and supported in \(\bar A\). In a compact collar extend the smooth normal Taylor jets to the inner side by summing their Taylor monomials with cutoffs equal to one at the wall and supported close enough that the \(j\)-th term and its derivatives through order \(j-1\) are bounded by \(2^{-j}\), then cut off farther inside. The planes plus outgoing and incoming volume potentials of the negative residuals equal these extensions by whole-space uniqueness. At a target \(Z=P+iV\) write its characteristic circle for the real points \(y\) with \((Z-y)^2=0\). It is the circle of center \(P\), radius \(|V|\) in the plane perpendicular to \(V\), a singleton if real. When the circle lies outside the closed material continue the volume representation from real points along paths of such targets, by the roots continued simultaneously over the compact source set. Its jets agree there with the corresponding genuine continuation by local identity.

For interior sources \(y\), writing \(l\) and \(r\) for signed component along \(V\) and perpendicular length of \(y-P\),
\[
 |(Z-y)^2|^2=(l^2+(r-|V|)^2)(l^2+(r+|V|)^2).
\]
Hence \(|(Z-y)^2|\ge\operatorname{dist}(y,\partial A)^2\) for all these targets and their contact limits. All fixed derivatives of the kernels on a bounded target set cost at most fixed inverse powers of this wall distance, absorbed by flatness. At \(Z=p+O(\delta)\) on lifts reached by paths of targets that stay \(O(\delta)\) from \(p\) starting at real points, the sources within wall distance \(C\sqrt\delta\) contribute \(O(\delta^N)\) to each fixed jet for arbitrary \(N\), also in the base Taylor coefficients. For the other sources the roots are near positive along the whole path since \((Z-y)^2/|p-y|^2=1+O(\sqrt\delta)\) there. Taylor expansion on the straight segment to \(p\) uses the same integrable dominations for those sources; the Taylor jets at \(p\) are the true smooth real ones by one-sided real approach. This proves the finite-order expansions on ordinary contacts and open sides used below. Uniformity on compact subarcs follows from the fixed smooth bounds and normal collars.

The two local computations below are included with their own notation. All assumptions about nonvanishing leading transverse order have been stated as hypotheses, so no density theorem for regular arcs is needed. The argument below uses only the varying-phase part.

### Lemma I. An entire circle of positive short roots at an actual nonorthogonal crossing

## statement

Let two original bodies \(A,B\) have equal full columns, and take an exposed transverse rim whose two tangent planes are not orthogonal. Choose a regular open subarc on which the first nonzero transverse degree \(m\) of the physical total is constant with nonvanishing coefficient.  Parametrize the arc by arclength \(s\), point \(p(s)\), tangent \(e\). Put \(e_2=\nu_A\) and choose \(e_1\) tangent to \(A\), orthogonal to the rim, so the \(B\) tangent ray pointing into the \(A\) fluid is \(\cos\alpha\,e_1+\sin\alpha\,e_2\) with \(0<\alpha<\pi/2\). The angle is locally constant as recalled below. Write \(a=\cot\alpha\). On \(A\) in the normal section take
\[
             y_\delta=p+\delta e_1+O(\delta^2)e_2,\qquad \delta>0.
\]
For all sufficiently small \(\delta\), **every** unit tangent \(v\) to \(A\) at \(y_\delta\) has a simple regular common root
\[
 Z=y_\delta+\delta L_\delta(\nu_A(y_\delta)+iv),\qquad
 L_\delta=\frac1{a-i(v\cdot e_1)}+O(\delta).
\]
Its circle touches \(A\) only at that foot with strict quadratic clearance, and \(\Re L_\delta\) stays bounded below by a positive constant. The common graph arrives there from the actual zero sheet on the \(B\) wall in the local \(A\) fluid. All statements are uniform on compact regular subarcs. They apply also after exchanging \(A,B\). The contacts are local to the seam and need not be global supports.

## proof

The two fields agree on the unbounded exterior sector by Rellich. Their smooth jets agree on the rim from that sector. Near it the fluid side of \(B\) adjoining the part of its wall inside the \(A\) fluid belongs to this sector. Thus \(U_A\) vanishes on that part of the \(B\) wall. This uses only local transversality and exposure. In coordinates \(p(s)+t e_1(s)+X e_2(s)\) put
\[
        H_j(t,X)=\frac{(t+iX)^j-(t-iX)^j}{2i},\qquad
        C_j(t,X)=\frac{(t+iX)^j+(t-iX)^j}{2}.
\]
The degree \(m\) transverse polynomial is harmonic since the transverse Laplacian is the only part lowering degree by two. Its two ray zeros give \(A_0(s)H_m\) with \(A_0\ne0,\ \sin(m\alpha)=0\). Thus the angle is locally constant. In all three fixed coordinates at \(p\), the homogeneous degree \(m\) term is the same: all lower transverse coefficients vanish on the subarc. For the reflected component use \(\overline{A_0} H_m\). 

We describe carefully the uniform complex blow-up being used. At targets \(p+\delta Z'\) with \(Z'\) bounded and the entire characteristic circle in the own fluid of \(A\), the continuation on the short physical lift has the ordinary Taylor expansions from \(p\) in complex variables, to every fixed order, also after each fixed derivative. For the applications here the lifts arise by real approaches or paths of bounded \(Z'\) from them. Use the smooth extension with flat residual above. Outside the inner wall collar of width \(C\sqrt{\delta}\) the radicals stay on the near-positive choice throughout such paths by comparison with \(|p-y|^2\) at each source \(y\). In that collar every fixed jet of the integral is \(O(\delta^N)\) for every \(N\) by flatness and the circle distance estimate. Taylor expansion off the collar uses the same integrable bounds as above on the straight interpolation to the base. This proves the stated expansions without assuming analytic wall coordinates. Limits also hold for the ordinary tangencies below, either by the flat densities or by integration by parts on the surface.

Write the scaled target in coordinates \(X,t,z\) along \(e_2,e_1,e\). Up to \(O(\delta)\), the scaled ruling has coordinates \(L,1+i v_1L,i v_3 L\), where \(v_1=v\cdot e_1,\ v_3=v\cdot e\). Its intersection with the leading \(B\) plane \(t=aX\) is \(L=(a-i v_1)^{-1}\). This is a simple zero of \(H_m\) along the ruling, with derivative bounded away from zero uniformly, since \(X=L\ne0\) and the different linear factors of \(H_m\) meet only at \(t=X=0\).

For \(L'\) on a small closed disk about \(L\), \(\Re L'>c>0\). The actual circles at \(y_\delta+\delta L'(\nu_A+iv)\) have their supporting point \(y_\delta\) in the tangent plane there. At every other point their outward normal height above that plane is bounded below by \(c'|y-y_\delta|^2/\delta\): on the circle \(2\delta\Re L'\) times the displacement along the normal projected into the circle plane, with the appropriate fixed normalization, gives a quadratic bound. More explicitly the vector from the foot to the center is \(\delta(\Re L'\nu_A-\Im L' v)\); the projection of \(\nu_A\) onto the circle plane equals \(\Re L'\) times this vector divided by \(\delta |L'|^2\). The displacement from the foot dotted with this vector is half its squared length. The wall departs from its tangent plane by at most a fixed multiple of that square, proving the assertion and nonfocality for small \(\delta\). Such circles are accessible by a small outward translation, then contraction of the imaginary displacement in the local fluid. Equivalently for fixed small positive translation use the short path keeping the scaled center fixed and shrinking the imaginary displacement, for which the planar clearance increases as the radius decreases. In the limiting planar contact chart the derivative of clearance along this contraction is strictly positive, and this persists near contact for the actual scaled wall.

On this complex \(L'\)-disk the field is holomorphic as a uniform limit of the translated germs. Its first component divided by \(\delta^m\) differs from \(A_0 H_m(1+i v_1L',L')\) by \(O(\delta)\) with derivatives. Thus the first root \(L_\delta\) exists with the stated expansion and is uniformly simple in scaled variables.

We verify the common-graph assertion, which does not follow from the two leading polynomials alone. Write \(Z_0=(L,aL,i v_3L)\) in scaled coordinates, allowing the \(O(\delta)\) variation of \(v\); along the limiting construction take its normalized tangent projection onto \(\operatorname{span}(e_1,e)\), changing coordinates by \(O(\delta)\). The segment
\[
                  \Re Z_0+i h\Im Z_0,\qquad 0\le h\le1
\]
lies on the leading \(B\) plane. Its circle has minimum normal height \((1-h)\Re L\) over the limiting \(A\) plane since \(\Im(t,z)=(v_1,v_3)\Re L\) there. Along the segment \(X\ne0\) and the derivative of the first polynomial in the ruling direction stays uniformly nonzero. For the true scaled problem start the segment at the real \(B\) point differing from \(\Re Z_0\) by \(O(\delta)\) (vary its \(t\) coordinate) and end it at the first root just found. The new straight interpolation differs in \(C^1\) by \(O(\delta)\), and has minimum clearance at least \(c(1-h)\) in scaled units for \(h<1\). Away from the end this follows by compactness, and near the end by the nondegenerate minimum defining the smooth clearance with negative \(h\)-derivative uniformly separated from zero, since the scaled real wall converges smoothly to its plane.

Along the interpolation the scaled first function has residual \(O(\delta)\) also in its first path derivative, hence \(O(\delta(1-h))\) by its end value. Correct along the fixed complex ruling direction by \(O(\delta(1-h))\) to solve the first equation, using the uniform simple derivative and bounded second derivatives on disks of radius \(c'(1-h)\) in the open chamber. This follows directly by the one-variable Taylor estimate and Rouché on disks of sufficiently large constant times \(\delta(1-h)\), using the initial simple zero when \(h=0\). The corrections stay on the open side and are unique near zero, so they join along the path. At its real start the first regular graph is common by the actual Dirichlet wall patch. The identity theorem follows along the regular graph to the end, and the local connected adjacent side is common by the transversality of the ruling derivative as detailed just below Lemma II. Taking limits proves the result for both components.

### Lemma II. Endpoint transport

We now compute projective independence of the conormal at \(y_\delta\) and the ruling derivative at the actual short root of Lemma I. Change from the pair of total and reflected fields to the two specified real combinations, an invertible constant complex change of components. In this section \(a,b\) denote the transverse complex variables of the statement, not the cotangent of the angle used in Lemma I.

The calculations in tubular coordinates are calculations of finite jets at the real foot. The Taylor property of Lemma I allows all coordinate changes to be made with complexified Taylor polynomials of arbitrarily high fixed order, with the usual jets of their inverses. There is no assumption of analytic extension of the walls to the evaluated points. Write
\[
 x=p(s)+t e_1(s)+X e_2(s),\quad h=1-\kappa_1 t-\kappa_2 X,\quad
 D_s=\partial_s-\tau J,\qquad J=-X\partial_t+t\partial_X.
\]
For each physical component multiply by \(2i\sqrt h\), and denote the resulting jet by \(\Psi_j\). The metric is \(h^2 ds^2+(dt-\tau Xds)^2+(dX+\tau t ds)^2\). The Laplacian is
\(\Delta_{t,X}-h^{-1}\kappa\cdot\nabla_{t,X}+h^{-1}D_sh^{-1}D_s\) by the divergence formula. Hence
\[
  4\partial_a\partial_b\Psi_j=-\mathcal L\Psi_j,\quad
 \mathcal L=h^{-1/2}D_s h^{-1}D_s h^{-1/2}
                       +k^2+|\kappa|^2/(4h^2).                        \tag{2}
\]
The leading term of \(\Psi_j\) is \(c_j(a^{n_j}-b^{n_j})\), and the next term is harmonic in the two transverse variables, since the right side does not lower transverse degree. Thus
\[
       \partial_b\Psi_j=-n_j c_j b^{n_j-1}+O((|a|+|b|)^{n_j})
\]
on the jets. At the real anchor and the contact root, ratios of these derivatives compute the conormal and ruling ratios respectively. Indeed along either common zero germ the two differentials are proportional, also in the limit from the free side; the leading first component has nonzero derivative in the chosen direction. The factor \(2i\sqrt h\) is common, and terms from differentiating it contain the zero values. All such comparisons may be made to any required finite order by truncating sufficiently high before division by a quantity of polynomial size. We use only fixed orders and bounded scaled targets.

**The two endpoint directions.** Use \(w=v\cdot e\), taking \(v\cdot e_1>0\) near the first endpoint. The other endpoint follows by conjugating the real components and replacing \(v\) by \(-v\), on the local markings reached from the real side. Away from the endpoints the limiting ratio of the second-to-first derivative ratio at the target divided by that at the anchor is
\[
             \left(\frac{e^{-i\alpha}}{\sin\alpha}
                         \frac{1}{\cot\alpha-i v_1}\right)^{l-m}
\]
in the limit with \(v_1=\lim v\cdot e_1\). This follows from the leading \(b\) coordinate at the endpoint on the \(B\) ray, using Lemma I. For \(l>m\) it differs in modulus from one whenever \(|v_1|<1\). For \(l=m\), the ratio of \(\partial_b\Psi_2\) to \(\partial_b\Psi_1\) at any such scaled point is \(r(s)+O(\delta^2)\), \(r=c_2/c_1\), using its own longitudinal coordinate \(s\). Indeed the degree \(m+1\) polynomials are the same after division by \(c_j\): their difference is harmonic, vanishes on both rays by the trace identities, and \(\sin((m+1)\alpha)\ne0\). The longitudinal increment is \(i\delta w/(\cot\alpha-i v\cdot e_1)+O(\delta^2)\). If \(W\ne0\), then \(r'\ne0\), excluding dependence away from the endpoints and implying \(w=O(\delta)\) for any sequence of dependence as \(\delta\to0\).

For either order regime write \(s_0\) for the foot, \(b_0,a_0\) for the real anchor coordinates and \(b_1,a_1,s_0+z\) for the complex root coordinates. Put \(D=\zeta-1=2i/(\cot\alpha-i)\) and \(\epsilon=|w|+\delta\). We have, near the positive endpoint,
\[
 \begin{split}
 b_0&=\delta+O(\delta^2),\qquad a_1-a_0=D\delta+O(\delta\epsilon),\\
 z&=D\delta(w+i\tau\delta)/2+O(\delta\epsilon^2),\\
 b_1-b_0&=-D\delta(w^2+\tau^2\delta^2)/4+O(\delta\epsilon^3).           \tag{3}
 \end{split}
\]
For the second line use \(e\cdot \nu_A(y_\delta)=-\tau\delta+O(\delta^2)\) by the tubular formula and \(e\cdot(Z-y_\delta)=(1+O(\delta))z+O(z^2)\). For the last, take the actual null chord in the fixed frame at \(s_0\). Its \(b\) component there is
\(b_1-b_0-i\tau z b_1+O(z^2)\), since the transverse frame rotates with angular speed \(\tau\). The fixed \(a\) displacement is \(D\delta+O(\delta\epsilon)\). Thus nullity gives initially \(b_1-b_0=O(\delta\epsilon^2)\), and then
\[
 b_1-b_0=i\tau z\delta-z^2/(D\delta)+O(\delta\epsilon^3),
\]
which gives (3).

For \(l>m\), dependence also requires \(w=O(\delta)\). In fact, if \(w\to0\) but \(|w|/\delta\to\infty\), the relative change of \(\partial_b\Psi_j\) between anchor and target is
\[
        -(n_j-1) D w^2/4+o(w^2).
\]
Here the change due to \(s\) is \(O(\delta\epsilon)\), the change due to \(b\) follows from (3) by the leading term and a relative Taylor remainder \(O(\delta\epsilon^2+\epsilon^4)\), and the change due to \(a\) at fixed \(b,s\) is relatively \(O(\delta^2)\) by integrating (2). The two changes cannot agree.

**The second order at \(w=\delta u\), with \(u\) bounded.** In taking the change of \(\partial_b\Psi_j\) from anchor to target, the longitudinal and \(b\) changes, divided by its anchor value, give
\[
   D\delta^2\left(\frac{d_j(u+i\tau)}2-
                    \frac{(n_j-1)(u^2+\tau^2)}4\right)+O(\delta^3).
\]
For the remaining change at fixed \(s,b\), apply (2) at degree \(n=n_j\):
\[
 \mathcal L\Psi_j=C a^n-\bar C b^n+O(\delta^{n+1}),\qquad
 C=c_j''+(K-n^2\tau^2)c_j-i n(2\tau c'_j+\tau'c_j).
\]
This uses \(Ja=ia,Jb=-ib\). Integrating formally in \(a\) from \(a_0\) to \(a_1\), the relative change is
\[
             \frac{D\delta^2}{4n c_j}
                    \left(\frac C{n+1}-\bar C\right)+O(\delta^3),
\]
because \(\zeta^n=1\). These integrations are just evaluations of polynomial primitives, even if the connecting coordinate segment is outside the fluid. Consequently the relative change for component \(j\) equals
\[
                         \frac{D\delta^2}{4}T_j(u)+O(\delta^3).         \tag{4}
\]
In particular dependence along any sequence on the compact subarc would imply equality of the two limiting \(T_j\) at some real \(u\), after extraction. This proves the result for unequal orders under its stated test. For equal orders the imaginary difference is \(-2\tau(d_2-d_1)/(m+1)\), nonzero under the nonzero twist test.

**Third order for equal orders and identically zero twist.** Now \(\tau=0\) on the arc. At degree \(m+1\), (2) and the actual two wall traces give
\[
 \Psi_j=c_j[(a^m-b^m)+m(Pa^{m+1}+Qb^{m+1})]+O((|a|+|b|)^{m+2}).
\]
Indeed the correction is harmonic, and substitution of the two wall expansions gives precisely the two defining equations for \(P,Q\). These wall expansions exist formally because their tangent rays have nonzero \(b\) components. Reality gives \(Q=-\bar P\), since \(\Psi_j\) is purely imaginary for real coordinates. Let \(\gamma=i c\) with \(c\) real, so the anchor has \(X=c\delta^2/2+O(\delta^3)\), \(b_0=\delta-i c\delta^2/2+O(\delta^3)\). The target satisfies \(a_1=\zeta b_1+\eta b_1^2+O(\delta^3)\), by its zero value and the simple leading polynomial root at \(\zeta\), using the displayed expansion. No evaluation of a nonanalytic real wall away from the real locus is needed.

For the ratio \(R=\partial_b\Psi_2/\partial_b\Psi_1\), its formal expansion at \(a/b\) bounded is \(r(s)+O(b^2)\). At fixed \(s,b\) we have the identity
\[
             R_a=-\frac{\mathcal L\Psi_2-R\,\mathcal L\Psi_1}
                                  {4\partial_b\Psi_1}.
\]
Here \(R\) multiplies after the differential operator. We compute the change over \(a/b=1\) to \(\zeta\) with the actual endpoint corrections of order \(\delta\) in this scaled variable. The calculation can be done first changing \(s,b\) from the anchor values while keeping \(a=a_0\). Since \(z=O(\delta^2), b_1-b_0=O(\delta^3)\), this gives \(r' z+O(\delta^4)\) by the expansion for \(R\) (the derivative in \(b\) at fixed \(a\) of the correction is \(O(\delta)\)). In the remaining integral we may replace the coefficient arguments \(s,b\) by \(s_0,b_0\) up to an error \(O(\delta^4)\). The small shifts of the integration limits from \(1,\zeta\) also give \(O(\delta^4)\), since the leading integrand of order \(\delta^2\) vanishes at both limits. All estimates here follow from finite Taylor expansion on bounded sets of the scaled variable with the denominator divided by its leading, nonzero power of \(b\).

In detail
\[
 \mathcal L=h^{-2}\partial_s^2-2h^{-3}h_s\partial_s+
                     \text{scalar multiplication},\qquad
 h=1-\omega a-\bar\omega b .
\]
In the numerator above we may use \(r(s)\) in place of \(R\) through relative order one. The scalar terms then cancel through that order, and
\((c_2''-r c_1'')/(c_1 r')=F\). With \(t=a/b\) temporarily used for the integration variable we obtain
\[
 \begin{split}
 \frac{R_{\rm target}-R_{\rm anchor}}{r'}&=z+
   \frac{b_0^2}{4m}\int_1^\zeta
      [F(t^m-1)+b_0 B(t)]\,dt+O(\delta^4),\\
 B(t)&=m(FP+2P')t^{m+1}+m(FQ+2Q')\\
     &\quad+2[(F\omega+\omega')t+(F\bar\omega+\bar\omega')](t^m-1)
                           +(m+1)QF(t^m-1).
 \end{split}                                                          \tag{5}
\]
The last term comes from dividing by \(-m c_1 b^{m-1}(1-(m+1)Q b+O(b^2))\). The three integrals of \(t^m-1,t^{m+1},t(t^m-1)\) are \(-mD/(m+1), (\zeta+1)D/(m+2),-m(\zeta+1)D/(2(m+2))\), respectively. Therefore
\[
 \frac{R_{\rm target}-R_{\rm anchor}}{r'}
 =z-\frac{D F b_0^2}{4(m+1)}
   +\frac{D b_0^3}4\left[
  2Q'+\frac{\zeta+1}{m+2}\{FP+2P'-F\omega-\omega'\}
                        -\frac{2(F\bar\omega+\bar\omega')}{m+1}
                                  \right]+O(\delta^4).                 \tag{6}
\]

For the remaining longitudinal correction put \(w=\delta u\) as before. At the anchor the real normal has component \(-c'\delta^2/2+O(\delta^3)\) along \(e\), by differentiating the real graph with \(\tau=0\). In fixed coordinates the \(a\) component of \(\nu_A+i v\) is \(2i-2c\delta+O(\delta^2)\), by the transverse slope \(c\delta+O(\delta^2)\) and \(v\cdot e=\delta u\). The fixed \(a\) displacement of the chord equals \(D b_0+(\eta-\gamma)b_0^2+O(\delta^3)\) since there is no frame twist. Its fixed \(e\) displacement is \((1-(\omega\zeta+\bar\omega)\delta)z+O(\delta^4)\). Comparing components along the same ruling gives
\[
 \frac{z}{D\delta^2}=\frac u2+\delta\left[
  \frac{i c'}4+\frac u2\left(-\frac{3i c}{2}
                      +\frac{\eta-\gamma}{D}+\omega\zeta+\bar\omega\right)
                                      \right]+O(\delta^2).             \tag{7}
\]
If the ratios agree, the order-two coefficient of (6) gives
\(u=F/(2(m+1))+O(\delta)\). This estimate uses real \(u\). In the imaginary part of (6) after division by \(D\delta^2\), the real order-zero residual disappears. Using (7) and substituting this value of \(u\) in the order-one coefficient yields
\[
    0=\frac{\delta}{4(m+2)} I+O(\delta^2).
\]
For clarity, four times the imaginary coefficient before simplification is the imaginary part of
\[
 i c'+\frac{F}{m+1}
       \left(-\frac{i c}{2}+\frac{\eta-\gamma}{D}
                                 +\omega\zeta+\bar\omega\right)
 +2Q'+\frac{\zeta+1}{m+2}\{FP+2P'-F\omega-\omega'\}
                             -\frac{2(F\bar\omega+\bar\omega')}{m+1}.
\]
Use \(i c=-(P+Q)\), \((\eta-\gamma)/D=-(\zeta+1)P-Q\), and the reality of \(P-Q\). This gives (1) divided by \(m+2\), as claimed.

The nonvanishing test (1) thus excludes dependence also at these two endpoints and on all sequences approaching them. All compact-subarc assertions follow by taking converging subsequences of the feet in any contrary sequence. This proves the needed independence on the whole tangent circle.

### Passage to the physical patch

We apply the local theorem in the appendix below. For \(y_\delta\) the real conormal is \(m A_0\delta^{m-1}+O(\delta^m)\) by the transverse polynomial and the wall expansion. Its ratio with the reflected entry is therefore defined. The ruling derivative of the first component stays nonzero by Lemma I. The independence required in the appendix follows from Lemma II for the entire direction circle.

Here are details of availability and the determination. At an ordinary single contact, signed clearance is smooth by taking the minimum over the circle, by strict second variation and separation off the minimum. Its differential at the contact is \(\Re((\nu+i v)\cdot dZ)\) by differentiating \((Z-y_{\rm min})^2=0\). The two components are smooth up to this face, by the flat-density argument above (for each interior source the branch extends locally there, and the bounds are integrable at every order). Since the first field has nonzero derivative along \(\nu+i v\), the graph where it vanishes meets the face transversely: the clearance covector annihilates this complex ruling direction, so its restriction to the complex tangent plane of the graph is nonzero. A smooth local extension and the implicit function theorem give a connected one-sided graph on a smaller patch. Thus the common-graph conclusion in Lemma I extends from the constructed path to this adjacent side by analytic identity. Simplicity and these properties persist for small changes of frame by uniqueness on the interior and the same transversality.

The precise continuation condition of the appendix now holds. Small displacements along the outward normal put the ruling disks on the open side by strict clearance and its differential. The deformations from Lemma I and small nearby ones select the same signs for the actual layers because they stay \(O(\delta)\) from the rim point and the roots agree at a fixed interior source close to their positive real values. At any shared open target, the sign is fixed on the entire closed material by connectedness. Thus the ordinary open-side graphs here are the ones for the original pair on the chosen determination, also when using the combined layers of the appendix (which agree by continuation from the real end). The local neighborhoods may depend on the fixed offset. At each such point compactness supplies a finite cover of its tangent circle. Applying the smooth-wall analytic theorem in the appendix proves the result for \(A\).

When the walls are interchanged and the frame is recomputed, it changes along the rim by a constant orthogonal transformation in the normal plane, since the ray angle and signs are fixed. The leading coefficients of each degree change at most by fixed signs, the squared curvature is unchanged and the twist changes at most by a constant sign. Thus the unequal-order test is invariant (the imaginary difference may change sign). The two equal-order tests may be used in their own frames. This finishes the proof.

## Appendix. Analyticity from ordinary contacts on a smooth wall, with independent notation

# Analytic regularity at a real wall with a full circle of independent contact data

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any of the original physical experiments, \(k>0,d\in S^2\). The reference wall near \(y_0\) is only assumed smooth as in the original problem. Write \(Y=(U,\overline U)^t\) on the real own exterior and \(q=\partial_\nu Y\), with \(\nu\) the material-outward normal. Assume \(q(y_0)\ne0\). We impose the following local contact condition at each real unit tangent \(v\) there.

* On the ruling \(Z=y+\lambda(\nu(y)+iv)\) at the base frame there is a finite parameter \(\lambda_0\) with \(\Re\lambda_0>0\). Its real characteristic circle \(\{x\in\mathbb R^3:(Z-x)^2=0\}\) avoids the open material and touches the closed material only at \(y\), with strictly positive second variation of its signed exterior distance on the circle. Use these ordinary contacts also on small closed ruling disks about the parameter for nearby frames.
* The fields have the physical continuation from the open side obtained by moving the target a little in direction \(\nu(y)\), on a consistent lift along which the real characteristic circles miss the entire closed material. We mean continuation from the real own exterior along such targets, with the same square root of \((Z-x)^2\) for the two layer kernels, for every source \(x\) on the wall. Use a consistent choice locally for the disk and frame neighborhood. Either simultaneous sign locally is allowed. At the base parameter the limiting pair has a common zero with
\[
               R=\partial_\lambda Y(Z),\qquad \det(q(y),R)\ne0 .       \tag{1}
\]
It is a simple common graph from the adjacent open side: on a small disk a constant scalar component simple at the root defines a hypersurface on the open side, on which the second also vanishes, reaching this root. This holds locally for the nearby frames. No claim is made from mere pointwise simultaneous zeros.

Then the wall is real analytic near \(y_0\), and the real physical total has a Helmholtz continuation through it there. There is no convexity assumption or prior bound on the growth of derivatives. It is local and does not claim the stated contacts for arbitrary pairs.

## Proof

We use a parameter method with local translations as in the general approach to partial analyticity of elliptic systems (H. Koch and N. Nadirashvili, *Partial analyticity and nodal sets for nonlinear elliptic systems*, https://arxiv.org/abs/1506.06224). No nonlinear analytic regularity theorem is invoked. The difficulty here is a loss of derivatives on changing the tangent frame. We use two analytic maps with different mapping properties. Their derivative relation will hold only on the actual orbit of reparametrizations.

### 1. Charts and the operators

Write the wall in orthonormal coordinates as \(X(x)=(x,g(x))\), \(x\in\mathbb R^2\), on a box with closure inside the smooth chart. Take the last unit vector \(e_3\) pointing so that \(e_3\cdot\nu>0\). For each unit direction \(e\in\mathbb R^2\), a smooth fixed cutoff \(0\le d_0\le1\) supported in a small disk about the base point and one near that point, and real \(r\) small, put
\[
 X_{r,h}(x)=(x+r d_0(x)e,h(x)),\qquad
                   h(r,x)=g(x+r d_0(x)e).                             \tag{2}
\]
We vary \(h-g\) independently in a fixed high Sobolev space \(H^M\) of functions supported inside a closed subbox, extended by zero, \(M\) large and fixed. Elsewhere leave the full wall unchanged. For small real changes these are regular embeddings with the same exterior labels. In (2) with \(h=h(r)\) the surface is unchanged as a set. The cutoff disk will be chosen only after a linear estimate for the undeformed wall, which depends on neither \(d_0\) nor \(e\).

For a varying parametrization \(X\) use its induced metric \(G=(DX)^t DX\). At each \(x\) label tangent directions by a unit **coordinate covector** \(\omega\in S^1\), setting
\[
   c=(\omega^t G^{-1}\omega)^{-1/2},\qquad
            v=c\,DX\,G^{-1}\omega,\qquad v\cdot DX\,t=c\,\omega\cdot t.
                                                                         \tag{3}
\]
Here \(DX\) is the three-by-two Jacobian. The normal is given by normalized cross product. The same formulas extend to small complex changes with the square roots taken near the real ones. Use finitely many compact angle subcharts with smooth partition on the direction circle. On each take a fixed small positively oriented circle \(\gamma\) about its root in the \(\lambda\)-plane, in \(\Re\lambda>0\), and one constant invertible field basis \(L\) making the first entry simple. Shrink the real box. The first entry of \(\widetilde Y=LY\) is bounded away from zero on \(\gamma\), with precisely one interior simple zero in the ruling variable for each frame of the original box on the chart. All these assertions use ordinary smooth boundary values and holomorphy in \(\lambda\), proved below, and compactness. By (1) the independence persists.

We use the combined layers
\[
 \mathcal L_\pm\varphi(Z)=\int_{\partial H}
    \big(\partial_{\nu_p}\Phi_\pm(Z,p)\mp i\Phi_\pm(Z,p)\big)
                                                 \varphi(p)\,dS_p,
 \qquad \Phi_\pm=\frac{e^{\pm ik\sqrt{(Z-p)^2}}}{4\pi\sqrt{(Z-p)^2}},
\]
with \(H\) here the currently parametrized solid and \(p\) the source. Denote their two exterior Dirichlet traces, pulled back to the fixed surface, by the diagonal operator \(T_X\). Use componentwise \(\mathcal L_X=\operatorname{diag}(\mathcal L_+,\mathcal L_-)\). Put \(\Pi=(e^{ikd\cdot Z},e^{-ikd\cdot Z})^t\) and compute the actual fields by
\[
          Y_X=\Pi+\mathcal L_X T_X^{-1}(-\Pi|_X).
\]
Use the layers on the fixed determinations also at all contacts. For nearby parametrizations it suffices to define the branch locally by the continuation of the kernels in the perturbations from the chosen one at the base. No global complex geometry for perturbed surfaces is required.

With fixed smooth scalar amplitudes \(a(x,\omega)\) supported inside the box and angle charts, still to be specified, define
\[
  B(r,h)=\sum_{\rm charts}\int_{S^1}a(x,\omega)
          \frac1{2\pi i}\int_{\gamma}
                \frac{\widetilde Y_{X,2}(Z)}{\widetilde Y_{X,1}(Z)}
                                                \,d\lambda\,d\omega ,
                \qquad Z=X(x)+\lambda(\nu+i v).                       \tag{4}
\]
This is a function of \(x\), extended by zero. Define another map into operators on vertical increments \(u(x)\) of \(h\):
\[
 \begin{split}
  A(r,h)u={}&\sum_{\rm charts}\int_{S^1}a(x,\omega)
       \frac1{2\pi i}\int_\gamma
       \left(-\frac{\widetilde Y_{X,2}}{\widetilde Y_{X,1}^{\,2}},
                                \frac1{\widetilde Y_{X,1}}\right)(Z)
               L\,(\mathcal L_X T_X^{-1} b_X[u])(Z)\,d\lambda\,d\omega,\\
  b_X[u]={}&-(e_3\cdot\nu)\,q_X\,u,\qquad q_X=\partial_\nu Y_X|_X .
 \end{split}                                                         \tag{5}
\]
The data in the second line are supported on the fixed input subbox, with zero extension to the full surface. This definition keeps the evaluation point fixed in the layer response to the boundary data. Below we prove the following facts:
\[
 \begin{gathered}
  B\ \text{is analytic near }(0,g)\text{ into }H^{1/2},\qquad
  A\ \text{is analytic there into }\mathcal L(L^2,H^{1/2}),            \tag{6}\\
  B(r,h(r))=0,\qquad B_h(r,h(r))u=A(r,h(r))u\quad
                                      \text{for smooth }u,            \tag{7}\\
              \|u\|_2\le C\|A(0,g)u\|_{H^{1/2}}
                   \quad\text{for }u\text{ supported in a small disk}. \tag{8}
 \end{gathered}
\]
The \(L^2\) input in (6) is understood supported in the fixed subbox. The derivative in (7) is taken on the high domain of \(B\). Analyticity means a convergent local Banach space power series; the maps may be complexified. After fixing \(d_0\), the radii and estimates are uniform in \(e\), since one can vary \(re\) in a small complex two-dimensional ball.


### 2. Real boundary operators and dependence on the embedding

Here are the operator estimates we use. In a two-dimensional chart a compactly localized kernel in source displacement \(t=\rho\theta\) of the form
\[
                     \rho^{-\alpha} b(x,\theta,\rho),
                          \qquad 0<\alpha<2 ,
\]
with smooth polar amplitude has order \(\alpha-2\), its leading term obtained by taking the amplitude at \(\rho=0\). Indeed on dyadic annuli of radius \(s\le1\) a frequency derivative of order \(l\) of the symbol costs at most
\[
                     C s^{2-\alpha+l}(1+s|\xi|)^{-N}
\]
by scaling and integrating by parts on a fixed annulus. This holds with any fixed number of base derivatives. Summing gives the symbol bounds, and a factor of \(\rho\) gains one order. A homogeneous leading term may be transformed on the whole plane for its high-frequency symbol, since truncation away from the origin changes it by a rapidly decreasing high-frequency term by the same argument on outer annuli. For compactly supported symbols of order \(a\) the frequency kernel is bounded by \(C_N(1+|\xi-\eta|)^{-N}\langle\eta\rangle^a\) by Fourier transformation in the base variable. Thus the operator maps \(H^s\) into \(H^{s-a}\) by convolution bounds. Composition gives the product of leading symbols modulo one lower order: replace the outer symbol at frequency \(\eta+\zeta\) by its value at \(\eta\), using the frequency derivative for \(|\zeta|\le\langle\eta\rangle/2\) and rapid decay of the inner symbol in its base Fourier variable \(\zeta\) otherwise. All estimates at any fixed list of Sobolev orders require only finitely many derivatives of the amplitudes. We will also use them with amplitudes holomorphic in a parameter into a sufficiently high finite \(C^j\) space. The bounded linear operator estimates then give holomorphic dependence into the stated operator norms. Regular kernels away from the diagonal need just the elementary differentiated integral bounds.

By the usual single and double layer trace formulas, with our exterior normal convention, each diagonal entry of \(T_X\) is \(I/2+K_\pm\mp i S_\pm\), where the real boundary kernels of \(K_\pm,S_\pm\) have the preceding form with \(\alpha=1\). The jump \(+I/2\) on the exterior side of the double layer is the limiting plane kernel of mass \(1/2\), \(s/(4\pi(|t|^2+s^2)^{3/2})\), \(s\downarrow0\). The normal numerator in the on-surface kernel vanishes to second order. In polar coordinates the squared difference of embedded points is \(\rho^2\) times a function uniformly near a positive one, and the normal numerator is \(\rho^2\) times a smooth polar function by Taylor's formula. These factorizations depend holomorphically on \(X\) in arbitrarily large fixed finite norms by taking sufficiently many derivatives of \(X\). This proves analyticity of the trace operators on \(L^2\) and any fixed high \(H^s\) near the smooth undeformed wall.

At the real base the \(I/2\) plus compact operators are invertible. Indeed a null density is smooth by the order gain. The potential vanishes outside by radiation uniqueness and its interior trace is the negative density, by the double-layer jump. Its interior normal derivative satisfies a homogeneous impedance condition with coefficient \(i\) or \(-i\) by continuity of the double-layer normal trace and the single-layer derivative jump (interior minus exterior is the density). The imaginary part of Green's identity forces the trace to vanish. In particular the density is zero. The trace formulas used here are the classical Helmholtz jump relations; changing outgoing to incoming changes only a smooth kernel on the real surface. Invertibility on the indicated spaces follows by the Fredholm alternative and persists with analytic inverse on a small complex neighborhood by the Neumann series. At the smooth base \(T_X^{-1}=2I+\mathcal R\) with \(\mathcal R:L^2\to H^1\) bounded by the same order gain.

For completeness \(q_X\) is also analytic into any fixed finite smooth norm on increasing the input regularity. One way to see this directly is to use the identity, with \(N\) a fixed target normal and the source normal held outside the differentiations,
\[
 (N\cdot\nabla_Z)(\nu_p\cdot\nabla_p)\Phi
 = k^2(N\cdot\nu_p)\Phi
       -(N\times\nabla_Z)\cdot(\nu_p\times\nabla_p)\Phi .
\]
It follows from \(\nabla_p\Phi=-\nabla_Z\Phi\) and the equation away from the surface. Each component of \(\nu_p\times\nabla_p\) is a tangential derivative with zero surface divergence of its coefficient field (surface rotation of the gradient of a linear function). Transfer it to the density by integration by parts on the closed surface. At the target take the exterior limit with \(N=\nu\); the cross product differentiates the single-layer trace tangentially. This expresses the double-layer normal trace by single layers and at most one tangential differentiation on each side. The single-layer normal trace itself has a constant jump term and an order \(-1\) boundary kernel as before. These formulas and the incident term give the assertion by Sobolev embedding. For complexified embeddings they define the analytic extensions from real ones.

We also recall the shape derivative at fixed ambient position for a smooth real displacement \(u e_3\), extended by zero. It is the radiating or incoming homogeneous solution of the corresponding sign with trace \(b_X[u]\). To justify differentiating up to the moving wall, extend the displacement to a smooth compactly supported ambient vector field and pull back by the identity plus the small displacement. On the fixed exterior the pulled-back total satisfies the constant Helmholtz equation plus a compactly supported small second-order perturbation, with unchanged Dirichlet trace. The difference from the base total is radiating or incoming and has zero trace. The fixed solution operator for compact sources with this boundary condition is bounded from \(H^s\) sources in a fixed compact region of the closed exterior to \(H^{s+2}\) on each fixed bounded subregion up to the wall, for fixed nonnegative integer \(s\). Indeed extend the sources across the smooth boundary by a bounded Sobolev extension with compact support, take the whole-space volume potential and correct its trace by the fixed Dirichlet solution. The local \(L^2\) bound follows from the integrable volume kernel and the fixed combined layer inverse on smooth enough traces (for the present use take \(s\ge4\)); the layer with bounded density is bounded locally up to the real wall by the integrable curvature remainder and the plane jump bound. The \(H^{s+2}\) bound follows by ordinary interior and smooth Dirichlet elliptic regularity, or by the same estimates for the volume potential and homogeneous correction separately. The perturbation maps this latter space back to the source space with norm tending to zero. A Neumann series on a fixed region containing the perturbation therefore gives differentiability of the pullback there in each required finite norm. Subtracting the material transport term gives the derivative at fixed position, whose boundary trace is \(-\nabla Y_X\cdot e_3\,u\) as claimed since the total has zero trace. Away from the wall the differentiated layer formula at fixed \(Z\) agrees with this solution. It consequently agrees with \(\mathcal L_X T_X^{-1}b_X[u]\) on the indicated continuations as well: along each compact path of strict circle avoidance the same signs and differentiations of the layer are valid, and the identity propagates.

### 3. Smooth traces and analytic dependence at contact

Use \(X\) for the variable embedding, \(t\) for a small source displacement in the real chart, \(Z=X(x)+\lambda(\nu+i v)+s\nu\), and let \(s\ge0\) tend to zero. Other source points off the small neighborhood of \(x\) have squared distances bounded away from zero by the compact single-touch hypotheses. Roots there depend holomorphically on small changes of the embedding, by taking the perturbation of their fixed determinations. Locally, at \(s=0\), put
\[
        Q_t=(Z-X(x+t))^2,\qquad
        q_t=\frac{Q_t}{2\lambda c}
               =-i\omega\cdot t+O(|t|^2).                             \tag{9}
\]
For \(\omega\cdot t=0\) the real part of the quadratic term is positive, uniformly on the compact charts. In fact it is
\[
       \frac{1}{2c}
       \left(\Re(1/\lambda)|DX\,t|^2-\nu\cdot D^2X[t,t]\right)
\]
at the real base. This is strictly positive for those nonzero \(t\) by the ordinary second variation: a real circle displacement \(p\) from the touching point satisfies \(\nu\cdot p=\tfrac12\Re(1/\lambda)|p|^2\), and its tangent there is perpendicular to \(v,\nu\). That identity follows from the circle equation by projecting \(\nu\) onto the circle plane.

For \(s>0\) we add \(s/c+O(s|t|+s^2)\) to (9). In a uniform neighborhood in the complex embedding variables we have
\[
                  |q_t|\ge c_1\big(s+|\omega\cdot t|+|t|^2\big).       \tag{10}
\]
Indeed the coefficient of the linear displacement is exactly fixed by (3), and the perturbation of the rest is small relative to \(s+|t|^2\). Near \(\omega\cdot t/|t|=0\) the real quadratic term has a fixed positive margin; outside such a neighborhood either \(s\) dominates the quadratic term or the imaginary linear term dominates the errors. This proves (10) after shrinking the charts. One may use the square root of \(q_t\) cut along the negative real axis, since whenever its imaginary part vanishes the real part is positive off the singular point by these same bounds, and include a fixed consistent sign and the factor \(\sqrt{2\lambda c}\). This gives the local lift at \(s>0\), up to a constant sign on a connected chart, and the corresponding limits. These statements also give uniform bounds for the perturbed formulas for real \(s\downarrow0\).

For the unaveraged combined layers against smooth densities, split the kernel into the analytic sine part and powers of \(Q_t\) times analytic functions from the cosine. The worst power is \(-3/2\). On a small displacement disk transfer one derivative in \(\omega\cdot\partial_t\) to smooth amplitudes by
\[
       q_t^{-3/2}=-2(\omega\cdot\partial_t q_t)^{-1}
                                      \omega\cdot\partial_t(q_t^{-1/2}).
\]
The denominator is uniformly nonzero. Insert a smooth cutoff in \(t\) first. Only an integrable singularity \(O(|t|^{-1})\) remains by (10), so all these operations from positive \(s\) have the asserted limits. Arbitrary fixed ambient derivatives at the base are treated by repeating the same integration by parts on the more negative powers. For fixed chart derivatives in \(x,\omega,\lambda\) write \(t=t_1\omega+t_2\omega^\perp\) before taking derivatives in the angular variable. At fixed \(t_1,t_2\) every positive-order parameter derivative of \(q_t\) in these variables is \(O(s+|t|^2)\) by the exact leading term. The same is true of variations in \(X\) after normalization. Thus differentiated integrands after transfer remain dominated by \(C|t|^{-1}\) in all fixed parameter norms needed, with appropriate fixed higher input regularity. The holomorphic dependence on \(\lambda\) for the entire disk follows by uniform convergence on subdisks. Uniformity for derivatives and small complex perturbations follows from the formulas by domination, using a small displacement region first, then ordinary convergence off it.

In particular the contact values, considered as maps of \(r,h\), are holomorphic into any prescribed finite \(C^j(x,\omega)\) on each circle after choosing \(M\) sufficiently large. This follows also by local boundedness on a complex Banach ball and the holomorphic dependence along lines given by the integral formulas and the analytic real boundary operators. This argument only differentiates smooth chart functions in their real parameters; it does not require holomorphic angular cutoffs or evaluating an arbitrary Sobolev input at complex coordinates. The denominator on each circle stays separated from zero. Formula (4) consequently has the first property in (6).


### 4. Differentiating on the translation orbit only

Along (2) the physical body is unchanged. In particular its contact graphs in the given open frame neighborhoods are the same graphs, evaluated at the moved anchors and directions. The continued layers on these charts agree with the actual fields: a small change of the labels of the wall is a change of variables in the integral, with the signs maintained by continuity on the same open side. For \(s>0\) small the whole ruling disk shifted by \(s\nu\) lies in the open side by (10) and separation elsewhere. The first scalar component has one simple root in the disk by continuity and holomorphy. It lies on the prescribed common graph, so the ambient quotient has a removable singularity near that root by analytic division. Consequently its contour integral vanishes, and passing to the limit gives the first assertion of (7).

Differentiate the formula for the shifted contour in a smooth vertical increment at a fixed point of this orbit. The derivative due to target motion has zero contour integral. Indeed it is the ambient gradient of the quotient, contracted with \(\delta X+\lambda\delta(\nu+i v)+s\,\delta\nu\), an affine vector in \(\lambda\); the integrand extends holomorphically over the disk as just shown. At fixed target the remaining derivative is exactly the quotient row times the field response of Section 2. Taking \(s\downarrow0\) gives (5) and the second assertion of (7). Passing the derivative through this limit in (4) is justified by the holomorphic bounds and convergence of Section 3 (or Cauchy on a fixed small circle in the perturbation parameter). The layer response for each smooth \(u\) has the same one-sided limit. This argument uses the true common zero graphs only along the orbit. In particular it does not require \(B_h=A\) on a Banach neighborhood.

### 5. The averaged operator

In (5) the first operation after boundary data is the fixed real-surface inverse \(T_X^{-1}\), independent of the angular parameters. Average the subsequent contact kernels against the smooth row coefficients in (5), at first for smooth densities. We show that after averaging, the single layer has order \(-3/2\), the double layer order \(-1/2\), and both depend analytically in the corresponding fixed norms of Section 2.

For \(t=\rho\theta\) the singular kernels at \(s=0\) have the form
\[
       \rho^{-\alpha}(q_t/\rho)^{-\alpha}
          b(x,\omega,\lambda,\theta,\rho),\qquad
          \alpha=1/2,\ 3/2 ,
\]
with smooth polar amplitudes including the surface Jacobian, constants and signs, apart from nonsingular analytic terms. At angular zeros of \(\omega\cdot\theta\), use an angular coordinate \(\psi\) on the unit circle with \(\partial_\psi(q_t/\rho)\) bounded away from zero at small \(\rho\), by (9). With fixed smooth localizations, transfer one angular derivative for \(\alpha=3/2\) using
\[
    (q_t/\rho)^{-3/2}
        =-2\big(\partial_\psi(q_t/\rho)\big)^{-1}
                                  \partial_\psi(q_t/\rho)^{-1/2}.
\]
Any fixed further derivatives of the angular integral in \(x,\theta,\rho\) can likewise be put on smooth factors by repeating this transfer on the resulting negative powers. The remaining power \(-1/2\) is uniformly integrable since \(|q_t/\rho|\ge c(|\omega\cdot\theta|+\rho)\); the limiting branch is the positive-side boundary value at \(-i\omega\cdot\theta\). This computation proves smoothness of the integrated polar amplitudes down to \(\rho=0\) and their analytic dependence on the parameters into arbitrary fixed finite smooth norms by the same uniform bounds on complex perturbations. For continuity with varying \(\theta\) one can rotate the angle variable to keep the vanishing directions fixed. Away from these crossings the bounds are immediate.

To verify that the resulting locally integrable averaged kernel is the actual averaged response, first perform the angular integration for \(s>0\). For \(s/\rho\) sufficiently small the angular derivatives near the crossings remain nonzero and the same bounds apply by (9)–(10), since the scaled perturbation and its angular derivative from the shift are \(O(s/\rho)\). For larger \(s/\rho\) use (10) directly to bound the scaled negative powers. This gives the uniform integrable majorants \(C\rho^{-\alpha}\) for the averaged kernels, with no point contribution as \(s\to0\). For smooth densities the unaveraged limit is already justified in Section 3. Off-diagonal parts are smooth with analytic dependence as well. Section 2 now gives (6) for \(A\) after composing with the analytic real-surface inverse and multiplication by the smooth data factor. In these arguments only a finite number of amplitude derivatives is needed for the maps \(L^2\to H^{1/2}\) and their fixed-order estimates. One may first fix this number by the dyadic and Fourier bounds, then the corresponding finite derivatives of the quotient row and kernels, then the fixed high Sobolev order for the real density and the conormal, and lastly \(M\) sufficiently large by Sobolev embedding and the real trace estimates. No input order will increase with the subsequent Taylor order.

We compute the symbol for \(A(0,g)\) explicitly. At \(t=0\), the source normal derivative of \(Q_t/(2\lambda c)\) with respect to the ambient source is \(-1/c\). The leading double layer, acting on coordinate area \(dt\), is therefore
\[
       \frac{\varsigma\,\sqrt{\det G}}{4\pi\sqrt{2\lambda c}}\,
                 \frac{1}{2c}\,(-i\omega\cdot t+0)^{-3/2},
\]
where \(\varsigma=\pm1\) is the common sign of the local determination on a chart. The angular averaging was taken with \(d\omega\) the ordinary coordinate arclength. To compute the Fourier symbol test by \(e^{i\xi\cdot t}\) and use the distribution identity
\[
       (-i\omega\cdot t+0)^{-\alpha}
           =\lim_{\epsilon\downarrow0}
             \frac{1}{\Gamma(\alpha)}\int_0^\infty
                    \ell^{\alpha-1}e^{-\epsilon\ell+i\ell\omega\cdot t}\,d\ell .
\]
The Fourier transform after angular integration at \(\xi\ne0\) evaluates the amplitude at \(\omega=-\xi/|\xi|\) with factor \((2\pi)^2|\xi|^{\alpha-2}/\Gamma(\alpha)\), by changing to the polar frequency \(-\ell\omega\). The angular boundary value used in the polar amplitude computation is exactly this one; it follows also by the preceding angular transfer with constant \(\epsilon>0\) and a limit, dominated by \(C\rho^{-\alpha}\) after angular integration. Thus the coefficient of \(|\xi|^{-1/2}\) is a nonzero smooth factor in \(x,\omega\) times \(\varsigma\lambda^{-1/2}\), before the contour and the boundary input.

At the base the input density equals \(2b_X[u]\) modulo an \(H^1\) error bounded by \(\|u\|_2\). In the contour calculation write \(\widetilde R=L R\) at the marked root \(\lambda_*(x,\omega)\). The row in (5) has just a simple pole there at most, with residue
\[
                  \ell=\widetilde R_1^{-1}
                               (-\widetilde R_2/\widetilde R_1,1).
\]
In fact the second entry of the field vanishes too. All factors of the leading layer coefficient in \(\lambda\), including \(\lambda^{-1/2}\), are holomorphic on the closed disk with consistent branches. The resulting leading scalar besides the amplitude \(a\) and \(|\xi|^{-1/2}\) is consequently a nonzero smooth factor times
\[
               -2(e_3\cdot\nu)\,\varsigma\lambda_*^{-1/2}
                                           \ell L q .
\]
It never vanishes by (1). Choose the amplitudes \(a\) at the outset by dividing a smooth angular partition of unity by the full leading scalar on each chart, and multiplying by a spatial cutoff \(\chi\) equal to one on a neighborhood of the input disk. The choices are fixed, with no subsequent dependence on \(r,h\). The principal symbol is now \(\chi(x)|\xi|^{-1/2}\).

Applying a tangential order \(1/2\) multiplier cut off at low frequencies, with interior spatial localization, yields the identity on functions supported in a fixed smaller region, modulo a compact operator from \(L^2\) to \(L^2\) there. This follows by the order estimates of Section 2: all lower terms gain at least one order after this composition, including the real density error, and the output is compactly localized. Equivalently apply a left spatial cutoff equal to one on the region and take the frequency multiplier with high symbol \(|\xi|^{1/2}\), using the composition estimate. For inputs supported in disks shrinking to the base point, the norm of that compact remainder on such inputs tends to zero. Otherwise a sequence of supported unit vectors converges weakly to zero by absolute continuity of the integral, contradicting compactness. Absorb it by choosing a sufficiently small fixed disk. This proves (8).


### 6. Localizing the Taylor coefficients without assuming a derivative bound

Choose a fixed smooth \(0\le d\le1\) supported inside the small disk of (8), one on a still smaller disk, such that \(d^\alpha\) is smooth uniformly to each fixed order for \(1\le\alpha\le2\). One can take \(d=\exp(-\psi)\) inside its support disk, with \(\psi\ge0\) smooth, zero on the smaller disk and equal to the reciprocal of the difference of the squared boundary radius and squared distance to the center near the outer edge. Extend \(d\) by zero. This cutoff has no relation to the illumination direction. Put
\[
       p_j=2j-\sqrt j,\qquad
       M_j=\sup_{|e|=1}\left\|\frac{d^{p_j}\partial_e^j g}{j!}\right\|_{L^2}
                                   \quad(j\ge1).
\]
Take zero extensions of these weighted functions outside the chart. Let \(B_0\) be a large fixed integer as chosen below. If the quantities
\[
               \big((1+j)^{B_0}M_j\big)^{1/(j-B_0)},\qquad j>B_0,
\]
are unbounded, take successive record indices \(m\to\infty\), with record \(H\to\infty\). Put
\[
              w_j=H^{(j-B_0)_+}(1+j)^{-B_0}.
\]
Then \(M_m=w_m,\ M_j\le Cw_j\) for \(1\le j\le m\), the constant just covering fixed low orders.

At this record choose the actual orbit (2) with
\[
          d_0=d^{p_m/m}=d^{2-1/\sqrt m},\qquad
             h_j=\frac{d_0^j\partial_e^j g}{j!}\quad(j\ge1).
\]
These are its ordinary Taylor coefficients of positive order. The maps in (6) have uniform analytic bounds for these choices: the increments \(r d_0 e\) are bounded linear functions of \(r\) uniformly in the fixed high input norm, and all embedding operations of Sections 2–5 take place on one fixed neighborhood of the original embedding. The operator in (8) is unchanged. The identity (7) holds for each such orbit. We use only finite Taylor expansions at zero and assume no convergence of the orbit series. Because \(p_j/j\) increases, \(\|h_j\|_2\le M_j\) for \(j\le m\), with the directional supremum equal to \(M_m\) at \(j=m\).

**Low indices in the high space.** For \(j\le m/2,\ j\ge1\) we have
\[
 \|h_j\|_{H^M}+\mathbf1_{\{j=1\}}
     \le C H^{(j+M-B_0)_+}(1+j)^{-B_0+P},                             \tag{11}
\]
with fixed \(P\) depending only on \(M\). Indeed for sufficiently large \(j\) and \(0\le l\le M\),
\[
    j p_m/m-M-p_{j+l}
       =\sqrt{j+l}-j/\sqrt m-M-2l
                  \ \ge\ (1-1/\sqrt2)\sqrt j-3M\ \ge0.
\]
After up to \(M\) spatial differentiations, in a term with \(l\) extra derivatives of the field the factor from the cutoff and its derivatives is bounded by \(C(1+j)^M d^{j p_m/m-M}\), by ordinary differentiation on \(d>0\) and smoothness across the zero set. Thus we have the required power \(d^{p_{j+l}}\) for **all** such lower slots. Mixed field derivatives with \(l\) fixed exceptional coordinate slots and \(j\) slots in direction \(e\), after this weight, are bounded in \(L^2\) by \(C(1+j)^{2M+2}(j+l)! M_{j+l}\). In detail, form the homogeneous polynomial in directions \(D_a^{j+l}g\) times that weight, as an \(L^2\)-valued polynomial. Its norm on the unit circle is bounded by \((j+l)! M_{j+l}\). Up to \(M\) ambient polynomial derivatives at the unit circle cost a fixed polynomial by homogeneity for radial derivatives and the trigonometric degree bound for angular derivatives (apply the scalar bound by duality). Dividing by the falling factorial gives the mixed estimate. The factorial ratio after division by \(j!\) costs at most another \(C(1+j)^M\). Use \(j+M\le m\) at sufficiently large records. The finitely many remaining small \(j\) use only fixed smooth bounds uniformly in the cutoffs. This proves (11) with, for example, \(P=6M+6\). The slowly increasing exponents \(p_j/j\) supply the fixed loss of spatial derivatives while keeping a nonempty fixed region where the weight is one.

Choose \(B_0\) so large that, with \(D_0=B_0-M,\ b=B_0-P\),
\[
                  3D_0/2>B_0,\qquad b>1,\qquad 2b>B_0+2 .
\]
All analytic maps in (6) have Taylor multilinear coefficients of degree \(l\) with norm \(\le C^{l+1}\), uniformly in \(e\), by Cauchy and polarization (the latter costs at most \(l^l/l!\)). For the input path \(z(r)=(r,h(r)-g)\) write \(z_j=(\mathbf1_{\{j=1\}},h_j)\). Translation of the maps by \(g\) in the second variable is understood. At degree \(m\), all expansions are finite by the ordinary chain rule.

The coefficient of (4) on the orbit is zero. In the terms of this coefficient containing a slot of index \(j>m/2\) that slot is unique and is a pure \(h_j\) slot. Their sum is **exactly**
\[
                   \sum_{m/2<j\le m}[r^{m-j}]A(r,h(r))\,h_j .         \tag{12}
\]
Indeed marking the unique slot and summing all its possible positions is differentiation of the Taylor series of \(B\) in its second argument, applied to \(h_j\). In the coefficient of the remaining degree \(m-j\) all slots have smaller indices automatically. Now (7), differentiated in the real parameter for each fixed smooth \(h_j\), gives (12). This replacement before estimating the coefficient is essential: the largest slot requires only its \(L^2\) norm in (12).

We estimate in \(H^{1/2}\). For \(j>m/2,\ j<m\) use \(w_j/w_m\le 2^{B_0}H^{-(m-j)}\) for large \(m\). The Taylor expansion of \(A\) on the lower slots and (11) bound the sum of the corresponding norms, divided by \(w_m\), by
\[
             C\sum_{l\ge1}
                \left(C\sum_{i\ge1} H^{-\min(i,D_0)}(1+i)^{-b}
                                                    \right)^l=o(1).
\]
Indeed a product of \(l\) lower indices of sum \(m-j\) has precisely the stated powers after charging \(H^{-(m-j)}\); dropping their sum constraint gives this upper bound.

In all terms of the original \(B\) expansion with every slot of index at most \(m/2\), take (11) on **all** slots. For ordered positive indices \(i_1,\ldots,i_l\) of sum \(m\), \(l\ge2\), the cost divided by \(w_m\) is at most
\[
          C^{l+1}(1+m)^{B_0}
              H^{B_0-\sum \min(i_a,D_0)}
                          \prod_{a=1}^l(1+i_a)^{-b}.
\]
Split after the first partial sum reaching \(m/4\). Both group sums are between \(m/4\) and \(3m/4\), so \(\sum \min(i_a,D_0)\ge2D_0\) for large \(m\), and the sum is also at least \(l\). The \(H\) factor is therefore bounded by \(H^{B_0-3D_0/2-l/4}\). The convolution of \(l'\) copies of the positive-index sequence \((1+i)^{-b}\) at sum \(n\) is bounded by \(C_b^{l'}(1+n)^{-b}\) by induction, splitting a two-factor convolution at the midpoint and using summability. Apply this on the two groups, allowing at most \(l\) split positions and \(m\) group sums. The upper bound after summing is
\[
      C(1+m)^{B_0+1-2b}H^{B_0-3D_0/2}
                            \sum_{l\ge2}l(C' H^{-1/4})^l=o(1).
\]
The estimates hold uniformly for the directional parameter and for the cutoff chosen at each record. No high-space estimate has been used on an index above \(m/2\).

The only term remaining in the zero coefficient up to \(o(w_m)\) is \(A(0,g)h_m\). By (8) this gives \(M_m=o(w_m)\), a contradiction. Hence \(M_j\le C^{j+1}\) at all orders. On the fixed disk where \(d=1\), this is the analytic factorial bound in \(L^2\) for real directional derivatives. Ordinary polarization of symmetric tensors costs at most \(j^j/j!\le e^j\). Fixed interior Sobolev embedding with two additional derivatives gives the same type of factorial bounds in supremum norm on a smaller disk. Taylor's theorem proves analyticity there. Finally analytic Dirichlet boundary regularity for the constant-coefficient Helmholtz equation on an analytic wall with zero data gives the analytic extension of the true field through the patch. This proves the theorem.

