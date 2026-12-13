# Native author snapshot, propositions 234 through 237

These native author proofs are not independent verdicts. The CB problem remains open.

# Proposition 234. Signed pressure balance and the full normal phase transition on a missed enclosing surface

## statement

In the uniform collar of Proposition 232 let \(b_0=\bar q/|q|\), let \(t_j(y)\) solve \(\Re(b_0U_j)=0\), and let \(\beta_j(y)=\Im(b_0U_j)(y,t_j(y))\). Take the shorter half-widths \(h_j\) of that proposition. All the true materials are disjoint from the fixed collar. Unless the full complex wall exists, \(\beta_j\) takes both strict signs for each sufficiently large \(j\), and
\[
                    \int_{N_{h_j}(S)}|\Im(\nabla U_j/U_j)|^2=\infty.
\]
On every normal segment with \(\beta_j(y)\ne0\), for \(p_0\ge1\) write \(C_{p_0}=\int_{\mathbb R}(1+s^2)^{-p_0}\,ds\). The sharper estimate is the uniform asymptotic formula
\[
 \int_{-h_j}^{h_j}|\Im(\partial_t U_j/U_j)|^{p_0}\,dt
  =(C_{p_0}+o(1))\,|q(y)|^{p_0-1}|\beta_j(y)|^{1-p_0}.
\]
For \(p_0=1\) the signed integral is \(-\pi\operatorname{sgn}\beta_j(y)+o(1)\). In particular the absolute normal variation restricted to the shrinking collar, as a measure extended by zero outside that collar, converges weakly along failed stages to \(\pi\,dS\) on the whole candidate surface.

## proof

The projected root graphs converge to \(S\) in \(C^1\) by the implicit function theorem and the uniform conormal bound. Orient their normals by the chosen positive normal to \(S\), taken outward. The weight \(\Re(b_0\partial_{\nu_j}U_j)\) on the graph converges to \(|q|\) uniformly. At the graph the exact physical normal current is \(-\beta_j\Re(b_0\partial_{\nu_j}U_j)\). Its integral is zero by the divergence theorem in the bounded side, removing any enclosed material with its actual zero wall. Connectedness and clearance put the material on just one side. Thus either \(\beta_j\equiv0\) or it changes sign. Each zero in the latter case is a point of nonzero normal derivative of the complex field. A finite-energy neighborhood would give an open complex face by Proposition 232; its graph propagation would give the entire wall, a contradiction. The short collar contains the root graph since \(t_j=O(\sup_S|U_j|)=o(h_j)\).

For the normal calculation use \(s=\Re(b_0U_j)\) as coordinate on each segment. Its derivative in \(t\) converges uniformly to \(|q(y)|\) on the short collar, and its two endpoint magnitudes are \((|q|+o(1))h_j\). Write \(\Im(b_0U_j)=v(s)\). Then \(v(0)=\beta=\beta_j(y)=o(h_j)\) uniformly: the imaginary part at \(t=0\) is at most \(\sup_S|U_j|\) and the normal displacement is of that order. Also \(v'=o(1)\) uniformly. There is a uniform bound on \(v''\) in these coordinates. Indeed the fields are uniformly bounded on a fixed open collar and solve the same constant-coefficient Helmholtz equation; interior derivative estimates on a smaller collar, or its local cutoff Green formula, bound second derivatives. The coordinate derivative \(ds/dt\) is bounded below.

The signed phase derivative in \(s\) is \((sv'-v)/(s^2+v^2)\). At \(s=|\beta|\sigma\), after multiplication by \(|\beta|\) it converges uniformly on every fixed bounded \(\sigma\)-interval to \(-\operatorname{sgn}\beta/(1+\sigma^2)\), uniformly over nonzero \(\beta\). For the rest of the interval \(|sv'-v|\le|\beta|+Cs^2\), by the bound on \(v''\). The scaled \(p_0\)-energy tail for \(|s|\ge L|\beta|\) is at most \(C L^{1-2p_0}+C|\beta|^{p_0-1}h_j\), using the denominator \(s^2+v^2\ge s^2\). The same absolute tail estimate applies to the signed integral at \(p_0=1\). Send \(j\) and then \(L\) to infinity. Changing back to \(t\) supplies the factor \(|q|^{p_0-1}\). In a failed stage the normal projection of all exact complex zeros on this graph has area zero as in Proposition 232. The uniform variation estimate, the normal Jacobian and the shrinking width prove the statement about the limiting mass. This computation uses unweighted phase speed; the measured finite acoustic energy density contains the extra weight \(|U_j|^2\).

# Proposition 235. An isolated phase singularity of any vanishing order in a genuine one-plane experiment

## statement

For every \(k,d\), every positive integer \(m\), any prescribed point and any prescribed clearance, a single connected original obstacle under its unit plane realizes an isolated complex zero of order \(m\) at that point. All sufficiently small nonzero loops in its punctured neighborhood have zero phase winding. The physical phase speed belongs locally to \(L^p\) for every \(1\le p<2\), but not to \(L^2\), and there is no open common zero face there. Even at an order-two isolated zero, an arbitrarily long finite initial Taylor jet can be that of a real field carrying a full nodal cone while the true joint zero is isolated. The critical phase integrability exponent in the latter examples can approach one.

## proof

Use the local connected interpolation theorem of reference 345, with its scoped independent binding 346 (paper_id: local reference 345, theorem_id: (1)–(2), no arXiv id). Its full statement uses a central sphere \(S_b\), \(L>b\), physical incoming \(p\) at fixed \(k,d\), and the regular expansion with coefficients \(a_{\ell j}\) in the basis \((2\ell+1)!!\,j_\ell(kr)Y_{\ell j}/k^\ell\) with axis \(d\), with norm \(\sum |a_{\ell j}|L^\ell\). For any zonal regular target \(q\) of finite such norm, integer \(N\ge0\), \(h>L\) and \(\delta>0\), a single original smooth connected hard solid outside \(\overline B_h\) satisfies \(\|U_D[p]-q\|_L<\delta\) and \(a_{\ell j}(U_D[p])=a_{\ell j}(q)\) for every \(\ell\le N\) and all \(j\). Its scattered response to every axisymmetric outgoing load exterior to \(S_b\) is bounded in the same norm by \(\delta\) times the sum of the \(H^{1/2}\) trace norm and \(H^{-1/2}\) normal derivative norm of the load on \(S_b\). The source first attains the finite zonal coordinates with remote physical tori, obtains signed spanning for every finite coordinate from the true point Green fields of positive beads, and retains degree through positive-width reconnection. The returned solid need not have axial symmetry. Only its exact finite unit-plane controls are used here.

Let \(z\) denote the polar coordinate \(\omega\cdot d\), let \(P_\ell\) be the Legendre polynomial and normalize the regular zonal mode \(Q_\ell\) to have leading term \(r^\ell P_\ell(z)\). Take the finite target \(Q_m+iQ_s\) with \(s>m\) and \(P_s\) nonzero at all zeros of \(P_m\). The choice \(s=m+1\) always works by the three-term recurrence and \(P_0=1\). All \(m\) roots of \(P_m\) are simple and lie in \((-1,1)\), for instance from its orthogonality to lower-degree polynomials. Interpolate through \(N=s\). This fixes all spatial Taylor coefficients through that order, since omitted regular modes start in their own degrees. Translation to the desired point multiplies the true field by the single constant phase \(e^{ikd\cdot x_0}\), which does not affect the conclusions. The clearance is supplied by \(h\).

Near each simple angular zero of \(P_m\), use local angular coordinates \((\tau,y)\) at radius \(r\), with \(\tau=r^{-m}\Re U\) after the constant phase adjustment. This is a uniformly smooth change with bounded angular distortion and bounded \(r\)-derivative, by its convergent series at \(r=0\). Its transverse angular derivative is bounded below there. Put \(a=s-m\). In these coordinates
\[
        r^{-m}U=\tau+i\,r^a B(r,\tau,y)
\]
with \(B\) smooth, all its fixed derivatives bounded, and \(|B|\ge c>0\) on a sufficiently small fixed tube around each limiting zero latitude. Outside these tubes the leading real part is bounded away from zero. The origin is thus an isolated zero. Every loop in a sufficiently small punctured three-ball has trivial winding, since it contracts there without a zero.

Inside each tube the angular derivative transverse to the latitude has phase magnitude comparable from below to \(r^{-a}\) for \(|\tau|\le c_1r^a\), since \(|B-\tau\partial_\tau B|\ge c/2\). There is a spatial factor \(1/r\). The full spatial phase gradient has upper bound \(C r^{a-1}/(\tau^2+r^{2a})\) throughout the tube by differentiating in \(r,\tau,y\), using boundedness of the coordinate derivatives just described. Off the tubes its size is \(O(r^{a-1})\). It follows by integrating in \(\tau\), with volume comparable to \(r^2\,dr\,d\tau\,dy\), that its \(p\)-integral near the origin converges exactly when
\[
             \int_0^{r_0}r^{2+a-(1+a)p}\,dr<\infty,\qquad
                  p<1+\frac{2}{1+a}\quad(p\ge1).
\]
For the lower bound it suffices to integrate the stated transverse derivative on \(|\tau|\le c_1r^a\) on any smaller latitude patch. At equality there is logarithmic divergence. Taking \(a=1\) proves the first assertion. For \(m=2\) the roots are \(\pm1/\sqrt3\); arbitrarily large \(s\) avoid both, since consecutive Legendre polynomials cannot both vanish at \(1/\sqrt3\) and each has fixed parity. These actual fields agree with \(Q_2\) through \(s-1\) but have no zero in a punctured ball. This is a countertest for an implication about one measured field and produces no pair of distinct realizers.

# Proposition 236. A topological test on the continued physical phase at one frequency

## statement

The phase speed of any nonzero real analytic complex Helmholtz field in three dimensions belongs locally to \(L^1\), including across real zero sheets. No larger fixed local integrability exponent holds for every original pure-plane field.

Suppose that the measured outgoing germ continues single-valuedly throughout \(\Omega=\mathbb R^3\setminus S(F)\), with the canonical \(S(F)\) of Proposition 227. Put \(U=p+s\) on \(\Omega\) and let \(\Sigma\) be the set of points there at which the unweighted phase speed fails to be square integrable on every neighborhood. Then \(K=S(F)\cup\Sigma\) is compact. The analytic map \(H=U/\bar U\) extends over \(\mathbb R^3\setminus K\). If this map admits a continuous real argument there, the original fiber is a singleton. It suffices that \(H^1(\mathbb R^3\setminus K;\mathbb R)=0\). More generally the same conclusion holds upon enlarging the domain of the circle-valued phase by a continuous extension beyond any of its excluded points, if that enlarged domain contains every true nonzero component and the extended phase has a real argument. Isolated removed points cannot by themselves supply a nonzero period.

On an arbitrary physical section, without a single-valued continuation assumption across different sections, every bounded nonzero component \(P\) contains a loop on which the physical projective phase has nonzero even degree. In particular if such a loop bounds a disk in the physical fluid, every spanning disk in that fluid meets \(\Sigma\) for that section. Singularities can in general also have zero winding, as Proposition 235 shows.

## proof

At a point of order \(m\) choose three independent real directions \(e\) where the leading homogeneous term does not vanish. For each direction complexify its line parameter \(t\), using real transverse coordinates \(y\). A sufficiently small circle about zero encloses exactly \(m\) zeros for all small \(y\), and there is a unit holomorphic factor on a smaller cylinder, as in the contour preparation in Proposition 233. On each real segment away from zeros, \(\partial_t\arg U\) is the imaginary part of the logarithmic derivative of that unit plus the sum of the imaginary parts of \(1/(t-\zeta)\) for the inside roots, with multiplicity. A nonreal root contributes at most \(\pi\) in absolute integral and a real root contributes zero off itself. The unit contributes a uniform finite amount. Integration in \(y\), and the three independent directions, give local \(L^1\). Proposition 235 with \(m=2\) and arbitrarily large \(s\) rules out every universal exponent greater than one for true original fields.

The exceptional set is relatively closed by its definition. There are no true zeros at sufficiently large radius, by the unit plane and outgoing decay, and \(S(F)\) is compact. This proves compactness. Proposition 233 and uniqueness on overlaps give the claimed analytic circle-valued extension. Every physical section in \(\Omega\) has the continued branch by the canonical inclusion \(S(F)\subset\bar D\) and exterior continuation.

For a bounded nonzero component \(P\) in an actual section write \(\rho=|U|\). If the ordinary phase had no nonzero winding on any loop of \(P\), it would have a real lift \(\theta\). Testing \(\operatorname{div}(\rho^2\nabla\theta)=0\) against a small-amplitude cutoff times \(\arctan\theta\) gives \(\int_P \rho^2|\nabla\theta|^2/(1+\theta^2)=0\), by the same calculation as on the sphere in Proposition 233. Here the cutoff is compact in \(P\) since all finite boundary values on the fluid or on the own wall are zero. The physical gradient is bounded up to the own smooth wall, and the error tends to zero on \(0<\rho<2\delta\). Thus the phase would be constant on \(P\), hence in the whole connected exterior by analyticity, contradicting the traveling plane at real infinity. A nonzero-winding loop therefore exists, and \(H\) has twice that winding on it. No such loop can bound a disk on which \(H\) extends continuously. If \(H^1\) of the indicated open domain vanishes over the reals, the closed form \(H^{-1}dH/i\) is exact there, giving a real argument on each connected component. A finite or locally finite collection of points does not obstruct the contraction of a contractible loop in an open three-dimensional domain, by a small perturbation of an interior spanning disk.

Finally a distinct actual pair forces a bounded physical nonzero component on at least one bank by the first-hit argument in Proposition 231, including when some other common fluid is hidden. A global phase lift as stated would exclude that component. The test places no genus restriction on the original walls. Its topological premise is about a set defined by the measured continuation and its actual phase singularities.

# Proposition 237. Physical small-level vortex curves recover the transverse boundary measure of each realizer

## statement

Use the true total \(U\) and its normalization \(U/p\) from one physical experiment. For a regular \(0<a<1\), at almost every \(\theta\) take the oriented curves \(U=a e^{i\theta}\) and \(U/p=a e^{i\theta}\) in the complete own exterior. Orient each by the cross product of the increasing amplitude and increasing phase gradients. Write \(C_0(a),C_d(a)\) for their oriented integration currents averaged with \(d\theta/(2\pi)\). With \(X_a=\{x\in G:|U(x)|>a\}\),
\[
      C_d(a)-C_0(a)=-\frac{k}{2\pi}\,\nabla 1_{X_a}\times d .
\]
Their difference determines \(X_a\) up to null sets. As \(a\downarrow0\) through regular values it converges in distributions to \(-k(\nu_D\times d)\,dS_{\partial D}/(2\pi)\), determining the entire closed material, including nonconvex parts. This statement uses the full physical curves; it does not presume that all such curves are accessible from the far field.

In particular, for two hypothetical distinct original realizers let \(E\) be their unbounded joint fluid, take a ball of radius \(R\) containing both materials, and let \(L(a)\) be the sum of the angular mean lengths of the four families of closed curves outside \(E\), for the two fields and two phase conventions above. Then
\[
 \liminf_{a\downarrow0,\ {\rm regular}} L(a)
 \ \ge\ \frac{k}{2\pi}\big\|\nabla(1_A-1_B)\times d\big\|_{\rm TV}
 \ \ge\ \frac{k}{4\pi R}|A\mathbin{\triangle}B|.
\]
At strict inclusion the middle expression equals \(k/(2\pi)\) times the sum over both complete walls of \(\int|\nu\times d|\,dS\). Equivalently each surface integral is the height integral of the lengths of its plane sections perpendicular to \(d\).

## proof

At \(a>0\) the amplitude level is separated from the complete true wall by continuity. It is compact since \(|U|\to1\) at infinity. Regular values have full measure by Sard's theorem on the true smooth exterior. On the resulting compact smooth surface \(\Gamma_a\), set \(n=\nabla|U|/|\nabla|U||\), pointing into \(X_a\). Local phase arguments suffice; their differentials agree on overlaps. The surface coarea formula applied in local phase coordinates and summed by a partition of unity gives the averaged oriented curve measure \(n\times\nabla_{\Gamma_a}\arg U\,dS/(2\pi)\). Indeed the unit tangent to each regular level is \(n\times\nabla_{\Gamma_a}\arg U/|\nabla_{\Gamma_a}\arg U|\), and coarea restores the denominator. Critical points give zero surface integrand even when a phase is constant on a component. Almost every phase is regular, and its compact one-manifold is a finite union of closed curves. Replacing \(U\) by \(U/p\) subtracts the tangential projection of \(kd\) from the phase gradient on exactly the same amplitude surface. This proves the formula since \(\nabla 1_{X_a}=n\,dS\). It also proves the formula on any portion cut out at the level of entire nonzero components.

If two such superlevel indicators have the same displayed derivative, their difference is compactly supported and its derivatives in every direction perpendicular to \(d\) vanish. A compactly supported distribution constant in even one nonzero coordinate direction is zero, by translation invariance. Thus the difference of currents determines the indicator. Almost everywhere \(1_{X_a}\to1_G\), the interior zero set having measure zero by analyticity and nontriviality of the total. Distributional differentiation therefore gives the stated wall measure with material-outward normal. The closed smooth material is determined by its indicator up to null sets because its interior is regular open.

In \(E\) the full totals agree by Rellich and continuation. At each finite boundary point of \(E\) any actual section there either ends at its own wall or takes the value zero by continuity from the other body's wall in \(E\). Thus a nonzero level curve in either own exterior cannot meet that boundary. The portions exterior to \(E\) in the statement comprise whole closed curves and may run through hidden common fluid. The like-gauge oriented contributions in \(E\) cancel. The total variation of the difference between the two current differences is bounded above by \(L(a)\). Lower semicontinuity of total variation under the proved distributional convergence gives the first inequality. For \(f=1_A-1_B\), slicing in any one unit coordinate \(e\perp d\) yields \(\|f\|_1\le 2R\|\partial_e f\|_{\rm TV}\), from the length of its housing interval and one-dimensional variation. Equivalently prove this first for compact mollifications in a slightly enlarged ball and then take the limit. Also \(\|\partial_e f\|_{\rm TV}\le\|\nabla f\times d\|_{\rm TV}\). Disjoint walls at strict inclusion give the sum of their variations, and surface coarea for the height \(d\cdot x\) gives the last assertion. No critical conormal strata have been deleted in the limiting wall identity.
