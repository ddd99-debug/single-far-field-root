# Continuous true descent while following the exposed minimum

## ND1. Statement and budget

Use MV and NS with any fixed nonzero radial test satisfying their moments. The same argument applies to an angular profile as in NT1–NT2. We prove an actual derivative estimate for the objective of the full **moving** graph. The buried graph follows the retuned and restored RX path, and at every parameter value we put the exposed graph at its actual normal minimum height $\tau$ and use its mirror. Write $\Phi_*(t)$ for the true recalculated value here. Thus one simultaneously changes the true pressure, chamber and all terms of (5) built from that pressure and geometry. The reference doublet and jet hypotheses for the construction are imposed before moving the exposed graph, as in MV.

**Theorem ND.** On these actual paths, for $\eta^{11B_*/10}\le t\le\eta^{B_*}$,
$$
       \Phi_*(t)\asymp t^2\eta^7,\qquad
       t\frac{d\Phi_*}{dt}=(2+o(1))\,\Phi_*(t) .                  \tag{ND.1}
$$
All estimates are uniform in this interval, with constants allowed to depend on the fixed profile. Given fixed $k_0\ge2$ and $\epsilon>0$ we can take the orders and exponents so that for $j\le k_0$
$$
  \frac{d\Phi_*}{dt}
          \ \ge\ \Phi_*^{1/2+\epsilon}
                      \left(\|\partial_t I\|_{C^j}
                                      +\|\partial_t\tau\|_{C^j}\right). \tag{ND.2}
$$
Use the fixed graph charts of RX and MV, with $I$ including the remote motions in the former. Descend in the direction of decreasing $t$. These paths give arbitrarily long finite strings of exact halvings with the corresponding all-step length bounds, each on its own real configuration and with its own starting level. No uniform derivative claim as a function of arbitrary initial geometry is made.

The first comparison of (ND.1) at once follows by (NS.14), (MV.2). It gives no derivative estimate by itself. We supply the derivative argument. Fix the orders for the estimates below before choosing the low chart orders of RX5. Increase the latter so that all fixed local estimates here are protected, including $C^3$ control for the geodesic charts and as many further fixed orders as indicated. All powers $\eta^{-C}$ below can be taken with $C$ fixed independently of $B_*$ by first fixing those orders, then taking $B_*$ sufficiently large, finally taking $D$ sufficiently large and $a$ small. For fixed low estimates with constants $C_1 a^{-d}$, one can absorb $a^{-d}$ by $\eta^{-1}$ after taking $D$ large enough. We use (NS.11) with the indicated smallness, and can replace $o(\eta^2)$ there by $o(\eta^K)$ for any other **fixed** required power by the same choices.

## ND2. Finite regularity of the speed in the physical tube

Dots denote $d/dt$ and physical normal coordinates are written $\xi$. On the reference face, use
$$
     y(P,\xi,t)=Y_{D(t)}(P+\xi n(P)),
       \qquad y_0=y(P,0,t),\qquad q_0=y_\xi(P,0,t).
$$
The buried motion has speed at most $C\eta^{-j-1}$ in $C^j$ for the fixed orders we need. Indeed the uncorrected part costs $C\eta^{-j}$ and the correction is $o(\eta^{B_*/3})$ in the protected orders on dividing the $C^1_T$ estimate of RX5 by $\eta^{B_*}$. The remote parameters satisfy (RA.6), in particular $|\dot\lambda|\le C\delta^2\eta^{-1}$, since the central speed costs $O(\eta^{-1})$ in $C^1$.

In the physical two-sided tube of MV3 the derivatives of $\dot y$ through each needed fixed order have bounds $C\eta^{-C}$, and are flat at the rim. More precisely for any fixed number of derivatives and any fixed power $j$ needed below their bounds there are
$$
                    C\eta^{-C}d(P)^j .                            \tag{ND.3}
$$
Here the number $C$ in the exponent may depend on the fixed orders. We give the justification to distinguish fixed-order parameter bounds from a derivative of an unspecified little-oh term.

Use the central displacements with angular taper as in NS5, so the coordinates are fixed throughout a smaller observation cone and on the outer collar. The speed of the resulting extension has polynomial bounds in the finitely many chart norms used here. Derivatives of the taper with radial denominator are absorbed by Taylor vanishing of the graph speed to all orders at the rim, using the corresponding fixed number of derivatives. The chart may be chosen invariant in the observation cone along the entire path. The differentiated field in pulled coordinates is bounded by $C\eta^{-1}$ in (RA.4) by (RA.5)–(RA.7). The remote speed enters with the compensated factor $\delta^{-2}$ and costs the same bound. In the outer part of the tube this gives fixed-order bounds by interior estimates as in (MV.3), with at most polynomial factors from the ball radii. In the smaller rim region apply the differentiated cylinder estimates of RP2 and RA4 through the required finite order. Angular flow differentiation of the speed and fixed ordinary derivatives of the central extension have polynomial costs just proved. The angular differentiation is localized away from the remote motions. The same estimates may be taken first in the original RP2 charts and transported to the observation cone by their smooth changes with these fixed-order bounds. Every free coefficient is the prescribed one for all parameter values by RX5, and every forced term has fixed jets too. Differentiation of the finite expansion is justified by the parameter estimates of RP2, RA4 and RZ. Thus the first derivative expansion in physical coordinates has all coefficients zero. Taking the terminal weight beyond all indicated derivatives plus $j+2$ and applying the differentiated remainder bounds on annuli proves (ND.3). Outside the shorter rim region the weight costs only further powers of $a^{-1}$. This argument gives $C^1$ dependence up to the rim in the required ordinary norms, by the uniform remainder on small annuli and ordinary dependence elsewhere.

Write
$$
       h(P,t)=y(P,\tau(P,t),t),\qquad Q(P,t)=y_\xi(P,\tau(P,t),t).
$$
The stationary equation $\Re(\bar Q h)=0$ has normal derivative bounded below by $c d^2$ in (MV.5). At fixed spatial argument differentiation in $t$ gives
$$
          \dot\tau=-\frac{\Re(\overline{\dot y_\xi}\,y+
                                              \bar y_\xi\dot y)}
                            {|y_\xi|^2+\Re(\bar y_{\xi\xi}y)}
                                   \bigg|_{\xi=\tau}.
$$
Consequently $\dot\tau$ has fixed $C^j$ bounds $C\eta^{-C}$ through all required orders and is flat at the rim, with each needed finite vanishing order costing only a fixed further power. Indeed the numerator and its spatial derivatives have (ND.3) to arbitrary fixed vanishing order. Derivatives of the denominator are bounded through the required orders by MV3 and the fixed protected orders there. Differentiation of its inverse loses only finitely many powers of $d$ at each fixed order. This proves the asserted bounds and continuous differentiability by the same uniform small-annulus argument. In particular
$$
        |\dot Q|\le C\eta^{-C} d,\qquad |Q|\asymp d.
$$
Here the first dot is the total parameter derivative including the displacement.

## ND3. Relative derivative of the true minimum trace

At the fixed reference graph the Taylor expansion with the RX5 error, including its parameter derivative, gives
$$
                  \|t\dot y_0-y_0\|_2=o(t\eta^{7/2}).             \tag{ND.4}
$$
In detail the initial field on this graph is $O(a^\infty)$ in $L^2$ by RA3 and MV2. The second field derivative before restoration costs $O(\eta^{-2})$ in (RA.4) by the form estimates, and the correction costs $o(\eta^{4B_*/3})$ in $C^1_T$ there. For the differentiated correction this follows from the first and second bounded derivatives of the solution map in the central $C^1$ chart and (RA.6)–(RA.7). Equivalently apply the first two form identities to the difference of the curves and to their first derivatives. The initial path speed in $T$ is bounded by $C\eta^{B_*-1}$ and the correction and its $T$ derivative have the stated small norm. The parameter $T=t/\eta^{B_*}$ lies in $[0,1]$, so $t\partial_t=T\partial_T$ costs no extra factor. Taking the fixed trace of this expansion gives (ND.4).

We claim
$$
              \| t\dot h-h\|_2=o(t\eta^{7/2}) .                  \tag{ND.5}
$$
Project first onto the real line in $\mathbb C$ perpendicular to $Q(P,t)$. Taylor expansion in $\xi$ and the chain rule give
$$
      t\dot h-h=t\dot y_0-y_0+Q(t\dot\tau-\tau)+e,\qquad
        |e|\le C|\tau|^2+C t\eta^{-C} d\,|\tau| .
$$
For this use the bound (ND.3) on $\dot y_\xi$ with one power of $d$, and the uniform bound for the second normal derivative. The middle term is parallel to $Q$. The error has $L^2$ norm $o(t\eta^{7/2})$ by $d|\tau|\le C|y_0|$, $\|y_0\|_2=O(t\eta^{3/2})$ and (NS.11), increasing $B_*$ as necessary. This proves the perpendicular component by (ND.4). For the parallel component differentiate the stationarity equation itself,
$$
         \Re(\bar Q(t\dot h-h))=-t\Re(\overline{\dot Q}\,h).
$$
After division by $|Q|$ the right side has $L^2$ norm at most $C t\eta^{-C}\|h\|_2=o(t\eta^{7/2})$ by $|h|=|S|$ and (NS.14). This proves (ND.5).

We also record the bound
$$
       \|h^{\rm ev}\|_{H^{1/2}(\partial E_{\rm ref})}
                       \le C t^{1/2}\eta^{-C},                   \tag{ND.6}
$$
where the superscript means even copy to the reflected face in the reference chart. Indeed its $L^2$ norm is $O(t\eta^{7/2})$. Its $H^1$ norm is bounded by a fixed power using the uniform finite smooth bounds of MV3, and it vanishes at the rim. Interpolate on the fixed face charts. Both it and its derivative lie in the full trace space by the vanishing jets.

## ND4. Differentiating the physical transfer

Let $f=(f_1,f_2)$ denote the pair of complex traces of the two Robin solutions in the pulled exposed coordinates, with all operators at the actual current geometry. We prove
$$
                    \|t\dot f-f\|_2=o(t\eta^{7/2}).                \tag{ND.7}
$$
The equation used for this is the exact one in MV5. Denote by $T_+$ the outgoing exterior operator of that proof from a trace on the pair of faces to the conormal in the directions from the rooms into the exterior. Let $R_C$ take Robin data to the trace of the corresponding zero-buried solution in the room. The physical $C$ includes the current nonlocal terms of (5). For a complex trace $h$ write $h_1=\Re h$, $h_2=\Im h$. Then
$$
  f_j=\mathcal A_j(t)h
      :=h_j-R_C\left(\left.(T_+h^{\rm ev})_j\right|_{\Sigma}
                                                     +C h_j\right).
                                                                    \tag{ND.8}
$$
Components on the conormal refer to its real and imaginary parts. All maps and restrictions in this formula are on the current physical surfaces before pullback. In particular area densities must enter every pulled dual pairing. To verify (ND.8), subtract the new true outgoing envelope total from $Y$ on the exterior. The difference has exactly these two Dirichlet traces, outgoing condition and no incident component. Its conormal supplies the correction to each actual pressure. Apply the current Robin inverse to the room difference with components of $Y$ as in MV5. This proves the identity, including the dependence through the updated load.

The $\mathcal A_j$ are real-linear operators with
$$
 \begin{split}
     \|\mathcal A_j \ell\|_{L^2(\Sigma_{\rm ref})}
                  &\le C \|\ell\|_{L^2(\Sigma_{\rm ref})},\\
     \|\dot{\mathcal A}_j\ell\|_{L^2(\Sigma_{\rm ref})}
                  &\le C\eta^{-C}\|\ell^{\rm ev}\|_{H^{1/2}
                                                     (\partial E_{\rm ref})}
 \end{split}                                                       \tag{ND.9}
$$
for smooth flat test traces $\ell$. The first bound is the Robin transpose argument in MV5. Specifically pair the term $T_+\ell^{\rm ev}$ against the zero-extended trace from the transposed Robin problem. Its $H^1$ norm on the pair of faces is at most $C$ times the $L^2$ norm of the test by that argument. Use symmetry of the outgoing and incoming maps, each bounded $H^1\to L^2$ uniformly. Taking real or imaginary parts uses both maps, and the bounded $C$ term costs only the test and input norms. The proof does not use that $\ell$ is a physical solution trace.

For the second estimate it suffices to use energy spaces. We give details of the parameter differentiations, in particular for the varying pressure and the powers at the seam.

* Use the maps of MV4 supported in the thin tube and the motions of RA4 on the central and remote pieces. One can use disjoint supports by making the central angular taper narrow, and making the thin tube narrower by a fixed factor. The exposed speed in the pulled map has $C^2$ cost at most $C a^{-6}\|\dot\tau\|_{C^2}$, hence polynomial by ND2. The central and exposed form derivatives paired against two (RA.4) unit vectors have polynomial bounds. Indeed their local energies are bounded in the central tube and at worst polynomial on the full protected collar by MV2–MV4. The remote variation costs at most $C\delta^{-2}|\dot\lambda|\le C\eta^{-1}$. Use the original reference decomposition including the initial zero-trace pair transported by the maps. This is a fixed Hilbert norm up to the sum-norm equivalence in (RA.4). Its tests have pulled traces on $\Sigma_{\rm ref}$ bounded in $H^{1/2}$ after zero extension onto the other face. To see this take only the regular $H^1$ part, since both transported columns have trace zero. Use the fixed layer trace bound for it, with zero trace on the buried side. The local change from the room boundary to the boundary of the envelope, taking the exposed part to itself and identifying the adjoining zero parts near the rim, is uniformly bi-Lipschitz in the two face charts. This preserves $H^{1/2}$ norms by their difference quotient definition. A fixed cutoff and the ordinary local trace estimates away from the rim complete the bound.

* For the exterior $E$ the pulled inverse remains uniformly bounded in the energy norm with first derivative of polynomial size by MV4 and differentiation of the pulled form. The pulled boundary value for fixed $\ell^{\rm ev}$ uses a fixed bounded $H^1$ extension in the reference truncation, cut off before the outer sphere. Solve by subtracting this lift. Compute the exterior conormal in dual pairing against any $H^{1/2}$ boundary test by a corresponding lift and the pulled form with the indicated normal sign. The result includes the surface density, so the procedure gives the derivative of the whole pairing with polynomial bound in $H^{1/2}\to H^{-1/2}$. In (ND.8) the tested restriction to the one face uses the zero extension of the preceding bullet. For the actual pressure itself the incident forcing is fixed at the sphere. Its pulled total has a polynomial derivative bound locally in $H^2$ through the faces. Indeed the differentiated pulled equation has divergence-form source from the differentiated coefficients applied to the bounded local $H^2$ field. Its $L^2$ norm is polynomial by the $C^2$ map bounds. Use the same absorption and local $H^2$ estimate as in MV4 with zero face values. Difference quotients give this derivative in the indicated stronger norm, since the coefficient maps are differentiable through first derivatives and the field is continuous in the local $H^2$ norm by the same estimate. The conormal formulas of MV4 then give polynomial $L^2$ bounds for the derivative of each pulled $g_j$, including the unit normal variation.

* On the exposed face the pulled metric, surface Jacobian and their derivatives have polynomial bounds. The collar used for (5) is uniform as in MV4 and we have $C^1$ parameter dependence through the fixed $C^3$ spatial orders. The geodesic distance $s$ to the rim is differentiable off the rim in that collar, with $|\dot s|\le C\eta^{-C}s$. For example the normal geodesics and the inverse collar coordinates are differentiable by the ordinary differential equation and the nonsingular chart in MV4. Comparing the lengths in the two metrics at neighboring parameters bounds the difference quotient by the displayed multiple of $s$, using the uniform metric speed. Therefore differentiating a cutoff power $\chi(s)s^\alpha$ has at most polynomial cost times $s^{\Re\alpha}$ near the rim, and polynomial cost away from it. This gives an $L^2$ derivative for each power by dominated convergence, since these are the integrable-square powers of (5). It follows that the pulled $C$ and its contribution to the energy, including the area in all pairings, have polynomial derivatives in the respective bounded operator norms on $L^2$. This also follows term by term from the rank-one formulas with the just-proved bounds on $g_j$. In particular no fixed-load formula has been applied to the moved pressure.

* The room inverse on the pulled energy space and its first derivative now obey uniform and polynomial bounds respectively, by (RA.5), MV4 and the differentiated form inverse. For the boundary source in (ND.8) use the preceding energy pairing estimates. Taking the room trace of the solution and its derivative gives the claimed $L^2$ bound for the differentiated operator. The spatial identity term in (ND.8) has zero derivative in these coordinates.

This proves (ND.9). By (ND.5), the first estimate applies to $t\dot h-h$ with cost $o(t\eta^{7/2})$. By the second estimate and (ND.6),
$$
                     \|t\dot{\mathcal A}_j h\|_2
                           \le C t^{3/2}\eta^{-C}=o(t\eta^{7/2})
$$
once $B_*$ is sufficiently large. These are the two terms in (ND.7).

## ND5. Energy, derivative and cost

In the reference $L^2$ inner product write the energy as the sum of $\langle H_t f_j,f_j\rangle$ with the positive operator $H_t$ including the surface density. Here the subscript denotes the current geometry. These operators are uniformly bounded above and below by positive multiples of the identity by MV4. Their derivatives have polynomial norm by ND4. Using (ND.7) therefore gives
$$
     |t\dot\Phi_*-2\Phi_*|
          \le C\|f\|_2\|t\dot f-f\|_2+C t\eta^{-C}\|f\|_2^2
                                                     =o(t^2\eta^7).
$$
The uniform positive comparison already proved yields (ND.1). For the required orders the speed sum in (ND.2) is at most $C\eta^{-C}$ by ND2. On the other hand $\dot\Phi_*/\Phi_*^{1/2+\epsilon}$ is bounded below by $c t^{-2\epsilon}\eta^{7/2-7\epsilon}$. Increasing $B_*$ once for these fixed bounds proves (ND.2).

Finally the ratio of the starting to ending objective is bounded below by $c\eta^{-B_*/5}$ and the derivative is strictly positive in $t$. This gives a strictly descending finite string in reverse orientation with every exact half level down to the last accessible one. For $0<\epsilon<1/2$ the remaining total length in each protected order from level $P_0$ along this path is at most $P_0^{1/2-\epsilon}/(1/2-\epsilon)$ by integrating (ND.2). One can always first use a smaller such $\epsilon$ to control lengths. The estimates are for the true nonlinear objectives along the whole path. The starting members and levels vary, so this does not give an infinite descent on a single fixed starting pair.
