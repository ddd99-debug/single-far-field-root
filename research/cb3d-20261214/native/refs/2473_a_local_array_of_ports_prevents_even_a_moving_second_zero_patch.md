# A local array of ports prevents even a moving second zero patch

## Statement

Use any fixed \(k>0\), any real unit \(d\), incident \(p=e^{ikd\cdot x}\), and outgoing radiation with \(s=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). An original solid has bounded nonempty connected open material, connected compact embedded smooth one-sided wall and connected own exterior, with no genus restriction. Let \(D\) be any real analytic original solid, \(\Gamma=\partial D\), \(U=p+s_D\) its sound-soft total, \(n\) the material outward normal and \(q=\partial_n U\). Take any \(b\in\Gamma\) with
\[
             q(b)\ne0,\qquad d_\Gamma(\bar q/q)(b)\ne0.                 \tag{1}
\]
Such points exist on every open patch. For any sufficiently small fixed \(t>0\) let \(\Sigma\) be the inner parallel at depth \(t\), \(H\) its solid, \(x_*=b-t n(b)\), and \(f\) the trace on \(\Sigma\) of the analytic continuation of \(U\).

Take a sequence \(V_j=p+\) outgoing solving Helmholtz outside \(\bar H\), with Dirichlet traces \(g_j\in H^{1/2}(\Sigma)\), and suppose
\[
                     \mu_j=g_j\,dS \ \overset{*}{\rightharpoonup}\ f\,dS        \tag{2}
\]
as finite complex measures. The following assumptions concern just a fixed neighborhood of \(x_*\). Write \(h=h_j\downarrow0\) and suppress \(j\) on local data. There \(\mu_j\) is a sum of measures \(\mu_l\) in clusters about centers \(x_l\in\Sigma\), with
\[
\begin{split}
 |x_l-x_m|&\ge c h\quad(l\ne m),&
 {\rm supp}\,\mu_l&\subset B_{C h^2}(x_l),&
 \|\mu_l\|_{\rm TV}&\le C h^2,\\
 x_0&\longrightarrow x_*,&
 M_l&=\int d\mu_l,& |M_0|&\ge c h^2 .
\end{split}                                                               \tag{3}
\]
One may restrict the decomposition to all centers in a fixed small ball and allow arbitrary remaining measures supported outside a smaller fixed ball. With \(r_l=|x_l-x_0|\), \(\rho_j=\bar M_0/M_0\), require
\[
 \lim_{\epsilon\downarrow0}\limsup_j
        \sum_{0<r_l<\epsilon}
        \frac{|\bar M_l-\rho_j M_l|}{r_l^2}=0 .                            \tag{4}
\]
There is no phase condition *within* a cluster. In particular (4) holds for sampled data
\[
    M_l=A_l F_j(x_l)+O(h^{2+\alpha}),\qquad
    0\le A_l\le C h^2,\quad A_0\ge c h^2,                                \tag{5}
\]
where \(\alpha>0\), and \(F_j\) are uniformly bounded and uniformly Hölder with \(\inf_j |F_j(x_0)|>0\). The functions may include any common bounded real-linear recalibration of the two real components that retains these bounds.

Then there is a neighborhood of \(b\) containing **no point of any smooth two-dimensional zero patch of \(V_j\)** for all sufficiently large \(j\). Neither patch sizes nor their geometries are controlled in advance.

In particular if \(V_j=U_{A_j}\) for original solids in \(H\) (wall contact with \(\Sigma\) is allowed), no exact original match can have an exposed second wall patch through points tending to \(b\). This excludes, in particular, every sequence of matching enclosing walls converging to \(\Gamma\) in Hausdorff distance. More locally the same conclusion applies whenever the fields in (2) are the continued common total on the indicated real zero patches. The result does not give a general CB decision. Its obstruction acts on moving real zeros even for traces that reproduce the complete limiting complex field off the plate.

## Proof

**The real reference and a complex displacement.** Analytic boundary regularity for the homogeneous Dirichlet problem, followed by local analytic continuation, supplies a common collar of \(\Gamma\). On any open patch \(q\) cannot vanish identically by Cauchy uniqueness. If \(\bar q/q\) is constant on a smaller patch with \(q\ne0\), some nonzero real quadrature of \(U\) has zero Cauchy data there. It would vanish in the whole own exterior, impossible by the incident plane and the decay of the scattered field. This proves the assertion on (1). The parallel is smooth and analytic for small \(t\) by the tubular neighborhood theorem. All constants may depend on the chosen fixed \(t\).

Use the holomorphic pair \(Y^+,Y^-\) continuing \(U,\bar U\) from the real collar. In a complex neighborhood of \(b\) both vanish on the complexified wall, each simply there, since both divide by the same real analytic defining function with nonzero quotients. On this hypersurface the ratio of their differentials, minus over plus, is the holomorphic extension of \(P=\bar q/q\). Let \(v\) run in a small closed arc of unit tangents at \(b\) where \(|\partial_v P(b)|\) is bounded below. At the real foot \(x_*\), write
\[
                 Z=x_*+s n(b)+\lambda(n(b)+iv),\quad 0\le s\le t.        \tag{6}
\]
The complexified wall has a unique nearby simple root
\[
        \lambda_*(s,v)=t-s+O((t-s)^2),\qquad
        Z_*(s,v)=b+i(t-s)v+O((t-s)^2)
\]
by the implicit function theorem. At that root
\[
 \frac{\partial_\lambda Y^-}{\partial_\lambda Y^+}
       =P(b)+i(t-s)\partial_vP(b)+O((t-s)^2).
\]
Since \(|P|=1\) on the real wall and the derivative is nonzero, the modulus differs from 1 by at least \(c_1(t-s)\), for \(t\) sufficiently small. In particular for \(s\) near 0 every row \(Y^--\rho Y^+\), \(|\rho|=1\), has a simple zero there. This is where a genuine variation of the exterior pressure phase is needed.

Suppose contrary to the claim that real smooth zero patches pass through \(b_j\to b\), after subselection. Pass also to \(\rho_j\to\rho\). Use (6) based now at \(x_0\), with the outward normal \(n_0\) to \(\Sigma\) and corresponding unit tangent \(v\) in a smoothly transported arc (the same angle label is used for limits). Denote these targets by \(Z_j(s,\lambda,v)\). We will keep \(s>0\), eventually as small as
\[
                              \delta=h^{3/2}.                            \tag{7}
\]
For the limiting feet choose a single closed disk \(L\) centered at \(t\) of radius, say, \(t/4\), and \(0<s_1<t/16\). After decreasing \(t\) if needed, and then reducing the disk radius and \(s_1\) if needed, the row \(Y^--\rho Y^+\) on (6) has exactly one zero in \(L\), simple and uniformly away from its boundary for \(0\le s\le s_1\) and all angles in the arc. More explicitly, one may first take a small disk centered at \(\lambda_*(0,v_*)\) for one interior angle \(v_*\), inside \(|\lambda-t|<t/4\), then shrink the angle arc and \(s_1\) by continuity. We use this latter choice of \(L\). All estimates on this range also hold on a slightly larger disk inside \(|\lambda-t|<t/4\).

**Exterior continuation from the plate.** Here and below the squared length of a complex vector uses the bilinear dot product. With \(y\in\Sigma\), \(r=|y-x_0|\), put \(Q=(Z_j-y)^2\). The exact formula is
\[
 Q=r^2+s^2+2s\lambda-2(s+\lambda)n_0\cdot(y-x_0)
                  -2i\lambda v\cdot(y-x_0).
\]
The uniform estimate \(|n_0\cdot(y-x_0)|\le C r^2\) holds on the whole compact plate, with constants bounded for small parallel depths. Taking the real part after division by \(\lambda\), then using the imaginary part, gives, for \(0<s\le s_1,\lambda\in L\),
\[
                |Q|\ \ge\ c_t(s+r^2+|v\cdot(y-x_0)|).                  \tag{8}
\]
Indeed \(\Re(1/\lambda)\gtrsim 1/t\) absorbs the normal term in \(Q/\lambda\). This argument applies along the straight segment of parameters from 0 to \(\lambda\) except at 0, where the target is real and exterior. It selects the square root positive on real targets. On the remaining path \(s_1\le s\le t\), at \(\lambda=\lambda_*(s,v)\), \(Q\) also misses zero, uniformly for large \(j\), and the same is true on small disks following this path. To see this use the same argument for \(s<t\) since \(\lambda_*/(t-s)=1+O(t-s)\), and the real exterior point at \(s=t\), then compactness. The segments from zero give compatible germs on overlaps. The collar continuation of the reference at these targets agrees with its layer continuation, by following the segments in the complex neighborhood of \(b\).

For clarity we give the layer estimates needed up to (7). Write \(\Phi^\pm(Z,y)=e^{\pm ik\sqrt Q}/(4\pi\sqrt Q)\) and
\[
    B^\pm(Z,y)=\partial_{n_y}\Phi^\pm(Z,y)\mp i\eta\Phi^\pm(Z,y),
    \qquad \eta>0.
\]
For the continued pair \(Y_j^+,Y_j^-\) of \(V_j,\bar V_j\), one can use the reference plus the corresponding combined layers on \(\Sigma\) with data \(g_j-f,\overline{g_j-f}\). Indeed the incident parts cancel. The exterior boundary operator is \(\tfrac12 I+T^\pm\), where \(T^\pm\) has the above kernel on the wall away from the diagonal. We spell out some bounds to avoid requiring any uniform Sobolev control of the traces.

Each \(T\) is compact on \(L^1(\Sigma)\) with kernel \(O(|y-z|^{-1})\) and first tangential derivatives \(O(|y-z|^{-2})\), by smoothness, normal quadratic contact and truncation of the diagonal. The adjoint kernel acts continuously on continuous functions. The inverse of \(\tfrac12 I+T\) exists on \(L^1\). Indeed an element of its kernel equals \((-2T)^3\) applied to itself and is continuous by the convolution estimates below. The combined layer vanishes outside by exterior Dirichlet uniqueness. The jump relations inside give homogeneous impedance data with nonzero imaginary coefficient, hence the interior field is zero by Green's identity and Cauchy uniqueness, and the density is zero. Here one may first use that \(T\) maps bounded functions to \(C^\gamma\) for every \(0<\gamma<1\) by splitting at the separation of the two evaluation points. The null density thus has \(H^{1/2}\) regularity and the energy jump relations apply. Fredholm theory gives the asserted inverse. For \(H^{1/2}\) data the resulting layer agrees with the usual exterior solution (equivalently use the same combined-field argument on \(H^{1/2}\), with the order minus one smooth-wall layer operators). All these arguments work with the conjugate sign as well.

If \(\nu\) denotes one of the two difference data measures \(\mu_j-f\,dS,\bar\mu_j-\bar f\,dS\), the corresponding density, written as a measure, is
\[
 \varphi\,dS=2\nu+R_j\,dS,\qquad
 R_j=-4T\nu+8T^2\nu-8T^3(\varphi\,dS).                                \tag{9}
\]
Here integral operators on measures produce functions, identified with their surface densities when iterated. The measures \(\varphi\,dS\) have bounded variation by (2) and invertibility, and converge weak star to zero. In fact any weak limit solves the homogeneous equation on measures, by continuity of the adjoint on continuous tests. It is absolutely continuous since \(T\) takes measures into \(L^1\), and so is zero.

We record details of the kernel estimates used in (9). A convolution of two inverse distances on our compact surface is bounded by \(C(1+|\log |y-z||)\) near the diagonal. With one power \(3/2\) instead of 1 it is bounded by \(C(1+|y-z|^{-1/2})\). Split into disks of radius \(|y-z|/2\) at both endpoints, their remaining neighborhood of radius \(2|y-z|\), and dyadic annuli farther away, using area \(O(R^2)\) in radius \(R\). By the first derivative bound and the size bound,
\[
 |T(y,z)-T(y',z)|\le C |y-y'|^{1/2}
                  (|y-z|^{-3/2}+|y'-z|^{-3/2}).
\]
Consequently the kernel of \(T^2\) satisfies this same estimate, as does \(T\), with size at most \(C/|y-z|\). The kernel of \(T^3\) is jointly continuous, uniformly Hölder of order \(1/2\) in either variable. For example integrate the preceding difference against the logarithmic bound for \(T^2\), uniformly finite by Hölder's inequality, and use the transposed estimate for the other variable. In particular the last term of (9) tends uniformly to zero.

The following local version will be useful. For each sign there are constants \(c_j\to0\) such that near \(x_0\)
\[
 |R_j(y)-c_j|\ \le\ C\left[
        r^{1/2}+h^{1/2}
        +\sum_{|x_l-y|\le C_0 h}\int |y-z|^{-1}\,d|\mu_l|(z)
                               \right].                                \tag{10}
\]
For the first two terms of (9) applied to the discrete clusters use as constant their values at \(x_0\) omitting centers within \(C_0h\), with \(C_0\) a fixed large number. Use the full values for the smooth subtracted data, distant measures and the last term. To check convergence of the constants, centers in an annulus of radius \(R\gtrsim h\) have total variation \(O(R^2)\) by separation. The retained kernel contribution from a ball of radius \(\epsilon\) about \(x_0\) is thus \(O(\epsilon)\) for \(\epsilon\gg h\). Away from the ball use a continuous cutoff and weak convergence. For (10), centers at distance larger than \(C'(r+h)\) from \(x_0\) contribute at most \(C r^{1/2}\) to the difference by the kernel difference bound and the annular count. Remaining centers outside distance \(C_0h\) of the evaluation point contribute \(O(r+h)\) at that point by the same count about it, and the corresponding retained constants are \(O(r+h)\). The integrals in (10) bound everything closer. Smooth data obey the same Hölder bound directly. This proves (10).

**Angular control down to the chosen scale.** Use normalized length measure on the fixed angle arc. Let
\[
                 W(v,y)=(\delta+r^2+|v\cdot(y-x_0)|)^{-3/2}.
\]
For \(r\) small and nonzero the tangential projection has length comparable to \(r\). Integrating the inverse power near the two zeros of the cosine gives
\[
 \langle W\rangle_v \le C\min\{\delta^{-3/2},\,
                 1/(r\sqrt{\delta+r^2})\}\le C/r^2.                     \tag{11}
\]
In particular the surface integral of the angular average on a fixed small disk is \(O(1+|\log h|)\). For \(r>\delta\) use \(C/r^2\) and for \(r\le\delta\) the first bound.

All estimates below on the small-\(s\) portion are uniform for
\(\delta\le s\le s_1,\lambda\in L\), with suprema taken *before* angular integration. The kernels have the decomposition
\[
 B^\pm(Z_j,y)=K(Z_j,y)+O(1+|Q|^{-1/2}),\qquad
 K(Z_j,y)=\frac{(Z_j-y)\cdot n_y}{4\pi Q^{3/2}}.                         \tag{12}
\]
Indeed \(e^{\pm ik\sqrt Q}(1\mp ik\sqrt Q)=1+O(Q)\). In a small disk the leading kernel is bounded by \(C W\). The single inverse power remainder has bound \(C(1+(\delta+r^2)^{-1/2})\). Away from that disk all kernels are smooth with compact parameter bounds also at \(s=0\).

First,
\[
      \left\langle \sup_{s,\lambda}
           \left|\int_\Sigma B^\pm(Z_j,y) R_j(y)\,dS_y\right|
                                                   \right\rangle_v=o(1).       \tag{13}
\]
To treat the constants in (10), the action of \(B^\pm\) on constant density is bounded uniformly, without an absolute value inside the integral. In (12) localize near \(x_0\) and differentiate \(Q\) along a real smooth surface direction equal at \(x_0\) to \(v\). The derivative is \(-2i\lambda\) there and stays bounded away from zero on a fixed small disk. Writing \(Q^{-3/2}\) via the derivative of \(Q^{-1/2}\) and integrating by parts on the surface with a smooth cutoff gives a bound by \(C\int(1+1/r)\,dS\), uniform by (8). Now subtract \(c_j\). Outside any fixed smaller disk the action tends uniformly to zero with a smooth cutoff by weak convergence of the remainder measures and compactness of the test family. In a disk of radius \(\epsilon\), the \(r^{1/2}\) and \(h^{1/2}\) bounds in (10) cost \(O(\epsilon^{1/2}+h^{1/2}(1+|\log h|))\) by (11). For each spike term in (10) its unweighted integral over \(|y-x_l|\le C_0h\) is \(O(h^3)\), by (3) and integration of the inverse distance. The boundedly many centers within \(2C_0h\) of \(x_0\) thus cost \(O(h^3\delta^{-3/2})=O(h^{3/4})\). For the other centers use \(C/r_l^2\) and sum by annuli, at cost \(O(h(1+|\log h|))\). This proves (13) on first taking the upper limit and then \(\epsilon\downarrow0\).

Second, the \(O(1+|Q|^{-1/2})\) kernels in (12), individually with either difference datum in (9), give \(o(1)\) uniformly. Indeed their cost near \(x_0\) is \(O(\epsilon+h^2/\sqrt\delta)\) by the annular count, including the central cluster, and the kernels themselves away from \(x_0\) converge against the difference measures uniformly in all parameters. Throughout, this use of weak convergence is justified by uniform approximation of compact continuous test families by finite nets and the uniform variation bound.

Third, in the leading kernel on all the local clusters we may replace each by its mass at the center with angular average of the supremum of the error \(o(1)\). The change in \(Q\) on the cluster is \(O(h^2)=o(\delta)\), and the numerator in (12) changes by \(O(h^2)\). The continuous branch therefore gives an absolute kernel difference at most \(C(h^2/\delta) W(v,x_l)\). The central error costs
\(O((h^2/\delta)h^2\delta^{-3/2})=O(h^{1/4})\).
The rest cost \(O((h^2/\delta)(1+|\log h|))\) by (11) and separation. The same computation with a fixed smooth cutoff near the foot is valid, with constants allowed to depend on that cutoff.

It follows that for the row eliminating the central mass,
\[
 \left\langle\sup_{s,\lambda}
 \left| (Y_j^- -\rho_j Y_j^+)(Z_j)
             -(Y^- -\rho_j Y^+)(Z_j)\right|\right\rangle_v=o(1).         \tag{14}
\]
Indeed after (9), (12), (13) and the replacements, the leading row is twice the layer with masses \(\bar M_l-\rho_j M_l\) minus the corresponding smooth reference row. The central mass vanishes. The local cost of the others tends to zero in the iterated limit by (11) and (4). For the smooth reference, \(\bar f(x_*)-\rho f(x_*)=0\). To see this, for every fixed small \(\epsilon\), test against continuous functions supported in \(B_\epsilon(x_*)\) with norm at most one, replacing the clusters by their masses, now just by uniform continuity. By (4) the variation of the limiting row on this disk is \(o(\epsilon^2)\) as \(\epsilon\downarrow0\). Continuity gives the assertion. Also \(f(x_*)\ne0\) since \(f(x_*)=-tq(b)+O(t^2)\). For a possible slow convergence of the row at \(x_0\), subtract its constant value there with a fixed smooth cutoff equal to one near the foot. That term tends uniformly to zero by the integration by parts just used for constants. What remains in the small disk is \(O(r)\) and costs \(O(\epsilon)\). Away from the disk the difference terms cancel in the limit by (2). This gives (14) without a rate in (2).

In contrast, the plus component alone obeys
\[
 \left\langle\sup_{\lambda\in L}
       |Y_j^+(Z_j(\delta,\lambda,v))-2 M_0 K(Z_j(\delta,\lambda,v),x_0)|
                                      \right\rangle_v=O(1+|\log h|).    \tag{15}
\]
For this estimate sum the absolute bounds \(C h^2/r_l^2\) for noncentral masses, integrate the smooth reference data by (11), and use (13) and the preceding error estimates. All terms away from the small disk are bounded. At \(s=\delta\) the isolated term in (15) has modulus
\[
       \frac{2|M_0|\,|\delta+\lambda|}
            {4\pi|\delta^2+2\delta\lambda|^{3/2}}
                         \ \ge\ c_2 h^2\delta^{-3/2}=c_2 h^{-1/4}.       \tag{16}
\]
In particular by Markov's inequality we can choose one angle for each large \(j\) with the supremum in (14) tending to zero and the supremum in (15) less than half of (16)'s lower bound. Thus the row is uniformly close at that angle throughout the small-\(s\) range, yet at its endpoint the plus component has no zero anywhere in \(L\).

**Following the common zero.** On the part \(s_1\le s\le t\) both components converge to the reference pair uniformly in complex neighborhoods of the indicated path, for all angles, by the layer representation, bounded weak convergence and compactness. This also holds in a fixed complex neighborhood of \(b\). There \(Y_j^+\) has a simple graph over a connected complex bidisk in tangential coordinates, after shrinking to fixed boxes. The real two-dimensional zero patch at \(b_j\) projects onto a real open set: the real normal direction is excluded from its tangent space by the nonzero normal derivative. The minus component therefore vanishes identically on that graph by the holomorphic identity theorem in the two coordinates. This conclusion does not use any lower bound for the size of the real patch.

Along (6) at the chosen angle the plus component consequently has a common root near \(\lambda_*(s,v)\) from \(s=t\) to \(s=s_1\). More explicitly, the simple reference zeros have a uniform isolating radius along the compact interval by their nonzero derivative and bounded second derivatives. The perturbed simple branches agree on overlaps by uniqueness, and the minus component evaluated on them vanishes along the interval by analytic continuation in \(s\), starting in the box around \(b\). At \(s=s_1\) this common zero is inside \(L\). On \(\delta\le s\le s_1\), (14) at the chosen angle, convergence of the reference frames and \(\rho_j\to\rho\) give exactly one simple zero in \(L\) of \(Y_j^--\rho_jY_j^+\), by Rouché's theorem with a uniform boundary margin. It continues the preceding common zero. In detail the row root is locally holomorphic in \(s\) even at the two endpoints since \(s>0\). At \(s_1\) its germ agrees with the previous root, which makes both fields vanish. By the identity theorem the plus component vanishes on this row root down to \(s=\delta\), contradicting (15)–(16).

Finally (5) implies (4): the absolute discrepancy at center \(l\) is bounded by \(C h^2(r_l^\gamma+h^\alpha)\) for some \(\gamma>0\), using the central lower bound. Summing on dyadic annuli gives \(O(\epsilon^\gamma+h^\alpha(1+|\log h|))\). For actual matches Rellich uniqueness gives the common exterior equality, and the second Dirichlet trace yields the real zero patches wherever exposed in the exterior of \(H\). If the complete walls tend to \(\Gamma\) in Hausdorff distance, the maximum in a small outward normal graph box need not itself be a graph. Exposure near \(b\) still follows when the walls enclose \(H\): the ray from \(b\) along its outward normal may meet distant parts of the solid, so instead use the normal segment from depth \(t/2\) to a fixed small positive offset, joining the latter through the exterior of a thin outer parallel of \(D\) to infinity. The initial endpoint lies on the inner side, being connected to \(H\) within the inner parallel solid at a smaller depth than \(t\), away from the converging walls. The final endpoint lies on the unbounded side. The last intersection on the segment is therefore exposed and tends to \(b\), with \(H\) at positive distance. For strict nesting of actual solids with \(\bar A_j\subset B_j\), exposure also holds on all of \(\partial B_j\) directly since the own exterior of \(B_j\) is connected. This proves the conclusions.
