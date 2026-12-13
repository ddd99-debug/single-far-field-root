# What each driven hard room measures, and stability of the complete two-angle scattering kernel

## Statement

The three-room configurations of [the exact shell-doublet construction](./2026-12-02-three-driven-rooms-exact-shell-doublet-and-phase-plane.md) may be chosen to satisfy all its conclusions and, at the same prescribed \(k\),
\[
  \|F_{C_n}(\theta,\omega;k)-F_{D_n}(\theta,\omega;k)\|
                      _{C^j(S^2_\theta\times S^2_\omega)}
                       \le A_j e^{-b/\epsilon_n},\qquad j=0,1,\ldots . \tag{1}
\]
Both prescribed-plane real pressures still grow exponentially on every fixed interior bridge window, the corresponding ordinary frequency derivative of the column difference grows exponentially, and the true pressure two-plane approaches the exact shell eigenspace. The two-angle kernel is different at every finite stage, already on the selected plane column.

There is also an operator limit for the actual interior pressures. In the auxiliary coordinates before the final rotation and dilation, write \(s_n\to\tau_0\) for the selected frequency and \(t_{i,n}\) for the three port centres of the limiting filled-lobe geometry at its selected layout. Given any entire incident solution \(a\) at \(s_n\), denote by \(U^{\,0}_n[a]\) the true total on the corresponding two filled lobes and by \(U_n[a]\) the true total on the open inner material. Choose a common enclosing ball \(B\) and measure the incident norm by \(\|a\|_{H^2(B)}\). Let \(\phi_{i,n}\) be the normalized real ground state of the local room, bore and receiving half-ball with artificial Dirichlet hemisphere \(\Gamma_{i,n}\) in the symmetric design. Its eigenvalue is \(\lambda_n\). The flat bottom disk of the half-ball is the face through which the bore opens. With \(\mathcal A_{i,n}\) its physical aperture, put
\[
              m_n=\int_{\mathcal A_{i,n}}\phi_{i,n}(y,0)\,dy>0 ,
\]
the same at all three ports. Then
\[
\sup_{\|a\|_{H^2(B)}\le1}
\left\|\frac{\lambda_n-s_n^2}{m_n}U_n[a]
       -\partial_z U^{\,0}_n[a](t_{i,n})\,\phi_{i,n}
\right\|_{L^2(Q_{i,n})}\longrightarrow0,\qquad i=1,2,3.             \tag{2}
\]
The coordinate \(z\) in the derivative points out of the filled head. The reference \(Q_{i,n}\) is the bounded symmetric receiving domain. If symmetry is broken, the protected room, pipe, aperture and receiving hemisphere themselves can be kept fixed while the recorded external marks are made elsewhere. The predictor on the right of (2) uses the true filled obstacles, including all multiple scattering.

## Proof

**Closing the local response estimate for arbitrary illumination.** Work on the symmetric configurations at the selected layout and upper-side frequency \(s=s_n\) of the cited construction, before the strict collar and symmetry breaking. We omit \(n\). Choose the smooth aperture rounding at and below the plane of the head face so that the fixed upper half-ball is entirely in the open fluid, its flat base has zero trace outside a disk of radius \(3\epsilon\), and it is attached to the bore through the aperture \(\mathcal A\) in that disk. This is obtained by widening the bore smoothly below the face and joining to the horizontal patch tangentially. It preserves the positive-width fluid passage through the exit, all fixed inner sections, and the Harnack chains used in the earlier estimates.

For each \(i\) let \(P_i\) be its tested early pipe section; put \(M[a]^2=\sum_i\|U[a]\|_{L^2(P_i)}^2\). Consider the ordinary blind comparison which fills the three rooms and cuts the lumina off at \(z=.005L\). Its true solution \(V[a]\) and incoming volume resolvent have the uniform fixed-ball estimates from the preceding work. In particular \(V[a]\) is bounded by \(C\|a\|_{H^2(B)}\), using its boundary driving \(\partial_\nu a-T_sa\) on the fixed enclosing sphere. Cutting \(U[a]\) from zero to one in each \(P_i\) gives a compact volume load of norm at most \(C M[a]\), by the true lateral Dirichlet condition and axial Caccioppoli. For an \(L^2\)-unit test source on the middle pipe sections \(.25L<z<.80L\), on the protected half-annuli about the apertures, or on a free annulus near the enclosing sphere, the incoming blind adjoint has norm \(O(e^{-c_0/\epsilon})\) on the early pipe sections. This is the exact transverse hyperbolic-sine estimate from a source-free averaging section in \((.19L,.22L)\). Consequently
\[
 \|U[a]-V[a]\|_{L^2(\text{indicated regions})}
                       \le C e^{-c_0/\epsilon} M[a] .                 \tag{3}
\]
All constants are independent of \(a\); no a priori bound on \(M[a]\) has been used.

On a fixed, slightly smaller half-annulus through the receiving hemisphere use elliptic regularity and odd reflection through the flat face near the equator. The physical data \(g_i=U[a]|_{\Gamma_i}\) admit the bounds
\[
 \|U[a]\|_{C^2(\text{hemisphere collar})}
  +\sup_{\Gamma_i^\circ}|g_i/y_z|
       \le C\bigl(\|a\|_{H^2(B)}+e^{-c_0/\epsilon}M[a]\bigr) .
\]
On the part near the equator use the zero trace on the unchanged flat face. Let \(J=\int_{\Gamma_i}y_z(-\partial_\nu\phi_i)\) and \(N=\|\phi_i\|_{L^2(P_i)}\). The calibrated fixed-plane experiment proved
\[
                     JN/|\lambda-s^2|\asymp e^{a_0/\epsilon},
                          \qquad 0<a_0<c_0/4 .                       \tag{4}
\]
For the new arbitrary \(a\), expand on the same local \(Q_i\) using its simple ground state and spectral gap. Extending \(g_i\) by a cutoff of the true collar field bounds the \(L^2\) norm of the projection to the orthogonal complement of \(\phi_i\) by \(C(\|a\|+e^{-c_0/\epsilon}M[a])\). The ground coefficient is exactly
\[
                  \frac{-\int_{\Gamma_i}g_i\partial_\nu\phi_i}
                       {\lambda-s^2}.
\]
Its numerator has modulus at most \(CJ(\|a\|+e^{-c_0/\epsilon}M[a])\) by positivity of the conormal weight \(-\partial_\nu\phi_i\). Taking all three \(P_i\)-norms and applying (4) yields
\[
 M[a]\le C(1+e^{a_0/\epsilon})
                 \bigl(\|a\|_{H^2(B)}+e^{-c_0/\epsilon}M[a]\bigr).
\]
The last term is absorbed for small \(\epsilon\), giving a bound uniform for the full incident class. In particular the error in (3) is exponentially small in its operator norm. The blind incident solution itself has exponentially small norm throughout the middle sections, by propagating backwards from \((.92L,.96L)\). Thus the middle-section norm of \(U[a]\) is \(O(e^{-b/\epsilon})\|a\|_{H^2(B)}\).

Cutting in these middle sections just past any fitted cap from the earlier construction converts the difference of the true inner and blind exterior fields to a response to a source of norm \(O(e^{-b/\epsilon})\|a\|\). The outgoing blind resolvent remains uniformly bounded at these cap positions. Reading its Cauchy data on a free fixed enclosing sphere gives exponential closeness in every fixed far-observation \(C^j\) norm, with this same incident norm on the right. Apply this estimate to every incident angular derivative through order \(j\) of \(e^{is\omega\cdot x}\) in finitely many smooth angular charts. Their \(H^2(B)\) norms are uniformly bounded for fixed \(j\). This proves (1) for the unsmoothed comparison. In the positive collar limit at each fixed \(n\) the incident and all these derivatives range over a compact set of smooth inputs in \(H^2(B)\). The fixed-domain exterior continuity and fixed-\(n\) collar Mosco convergence therefore allow the fit and smoothing errors to be chosen below \(e^{-b/\epsilon_n}\) on both angular variables in \(C^n\). The same holds for the final small asymmetry perturbations, while retaining the exactly fitted doublet. The diagonal and final dilation give (1) with a common reduced exponent.

**Green's identity on the real port.** Let \(w\) be the solution of \((\Delta+\lambda)w=0\) on the *fixed* upper half-ball, with Dirichlet data \(g_i\) on the hemisphere and zero on the whole flat base. This is uniquely solvable since the first Dirichlet eigenvalue of that half-ball stays uniformly above \(\lambda\). Its data are compatible at the equator. It can also be constructed on the full ball by odd reflection of the hemisphere data. On the half-ball \(\phi_i\) solves the very same equation, vanishes on the hemisphere, and has nonnegative flat trace supported on \(\mathcal A_i\). Green's identity gives exactly
\[
            -\int_{\Gamma_i}g_i\partial_\nu\phi_i
                  =\int_{\mathcal A_i}\phi_i(y,0)\,\partial_z w(y,0)\,dy.
                                                                    \tag{5}
\]
Approximation in the energy space or integration a positive distance from the equator justifies the formula. All traces at the interior of the flat base are smooth for \(w\); the hemisphere conormal of \(\phi_i\) is smooth up to its equator by odd reflection through the unchanged plate near the rim. In particular taking \(w(y)=\sin(\sqrt{\lambda}\,y_z)/\sqrt{\lambda}\) yields the exact positive identity
\[
       m=\int_{\mathcal A_i}\phi_i(y,0)\,dy
         =\int_{\Gamma_i}
            \frac{\sin(\sqrt{\lambda}\,y_z)}{\sqrt{\lambda}}\,
                 (-\partial_\nu\phi_i)\,dS .
\]
Our fixed \(r\) may be chosen with \(\sqrt\lambda r<1\), so \(m\asymp J\) uniformly.

We next justify uniform comparison of \(\partial_z w\) to the filled-lobe conormal. The blind true \(V[a]\) tends to the appropriate filled-lobe true \(U^0[a]\) on the protected half-annuli in local \(C^2\), uniformly over \(\|a\|_{H^2(B)}\le1\). For an explicit sequential argument take a slightly smaller enclosing sphere still leaving a free outer collar. On that sphere all Cauchy data of the incident solutions in this unit ball are precompact in every fixed smooth order, by interior elliptic regularity on the original \(B\), the compact frequency band and compact embedding. Given any varying layouts, frequencies and incident fields, extract convergence of these data and of the smooth layouts. The blind and filled Dirichlet spaces converge to the same exterior limit at those parameters. The normalized variational compactness argument and limiting outgoing uniqueness give the same local \(L^2\) limit on both sides; uniform local regularity on the fixed protected half-annulus, in translated charts, gives the claimed \(C^2\) convergence. Equation (3) and (4) give the corresponding uniform \(o(1)\) comparison for \(g_i\).

On the fixed upper half-ball \(U^0[a]\) has zero base data, and solves the Helmholtz equation at \(s^2\). The error between \(w\) and \(U^0[a]\) has hemisphere data \(o(1)\), zero base and a volume term of norm \(O(|\lambda-s^2|)\) on unit incident inputs. The fixed Dirichlet resolvent is uniformly bounded, and local regularity after odd reflection about the flat base gives
\[
     \sup_{\mathcal A_i}
       |\partial_z w(y,0)-\partial_z U^0[a](t_i)|=o(1)
\]
uniformly over those inputs. In the last replacement of a base point by the centre we used the uniform \(C^2\) bound on the filled-head solution at a fixed flat patch and the shrinking aperture radius. Positivity of the weight in (5) now yields uniform convergence of the numerator divided by \(m\) to this physical conormal. The non-ground remainder in the earlier local expansion is uniformly bounded on the unit incident ball. By (4), \(|\lambda-s^2|/m=O(N e^{-a_0/\epsilon})=o(1)\), so the scaled remainder tends to zero. This proves (2).

The final strict-cap fitting affects only \(D_n\). One can place the four small marks used to break symmetry of \(C_n\) away from the receiving domains and make the changes arbitrarily small at each fixed \(n\). For fixed smooth \(C_n\) their pulled-back variational resolvents converge in operator norm as the \(C^1\) chart perturbation tends to zero, uniformly for \(\|a\|_{H^2(B)}\le1\) by the bound on enclosing loads. The regions \(Q_i\) stay unchanged. Choose the resulting scaled errors in (2) at most \(1/n\), together with the fit and data tolerances already required. This establishes both conclusions for the same original pair. The retained open upper support plane and prescribed-plane Rellich continuation provide the strict finite-stage discrepancy in (1).
