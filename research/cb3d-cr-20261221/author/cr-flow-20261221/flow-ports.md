# Exact cancellation of increasing finite lists of true reentrant coefficients on the resonant port sequence

This proof extends the one-room physical port construction using its parameter-uniform weighted approximation Z7. The same fixed envelope can retain the housing obstruction to every matching completion. Nevertheless on the very same finite geometries realizing both small losses and the exact Dirichlet doublet one can restore arbitrarily many exact complex edge conditions for the actual field of the intersection material. The proof includes the large resonant components hidden in the changing rooms.

## YP1. Claim and port input

Use \(k=1\), \(M(x,y,z)=(-x,y,z)\), \(p=e^{iz}\) and the one-room setting with the fixed envelope \(O\), common exterior \(E\), exposed face \(\Sigma\), seam \(\Gamma\), fixed layer at the closed face and actual load \(g=g_1+i g_2=\partial_\nu Z\) of the port theorem. Here \(\nu\) points from the room \(Q\) into \(E\). Write \(\mathcal D=A\cap MA\) for the intersection material, independently of the symbol for the housing in the port theorem. Its exterior is connected, with
\[
 G_{\mathcal D}=G_A\cup G_{MA}
           =E\cup Q\cup MQ\cup\Sigma\cup M\Sigma .
\]
Its boundary consists of \(I,MI\) and the seam, with exterior angle \(3\pi/2\). This follows from the partition and transverse crossing, which gives precisely one quadrant of intersection. Let \(Y\) be the actual Dirichlet total of \(\mathcal D\), an auxiliary Lipschitz obstacle. The physical materials remain \(A,MA\).

Use transverse signed-distance coordinates to the two true smooth walls as in F1, with radius \(r\), exterior angle \(0<\varphi<3\pi/2\) and seam arclength \(\theta\). These coordinates remain fixed on a common tube by the collar condition. The two test faces are at \(\pi/2,\pi\). Put \(\mu=2/3,\ t=-\log r\). For any smooth complex seam test \(\psi\) use the first projected coefficient of F1–F2,
\[
       \int_\Gamma Y(t,\varphi,\theta)\psi(\theta)\,d\theta
            = a_\psi(Y)e^{-\mu t}\sin(\mu\varphi)
                          +e^{-\gamma t}R(t,\varphi),\quad
        \mu<\gamma<1,\quad R\in H^1((T,\infty)\times(0,3\pi/2)).
\]
At genuine matching the physical fields agree on \(E\) and glue on the indicated union to \(Y\), by the outgoing Dirichlet uniqueness theorem. Then \(Y=O(r)\) by smoothness of the physical fields up to their own walls and the zero seam values. Thus all these coefficients would vanish.

**Additional assertion.** Given any countable list of smooth complex seam tests \(\psi_1,\psi_2,\ldots\), the simultaneous port sequence can be chosen to have
\[
                         a_{\psi_l}(Y_j)=0\qquad(1\le l\le j)            \tag{YP1}
\]
on the \(j\)-th member, for both real quadratures of each condition. In addition \(a_\psi(Y_j)\to0\) for **every** fixed smooth test \(\psi\), whether listed or not. The chosen conditions may exhaust the trigonometric system. They are attained in increasing finite lists across distinct physical geometries.

The needed port input is as follows. The exact full Dirichlet doublet of \(Q\) at one stays separated from the rest of the spectrum by a fixed positive gap. With its real orthonormal basis \(e_i\) and a small scale \(\alpha_*>0\), put
\[
       p_i=\alpha_*^{-1}\partial_\nu e_i|_\Sigma,\qquad
       X=L^2(\Sigma,\omega\,dS;\mathbb C),\quad
       \omega=r^{-\sigma}\text{ near the seam},\quad 1/3<\sigma<1/2 ,
\]
using a weight bounded above and below by positive constants elsewhere. Z7 gives uniform approximation in \(X\) by \(p_1+i p_2\) of any prescribed finite real-affine family \(g-\sum_l c_l f_l\) on a closed complex parameter ball, where \(f_l\) are smooth and compactly supported in the open face. We use this for arbitrary absolute tolerances with continuously parameterized rooms and frames, retaining the same collar, topology, gap and degeneration choices as in the port theorem. All the choices may depend on the ball, list and tolerance. The pressure \(g\) belongs to \(X\) by the right-angle \(H^2\) estimate, gradient trace in \(H^{1/2}\) on each smooth face, embedding into \(L^4\) there and \(\sigma<1/2\).

All the uniform estimates below use only the fixed collar, exterior, gap and the bound \(\|g-p_1-i p_2\|_X\) below a fixed sufficiently small threshold. They need no uniform inverse on the changing intersection exteriors.

## YP2. Uniform transmission estimate with exactly the resonant modes removed

Let \(\mathcal V\) be the space of traces on \(\Sigma\) lifted in the fixed layer by \(H^1\) functions with zero values on the rest of its boundary, with the infimum lift norm. It embeds compactly in \(L^2(\Sigma)\) by the trace theorem. This is also the space of traces from \(H^1(Q)\) vanishing on \(I\), with uniform norm comparisons. Indeed extend layer lifts by zero, and cut off room lifts in the fixed collar, equal to the original at the loaded face and zero before reaching the far end. Choose linear lifts by Hilbert orthogonal projection. Extending a trace in \(\mathcal V\) by zero onto the other exposed face gives an \(H^{1/2}(\partial E)\) trace with a bounded norm, by identifying the adjacent zero side of the layer with that face in bi-Lipschitz edge charts and using a partition of unity. Adding the mirror gives the even boundary data for the fixed exterior.

For \(f\in\mathcal V\) satisfying \(\int_\Sigma f p_i=0\), let \(v_f\) be the room Helmholtz solution with value \(f\), zero buried trace and orthogonality in volume to the complete doublet. It exists uniquely and satisfies
\[
          \|v_f\|_{H^1(Q)}\le K\|f\|_{\mathcal V},\qquad
          \|v_f\|_{L^2(Q)}\le K\|f\|_{L^2(\Sigma)} .                    \tag{YP2}
\]
For the first estimate subtract a fixed layer lift. The loads against the doublet elements vanish by compatibility and Green's identity. On the other spectral subspace the weak energy inverse has norm bounded by the supremum of \((1+\lambda)/|\lambda-1|\) over all remaining levels. Subtracting the projection of the lift onto the doublet costs uniformly bounded energy by normalization and the eigenvalue. To prove the second estimate, for any volume test of unit \(L^2\) norm project off the doublet and apply the complementary zero-Dirichlet inverse to obtain \(z\). The gap gives the energy bound, and local \(H^2\) estimates in the fixed smooth and right-angle charts give \(\|\partial_\nu z\|_{L^2(\Sigma)}\le K\), since the volume right side has bounded \(L^2\) norm. Green's identity pairs \(v_f\) against the original test by the integral of \(-f\,\partial_\nu z\), up to conjugation of the test. This proves (YP2).

Let \(\Lambda_Q f\) be the outward derivative on \(\Sigma\) of \(v_f\), in \(\mathcal V'\) using the lift form. Let \(T f\) be the derivative in the same direction from \(E\) of \(W_f\), the zero-incident outgoing solution on \(E\) with even values \(f\) and its mirror. Both maps are uniformly bounded in \(\mathcal V'\) on their indicated domains with the \(\mathcal V\) norm. The second problem uses the fixed exterior.

Use these maps on the actual \(f=Y|_\Sigma\). By symmetry, \(Y=Z+W_f\) in \(E\). By the zero buried trace \(f\in\mathcal V\), and Green's identity with the room modes gives both compatibility conditions. For some complex \(c_1,c_2\) we have
\[
         Y|_Q=v_f+\alpha_*^{-1}\sum_i c_i e_i,\qquad
       (\Lambda_Q-T)f+\sum_i d_i p_i=\mathcal R ,
\quad
     (d_1,d_2)=(c_1,c_2)-(1,i),\qquad \mathcal R=g-p_1-i p_2.           \tag{YP3}
\]
The second equality follows from the actual derivative matching in the common direction. We claim
\[
  \|f\|_{\mathcal V}+\|v_f\|_{H^1(Q)}+\|W_f\|_{H^1(E\cap B_R)}+|d|
                                \le K_R\|\mathcal R\|_{L^2(\Sigma)}      \tag{YP4}
\]
on any fixed large truncation ball.

Suppose the estimate for \(f\) fails. Normalize along a violating sequence by dividing (YP3) by \(\|f\|_{\mathcal V}\), keeping the same letters for the normalized \(f,v_f,W_f,d\). The new right hand side tends to zero in \(L^2\). Along a subsequence the traces converge weakly in \(\mathcal V\) and strongly in \(L^2\) to \(f_0\). Pair the equation against \(\bar f\). The two mode terms vanish, and \(\int\bar f\Lambda_Q f\) is real by the room energy formula. The exterior flux gives
\[
            2\,\Im\int_\Sigma \bar f\,T f
                         =\frac1{16\pi^2}\int_{S^2}|F_{W_f}|^2 .
\]
The factor two uses both mirror faces, and the sign follows because the fluid-outward normal of \(E\) is \(-\nu\). Hence the far fields tend to zero. Their limit under weak convergence is the far field for \(f_0\), by boundedness of the fixed exterior solution and sphere representation. Rellich and continuation give \(W_{f_0}=0\), hence \(f_0=0\).

Consequently \(\|v_f\|_{L^2}\to0\) by (YP2), and the fixed-exterior fields \(W_f\) tend to zero in local \(L^2\) up to the boundary by weak energy convergence and compactness. On a fixed enclosing sphere their values and derivatives converge smoothly to zero by interior estimates. The real part of the pairing in (YP3) is the room energy \(\int_Q(|\nabla v_f|^2-|v_f|^2)\) plus half the exterior truncated energy of \(W_f\), minus half the real outgoing sphere term. Each mass term and the sphere term tends to zero, so both gradient energies tend to zero. This contradicts \(\|f\|_{\mathcal V}=1\) by the fixed layer trace estimate for \(v_f\). The bound for \(f\) is proved, and the other field bounds follow from (YP2) and the fixed exterior inverse.

Finally the two real pressure rows \(g_i\) are independent in \(\mathcal V'\) since smooth open-face tests belong to \(\mathcal V\) and the physical rows are independent in \(L^2\). They are also complex-linearly independent. Thus the two \(p_i\) have a uniform lower bound for their linear combinations in \(\mathcal V'\) when close enough to the \(g_i\) in \(X\). The equation in (YP3) then bounds \(d\), proving (YP4). This argument controls the coefficients in the scaled basis and does not give a uniform bound for the actual room energy of \(Y\).

## YP3. The singular observation plus a bounded remainder

Fix a smooth seam test \(\psi\). In the common tube take the mirror-even singular function
\[
                  W_0=\zeta(r) r^{-\mu}\sin(\mu\varphi)\psi(\theta),
\]
with \(\zeta\) supported in the fixed tube and equal to one closer to the seam. It vanishes on the buried faces. Extend it by zero beyond the tube. In the interior, for \(L=-\Delta-1\), we have
\[
                         |L W_0|\le K_\psi r^{-1-\mu}
\]
by the flat harmonic leading term and the smooth \(O(r)\) coefficient changes in the signed-distance chart. No global outgoing correction to this singular test is used here.

Let \(V\) equal \(W_f\) on \(E\), \(v_f\) on \(Q\) and its reflection on \(MQ\). This is continuous in the \(H^1\) gluing sense across the open test faces and vanishes on the buried sides. Its derivative jump in the order room minus exterior and direction \(\nu\) on \(\Sigma\) is
\[
                    j=\mathcal R-\sum_i d_i p_i
\]
by (YP3), with the reflected jump on the other test face. The value and directional derivative are those of the genuine fields, with the resonant parts and the exterior reference field removed.

We have the identity
\[
          \pi a_\psi(Y)
               =2\int_\Sigma W_0 j\,dS
                       -\int_{G_{\mathcal D}} V L W_0\,dX .            \tag{YP5}
\]
To prove it take a cutoff \(\eta(t-u)\) equal to one for \(t\le u\), zero for \(t\ge u+1\), extended as one outside the tube. The divergence of \(V\nabla W_0-W_0\nabla V\) on each piece is \(-V L W_0\). Thus
\[
     -2\int_\Sigma\eta W_0 j
          =\int\nabla\eta\cdot(V\nabla W_0-W_0\nabla V)
                 -\int\eta V L W_0 .
\]
At the cut the value terms cancel and the negative sign multiplies the indicated derivative jump. There is no boundary contribution from the outer end of the test or from the zero buried walls. This formula can first be taken with every cutoff at finite \(u\), so all integrations are away from the edge.

For the moving strip contribution, first insert \(Y\) instead of \(V\). In the cylinder variables \(D_c=(-\partial_t,\partial_\varphi,r\partial_\theta)\) the energy coefficient is \(\mathrm{Id}+O(r)\). The error against \(W_0\) tends to zero by \(1-\mu>0\) and local finite cylinder energy for \(Y\), including angular Poincaré. The flat term is
\[
   \int_{u}^{u+1}\!\int_0^{3\pi/2}\eta'(t-u)e^{\mu t}\sin(\mu\varphi)
                (\mu F-\partial_t F)\,d\varphi\,dt,\qquad
           F=\int_\Gamma Y\psi\,d\theta .
\]
The expansion of YP1 gives limit \(-\pi a_\psi(Y)\) since \(\int\eta'=-1\), \(\gamma>\mu\) and \(\mu(3\pi/2)=\pi\).

It remains to justify substituting \(V\) back. For each fixed member, the difference consists of \(Z\) on the exterior and a finite linear combination of the two Dirichlet modes on each room. Every one of these pieces is \(H^2\) on the corresponding fixed local right-angle tube and zero on the two angle endpoints. The coefficients may be large, but are fixed for this limit \(u\to\infty\). Each piece \(U\) has
\[
        \|\nabla U\|_{L^2(u<t<u+1)}
            \le K e^{-2u/3}\|\nabla U\|_{L^6(u<t<u+1)}
                        =o(e^{-\mu u})
\]
in physical volume, by the \(O(e^{-2u})\) strip volume, the three-dimensional \(H^1\) to \(L^6\) embedding for gradients and absolute continuity of the \(L^6\) integral. Its cylinder gradient has the same bound in cylinder measure and its cylinder \(L^2\) norm does too by angular Poincaré on the corresponding quadrant. Thus the strip pairing of each of these pieces against \(W_0\) tends to zero, even at the borderline exponent \(\mu=2/3\). This proves the required strip limit for \(V\).

All remaining integrals converge absolutely. On the face \(W_0\) belongs to \(L^2(\Sigma,\omega^{-1}dS)\) since \(\sigma>2\mu-1=1/3\), and \(j\in X\). In the volume the factor \(r^{-1}V\) is square integrable by angular Poincaré on the full sector, and \(r^{-\mu}\) is square integrable in three-dimensional tube measure. Moreover (YP4) gives
\[
             \left|\int V L W_0\right|\le K_\psi\|\mathcal R\|_2 .
\]
These observations justify the limit and prove (YP5). As the \(p_i\) are uniformly bounded in \(X\) and the \(d_i\) satisfy (YP4), we conclude
\[
        \left|a_\psi(Y)-\mathcal T_\psi(\mathcal R)\right|
                   \le K_\psi\|\mathcal R\|_2,\qquad
               \mathcal T_\psi(h)=\frac2\pi\int_\Sigma W_0 h\,dS .       \tag{YP6}
\]
The functional \(\mathcal T_\psi\) is bounded on \(X\). For a nonzero test it is unbounded on ordinary \(L^2\). This distinction, together with the ordinary \(L^2\) bound for the remainder, permits exact finite restoration.

## YP4. A finite family of right inverses small in ordinary \(L^2\)

Fix a finite list, deleting complex-linear dependencies first. Write the resulting independent tests as \(\psi_1,\ldots,\psi_m\), the vector of their coefficients as \(a\), and \(\mathcal T\) for the corresponding observation in (YP6). A zero-length list needs no restoration. Choose smooth complex functions \(b_l\) on the seam with \(\int_\Gamma\psi_i b_l\,d\theta=\delta_{il}\), by inversion of the Hermitian Gram matrix and conjugation of the basis functions. Use the coordinates \(dS=J_\Sigma(r,\theta)\,dr\,d\theta\) on the face. At this face \(\sin(\mu\varphi)=\sqrt3/2\). Choose a real smooth \(\xi\) compactly supported on \((1,2)\) with
\[
                   \frac{\sqrt3}{\pi}\int_1^2 u^{-\mu}\xi(u)\,du=1 .
\]
For small \(\delta>0\), on a strip where \(\zeta=1\), put
\[
      H_\delta(c)=\delta^{\mu-1}\frac{\xi(r/\delta)}{J_\Sigma(r,\theta)}
                      \sum_{l=1}^m c_l b_l(\theta)
\]
and set it to zero elsewhere. Then
\[
       \mathcal T H_\delta(c)=c,\qquad
       \|H_\delta(c)\|_2\le K_m\delta^{1/6}|c|,\qquad
       \|H_\delta(c)\|_X\le K_m\delta^{1/6-\sigma/2}|c| .               \tag{YP7}
\]
These follow by integration on the strip. The test functions multiplying the parameters are smooth with compact support inside the open face. Their norms may increase as the selected list grows.

Use a fixed small threshold on \(\|\mathcal R\|_X\) giving the uniform estimate (YP6), with Euclidean vector constant \(K'_m\). First choose \(\delta\) small enough that \(K'_m K_m\delta^{1/6}\le1/4\). Next, for an arbitrary target tolerance \(\epsilon>0\) below that threshold choose a parameter ball \(|c|\le b\) with \(b>0\) sufficiently small that the last bound in (YP7) is below \(\epsilon/2\) throughout. By Z7 take a continuously parameterized port family approximating \(g-H_\delta(c)\) in \(X\), with
\[
              \|\mathcal R(c)-H_\delta(c)\|_X\le\eta<\epsilon/2
\]
uniformly. We can take \(\eta\) so small, after all preceding choices, that the norm of \(\mathcal T\) times \(\eta\) plus \(K'_m\) times the \(X\)-to-\(L^2\) embedding constant times \(\eta\) is at most \(b/4\). Thus by (YP6)–(YP7),
\[
                            |a(Y(c))-c|\le b/2\qquad (|c|\le b).
\]

The actual function \(a(Y(c))\) is continuous on the parameter ball. At each finite geometry the physical Lipschitz Dirichlet inverse for the intersection is continuous under the given smooth ambient chart changes, by the pulled-back weak form with an unchanged outer sphere. These geometry changes are identity near the fixed edge. The local energy extraction in F2 is continuous there. This step requires no uniform control of those full inverses as the port index tends to infinity. By Brouwer's fixed point theorem the real \(2m\)-dimensional ball admits a fixed point of \(c\mapsto c-a(Y(c))\). At that member every selected coefficient is **exactly zero**. The linear dependencies deleted at the start then give the same for the entire prescribed finite list. Also \(\|g-p_1-i p_2\|_X\le\epsilon\) on the selected member.

## YP5. The one sequence and remaining issue

Apply this construction with the first \(j\) rows and \(\epsilon_j\downarrow0\) below the fixed threshold. Use the other smallness and geometric cost choices of the port construction at each finite stage, uniform over its parameter ball. Then (YP1) holds and \(p_i\to g_i\) in \(X\), in particular in ordinary \(L^2\). Formula (YP6) also gives \(a_\psi(Y_j)\to0\) for every fixed smooth \(\psi\). The exact spectral doublet, the two genuine small losses and the other consequences of the port theorem are on these same selected geometries. Any subsequence required for simultaneous discrete halvings retains (YP1) after reindexing in increasing order.

The construction is compatible with a fixed positive lower bound on the asymmetric volume, fixed chamber collar and fixed exterior data, as well as with the prescribed diverging movement cost in the port theorem. It supplies no single smooth limiting material with all the conditions at once. In particular it does not remove the fixed-envelope exclusion. The ordinary \(L^2\) transfer control (YP4) and the weighted singular sensitivity (YP6) concern the actual plane and physical solution. No external incident degrees of freedom have been used to enforce the finite zero conditions.
