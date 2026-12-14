# Logarithmic control of parallel escapes on the true silhouette

## Statement

Fix the original \(k>0\), unit \(d\), \(p=e^{ikd\cdot x}\), and any original bounded connected smooth sound-soft solid \(A\) with connected complete wall \(\Gamma\) and connected own exterior, of any genus. Let \(U=p+s\) be the physical total, \(s\) outgoing, \(q=\partial_\nu U\) for the normal from material to fluid. Use the two signed fields
\[
 U^\pm(X)= e^{\pm ikd\cdot X}-
     \int_\Gamma q_\pm(y)\frac{e^{\pm ik r_y}}{4\pi r_y}\,dS_y,\qquad
 r_y^2=(X-y)^2,\qquad q_+=q,\quad q_-=\bar q .
\]
The square is bilinear. Take all points \(X\in\mathbb C^3\) with the squared distances nonzero and a continuous common determination over the wall, allowing either determination. Consider points where the two holomorphic germs have a common hypersurface through the point, i.e. a nonunit common divisor. A mere simultaneous zero need not count.

Use a horizontal supporting normal \(n\perp d\) for which the support point \(y\) is unique and has strictly positive normal curvatures (the wall lies below a negative definite quadratic graph in outward-normal coordinates). Call it bad if a sequence of the indicated common hypersurface points escapes to infinity with limiting line \(y+\mathbb R d\) in the sense of Proposition 256 below. Either orientation is included. Then the bad set is relatively closed and has **length zero** in the open set of such horizontal normals. There is no hypothesis on the physical pressure at a support point and no fixed angle of approach for the escaping points.

More precisely, the following local estimate holds along the projected silhouette outside an at most countable preliminary exception. Orient its complex coordinate by \(w_0=n_0+i v_0\) for any fixed orthonormal pair \(n_0,v_0\) perpendicular to \(d\), taking both orientations separately, and put \(b_0=\bar w_0/2\). In a small arc write \(a(l)=w_0\cdot y(l)\) in planar arclength \(l\), \(\eta(l)=w_0\cdot n(l)\), \(z(l)=d\cdot y(l)\). For some large fixed \(S\), on each sufficiently small compact subarc \(I\) and all \(0<\delta<\delta_0\),
\[
 \int_I \sum_{\substack{X=s w_0+(a(l)+\delta\eta(l))b_0+z(l)d\\
                 |s|>S,\ \mathrm{common\ hypersurface}}}
                \log (|s|/S)\,dl \ \le C_I .                         \tag{1}
\]
The sum on the radial double cover includes both determinations and may count projection multiplicities of the reduced common divisor. The preliminary exception concerns only the uniform choice of a cutoff and estimate near a degenerate ruling.

Consequently for **almost every** such \(n\), the common hypersurfaces of the true continuation are bounded in the whole supporting tube
\[
                n\cdot(\Re X-y)>|(\Im X)_{n^\perp}|.
\]
This boundedness is locally uniform in the good normal, including for nearby normals not required to be horizontal. Thus the directional exclusion required by Proposition 333 extends across the incident equator except on a relatively closed null set. This is a result on the actual fixed plane's continuation. It does not settle existence of a second real zero wall.

## Proof

We include the earlier proofs of Propositions 256–260 to specify and justify the input at infinity. We use 256 for the convex-hull condition, and 260 only to deduce the last assertion on full tubes for limits with line not parallel to \(d\).

### Geometry, radial sheets and the possible identically zero restrictions

Work on one of the specified open arcs. The inverse Gauss map is smooth there by positive curvature and uniqueness on the compact wall, and \(n\mapsto w_0\cdot y\) is a regular curve. In fact the derivative of the foot in the direction of rotation of \(n\) is the inverse shape operator applied to that horizontal unit tangent, and its component along the tangent is positive. This also gives smooth exterior normal coordinates \((l,\delta)\) in the projection. Uniformly on smaller neighborhoods, for all \(Y\in\bar A\),
\[
             n\cdot(y-Y)\ge c|y-Y|^2                                \tag{2}
\]
by the strict curvature and unique support. The same holds on a full neighborhood of supporting normals on the sphere.

At one foot use a unit tangent \(v\), \(w=n+i v,\ b=\bar w/2\). Write
\[
                  X=y+s w+\alpha b,\qquad s=\tau^2 .
\]
For \(\Re\alpha\ge|\alpha|/2\), \(|\alpha|\) small, and \(|s|\) sufficiently large, the exact formula
\[
 (X-Y)^2=2s(\alpha-w\cdot(Y-y))+(\alpha b-(Y-y))^2                    \tag{3}
\]
has leading term of modulus at least \(c|s|(|\alpha|+|Y-y|^2)\), and the correction is at most \(C(|\alpha|^2+|Y-y|^2)\). At nonzero offset this gives analytic radial roots on the full exterior annulus on the \(\tau\) cover, using the square root of the leading coefficient with positive real part and the near-one root of the correction factor. Both determinations are traversed. At zero offset the fields have continuous limits on compact radial subannuli, holomorphic in \(\tau\), uniformly under small real changes of frame and foot. For example the layer singularity at the foot is bounded by \(C/|Y-y|\), uniformly integrable on small surface disks in two dimensions. The rest of the integral is continuous with the stated roots.

For \(v\perp d\) the vectors \(w\) are phase multiples of \(w_0\) for one choice of orientation. The two radial fields at \(\alpha=0\) cannot both be identically zero on the annulus, except at at most countably many feet. To prove it, the sum of the two determinations of \(U^+\) is the restriction of an entire Helmholtz field \(K\):
\[
 K(X)=2p(X)-\frac{2i}{4\pi}\int_\Gamma q(Y)
          \frac{\sin(k\sqrt{(X-Y)^2})}{\sqrt{(X-Y)^2}}\,dS_Y .
\]
This remains true in the radial limit. The second term is \(O(|X|^{-1})\) at real infinity. If both signed fields vanish identically on the annulus, then \(K\) vanishes on the whole complex line \(y+\mathbb C w_0\) by analyticity. The corresponding sum for \(U^-\) is the holomorphic conjugate \(X\mapsto\overline{K(\bar X)}\), so \(K\) vanishes also on \(y+\mathbb C\bar w_0\).

Group such feet by the finite order \(m\ge1\) of \(K\) at \(y\). Isolated points of each group are countable. At a nonisolated point of its group all order-\((m-1)\) derivatives vanish on an accumulating sequence and hence have zero derivative along \(y'(l)\). The leading homogeneous harmonic polynomial of degree \(m\) is therefore independent of the real unit direction \(T=y'/|y'|\). It is a linear combination of the two powers \((x_1\pm i x_2)^m\) on \(T^\perp\). If \(c=|T\cdot d|>0\), rotate the horizontal pair so one unit vector is in the horizontal projection direction of \(T\) (arbitrary if \(T\parallel d\)), and the other is perpendicular. Their projections on \(T^\perp\) have lengths \(c,1\) and are orthogonal. Thus vanishing on both null lines gives a two by two system with determinant up to sign \((c+1)^{2m}-(c-1)^{2m}\ne0\), impossible. Every such nonisolated point has \(z'(l)=0\).

The exceptional feet with \(z'=0\) cannot accumulate inside the arc. At any accumulation \(l_*\) all derivatives of positive order of the smooth \(z\) vanish, since otherwise \(z'\) has an isolated zero or is nonzero there. For each complex \(s\) the entire function of \(a\)
\[
                  K(s w_0+a b_0+z(l_*)d)
\]
is smaller than every power of \(|a(l)-a(l_*)|\) along the accumulating sequence. Indeed the value at \(z(l)\) is zero by the line condition, and the height difference is flat in \(l-l_*\). Arclength gives local comparability of the distances. The function is identically zero for every \(s\), contradicting the plane term on the real horizontal plane. This proves the countable exception. Outside it, arbitrarily large radial circles avoid zeros of at least one of the two limiting fields, by discreteness for that field. We use only the exception where both restrictions are identically zero.

### A holomorphic product over the projected collar

Fix a foot outside this exception. We use absolute coordinates
\[
             X=s w_0+a b_0+h d,\qquad s=\tau^2,\qquad
             a=a(l)+\delta\eta(l),\quad |h-z(l)|<c_0\sqrt\delta .   \tag{4}
\]
Take \(0<\delta<\delta_0\) and a small open interval of \(l\). The variables \(a,h\) vary in an open set of \(\mathbb C^2\). The exact identity
\[
 (X-Y)^2=2(s-b_0\cdot Y)(a-w_0\cdot Y)+(h-d\cdot Y)^2
\]
gives the same bounds as (3) for large \(|s|\), since
\[
 \Re[\bar\eta(l)(a-w_0\cdot Y)]\ge\delta+c|Y-y(l)|^2,\qquad
 |h-d\cdot Y|^2\le C(\delta+|Y-y(l)|^2).
\]
All leading coefficients stay in a fixed rotated right half-plane after shrinking the arc in the following sense: the outward normal at \(l\) varies slightly, and a common ray opposite the central normal is missed by all coefficients. A single slit plane thus suffices for the square root. The bounds and integrability used in (3) give the same continuity at the limiting foot. Absolute and foot-centered radial coordinates at zero offset differ by a unit factor and a bounded translation, so nondegeneracy applies also in (4). Choose a fixed high radial cutoff \(|s|=S\) avoiding the zeros of one signed field there on the double cover. The same circle works for (4) after shrinking all neighborhoods, by uniform convergence.

The high points of the reduced common divisor project properly, with finite fibers, over this open parameter set. Indeed for a sequence with parameters in a compact subregion, escape would give limiting null direction proportional to \(w_0\), and limiting line \(w_0\cdot Y=a\) by the displayed distance formula. This is strictly beyond a supporting line, contradicting Proposition 256. There is no whole radial fiber because of the free cutoff. The reduced divisor is locally analytic: take the common irreducible hypersurface factors of the two germs, once each, which agree as reduced divisors in overlapping charts. In the coordinates (4) the ambient change of variables is locally biholomorphic for nonzero \(\tau\). Properness and Weierstrass preparation therefore give a finite multiset of \(\tau\)'s of locally constant size, with holomorphic elementary symmetric functions. In particular
\[
                 P(a,h)=\prod_{|\tau|>\sqrt S} S/\tau^2
\]
is a nonvanishing holomorphic function of modulus at most one, with the empty product allowed. This step uses the hypersurface components only. A simultaneous zero of higher codimension would have no such persistence. Write \(L=-\log|P|\ge0\), pluriharmonic, meaning harmonic on complex lines. Its value at \(h=z(l)\) is the sum in (1).

We give details bounding the normal integrals of \(L\) because the real height of the tangent line's contact need not be an analytic function of \(l\). On smaller arcs, uniformly at the points \((a,z(l))\),
\[
                      L\le C\delta^{-N}                            \tag{5}
\]
for some fixed finite \(N\). Keep \(h=z(l)\) fixed and double \(\delta\) along the normal up to a small fixed depth. A complex \(a\)-disk of radius \(c_1\delta\) is available at each step by smooth normal coordinates and the bound \(O(\delta)\) on the change of \(z(l)\). A bounded number of Harnack comparisons for \(1+L\) suffices per doubling and the final values are uniformly bounded on a compact set. This proves (5). The same estimate holds for \(|h-z(l)|\le c_0\sqrt\delta/2\) by another disk comparison. On a slightly smaller disk in \(h\) the harmonic gradient estimate gives
\[
                    |P_h/P|\le C\delta^{-N-1/2}.
\]

In the collar choose a smooth complex extension \(H(a)\) of \(z(l)\) with \(H-z=O(\delta)\) and \(\partial_{\bar a}H=O(\delta^m)\), for an integer \(m>N+1\). Just choose a polynomial in the normal coordinate through degree \(m\) with smooth tangential coefficients. Starting with \(z(l)\), cancel successively each Taylor coefficient of \(\partial_{\bar a}H\) through order \(m-1\), possible because its normal derivative coefficient is nonzero. This graph lies in the smaller disk just used after shrinking the collar. Choose a continuous smooth logarithm \(f(a)=\log P(a,H(a))\) in the simply connected strip. Then \(|\partial_{\bar a} f|\) is bounded by the chain rule. Extending this bounded derivative by zero off the strip and convolving it with \(1/(\pi a)\) gives a bounded function \(g\), since the singularity is locally integrable and the strip bounded. The distributional identity for the Cauchy kernel implies \(f-g\) is holomorphic there, with the usual continuous representative. Hence \(L(a,H(a))\) differs by a bounded amount from a positive harmonic function on the strip, taking \(-\Re(f-g)\) plus a sufficiently large constant. Harnack's inequality in \(h\) now bounds \(L(a,z(l))\) by a constant multiple of that positive harmonic function plus a constant.

For clarity a positive harmonic function \(u\) on this planar strip has uniformly bounded integrals along smaller parallel arcs approaching the boundary. In normal coordinates write the metric as \(d\delta^2+\lambda(l,\delta)^2dl^2\), with \(\lambda\) smooth and strictly positive up to the edge. On an interval \((-b,b)\) with closure inside the chart use \(\chi=(b^2-l^2)^4\). Put \(I(\delta)=\int u\sqrt{\lambda}\chi\,dl\). The equation
\((\lambda u_\delta)_\delta+(\lambda^{-1}u_l)_l=0\) cancels the first normal derivatives when differentiating twice. Thus
\[
 I''=\int u\big[(\sqrt\lambda)_{\delta\delta}\chi
             -\partial_l(\lambda^{-1}\partial_l(\chi/\sqrt\lambda))\big]\,dl
       \le C I .
\]
The bracket is negative near the two endpoints by the leading \(-\chi''\) term, and is bounded above by \(C\sqrt\lambda\chi\) elsewhere. Integrating the inequality backwards twice from a fixed positive depth, or comparing to the solution of \(J''=CJ\) with the same data there, bounds \(I\) down to zero depth. This proves (1).

### From arbitrary escapes to all small normal offsets

We justify the transfer even for a varying direction of approach. Suppose an escaping sequence has limiting line \(y+\mathbb R d\) at a nonexceptional foot. At each point \(X_j\) minimize \(|(X_j-Y)^2|\) over \(\Gamma\) at \(Y_j\). Then \(Y_j\to y\), and for \(Z=X_j-Y_j,\ Q=Z^2\) one has \(0<|Q|=o(|X_j|)\) by the unique line touch and the normalized limiting equation of Proposition 256. Set \(\lambda=\bar Q/|Q|\). The real part of \(\lambda Z\) is a nonzero normal by stationarity, and its imaginary part has length comparable to \(|X_j|\), asymptotically perpendicular to it. The real part points outwards. Indeed on the wall the function
\(\lambda(X_j-Y)^2/|X_j|\) has at \(Y_j\) positive value tending to zero, vanishing real differential and imaginary differential bounded away from zero. On the zero-imaginary curve through this point the limiting tangent is parallel to \(d\). If the real normal pointed inward, the second derivative of the real part on this curve in arclength would be strictly negative uniformly by the positive normal curvature; the quadratic term in the distance contributes only \(O(1/|X_j|)\). Uniform smooth implicit charts would force a zero nearby. This contradicts the admissible distances.

Choose \(v_j\) in the direction of the projected imaginary part, and use the moving frame \(w_j=\nu(Y_j)+i v_j,\ b_j=\bar w_j/2\). Thus
\[
             X_j=Y_j+s_j w_j+\alpha_j b_j,\qquad
             |s_j|\to\infty,\quad \alpha_j\to0,\quad
             \arg\alpha_j\to0 .
\]
Indeed \(\lambda s_j\) is asymptotic to a positive real number in ratio, and \(2\lambda s_j\alpha_j=|Q|\). After extraction \(v_j\) tends to one of the two horizontal choices. Use the corresponding orientation in (4).

Take an arbitrarily large cutoff \(S'\) in (3) avoiding zeros of one signed field at the limiting frame and zero offset. On a connected neighborhood of that frame in the real unit tangent bundle and a small open sector \(0<|\alpha|<\delta',\ |\arg\alpha|<\pi/3\), the same cutoff works, by (2)–(3). There is no escape over compact subsets of this parameter region: every limiting offset line strictly misses the convex hull by (2) and \(\Re\alpha>0\), contrary to Proposition 256. The number of high common divisor points on the radial double cover is constant there, counting projection multiplicities. In fact the full map \(X=Y+s w+\alpha b\) for a local real frame has holomorphic dependence on \(s,\alpha\) at fixed frame. To vary the frame as well, extend the affine coefficients locally to independent complex parameters in any compact radial annulus used for counting. On the physical parameter path the local radial restrictions of the ambient reduced divisor have isolated roots, and their counts on surrounding small circles persist by the argument principle. Compactness excludes any additional points entering from large radius, and the common cutoff excludes entry from below. This reasoning applies to varying real frames without any analytic hypothesis on the real wall.

Since the sequence eventually supplies such points, they exist for the fixed limiting frame at **every** sufficiently small real \(\alpha=\delta>0\). The corresponding \(X\) lies on the fiber (4) over that foot with height \(h=z(l)\). The absolute radial modulus differs from the centered modulus by at most \(|b_0\cdot y|\). Each of these points is on one of the two determinations counted in (1), for \(S'\) sufficiently large. As the centered cutoff can be chosen arbitrarily large, the sum in (1) tends to infinity at that foot as \(\delta\downarrow0\). Constants in the cutoff transfer need not be uniform in \(S'\). Fatou's lemma proves that such feet have length zero in the chart. Countably many charts suffice for the nonexceptional feet, and the preliminary exception itself has length zero. The bad set is relatively closed by a diagonal choice from escaping sequences, since the support feet and limiting unoriented lines vary continuously and both choices of orientation are included.

### Full supporting tubes

Suppose common hypersurface points escape in the indicated tubes for a sequence of frames tending to a good frame. Every real characteristic circle
\(\{Y:(X-Y)^2=0\}\) lies in the open supporting half-space. Indeed its minimum normal height relative to the foot is the left side of the tube inequality minus its right side. The limiting line from Proposition 256 therefore lies in the closed limiting half-space: the normalized complex equations of the circles converge in \(C^1\) on compact sets to the line equation up to a nonzero scalar and have limiting real rank two, so each line point is approximated by circle points. The line meets the closed convex hull by that proposition and thus touches at the unique supporting foot, lying in the support plane. If not parallel to \(d\), its escape is impossible by Proposition 260, since arbitrarily small outward shifts miss the entire convex hull and its tangent normal curvature is positive. The parallel case contradicts goodness. This proves the claimed local uniform bound.


# Appendix — Prior proofs used above

# Proposition 256. An angular annulus estimate for every common hypersurface at complex infinity

## statement

Use one actual complete wall \(\Gamma\) with its conormal \(q\), the prescribed unit plane, and both signed integral expressions of local source 45,
\[
 U^\pm(z)=e^{\pm ikd\cdot z}-
    \int_\Gamma q_\pm(y)\frac{e^{\pm ikr_y}}{4\pi r_y}\,dS_y,\qquad
 q_+=q,\quad q_-=\bar q,\quad r_y^2=(z-y)^2.
\]
Here \(v^2=v\cdot v\) is bilinear. At every point considered all squared distances are nonzero, with a common continuous choice of roots over \(\Gamma\). Allow either lift at each point independently. Suppose that at \(z_j\), \(|z_j|=R_j\to\infty\), the two holomorphic germs have a common nonunit divisor. Then
\[
        |z_j^2|=O(R_j),\qquad |d\cdot\Im z_j|=O(\sqrt{R_j}).
\]
For every converging subsequence \(z_j/R_j\to w,\ z_j^2/(2R_j)\to t\),
\[
            w^2=0,\quad |w|=1,\quad
            t\in\operatorname{conv}\{w\cdot y:y\in\Gamma\}.      \tag{1}
\]
There is no fixed characteristic plane and no exception at \(d\cdot w=0\). This is a hypersurface conclusion, not a bound of this strength for isolated simultaneous roots. Compare the fixed nonhorizontal plane result 72-U5AR4 in native memory, and the complete radial plane arguments of Propositions 224–225.

## proof

Fix a real center \(c\). Translate coordinates by it and divide the two fields by their respective plane factors at \(c\). Put \(Y=y-c\) and \(z_j-c=r_j n_j,\ n_j^2=1\) when \((z_j-c)^2\ne0\). Let \(N=|n_j|\) using the ordinary Hermitian norm. We prove that along any subsequence on which \(|r_j|\to\infty\), \(N\to\infty\), and \(n_j/N\to m\),
\[
                   \limsup |r_j|/N\ \le\ 2\max_\Gamma |m\cdot Y|.             \tag{2}
\]
When \(N\) is bounded, escape with \(|r_j|\to\infty\) is impossible. Indeed at such points \(r_y=\pm(r_j+O(1))\) with a uniform sign by connectedness. The product of the two integral bounds is \(O(|r_j|^{-2})\) whereas the plane product is one.

Suppose (2) fails. Choose \(B>2\max|m\cdot Y|\) and \(\delta>0\) so that \(|r_j|>(1+\delta)BN\) along a subsequence. Throughout the following disk of angular vectors \(n(\zeta)\) we arrange
\[
 |n|\le K N,\quad 2\max|n\cdot Y|<(B-\epsilon)N,\quad
 d\cdot n-1=A\zeta,\quad |\zeta|\le 1+\eta,\quad 0<\eta<\delta,               \tag{3}
\]
with \(n_j\) attained in the unit disk, \(\sqrt N\le |A|\le 2N\) for large \(j\). Choose the sign of \(r_j,n_j\) so the given lift agrees with
\[
 r_y=r(1-2n\cdot Y/r+Y^2/r^2)^{1/2}
\]
at \((r_j,n_j)\) using the root near one. This is possible by the strict margin at \(n_j\), and changing sign leaves (2) unchanged, taking a further subsequence if necessary. The formula is then holomorphic on the whole disk for \(|r|\ge BN\), with a neighborhood margin. There \(|r_y|\asymp |r|\) and \(|r_y-r|\le K N\).

For (3) take \(d=e_3\) and write \(u=n_1+i n_2,\ v=n_1-i n_2,\ l=n_3\), with \(uv=1-l^2\). Interchange \(u,v\) so \(|u_j|\ge |v_j|\). Then \(|u_j|\gtrsim N\), since \(|l_j|^2\le1+|u_j|^2\). If \(|l_j-1|\ge\sqrt N\), put \(A=l_j-1\) and take
\[
       u=\zeta u_j,\qquad v=-(2+A\zeta)A/u_j,\qquad l=1+A\zeta .
\]
This is \(n(\zeta)=\zeta n_j+O(1)\) uniformly on the disk. Choose \(\eta\) sufficiently small for the margin. If \(|l_j-1|<\sqrt N\), take \(u=u_j,\ l=1+\sqrt N\zeta,\ v=(1-l^2)/u_j\). This gives \(n=n_j+O(\sqrt N)\) there. Thus (3) holds also in this case.

At every simultaneous root on this radial cylinder, removing the two factors \(e^{\pm ikr}\) gives
\[
                    |\Im g|\le K_0 N,\qquad |r|\le e^{K_0 N},
                    \qquad g=r A\zeta .                                      \tag{4}
\]
Indeed \(k|\Im g|+\log |r|\le K N\) by the individual bounds and the two opposite signs. A fiber over fixed \(\zeta\) therefore contains no whole radial component. The common divisor at the marked point restricts to a common curve there. Its local defining function cannot pull back identically to zero on an open disk times a radial neighborhood, by the same bound and radial continuation. Use the union of the one-dimensional components of the simultaneous zero set on this cylinder. It is locally closed as an analytic set, including through branch points, and the point belongs to it.

Write \(L=1+\eta,\ a=\exp(-(K_0+3)N)\), and \(D=(2K_0+2)N\). On every such curve above \(a\le|\zeta|\le L,\ |r|\ge BN\), compare the two harmonic functions
\[
  2\Re\exp\big((LBN|A|\pm g)/D\big)
       \quad\text{with}\quad \frac{\log(L/|\zeta|)}{\log(L/a)} .
\]
The first functions are positive by (4), at least one in value **each** on \(|r|=BN\) and on \(|\zeta|=a\) by (4) and \(|A|\le2N\). At the outer circle the comparator is zero. Both differences are nonnegative by the minimum principle, applied on the local curve normalizations. More explicitly a negative minimum is attained by compactness using (4) and the neighborhood margin. Constancy would propagate on a branch until a boundary is reached, since a nonconstant coordinate cannot have compact boundaryless image there.

At \(|\zeta|=1\) the comparator is bounded below by \(c_1/N\). Hence
\[
  |\Re g|\le LBN|A|+O(N\log N),\qquad
  |r|\le LBN+O(N\log N/|A|)=LBN+o(N).
\]
By the maximum modulus principle applied to \(r\), the last bound holds throughout the curve over the unit disk in \(|r|\ge BN\). The only other boundary is \(|r|=BN\), and an interior constant-radius branch projects openly to the base and must reach the boundary. This contradicts the marked root and proves (2).

If \(|z_j^2|/R_j\) were unbounded, use \(c=0\) along a subsequence with this ratio tending to infinity. The ratio is \(|r_j|/N\), contradicting (2) or the bounded angular case. Thus \(|z_j^2|\le K R_j\). Now all \(|r_y|=O(\sqrt{R_j})\) and \(\int_\Gamma |r_y|^{-1}dS\le K R_j^{-1/2}\). For the latter estimate, pass to a limiting normalized null vector \(w\). Its real and imaginary parts are nonzero independent vectors, so one real component of \((z_j-y)^2/R_j\) has a wall coordinate derivative bounded away from zero on each of finitely many small charts. Integration of the inverse square root of its absolute value proves the bound as in source 45. The larger incident modulus gives the stated bound on \(d\cdot\Im z_j\).

Finally for every fixed \(c\) with \(t-w\cdot c\ne0\), both radial and angular moduli diverge and the left side of (2) tends to \(2|t-w\cdot c|\). The angular limit is \(w\) times a unit scalar after extraction. Thus
\[
            |t-w\cdot c|\le\max_{\Gamma}|w\cdot y-w\cdot c|.
\]
This also holds trivially when the left side is zero. The complex numbers \(w\cdot c\) cover the plane. Intersecting these closed disks gives the convex hull, since a strictly separating line gives a separating disk with center sufficiently far along its inward normal. This proves (1).

# Proposition 257. Propagation of the exclusion along real lines avoiding the wall

## statement

Use the common hypersurface germs and limits of Proposition 256. The limit defines the oriented real line
\[
           \ell(w,t)=\{y\in\mathbb R^3:w\cdot y=t\}
\]
with direction \(\Re w\times\Im w\). Simultaneous complex rescaling of \(w,t\) leaves this oriented line unchanged. Then
\[
                  t\in\widehat{\{w\cdot y:y\in\Gamma\}},
\]
where the hat fills bounded complementary components of the planar projection. If the line misses \(\Gamma\), all wall loops have even winding about it. Moreover, if the line is not parallel to \(d\), it cannot be moved continuously through lines avoiding \(\Gamma\) to any line missing the convex hull of the solid. The moving line is allowed to change its direction. The filled projection conclusion includes lines parallel to \(d\). The assertion applies to each available actual source representation separately.

More precisely, on each connected component of the open space of oriented wall-avoiding lines not parallel to \(d\) there is a dichotomy. Either there is a locally uniform upper bound on the sizes of common hypersurface points tending to those lines in the coordinates below, or **every fixed line parameter** in every such chart carries infinitely many common hypersurface points tending to infinity in its own radial fiber. The second possibility cannot hold on the component accessible from outside the convex hull.

## proof

The space of oriented lines has local complex coordinates from the projective null conic. Choose a fixed null \(b\) with \(b\cdot w\ne0\), write \(w(u)\) for a local holomorphic parametrization of null vectors normalized by \(b\cdot w(u)=1\), and use \(a\) for the offset after this normalization. Indeed the normalized complex null vector records an oriented real direction, since its real and imaginary parts are orthogonal and of the same length. Conversely an oriented orthonormal frame in the perpendicular plane gives such a vector up to complex scaling. In spatial coordinates put
\[
           z=s w(u)+a b,\qquad s=b\cdot z,\qquad a=z^2/(2s).
\]
For \(s\ne0\) this gives a holomorphic chart, since \((z-ab)/s\) is normalized and null. On changing charts while \(|s|\to\infty\) and \((u,a)\) converge, the limiting line changes only by renormalization, as follows from the last formulas. Thus absence of sequences escaping to a given line is intrinsic and is equivalent to a local bound at that parameter.

On an avoiding chart \(a-w(u)\cdot y\ne0\) everywhere on \(\Gamma\). At large \(s\),
\[
      (z-y)^2=2s(a-w(u)\cdot y)+(ab-y)^2.                          \tag{1}
\]
If a lifted sequence exists, the winding of the leading factor on every wall loop must be even by uniform comparison. This is the parity argument in 72-U5AR5. Conversely when these windings are even there is a continuous square root of that factor on the wall, by path lifting. It varies holomorphically in \((u,a)\) on a sufficiently small polydisk by uniform separation. The lift condition is locally constant. Use \(s=\tau^2\) to carry both choices simultaneously in the region \(|\tau|>T\). Formula (1) gives the chosen root of \(2(a-w\cdot y)\) times \(\tau\) times the square root near one of the correction factor. The two physical fields are holomorphic there. For a parameter with no lift there are no such escaping points.

**A local alternative.** First restrict to \(d\cdot w(u)\ne0\). On a sufficiently small parameter polydisk \(P\) with compact closure in this chart the source terms at \(|\tau|>T\) have modulus at most \(K e^{K|\tau|}/|\tau|\). At a common zero,
\[
              |\Im((d\cdot w(u))\tau^2)|\le K(1+|\tau|).           \tag{2}
\]
No entire radial fiber of the first field can vanish, since at suitable arguments of \(\tau\) its incident factor grows as the exponential of a positive multiple of \(|\tau|^2\). Choose a circle \(|\tau|=T_1>T\) free of first-field zeros over the center parameter and shrink \(P\) so it stays free over \(\bar P\). For each parameter, the number of first-field zeros with \(T_1<|\tau|<R\), counted with multiplicity, is \(O(1+R^2)\) uniformly. To see this, the circular mean of the logarithm of the modulus is convex piecewise affine in log radius on each finite annulus, with upward slope jumps equal to the zero multiplicities by the argument principle. The mean and initial slope at \(T_1\) are uniformly bounded, and the mean at \(2R\) is bounded above by \(K(1+R^2)\) by the growth estimate including the plane. This proves the count.

Take the reduced union of the common hypersurface components, ignoring components of smaller dimension. It is locally an analytic divisor and has locally finite branched projection in any compact radial subannulus whose bounding circles avoid the fiber in question, by Weierstrass preparation. Count fiber points with the multiplicities of this projection, bounded by the above first-field count. For every integer \(p\ge3\) the sums
\[
                 S_p(u,a)=\sum_{|\tau_j|>T_1} \tau_j^{-p}
\]
are holomorphic on \(P\). We give the tail justification. The preceding count gives locally uniform absolute tails for all exponents \(>2\), so these sums are continuous by finite projections on compact annuli. Put \(v=1/\tau\). For a bounded holomorphic multiplier \(h\) on a smaller base polydisk, \(2<p'<p\) and \(\epsilon>0\), the function \(\Re(h v^p)+\epsilon |v|^{p'}\) is plurisubharmonic and positive at sufficiently small nonzero \(|v|\). Subtract a small positive constant, and inside a fixed small circle there replace the result by its maximum with zero, choosing the constant small enough that the two formulas agree near that circle. This cutoff vanishes near zero. Its fiber sum is locally a finite sum of subharmonic traces on every complex base disk. Indeed the roots over a disk are locally holomorphic away from branch values, with continuous symmetric sums across them. Persistent multiple roots on a disk are counted with their multiplicities by factoring the restricted monic polynomial there. Pass to the limit as the constant decreases to zero, by the absolute tails, and then as \(\epsilon\) decreases to zero. Both signs give harmonicity of the real part of \(h S_p\) on every coordinate disk. Using also \(ih\) and taking the multipliers 1 and the disk coordinate gives holomorphy by \(\Delta(z S_p)=4\partial_{\bar z} S_p\) on such disks. This is the reciprocal-tail technique of Proposition 225 with only a local count.

If in any nonempty open subpolydisk the radial sizes are uniformly bounded, the number of roots there is bounded by a fixed \(m\). All minors of size \(m+1\) of the infinite Hankel matrix
\[
                         (S_{3+i+j})_{i,j\ge0}
\]
vanish there and hence on \(P\). At every parameter the generating function \(\sum_{j\ge0} S_{3+j} z^j\) is rational with at most \(m\) distinct poles, since linear dependence of the first \(m+1\) columns gives a constant-coefficient recurrence at that parameter (including the identically zero case). But its meromorphic continuation is
\[
                   \sum_\ell\frac{\tau_\ell^{-3}}{1-z/\tau_\ell}.
\]
The tails converge normally on compact subsets after removing the finite nearby poles. Every distinct radial point gives a pole because its repetitions all have the same nonzero residue. Thus every fiber has only finitely many points there.

Finiteness at even one parameter implies a uniform bound in a neighborhood of it. Choose a new, still larger, zero-free initial circle as above, beyond all common hypersurface points of that fiber. By (2) every term in
\[
                         (d\cdot w)^{-2} S_4
\]
with this new cutoff has strictly positive real part, since \((d\cdot w)\tau^2\) is within \(O(|\tau|)\) of the real axis and has modulus at least \(c|\tau|^2\). The sum vanishes at the chosen parameter, so the harmonic minimum principle makes it zero throughout a smaller polydisk. Hence there are no such high points there. In combination with the Hankel argument the local bound property is both open and closed on the stated line space. Its failure forces infinitely many points even over each fixed parameter. If the line misses the convex hull, strict separation in the transverse projection and Proposition 256 give the local bound.

A path in the wall-avoiding space whose endpoints are nonparallel to \(d\) may be perturbed to avoid the two parallel directions. In local direction and offset coordinates these directions cut out smooth sets of real codimension two. Subdivide the path in finitely many small coordinate balls within the open space, perturb the intermediate vertices and connect by polygonal segments missing those sets. An endpoint outside the convex hull may itself first be moved slightly there. This proves the path assertion. At fixed direction every point of the unbounded complementary component of the projected wall can be joined in that component to a point outside the projected convex hull. This proves the filled projection bound when \(d\cdot w\ne0\).

**The two remaining directions.** Suppose \(d\cdot w(u_0)=0\) and the limiting offset \(a_0\) lies in the unbounded complementary component. Connect \(a_0\) by a compact path of offsets avoiding the projected wall to an offset strictly outside the projected convex hull. Take a small connected bounded neighborhood of that path with compact closure still avoiding the projected wall. A small closed disk of directions about \(u_0\) works for the whole closure, by compactness. Its boundary has no parallel directions, and the terminal offset remains outside the projected convex hull throughout the disk. The bound already proved is uniform over this direction boundary times the compact offset closure. Proposition 256 gives a uniform bound over the full disk at the terminal offset.

Fix any sufficiently large complex \(s\). The common hypersurface set above this \(s\), allowing both lifts, is analytic locally in the direction and offset coordinates, closed relative to the chart. It avoids the direction boundary and the terminal offset. If nonempty, its projection onto the connected offset neighborhood is closed by compactness and is open as well. Indeed restriction of a local defining equation of a hypersurface to this \(s\)-slice gives at least a curve at every point. A full local direction fiber would propagate to the direction boundary, impossible. Thus an isolated direction root at fixed offset persists over nearby offsets by the argument principle. Local lift choices cause no loss, since both are included and (1) has no collision throughout. This contradicts absence at the terminal offset. Consequently the bound extends to \(u_0,a_0\), finishing the proof.

# Proposition 258. Quantitative approach to the projected convex hull

## statement

Use the literal common hypersurface points of Proposition 256. Write
\[
 z=s w+a b,\qquad w=n+i v,\quad |n|=|v|=1,\ n\cdot v=0,\quad
 b=\bar w/2 .
\]
At large \(|z|\) choose the coefficient \(s\) of larger null contribution, so \(|s|\asymp |z|\), and rotate the normal frame so \(a\) is horizontally separated from the projection of \(\Gamma\) when it lies outside the convex hull. More precisely put
\[
 \delta=\operatorname{dist}(a,\operatorname{conv}(w\cdot\Gamma)),\qquad
 \alpha=d\cdot w.
\]
Then, uniformly,
\[
               |s|\,\delta\,\max(\delta,|\alpha|)\le K .             \tag{1}
\]
No geometric nondegeneracy of the exposed support is required. In particular \(\delta=O(|z|^{-1/2})\) and it is \(O(|z|^{-1})\) away from the parallel line directions. This measures the projected line, not the distance between two real walls.

## proof

Take the oriented plane of \(\Re z,\Im z\) and its two normalized null generators, choosing the larger coefficient for \(s\). Proposition 256 implies the plane is well defined at large \(|z|\), \(|a|=|z^2/(2s)|\) is bounded, and any positive \(\delta\) tends to zero uniformly. Rotate \(w\) by a unit complex scalar, changing \(b,s,a\) accordingly. For \(\delta>0\) arrange
\[
                   \Re(a-w\cdot y)\ge\delta\qquad(y\in\Gamma).
\]
Let \(e=n\times v\). Use nearby holomorphic directions \(w(u)=w+u e-u^2 b/2\), still null with \(b\cdot w(u)=1\), and write \(\alpha(u)=d\cdot w(u)\). As in Proposition 257 these give full spatial coordinates with an offset and a nonzero radial coefficient. The following argument uses only charts with \(u\) uniformly small. The qualitative local bounds of Proposition 257 in the unbounded projection component are uniform over compact sets of such frames and parameters with \(|\alpha(u)|\) bounded below. This follows by subsequence extraction in Proposition 256 and the intrinsic chart change in Proposition 257.

**A disk estimate.** Vary \(u\) and the offset \(a'\) holomorphically in a scalar parameter on a disk. Suppose for a scale \(0<h\le1\) we have
\[
   \Re(a'-w(u)\cdot y)\ge c h,\qquad
   c h\le |\alpha(u)|\le K_1,\qquad |a'|\le K_1.
\]
All constants in this proof can depend on the fixed positive \(c\) and upper bounds. For \(|s|>K_2/h\), with \(K_2\) sufficiently large,
\[
        (s w(u)+a'b-y)^2=2s(a'-w(u)\cdot y)+(a'b-y)^2 .
\]
The correction is smaller than half the leading modulus. All roots have size between \(c_2\sqrt{h|s|}\) and \(K_3\sqrt{|s|}\). At any simultaneous zero this gives
\[
                  |\Im(\alpha(u)s)|\le K_4\sqrt{|s|},
\]
by the larger of the two incident moduli. Set \(m=|\alpha(u)s|^{1/2}\). When \(m\) exceeds \(D/\sqrt h\), for large fixed \(D\), the point is in the above radial region. One can choose the unique member \(g\) of the four rotations by powers of \(i\) of \(\sqrt{\alpha(u)s}\) in the sector \(|\arg g|<\pi/4\). Indeed the preceding bound gives \(|\Im(g^2)|\le K_4 m/\sqrt{ch}\). Thus \(|\Im g|\le K_5/\sqrt h\), and \(0\le m-\Re g\le K_5/\sqrt h\) after increasing \(K_5\). This choice is locally holomorphic along all these high branches.

Over the disk consider just points of the ambient common hypersurface locus, taking either lift. Above the threshold \(m>D/\sqrt h\) these points are locally bounded in \(s\) over the base by Proposition 257. Fibers in \(s\) are discrete there, since at fixed parameters one incident sign dominates the layers along a ray at infinity, and radial continuation is available throughout the outer annulus on the square-root cover. Locally the selected points therefore form finite multigraphs over the parameter disk, away from the cutoff. This follows by restricting local defining equations for the common hypersurfaces and applying Weierstrass preparation. They cannot restrict identically on a radial fiber. A local branch is counted only where it belongs to an ambient hypersurface.

For a large fixed \(L>2K_5+1\) let \(v_0\) be the minimum of 1 and all the values
\[
                2\Re\exp\big((D-\sqrt h\,g)/L\big)
\]
over those points. The minimum is positive and superharmonic. On local branches these functions are positive harmonic, above one at the cutoff, and finite minima satisfy the supermean inequality. At ramification points one can average the harmonic values over the local branches issuing from a minimizing point, or use their local parametrizations. Local boundedness in \(s\) ensures no missing endpoint at infinity. Writing \(M\) for the maximum of \(m\) above threshold, zero for the empty family, we have
\[
                  \big|\,M+(L/\sqrt h)\log v_0\,\big|\le K_6/\sqrt h .       \tag{2}
\]
Here use the bounded cosine loss and the comparison with \(\Re g\). By the disk mean inequality, given a starting parameter and a target subdisk occupying a fixed positive fraction of an available disk centered at the start, some point of the subdisk satisfies \(v_0\le K_7 v_0(\mathrm{start})\). Thus the starting maximum is at most the maximum there plus \(K_8/\sqrt h\). The constants are independent of scale.

**A simultaneous turn and shift.** First assume \(|\alpha|\ge c_0\delta\) for a fixed small \(c_0>0\). Starting at \(u=0,\ a'=a\), take the analytic path
\[
                       a'=a+t,\qquad u=\epsilon\lambda t
\]
for real \(0\le t\le1/2\) and complex disks about that interval. Here \(|\lambda|=1\) is chosen to make \((d\cdot e)\lambda\) a nonnegative real multiple of \(\alpha\), with arbitrary choice if \(d\cdot e=0\). Choose \(\epsilon>0\) small in terms of the source bound. On this interval the clearance is at least \(\delta+t/2\). Also \(|\alpha(u)|\ge c_3(\delta+t)\). Indeed when \(|\alpha|\le1/2\), \(|d\cdot e|\ge\sqrt3/2\) and the quadratic correction is \(O(\epsilon^2 t^2)\). Otherwise the initial value stays bounded below. Both lower bounds persist, with decreased constants, on disks \(|t-t_0|\le c_4(\delta+t_0)\) about real points \(t_0\) of the interval for a sufficiently small fixed \(c_4\).

Use real centers \(t_0=0,\ t_{j+1}=t_j+\eta(\delta+t_j)\) with \(0<\eta<c_4/10\), stopping when \(t_j\ge1/4\). At each step the actual parameter can lie in the disk of radius \(\eta(\delta+t_j)/10\) about the real center. A disk centered there of radius \(c_4(\delta+t_j)/2\) contains the next such disk with fixed positive area fraction. Apply (2) successively, choosing the next actual parameter by the mean inequality. A maximum excluded by the next cutoff costs at most \(D/\sqrt{\delta+t_{j+1}}\), which can be added to the estimate. At the last step the maximum is uniformly bounded by Proposition 257, since the limiting lines are separated from the convex hull with \(|\alpha(u)|\) bounded below. Summing the geometric series in \((\delta+t_j)^{-1/2}\) gives \(m\le K_9/\sqrt\delta\) at the original point. This proves (1) in this range with a constant depending on \(c_0\). The argument holds unchanged at a nearby starting \(u_*\) in place of 0: in the small-\(\alpha\) case align the linear term \(\alpha'(u_*)\lambda\) and use \(|\alpha'(u_*)|\ge1/2\).

**Near parallelism.** If \(|\alpha|<c_0\delta\), take a disk \(|u|\le\epsilon_1\delta\) with small fixed \(\epsilon_1\) so the clearance at offset \(a+t\) is at least \(\delta/2+t\) for \(0\le t\le1/2\). On its boundary \(|\alpha(u)|\ge c_5\delta\) by the derivative estimate and choice \(c_0\ll\epsilon_1\). The preceding argument starting there gives \(|s|\le K_{10}/\delta^2\) uniformly along the offset interval on the direction boundary. To apply it, one may use \(h\) initially \(\delta/2\) throughout, independently of \(t\), and allow a larger fixed bound for the offsets. At the terminal offset \(a+1/2\) there is a uniform bound on the full direction disk by Proposition 256. For a fixed larger \(|s|\), the directions admitting a common hypersurface point over the offset interval cannot appear or disappear there. The squared distances never vanish, the direction boundary is free of such points, and the projection in the fixed \(s\) slice is both closed and open as in the last paragraph of Proposition 257. Thus no such point exists at the initial offset. This proves \(|s|\delta^2\le K_{10}\), increasing the constant if needed.

# Proposition 259. Two opposite quadratic exponentials cannot follow a family of polynomials in one small variable

## statement

Fix \(k>0\), a sign \(\sigma=\pm1\), and constants \(C,c>0\). Suppose \(R\to\infty\) along a sequence. For each \(R\), let \(A_\pm(\tau,a)\) be holomorphic for \(|\tau-3R/2|<3R/4\) and \(a\) in an open angular sector at zero of fixed radius. Assume smooth one-sided jets in \(a\) up to zero, holomorphic in \(\tau\), with
\[
                  |\partial_a^j A_\pm|\le C_j e^{B R}
\]
there for each fixed \(j\), with \(B\) independent of \(j,R\) and the \(C_j\) independent of \(R\). Then there cannot be continuous paths in
\[
      R\le\Re\tau\le 2R,\quad |\Im\tau|\le C,\quad
      |a|\le e^{-cR}
\]
joining the two vertical sides, staying in the indicated sectors including their vertex, and satisfying both
\[
                     A_\pm(\tau,a)=e^{\pm i k\sigma\tau^2}.          \tag{1}
\]
The functions and the sectors may change along the sequence. No nonvanishing assumption on the Taylor coefficients is made.

## proof

Choose a fixed \(J\) with \(cJ>B+5kC+2\). Replace each function by its Taylor polynomial through degree \(J-1\) in \(a\) plus \(a^J\), denoting the resulting monic polynomials by \(P,Q\). Along a proposed path their errors are at most \(K_J e^{(B-cJ)R}\), by integration on the segment from zero. Both exponentials have moduli between \(e^{-4kCR}\) and \(e^{4kCR}\), so these errors are relatively \(o(1)\).

Form
\[
      T_\tau(X,Y)=\operatorname{Res}_a(P(\tau,a)-X,Q(\tau,a)-Y)
                       =\sum_{i,j} t_{ij}(\tau)X^i Y^j .
\]
The degrees are uniformly bounded. The coefficients are holomorphic and bounded by \(e^{K R}\) for some fixed \(K\) by the finite determinant. The pure powers \(X^J\) and \(Y^J\) have coefficients of modulus one: take the product over the roots of either monic polynomial of the value of the other. In particular both variables are retained. At every fixed \(\tau\) the zero set is exactly the image of \(a\mapsto(P,Q)\), since both polynomials remain monic after subtracting constants.

We need a uniform slow variation fact. Given any fixed \(K'>0\), there is an \(x_R\in[1.48R,1.52R]\) such that in
\[
             |\Re\tau-x_R|\le 2/R,\qquad |\Im\tau|\le C+1
\]
each coefficient is either bounded by \(e^{-K' R}\), or is nonvanishing with logarithmic derivative \(o(R)\), uniformly. Here is a proof. For each coefficient discard it as small if its modulus never exceeds \(e^{-K' R}\) in the disk of radius \(R/16\) about \(3R/2\). Otherwise center at a point of this disk where it exceeds that threshold. Jensen's formula with radius \(R/2\) about the new center counts \(O(R)\) zeros up to radius \(0.4R\). Use a zero-free circle of radius between \(0.3R\) and \(0.4R\), and divide by the disk Blaschke factors of all the zeros inside. The zero-free quotient has log modulus bounded above by \(KR\), with value of the log at the center at least \(-K'R\). On the concentric disk of radius \(0.18R\) the logarithmic derivative of the quotient is \(O(1)\) by the positive harmonic gradient estimate applied to \(1+KR-\log|\text{quotient}|\) (or the differentiated disk Poisson formula). Each removed factor contributes \(1/(\tau-z_j)+O(1/R)\). All the desired strips lie in this inner disk for large \(R\). Exclude real abscissas within \(R^{-1/2}\) of the real parts of the \(O(R)\) zeros for all the finitely many coefficients. This costs \(O(\sqrt R)\) in length. On the rest the integral of the sum of reciprocal horizontal distances is \(O(R\log R)\). Some remaining abscissa has sum \(O(\log R)\), and shifting it by \(2/R\) at most doubles the bound. This proves the fact.

Take \(K'\) larger than \(4kC\) times the largest total degree in the resultant plus 10. Let \(\tau_R\) be a path point over \(x_R\), and write \(E_R=\exp(ik\sigma\tau_R^2)\). Normalize by
\[
 L_R=\max_{i,j}|t_{ij}(\tau_R) E_R^{i-j}|\ge1.
\]
After taking a subsequence the polynomials \(T_{\tau_R}(E_R X,E_R^{-1}Y)/L_R\) converge coefficientwise to a nonzero polynomial \(T_*\). The same convergence holds uniformly with the subscript \(\tau_R\) of \(T\) replaced by \(\tau_R+z/R\), \(|z|\le1\), while leaving the normalization fixed. Indeed the small coefficients stay negligible after the weights and the others change relatively by \(o(1)\).

Follow the path from \(\tau_R\) toward its final vertical side until it first reaches distance \(1/R\) from \(\tau_R\). The rescaled \(\tau\) coordinates \(z=R(\tau-\tau_R)\) of the subpath form a connected compact subset of the closed unit disk meeting zero and the unit circle. A subsequential Hausdorff limit is again such a continuum. On it the limit polynomial must satisfy
\[
              T_*(e^{2ik\sigma \ell z},e^{-2ik\sigma \ell z})=0,
              \qquad \ell=\lim \tau_R/R>0.
\]
Indeed \(P/E_R,Q E_R\) converge to the indicated expressions on these moving subpaths by the relative error bound, and the corresponding normalized resultants vanish exactly there. The identity theorem implies that \(XY-1\) divides \(T_*\).

This is impossible for the limit in question. Choose a point \(p_*\) on \(XY=1\) not on any other irreducible component of \(T_*=0\). A short complex line through it transverse to this curve and the one-variable zero count give points \(p_R\to p_*\) on the normalized polynomial images at \(\tau_R\). Take parameters \(a_R\) giving \(p_R\). Write \(f_R(a)=(P(\tau_R,a)/E_R,Q(\tau_R,a) E_R)\). In \(f_R(a_R+\rho_R v)\), choose \(\rho_R>0\) to make the largest absolute nonconstant coefficient one. This is possible by continuity and nonconstancy. The degrees are fixed, so a subsequence converges to a nonconstant polynomial map through \(p_*\), lying in \(T_*=0\) by the polynomial identity. The product factorization in \(\mathbb C[v]\) forces its image into \(XY=1\), since no other irreducible factor vanishes at \(p_*\). Two polynomials with product one are constant. This contradiction proves the proposition.

# Proposition 260. No escape toward an isolated ordinary tangency accessible from the outside

## statement

Under Proposition 256 an escaping sequence cannot have the following limiting real line.

* The line is not parallel to \(d\). It meets the wall at exactly one point \(y_*\), tangentially, with nonzero normal curvature there in its line direction \(e_*\).
* A sufficiently small shift of this line in the material outward normal direction at \(y_*\) can be moved through wall-avoiding lines to a line missing the convex hull. Here it suffices that one such shift in the small exterior interval have this property.

In particular every isolated quadratically supporting line not parallel to \(d\) is excluded, regardless of curvature in the other tangent direction or of the rest of the body. No analytic regularity of the wall is used. This applies to the two literal signed physical layers before any added continuation terms.

## proof

**Position at a nearest source.** Let \(R_j=|z_j|\). Minimize the modulus of \(Q_y(z_j)=(z_j-y)^2\) over the wall at \(y_j\). By the limiting line equation of Proposition 256, \(y_j\to y_*\) and \(0<|Q_{y_j}(z_j)|=o(R_j)\). The limiting line apart from \(y_*\) is exterior, since an interior point would require another wall crossing on the way to infinity. Thus the signed graph over the tangent plane, with vertical axis the outward normal, has strictly negative second derivative along the line.

Put \(Z=z_j-y_j,\ Q=Z^2,\ \lambda=\bar Q/|Q|\), omitting \(j\) locally. Stationarity gives \(\Re(\lambda Z)\) parallel to the outward normal \(\nu\) at \(y_j\). Its length and that of \(\Im(\lambda Z)\) are comparable to \(R_j\), and the two vectors are asymptotically orthogonal by \(Q=o(R_j)\). The first vector points **outwards** for all sufficiently large \(j\). To verify this, on wall coordinates \(Y=y-y_j\) consider
\[
              f_j(Y)=\lambda(Q-2Z\cdot Y+Y^2)/R_j .
\]
At zero \(f_j\) is positive tending to zero, its real differential along the wall vanishes and its imaginary differential is uniformly nonzero. The zero-imaginary curve through zero has tangent tending to the line direction up to sign and admits uniform smooth graph charts by the implicit function theorem. In the inward case the second derivative of the real part on this curve is bounded above by a strictly negative constant at zero. Indeed the term from the normal second derivative of the wall is \(-2\Re(\lambda Z)\cdot Y''/R_j\), the tangential acceleration contributes zero and the quadratic correction is \(O(1/R_j)\). Uniform smooth bounds preserve this negativity on a fixed smaller interval. The real part must then have a zero on that interval, an impossible true collision.

Take \(v\) in the direction of the tangential projection of \(\Im(\lambda Z)\), \(w=\nu+i v,\ b=\bar w/2\). Decompose \(Z=s w+a b\). In the rotated vector \(\lambda Z\), the \(\nu\) component has positive real part of order \(R_j\), the \(v\) component is positive imaginary of comparable size, and the two lengths agree to relative \(o(1)\). Its imaginary normal component is \(o(R_j)\). Consequently \(\lambda s\) has argument tending to zero and modulus comparable to \(R_j\). Since \(2\lambda s a=|Q|\), we have \(a\to0\) with \(\arg a\to0\). After extraction the frames converge, with \(|d\cdot w|\ge c_0>0\) by the line direction assumption.

**Uniform profile estimates.** Keep each such frame fixed while varying \(s,a\). On a sector \(0<|a|\le a_0,\ |\arg a|\le\pi/3\), in the complete closed material in coordinates \(Y=y-y_j\),
\[
             |a-w\cdot Y|\ge c_1(|a|+|Y|^2).                        \tag{1}
\]
For small \(Y\) the smooth graph and its negative curvature along \(e=\nu\times v\) give \(\nu\cdot Y\le -c_2(e\cdot Y)^2+C_2(v\cdot Y)^2\). If (1) failed with \(Y,a\to0\), both \(v\cdot Y,\nu\cdot Y\) would be \(O(|a|+|Y|^2)\), while \(\nu\cdot Y\ge |a|/2-o(|a|+|Y|^2)\). Inserting these in the graph inequality gives a contradiction. Away from a small neighborhood, compactness and the unique line contact give (1) upon decreasing \(a_0\). These estimates hold for nearby contact frames as above. Thus throughout the indicated sector and \(|s|\ge S_0\) sufficiently large,
\[
 |2s(a-w\cdot Y)+(ab-Y)^2|\ge c_1 |s| (|a|+|Y|^2)
\]
after decreasing the constant, since the last term is bounded by \(C(|a|^2+|Y|^2)\). The avoiding lines in this sector belong to the component accessible from outside by the shift hypothesis, first at a small fixed positive offset by openness under perturbation, then by connectedness within the sector. Hence on every compact subregion away from \(a=0\), high common hypersurface points are bounded in \(s\) by Proposition 257. This bound is uniform for the converging frames, including at a fixed outer arc of the sector.

For \(\sigma=\pm1\) use \(s=\sigma\tau^2/(d\cdot w)\). The signed square roots can be chosen holomorphically in \(\tau\) on a full exterior disk and in \(a\) in the sector, with continuity over the closed material for \(a\ne0\). Indeed the nonzero leading factor \(a-w\cdot Y\) has zero winding on every material loop: the real avoiding line can be moved outside the convex hull, staying disjoint also from the material, and the projected winding there is zero. Use local frames along this path and the invariance of winding. The correction is a root near one by (1). Both signs are available, and on the connected wall any chosen lift is one of these. The common zero equations on each sign take the form
\[
              A_\pm(\tau,a)=\exp(\pm ik\sigma\tau^2),             \tag{2}
\]
where the two layer integrals have been divided by the factors \(e^{\pm ikd\cdot(y_j+ab)}\).

All fixed \(a\)-derivatives of \(A_\pm\) are bounded by \(C_l e^{B|\tau|}\), where \(B\) is independent of the derivative order \(l\) and the frames. To prove this without assuming analytic source data, smoothly extend the scattered field into the material and take \((\Delta+k^2)\) of that extension. This is a smooth compact volume density flat on the wall. It gives the same layer integral as \(q\,dS\) on the present lift. Indeed the distributional difference of the two sources is \((\Delta+k^2)\) of the compact difference between this extension and the total extended by zero minus the plane. The kernel with the chosen root is smooth and solves the homogeneous equation on a neighborhood of the closed material for every nonzero sector offset, so that difference pairs to zero. Use the conjugate construction for the second component. Flatness supplies \(O(|Y|^M)\) for every \(M\), uniformly for the moving real boundary origins. Fixed-order differentiation costs at most fixed powers of \(|\tau|\) and \(1/|Y|\) by (1), with the exponential bounded by \(e^{K|\tau|}\) from the upper distance bound. Absorb the polynomial factors into \(C_l e^{(K+1)|\tau|}\). These integrable estimates give smooth one-sided jets at \(a=0\), holomorphic in \(\tau\) by local uniform convergence. This use of flat sources is related to the technique of reference 1724, but no angular contour deformation occurs.

**Exponential proximity.** At roots (2), \(|\Im \tau^2|\le C(1+|\tau|)\). Thus large roots lie in fixed strips about the real or imaginary axes. We show uniformly at all high common hypersurface points in the smaller sector \(|\arg a|\le\pi/6\) that
\[
                  |\tau|\le K_1+K_2\log(a_0/|a|).               \tag{3}
\]
This uses the same mean argument as Proposition 258 with a fixed cutoff and cost. Over any small offset disk in the sector use the minimum of 1 and the values \(2\Re\exp((D-g)/L)\) at all common hypersurface points with \(|\tau|>D\). Here \(g\) is the rotation of \(\tau\) by a power of \(i\) into the positive real strip, \(L\) exceeds twice the uniform strip width plus one, and \(D\) is a sufficiently large fixed threshold. The functions are positive on the selected branches, with cutoff value above one. The radial bound on compact subregions, local analytic projection and the supermean proof in Proposition 258 apply. There is no vertical fiber by (2) and its exponential-type estimate. Up to a uniform bounded error the maximum of \(|\tau|\) above threshold, or zero for an empty family, equals \(-L\) times the logarithm of this minimum. Use disks of radius a small fixed fraction of \(|a|\) centered along the ray of the offset, with successive center moduli in ratio \(1+\eta\) for fixed small \(\eta>0\). As in Proposition 258 the next center may vary in a disk of radius \(\eta/10\) times its modulus; each such disk occupies a fixed positive fraction of the preceding available disk. The mean inequality costs a fixed additive constant per step. At a fixed outer subarc all radii are uniformly bounded, and \(O(1+\log(a_0/|a|))\) steps suffice. This proves (3).

**Continuation down from a high point.** If the initial sequence existed, choose \(\sigma\) and the sign of \(\tau\) so that \(\Re\tau\to+\infty\) in a fixed horizontal strip, and fix the corresponding kernel determinations. For each frame continue the common curve over the straight offset ray from its initial \(a\) to a fixed small outer modulus. Use the restriction of the common hypersurface to the two variables \((a,\tau)\) in this frame, as in Proposition 258. One may follow a continuous path until the radial size falls below a fixed large threshold or until the outer modulus is reached. In detail, over the compact segment for this frame the high points stay bounded by Proposition 257. Away from the lower radial boundary the analytic projection has finite local root charts and no vertical component. Branches lift the segment through a ramification value by local power parametrization. On any compact radial subannulus away from the cutoff finitely many charts suffice, with only finitely many ramification values there by local finiteness on the normalized curves. One may stop at a slightly higher fixed threshold, so no continuation at the omitted inner boundary is required. A chosen lift is retained along the path. The outer modulus has a uniform radial bound. Therefore the positive real strip contains subpaths joining \(\Re\tau=R\) to \(\Re\tau=2R\), staying between these lines, for a sequence \(R\to\infty\). By (3) these subpaths satisfy \(|a|\le e^{-cR}\) for a fixed positive \(c\). Equation (2) and the uniform derivative estimates contradict Proposition 259. This proves the exclusion.
