# Exponential energy in every intermediate band for high frequency one-plane collisions with a convex member

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Consider distinct pairs with identical complete complex far fields at individual experiments \(k_j\to\infty,\ d_j\in S^2\). Put \(h=k_j^{-1}\). Use a fixed open ball \(L\) containing the frequency-independent housing of these comparisons with positive clearance, supplied in the appendix. Write \(V\) for the total of the member indicated below, extended by zero in its material. For a supporting point \(y\) of this member in unit direction \(N\), put \(r=N\cdot(x-y)\). The index \(j\) is understood. Suppose
\[
                    N\cdot\nu\ge b>0\quad\text{on the whole wall in }r>-\tau ,
                                                               \tag{E1}
\]
where \(\nu\) is material-outward and \(\tau,b\) are fixed. For **each** fixed \(-\tau<u<v<0\) there exists \(\delta>0\), possibly depending on this band and the sequence, such that eventually
\[
                \int_{L\cap\{u<r<v\}} |V|^2\,dx\ \ge\ \exp(\delta k_j).
                                                               \tag{E2}
\]
This holds in the following two settings.

1. \(V=U_A\) for any **fixed** original smooth \(A\), and the different opponents are arbitrary smooth convex original solids. Take directions \(d_j\to d\). Choose a fixed \(N\) sufficiently close to \(-d\) exposing a unique positively curved supporting point of \(A\), as in the appended superpolynomial theorem. Such choices exist arbitrarily close and (E1) holds for some \(\tau,b>0\). In particular on **any** fixed ball enclosing \(\bar A\) with positive clearance (not required to enclose opponents), the norm of \(U_A\) is eventually at least \(\exp(c k_j)\) for some \(c>0\), also for sequences without a prescribed direction limit.
2. \(V=U_{B_j}\) for the **varying** possibly nonconvex opponents to a fixed smooth everywhere positively curved convex reference \(A\). Use \(N=-d_j\), (E1) and the single upstream graph hypotheses through \(y=y_j\) of the first appendix, including (U1). Thus in the frame with vertical axis \(N\) one graph over a common disk has uniformly bounded equicontinuous gradients, exterior vertical rays above it and on a smaller central disk an \(L^2\) gradient translation bound \(C|s|^{1/2}\) for \(0<|s|\le h\).

These are necessary conditions. They leave the unrestricted problem open.

## Proof

### Local estimate

Suppose just that (E1) holds for the obstacle of \(V\) and that \(\int|V|^2\) is uniformly bounded on fixed compact outer annuli beyond the housing. This last bound is automatic for our matches: one member is convex, the elementary bound (2) of the appended support limit proof needs no inner radius for volume energy, and the totals agree outside by Rellich. We claim on every fixed larger ball \(L'\)
\[
 \int_{L'\cap\{r\ge v\}} (|V|^2+|h\nabla V|^2)
    + \int_{\text{wall}\cap\{r\ge v\}}|h\partial_\nu V|^2\,dS
       \ \le\ C\left(1+e^{-a/h}\int_{L\cap\{u<r<v\}} |V|^2\right)=:CE
                                                               \tag{E3}
\]
for some \(C,a>0\) and all sufficiently small \(h\). We may take the annuli and enlarged \(L'\) concentric with \(L\).

Use the zero-extension identities in the first appendix,
\[
 \frac{h^2}{2}\Delta|V|^2=|h\nabla V|^2-|V|^2,\qquad
 {\rm div}\left(\Re(h\nabla V\otimes h\nabla\bar V)-
           \frac{h^2}{4}\Delta|V|^2 I\right)=\tfrac12\nu|h\partial_\nu V|^2\,dS .
\]
In particular on smaller fixed strips or annuli the gradient energy is controlled by the volume mass on slightly larger ones, by testing the scalar identity with smooth cutoffs.

Let \(l=(v-u)/6\). Take \(\chi\) a product of a cutoff zero for \(r\le u+l\), one for \(r\ge u+2l\), and a radial cutoff one on \(L'\), zero outside a fixed larger ball. Both take values in \([0,1]\). On this larger ball use
\[
 s=r+\epsilon|x-y|^2,\quad n=\nabla s,\quad A_0=|n|^2,\quad s_0=u+4l,
\]
where \(\epsilon>0\) is fixed so small that \(0\le s-r<l\) there and \(n\cdot\nu\ge b/2\) on the wall there with \(r\ge u\). Write
\[
       p(s)=\exp[-(\lambda/h)(s_0-s)_+^4],\qquad
       g(s)=\int_{-\infty}^s p(t)\,dt,\qquad F'=g ,
\]
where \(0<h\le\lambda\le 1\) and \(\lambda\) will be fixed last. On the bounded range in question
\[
       p/g\le C_1(1+\lambda/h)
\]
by integrating over the preceding interval of length \((1+\lambda/h)^{-1}\), on which \(p(t)/p(s)\) is bounded below uniformly. Here \(C_1\) is independent of \(\lambda,h\). On this range \(g,p,h p',h^2p''\) are uniformly bounded. They are \(O(e^{-a/h})\) on the strip of derivatives of the first cutoff, since \(s\le s_0-l\) there (use half the exponent to integrate the far tail). The exponent \(a>0\) may be decreased.

Test the stress against \(\chi g(s)n\), integrating the Laplacian of \(|V|^2\) twice by parts onto the divergence of this vector field. Terms where derivatives hit \(\chi\) cost \(O(E)\). Indeed the outer transition is in a bounded-energy annulus and factors differentiated from \(g\) in the scalar term have the prefactor \(h^2\). The low transition has exponential smallness and the gradient there is estimated on a slightly larger strip within \(u<r<v\), using an outer annulus overlapping into the clearance of \(L\) for contributions near and outside its edge. We obtain
\[
 \tfrac12\int_{\text{wall}}\chi g(n\cdot\nu)|h\partial_\nu V|^2\,dS+
 \int\chi\left\{p|h n\cdot\nabla V|^2+2\epsilon g |h\nabla V|^2-
                       \tfrac{h^2}4\Delta^2 F(s)|V|^2\right\}\le CE .
\]
Expansion gives
\[
 \Delta^2 F(s)= p''A_0^2+2p'{\rm div}(A_0 n)+pR,\qquad
 R=\Delta A_0+2n\cdot\nabla\Delta s+(\Delta s)^2,
\]
since \(\Delta^2s=0\). Replace the first volume term by the square \(|h n\cdot\nabla(\sqrt p\,V)|^2\). The integral of the old term minus that of the square with weight \(\chi\) is
\[
 \frac{h^2}4\int\chi\big[(2p''-(p')^2/p)A_0^2+
                   2p'{\rm div}(A_0 n)\big]|V|^2
       +\frac{h^2}2\int p' A_0(n\cdot\nabla\chi)|V|^2 .
\]
This uses integration by parts on \(\nabla |V|^2\) with no wall cost. Hence the only remaining potential in the braces is
\[
 \frac{h^2}4 p\big[(\log p)'' A_0^2-R\big]|V|^2 .
\]
Its absolute coefficient is at most \(C_2(\lambda^2+h\lambda+h^2)g\), as \((\log p)''=-12(\lambda/h)(s_0-s)_+^2\). Finally testing the scalar identity by \(\chi g\) gives
\[
          \int\chi g|V|^2\le\int\chi g |h\nabla V|^2+O(E)
\]
because \(\Delta g(s)=p'A_0+p\Delta s\ge0\), with the same cutoff estimates. Fix \(\lambda\) small in terms of the test geometry and \(\epsilon\), then take \(h\) small. Absorb the potential using at most \(\epsilon\) of the gradient coefficient. The remaining terms have favorable signs, and \(g\ge v-s_0>0\) on \(r\ge v\). This proves (E3).

### Application to the one graph problem

If (E2) fails then along a subsequence \(h\log(2+\int_{L\cap\{u<r<v\}}|V|^2)\to0\). By (E3) we have the uniform upper bounds in the first appendix on every fixed ball in a smaller top slab. Shrink the central graph disk so the whole graph under consideration lies strictly within \(r>v\), using the gradient bound. Its graph conormal has the required uniform bound there. All the line tubes of (U3)–(U7) above this small graph, the gap chart and the fixed-height receiving planes localized to those tubes therefore have precisely the bounds used after the level argument in that appendix. The graph identification and gap contradiction there apply without any iteration or any mass hypothesis below the slab.

### Application to an arbitrary fixed reference and convex opponents

The same failure of (E2) gives uniform bounds on \(U_A\) in \(r>v\) on arbitrarily large fixed balls. In the second appendix the polynomial bound on the fixed reference can be localized to this region. We give the localization explicitly since no growth bound on the deep data follows from (E3).

Use the upper cap and fixed enclosure \(D\) of the second appendix at the chosen \(N\). Choose the cap smaller when necessary. The fixed-wall elliptic estimates give polynomial bounds in all fixed Sobolev norms of \(U_A\) on compact subsets of its closed exterior with \(r>v\), including up to the wall. The convex total \(U_D\) has the same bounds on its own closed exterior, which is contained in that of \(A\). Also \(U_A-U_D\) has polynomial bounds in the whole outer annulus enclosing \(D\) and the housing, by comparison to the convex opponent and fixed free elliptic estimates. This difference has no incoming semiclassical wavefront in a further ring by the smooth free outgoing cutoff representation from this annulus.

At the central point of the cap, every backward generalized ray in the exterior of \(D\) leaves in the half-space \(r\ge0\), including a tangency, since the supporting normal is \(N\). There are no further contacts by strict convexity. Up to a fixed sufficiently large outer ring the entire backward paths of a small receiving neighborhood therefore stay in \(r>v\) with positive margin and avoid any remote boundary. To see uniformity directly, start with points tending to the tip. A first backward hit, if any before the ring, must tend to the tip: a different limiting hit would give a segment from the tip to another point of the strictly convex body lying in the closed exterior. The reversed segment after reflection has limiting velocity with nonnegative \(N\)-component. Without a hit the same holds by the supporting tangent geometry and the exterior condition. Segment lengths before the ring are bounded. This proves the assertion by compactness, also for sequences tending to glancing. Shrink the patch of normals about \(N\) accordingly.

Consequently the receiving propagation proof included below applies locally to the difference with zero Dirichlet data on the agreement patch. In the lacunary time sum proof simply use the one fixed exterior, with no extra parameter, multiplying each summand by a fixed smooth spatial cutoff supported where the polynomial bounds hold, one on a neighborhood of the compact ray tubes and in the outer ring. This gives a distribution with the stated Sobolev bounds, homogeneous along the tubes, with commutator forcing supported off them. The fixed boundary propagation and time-frequency isolation use no estimates elsewhere. Thus the difference is rapidly decreasing in all fixed smooth norms on a smaller exterior neighborhood up to the wall. For the reflected-ray comparison from this neighborhood to the end, the outgoing directions \(e=d-2(d\cdot n_D)n_D\) have strictly positive \(N\)-component near the tip, and the entire free segments remain in the slab. The transfer of line measures is therefore unchanged.

The rest of the second appendix, from the patch of lines through the determinant argument to strict separation and the analytic gap contradiction, uses the fixed reference only on this patch (including the analytic lift, for which the local polynomial bounds suffice) and at the common end. All other volume estimates in those steps concern convex bodies. The same contradiction proves (E2).

For the last assertion about a possibly smaller enclosing ball of \(A\), if its norm were subexponential along a subsequence, choose a limiting direction and one such supporting cap. On an annulus in the ball with clearance from \(\bar A\) the scaled gradient has the same subexponential bound by the scalar identity. A cutoff of the scattered wave to zero inside that annulus represents the wave beyond it by the free outgoing kernel applied to an annular commutator. The costs on separated bounded sets grow only polynomially in \(k_j\), so the norm on the larger ball \(L\) is subexponential too. This contradicts (E2).

### First appendix. One graph and the two angular transforms



# High frequency identification against nonconvex competitors from one upstream graph

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a smooth convex reference \(A\) with positive principal curvatures everywhere. Suppose distinct smooth original \(B_j\ne A\) match its full complex column for \(k_j\to\infty\), \(d_j\in S^2\), and put \(h=k_j^{-1}\). In each experiment choose one supporting point \(y_j\) of \(B_j\) furthest upstream, with material normal \(N_j=-d_j\). Use orthonormal coordinates \(x=y_j+(z,r)\) with last axis \(N_j\). Suppose on a fixed disk about zero the wall has a graph \(r=b_j(z)\) through \(y_j\), with all vertical half-lines strictly above it in \(G_{B_j}\).

* If these graphs have a uniform \(C^1\) bound and common modulus of continuity of their gradients, and the true totals \(U_{B_j}\) have a uniform local \(L^2\) bound in a fixed ball containing the housing of the comparison with clearance, then every \(C^1\) limiting graph agrees near its center with the upstream face of the correspondingly positioned reference. This holds for joint subsequential limits of the frames and graphs.
* Under the same geometry suppose on a fixed smaller disk \(D_0\)
\[
      \|\nabla b_j(\cdot+s)-\nabla b_j\|_{L^2(D_0)}
                       \le C |s|^{1/2}\qquad(0<|s|\le h).
                                                               \tag{U1}
\]
Then the true norms in that ball must tend to infinity. If, moreover, for some fixed \(\tau,c>0\)
\[
             N_j\cdot\nu_{B_j}\ge c\qquad
                   \text{on the entire part of the wall with }r>-\tau ,
                                                               \tag{U2}
\]
those norms must grow faster than every power of \(k_j\). The normal \(\nu_{B_j}\) points out of the material.
* In particular for fixed cap radius and \(C^{1,1/2}\) bound, at all sufficiently high frequencies **no different weakly star-shaped competitor with even one such upper graph** gives the same measurement, in any direction. There is no curvature bound or convexity assumption, no uniform positivity of the star-shapedness, and no hypotheses on other parts of this competitor's wall beyond the star condition and original assumptions. For general topologies the superpolynomial conclusion applies, for example, to any competitors in a compact family of smooth embedded walls with connected material and exterior.

The original conjecture, allowing arbitrary walls at every positive frequency, remains open. Only the single full column at each actual parameter is compared. Below \(D_0\) is centered at zero and has positive radius. The housing can be the one frequency-independent ball of the appended proof.

## Proof

### Uniform estimates only above a level

Pass to a subsequence with convergent \(y_j\) and frames and locally \(C^1\) convergent graphs, using the appended housing, compactness and the gradient hypothesis. Work in the stated frames, so the direction is \(d=-N\) with \(N\) the upward unit vector, and the incident wave is \(p=e^{-ir/h}\) up to a unit phase. We write \(A_*\) for the fixed limiting placement of \(A\). On a sufficiently small fixed disk the graph gradients have norm less than \(1/20\). We can assume this throughout after shrinking. Write \(U=U_{B_j}\) and extend it by zero inside its material. Put \(q=h\partial_\nu U\), taken on the fluid side. In distributions
\[
    (h^2\Delta+1)U=h q\,dS,\qquad
    \operatorname{div}T=\tfrac12\nu |q|^2\,dS,\qquad
    T=\Re(h\nabla U\otimes h\nabla\bar U)-\tfrac{h^2}4\Delta|U|^2 I .
\]
These elementary identities use the zero trace, as in the appended support limit proof. In particular \(\tfrac{h^2}4\Delta |U|^2=(|h\nabla U|^2-|U|^2)/2\).

Under the uniform \(L^2\) hypothesis, integration of this last identity against cutoffs gives the same local bound for \(h\nabla U\). All estimates extend to any fixed larger ball since the actual totals there outside the housing agree by Rellich with those of the fixed reference, uniformly bounded with their scaled gradients by the elementary star multiplier in the appendix. Testing the stress against a cutoff times \(N\) on the one-sided region over the graph gives a local uniform \(L^2(dS)\) bound for \(q\) there. More explicitly use only \(U\) above \(b_j\), zero elsewhere in the disk cylinder. It satisfies the same identities there with just the upper graph source. The cutoffs can have fixed derivative bounds and include compact subdisks of the graph. This does not demand clearance from a different wall just underneath.

Under (U2) even a polynomial \(L^2\) bound suffices to give these uniform estimates in a smaller top slab. We give details since there is no regularity assumption on the lower obstacle. For fixed levels \(-\tau<u<v<0\) use
\[
                   f=(r-u)_+^5(1+\epsilon |z|^2).
\]
Inside a fixed large ball about the frame origin the Hessian is nonnegative for sufficiently small fixed \(\epsilon>0\) and dominates \(c_{u,v}I\) for \(r\ge v\). Indeed in the positive region, with \(t=r-u\), its horizontal block is \(2\epsilon t^5 I\), mixed block \(10\epsilon t^4 z\), and vertical entry \(20t^3(1+\epsilon |z|^2)\). The gradient has nonnegative normal component on the wall by (U2) for small \(\epsilon\). Cut the gradient vector field off in a fixed outer annulus beyond the housing. In the stress identity the annular terms cost \(O(1)\) by the fixed reference bound. Integrating the scalar part twice onto the cutoff divergence costs at most \(C h^2\int_{r>u}|U|^2+O(1)\) in the ball. The boundary pressure term has favorable sign. Thus
\[
      \int_{r>v}|h\nabla U|^2\le C_{u,v}
                              \left(1+h^2\int_{r>u}|U|^2\right)
\]
within a common ball containing the housing, with the fixed outer annulus absorbed into the constant. For any higher level \(v'<0\), testing the scalar identity with a cutoff equal to one above \(v'\) and supported above \(v\) gives the same bound for \(\int_{r>v'}|U|^2\). A finite iteration through nested levels, as many times as the polynomial requires, gives uniform bounds above \(-\tau/2\). Shrink the graph disk well inside this slab. The local estimate for \(q\) follows as before.

Henceforth use only the uniform bounds in the indicated upper region. In the star-shaped case \((x-o_j)\cdot\nu\ge0\) for a center in the closed material, and the appended radial multiplier gives the uniform bound with no dependence on any interior ball. For smooth compact families the graph and (U1) follow from uniform charts and curvature. To check (U2), a violating sequence with heights tending to the support level would give a limiting point of support with normal different from \(N\), impossible on a smooth one-sided wall. Local uniform charts about the top point also put the entire upper ray of the graph in the exterior on a sufficiently small common disk, since the graph and the support plane are close there.

### The two graph transforms

Use upper and lower directions \(\omega_\sigma=(\xi,\sigma\alpha)\) with \(\xi\) in a small open disk about zero, \(\alpha=(1-|\xi|^2)^{1/2}\), and \(\sigma=\pm1\). Label the line through \((z,r)\) by \((Z,\xi)\), where
\[
                        Z=z-r\,\xi/(\sigma\alpha)
\]
is its intersection coordinate at height zero. Take any smooth complex test \(a(Z,\xi)\) supported close to \((0,0)\). The corresponding rays near height zero meet the graph once and stay in its upper fluid thereafter when followed upwards. Indeed the projected graph map \(z\mapsto z-b_j(z)\xi/(\sigma\alpha)\) has derivative close to the identity and sends zero to zero. Up to height zero the intersection and segment stay inside the disk by the slope bound. Above zero there is no obstacle. Fix a large height \(H\) with the whole slab \(H\le r\le H+1\) strictly beyond the housing. Define
\[
 \begin{split}
  J_j&=(1+|\nabla b_j|^2)^{1/2},\qquad w_j=J_j q(z,b_j(z)),\\
  Q_\sigma(\xi)&=(2\pi h)^{-1}\int
       e^{-i(z\cdot\xi+\sigma\alpha b_j(z))/h}
       a(z-b_j(z)\xi/(\sigma\alpha),\xi) w_j(z)\,dz .
 \end{split}                                                     \tag{U3}
\]
Fix a smooth compact localization of \(w_j\) equal to one as multiplier on a neighborhood of all tested feet. All measures below can be taken on common subsequences by the local \(L^2\) bounds.

For each \(R\in[H,H+1]\) the following difference tends to zero in \(L^2(dR\,d\xi)\):
\[
 Q_\sigma(\xi)-(2\pi h)^{-1}\int e^{-i(z\cdot\xi+\sigma\alpha R)/h}
     a(z-R\xi/(\sigma\alpha),\xi)
             (h\partial_r U+i\sigma\alpha U)(z,R)\,dz .              \tag{U4}
\]
To see this apply Green's identity divided by \(h\) with test
\[
    W=e^{-i\omega_\sigma\cdot x/h}(a+h a_1),
              \qquad 2i\omega_\sigma\cdot\nabla a_1=\Delta a .
\]
Here \(x\) is in the moving coordinates, \(a=a(Z,\xi)\) along the lines, and \(a_1\) has zero value at \(r=0\). The transport preserves the tube support and all derivatives are uniformly bounded on this fixed height range. The residual is \(O(h^3)\). Use the region above the graph until \(r=0\) and the free slab above zero, up to \(R\), or cut integrals off beyond the tube. In detail at small nonpositive heights down to the minimum graph level in the chart the tube stays strictly inside the chart, and one may extend the small graph smoothly with a cutoff to zero near its edge, using just the portion in the tube. No other wall is touched there. The bottom term is \(-qW\) since the trace vanishes. The volume error with the normalization in (U4) is \(O(h)\) by Cauchy–Schwarz. The top amplitude corrections and their derivatives are \(O(h)\) in the indicated norm by Plancherel with smooth symbols and the volume bounds in the slab. Equivalently integrate their quadratic kernels in \(\xi\) to obtain bounds \(C_L h^{-2}(1+|z-z'|/h)^{-L}\) before the small factors. The bottom amplitude correction costs \(O(h)\) in \(L^2(d\xi)\) by the same kernel bound, since
\[
   \left|\nabla_\xi\big((z-z')\cdot\xi
                +\sigma\alpha(b_j(z)-b_j(z'))\big)\right|
                      \ge \tfrac12 |z-z'|
\]
and all higher derivatives are \(O(|z-z'|)\). Integration by parts takes place only in \(\xi\). This proves (U4), including at the uppermost graph points.

Let \(\lambda_\sigma\) be the end line measure with these velocities in this slab, in coordinates \((Z,\xi)\). We use the convention that the interior measure on each oriented line is ordinary length times its line measure. By (U4)
\[
          \lim\int |Q_\sigma|^2\,d\xi
                       =\int 4\alpha |a(Z,\xi)|^2\,d\lambda_\sigma . \tag{U5}
\]
Indeed average in \(R\) with a smooth nonnegative weight of integral one supported inside the slab. The right transform of (U4), modulo its unit height phase, is the unitary horizontal Fourier transform with a smooth symbol. By the free interior measure identities in the appendix its squared norm uses
\(|a|^2|\omega_r+\sigma\alpha|^2\) on unit momenta with horizontal component \(\xi\). This also follows by expanding the square, replacing the amplitude at \(z'\) by its value at \(z\) with Schur error \(O(h)\), and applying the interior measure to the resulting horizontal operator and vertical derivatives. Vertical momentum can be cut off above a large constant with vanishing limiting error by the local scaled Sobolev estimates at every order. The opposite sign drops out and \(d\text{length}=dR/\alpha\) gives (U5).

On this slab \(U\) agrees with the true reference field. Thus \(\lambda_-\) consists only of parallel rays of direction \(d\) with area on their transverse labels. On the upper cone \(\lambda_+\) consists exactly of the reflected rays of \(A_*\) with weight \((-d\cdot n)dS_{A_*}\) at each emitting point of material normal \(n\). These are the free-end conclusions of the appended convex limit proof. They apply in the converging frames by applying that proof in the original coordinates and changing the line labels by the convergent rigid motions. More explicitly, localized phase space tests pulled back by those motions converge in smooth norms with common compact supports. The limiting direction in the transformed frame is \(-N\). The possible forward contribution is outside the upper cone.

Write \(b=\lim b_j,\ J=(1+|\nabla b|^2)^{1/2},\ n=(-\nabla b,1)/J\). Take a semiclassical measure \(\mu(dz\,d\eta)\) of the localized \(w_j\) in horizontal position and momentum. Direct evaluation on the graph gives
\[
 \lim\int |Q_\sigma|^2\,d\xi
   =\int \frac{|a(z-b(z)\xi/(\sigma\alpha),\xi)|^2}
                       {1-\sigma\nabla b(z)\cdot\xi/\alpha}\,d\mu(z,\eta),
 \qquad        \eta=\xi+\sigma\alpha\nabla b(z).                    \tag{U6}
\]
Here use the unique inverse for each sign on the small disk, with test zero off its image. For verification, expand the square and use the same uniform kernel estimate as for (U4). The region \(|z-z'|>Lh\) has uniformly small operator norm as \(L\to\infty\). Within \(Lh\) replace the amplitude product by its limiting diagonal value and \(b_j(z)-b_j(z')\) in the phase by \(\nabla b(z)\cdot(z-z')\). At fixed \(L\) the errors in the normalized integrands after removal of the prefactor are uniformly \(o(1)\) by \(C^1\) convergence. Schur's test controls these errors. Changing variable to \(\eta\) gives the displayed positive Jacobian. The limiting kernel has the same rapid tail in \(|z-z'|/h\). Although its symbol need only be continuous in \(z\), it can be uniformly approximated with all the finitely needed momentum derivatives by smooth symbols, with a small operator norm error by the same tail bound. This proves (U6) from the definition of the measure. The existence and positivity statement for bounded \(L^2\) sequences is the same interior semiclassical measure theorem used in the appendix, here in two dimensions without an equation.

### Determining the support point and a whole neighborhood

The maps from \((z,\xi)\) to line coordinates and to \((z,\eta)\) are local homeomorphisms in the tested sets. This follows from the small gradient bound and from the two explicit changes of variable. Combine (U5) and (U6), using polarization and compact localization. In \((z,\eta)\) coordinates the line measure on each side is exactly
\[
                       \frac{d\mu}{4J|n\cdot\omega_\sigma|}.           \tag{U7}
\]
Shrink the domain so both sign charts about \((z,\eta)=(0,0)\) are available. Equal \(\eta\)'s mean equal restrictions of the two momenta to the tangent graph, so the corresponding velocities are reflections and the absolute normal factors coincide. Consequently on a neighborhood of the central line the outgoing measure is *precisely* the specular image of the incoming one. The input has \(\xi=0\) and \(\eta=-\nabla b\), with weight \(dz=(-d\cdot n)dS_b\). Thus for all \(z\) sufficiently close to zero the line through \(x=(z,b(z))\) with direction \(e=d+2a_0n,\ a_0=-d\cdot n>0\), is the measured reference line of that direction. Indeed this holds almost everywhere by the positive input weight and the description of \(\lambda_+\), then everywhere by continuity. Locally its outgoing weight is exactly \(a_0 dS_b\), with no extra part in an open neighborhood in line space by (U7).

Let \(x_A(n)\) denote the reference inverse Gauss map for \(A_*\). We have
\[
                      x=x_A(n)+t e .
\]
Here \(n\) is near \(N\). The continuous map \(z\mapsto n(z)\) is injective near zero since the same \(n\) would give the very same line and near-vertical lines meet the small-slope graph only once in the disk. By invariance of domain its image is open. On a smaller connected neighborhood of \(N\), \(t\) is a \(C^1\) function of \(n\) by solving the graph equation along this line, transverse by \(n\cdot e=a_0\). Differentiate the parametrization and dot with \(n\). Since \(n\cdot de=2\,da_0\) and \(n\cdot dx_A=0\), we get \(a_0\,dt+2t\,da_0=0\), so \(t=c_0/a_0^2\). In particular \(x(n)\) is smooth. Writing \(s=x\cdot n\), \(s_A=x_A\cdot n\), we have
\[
  s=s_A+c_0/a_0,\quad x=s n+\nabla_{S^2}s,\qquad
  R=dx=R_A+c_0(2I/a_0+2\,da_0\otimes da_0/a_0^3),\quad R_A=dx_A .
\]
These equalities use the spherical metric on tangent planes and do not require convexity of the graph.

The measured line labels are identical as functions of \(n\) and the direction alone determines \(n\). By (U7) and the area formula for the smooth injective map \(n\mapsto x\), \(|\det R|=\det R_A\) first almost everywhere and then everywhere. To localize this comparison one may restrict to directions in a small open neighborhood of \(-d\) whose unique reference lines stay in the common chart of (U7), and to the corresponding inverse image about the center. Each such line has just one graph foot in the chart. Thus \(R\) is nonsingular. At the central point the graph has a maximum, since \(b_j\le0\) and \(b_j(0)=0\). Its now smooth second fundamental form for the upward normal is semidefinite with the convex sign there, so \(R(N)\) is positive definite. Strict determinant monotonicity at \(N\) gives \(c_0=0\). This proves the first claim, in particular identifying the supporting point in space.

### The gap with a half-order gradient estimate

Under (U1), assume that the claimed divergence fails. Pass to the bounded subsequence, or, under (U2), to a polynomially bounded subsequence and use the upper estimates above. In either case the first claim applies using just those estimates. Return to fixed world coordinates. Near the identified point the fixed reference cap and moving lower cap now have the geometry of (2) of the appended gap proof, with the following minor chart detail. One may keep the moving graph coordinates throughout the real-variable estimates, writing \(r=a_j(z)\) for the cap of \(A\) in those frames. We have \(a_j\to b\) smoothly and \(b_j\to b\) in \(C^1\). All upper graphs over a smaller disk are strictly above the lower graphs: the strict support inequalities (1) of that proof hold for *arbitrary* different competitors, by the appended illuminated half-space theorem. The upper rays are in the unbounded joint exterior. The caps of \(A\) contain a common fixed spatial subpatch about the limiting tip, which becomes analytic by nonvanishing conormal and equality to the other field above the cap, as in that proof. Shrink so the caps used lie well within this fixed analytic patch. Rigid coordinate changes converging to a fixed one preserve the uniform analytic estimates there by the analytic implicit function theorem. The vertical cutoff in the gap proof can be chosen at common levels because the limiting upper graph has a strict maximum with positive curvature at the center.

All bounds through inequality (7) of the gap proof therefore hold with \(a_j,b_j\) on these smaller disks. The global convexity estimates used for the comparison field there are replaced by our upper volume and graph bounds. We replace estimate (3) on total curvature as follows. Keep the notation \(m,\theta,Z=m e^{i\theta/h}-1,\ w=\chi(b_j)\) of that proof, restricted to the lower graph. In particular \(f=\nabla_z\theta\) tends to zero uniformly. By (U1) and the chain rule with the uniform smooth phase and gradient bounds,
\[
    \|f(\cdot+s)-f\|_2\le C\sqrt h\quad(|s|\le h)
\]
on a neighborhood of the weight support. Mollify there at scale \(h\) with a smooth unit integral kernel supported on the unit disk before rescaling. Then \(\|f-f_h\|_2\le C\sqrt h\), \(\|h\operatorname{div} f_h\|_2\le C\sqrt h\) by subtracting the center value under the derivative convolution, and \(\|f_h\|_\infty=o(1)\).

Write \(I=\int w|h\nabla Z|^2,\ L=\int w|Z|^2\). In this pairing replace the first factor \(h\nabla Z\) by \(i m e^{i\theta/h} f_h\) with error at most \(C\sqrt{h I}\) by the derivative formula. Integrate the remaining \(h\nabla\bar Z\) by parts. Derivatives on \(f_h\) cost \(C\sqrt{h L}\) and on \(w,m\) cost \(O(h)\) by the uniform first derivative and bounded trace estimates. Differentiating the exponential costs at most
\[
 C\|f_h\|_\infty\int w |Z||f|
              \le o(1)\sqrt L\,(\sqrt I+h),
\]
since \(|f|\le C(|h\nabla Z|+h)\). Young's inequality with arbitrarily small fixed coefficients now gives \(I\le \delta L+C_\delta h\) for any fixed \(\delta>0\), for large \(j\). Absorb this in (7) of the appended gap proof to recover (8).

The two conjugate transported tests, (9)–(10) there, now give a point of strictly positive gap at most \(C_0 h\) in the common analytic chart. The last scaled analytic Cauchy estimate uses only this chart of the fixed reference with the already verified bounds. As proved there it gives nonvanishing throughout that vertical segment including the lower endpoint, contradicting the true zero trace. This completes the proof.



### Second appendix. Fixed arbitrary reference, with shared supporting proofs for both appendices

# High-frequency matches with varying convex rivals require superpolynomial growth on the fixed reference

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be **any fixed original smooth solid**, possibly nonconvex, with arbitrary topology. Fix a ball \(H\) containing \(\bar A\) with positive clearance. If \(k_j\to\infty,\ d_j\in S^2\) and at each individual experiment a different smooth **convex** original solid \(B_j\) gives the same complete complex column, then for every real \(M\)
\[
                  k_j^{-M}\|U_A(k_j,d_j)\|_{L^2(H\setminus\bar A)}
                                \ \longrightarrow\ \infty .          \tag{1}
\]
There are no uniform geometry or location bounds on the competitors. In particular, if the fixed reference is weakly star-shaped about a point (the material-outward normal satisfies \((x-o)\cdot\nu_A\ge0\) everywhere), then all sufficiently large prescribed frequencies, in all directions, identify it against **all** smooth convex original competitors. The same holds for any reference with a polynomial bound on these norms uniform in direction. The result concerns actual one-column equalities. It leaves possible trapping growth, nonconvex competitors and bounded frequencies untreated.

## Proof

We use the included proofs below of the Hausdorff limit argument and the shrinking-gap argument. We detail the necessary changes, especially why a patch of outgoing line data now suffices in place of the entire illuminated hemisphere. Surface area is measured without orientation. Throughout, the support function of a body means that of its closed convex hull.

Assume (1) fails. Pass to a sequence with a common polynomial bound, directions \(d_j\to d\) and convex bodies converging in Hausdorff distance to a compact convex \(K\), using the housing result in the appendix which requires only a fixed smooth reference. Write \(h=1/k_j\). The bound for \(A\) extends to polynomial bounds in every fixed local Sobolev norm on its closed exterior. Use fixed smooth boundary elliptic estimates, first on smaller pieces within \(H\) with a free annulus still present, and then a cutoff to the free outgoing kernel applied to the scattered wave on that annulus. The estimate outside on separated compact sets follows by differentiating that kernel. For the variable convex solids the elementary bounds (2) of the Hausdorff proof hold on every fixed ball. The multiplier proof there works unchanged on a fixed weakly star-shaped reference since the only geometry needed for that estimate is the sign of the pressure term at the wall and a common radius enclosing the body. This proves the last assertion once the contradiction is obtained.

### A fixed patch and the actual line measures

Select a unit normal \(N\) as close to \(-d\) as needed, exposing a unique point of \(\bar A\) with strictly positive principal curvatures. Indeed the support function is differentiable at almost every direction and thus has a unique supporting point there. By Sard's theorem we can simultaneously require a regular value of the smooth Gauss map of \(\partial A\). Semidefiniteness at support and nonsingularity give positive curvature. The point and positivity persist smoothly on a neighborhood of normals by the inverse function theorem, compactness and the strict support gap away from the point. Use a relatively compact connected neighborhood \(O\) of \(N\) in this patch, bounded away from \(d\cdot n=0\).

There is a fixed smooth everywhere positively curved convex enclosure \(D\) of \(A\) with exactly this wall on a neighborhood of \(\bar O\), shrinking \(O\) if necessary. Smooth the support function by a narrow smooth rotational convolution, and add a positive constant larger than the uniform error. The resulting support majorant has positive definite spherical Hessian plus its value times the metric, by convexity of the averaged homogeneous extension. Interpolate by a fixed smooth cutoff back to the actual support on the chosen patch, with transition compactly inside the good neighborhood. The error there is small in \(C^2\) since the actual support is smooth on a larger patch. Thus the interpolated function majorizes the original support and retains positivity of the curvature-radius matrix everywhere. Its inverse Gauss map \(n\mapsto h_D(n)n+\nabla_{S^2}h_D(n)\) gives the claimed enclosure.

The difference of the totals for \(A\) and \(D\) is \(O(h^\infty)\) in every fixed \(C^m\) on a small exterior neighborhood of this patch, including the wall. Here we use the included propagation argument for a remote boundary source **only for the one fixed convex enclosure**. The difference is outgoing homogeneous outside \(D\), polynomially bounded there, with zero trace on the agreement patch. For a point of the smaller compact patch and every normal outside the agreement patch its support inequality for \(D\) is strict with a uniform margin by uniqueness of the normal. Thus straight outgoing rays from remote boundary data, including tangents, cannot reach this neighborhood: each stays in the outer supporting half-space of its departure. On the strictly positively curved convex enclosure there is no second reflection or gliding segment, and every remaining backwards generalized ray reaches the incoming ring, uniformly after shrinking. This checks the hypotheses of the included propagation assertion.

We use the oriented line labels \((b,\omega)\), \(b\perp\omega\), of the Hausdorff proof. Define
\[
          a=-d\cdot n,\quad e=d+2a n,\quad
          x_D(n)=h_D(n)n+\nabla_{S^2} h_D(n),\qquad n\in O.
\]
The outgoing measure of the \(B_j\) at infinity, after taking joint subsequences, agrees with that of the fixed enclosure on a neighborhood in line space of the family
\[
                      \big(\pi_{e}x_D(n),e\big),\qquad n\in O .        \tag{2}
\]
In fact, at a short positive distance along each displayed ray the difference of \(A,D\) is rapidly decreasing on the local receiving set just proved. Propagate this absence of semiclassical wavefront along the *free* outward segment to a large common ring, using the interior free propagation theorem for polynomially bounded solutions. This step takes place in the exterior of \(D\), regardless of whether the line crosses a \(B_j\) on the way. At the ring \(A\) and \(B_j\) agree exactly by Rellich. The estimates hold on open phase space neighborhoods and give equality of the end measures on the associated open line charts by localizing at the ring. One can use the free propagation assertion from the appended proof or the ordinary real-principal-type propagation for \(-h^2\Delta-1\), whose rays are straight. No interior polynomial bound uniform of order zero on \(A\) is used for this transfer. The end measures being compared are those of \(B_j\) and \(D\), both locally bounded there by (2) of the Hausdorff proof.

On (2) the measure for \(D\) is the pushforward of \(a\,dS_D\) by its specular rays as proved in the appendix. It is nonzero and has nonatomic angular marginal on the patch; no direction here is \(d\). It follows that \(K\) has interior. Indeed the zero-projection case gives no nonforward rays by the mass identity in the appendix. In the planar plate case, (11) of that proof already accounts for *all* the outgoing mass on hit lines: on the relative interior of the front side it gives direction \(d-2(d\cdot n_{\rm plate})n_{\rm plate}\) with flux density \(|d\cdot n_{\rm plate}|\,dS\), by canceling the equal nonzero normal weights. Exhaust the relative interior by compact patches and use (4) there. Hence there is only one nonforward direction in that case.

### The offset on a short arc of normals is zero

For full-dimensional \(K\), the limit stress proof gives a regular supporting normal \(n\) with outgoing direction \(d+2a n\) at almost every nonforward exit. As in the last step of that proof, equality on (2) implies for almost every \(n\in O\)
\[
    x_K(n)-x_D(n)=t(n)e,\qquad h_K(n)-h_D(n)=t(n)a,\qquad
           \nabla_{S^2}(a(h_K-h_D))=0 .
\]
Thus \(h_K=h_D+c/a\) on \(O\) for a constant \(c\). We cannot use vanishing at grazing on this patch. Instead we will compare the two area elements.

The support of \(K\) is now smooth on \(O\), so its supporting point is unique and varies smoothly there. Its curvature-radius matrix \(R_K=\nabla^2_{S^2}h_K+h_K I\) is semidefinite and \(dx_K=R_K\) on tangent spaces. There is an open subpatch of positive definiteness: otherwise an open patch of maximal rank would have rank at most one, giving by constant rank entire nontrivial local fibers of \(x_K\), hence nonunique normals at all those points. This contradicts the regular exit for almost every normal in that patch, which follows from the positive density of the reference ray measure and injectivity of \(n\mapsto e\). At a rank-two point there is a smooth positively curved boundary patch of \(K\) with these normals. Indeed the projected support parametrization is locally a graph and each point is an upper endpoint of its normal-chart vertical line by the supporting inequality. In the following use a relatively compact subpatch of that graph.

We record why the limiting outgoing measure on this patch is exactly \(a\,dS_K\), even when the rest of \(K\) is singular. Retain the notation \(S,m,\lambda,w_\epsilon,w\) of (5)–(8) of the Hausdorff proof. The equality of the bounds following (8) gives \(dm=2a^2dS_K\) here. It also forces
\[
                            S:Dn=0
\]
on this subpatch, with \(n\) extended by the signed distance. In detail, in deriving (8) one can keep the nonnegative term from the Hessian on any smaller subpatch weighted by \(0\le\gamma\le1\) smooth compactly supported there, since \(\beta\ge1\). For each sufficiently small fixed \(\epsilon\) the projection in \(w_\epsilon\) is smooth near that compact set on the shifted exterior side. Removing mollification there gives \(\int\gamma S:Dw_\epsilon\). On the surface \(S n=0\) by (7) since \(a>0\). Restricted to tangent pairs \(Dw_\epsilon\to a Dn\) uniformly: write \(w_\epsilon=\operatorname{dist}(x-\epsilon d,K)n(x-\epsilon d)/\epsilon\), use distance \(\epsilon a+O(\epsilon^2)\), and note the projected normal tensor divided by \(\epsilon\) has tangent restriction \(O(\epsilon)\). Thus a nonnegative \(\int\gamma a S:Dn\) can still be subtracted in the upper bound in (8), independent of the smooth approximants to \(\beta\). Equality forces it to be zero. The normal test \(V=\varphi n\) in (6) now gives precisely \(\int \varphi a\,d\lambda=\int\varphi a^2dS_K\) on this patch, since all exits have the specular direction there. In particular boundary stress concentration cannot supply missing reflected mass.

The two inverse Gauss maps on the subpatch give the same outgoing line for every normal there by continuity. Conversely no other regular lit point can give that direction since the direction determines its normal and the support point is unique. The line-measure equality and positive weight \(a\) therefore imply equality of the area elements in normal coordinates,
\[
                         \det R_K=\det R_D .
\]
But \(\nabla^2 a=-aI\) on the unit sphere, hence
\[
             R_K-R_D=c\left(\frac{2I}{a}+
                           \frac{2\,da\otimes da}{a^3}\right).
\]
Both matrices are positive definite here. Strict determinant monotonicity forces \(c=0\), proving agreement on the full open patch \(O\).

### From this exposed patch to a genuine thin gap

Use \(N\) as vertical axis at the initially chosen point. The upper graphs of \(B_j\) converge in \(C^1\) locally to this support graph of \(D\), identical to that of \(A\), by (2) of the gap proof. All normals in the argument may be taken close to the central one. We claim that on a smaller compact patch of normals, \(h_{B_j}<h_A\) for large \(j\). Otherwise select offending normals and their points of support. Those points converge along a subsequence to the corresponding point of the common patch, by compactness and uniqueness at the limiting normal. Each lies on or outside the corresponding supporting plane of \(D\). At a point outside \(\bar D\) in this local neighborhood the fixed-body half-space bound gives \(|U_D|\ge c'\operatorname{dist}(x,\bar D)\). The difference from \(U_A\) vanishes on the patch and is \(O(h^\infty)\) in \(C^1\) on this exterior neighborhood, so the same strict nonvanishing holds for \(U_A\) off the wall there. Yet the ray in the supporting normal direction is in the unbounded joint exterior of \(A,B_j\), requiring zero at its foot by the physical trace. A common support contact would force equality by the exposed-contact proof. This proves strict separation.

Consequently the rest of the included shrinking-gap proof applies with the following details. Above the local top graph the entire upward ray misses \(A\) because \(D\) encloses it, and misses \(B_j\) by convexity. Thus the physical trace and conormal agreement used in the gap are valid. Formula (4) there for the fixed \(A\) follows from the one for \(D\) and the remote-source estimate in all fixed smooth norms. The cap becomes analytic by the same argument using \(U_{B_j}\). The analytic lift bound uses only the fixed polynomial bound on \(A\), since it is multiplied by \(\exp(C/h)\) on the fixed lifted chart. The moving-body \(L^2\) estimates follow from the common inner ball.

The central incidence may be close to normal rather than exactly normal. Choose \(N\) at the outset close enough to \(-d\) for the coercivity in (6)–(7) of the gap proof, which only uses the smallness of the tangential incident component and of the inclination to the chart vertical. For (5) there, the reflected area Jacobian grows strictly at **every** transverse illuminated point with positive curvature. In detail, projecting the differential \(de(v)=2a Dn(v)-2(d\cdot Dn(v))n\) back to the tangent plane along \(e\) gives
\[
                 2\left(a I+d_T\otimes d_T/a\right) Dn(v).
\]
Here \(d_T\) is the tangential part of the incident direction and one uses the actual \(d_j\) and its incidence factor. The trace is positive by positive definiteness, giving the required strict derivative of the volume expansion independently of a curvature ratio. The amplitude, the tests, the averaged gap bound and the scaled analytic Cauchy estimate therefore yield exactly the contradiction at the bottom trace in that proof. This establishes (1).

### Included propagation and one-plane comparison proofs

The propagation assertion is used for a fixed smooth strictly positively curved enclosure. Of the remaining proofs we need the true fixed-body half-space estimate, exposed contact, uniform housing, stress and ray arguments for varying convex bodies, and the local gap contradiction.


# Uniform receiving estimates for smoothly moving strictly convex Dirichlet obstacles

### Propagation statement

Consider a sequence of smooth uniformly positively curved convex obstacles \(K_j\to K\) in \(C^\infty\), in a common ball with an exterior collar, and \(h_j=1/k_j\downarrow0\). Pull boundary and exterior charts back by diffeomorphisms equal to identity outside a fixed ball and converging smoothly to identity. Let \(w_j\) be outgoing homogeneous Helmholtz solutions with prescribed Dirichlet data, polynomially bounded in all fixed local Sobolev norms including at the wall. Suppose the data are supported on a remote fixed closed boundary patch in these charts. In an open receiving set, assume all backwards generalized rays of the *limiting* exterior, including strictly diffractive tangencies, reach an incoming Euclidean end without meeting that patch, with a fixed separation on smaller receiving sets. Then \(w_j=O(h_j^\infty)\) there in all fixed spatial \(C^m\) norms up to a homogeneous smooth wall.

The same propagation applies microlocally to the genuine plane solution after subtracting its incident wave and its isolated transverse reflected WKB branch in an illuminated receiving tube where these are the only incident or reflected incoming rays. The reflected branch has the ordinary smooth transport expansion with \(C^1\) amplitude error \(O(h_j)\) uniformly down to the wall on any fixed receiving tube with a transverse angle margin and nonsingular ray Jacobian. The claim is local in the receiving tube. Here directions \(d_j\to d\) may vary. The estimates concern the sequences in the hypotheses, and prove the uniformity needed in the two moving-wall collision arguments.

### Propagation proof

We reduce to a propagation theorem for **one fixed differential operator**. This avoids any assertion about continuous dependence of constants in a family of glancing parametrices. If a claimed superalgebraic remainder estimate failed, retain a violating subsequence with a fixed target power. Then take a further subsequence such that the differences of the first \(j\) seminorms of the chart diffeomorphisms from identity and \(|d_j-d|\) are \(\le2^{-j^2}\), and \(h_j\le2^{-j^2}\), with the frequencies increasing at least geometrically. Define \(s_j=2^{-j}\), \(\delta_j=2^{-j-4}\). On a fixed interval in a new parameter \(s\), interpolate to a smooth family of charts equal to the \(j\)-th ones for \(|s-s_j|<\delta_j\), and equal to the limiting charts outside the disjoint intervals \(|s-s_j|<2\delta_j\). Use a smooth cutoff times the chart displacement in fixed Euclidean coordinates. Its \(p\)-th parameter derivatives cost \(C_p\delta_j^{-p}2^{-j^2}\) in each fixed spatial norm. The resulting diffeomorphisms are smooth and flat relative to identity at \(s=0\), and yield positively curved bodies for all \(s\) after dropping finitely many indices. Extend constantly near the ends of the interval. The directions can be interpolated in one local spherical chart with the same plateaus.

In fixed physical exterior coordinates let \(\Delta_{g_s}\) be the Euclidean Laplacian pulled back by these charts. For **every** \(s\) and each fixed \(h_j\), solve the exterior Dirichlet problem on this geometry with the \(j\)-th prescribed boundary data pulled back and kept fixed in \(s\). The data remain supported on the fixed remote patch for the whole family. In the case of the plane experiment use incident direction \(d(s)\). The solutions, denoted \(u_j(s,x)\) in the fixed charts, satisfy a common polynomial bound on each compact set in \(L^2_s H^m_x\) for every fixed \(m\); this step uses only star-shaped **energy** estimates. All the \(K_s\) contain a common interior ball, with a uniform positive star constant about its center and a common diameter bound. The explicit exterior Dirichlet multiplier estimates for star-shaped obstacles give a polynomial bound for each forced outgoing Dirichlet solution for smooth boundary data, uniformly here. Equivalently lift the data through a fixed-width collar with polynomial Sobolev norms, then apply the star-shaped compact-source resolvent estimate to the equation with homogeneous boundary. Elliptic boundary estimates in the smooth fixed charts cost only fixed powers for each extra derivative. A cutoff of the plane in a free ring gives the same bounds for the physical solution. No high-frequency resolvent estimate for any nonconvex original obstacle is used for \(s\) away from the plateaus. Only its given, polynomially bounded remote boundary data at the discrete indices are used. Solutions depend smoothly on \(s\) at each fixed frequency by ordinary exterior elliptic perturbation, although the estimates below need only the stated \(L^2_s\) bounds. On the \(j\)-th plateau \(u_j\) agrees identically with the desired \(j\)-th solution in the same charts. [Chandler-Wilde and Monk, explicit star-shaped estimates](https://doi.org/10.1137/060662575)

Lift to time by \(e^{-it/h_j}\). The fixed operator on \((t,s,x)\) is
\[
                 P=\partial_t^2-\Delta_{g_s,x},\qquad
                 p=-\tau^2+|\xi|^2_{g_s}.
\]
There are no differentiations in \(s\). This is a real-principal-type boundary problem microlocally where \(|\tau|>0\) and the new dual variable \(\sigma\) stays close to zero relative to \(|\tau|\). The derivative \(\partial_\tau p\ne0\), and the boundary is noncharacteristic in its spatial normal. In boundary-normal charts it has the usual second-order scalar normal part and a tangential real symbol with nonzero time derivative. Its second normal-contact test \(H_p^2 x_{\mathrm n}\) at a grazing ray has the same strictly diffractive sign as for the ordinary positively curved exterior. These are the local hypotheses for the fixed-operator interior, transverse, and strictly diffractive Dirichlet propagation theorems. No assertion is made at the unrelated directions with only \(\sigma\) nonzero. On \(s=0,\sigma=0\), Hamilton flow preserves both equalities: \(H_p s=\partial_\sigma p=0\), \(H_p\sigma=-\partial_s p=0\) by flatness there. The generalized boundary continuation preserves them as well, since the fixed boundary normal reflection changes only the physical normal covector. Thus the backward rays through this slice are exactly the stipulated fixed exterior rays. The argument uses only conic neighborhoods of these rays. [Melrose, ICM lecture on singularities of boundary problems, diffractive Dirichlet theorem](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1978.2/ICM1978.2.ocr.pdf#page=285) [Melrose and Sjöstrand, *Singularities of boundary value problems I*](https://doi.org/10.1002/cpa.3160310504)

For clarity the fixed homogeneous theorem can be used directly, without a parameter-dependent semiclassical counterpart. Sum \(e^{-ik_jt}u_j(s,x)\) over the lacunary sequence, as a distribution on bounded time intervals; the polynomial \(L^2_sH^m_x\) bounds permit this by integrating time tests by parts. If the boundary propagation theorem is formulated for locally finite-energy solutions, first multiply the \(j\)-th mode by \(k_j^{-M_0}\) with one sufficiently large fixed \(M_0\). The requisite finite number of \(s\)-derivatives are polynomially bounded by differentiating the pulled-back equation: each derivative solves the same fixed-\(s\) outgoing Dirichlet problem with compactly supported commutator forcing from derivatives of the chart coefficients, plus derivatives of the free incident lift if present. The same star-shaped estimate and the spatial estimates give induction at every fixed finite order. The fixed weight is recovered at the end at a polynomial cost. In the homogeneous patches \(P\) of this sum is zero and the Dirichlet data vanish. In an incoming Euclidean cone well outside the fixed housing the outgoing representation of each solution by a smooth cutoff commutator has empty incoming wavefront: its phase is \(|x-y|\) with sources inside a smaller ball, with polynomial source norm and hence arbitrary-order nonstationary decay after an incoming microlocal cutoff. This holds in \(L^2_s\) by uniformity of the free kernel; adding a cutoff in \(\sigma\) needs no parameter derivatives of the input. Summing after time localization retains microlocal smoothness there at negative time frequency and \(\sigma/|\tau|\) near zero. One way to see the summation is to Fourier transform the smooth time window. Terms with \(k_i\) outside a fixed factor of the frequency decay to arbitrary order by the time-window transform, and comparably large terms have the arbitrary-order incoming bound. Polynomial data suffice. The same argument applies to microlocal forcing or trace errors of arbitrary inverse power in an inhomogeneous parametrix calculation.

Classical propagation along the fixed backward rays now gives microlocal smoothness of the sum at the receiving compact set over \(s=0,\sigma/|\tau|=0\). Ellipticity treats spatial covectors off the characteristic energy surface, including large physical tangential frequency; use the homogeneous Dirichlet elliptic estimate there. At a boundary point one obtains tangential microlocal regularity and regularity of the conormal data; the differential equation supplies higher normal derivatives. These fixed microlocal conclusions imply the same \(O(h_j^\infty)\) bounds for the individual time modes after localizing near \(s=0\) and \(\sigma/|\tau|=0\). More explicitly form a smooth compact time average at time frequency \(-k_j\) with nonzero integral. For \(i\ne j\) its Fourier weight is \(O_M((1+|k_i-k_j|)^{-M})\), so the sum of their polynomial spatial norms is \(O(k_j^{-L})\) for every \(L\), using lacunarity and choosing \(M\) large. The surviving \(j\)-term is localized to the fixed conic receiving set by spatial/parameter cutoffs at frequency \(k_j\); frequency localization of the smooth time window costs only tails of arbitrary inverse power. A finite cover of the compact physical characteristic cosphere, plus the elliptic pieces, gives the receiving estimate in \(L^2_sH^m_x\) after applying \(\chi(h_jD_s)\) for a small fixed cutoff equal to one at zero, and spatial and base \(s\) cutoffs. Ordinary derivatives cost only fixed powers. This follows also by writing the cutoffs as homogeneous tangential symbols of \((\xi',\sigma)/|\tau|\) in those same conic neighborhoods and then taking the time average.

It remains to recover precisely the sampled geometry, which cannot be inferred just by evaluating an \(L^2_s\) estimate at a point. Average instead with \(\eta_j(s)=\delta_j^{-1}\eta((s-s_j)/\delta_j)\), where \(\eta\in C^\infty_c(-1,1)\) has integral one. On its support the geometry, data and solution are exactly the \(j\)-th ones. For any fixed parameter Sobolev order,
\[
             \|(1-\chi(h_jD_s))^*\eta_j\|_{H^m_s}=O_L(h_j^L)
                        \quad\text{for every }L.
\]
This follows by rapid decay of \(\widehat\eta(\delta_j\xi_s)\) on \(|\xi_s|\gtrsim1/h_j\), using \(\delta_j^{-1}=h_j^{-o(1)}\). Fixed cutoffs in \(s\) equal to one near zero have the same property on these averages. The high-\(\sigma\) discarded part is therefore negligible paired with the polynomial \(L^2_sH^m_x\) bound. For the low-\(\sigma\) part the preceding microlocal estimate absorbs \(\|\eta_j\|_2=O(\delta_j^{-1/2})\). This proves the desired \(O(h_j^\infty)\) in ordinary local spatial Sobolev norms for this exact sampled \(w_j\), hence in \(C^m\) by Sobolev embedding. It contradicts the retained violating subsequence.

For an isolated incident and reflected ray apply the same fixed-operator argument to the solution after subtracting the local incoming and reflected geometric-optics branches in their ray tubes. At a transverse reflection the eikonals and transport amplitudes depend smoothly on \(s\) by ordinary differential equations with smooth initial data, and the nonzero normal velocity and the positive Jacobian give uniform denominators on a smaller compact tube. Extend the transport expansion to arbitrary order by smooth asymptotic summation, differentiating only in \(x\) for the equation. Near the reflection its Dirichlet remainder vanishes to arbitrary order, with leading reflected wall value \(-1\); the incoming plane is known exactly. The residual equation is \(O(h^\infty)\) microlocally on the tracked tubes, and possible cutoff errors outside the tubes avoid the tracked rays or are removed by the same microlocal cutoffs. At all other receiving covectors there is no incoming ray carrying the plane data, and the fixed diffractive propagation just established yields \(O(h^\infty)\). Smooth \(s\)-interpolation keeps the WKB branches constant on the sampled plateaus in the fixed charts, so the averaging step also recovers the actual residual. Expanding two further orders than needed absorbs one physical derivative and the derivative of a removed phase, giving an \(O(h)\) bound in \(C^1\) for the demodulated amplitude error. This uniform deduction invokes a fixed principal-type propagation theorem only at the indicated nonzero-time covectors.



# Exact high-frequency one-plane identification of a fixed positively curved body among all smooth convex solids

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be **any fixed smooth convex original solid with everywhere positive principal curvatures**. There exists \(k_0(A)<\infty\) such that for every preassigned \(k\ge k_0(A)\) and every unit direction \(d\), equality of the single full complex columns of \(A\) and a convex original solid \(B\) implies \(A=B\). In particular the competitor may change with both parameters, has no prescribed chart sizes, curvature bound, derivative bounds, inradius or housing, and need not have positive principal curvatures everywhere. The reference need not be real analytic.

This is restricted to high frequencies for the fixed reference and convex competitors. The general three-dimensional CB problem remains open. The argument uses one illuminated patch and an integral estimate on the varying wall. There is no smooth convergence assumption on that wall.

## Proof

### Geometry near normal incidence

Assume contrary sequences \(k_j\to\infty,\ d_j\to d\) with different matching convex \(B_j\). Write \(h=1/k_j\) and \(p=\exp(i d_j\cdot x/h)\). By the appended illuminated support limit theorem, after passage to a subsequence the closed materials \(\bar B_j\) converge in Hausdorff distance to a convex compact \(K\) with interior and
\[
                           h_K(n)=h_A(n),\quad n\cdot d\le0 .
\]
Here subscripts on support functions designate bodies. Also, by the fixed-reference physical half-space result appended below, on any fixed cap of normals with \(n\cdot d<0\) bounded away from zero we have
\[
                              h_{B_j}(n)<h_A(n)                         \tag{1}
\]
for large \(j\). Only its fixed-body estimate and strict support consequence will be used. The exposed-contact proof for the equality case is included.

Use the vertical axis \(N=-d\). Write \(x=(z,r)\) with \(z\in\mathbb R^2,\ r=N\cdot x\) and choose transverse origin at the top of \(A\). On a fixed disk about zero the top walls are
\[
                   r=a(z)\quad(A),\qquad r=b(z)=b_j(z)\quad(B_j),
                \qquad b\to a\ \text{in }C^1,\qquad l=a-b>0 .          \tag{2}
\]
Indeed \(K\) has exactly the same supporting points for normals near \(N\) by differentiating the identical smooth support functions on that open set. Their projection covers a disk by positive curvature, and these are its upper graph. Convex convergence gives convergence of the top graphs locally uniformly in this disk: over compact subdisks the slopes are bounded by the common vertical size divided by clearance from the edge of the projected convex sets, and limits follow from Hausdorff convergence. Concavity and difference quotients give locally uniform convergence of gradients to that of the smooth limit. The graph patches are smooth since the vertical lines cross the interior. Apply (1) with the true normal at \((z,a(z))\) to get strict separation. Throughout, smaller fixed disks may be used. In particular
\[
                         \int |D_z^2 b|\,dz\le C                       \tag{3}
\]
on compact subdisks by concavity, the trace bound for a semidefinite matrix and integration of \(-\Delta b\) with a cutoff. No higher order estimate on \(b\) will be needed.

The vertical ray above each point of the top of \(A\) is in the unbounded common fluid. Thus \(U_{B_j}\) gives both the zero trace and the exact physical conormal of \(A\) there, by Rellich and continuation. Use the lit conormal expansion on this fixed cap, as in the physical half-space proof:
\[
     h p^{-1}\partial_{n_A}U_A
                 =2i d_j\cdot n_A + O(h)                              \tag{4}
\]
in \(C^1\) in surface coordinates, with the normal pointing out of the material. In particular this fixed cap of \(A\) is analytic. Indeed for just one large \(j\) each point has a neighborhood in \(G_{B_j}\) by (2); a real linear combination of the real and imaginary parts of its analytic total has nonzero normal derivative there. The implicit function theorem identifies the smooth wall locally with that analytic zero surface. We use compact subcaps of this same analytic patch from now on.

The estimates (2) of the appended support limit proof bound the \(L^2\) norms of \(U_{B_j},h\nabla U_{B_j}\) in a fixed housing. They also bound the \(L^2\) norms of \(h\partial_{\nu_B}U_{B_j}\) on the walls by the common interior ball after passing to the limit. Here \(\nu_B\) denotes the upper material normal. These bounds are for the individual physical solutions.

### A reflected wave in a two-sided fixed collar

Put \(\phi(x)=d_j\cdot x\). Construct its reflected eikonal \(\psi\) on a small fixed neighborhood of the cap by
\[
 \alpha=-d_j\cdot n_A(y)>0,\qquad e(y)=d_j+2\alpha n_A(y),\qquad
           x=y+t e(y),\qquad \psi(x)=\phi(y)+t .
\]
The map in \((y,t)\) is locally invertible with uniform bounds near the top, since \(e\cdot n_A=\alpha\) is bounded below. Shrink the chart to a uniform graph neighborhood. The relations \(e\cdot de=0\) and \(e\cdot dy=d_j\cdot dy\) give \(\nabla\psi=e(y)\). Take the positive transport amplitude
\[
                  2\nabla\psi\cdot\nabla m+m\Delta\psi=0,\qquad
                  m|_{t=0}=1 .
\]
This is the inverse square root of the ratio of the ray volume Jacobian at \(t\) to that at zero by differentiation of the flow. All functions here have uniformly bounded analytic extensions on fixed smaller complex charts by the analytic construction, compactness and \(d_j\to d\). At the central point and limiting incidence the transverse differential of the ray map at parameter \(t\) is \(I+2t\,D n_A\) on the tangent plane, and the derivative of the Jacobian ratio at zero is strictly positive. Thus \(m_t\) is strictly negative on a sufficiently small fixed two-sided ray neighborhood. In vertical coordinates on that neighborhood, after shrinking,
\[
             m(z,a(z)-u)-1\ge c u\qquad (0\le u\le u_0).             \tag{5}
\]
Indeed \(m=1\) on the top surface and the normal derivative there is \(m_t/\alpha<0\); its vertical derivative is uniformly negative.

Write
\[
            G=p-m e^{i\psi/h},\qquad P_h=h^2\Delta+1 .
\]
This function vanishes on \(A\)'s cap, \(P_hG=-h^2(\Delta m)e^{i\psi/h}\) and \(h\partial_{n_A}(U_A-G)=p\,O(h)\) there with the demodulated error \(O(h)\) in \(C^1\) by (4). From now on the gap in (2) lies in the fixed collar.

### Control of the trace by a signed stress integral

In the open region \(b(z)<r<a(z)\) put
\[
    v=U_{B_j}-G,\qquad q=h\partial_{\nu_B}v|_{r=b},\qquad
   Z(z)=(p^{-1}v)(z,b(z))=m(z,b(z))e^{i\theta(z)/h}-1 ,
\quad \theta(z)=(\psi-\phi)(z,b(z)).
\]
Use \(m\) without argument on the lower graph when clear. We have \(v=0,\ h\nabla v=O(h)\) on the upper graph and \(P_hv=O(h^2)\) throughout the gap. The \(L^2\) norms of \(v,h\nabla v\) there and of \(q\) on the bottom are bounded; the trace \(Z\) is bounded in absolute value. Also \(\nabla_z\theta=o(1)\) uniformly, since the phases coincide on the upper graph and (2) holds.

Choose a smooth nonnegative nondecreasing function \(\chi(r)\), zero up to a fixed level slightly below the top and one closer to the top. Choose that level above \(a\) on the lateral boundary of the chart, so all integrations below have no side term. This is possible by strict convexity. Let
\[
     T=\Re(h\nabla v\otimes h\nabla\bar v)
                         +\tfrac12(|v|^2-|h\nabla v|^2)I.
\]
The divergence is \(O(h)\) in \(L^1\) since it is \(\Re(P_h v\,\nabla\bar v)\). Pair with \(\chi N\). In the volume term \(T:D(\chi N)\) the gradient tensor contributes \(\chi' |h\partial_N v|^2\ge0\). The scalar part integrates to \(O(h)\): use
\[
       |v|^2-|h\nabla v|^2
        =\Re(\bar v P_h v)-h^2\operatorname{div}\Re(\bar v\nabla v),
\]
integrating against \(\chi'\), and use the bounds on \(q,v\) and the zero top trace. The top stress is \(O(h^2)\). The bottom has opposite orientation to the material normal, so the divergence identity gives
\[
                           \int_{r=b}\chi\,N\cdot T\nu_B\,dS\le C h .   \tag{6}
\]

Write \(g=h\nabla_{\partial B_j}v\). On the lower graph
\[
 N\cdot T\nu_B
      =\tfrac12(N\cdot\nu_B)(|q|^2+|Z|^2-|g|^2)
                               +\Re((N\cdot g)\bar q).
\]
Here \(|g|\le |(d_j)_{\rm tan}|\,|Z|+C|h\nabla_z Z|\) by the trace formula. By making the cap small, both \(N\) and \(-d_j\) are uniformly close to \(\nu_B\), so the preceding expression is bounded below by \(c(|q|^2+|Z|^2)-C|h\nabla_z Z|^2\), using the scalar Young inequality. Surface Jacobians are bounded above and below. With weight \(w(z)=\chi(b(z))\), (6) gives
\[
            \int w(|q|^2+|Z|^2)\,dz
                          \le C h+C\int w |h\nabla_z Z|^2\,dz .         \tag{7}
\]

For the last integral we use (3). Both \(\theta\) and the bottom restriction of \(m\) have bounded first derivatives and \(L^1\)-bounded second derivatives by the chain rule. Thus
\[
         h^2\Delta_z Z=-m e^{i\theta/h}|\nabla_z\theta|^2+E,
                           \qquad \|E\|_{L^1}\le C h .
\]
The weight is uniformly Lipschitz and compactly supported; \(|h\nabla_z Z|\) is uniformly bounded. Integration by parts gives
\[
 \int w|h\nabla_z Z|^2
    \le C h+C\int w |Z|\,|\nabla_z\theta|^2
    \le C h+o(1)\int w(|Z|^2+|h\nabla_z Z|^2).
\]
For the final inequality use \(\|\nabla_z\theta\|_\infty=o(1)\) once and \(|\nabla_z\theta|\le C(|h\nabla_z Z|+h)\) from differentiation of the trace the other time. Combining with (7) and absorbing, we obtain on a smaller fixed disk
\[
               \int (|q|^2+|Z|^2+|h\nabla_z Z|^2+l^2)\,dz\le C h ,    \tag{8}
\]
where \(c l\le m-1\le |Z|\) by (5). This estimate allows rapid changes of curvature on the varying wall.

### Two transported tests recover the first power of the gap

Choose a smooth nonnegative cutoff \(\eta(z)\) supported strictly in the last disk, one on a smaller disk. For each phase \(\xi=\phi,\psi\) take the conjugate test
\[
                  W_\xi=M_\xi e^{-i\xi/h},\qquad
       2\nabla\xi\cdot\nabla M_\xi+M_\xi\Delta\xi=0,\quad
                          M_\xi|_{r=a}=\eta .
\]
The two transports use opposite transverse directions but are available on the same small two-sided neighborhood. Their real amplitudes have uniform smooth bounds, \(P_h W_\xi=O(h^2)\) on real points, and in the depth \(o(1)\) of the gap both tests stay supported over the disk where (8) holds. Green's identity on the gap for \(v,W_\xi\), divided by \(h\), gives
\[
                \int_{r=b} W_\xi(q+i\nu_B\cdot\nabla\xi\,v)\,dS
                                     =O(h).                           \tag{9}
\]
Indeed the top term is \(O(h)\) by the known Cauchy error, volume terms by the two residual estimates and the \(L^2\) bound, and the amplitude derivative term at the bottom costs \(O(h)\).

On the lower graph \(M_\xi-\eta=O(l)\), and \(|e^{i\theta/h}-1|\le C |Z|\). Thus both \(W_\xi\) can be replaced by \(\eta\bar p\) in (9) at cost \(O(h)\) by (8) and Cauchy–Schwarz. Subtracting and taking the appropriate real component yields
\[
                     \int_{r=b}\eta\,\nu_B\cdot(\nabla\psi-d_j)
                                         \Re Z\,dS=O(h).
\]
The coefficient after \(\eta\) is positive and bounded below, by incidence near the normal. Since
\[
                  \Re Z=m-1-\tfrac m2 |e^{i\theta/h}-1|^2,
\]
(8) bounds the integrated last term by \(O(h)\). From (5) we conclude on a still smaller fixed disk \(D\)
\[
                               \int_D l(z)\,dz\le C h .              \tag{10}
\]
There is consequently a point \(z_j\) there with \(0<l(z_j)\le C_0 h\) for a fixed finite \(C_0\).

### The analytic continuation of the fixed physical field has no such zero

We justify the short continuation estimate including its uniformity for any fixed \(C_0\). Fix a compact subcap containing \(\bar D\) with room. In its fixed analytic spatial charts, \(U_A\) extends holomorphically to a fixed complex neighborhood with modulus at most \(\exp(C/h)\). One direct justification is to lift to the harmonic function \(e^{s/h}U_A(x)\) in four real variables on the outer side, with homogeneous Dirichlet data on the analytic product wall. On a fixed larger patch its local \(H^1\) norm is at most \(\exp(C/h)\) by (2) of the support limit proof. The local analytic boundary estimates for a fixed elliptic operator on a fixed analytic patch bound derivatives of order \(m'\) on smaller closed patches by \(C^{m'+1}m'!\) times this norm, with a fixed higher Sobolev norm on the larger patch also sufficient by ordinary local regularity. See Costabel, Dauge and Nicaise, *Weighted analytic regularity in polyhedra*, Part I, Chapter 2, §2.7, Theorem 2.7.1 and its local estimates, https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf . Equivalently, the norm uniformity follows from qualitative boundary analyticity alone: on the Hilbert space of \(H^1\) functions harmonic on the larger patch with zero trace on its analytic face, the closed sets with all derivative suprema on the smaller closed patch bounded by \(m^{j'+1}j'!\) at orders \(j'\ge0\), \(m\) positive integral, cover the space. They are closed by fixed-order local regularity. Baire, subtraction and scaling give the indicated operator bounds. Taylor expansion gives the claimed uniform neighborhood, shrinking once for derivatives.

On the upper surface let
\[
             c_h(z)=\frac{h\bar p\,\partial_{n_A}U_A}
                              {h\bar p\,\partial_{n_A}G}-1 .
\]
In complex coordinates \(\bar p\) here is the continuation \(e^{-i\phi/h}\). The denominator is \(2i d_j\cdot n_A-h\partial_{n_A}m\). It is uniformly bounded away from zero in a fixed sufficiently small complex neighborhood. The real \(C^1\) norm of \(c_h\) is \(O(h)\) by (4), and \(c_h\) and its first derivatives satisfy the complex exponential bound above. For every fixed \(L\), its first derivatives remain \(O_L(h)\) at complex distance at most \(Lh\) from the smaller real patch. Indeed apply the two-constants inequality on a fixed half-disk in the real direction of the imaginary displacement, centered at the real part. The harmonic measure of the semicircle at distance \(\le Lh\) above the center is \(O_L(h)\), by reflection of that harmonic measure across the diameter near the center. Interpolating the real bound \(C h\) and the complex bound \(\exp(C/h)\) gives the stated estimate. In particular
\[
                        c_h(z)-c_h(z_j)=O_L(h^2)
                    \qquad (|z-z_j|\le L h) .                         \tag{11}
\]

Use flattened scaled coordinates \(z=z_j+h X,\ r=a(z)+h Y\) and the function
\[
                         E_h=U_A-(1+c_h(z_j))G .
\]
Its trace is zero on \(Y=0\), and its first \(Y\)-derivative there is \(O_L(h^2)\) in each fixed complex polydisk of radius \(L\) in \(X\) by (11), since the two gradients on the top are normal and the plane factor is bounded on the scaled disk. The equation \(P_h E_h=-(1+c_h(z_j))P_hG\) has right side \(O_L(h^2)\) on each fixed complex polydisk in the scaled variables, by analyticity of the phases, their reality at the center and bounded first derivatives. After solving for \(\partial_Y^2 E_h\), all remaining derivatives have order at most two with at most one \(Y\)-derivative. Their coefficients and the zeroth-order coefficient are bounded on each such polydisk by an absolute chart constant independent of \(L\) once \(h\) is sufficiently small depending on \(L\). This follows by replacing \(h\partial_{z_i}\) by \(\partial_{X_i}-a_{z_i}\partial_Y\), \(h\partial_r\) by \(\partial_Y\), and using \(1+|\nabla a|^2\) as the nonzero real coefficient of the pure second derivative, continued bilinearly.

Here are details of the scaled Cauchy estimate to account for potentially large \(C_0\). Use a coefficientwise positive majorant
\[
      V=M h^2(1-S)^{-m_0},\qquad
                  S=(X_1+X_2+K_1Y)/R_1 .
\]
Choose \(K_1\ge1\) large depending only on the chart coefficient bounds, then \(R_1>4K_1(C_0+1)\), and an integer \(m_0\ge R_1+1\). Use coefficient bounds from the polydisk with radius \(2R_1\), so each coefficient function is majorized by a chart constant times \(1/(1-S/2)\) by Cauchy estimates, with the source bounded in this form by \(C_{R_1}h^2\). For each derivative of \(V\) the geometric multiplier costs at most two coefficientwise, since the coefficients as a univariate series in \(S\) are nondecreasing. We have \(V_{YY}=K_1^2 V_{X_1 X_1}\); the other derivatives on the right are bounded by \(K_1 V_{X_1 X_1}\) including lower orders by \(m_0\ge R_1+1\). Choose \(K_1\) to dominate their finite sum with room, and \(M\) large for the source and the initial estimates. Induction on the \(Y\)-power now proves majorization of the Taylor series. Along \(X=0,\ -C_0\le Y\le0\) the first \(Y\)-derivative is therefore \(O_{C_0}(h^2)\), and \(E_h=0\) at \(Y=0\).

It follows for \(0<u\le C_0 h\) on this vertical segment that
\[
 \big|U_A(z_j,a(z_j)-u)\big|
      \ \ge\ (1-O(h))|G(z_j,a(z_j)-u)|-O(h u)
      \ \ge\ (1-O(h))c u-O(h u)>0 ,
\]
using (5) and the reverse triangle inequality for the two unit phases on real points. But this analytic continuation is the true \(U_{B_j}\) in the open vertical gap by equality from above and unique continuation. Its limit at \(u=l(z_j)\) must vanish by the true trace on \(B_j\), contradicting (10). This proves the theorem.

### Included proofs and scope of use

The fixed-reference argument below is used through its strict support consequence only, including the illuminated conormal estimate. The following exposed-contact dependency supplies the assertion about tangential support contact. The last part includes the proof for arbitrary Hausdorff limits of convex competitors, with its housing argument.


# Physical zero exclusion right up to every strictly illuminated convex support plane

## Statement

Let \(D\) be a bounded smooth strictly convex obstacle in \(\mathbb R^3\) whose complete \(C^\infty\) boundary has two positive principal curvatures everywhere. Its material, complete wall and own exterior are connected. The physical field is \(U=p+s\) for the coefficient-one plane \(p=e^{ikd\cdot x}\), \(|d|=1,\ k>0\), with exterior Dirichlet trace zero and Sommerfeld radiation for \(s\). Write \(h_D(n)=\max_{\bar D} n\cdot x\). For each \(0<a<1\) there are \(k_0,c>0\) depending only on \(D,a\) with the following properties for every \(k\ge k_0\) and every \(d\).

* At every exterior point \(x\) in any closed half-space \(n\cdot x\ge h_D(n)\) with \(d\cdot n\le-a\), the actual scattered field satisfies
\[
                |s(x)|\le 1-c\min\{1,\operatorname{dist}(x,\bar D)\}<1 .
\]
In particular the first physical zero on any incoming line striking the wall at a point of normal \(n\) with \(d\cdot n\le-a\) is exactly its illuminated wall point, starting from upstream infinity.
* Every **different** original smooth sound-soft obstacle \(B\) producing this complete complex far field at the given experiment must satisfy \(h_B(n)<h_D(n)\) simultaneously for every such \(n\). Its size, topology, smoothness constants and trapping are unrestricted.
## Proof

Use the outward material normal \(\nu\), and put \(g(z,k,d)=e^{-ikd\cdot z}\partial_\nu U(z)\). We use the classical Melrose–Taylor estimates for the *physical* Dirichlet conormal of a positive-curvature smooth convex obstacle. On any closed strictly illuminated patch \(k^{-1}g=2i\,d\cdot\nu+O(k^{-1})\) with a complete classical symbol expansion in \(C^\infty\). On a closed strictly shadowed patch the symbol is rapidly decreasing. Globally each \(j\) tangential derivatives of \(g\) cost at most \(O(k^{1+j/3})\) for \(k\ge1\). All are uniform in the incident direction on the corresponding compact sets for a fixed body. These follow from the Melrose–Taylor expansion in the real glancing coordinate \(k^{1/3}Z(d,z)\), including its differentiated remainder estimates. The physical conormal exists at interior Dirichlet eigenfrequencies as well. We use no inverse of an interior-resonant layer equation. See [Melrose and Taylor](https://doi.org/10.1016/0001-8708(85)90093-3) and [Anand, Boubendir, Ecevit and Reitich, Theorems 2.1 and 3.1, case \(m=0\)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_147.pdf).

Write \(u=-d\cdot\nu(y)>0,\ e=d+2u\nu(y)\) for a reflected ray at \(y\in\partial D\). We prove for \(u\ge b>0,\ x=y+t e,\ t>0\)
\[
                       |s(x)|\le1-c_b\min(t,1).                     \tag{1}
\]
All constants here are uniform in \(y,d\) for the **fixed** body. The exact single layer is minus the integral of \(e^{ik(|x-z|+d\cdot z)}g(z)/(4\pi|x-z|)\) over the complete wall. At a stationary point \(z\) either \(\omega=(x-z)/|x-z|=d\) or \(\omega=d-2(d\cdot\nu(z))\nu(z)\). The forward alternative is impossible since \((x-z)\cdot\nu(y)>0\) and \(d\cdot\nu(y)<0\). Any illuminated reflected stationary point minimizes \(d\cdot z+|x-z|\) on the convex solid by the supporting-plane inequality. It is unique: two minima would give an interior point of the open segment between them, where the gradient of the smooth convex function would vanish, forcing \(\omega=d\). Thus it is \(y\). Tangent-incidence stationarity also forces \(\omega=d\). Shadow stationary points lie in a strictly shadowed compact region in the uniform parameter regimes used below, by compactness and the exclusion of tangent stationarity. Those terms are rapidly decreasing with derivatives. On every remaining nonstationary compact piece away from the kernel singularity, integration by parts in the tangential phase gradient gives \(O(k^{-N})\) for any \(N\), using the loss at most \(k^{1/3}\) per amplitude derivative. Fixed numbers of \(x\)-derivatives cost only fixed powers.

In orthonormal coordinates tangent at \(y\), let \(\mathcal I\) denote the positive second fundamental form (the supporting graph has Hessian \(-\mathcal I\) there), and \(P=I_2-e_Te_T^\top\). Its determinant is \(u^2\). The Hessian of the stationary phase on the wall is \(t^{-1}P+2u\mathcal I\). On compact subintervals of \(0<t<\infty\), the two-dimensional stationary-phase formula gives a single oscillation \(e^{ik(d\cdot y+t)}\). Its leading modulus is
\[
 A(t)=\frac{u}{\sqrt{\det(P+2ut\mathcal I)}}
      =\det(I_2+2utP^{-1/2}\mathcal I P^{-1/2})^{-1/2}.             \tag{2}
\]
In fact the coefficient itself has a fixed real minus sign from the Dirichlet sign, outgoing kernel and stationary signature. Formula (2) is strictly decreasing and \(A(0)=1,\ A'(0)=-u\operatorname{tr}(P^{-1}\mathcal I)<0\), uniformly bounded away from zero in magnitude for \(u\ge b\). For all sufficiently large \(t\) there is a uniform \(C/t\) bound. Indeed factor \(e^{ikt}/t\) and use the smooth parameter \(1/t\) for the phase \(|y+te-z|-t+d\cdot z\) and amplitude \(t/|y+te-z|\). At \(1/t=0\) the phase is \((y-z)\cdot e+d\cdot z\); its unique illuminated stationary point remains \(y\) and its Hessian is \(2u\mathcal I\). The shadowed antipodal support point has \(d\cdot\nu=u\). These facts give exactly the same uniform stationary and nonstationary estimates at that endpoint.

We justify differentiable amplitude asymptotics down to \(t=0\); taking the far-from-wall error in (2) all the way to zero would not suffice. Use the tangent plane at **that ray's own foot** as \(x_3=0\), with foot at zero, upper side fluid, and \(z=(v,H(v))\) on a sufficiently small local disk. Here \(H\le0,\ H(0)=0,\ DH(0)=0\) and \(x=t e\) has \(x_3=t u\ge0\). A cutoff identically one near zero restricts to a uniformly strictly illuminated disk of small slope. The complementary layer has no illuminated stationary point or kernel singularity locally even at \(t=0\): a second illuminated minimizer at \(x=y\) is impossible since \(|y-z|+d\cdot(z-y)\ge0\) with equality only for \(y-z\) along \(d\), whereas the supporting plane excludes this direction for \(z\ne y\). A stationary illuminated point would be a minimizer. Rapid shadow decay and nonstationary integration apply as before.

For the local layer take the tangential Fourier representation of the outgoing free kernel in the upper half-space. With \(\xi\in\mathbb R^2,\ \beta(\xi)=\sqrt{1-|\xi|^2}\) on the outgoing branch, it is a constant times
\[
 k\int_{\mathbb R^2} e^{ik[(x'-v)\cdot\xi+(x_3-H(v))\beta(\xi)]}\frac{d\xi}{\beta(\xi)} .
\]
This follows by Fourier transformation of the outgoing one-dimensional Green equation in the normal variable, or by limiting absorption. The omitted constant is independent of geometry. The local full phase adds \(d'\cdot v+d_3H(v)\); the amplitude includes the area Jacobian and the classical illuminated symbol \(g\). When \(\xi\) is outside a fixed small neighborhood of \(d'\), its \(v\)-gradient
\[
               d'-\xi+(d_3-\beta)\nabla H
\]
has magnitude at least \(c(1+|\xi|)\) on this small disk, using \(|d'|\le\sqrt{1-b^2}<1\). Use a smooth \(\xi\) cutoff supported strictly inside the propagating disk and equal to one around \(d'\). On the complementary support, integrate by parts in \(v\) using the conjugated complex gradient divided by its squared norm. The exponential has modulus at most one, and derivatives in \(v\) of the normalized gradient have bounds \(C_j/(1+|\xi|)\). Repetition therefore gives arbitrarily high powers of \([k(1+|\xi|)]^{-1}\) after the fixed amplitude factors. The single factor \(|1-|\xi|^2|^{-1/2}\) is integrable across the unit circle. This controls the evanescent tail and glancing, including at \(t=0\) and after fixed \(t\)-derivatives. For \(t>0\) the Weyl expression agrees with the exact kernel; the obtained one-sided limits agree with its continuous exterior trace.

On the propagating cutoff the four ordinary integration variables \((v,\xi)\) have critical point \((0,d')\) on the ray. Indeed \(e_T=d'\), \(e_3=u\). At \(t=0\) the mixed Hessian block is \(-I_2\) and the \(\xi\xi\)-block vanishes. The full Hessian is invertible there and stays so for small \(t\). After shrinking the local cutoffs there are no other stationary points: at \(t=0\) this follows from the isolated critical point and shrinking the \(v\)-disk (the \(v\)-equation then forces \(\xi\) near \(d'\)); for \(t>0\) the reflected point is unique. Ordinary parameter-dependent stationary phase gives an expansion of \(e^{-ik(d\cdot y+t)}s(y+te)\) in \(C^1(0\le t\le t_0)\) with \(O(k^{-1})\) error after the leading term. The \(k\) from the Weyl representation and the \(O(k)\) density cancel the \(k^{-2}\) stationary factor. For the differentiated error one may expand to two more orders before differentiating and use the phase factored at the moving critical point. The leading coefficient on \(t>0\) is the same one as in (2) by uniqueness of asymptotic coefficients, hence its modulus and derivative extend by (2) to zero. The nonvanishing leading coefficient permits taking moduli in \(C^1\). Thus \(\partial_t|s(y+te)|<-c_b\) for all \(0\le t\le t_0\) and sufficiently large \(k\). At zero the exact Dirichlet condition gives modulus exactly one. Integrate this strict derivative estimate; on \(t_0\le t\le T\) use the uniform gap in (2), and beyond \(T\) the \(C/t\) bound. This proves (1) without a wavelength cutoff.

For \(x\) in the exterior half-space of the statement minimize \(d\cdot z+|x-z|\) on \(\bar D\). The vector \(\omega=(x-z)/|x-z|\) satisfies \(\omega\cdot n\ge0\), so \(|\omega-d|\ge a\). The minimizer is on the boundary and \(d-\omega\) is a negative multiple of its outward normal. Unit lengths give \(\omega=e,\ -d\cdot\nu(y)=|\omega-d|/2\ge a/2\). Since \(t=|x-y|\ge\operatorname{dist}(x,\bar D)\), (1) proves the first assertion. The backward line through an illuminated point is strictly in its outward support half-space before hitting it.

At an equal-data competitor's support point with \(h_B(n)\ge h_D(n)\), the outward ray in direction \(n\) is in the unbounded common exterior. Rellich and continuation identify the totals there up to the point. If the point is outside \(\bar D\) its zero value contradicts (1). The remaining case is a common support point with the same outward normals, which implies equality of the original bodies by the exposed-contact theorem for connected complete walls and connected own exteriors. Its full local and global proof is [archival C033](https://github.com/ddd99-debug/single-far-field-root/blob/b745d6a2764287594f39b27269f88a81f9a5359c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md). In particular two bodies both satisfying the above half-space conclusion at a given \(k,d\) cannot be distinct and match: take \(n=-d\) and apply the two strict inequalities.


# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# Every convex limit reproduces the illuminated support function

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a convex reference \(A\) with everywhere positive principal curvatures. Suppose \(k_j\to\infty,\ d_j\to d\in S^2\), and at each individual \(k_j,d_j\) the full complex column is reproduced by a convex original solid \(B_j\). Let \(h_D(n)=\max_{\bar D} n\cdot x\) for real unit \(n\), with the same definition for a compact set. Then every Hausdorff subsequential limit \(K\) of \(\bar B_j\) has nonempty interior and satisfies
\[
                   h_K(n)=h_A(n)\qquad(n\cdot d\le0).                 \tag{1}
\]
In particular
\[
           \sup_{n\cdot d_j\le0}|h_{B_j}(n)-h_A(n)|\longrightarrow0
\]
and there is an eventual uniform positive lower bound for the inradii. Hausdorff subsequences exist by the included housing theorem. No curvature, chart or smoothness estimates uniform in the competitors are used. The two obstacles at a given experiment can be unordered. This is a high-frequency result for convex obstacles, with no assertion of general CB uniqueness or equality on the shadow cap.

## Proof

### Uniform bounds and free rays

We give the argument for bounded sequences of smooth convex bodies \(D_j\) in a fixed ball, writing \(K\) for their Hausdorff limit, possibly of empty interior. The housing conclusion in the appendix puts every competing sequence here. The argument will apply also with \(D_j=A\). Put \(h=1/k_j,\ p=e^{id_j\cdot x/h}\); use \(U\) for the true total, extended by zero in the closed material, and \(q=\partial_\nu U\) from the fluid, with normal pointing into the fluid. In estimates we suppress the index \(j\).

On fixed bounded sets
\[
                \|U\|_2+\|h\nabla U\|_2\le C,\qquad
              \int_{\partial D_j}(x-o_j)\cdot\nu\,|h q|^2\le C         \tag{2}
\]
for any \(o_j\in D_j\), with no degeneration in its clearance. Here is the multiplier proof. Cut the plane to zero near a larger fixed ball with a smooth real cutoff \(\chi\) equal to one near infinity, and let \(u=U-\chi p\) in the fluid. This is outgoing, with zero Dirichlet data and forcing \(f=(\Delta+k_j^2)u\) compact in a fixed annulus of \(L^2\) norm \(O(k_j)\). With \(X=x-o_j,\ r=|X|\), choose \(R\) sufficiently large to cover the desired set and annulus. Let \(g(r)=\max(r,R)\), \(Mu=X\cdot\nabla u+u-ik_j g u\). The divergence of
\[
       2\Re(\overline{Mu}\nabla u)+X(k_j^2 |u|^2-|\nabla u|^2)
\]
is
\[
        2\Re(\overline{Mu} f)+|\nabla u|^2+k_j^2|u|^2
                     -2k_j g'\Im(\bar u\,\partial_r u).
\]
The energy part is nonnegative outside \(r=R\) and the full energy inside. The flux at infinity tends to zero by the outgoing expansion with its derivatives (in three dimensions \(Mu=O(r^{-2})\) there). The inner flux is \(-X\cdot\nu\,|q|^2\), nonpositive by convexity. The forcing term is bounded in integral by a constant times \(k_j\) times the interior energy square root. This proves (2), since adding back the cutoff plane has the required local norms. Piecewise differentiation is legitimate since the vector field is continuous at \(R\).

Use the current and symmetric stress measures
\[
  J_h=\Im(\bar U h\nabla U),\qquad
  T_h=\Re(h\nabla U\otimes h\nabla\bar U)
                      +\tfrac12(|U|^2-|h\nabla U|^2)I.
\]
With our extension,
\[
         \operatorname{div}J_h=0,\qquad
         \operatorname{div} T_h=\tfrac12\nu\,|h q|^2 dS .              \tag{3}
\]
These follow by differentiation and the zero trace. In distributions \({h^2}\Delta |U|^2=2(|h\nabla U|^2-|U|^2)\), without a boundary term. Thus all local weak limits of \(T_h\) are positive semidefinite matrix measures by (2). Take subsequences to have joint local weak limits, including those of \(|U|^2\).

We recall precisely the free propagation used below. On compact subsets of \(\mathbb R^3\setminus K\), the solutions solve the free equation for large \(j\). Their local semiclassical measure is a positive measure \(\mathfrak m(x,\omega)\) on \(|\omega|=1\) with
\(\omega\cdot\partial_x\mathfrak m=0\). There \(|U|^2,J_h,T_h\) have limits its spatial marginal, first and second velocity moments. These are the standard interior defect measure results (see Zworski, *Semiclassical Analysis*, Ch. 5, https://math.jhu.edu/~lindblad/633/Zworski_final.pdf). For clarity, use a diagonal subsequence for compact phase space tests on a countable exhaustion, positivity by the sharp Gårding inequality, support by the equation, and the free commutator divided by \(h\) for the transport equation. Uniform bounds for every localized semiclassical Sobolev order follow there from (2) and the equation by interior estimates at scale \(h\); thus no mass of the first two moments escapes to large momenta. Only free interior statements are used. In particular no boundary propagation theorem for the changing walls is being invoked.

Label oriented lines by \((b,\omega)\), \(b\perp\omega,\ x=b+t\omega\). On each open segment in the exterior the measure is a line measure times ordinary length \(dt\). This follows in flow boxes by testing the distributional \(t\)-derivative, then gluing boxes. For convex \(K\) every such maximal segment is an incoming or outgoing half-line or an entire line. The line measures on incoming and outgoing ends are locally finite, as seen by integrating over unit-length segments sufficiently far out for bounded \(b\). On missing lines the two end measures coincide. Measurability of the decomposition also follows from these labels: the hit set is closed, and the two extremal line parameters at a hit are Borel by compactness. The restrictions determined at the ends transport to every free point of the corresponding segment by the free equation, including when the removed interval is a singleton.

The incoming end measure is exactly direction \(d\) and transverse area \(db\) in \(d^\perp\). Indeed the scattered wave has no incoming semiclassical components. Cut it to zero in a large fixed ball containing the walls and keep it outside a slightly larger ball. It is the outgoing free Green potential of a source in a fixed annulus, polynomially bounded in \(L^2\) by (2) and the commutator. In a sufficiently remote compact patch and momentum cone pointing back toward the annulus, the localized semiclassical Fourier transform of that potential is rapidly decreasing by repeated nonstationary integration in the receiving variable: the distance phase has derivative pointing outwards, uniformly separated from those momenta. This covers the incoming ends over arbitrary bounded line labels. The plane itself has the claimed measure. Equal complex columns for the same plane give the same outgoing end measures along a common subsequence since the fields agree beyond the common housing by Rellich. Take all measure subsequences used in the proof jointly.

On lines hitting \(K\), mark the first point for incoming rays and the last point for outgoing rays. Write \(\mu\) for the incident measure at these endpoints (direction \(d\) understood), and \(\lambda\) for the outgoing endpoint-direction measure. Misses have been removed from both. These are finite measures. We have
\[
                      \lambda(\mathrm{all})=\mu(\mathrm{all})
                                   =|\pi_d K| ,                      \tag{4}
\]
where \(\pi_d\) denotes orthogonal projection onto \(d^\perp\) and bars denote area. Indeed test the current equation by a compactly supported function one near \(K\); any limiting current on the boundary then makes no contribution. Integrate the free transport along lines. In particular no assumption on transmission of waves through a vanishingly thin solid enters (4).

### Full-dimensional limits, including sharp corners

Suppose for now \(K\) has interior. Compact subsets of its interior lie in the bodies eventually, by convergence of convex support functions and separation. A fixed internal ball in (2) gives a uniform bound for the mass of
\[
             m_j=\tfrac12 |h q|^2 dS
\]
marked by the unit normal. Take a weak limit \(m(x,n)\); every such \(n\) is a supporting normal of \(K\) at \(x\). The area measures of the walls converge to surface area on \(\partial K\). For instance parametrize radially about the internal center; the convex gauges are locally uniformly convergent with uniformly bounded Lipschitz constants and their gradients converge at differentiability points of the limiting gauge by convex difference quotients. Apply the radial graph formula and dominated convergence (homogeneity gives the assertion for almost every direction). Almost every boundary point in area is regular, meaning its supporting unit normal \(n\) is unique. By projection along the incidence,
\[
              d\mu=a\,dS,\qquad a=(-d\cdot n)_+ .
\]
Indeed on the front graph this is the area formula. The rim projects into a set of area zero, and directions over the interior of the projection enter the interior of the convex body.

We need the lower bound on regular lit points
\[
                          dm\ \ge\ 2a^2\,dS .                          \tag{5}
\]
Here and below the regular point carries its unique normal. We give a proof by linear testing. The functions \(\bar p U\) converge weakly in local \(L^2\) to the indicator of the incoming free plane region, away from possible downstream portions on lines meeting \(K\). More precisely their limit \(v\) vanishes inside \(K\), equals one on the entering half-lines of direction \(d\) and on missed lines, and is constant along outgoing free segments of that direction. Indeed the demodulated equation is \(h\Delta(\bar p U)+2i d_j\cdot\nabla(\bar p U)=0\) in the free region. The incoming value follows from the same nonstationary test as above, first on remote upstream boxes, then by transport in the distributional equation. In all space the right side of this equation for the zero extension is \(\bar p h q\,dS\). Thus the linear wall measures converge to \(2i d\cdot\nabla v\), by (2) and the area and conormal bounds. Integrating by parts on the lines through the interior of the projection shows that on regular lit points the latter measure is \(-2i\,a\,dS\). The downstream coefficient is immaterial since the two endpoints are distinct over that interior. The projected boundary has area zero. Cauchy–Schwarz for the linear wall measures gives (5): equivalently test the inequality \(|h q|^2\ge 2\Re(\overline{g}\bar p h q)-|g|^2\) with a nonnegative weight and optimize over continuous \(g\) by density for the limiting area measure. This proves the estimate even in the presence of singular pressure concentrations.

Let \(S\) be the part of the limiting positive semidefinite stress carried by \(\partial K\). There is no interior part inside \(K\). Integrating the free part on the open segments and using (3) gives, for smooth vector fields \(V\),
\[
     \int V\cdot n\,dm
        =\int V(x)\cdot\omega\,d\lambda-\int V\cdot d\,d\mu
                           -\int S:DV .                              \tag{6}
\]
It suffices to use cutoffs one in a neighborhood of \(K\), so the formula uses just the values and derivatives there. In particular \(\operatorname{div}S\) is a finite vector measure.

Define, with \(\Pi_K\) the nearest-point projection,
\[
  f_\epsilon(x)=\frac{\operatorname{dist}(x-\epsilon d,K)^2}{2\epsilon},
  \qquad w_\epsilon=\nabla f_\epsilon
                    =\frac{x-\epsilon d-\Pi_K(x-\epsilon d)}{\epsilon}.
\]
These functions \(f_\epsilon\) are convex and \(C^1\) by the elementary projection inequalities. On the boundary they tend uniformly to zero, \(|w_\epsilon|\le1\), and \(w_\epsilon\to w\) pointwise, where \(w\) is the orthogonal projection of \(-d\) onto the outward normal cone at the point. Indeed the dilated convex sets \((K-x)/\epsilon\) increase to a dense subset of the closed tangent cone, so the nearest points tend to its projection of \(-d\); the residual gives the projection onto the polar cone by orthogonality. We have
\[
                                  S w=0 .                             \tag{7}
\]
To see this, test the measure \(\operatorname{div}S\) against \(f_\epsilon\) times an arbitrary smooth compactly supported vector field, using smooth approximation in \(C^1\). Both measures are supported on the boundary. Pass to the limit using bounded convergence for the gradient term.

Take \(V=d+\beta(x)w_\epsilon\) in (6), first mollifying \(f_\epsilon\), with smooth \(1\le\beta\le2\). The Hessian term paired with \(\beta S\) is nonnegative by convexity and may be discarded for an upper bound on the right. Pass first out of the mollification and then to the limit in \(\epsilon\). The remaining derivative term with \(\nabla\beta\) vanishes by (7). Thus for \(V=d+\beta w\)
\[
            \int V\cdot n\,dm\le
                   \int V\cdot\omega\,d\lambda-\int V\cdot d\,d\mu .    \tag{8}
\]
By \(L^1\) approximation for the three finite projected measures the same holds for any Borel \(\beta\) in this range. Take \(\beta=2\) at regular points, \(1\) elsewhere, a Borel choice by the closed graph of the unit normal sets. On regular points \(V=d+2a n\) is a unit vector, with \(V\cdot n\ge0\). Elsewhere \(V=d+w\) has length at most one and \(V\cdot n\ge0\) for **every** supporting normal, since \(-d-w\) belongs to the tangent cone. At such a point \(|V|=1\) requires \(w=0\).

Consequently (4), (5) and (8) give
\[
        \int 2a^3\,dS\ \le\ \int V\cdot n\,dm
        \ \le\ \int V\cdot\omega\,d\lambda-\int(1-2a^2)\,d\mu
        \ \le\ \int 2a^3\,dS .
\]
In particular \(\omega=V\) almost everywhere for \(\lambda\). Every nonforward outgoing ray, up to a null set of its line measure, thus leaves a **regular** illuminated point with the specular direction of that normal. This step retained any boundary concentration of the stress and did not assume that pressure concentrates only at regular points.

For the fixed reference \(K=\bar A\), its outgoing rays cover the lit face in the following precise sense: their endpoint measure dominates \(a\,dS\) there. Use (6) with \(V=\varphi n\) extended by the signed-distance normal on a tubular neighborhood, for smooth nonnegative \(\varphi\) supported on the lit patch. One has \(S n=0\) there by (7), and \(Dn\) is nonnegative tangentially. Thus
\[
          \int 2\varphi a^2\,dS\le
             \int\varphi\,dm\le\int\varphi a\,d\lambda
                                             +\int\varphi a^2\,dS .
\]
This proves the domination; in fact (4) gives equality and excludes all other hit contributions. In particular the nonforward outgoing angular measure of \(A\) has no atoms: \(n\mapsto d+2a n\) is injective for \(a>0\) and each such normal has just one wall point. It is nonzero. Straight missed lines only contribute in direction \(d\).

### A limit with no interior

Suppose the bodies giving the reference column have a limit \(K\) of empty interior. If its projection onto \(d^\perp\) has zero area, (4) and the identity on missing lines give no nonforward outgoing rays, contradicting the result for \(A\). Otherwise \(K\) is a planar convex plate whose normal \(n\) can be chosen with \(d\cdot n<0\). We show that a positive measure of the reflected rays has the **single** direction \(d-2(d\cdot n)n\), again impossible.

Use orthonormal coordinates \((z,r)\in\mathbb R^2\times\mathbb R\) with the plate at \(r=0\) and \(r\) increasing along \(n\). Work over an open disk with closure in its relative interior. Over a slightly smaller disk the upper walls are graphs \(r=b_j(z)\) with
\[
                 \|b_j\|_\infty+\|\nabla b_j\|_\infty\longrightarrow0 .
\]
Indeed \(\bar D_j\) lies in a vanishing slab and its projection contains the larger compact disk eventually by planar convex convergence. The upper graph is concave, so slopes are bounded by oscillation divided by clearance. Smoothness follows from the smooth wall and the absence of vertical tangency over the interior of the projection. In this cylinder use only the field \(W\) on \(r>b_j(z)\), setting it to zero below this graph. The local \(L^2\) estimates of (2) still hold and (3) holds locally with only the graph source. This last claim uses the zero trace, independently of the distance to the lower wall. In particular
\[
                 \int_{\text{compact subdisk}} |h q|^2\,dz\le C
\]
on the upper graph by testing the stress against a fixed nonnegative cutoff times \(n\), since \(n\cdot\nu\) is bounded below there. In the open upper half-cylinder the limiting free measure is the one already used.

We supply the local Fourier argument to avoid any estimate involving second derivatives of the graphs. Choose real \(\varphi\in C_c^\infty\) in the smaller disk and a real smooth momentum cutoff \(\eta(\xi)\) compactly supported in \(|\xi|<1\). Write \(\alpha(\xi)=\sqrt{1-|\xi|^2}\) there. Let \(\mathcal F_h\) denote the unitary two-dimensional transform with phase \(-z\cdot\xi/h\) and prefactor \((2\pi h)^{-1}\). For each choice of sign define
\[
   Q_\pm(\xi)=\frac{\eta(\xi)}{2\pi h}\int
             e^{-i(z\cdot\xi\ \pm\alpha(\xi)b_j(z))/h}
       \varphi(z) h q(z,b_j(z)) (1+|\nabla b_j|^2)^{1/2}\,dz .
\]
Then
\[
                \|Q_+\|_2^2-\|Q_-\|_2^2=o(1),\qquad
                \|Q_\pm\|_2=O(1).                                   \tag{9}
\]
Indeed the quadratic kernels on the \(z\)-side are bounded by \(C_N h^{-2}(1+|z-z'|/h)^{-N}\) for every \(N\), by integration in \(\xi\) since \(|b_j(z)-b_j(z')|=o(1)|z-z'|\) uniformly. For \(|z-z'|\le Lh\) their difference is \(o_L(1)h^{-2}\). The Schur test, first at fixed \(L\) and then \(L\to\infty\), proves (9) by the graph bound.

Here is the exact interpretation of (9) in free rays. Put \(u(r,\xi)=\mathcal F_h[\varphi W](r,\xi)\) and
\[
   B_\pm(r,\xi)=\eta(\xi)e^{\mp i\alpha r/h}(h\partial_r\pm i\alpha)u .
\]
In distributions in the cylinder, using the equation of the one-sided zero extension,
\[
  \partial_r B_\pm
   =\eta e^{\mp i\alpha r/h}\mathcal F_h\!\left[
          \varphi hq(1+|\nabla b_j|^2)^{1/2}\delta_{r=b_j(z)}
                       +2h\nabla\varphi\cdot\nabla_z W
                       +h\Delta\varphi\, W\right] .                  \tag{10}
\]
This follows by factoring \(h^2\partial_r^2+\alpha^2\). The last two terms have bounded \(L^2(dr\,d\xi)\). Fix a small \(\tau>0\); for large \(j\) the graph lies in \(|r|<\tau/2\) and \(W\) vanishes near \(r=-\tau\) on the chosen support. Integration of (10) gives
\[
                 \|B_\pm(r,\cdot)-Q_\pm\|_2\le C\sqrt{\tau}
                               \qquad(\tau<r<2\tau),
\]
by Cauchy–Schwarz with the constant independent of \(\tau\). Thus averaging the squared norms there with a smooth nonnegative unit-integral weight \(\chi_\tau(r)=\tau^{-1}\chi(r/\tau)\), \(\chi\) supported in \((1,2)\), changes the squared norms of (9) by \(O(\sqrt\tau)\).

For fixed \(\tau\) the limiting averaged norms are the free measure integrals of
\[
            \chi_\tau(r)\,\varphi(z)^2\eta(\omega_z)^2
                      (\omega_r\pm\alpha(\omega_z))^2.
\]
Indeed the exponential drops out of the norm, and Plancherel and the interior semiclassical moment formula apply to the tangential Fourier multiplier and one normal derivative. One may insert a cutoff at arbitrarily large normal momentum with a uniformly vanishing error by the interior Sobolev estimates for fixed \(\tau\). On the support of \(\eta\), \(|\omega_r|\) is bounded below by a positive constant. Thus plus selects upper-going rays and minus lower-going ones. For small \(\tau\) every such ray in the test region hits the relative interior of the plate on following the line to \(r=0\). The integral along it has \(dt=|dr|/|\omega_r|\), so taking \(\tau\downarrow0\) in (9) gives
\[
 \int_{\omega_r>0}\varphi(z)^2\eta(\omega_z)^2\,\omega_r\,d\lambda
       =\int\varphi(z)^2\eta(d_z)^2\,|d_r|\,d\mu .                    \tag{11}
\]
The common factor four was canceled. These endpoint integrals are over the disk with \(z\) evaluated on the plate. Bounded convergence follows from the angular clearance, compact spatial support and finite endpoint measures. For nonzero \(\varphi\) the incoming measure is \(|d_r|\,dz\) there. By choosing cutoffs supported arbitrarily close to \(d_z\) and equal to one there, (11) gives positive outgoing mass with exactly that tangential direction and positive normal component. This is the nonforward atom asserted above. This excludes all collapses.

### Recovering the lit wall from the oriented lines

Apply the full-dimensional result to the limit \(K\) of the competing sequence. Up to a null set of reference reflected line labels, the same line must leave \(K\) from a regular lit point, since the nonforward outgoing line measures agree. The normal is determined by its direction \(\omega\ne d\) as \((\omega-d)/|\omega-d|\). The reflected endpoint measure on \(A\) is \(a\,dS\), and its Gauss map is a smooth diffeomorphism with positive Jacobian. Thus for area almost every \(n\cdot d<0\), the point \(x_A(n)\) of support and a point \(x_K(n)\) of support are on the same oriented line of direction \(d+2a n\). Here the equality of measures is used in the space of **lines**, retaining the transverse offset. The endpoint of a hit line is a Borel function of the line label for each convex set, so exceptional labels may be pulled back by the reference ray map.

The Lipschitz support function \(h_K\) is differentiable almost everywhere on the sphere and there the unique supporting point equals \(h_K n+\nabla_{S^2} h_K\), by differentiation of a maximum of linear forms. Put \(H=h_K-h_A\). For almost every lit \(n\) there exists a real \(t\) such that
\[
        H n+\nabla_{S^2}H=t(d+2a n),\qquad H=t a,\qquad
                  \nabla_{S^2}H=t(d-(d\cdot n)n).
\]
Consequently \(\nabla_{S^2}(aH)=0\) almost everywhere there. This Lipschitz product is constant on the connected open hemisphere, and zero by continuity at the rim. This proves (1).

Finally a contrary sequence for uniform convergence of the lit support functions would have converging directions of support and a Hausdorff convergent subsequence, by the included uniform housing result. The limit would contradict (1). A subsequence of inradii tending to zero would give a limit with no interior by the internal ball argument. None of these conclusions requires equality of the actual fields in bounded common-fluid components.

### Appended uniform housing argument


# All single-plane rivals of a fixed smooth obstacle lie in one ball at every frequency

## Statement

Fix a nonempty bounded sound-soft material \(A\subset\mathbb R^3\) with connected material, compact connected smooth embedded one-sided complete wall \(\Gamma\) and connected own exterior. For each \(k>0,d\in S^2\) use just \(p(x)=e^{ikd\cdot x}\) and the full complex FF4 column with \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). Write \(\mathcal B_A(k,d)\) for all original obstacles giving this column, including \(A\). No topology, size, trapping condition, regularity bound or joint-fluid connectivity is imposed on the competitors beyond the original assumptions.

1. There is one finite ball \(H_A\), depending only on the fixed reference and the coordinate origin, that contains the closures of **every** member of **every** \(\mathcal B_A(k,d)\), for all \(k>0,d\in S^2\) at once. In particular the outer volume of the union, even over all experiments, is bounded by a constant of \(A\), and the number of realizers in each individual fiber is \(O_A((1+k)^3)\).

2. For \(k\ge1\), write \(q=\partial_\nu U_A(\cdot;k,d)\) for the actual conormal, \(K=\pi_d\bar A\) for the transverse planar projection, and \(\operatorname{fill}(L)\) for the compact planar set obtained by adjoining the bounded complementary components of a compact set \(L\). With constants \(C_A\ge 2\) depending only on \(A\), put
\[
 \rho_A(k,d)=C_A\left(\frac{\log(C_A(1+\|q\|_{L^\infty(\Gamma)}))}{k}\right)^{1/3}.
\]
For every \(B\in\mathcal B_A(k,d)\), even when it crosses the reference,
\[
           \pi_d\bar B\ \subset\ \operatorname{fill}\bigl(\{b:\operatorname{dist}(b,K)\le\rho_A(k,d)\}\bigr). \tag{1}
\]
In particular \((h_B(n)-h_A(n))_+\le\rho_A(k,d)\) for every unit \(n\perp d\), where \(h_D(n)=\sup_{x\in\bar D}x\cdot n\). A transverse protrusion by \(\delta>0\) requires \(C_A(1+\|q\|_\infty)\ge \exp(c_A k\delta^3)\) on the **smaller-in-that-direction fixed reference**. The field, resonant energy and curvature of the protruding obstacle are unrestricted.

For every \(\epsilon>0\) there is a measurable exceptional set \(J_{A,\epsilon}\subset[1,\infty)\) of length at most \(\epsilon\), independent of \(d\) and \(B\), outside which the radius in (1) can be taken to be \(C_{A,\epsilon}(\log(2+k)/k)^{1/3}\). The same rate holds without exclusions along any family where the physical conormal grows at most polynomially, with the constants depending on that bound. Along a sequence \(k_j\to\infty,\ d_j\to d_0\) with \(\log(2+\|q_j\|_\infty)=o(k_j)\), every Hausdorff limit \(L\) of the compact material closures of matched \(B_j\) satisfies
\[
                        \pi_{d_0} L\ \subset\ \operatorname{fill}(\pi_{d_0}\bar A).
\]
Such subsequential limits exist by part 1. Filling is retained for a general nonconvex projection.

## Proof

**The established contact input.** For completeness the packet includes the oblique signed-contact proof, the longitudinal source-cone proof and the full exterior-circle projection argument. For a unit normal \(n\) of a support gap \(g=h_B(n)-h_A(n)>0\), choose any \(e\perp n\) with \(\alpha=|d\cdot e|>0\), and start above the midpoint of the gap. The oblique theorem produces \(z=x+it e\), with \(x\cdot n>h_A(n)+g/2\), and a real source point \(y_*\in\Gamma\) satisfying
\[
 (x-y_*)\cdot e=0,\qquad |x-y_*|=T,\qquad T=|t|>g/2 .
\]
There is a single limiting family \(r_y^2=Q_y(z)=(z-y)\cdot(z-y)\) on the complement of the contact circle in \(\Gamma\), with both equations
\[
 4\pi p(z)=\int_\Gamma q(y)e^{ikr_y}/r_y\,dS_y,\qquad
 4\pi p(z)^{-1}=\int_\Gamma\bar q(y)e^{-ikr_y}/r_y\,dS_y .                    \tag{2}
\]
The longitudinal projection theorem uses these equations for \(e=d\). Its set of exterior contact centers is denoted by \(\mathcal C_A\subset d^\perp\setminus K\) here. It gives \(\pi_d\bar B\subset\operatorname{fill}(K\cup\mathcal C_A)\). At each center \(b\) in that set one has \(b=\pi_d x\) and a point \(y_*\) satisfying the same two displayed geometric identities. All these results compare fields only on the unbounded common fluid. Their original fixed-frequency constants are not taken to be uniform in \(k\) in what follows.

**An integrable kernel uniformly down to a real contact.** There is \(C_\Gamma\) independent of the real unit \(e\), \(x\) and \(T\) such that, for all the contacts above,
\[
                              \int_\Gamma |Q_y(z)|^{-1/2}\,dS_y\le C_\Gamma .    \tag{3}
\]
For large \(T\) the large-target estimate in the attached oblique argument gives (3), in fact \(O(T^{-1/2})\). For \(T\) in a compact subinterval of \((0,\infty)\), \(x\) ranges in a compact set because \(|x-y_*|=T\). At any zero of \(Q_y\) the two real vectors \((x-y)/T,e\) are perpendicular and unit. Projected into a two-dimensional tangent plane, at least one has projection length at least \(1/\sqrt2\). A tangential coordinate derivative of \(\Re Q/T\) or \(\Im Q/T\) is therefore bounded away from zero on a neighborhood. Integration of \(|u|^{-1/2}\) in that coordinate is uniformly bounded there, also if the chosen real coordinate vanishes; a finite cover and the bound away from zeros prove the assertion on the compact parameter set.

Here the small \(T\) endpoint matters. A fixed compact smooth embedded surface has \(|\Gamma\cap B_r(x)|\le C r^2\) at all sufficiently small radii, uniformly in the center, by a finite family of graph charts. On \(|x-y|\ge2T\), \(|Q_y|\ge \frac34 |x-y|^2\), so the integral is uniformly bounded by this area bound and dyadic annuli. On \(|x-y|\le2T\) use coordinates \(Y=(y-x)/T\); in these coordinates the surface inside \(B_2(0)\) is covered by a bounded number of small graph rectangles with uniformly bounded metric and a uniform modulus of variation of their tangent planes, for all sufficiently small \(T\). For clarity, all their physical points lie within \(3T\) of the same contact point \(y_*\). The uniformly parametrized graph of the fixed embedded surface through \(y_*\) contains all those points for \(T\) small, and after rescaling it has bounded slopes and second derivatives on a fixed larger disk. One may cover a disk of fixed size by fixed smaller squares. Where the normalized quantity \(T^{-2}Q_y=(ie\,\operatorname{sgn}t-Y)^2\) is small, some tangential coordinate derivative of its real or imaginary part is bounded below in modulus by a universal positive constant up to graph metric constants, using the same projection observation. Small rectangles preserve this sign and lower bound, and the other derivative bounds are uniform. Integrating one coordinate and then the other bounds the normalized integral on the graph. The Jacobian and kernel prefactors contribute \(T^2/T=T\). This proves (3).

**A diameter estimate at the actual source contact.** Put \(D=\operatorname{diam}\Gamma\). Since \(Q_{y_*}=0\) and the complex vector \(z-y_*\) has Hermitian norm \(\sqrt{2}T\),
\[
 |Q_y(z)|=\bigl|-2(z-y_*)\cdot(y-y_*)+|y-y_*|^2\bigr|
            \ \le D^2+2\sqrt2 DT .
\]
In particular every sign of every root satisfies \(|\Im r_y|\le \sqrt{D^2+2\sqrt2 DT}\). Choosing the larger incident exponential in (2), (3) gives
\[
                k\left(\alpha T-\sqrt{D^2+2\sqrt2 DT}\right)
                   \le \log\!\big(C_\Gamma'(1+\|q\|_\infty)\big).               \tag{4}
\]
Multiplying the old far-target constants by frequency-dependent factors would not yield this estimate. It uses the actual finite contact and the same real source point \(y_*\) for the bound over the whole wall.

For the fixed smooth obstacle, \(\|q(\cdot;k,d)\|_\infty\le C_A e^{C_A k}\) for \(k\ge1\) uniformly in direction, including trapping. Indeed take a smooth spatial cutoff \(\chi=1\) near \(A\) with compact support. The total minus \((1-\chi)p\) is an outgoing field of zero Dirichlet trace with compact volume source given up to sign by \([\Delta,\chi]p\), of polynomial norm. Burq's cutoff exterior Dirichlet resolvent bound, Theorem 2, equation (0.5) and Remark 0.1, controls its local \(H^1\) norm by an exponential. Changing the sign convention for the radiation is harmless by conjugation. Fixed smooth boundary elliptic estimates applied to \(\Delta U=-k^2 U\), with nested cutoffs, give a fixed power of \(1+k\) times this norm as an \(H^4\) bound on a smaller collar. The trace theorem and Sobolev embedding on the two-dimensional compact wall bound the conormal in \(L^\infty\). On a compact positive band continuity of the exterior problem fills in bounded frequencies. [Burq, Acta Mathematica, Theorem 2](https://doi.org/10.1007/BF02392877).

Thus whenever \(k\ge1,\ \alpha\ge c_0>0\), (4) bounds \(T\) by a constant \(T_A(c_0)\) independent of frequency, incidence and unknown competitor: a linear function of \(T\) exceeds a fixed square root plus a fixed constant for large \(T\). Choose an orthonormal basis \(n_1,n_2,n_3\) with \(|n_i\cdot d|=1/\sqrt3\), by orthogonal invariance. For each of its six signed normals choose \(e\) along the normalized projection of \(d\) onto \(n^\perp\), so that \(\alpha=\sqrt{2/3}\). Every positive support gap in one of these directions is bounded by \(2T_A(\sqrt{2/3})\). The support inequalities in these orthonormal coordinates enclose each \(B\) in a ball of radius \(\sqrt3(\max_{\bar A}|x|+2T_A(\sqrt{2/3}))\) independent of the chosen frame.

At \(0<k\le1\) the physical conormals on the fixed reference are uniformly bounded. One direct justification is truncation on a large sphere: the outgoing spherical DtN has a continuous limit at zero (the decaying harmonic exterior map), with operator-norm continuity \(H^{1/2}\to H^{-1/2}\) by the spherical harmonic multipliers. Equivalently use the compact smooth combined-field equation whose kernels extend continuously to \(k=0\). The exterior decaying harmonic zero-Dirichlet problem is unique and the static truncated variational form is coercive (the gradient and the positive form of minus the harmonic exterior DtN control constants). Bounded inversion near zero and ordinary compact positive-band estimates, followed by the same fixed smooth-boundary estimates for the total, give the uniform conormal bound. The real single layer then has \(|s_A(x)|\le C_A/\operatorname{dist}(x,\Gamma)\), so no physical zero occurs outside a fixed large ball. If a candidate \(B\) protruded past that ball, its point of largest radius would be approached along a radial half-ray lying outside both obstacles in the unbounded common fluid, forcing the total of \(A\) to vanish there. This completes uniform confinement. Alternatively the established unrestricted fiber housing bound \(C_A(1+k)\) already covers this compact range.

Enlarge the resulting ball slightly. All closed representatives in one experiment fit strictly in this same housing. The attached original spectral-budget proof gives \(3(m-1)\le n_H(k^2)\) for \(m\) such representatives. Dirichlet monotonicity and comparison with a containing cube whose sine modes have an explicit integer-lattice count imply \(n_H(k^2)\le C_H(1+k)^3\). The volume of any union is bounded by the housing volume.

**Transverse penetration of the measured plane.** Apply (4) for \(e=d\), \(\alpha=1\). On every exterior contact producing a center \(b\in\mathcal C_A\), \(0<T\le T_A(1)\). Put \(\delta=\operatorname{dist}(b,K)>0\), so \(T\ge\delta\). For \(r_y=u+iv\) write \(R_y=|\pi_d(x-y)|\ge\delta\). The real and imaginary parts of the square-root equation give exactly
\[
          (T^2-v^2)(T^2+u^2)=T^2R_y^2 .
\]
This follows by using \(u^2-v^2=(d\cdot(x-y))^2+R_y^2-T^2\) and \(uv=t\,d\cdot(x-y)\). It holds for either sign and at a zero by continuity. Hence \(|v|\le T\). Also \(T^2+u^2\le T^2+D^2+2\sqrt2 DT\le C_A\). Consequently
\[
                     T-|v|=\frac{T^2R_y^2}{(T+|v|)(T^2+u^2)}
                                 \ge c_A T\delta^2\ge c_A\delta^3 .
\]
Select the growing longitudinal incident exponential in (2). With (3) this gives \(e^{c_A k\delta^3}\le C_A(1+\|q\|_\infty)\). All centers in \(\mathcal C_A\) therefore lie within the radius in (1) of \(K\). Filling is monotone under inclusion, which proves (1). The convex hull of a compact planar set contains its fill, and the support function of the closed \(\rho\)-neighborhood increases by exactly \(\rho\), yielding the support inequality.

Lafontaine, Spence and Wunsch give a polynomial cutoff-resolvent estimate outside a frequency set of prescribed arbitrarily small total measure for a fixed smooth Dirichlet obstacle. Their Theorem 1.1 applies in dimension three (see also Corollary 3.7 for the Dirichlet case). Apply it to the fixed cutoff enclosing the above forcing. The cutoff, obstacle and exceptional set depend on no incident direction, and the forcing bounds and elliptic estimates are uniform in \(d\). This yields \(C_{A,\epsilon}(1+k)^M\) for the physical conormal there, hence the claimed rate. [Lafontaine, Spence and Wunsch, CPAM](https://doi.org/10.1002/cpa.21932).

Finally if \(\rho_A(k_j,d_j)\to0\), rotate the varying transverse planes to the limiting one by rotations tending to the identity. The projections of the fixed compact material then converge in Hausdorff distance. Every compact subset of the unbounded complement of \(\pi_{d_0}\bar A\) is eventually outside the filled neighborhoods in (1): each of its points has a path of positive clearance to a circle enclosing all the sets, with an open tube around an initial neighborhood, and finitely many such neighborhoods cover the compactum. Together with compactness of all the \(B_j\) in one ball this proves the stated limit inclusion. It does not require limits of the walls to be smooth.

## Comparison with the existing arguments

The mathematical inputs about contact and spectral counts are enclosed below. The former high-frequency estimate for an unrestricted competitor was \(|x|\le C_A(1+k)\) with transverse size \(O_A(\sqrt{1+k})\); the volume and cardinality bounds were \(O_A(1+k)\) and \(O_A((1+k)^4)\). The analytic transverse-cap estimate controlled pressure on a lower obstacle using a fixed analytic upper reference and a supplied housing. Here the body with smaller transverse support is the fixed smooth reference, the other wall is arbitrary, and the entire filled planar inclusion retains nonconvex information. A rival contained inside the new housing and projected sets remains possible. The original CB question is open.



# Full supporting source — oblique-signed-contacts.md

# Oblique common zeros and the signed real-source contact for original CB pairs

## Statement

Let \(D\) be any original CB obstacle in \(\mathbb R^3\), let \(p(z)=\exp(ikd\cdot z)\) be its one prescribed unit plane, and let \(q=\partial_\nu U_D\) be its actual material-outward conormal on the entire wall \(\Gamma\). Use the outgoing convention \(U_D=p-S^+_\Gamma q\), with kernel \(e^{ikr}/(4\pi r)\). Write \(z=x+iv\), \(R=(|x|^2+|v|^2)^{1/2}\), \(L=z\cdot z\), and \(Q_y=(z-y)\cdot(z-y)\), using the complex bilinear dot product. If \(Q_y\ne0\) on the source, a continuous square-root family \(r_y^2=Q_y\) on \(\Gamma\) is called a lift. For any lift define the two fields
\[
 U^+(z)=p(z)-\frac1{4\pi}\int_\Gamma q(y)\frac{e^{ikr_y}}{r_y}\,dS,\qquad
 U^-(z)=p(z)^{-1}-\frac1{4\pi}\int_\Gamma \overline{q(y)}\frac{e^{-ikr_y}}{r_y}\,dS.
\]
They agree near the real fluid with the physical and reflected analytic germs on the positive lift. At any simultaneous zero on any lift with sufficiently large \(R\), constants depending on the fixed obstacle, origin, \(k,d,q\) give
\[
 |L|^{1/2}+|d\cdot v|\ \le C\,R/\log(2+R).                                      \tag{1}
\]
In particular the simultaneous zero targets with \(v=t e\), \(|d\cdot e|\ge c>0\), \(e\) any real unit vector, lie in a bounded set. The bound is uniform in those \(e\) and in the transverse base. Characteristic contacts are excluded only when evaluating a lift before taking limits.

Suppose now \(A,B\) have equal complete original far fields. Let \(h_D(n)=\sup_{\bar D}n\cdot x\), assume \(h_B(n)>h_A(n)\) for a real unit \(n\), and let \(e\perp n\) be any unit vector with \(d\cdot e\ne0\). Write \(\pi_e\) for orthogonal projection to \(e^\perp\). Choose \(h_A(n)<h<h_B(n)\). For **every** regular value \(b_0\in\pi_e B\) of \(\pi_e|_{\partial B}\) with \(b_0\cdot n>h\) for which the top point in direction \(e\) has nonzero physical \(q_B\), there is a contact at
\[
 b_*=b_0+Tn,\quad T>0,\qquad z_*=b_*+(s+it)e,\quad s,t\in\mathbb R,\ t\ne0.
\]
Such starting bases fill a nonempty open subset of the cap. The real characteristic circle
\[
 C_*=\{y:y\cdot e=s,\ |\pi_e y-b_*|=|t|\}
\]
meets \(\Gamma_A\), and its tangent line belongs to \(T_y\Gamma_A\) at each intersection. There is one limiting square-root family \(r_*(y)\) continuous locally on \(\Gamma_A\setminus C_*\) with \(r_*^2=Q_y(z_*)\), for which **both** equalities hold:
\[
 4\pi e^{ikd\cdot z_*}=\int_{\Gamma_A}q_A(y)\frac{e^{ikr_*(y)}}{r_*(y)}\,dS,\qquad
 4\pi e^{-ikd\cdot z_*}=\int_{\Gamma_A}\bar q_A(y)\frac{e^{-ikr_*(y)}}{r_*(y)}\,dS .       \tag{2}
\]
The integrals use surface measure, converge absolutely, and ignore the measure-zero contact circle. The statement covers crossing pairs and bounded hidden common fluid. It does not assume fields agree there. Every strictly nested pair has the stated support gaps in the outward order. For pairs without a support gap in a particular direction the contact assertion makes no inference in that direction.

## Proof

### The far-target product estimate

For any fixed compact smooth wall there are constants with
\[
   \int_\Gamma |Q_y|^{-1/2}\,dS_y\le C R^{-1/2}                                   \tag{3}
\]
for all large \(R\). For a sequence tending to infinity take a limiting normalized \(z/R=u+iw\). If its bilinear square is nonzero, \(Q_y\) has magnitude comparable to \(R^2\) uniformly. Otherwise \(u,w\) are nonzero orthogonal real vectors of equal lengths. On every real two-dimensional tangent plane to the source, at least one of \(u,w\) defines a nonzero linear functional. In finitely many fixed surface rectangles covering the wall, choose a source coordinate in which either \(\Re(Q_y/R)\) or \(\Im(Q_y/R)\) has derivative of fixed sign bounded away from zero, uniformly sufficiently far along this subsequence. The derivatives converge to those of the linear functions \(-2u\cdot y,-2w\cdot y\). They are also bounded above. For the chosen real component \(a\), change variable in that coordinate and use \(|Q_y/R|^{-1/2}\le |a|^{-1/2}\) and bounded integrals of the latter over real intervals of bounded length at arbitrary positions. This proves (3) by subsequence contradiction, including near characteristic targets.

For all \(y\), \(|Q_y-L|\le C_0 R\) for \(R\ge1\), increasing \(C_0>0\) if needed. Suppose first \(|L|>2C_0R\). In the disc \(|w-L|\le C_0R\), a chosen analytic square root has size comparable to \(\sqrt{|L|}\) and derivative bounded by \(C/\sqrt{|L|}\). Connectedness of the full wall makes any lift equal to this choice everywhere or to its negative everywhere. Thus the oscillation of \(\Im r_y\) over \(\Gamma\) is at most \(C R/\sqrt{|L|}\). At a common zero multiply the two bounds of the integrals in the definition. The product of the moduli of the two prescribed incident terms is exactly one. It follows that
\[
                  1\le C |L|^{-1}\exp(CR/\sqrt{|L|}).                              \tag{4}
\]
Since \(|L|>2C_0R\), \(\log(|L|/C)\ge c_0\log(2+R)\) for all sufficiently large \(R\). Taking logs proves the bound for \(\sqrt{|L|}\) in (1). In the other case it is at most \(\sqrt{2C_0R}\), which obeys the same conclusion. Equation (3), applied to the incident term of larger modulus in the two equalities, then gives
\[
  e^{k|d\cdot v|}\le C R^{-1/2}\exp\!\left(k\sqrt{|L|+C_0 R}\right).
\]
This proves (1). If \(R\) tends to infinity along such zeros, \(L/R^2\to0\), so \(|x|/R\) and \(|v|/R\) both tend to \(1/\sqrt2\). This contradicts the remaining bound in (1) when \(|d\cdot v|\ge c|v|\). It also excludes large real targets. No frequency variation is used.

### A cap in the unbounded common exterior

Fix \(e,n,h\) as stated. On every line \(b+\mathbb R e\) with \(b\cdot n>h\), material \(A\) is absent. For \(b\in\pi_e B\) a regular value of the compact wall projection, its top boundary point is transverse to \(e\), and its upward ray goes to infinity outside both materials. The top sheet is a smooth local graph: regular fibres are finite, the projection is locally invertible at their points, and compactness excludes additional sheets near that fibre. The upper side is in the unbounded common exterior. This cap in \(\pi_e B\) has nonempty interior by \(h_B(n)>h\) and openness of \(B\). Sard's theorem and compactness of the set of critical values give a nonempty open set of regular values there. On an open top graph the conormal cannot vanish identically; zero Cauchy data would force the physical exterior total field to vanish, contradicting its incident wave and radiation condition. Hence the eligible starting set is open and nonempty.

Rellich and unique continuation give equality on the upper side of the top graph. The true \(U_A\) is analytic through it, and its trace on the graph vanishes. At an eligible base \(b_0\), \(\partial_e U_A=(e\cdot\nu_B)q_B\ne0\). The graph is real analytic there by the real implicit function theorem for a suitable real component of \(U_A\). On the complex plane \(z=b_0+\zeta n+\lambda e\) its real restriction to \(b=b_0+\zeta n\) thus supplies a common holomorphic curve germ for the actual outgoing and reflected fields. Its \(\zeta\)-projection is nonconstant.

### A contact on every indicated ray

Take the open component where every \(Q_y\) on \(\Gamma_A\) is nonzero, through the starting target, in this complex two-plane. The continuation of the positive roots is on a one- or two-sheeted cover. Local lifts follow by the square-root series uniformly on the compact source, and at one target two lifts differ only by a common sign on the connected wall. The two integrals are holomorphic on this cover. The irreducible component \(Z\) of their simultaneous zero set through the indicated germ is a closed analytic curve there, since one field has nonzero \(\lambda\)-derivative at the starting point. Projection to \(\zeta\) is open on \(Z\) by normalization and the open mapping theorem. No branch can be locally constant for this projection on an irreducible nonvertical curve. By (1) the interval issuing from zero along the positive real ray in that projection has a finite right endpoint \(T>0\), and all \(\lambda\)'s over its real points are bounded. Take a sequence \(\zeta_j\uparrow T\), with corresponding lifts in \(Z\), and extract a convergent subsequence of \(\lambda_j\). In the absence of a real-source zero at the limiting target an evenly covered neighborhood and closedness give a point of \(Z\) over \(T\); openness would extend the interval. Thus at least one \(Q_y(z_*)=0\).

The real and imaginary parts yield \(C_*\) as in the statement; \(t\ne0\) since \(b_*\cdot n>h_A(n)\). A transverse intersection between \(C_*\) and the source would give rank two for \(d_y(\Re Q_y,\Im Q_y)\) restricted to the wall and hence a real-source zero for every nearby complex target by the real implicit function theorem. The preceding targets are source-free. Thus every intersection is tangent.

It remains to retain the signs and phases at this limit. On each sufficiently small connected precompact rectangle in \(\Gamma_A\setminus C_*\), a fixed nonvanishing local root at \(z_*\) extends to nearby targets. Relative to that choice each preceding lift has a constant sign there. A countable cover of such rectangles and diagonal extraction give simultaneous locally uniform convergence to a continuous root on their union, with consistent values on intersections. At every source zero at \(z_*\), the ambient real differentials of \(\Re Q_y,\Im Q_y\) are independent: the two vectors \(x_*-y,v_*\) are perpendicular and have the same nonzero length. As in (3) one real source-coordinate derivative of one component is bounded away from zero on each of finitely many small rectangles near the contact set. Away from it use ordinary uniform bounds. Fix \(1<p_0<2\). Changing a coordinate and integrating \(|a|^{-p_0/2}\) yields a uniform \(L^{p_0}(\Gamma_A)\) bound for \(|Q_y|^{-1/2}\) at nearby targets. The exponential factors are uniformly bounded there. A circle has zero two-dimensional surface measure on a smooth wall. Uniform integrability and the pointwise limit off that circle now give convergence of **both** complex source integrals on the very same subsequence, proving (2). No regularity of \(q_A\) across a complexified source was assumed.


# Full supporting source — transverse-source-cone-contacts-for-nested-walls.md

# Nonreal source-cone contacts forced by every strictly enclosing zero wall of a true plane

## Statement

For one original smooth sound-soft obstacle \(A\) at arbitrary fixed \(k>0,d\in S^2\), let \(\Gamma=\partial A\), \(q=\partial_{\nu_A}U_A\), \(p=e^{ikd\cdot x}\) and \(Q_y(z)=(z-y)\cdot(z-y)\) with bilinear dot. For any \(z=x+iv\) avoiding all \(Q_y=0,\ y\in\Gamma\), and any continuous choice \(r_y^2=Q_y(z)\) on the connected source wall, form the two continued layers
\[
 L_+(z)=e^{ikd\cdot z}-\int_\Gamma {e^{ik r_y}q(y)\over4\pi r_y}\,dS_y,\qquad
 L_-(z)=e^{-ikd\cdot z}-\int_\Gamma {e^{-ik r_y}\overline{q(y)}\over4\pi r_y}\,dS_y .  \tag{1}
\]
At the real positive branch these are the actual total and its conjugate continuation. At every simultaneous zero on any such sheet,
\[
    k(|v|-|d\cdot v|)\ \ge\ \tfrac12\log(1+|v|)-C_A .              \tag{2}
\]
For \(v\) parallel to \(d\) all these simultaneous zeros, including both signs of the roots, are contained in a single fixed compact set of \(z\). Constants may depend on this physical experiment; no analyticity of \(\Gamma\) is required.

Suppose an original \(B\) with \(\bar A\Subset B\) produces exactly the same full complex far field for the very same unit plane. Fix **any** transverse unit \(e\perp d\). Write \(h_A(e),h_B(e)\) for the solid support heights. For every \(h_A(e)<h<h_B(e)\), there must exist a *nonreal* \(z_*=b_*+(s_*+it_*)d\), \(b_*\perp d,\ b_*\cdot e>h\), with \(0<|t_*|\) bounded by the above compactness, such that
\[
 \{y\in\Gamma:\ y\cdot d=s_*,\quad |y-(y\cdot d)d-b_*|=|t_*|\}\ne\varnothing . \tag{3}
\]
In particular \(|t_*|\ge h-h_A(e)\). The two equalities \(L_+(z_*)=L_-(z_*)=0\) still hold as absolutely convergent integrals for limiting root signs on the complement in \(\Gamma\) of this characteristic circle. The *same* limiting signs are used in the two equalities. These contacts are limits of simultaneous zeros on the holomorphic source-root cover; so a circle intersecting \(\Gamma\) without the two integral conditions is insufficient. A strict nesting cannot admit a continuation free of such obstructions on the indicated exterior projection half-plane. This is a necessary test in the original geometry, and does not exclude all possible contacts or settle the unrestricted conjecture.

## Proof

The physical formulas follow from the outgoing representation of the zero-extended total and conjugating on the real positive branch. Off all source cones the two square root signs, when available continuously over \(\Gamma\), give a holomorphic two-sheeted covering over the open base where they exist. Indeed nearby \(Q_y(z')/Q_y(z)\) are uniformly close to one on the compact wall and have the unique roots close to one. If a continuous root exists there are exactly two by connectedness. Existence or failure is locally constant within the cone-free base. The integrals are holomorphic on this cover by uniform separation from zero.

**A uniform absolute majorant at large imaginary part.** For a fixed compact smooth embedded wall there is a constant \(C\) with
\[
       \sup_x\int_\Gamma |Q_y(x+iv)|^{-1/2}\,dS_y\le C |v|^{-1/2}
                                          \quad(|v|\ge T_0).          \tag{4}
\]
The singular kernel at a circle is integrable. Here are details uniform in \(x\) and the direction of \(v\). Write \(T=|v|\). Where \(|Q_y|\ge cT^2\) the integrated bound is \(C/T\). Where \(|Q_y|<cT^2\), take a sufficiently small fixed \(c>0\). The vectors \(u=(x-y)/T\) and \(w=v/T\) there have lengths comparable to one and satisfy \(|u\cdot w|\le c/2\), since \(\Re Q=|x-y|^2-T^2,\ \Im Q=2(x-y)\cdot v\). At least one of their projections onto the two-dimensional tangent plane of \(\Gamma\) has length bounded below by a fixed positive number. Use a finite cover by small fixed smooth parametrized patches, with bounded derivative and inverse tangent metric, and a smaller cover by rectangular chart boxes. Choose each patch sufficiently small that its coordinate tangents change by a fixed small amount. If the small-\(Q\) region meets a box, one coordinate derivative of either \(\Re Q/T\) or \(\Im Q/T\) has fixed sign and is bounded away from zero throughout that box, by the above projection at one meeting point, bounded chart distortion and \(|(x-y')/T-u|\le \operatorname{diam}\Gamma/T\) for large \(T\). The same derivative is uniformly bounded above. Along a fixed coordinate line the range of this chosen real component thus has bounded length (its center may vary). Integrating its inverse absolute square root on this interval is uniformly bounded, also when the interval contains zero. Since \(|Q/T|\) dominates that component, integrating along the other coordinate and summing the finitely many boxes proves (4). The same local argument at bounded parameters with \(v\ne0,\ Q_y=0\), taking small boxes about the circle intersections and a positive lower bound on \(|v|\), gives locally uniform integrability even for \(|Q_y|^{-p/2}\) for each fixed \(1<p<2\). Away from those boxes use continuity and compactness.

For any branch of the square root one has \(|\Im r_y|\le|v|\), by squaring the formula for the imaginary part of a square root and using \(|Q_y|\le|x-y|^2+|v|^2\). Thus when (1) both vanish, choose the sign whose plane modulus is \(e^{k|d\cdot v|}\). Its layer modulus is at most \(C\|q\|_\infty e^{k|v|}/\sqrt{|v|}\) for \(|v|\ge T_0\), proving (2) after enlarging \(C_A\). For \(v\parallel d\) the imaginary part is now bounded; as \(|x|\to\infty\) the kernel denominator grows uniformly and both exponential moduli stay bounded, whereas the larger plane modulus is at least one. This proves compactness on all real-transverse fibers. No continuation through the complete source wall is used.

**An obstruction in every exterior height strip.** Put \(D=\{b\in d^\perp:b\cdot e>h\}\), a connected real half-plane. The set of possible sheets in (1) includes the positive real sheet at all \(b+s d,\ b\in D\), since these lines miss \(\bar A\). Let \(Y\subset D\) consist of the real transverse coordinates \(b\) of all simultaneous zeros above \(z=b+\lambda d\) on the cone-free root cover, where \(\lambda\) is complex. This set has nonempty interior. Indeed there is a point in the material of \(B\) with transverse height greater than \(h\); its projection has an open neighborhood in the projection of \(B\), within \(D\). Choose there a regular value of the smooth projection \(\partial B\to d^\perp\) by Sard's theorem (the boundary of a bounded open body is encountered on the line). A neighboring open set of projected wall points gives actual real simultaneous zeros, since \(U_A\) vanishes on all of \(\partial B\) by equality of the single far fields and strict nesting. All these real points use the physical positive root.

Suppose for contradiction that no sequence of simultaneous zeros with \(b_j\in D\), \(b_j\to b_*\in D\), hits a source cone in the limit. By the compactness on longitudinal fibers, every such sequence has a convergent target subsequence, and the assumption makes its limit cone free. Root choices, of which there are only two locally, then converge after extraction as well. In particular \(Y\) is closed relative to \(D\). For each fixed \(b_0\in D\) the simultaneous zeros on its complex longitudinal fiber form a compact complex analytic set on the root cover of an open subset of the \(\lambda\)-plane. It must be finite: otherwise an accumulation would give an entire open component in the common set by one-variable analyticity, but a compact complex analytic curve cannot have the nonconstant holomorphic local coordinate \(\lambda\) (equivalently apply its maximum modulus principle). This includes the possibility of an empty fiber.

Near a nonempty finite fiber the projection has a local finite analytic description, also for real \(b\). Around each lift choose a small isolating \(\lambda\)-disk in a cone-free product neighborhood over complex transverse parameters. At least one of the two functions is not identically zero on the central disk and has an isolated zero there. Weierstrass preparation or a finite contour factorization gives a monic polynomial in \(\lambda\) representing its nearby zeros in that disk. Divide the other holomorphic function by that polynomial and take the resultant with the polynomial remainder. The vanishing of this one holomorphic function of the two complex transverse coordinates describes the projected common zeros on that neighborhood, including the case of identically zero resultant. Shrink if necessary so that all polynomial roots remain in the disk. An empty central fiber has a real neighborhood with empty projection by the compactness argument. Near a nonempty fiber no further common zeros can occur for real \(b\) outside the finitely many selected neighborhoods, again by compactness and local lifting. Thus \(Y\) is locally on the real plane a finite union of complex-holomorphic zero loci restricted to real arguments. If a point is in the closure of its interior, the product of the finitely many defining functions vanishes on a real open subset of a connected neighborhood; the real analytic identity theorem makes the entire neighborhood part of \(Y\). The interior of \(Y\) is therefore closed as well as open relative to \(D\). Since it is nonempty, it would fill this unbounded half-plane, contrary to the boundedness from (2) and (4).

There must consequently be a sequence of simultaneous zeros converging over some \(b_*\in D\) to a cone contact in that fiber. It cannot be a real target since the half-plane's longitudinal lines miss \(\Gamma\). The real and imaginary parts of \(Q_y=0\) give exactly (3), and taking the transverse \(e\)-projection gives the claimed lower bound on \(|t_*|\). Outside the contact circle, along the chosen subsequence the square roots converge locally uniformly in \(y\) after further extraction: fix a base point in each component of the relatively open surface complement of the circle (there are at most countably many), select converging signs there by diagonalization and continue along compact paths in that component using the nonvanishing of the limiting \(Q_y\). This also rules out incompatible signs around any closed path there, as the approximating roots were single-valued on the real wall. The exceptional circle has surface measure zero. The locally uniform \(L^p\) bound above, \(1<p<2\), and bounded exponentials at the finite target give uniform integrability. Passing to the limit in the two zero equations (1) by Vitali convergence establishes both absolutely convergent contact conditions.


# Full supporting source — all-competitor-projections-and-exterior-circle-contacts.md

# Projected silhouettes of every exact competitor are screened by exterior tangent characteristic circles

## Statement

Let \(A\) be any original three-dimensional obstacle, with its actual plane-wave density \(q=\partial_{\nu_A}U_A\) for the specified \(k,d\). Denote the solid transverse projection by \(K=\pi_d\bar A\subset d^\perp\). At \(z=b+(s+it)d\), \(b\in d^\perp,\ t\ne0\), put \(C_z=\{y:y\cdot d=s,\ |\pi_d y-b|=|t|\}\). Call \(b\notin K\) a contact center if the following three tests hold for some such \(z\).

1. \(C_z\) meets \(\partial A\), is disjoint from the open material \(A\), and at every meeting point its tangent line belongs to \(T_y\partial A\).
2. The two absolutely convergent equations (1) of the [source-cone proof](transverse-source-cone-contacts-for-nested-walls.md) hold for limits of one continuous square root on \(\partial A\), with the same signs in the two kernels. More precisely, there exist \(z_j=b_j+(s_j+it_j)d\to z\) with \(b_j\) real, missing all the source cones, for which the circles (or their point limits at \(t_j=0\)) are in the own exterior of \(A\), and both continued totals on some continuous root sheets vanish.
3. These equations use the physical density of \(A\) and the two opposite plane exponentials, even when the limiting root is not the positive real sheet.

Write \(H_A\) for the set of these centers. Then \(D_A=K\cup H_A\) is compact. Let \(\operatorname{fill}(D_A)\) be the compact planar set obtained by adjoining all bounded components of its complement. For **every** original \(B\) with exactly the same single far field, including intersecting or partially overlapping bodies,
\[
                       \pi_d\bar B\ \subset\ \operatorname{fill}(D_A).          \tag{1}
\]
The conclusion is also true after interchanging \(A,B\). For any affine transverse ray \(b(\tau)=w+\tau e\), \(|e|=1\), suppose \(\tau>a\) is disjoint from \(K\) and that an open subinterval in \((a,\infty)\) lies in \(\pi_d B\). Then there is a contact center on that ray at a parameter \(\tau\ge\sup\{\sigma>a:b(\sigma)\in\pi_d B\}\). Every point of such a circle lies in the closed own exterior, and its radius is at least \(\operatorname{dist}(b(\tau),K)\). This gives a necessary condition on the projected outlines of all actual competitors. It allows nonempty sets of tangent contacts.

## Proof

Use the compact bound for all cone-free longitudinal simultaneous zeros, the uniform local \(L^p\) majorant for their layer kernels at every nonreal finite contact, and the two-root holomorphic cover proved in the [source-cone proof](transverse-source-cone-contacts-for-nested-walls.md). On the real base \((b,s,t)\) keep only those cone-free points whose circle is wholly in the own exterior. At \(t=0\) interpret the circle as its center \(b+sd\). A cone-free circle is connected and disjoint from the compact separating smooth wall, so it lies on one side. For fixed parameters with positive distance from the wall which side occurs is locally constant, also at a point circle. Thus this restriction is both open and closed relative to the cone-free real base.

Let \(E\) be the collection of all cone-free simultaneous zero lifts on this restricted base with \(b\notin K\), and use their projected triples \((b,s,t)\) for taking limits. All their triples lie in a fixed compact ball. A limit with \(b\notin K\) hitting a source cone necessarily has \(t\ne0\). Its circle is in the closed exterior by uniform circle convergence. In a smooth local defining function for \(\partial A\) positive on the exterior, the function on the limiting circle has a minimum at every intersection. The circle tangent consequently belongs to the boundary tangent plane at every intersection. Convergence of the common limiting square root signs away from the intersection circle, uniform integrability, and passage to the two integrals are exactly as in the source-cone proof. Conversely the definition of contact center uses just such limits (eventually \(b_j\notin K\)). Hence \(H_A\) is the transverse projection of the part of the compact closure of these triples supported on the closed source-cone incidence, restricted to \(b\notin K\). This proves boundedness and closedness relative to the complement of \(K\), and compactness of \(D_A\).

Let \(O\) be the unbounded connected component of the complement of \(D_A\). In \(O\), the transverse image \(Y\) of \(E\) has locally proper fibers: for any convergent sequence of base values in \(O\), simultaneous-zero lifts have convergent subsequences whenever they exist, and a limit cannot be a cone contact by definition. At a cone-free limit choose the one local sheet after a subsequence. The exterior-circle property persists. Each fiber is finite. In fact it is a compact analytic set on an open part of a covering of the complex longitudinal plane; a positive-dimensional component would contradict the maximum principle for the nonconstant holomorphic coordinate \(\lambda=s+it\). The exterior-circle selection is locally constant on this complex plane considered as a real two-manifold, so entails no cut inside any such component.

As a consequence \(Y\) is a closed locally real-analytic subset of \(O\). For clarity, near a nonempty fiber choose pairwise disjoint small disks at its finitely many lifts. On each disk at least one of the two holomorphic totals has an isolated zero at the central fiber point; otherwise both vanish on an entire local component. Prepare that function as a monic polynomial in the longitudinal coordinate, divide the other by it, and take their resultant in the complexified transverse coordinates. Its zero set gives exactly the existence of a common root on that disk, shrinking the base as needed. Properness precludes additional roots and exterior-circle membership persists throughout the chosen real neighborhoods. The union is locally the zero set of a finite product of the resultants, restricted to real transverse coordinates. Empty fibers have an open root-free neighborhood. A closed locally analytic set with interior in a connected real domain must be the entire domain: apply the identity theorem near each accumulation point of its interior. Here \(Y\) has bounded extent and \(O\) is unbounded, so \(Y\) has empty interior.

If \(\pi_d B\) met \(O\), their intersection would contain an open set by openness of the linear projection. For every center in that open set, the line through it in direction \(d\) misses \(\bar A\) and meets the open solid \(B\). Coming from \(+\infty\), the uppermost intersection with \(\bar B\) is approached by a straight free half-line in the unbounded common exterior. Equality of the far fields gives equality of the two totals there by Rellich and continuation. Continuity up to the wall yields \(U_A=0\) at this uppermost point. The point is also a zero for its conjugate using the real positive sheet, and its point circle is exterior to \(A\). Thus the open set would lie in \(Y\), a contradiction. Taking the closure gives (1) because \(\pi_d\bar B=\overline{\pi_d B}\).

For the ray assertion, set \(M=\sup\{\sigma>a:b(\sigma)\in\pi_d B\}\); this is finite and \(M>a\). For each sufficiently small \(\epsilon>0\), the half-ray \(\tau>M-\epsilon\) contains an open subinterval in \(\pi_d B\). If it contained no contact center, repeat the preceding local properness and resultant argument restricted to the single real analytic parameter \(\tau\). The root image would contain an interval and hence the entire half-ray, contrary to boundedness of the triples. Thus there are centers with \(\tau>M-\epsilon\); compactness and \(b(\tau)\notin K\) for \(\tau\ge M\) give a limiting center with \(\tau\ge M\). At a touching point \(y\in\partial A\), the circle radius is \(|\pi_d y-b|\ge\operatorname{dist}(b,K)\). No part of this ray argument assumes analytic obstacle boundaries.


# Full supporting source — spectral-budget-of-the-entire-single-column-fiber-v2.md

# A spectral bound linear in the number of distinct realizers of one full column

## Statement

Fix \(k>0,d\in S^2\) and the single coefficient-one plane \(p=e^{ikd\cdot x}\). Consider every original smooth three-dimensional sound-soft CB material giving a specified attainable complete complex far field, with connected material, connected full one-sided compact smooth wall, connected own exterior, and arbitrary topology. Let \(H\) be any fixed bounded connected smooth open housing with connected exterior. Write \(n_H(k^2)\) for the number of its Dirichlet eigenvalues strictly below \(k^2\), counted with multiplicity. If \(m\) distinct realizers have closures in \(\bar H\), then
\[
           3(m-1)\ \le\ n_H(k^2),\qquad
           (m-1)\frac{8\pi^4}{3 k^3}\ \le\ |H|-\min_{1\le i\le m}|D_i|.       \tag{1}
\]
In particular every entire data fiber in \(H\) has at most \(1+\lfloor n_H(k^2)/3\rfloor\) original members, regardless of hidden common fluid or possible intersections. For example at \(k^2\le\lambda_6(H)\) it has at most two. A housing ball for the unrestricted fiber can be specified from the single far field: any radius beyond which the exterior spherical outgoing expansion determined by the data converges locally smoothly and its scattered value has modulus strictly less than one throughout the open exterior ball suffices. Such radii exist. Thus (1) gives a finite bound directly from a single attainable column. On each bounded frequency interval the fiber sizes of all experiments of any fixed original body are bounded uniformly also over direction.

There is a more local form. For any finite family choose a direction \(e\), arbitrarily close to any preassigned support direction, for which their support heights are all distinct. Number them in increasing order, and anchor at \(D_1\). In its true exterior the measured physical field \(U_1\) then has at least \(m-1\) different bounded connected components of \(\{U_1\ne0\}\). One can select disjoint bounded open connected sets \(W_2,\ldots,W_m\subset H\setminus\bar D_1\), each meeting the material added at its step and each supporting two independent real physical Dirichlet eigenfunctions at \(k^2\), as well as a strictly lower ground mode. The volume in (1) can be replaced by \(|H|-|D_1|\) for each such order. For any fixed anchor and almost every \(e\), the number of other realizers whose support height strictly exceeds its own in direction \(e\) is at most the number of its bounded nonzero fluid components. These cardinality bounds allow an isolated pair.

## Proof

We use the exposed contact result of C033 and the original Pharos proof: distinct matching CB materials cannot share a point on the boundary of their unbounded common fluid with the same outward unit normal. The scope includes crossing walls and bounded components of any other overlap. Recall its local argument. At co-oriented contact write both walls as smooth graphs with upper exterior. The connected local epigraph above the maximum meets the unbounded common fluid there, so it lies in that component. If a strict graph separation has an open set accumulating at the contact, the lower body's nonzero real Dirichlet field vanishes also on the upper graph there. A smooth extension through the lower graph factors as its signed vertical distance times a smooth function. This latter function restricted to the upper graph has all jets zero at the contact, by continuity from the open set. Formal substitution therefore gives a repeated linear tangent-plane factor for the first nonzero homogeneous boundary Taylor term. That term exists by the boundary finite-order result in C033 and is harmonic by the equation. A harmonic polynomial divisible by the square of a real linear form is zero, by zero Cauchy data and the elementary normal Taylor recursion. Either possible strict separation gives this contradiction. Local identical co-oriented accessible wall germs form an open and closed set of either connected wall: at a limit point their normals still agree and the upper epigraph still meets the given common fluid. The same local argument applies. Hence such a contact forces equality of the complete walls and bounded materials. [C033, complete source and boundary finite-order proof](https://github.com/ddd99-debug/single-far-field-root/blob/b745d6a2764287594f39b27269f88a81f9a5359c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md), [Pharos actual-pair proof](upstream-rethlas/agents/generation/data/cb3d/original.refs/27_Pharos_original_NX_full.md)

For a compact closure \(D\) write \(h_D(e)=\max_{\bar D} e\cdot x\). These functions are Lipschitz on \(S^2\). At a point of differentiability the supporting point is unique and is \(h_D(e)e+\nabla_{S^2}h_D(e)\). Indeed each maximizing point supplies the same directional supporting inequality; taking its derivatives in both signs identifies its two tangential coordinates, and its height fixes the third. If two heights coincide on a positive-area set then at a density point where both are differentiable their tangential gradients agree: the differential of a Lipschitz difference vanishes at differentiability points of density one in its zero set, as follows from the derivative definition on cones of positive density. The two materials would then have the same maximizing point, necessarily a wall point with outward normal \(e\) on both surfaces. Its outward ray approaches from the unbounded common fluid. This is the forbidden contact. Thus equal heights occur on a null set for each distinct pair. Outside their finite union we may order the entire family by strict increasing height; the support direction need not coincide with the incident direction.

Write \(E_j\) for the unbounded component of \(\bigcap_{i=1}^j G_{D_i}\). These are open and nested with \(E_1=G_{D_1}\). On \(E_j\), all the first \(j\) actual fields equal \(U_1\), by Rellich and continuation from infinity in that open set. Every boundary point of \(E_j\) belongs to the wall of at least one of those bodies: it is not in any material interior and a ball entirely in their common fluid meeting \(E_j\) lies in \(E_j\). Hence \(U_1\) tends to zero from within \(E_j\) at its whole boundary, by comparison with the appropriate true Dirichlet field. We never identify fields across a bounded joint-fluid chamber.

For \(j\ge2\) set \(L_j=E_{j-1}\setminus\overline{E_j}\). These are disjoint bounded open sets. The common exterior of the housing, \(\mathbb R^3\setminus\bar H\), is connected, unbounded and contained in every \(E_j\). Thus \(L_j\subset H\setminus\bar D_1\), using regular openness of the smooth housing. The cap of \(D_j\) strictly above the maximum height of all earlier bodies has nonempty interior. Its upward rays avoid the earlier bodies, so it lies in \(E_{j-1}\); being interior to \(D_j\), it is disjoint from \(\overline{E_j}\). Choose one component \(W_j\) of \(L_j\) meeting that cap. If \(x\in\partial W_j\) is in \(\partial E_{j-1}\), then \(U_1\) tends to zero from \(W_j\) by the preceding boundary fact. Otherwise \(x\in E_{j-1}\cap\partial E_j\), where the same fact from \(E_j\) makes the value zero by interior continuity of \(U_1\) on \(E_{j-1}\). We used here that connected components of an open set in Euclidean space are open and relatively closed, and the boundary of a difference \(E_{j-1}\setminus\bar E_j\) in \(E_{j-1}\) lies in \(\partial E_j\).

The nonzero set of \(U_1\) in \(W_j\) is nonempty by unique continuation. It has a point in a connected component of \(\{U_1\ne0\}\subset G_{D_1}\) that cannot exit \(W_j\), because any path in that nonzero set leaving \(W_j\) would meet its zero boundary within \(G_{D_1}\). Thus different \(j\) give different bounded nonzero components. The argument applies with any specified anchor first if only those with larger support height are subsequently listed.

Both real physical phases restricted to \(W_j\) belong to \(H^1_0(W_j)\). They and their gradients are bounded on this compact housing on the fluid side up to the fixed smooth anchor wall. For a real phase \(v\), truncate its positive and negative parts at levels \(\pm\epsilon\); the resulting functions have compact support in \(W_j\) by the full continuous zero limit on its boundary. Smooth interior approximation followed by \(\epsilon\downarrow0\) gives the claim, using that the gradient of a Sobolev function vanishes almost everywhere on its zero level. They solve the Dirichlet eigen-equation there by the local equation and this density. They are real-linearly independent: otherwise a nontrivial \(\Re(\zeta U_1)\) vanishes on an open set, hence throughout the connected own exterior, contradicting the plane-plus-decaying-wave behavior at infinity. The connected bounded open set \(W_j\) has a simple first Dirichlet eigenvalue, strictly below \(k^2\) by this independence and ground-state simplicity. Its real positive normalized ground state and the two real phases give a three-dimensional real space of Rayleigh quotients at most \(k^2\).

Extending by zero and taking the direct sum over the disjoint \(W_j\) gives a \(3(m-1)\)-dimensional subspace in \(H^1_0(H)\) with this Rayleigh bound. The forms on different components are orthogonal, including if their closures touch, by zero extension and the zero-level gradient property. Every vector vanishes throughout the nonempty open \(D_1\). If \(n_H(k^2)<3(m-1)\), some nonzero vector in this sum is orthogonal to all lower eigenmodes of \(H\). Its Rayleigh quotient forces it into the \(k^2\) eigenspace of \(H\) by spectral expansion. It would vanish on \(D_1\subset H\), violating interior unique continuation in the connected \(H\). This proves the strict-count version of (1).

Any nontrivial real physical phase on \(W_j\) changes sign by orthogonality to its positive ground state. Testing the equation with each sign part gives eigenvalue Rayleigh quotient \(k^2\) on that sign set, with zero-trace membership again by truncations. The Faber–Krahn inequality makes each sign set at least the volume of a ball of radius \(\pi/k\), since its first Dirichlet eigenvalue is at most \(k^2\). Summing the two sign volumes over the disjoint \(W_j\)'s proves the second bound. All bounds apply to arbitrary finite subfamilies, hence give unconditional cardinal bounds without presupposing C023 finiteness.

Finally, the coefficients of the outgoing spherical Hankel expansion about the chosen origin are fixed by the measured real-sphere angular coefficients. For a true attainable column the series equals the physical scattered field outside a sufficiently large ball, where it has modulus smaller than one. If any other realizer exceeded a proposed data-derived radius with the stated convergence and strict bound, approach its largest-radius point from larger radii. In the exterior of that outer sphere the reconstructed scattered wave equals the true one by Rellich (equivalently by the outgoing radial coefficients), and its continuation to the point is continuous. There the Dirichlet trace requires modulus one, a contradiction. Thus the open-ball estimate indeed puts all closures in the closed housing. Uniformity for a fixed \(A\) and \(0<k\le K\) also follows without an inverse series test: the verified fixed-template all-directions enclosure bounds the radii of all its possible competitors by \(C_A(1+K)\), even with trapping. Insert this fixed ball and the count below \(K^2\) in (1). [C023, full qualitative finiteness and physical zero-component proof](https://github.com/ddd99-debug/single-far-field-root/blob/1bc1f1b5c3f710a6e8e904b095733426ce0031ef/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/P.md), [fixed-reference enclosure](trapping-templates-and-single-column-transverse-extent.md)


# Full supporting source — 27_Pharos_original_NX_full.md

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
