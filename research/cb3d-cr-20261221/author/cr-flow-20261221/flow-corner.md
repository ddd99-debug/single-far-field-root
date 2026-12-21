# A necessary condition on the buried arm alone, with infinite rank in every open patch

Author proof for CR VI. In the one-room mirror geometry one can let the envelope move without any prior restriction on the new exposed shape. The true field of the intersection material has a reentrant-edge coefficient which that release cannot change. At any buried arm, the coefficients have arbitrarily many independent real differentials under changes supported in an arbitrary prescribed open patch of the buried face. This yields an open dense exclusion of buried arms even against **all** smooth exposed continuations in the model. On a controlled family a nonzero coefficient also bounds the actual pressure objective from below. The exceptional buried arms remain candidates, with further conditions unproved.

## F1. Precise setup and assertions

Use the one-room mirror geometry of G1 in the two-sided trace proof, with true incident \(e^{iz}\), model frequency one and \(B=MA\), \(M(x,y,z)=(-x,y,z)\). Use \(D=A\cap B\), its exterior \(G_D\) and its actual Dirichlet total \(Y\) of K1 in the intersection proof. In particular \(\partial D=I\cup MI\cup\Gamma\), \(G_D=G_A\cup G_B\) is connected and has angle \(\alpha=3\pi/2\) at the smooth closed seam. The only condition on the exposed continuation of \(I\) is that the resulting materials retain the stated geometry, including their true smooth joining and all the physical conditions. The assignment of the two buried sides is fixed. Thus \(I,MI,\Gamma\) determine \(D\). For example this follows from the separation by the prescribed two faces and their interior sides, since every component of their complement meets one of those faces locally and the unbounded component is exterior.

Take local signed distances to the smooth extensions of the two crossing walls, together with the arclength \(\theta\) of the nearest point on \(\Gamma\). The distance pair has polar coordinates \((r,\varphi)\) oriented so the exterior occupies \(0<\varphi<\alpha\), the two open buried faces lying at its endpoints. These coordinates are smooth and orthonormal to first order at \(r=0\) in Cartesian transverse variables. They exist in one uniform tube by the orthogonal crossing and compactness. Take mirror-related extensions, so \(M\) sends \(\varphi\) to \(\alpha-\varphi\) and leaves \(r,\theta\) fixed. Angles \(\pi/2\) and \(\pi\) represent the two exposed faces when using the actual smooth physical walls as the extensions. Put
\[
             \nu=\pi/\alpha=2/3,\qquad t=-\log r .
\]
For any smooth complex test \(\psi(\theta)\), define \(a_\psi(Y)\) by the asymptotic formula
\[
      \int_\Gamma \psi(\theta)Y(t,\varphi,\theta)\,d\theta
           =a_\psi(Y)e^{-\nu t}\sin(\nu\varphi)
                   + e^{-\gamma t} R_\psi(t,\varphi),\qquad
      R_\psi\in H^1((T,\infty)\times(0,\alpha)),                        \tag{F1}
\]
where \(\nu<\gamma<1\) is arbitrary and \(T\) is fixed sufficiently large. The product is bilinear. The measure \(d\theta\) is arclength on \(\Gamma\). The angle brackets below, where used, likewise do not conjugate either factor.

The following statements hold.

* Formula (F1) exists, the coefficient is unique and independent of the smooth extensions, and its value is continuous under smooth geometry changes in the usual compact charts with smoothly transported tests. It depends on the true incident field and the buried geometry alone.
* Any equality of the two full complex far fields forces \(a_\psi(Y)=0\) for every \(\psi\). No priors on the exposed continuation are needed for this necessity. A nonzero coefficient excludes **every** such continuation. On compact smooth families with the margins of (K2), the true \(\sqrt\Phi\) has a quantitative lower bound in terms of this coefficient and the constants in the estimates below.
* Fix **any** nonempty open patch \(J\) relatively compact in \(I\). Under real outward material displacements \(h\in C_c^\infty(J;\mathbb R)\) and their reflections on \(MI\), and any \(N\) complex-linearly independent smooth edge functions \(\psi_1,\ldots,\psi_N\), the differential of \(h\mapsto (a_{\psi_j}(Y))_{j=1}^N\) has image spanning \(\mathbb C^N\) over \(\mathbb C\). In particular it has real rank at least \(N\). This is a first derivative of the true incident-plus-scattered solution. No added waves are present.
* The set of buried arms with some \(a_\psi(Y)\ne0\) is open and dense locally in the smooth geometry class, even if variations for density are confined to \(J\) and its mirror, with the seam and its full neighborhood unchanged. At every point where all coefficients vanish, for each \(N\) the exceptional set is locally contained in a real-analytic submanifold of real codimension \(N\) in a Banach chart of patch displacements specified below. Conversely the selected \(N\) independent real scalar conditions can be restored locally by genuine nonlinear patch controls. No simultaneous restoration of infinitely many coefficients is asserted.

## F2. A projected expansion without a full corner calculus

Let \(U\) be any local energy solution on the tube with zero trace on the two buried faces and \(L U=0\), \(L=-\Delta-1\). This includes \(Y\). In the frame \(\nabla_0=(\partial_r,r^{-1}\partial_\varphi,\partial_\theta)\) the pulled gradient form has coefficient \(A_0=\mathrm{Id}+O(r)\), and the mass form has coefficient \(b_0=1+O(r)\), with measure \(r\,dr\,d\varphi\,d\theta\). This follows by smooth change of the Cartesian variables with orthogonal differential on the edge. In the logarithmic cylinder write
\[
         D_0U=(-\partial_t U,\partial_\varphi U,r\partial_\theta U).
\]
Thus the weak equation has gradient form \(\int D_0 U\cdot A_0 D_0 v\) and mass form \(\int r^2 b_0 Uv\) in \(dt\,d\varphi\,d\theta\). In these measures \(D_0 U\) lies in \(L^2\), and so does \(U\) by Poincaré in the angle with zero endpoints. All such norms are bounded by the physical local \(H^1\) norm up to uniform chart constants.

Take \(v(t,\varphi,\theta)=w(t,\varphi)\psi(\theta)\) with compact \(t\) support in the cylinder and zero angular trace. For \(F(t,\varphi)=\int_\Gamma U\psi\,d\theta\) this yields
\[
 \int \nabla F\cdot\nabla w
    =\int (G\cdot\nabla w+H w),\qquad \nabla=(\partial_t,\partial_\varphi).
\]
Indeed the two main transverse terms come from \(\mathrm{Id}\) in \(A_0\). Every remaining coefficient of \(w_t,w_\varphi\) contains \(O(r) D_0U\), and the terms multiplying \(w\) use either \(r\psi'\) with \(A_0D_0U\) or \(r^2 b_0 U\psi\). Consequently
\[
         \|e^{\gamma t}G\|_2+\|e^{\gamma t}H\|_2
                    \le K_\psi\|U\|_{H^1(\text{physical tube})}
                                    \quad(\gamma\le1,\ t\text{ large}). \tag{F2}
\]
Use a fixed smooth cutoff in \(t\), zero near the finite lower endpoint and one above a larger fixed \(T\). Extend the cutoff times \(F\) by zero to the full cylinder \(\mathbb R\times(0,\alpha)\). Its equation has the same weak form with adjusted \(G,H\) satisfying (F2), since the commutators contain only \(F,\nabla F,G\) on a fixed bounded strip. Denote this extended solution by \(F_0\). It belongs to \(H^1\) and has zero angular trace.

Solve the same equation with the requirement \(e^{\gamma t}F_\gamma\in H^1\) on the full cylinder, \(\nu<\gamma<1\), zero angular trace. After conjugation by \(e^{\gamma t}\) the operator has Fourier and angular sine multipliers
\[
                   (\xi+i\gamma)^2+(j\nu)^2,\qquad j=1,2,\ldots .
\]
None vanishes on the real \(\xi\) line, since a zero would require \(\xi=0\) and \(\gamma=j\nu\). Their moduli are bounded below by a positive constant times \(1+\xi^2+j^2\), by the real part at high frequencies and compactness for the remaining frequencies. The conjugated right side is bounded in the dual of the angular-zero \(H^1\) space by (F2), using differentiation of the weight. Fourier inversion and the sine basis therefore give the claimed solution and norm bound, by the \(1+\xi^2+(j\nu)^2\) energy weights and reciprocal dual weights.

The difference \(F_0-F_\gamma\) solves the homogeneous equation on the whole cylinder. Each sine coefficient is \(A_j e^{-j\nu t}+B_j e^{j\nu t}\) by the ordinary differential equation. At \(+\infty\) both solutions are square integrable, forcing \(B_j=0\). At \(-\infty\) the difference times \(e^{\gamma t}\) is square integrable, forcing \(A_j=0\) for \(j\nu\ge\gamma\). Thus only the first decaying term remains. Completeness gives (F1), with \(R_\psi=e^{\gamma t}F_\gamma\) for \(t>T\). Reading the coefficient on a fixed unit strip also gives
\[
          |a_\psi(U)|+\|R_\psi\|_{H^1}
                    \le K_\psi\|U\|_{H^1(\text{physical tube})}.        \tag{F3}
\]
Uniqueness follows from \(\gamma>\nu\). It shows independence of the cutoff and of \(\gamma\) in the indicated range. This argument defines a bounded linear coefficient on the local solution space.

For extension independence keep the same edge parameter and assignment of faces. Two such distance coordinates have identical transverse linear parts and differ by \(O(r^2)\) in the Cartesian distance pair. In \((t,\varphi,\theta)\) the transition has \(\theta\) unchanged, with the other two coordinates differing by \(O(e^{-t})\) and the same bound for their first derivatives relative to the identity. It preserves the angular endpoints. On a strip \(T'<t<T'+1\), the \(L^2\) difference of the two pullbacks of \(U\) is bounded by \(K e^{-T'}\|U\|_{H^1(\text{physical tube})}\). Indeed use the line segment between the coordinate maps, whose intermediate Jacobians are bounded above and below for large \(T'\), then integrate the transverse cylinder derivatives of \(U\). The strip remains in a slightly enlarged strip and the angular interval throughout. This argument for Sobolev functions follows by smooth approximation on the enlarged strip. Since \(1>\gamma>\nu\), the first coefficient on the unit strips cannot change.

Under smooth geometry convergence identify the seam parameters transporting the tests, including their arclength densities. The edge coordinate maps give converging metric coefficients on fixed tubes, with the same \(O(r)\) bounds in current arclength. The actual \(Y\)'s converge after pullback in \(H^1\) on the truncated exteriors. This follows by change of variables in the bounded variational problem with the exact outgoing sphere form, identity changes near the sphere, and continuity of inversion. In particular the right sides of (F3) stay bounded and the projected functions converge on each fixed unit strip. One can read \(a_\psi\) from the scalar product with \(e^{-\nu t}\sin(\nu\varphi)\) on that strip divided by its squared norm, with error bounded by \(K e^{-(\gamma-\nu)T'}\) on the strip starting at \(T'\). First taking large \(T'\) and then passing to geometry limits proves the claimed continuity. This proof also works if only buried data vary in smooth charts with the angle and seam conditions, without choosing exposed continuations from a compact family.

## F3. Connection to the physical zero and the full Robin energy

At equality of the far fields \(U_A\) and \(U_A\circ M=U_B\) coincide on \(E\). They glue as actual solutions on \(G_A\cup G_B=G_D\) with zero Dirichlet value on the open buried faces. They are smooth up to their respective true walls and vanish at the seam points. In particular this glued function is locally \(H^1\) through the exterior tube, with bounded gradients on the two covering domains, satisfies the equation in the open exterior and has zero trace almost everywhere on its Lipschitz boundary. It has exactly the required incident and scattered parts at infinity. By exterior uniqueness it equals \(Y\). Hence \(Y=O(r)\) all the way through the reentrant exterior at the seam. This forces \(a_\psi(Y)=0\) by (F1). It uses only the one-room partition, with no identification through a hidden common component.

For a quantitative test use the actual wall extensions in the coordinates of F1. Let \(\varphi_*\) be either \(\pi/2\) or \(\pi\) giving \(\Sigma\), so \(\sin(\nu\varphi_*)=\sqrt3/2\). On the log strip \(u<t<u+1\) the line trace of \(R_\psi\) at \(\varphi_*\) is bounded in \(L^2(dt)\) by \(K_\psi\|Y\|_{H^1}\), by one-dimensional trace in angle and (F3). The area density on that part of \(\Sigma\) is comparable to \(e^{-u}dt\,d\theta\). By Cauchy-Schwarz in \(\theta\), the trace identity (F1) and (K2) therefore imply
\[
 \sqrt\Phi\ \ge\ c_\psi e^{-u/2}
      \left(c_* |a_\psi(Y)|e^{-\nu u}
                    -K_\psi\|Y\|_{H^1} e^{-\gamma u}\right)_+,
 \qquad c_*=\frac{\sqrt3}{2}\left(\int_0^1 e^{-2\nu t}\,dt\right)^{1/2}. \tag{F4}
\]
Here \(\psi\ne0\) and \(x_+=\max(x,0)\), with norms of \(Y\) local to a fixed edge tube. The constants and a sufficiently large lower bound for \(u\) are uniform in a compact smooth family as in K6, for a fixed transported test. Formula (F4) uses the true recomputed envelope pressure, area and current Robin solutions at each state by (K2). Choosing \(u\) large enough that the second term in parentheses is at most half the first gives a strictly positive bound whenever the coefficient is nonzero. A uniform coefficient margin gives a uniform bound on the specified family. In the absence of compact priors, only the individual exclusion above is claimed.

## F4. The singular test and a boundary formula

Let \(N\) denote the outward material unit normal of \(D\) on its open faces. The letter \(N\) used also for a positive integer in rank counts will be clear from context. Fix a cutoff \(\zeta(t)\) zero near the finite end of the tube and equal to one for large \(t\). Define
\[
       W_0=\zeta(t)e^{\nu t}\sin(\nu\varphi)\psi(\theta),
\]
extended by zero elsewhere. It lies in \(L^2\) since \(\nu<1\), and if \(\psi\ne0\) it does not lie in \(H^1\) near the seam by its transverse gradients. We construct \(W_\psi=W_0+W_1\), with \(W_1\) of local finite energy up to the boundary, zero Dirichlet value and outgoing at infinity, so that \(L W_\psi=0\) in the open exterior.

For this, \(LW_0\) initially tested on smooth compact interior functions has a bounded extension to the test energy space with zero wall trace on a large truncated exterior. In the weak gradient form subtract the transverse flat terms. Their action away from the cutoff transition is zero by the two-variable harmonic equation, with only bounded-strip terms left after integration by parts. The remaining coefficient error multiplies \(D_0 W_0\) by \(O(r)\), and \(r e^{\nu t}\) is square integrable in the cylinder. The flat longitudinal term uses \(r\partial_\theta W_0\) which has the same bound. The mass term has its \(r^2\) factor. These are all bounded functionals by angular Poincaré and the gradient estimate in F2. This defines the extension using local cutoffs at the finite tube end and density of interior tests at the Dirichlet wall. Solve \(L W_1=-L W_0\) with the zero wall and actual outgoing sphere form by the Lipschitz exterior inverse. Thus \(W_\psi\) is homogeneous in the open exterior, smooth up to each open face away from \(\Gamma\), and zero there, by ordinary boundary regularity off the edge. The construction is complex linear in \(\psi\) and \(W_\psi\circ M=W_\psi\), since reflection preserves the singular part, the equation and the inverse.

Let \(V\) be the energy solution outgoing with smooth Dirichlet value \(f\) supported on the open buried faces away from \(\Gamma\), zero incident and no volume source. Then
\[
                     \pi a_\psi(V)=
                 \int_{\partial D} f\,\partial_N W_\psi\,dS .          \tag{F5}
\]
To check the sign and constant, take a cutoff \(\eta(t-u)\) equal to one for \(t\le u\), zero for \(t\ge u+1\), extended as one off the tube. The divergence of \(V\nabla W_\psi-W_\psi\nabla V\) vanishes. Integrating against this cutoff, with cancellation of the outgoing sphere pairing, gives
\[
    -\int_{\partial D} f\,\partial_N W_\psi\,dS
       =\int_{G_D}\nabla\eta\cdot
                         (V\nabla W_\psi-W_\psi\nabla V).
\]
The negative sign comes from the fluid-outward boundary normal. The right hand side is over the moving strip only. The part with \(W_1\) tends to zero by Cauchy-Schwarz, since there \(V,W_1,D_0 V,D_0 W_1\) have vanishing \(L^2\) tails in the cylinder, using zero angular traces. For \(W_0\), replacing \(A_0\) by the identity incurs \(O(e^{-(1-\nu)u})\) times a bounded energy norm. In the flat part let \(F=\int_\Gamma V\psi\,d\theta\). The integral becomes
\[
     \int_{u}^{u+1}\!\int_0^\alpha
        \eta'(t-u)e^{\nu t}\sin(\nu\varphi)
                       (\nu F-\partial_t F)\,d\varphi\,dt .
\]
Insert (F1). The remainder tends to zero by the \(H^1\) bound and \(\gamma>\nu\). The leading term equals \(-2\nu(\alpha/2)a_\psi(V)=-\pi a_\psi(V)\) since \(\int\eta'=-1\). This proves (F5) with no use of an energy norm for the singular part.

## F5. Infinite rank in any buried patch and the local restoration statement

Move \(I\) in its material outward normal by a smooth real scalar \(h\) compactly supported on \(J\), and move \(MI\) by reflection. For a local Banach chart take \(C^m\) displacements on a fixed smaller compact patch with nonempty interior in \(J\), extended by zero as \(C^m\) functions on the wall, \(m\ge3\). Equivalently take the closed subspace of \(C^m\) on the wall with that support. We may choose the smaller patch before the rank argument. Extend the displacements linearly with a fixed smooth taper in a normal tube on each side and use the mirror on the other side. Choose the two tubes disjoint, separated from the seam, mirror plane and exposed faces. Small \(C^1\) norm gives a diffeomorphism equal to the identity near the edge and at infinity, preserving the partition, the joining of the full physical walls, the positive chamber and the connectivity properties. Restrict to smooth displacements whenever claiming legal CB geometries. The Banach chart also allows the finite-regularity perturbations as intermediate parameters of the implicit function theorem.

On the fixed truncated exterior the pulled weak coefficients are real analytic in this displacement, by the Jacobian, matrix inverse and determinant formulas, with a fixed incident functional at the outer sphere. The bounded inverse at the starting state persists with analytic dependence by the operator Neumann series. Near the seam the map is the identity, so (F3) makes each \(a_\psi(Y)\) a continuous linear observation on the fixed local solution space, and hence a real-analytic function of the displacement. More explicitly the Taylor series for the pulled field converges in the local \(H^1\) norm, each coefficient solving the homogeneous equation with zero side values in the unchanged tube. Termwise application of (F3) is legitimate.

For a smooth direction \(h\), the Eulerian derivative \(\dot Y\) is the outgoing zero-incident solution with value \(-h\partial_N Y\) on \(J\), its mirror on \(MJ\), and zero elsewhere. Indeed subtract the extension vector dotted with \(\nabla Y\) from the pulled derivative. The extension vanishes near every nonsmooth boundary point and is supported where \(Y\) is smooth up to the open wall. Differentiating the interior equation on compact subsets and the zero boundary value gives the asserted equation and trace. The exterior beyond the extension sees the derivative of the scattered part only. In the unchanged tube the Eulerian and pulled derivatives coincide. By (F5) and symmetry,
\[
         d a_\psi[h]=-\frac2\pi\int_J
                       h\,\partial_N Y\,\partial_N W_\psi\,dS .         \tag{F6}
\]
This uses the pure incident \(Y\) in the coefficient of the derivative and outgoing tests only for the bilinear pairing.

If a complex linear combination with coefficients \(c_j\) annihilates all the derivatives in (F6), put \(\psi=\sum c_j\psi_j\). Testing against all real smooth speeds on the smaller open patch implies \(\partial_N Y\,\partial_N W_\psi=0\) pointwise there. On some nonempty subpatch \(\partial_N Y\ne0\). Otherwise zero Dirichlet and Neumann data would force \(Y\) zero by extension by zero across the smooth patch and interior continuation, contradicting its incident plane at infinity. Thus \(W_\psi\) has zero Cauchy data on that subpatch. The same extension and continuation imply \(W_\psi=0\) in the connected exterior, which is impossible for \(\psi\ne0\) since its singular part is then outside \(H^1\) while \(W_1\) has finite local energy. Consequently \(\psi=0\) and all \(c_j=0\). This proves the complex span assertion without presuming the \(2N\) real components have full rank.

Write \(a=(a_{\psi_j})_{j=1}^N\). Choose real smooth speeds \(h_1,\ldots,h_N\) so the complex matrix \(B_0\) with columns \(d a[h_l]\) is invertible, using the proved span. The real observation
\[
                         b(h)=\Re\!\left(B_0^{-1} a(h)\right)
\]
has identity differential in these \(N\) directions at zero. If all coefficients vanish initially, \(b(0)=0\). Split the displacement space into their real span and the closed kernel of \(db(0)\). The analytic implicit function theorem gives the local codimension \(N\) zero manifold of \(b\). In particular each sufficiently small displacement in the kernel has a unique small correction in the chosen span restoring \(b=0\), with coefficients of quadratic order in the kernel displacement. Smooth input gives a smooth corrected wall because all correcting speeds are smooth and there are finitely many of them. The exceptional set lies in this manifold. At a point where all coefficients vanish a small nonzero move along a selected speed makes at least one coefficient nonzero by the derivative. At any point where a coefficient is already nonzero its nonvanishing persists by continuity. This proves the claimed open density, also in the smooth topology since a scalar multiple of any fixed smooth speed tends to zero in every smooth seminorm.

## F6. Interpretation for a moving strategy

A true terminal equality must meet these infinitely many necessary buried-arm conditions, independently of how far the positive arm is allowed to travel. Restoring any specified finite list of independent real observations in F5 does not restore the entire coefficient function, and vanishing of that function alone has not been shown sufficient for a second smooth zero wall. In particular the open dense exclusion is compatible with exceptional smooth paths. Formula (F4) places the obstruction in the actual recomputed pressure objective. Neither a dense family of failed paths nor the finite-dimensional restoration controls decide the full three-dimensional conjecture.
