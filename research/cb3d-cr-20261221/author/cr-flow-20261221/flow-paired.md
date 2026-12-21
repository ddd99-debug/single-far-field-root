# Simultaneously moving the two arms using the actual physical trace

Author calculation for CR Sections IV and VI. This is a different update from the fixed-envelope coded directions, and it changes the envelope. The two velocities have the **same outward material sign** at equal distances from the edge on the original smooth wall. Reflection moves the test face. Its direct evaluation term supplies the leading correction. Odd cancellation in the true scattered field makes this calculation valid even for errors escaping all fixed radial and angular tests.

This result is a sufficient condition for one actual step on a small-error sequence. It does not supply the initial sequence or an invariant family for infinitely many steps.

## B1. Hypotheses and the step

Use the one-room physical geometry and signs of G1. The true incident plane is always \(e^{iz}\) at model frequency 1. Consider a compact smooth family with nondegenerate charts for all the physical and envelope domains as in G7. The envelope may vary. Use a single prescription \(C=i\,\mathrm{Id}+J\) for the auxiliary operator, with the real symmetry and strict imaginary lower bound in G1. Assume \(J\) compact, norm-continuous after unitary surface transport, and a positive margin for these hypotheses. Taking \(J=0\) is allowed. B5 below specifies a version retaining all six fractional powers and the actual recomputed envelope pressure. All compactness statements concerning moving surfaces use common smooth charts and their surface Jacobians.

Write the physical vector \(U=(\Re U_A,\Im U_A)\) and
\[
  \chi=U|_\Sigma,\qquad q_A=\partial_{\nu}U|_\Sigma,
  \qquad \tau=\sqrt{\Phi}>0 ,
\]
where \(\nu\) is the outward material normal of \(B=MA\) at the interface, from \(Q\) to \(E\). Here \(q_A\) is the directional derivative of the smooth physical total on the internal face. The Robin load throughout remains the separately computed \(g\) from the envelope total \(Z\). The symbol \(q_A\) is used only to design the velocity.

Use a sequence with \(\tau\to0\). Parametrize \(\Sigma\) by the inward face distance \(s\) from the edge and edge arclength \(\theta\), writing \(X(s,\theta)\) for this point. On the entire wall of \(A\), let \(Y_+(s,\theta)=MX(s,\theta)\) on the exposed side, and \(Y_-(s,\theta)\) the point at the same geodesic distance in the opposite direction into \(I\). These are the two halves of a single smooth geodesic chart of that wall. The points of the edge lie in the mirror plane and are fixed. Let \(N\) be the outward material normal of \(A\), also on its buried side. In particular at \(I\) this convention is opposite to the room-outward sign in (R2).

For constants and sequences satisfying
\[
  0<l\le R,\qquad R\to0,\qquad l=\tau^{o(1)},\qquad c>0
\]
choose real smooth cutoffs \(0\le\xi\le1\) supported in the collar
\[
      l\le s\le R,\qquad |q_A(X(s,\theta))|\ge c s ,
           \qquad \|\xi\|_{C^m}\le\tau^{-o(1)}
                 \quad\text{as upper bounds for each fixed }m .
\]
Here \(\log l/\log\tau\to0\), and the analogous bound on growth is meant for the norms. The symbol \(R\) here is an upper collar radius. Put
\[
 H_0(s,\theta)=-\xi(s,\theta)
             \frac{\chi(X(s,\theta))\cdot q_A(X(s,\theta))}
                  {|q_A(X(s,\theta))|^2},\qquad
      L=\xi\,\Pi_{q_A}\chi ,                                            \tag{B1}
\]
where \(\Pi_{q_A}\) is orthogonal projection onto the real line spanned by \(q_A\). Set both expressions to zero off the cutoff, with the smooth quotient used wherever the cutoff may be nonzero. Take the actual material graph displacements
\[
      Y_\pm(s,\theta)\ \longmapsto\
           Y_\pm(s,\theta)+\lambda H_0(s,\theta) N(Y_\pm(s,\theta)),
             \qquad 0\le\lambda\le1 ,
\]
and no change on the remainder of that wall. Reflect the full change to obtain the other material. Quantities at the new state are subscripted by \(\lambda\), or pulled to the original surface, as specified below.

Then these are legal configurations for all sufficiently late members and
\[
 \begin{split}
  \|H_0\|_{C^m}&\le \tau^{1-o(1)}
                        \quad\text{for every fixed }m,\\
  \chi_\lambda^\#&=\chi-\lambda L+o_{L^2}(\tau),\\
  t_\lambda^\#&=t-2\lambda L+o_{L^2}(\tau),\\
  \Phi_\lambda&=\Phi-
       4\int_\Sigma(2\lambda\xi-\lambda^2\xi^2)
                          |\Pi_{q_A}\chi|^2\,dS+o(\Phi).                \tag{B2}
 \end{split}
\]
Here \(t=(\gamma v_1,\gamma v_2)\) is the pair of complex auxiliary traces, with \(L\) embedded as a real vector, and \(\#\) denotes unitary surface pullback. The estimates are uniform over \(0\le\lambda\le1\). In particular if
\[
         \liminf\frac{4}{\Phi}\int_\Sigma
                      (2\xi-\xi^2)|\Pi_{q_A}\chi|^2\,dS>\tfrac12,       \tag{B3}
\]
the finite step at \(\lambda=1\) gives an actual halving. Any positive lower bound in place of \(1/2\) gives a strict relative gain. These are tests on the observed physical trace and the full current objective. No normalized weak limit or prescribed fixed profile is needed.

## B2. Geometry and interpolation scales

By (G1), \(\|\chi\|_2\le K\tau\). All fixed smooth norms of the actual physical traces, \(q_A\) and the directional derivatives on the true wall are bounded uniformly on the compact family, by smooth exterior regularity. In every fixed \(C^m\) norm, \(\|\chi\|_{C^m}\le K_{m,\delta}\tau^{1-\delta}\) for each \(\delta>0\). For instance the scaled polynomial averaging proof in A4 on a two-dimensional chart gives a bound \(K_k(a^{k-m}+a^{-m-1}\tau)\) using \(k>m\) bounded derivatives, also on one-sided boxes at the edge. Take \(a=\tau^{1/(k+1)}\) and \(k\) large. On the support of (B1) the reciprocal denominator and its fixed derivatives cost at most fixed powers of \(l^{-1}=\tau^{-o(1)}\). Thus the first bound in (B2) holds. In addition
\[
                    \|sH_0\|_{L^2(ds\,d\theta)}\le K\tau .             \tag{B4}
\]

Extend the displacements as a smooth vector field \(V_A\) in the normal tube of \(\partial A\) with normal-fiber cutoff at a small fixed multiple of the distance \(s\) to the edge. The bound and support on \(H_0\) give \(\|V_A\|_{C^m}\le\tau^{1-o(1)}\) for each fixed \(m\), since all derivatives of the taper cost at most fixed powers of \(l^{-1}\). Use \(V=V_A+MV_A\circ M\), where the second term is the reflected displacement on \(\partial B\). The tube constants can be chosen so the two supports are disjoint by orthogonality and compactness, since distance to the opposite wall is bounded below by a positive multiple of \(s\) near the edge. Both supports avoid the mirror plane after further reducing the tube ratio, by the two \(45^\circ\) transverse directions into the two half-spaces. Consequently \(T_\lambda=\mathrm{Id}+\lambda V\) is an ambient diffeomorphism commuting with \(M\), equal to the identity near the edge for each step. It carries the actual connected domains, interfaces and partition to the new ones and keeps the edge angle, smooth joining, and signs of the two halves. There is no new intersection or hidden region. It preserves a positive volume margin by the derivative bound and the original compact family. Each new material is legal. In particular the moved envelope is exactly \(T_\lambda O\), and \(T_\lambda X=X+\lambda H_0 \nu\) on \(\Sigma\). The resulting geometries, including the full segments, remain precompact with the prescribed margins. This is an assertion about these individual steps along a compact starting sequence.

## B3. Odd cancellation for the true exterior Dirichlet map

For a smooth wall datum \(f\) on \(\partial A\), let \(\mathscr P_A f\) be the trace on \(\Sigma\) of the outgoing exterior Helmholtz solution with that Dirichlet value. This is a complex-linear map. We claim
\[
 \|\mathscr P_A f\|_2\le K\|f\|_{L^2(\partial A)},\qquad
 \|\mathscr P_A f\|_2=o(1)\|f\|_{L^2(\partial A)}
                                                                         \tag{B5}
\]
where the second estimate applies to data supported in \(s\le R\) on the two geodesic arms and satisfying \(f(Y_+)=-f(Y_-)\) at equal \((s,\theta)\). The small factor is uniform in all such functions, including rapidly oscillating ones, as \(R\to0\).

For the first estimate use the outgoing Dirichlet adjoint test \(L_0 Y=h\delta_\Sigma\), \(L_0=-\Delta-1\), with smooth \(h\) of compact support in the open face. The transverse Schur argument of G4 gives
\[
                       \|\partial_N Y\|_{L^2(\partial A)}\le K\|h\|_2 .
\]
Indeed the free single layer on \(\Sigma\) has this normal derivative bound and its Dirichlet trace on \(\partial A\) has \(H^1\) norm \(O(\|h\|_2)\). Both follow by integrating the crossing kernel bounded by \(K/(s^2+v^2+|\theta-\varphi|^2)\) first in the edge variable, then using the Schur weights \(s^{-1/2},v^{-1/2}\) on the two positive distances. The smooth exterior correction has the same derivative bound by the Dirichlet-to-Neumann estimate (G4). The bilinear Green identity against the outgoing solution with trace \(f\) and density of these \(h\)'s prove the first claim.

Use the free outgoing kernel \(G_0(X,Y)=e^{i|X-Y|}/(4\pi |X-Y|)\) and the double layer
\[
             \mathscr D f(X)=\int_{\partial A}
                            \partial_{N(Y)}G_0(X,Y)f(Y)\,dS_Y .
\]
Its exterior trace is \(\frac12 f+K_A f\), where \(K_A\) is the ordinary boundary integral with the weakly singular kernel. To check the sign, for the Laplace kernel \(1/(4\pi |X-Y|)\) its double layer of density one vanishes outside by the divergence theorem. The boundary integral at a point is \(-1/2\) by applying the same theorem inside with a small ball about the point removed, since the removed spherical cap has asymptotically half the sphere area. For smooth \(f\), subtract its value at the limiting point in the singular integral. The remaining density vanishes linearly there and one can pass to the normal trace by splitting off a small disk, using the local normal-offset bound of G4. The Helmholtz-minus-Laplace derivative kernel is bounded and contributes no jump. This proves the formula. The boundary kernel is bounded by \(K/|X-Y|\), since the normal displacement of a second wall point from the tangent plane is quadratic. Thus for data supported in the shrinking strip,
\[
                           \|K_A f\|_2=o(1)\|f\|_2.
\]
Indeed the part with \(|X-Y|\le\delta\) has operator norm \(O(\delta)\) by Schur's inequality. The remaining bounded kernel costs at most \(K_\delta\sqrt R\,\|f\|_2\) by the strip area. By uniqueness
\[
                   \mathscr P_A f=2(\mathscr D f)|_\Sigma
                                           -2\mathscr P_A(K_A f).
\]
For smooth inputs the double layer has the usual piecewise \(H^1\) regularity used here. One direct justification is to lift its value jump \(f\) by a smooth extension on one side constant to first order along wall normals and zero on the other side. Its normal derivative jump is zero. Subtracting the lift cancels the distributional double-layer source since \(L_0 G_0=\delta\) and the source of \(\mathscr D f\) acts by \(\int f\partial_N\) on a test. The remaining volume source is locally \(L^2\), giving local \(H^2\) by interior elliptic regularity. Hence the trace identity also defines the needed Dirichlet correction in the usual Sobolev setting.

It remains to compare the two cross kernels. Use \(X=X(s,\theta)\) and \(Y=Y_\pm(v,\varphi)\), with both \(s,v>0\). Write \(D^2=s^2+v^2+(\theta-\varphi)^2\) in nearby arclength charts. The unit tangent of \(\Sigma\) into the face, orthogonal to \(\Gamma\), is \(N\) at the edge, since this face goes into \(G_A\). The two \(Y\) tangents are opposite and orthogonal to it. Taylor expansion of the smooth embeddings gives
\[
 |X-Y|^2=D^2+O(D^3),\qquad N(Y)\cdot(X-Y)=s+O(D^2).
\]
The two area densities for \(Y_\pm\) are \(1+O(v)\). Thus the two kernels including those densities each equal
\[
                        \frac{s}{4\pi D^3}+O(D^{-1}).
\]
The leading term cancels for the odd data, with no replacement of a measured surface density by an assumed constant. The difference kernel is square integrable in the two surface variables since \(D^{-2}\) is integrable in \(s,v,\theta-\varphi\) near zero. Its Hilbert-Schmidt norm with the source restricted to \(v\le R\) tends to zero by absolute continuity, uniformly by the common geometric majorant. Separated chart pairs have smooth bounded kernels. This and the estimate for \(K_A\) prove (B5).

## B4. The finite physical trace change

Regard the two real components as a complex field for outgoing solution operators. Put \(b_\pm(s,\theta)=\partial_N U(Y_\pm(s,\theta))\). They are the opposite sides of one smooth function in the signed variable. Therefore
\[
             b_++b_-=2b(0,\theta)+O(s^2),\qquad b_\pm=b(0,\theta)+O(s).
\]
At the edge \(b(0,\theta)=\partial_s\chi(0,\theta)\), so \(\|b(0,\cdot)\|_\infty=O(\tau^{1/2})\) by B2. The imposed normal graph on \(\partial A\) has Eulerian derivative datum \(f(Y_\pm)=-H_0 b_\pm\). Its odd part has \(L^2\) norm \(O(\tau)\) by (B4). Its even part has norm at most \(K(\tau^{1/2}/l+R)\tau=o(\tau)\). Thus (B5) gives
\[
                          \mathscr P_A f=o_{L^2}(\tau).
\]

For clarity this is the shape derivative of the *physical* outgoing solution. Pull the Dirichlet problem back by \(T_\lambda\) on a fixed large ball with exact outgoing sphere form and the same incident functional. The volume coefficients have first derivative \(O(\|V\|_{C^1})\) and second derivative \(O(\|V\|_{C^1}^2)\) uniformly. Fixed-chart inversion and differentiation give a trace Taylor remainder \(O(\|V\|_{C^1}^2)=o(\tau)\) uniformly on \(0\le\lambda\le1\). The Eulerian derivative is obtained by subtracting \(V\cdot\nabla U\) from the material derivative, and satisfies the homogeneous equation on compact interior sets and the zero-incident radiation condition, with precisely the above wall datum. On \(\Sigma\), adding the transport term back gives \(H_0 q_A=-L\) by (B1). Thus
\[
                  \chi_\lambda\circ T_\lambda=\chi-\lambda L+o_{L^2}(\tau).
\]
The unitary identification multiplies this expression by the square root of the true surface Jacobian \(\mathfrak j_\lambda=|\operatorname{cof}(DT_\lambda)\nu|\). The latter is \(1+o(1)\) uniformly and the trace is \(O(\tau)\) in \(L^2\), proving the physical formula in (B2). The principal term \(L/\tau\) is bounded and supported in \(s\le R\), so it tends weakly to zero.

## B5. Recomputing the moving exterior and the auxiliary problem

At every \(\lambda\) solve for the true sound-soft envelope total \(Z_\lambda\) on the entire \(E_\lambda=T_\lambda E\) with the same incoming plane and outgoing scattered field. The new load \(g_\lambda\) on \(\Sigma_\lambda=T_\lambda\Sigma\) is the pair of real components of \(\partial_{\nu_\lambda}Z_\lambda\), where
\[
             \nu_\lambda\circ T_\lambda
                           =\frac{(DT_\lambda)^{-t}\nu}
                                  {|(DT_\lambda)^{-t}\nu|}.
\]
In particular its pullback uses the actual transformed gradient \((DT_\lambda)^{-t}\nabla(Z_\lambda\circ T_\lambda)\). It is not the old \(g\) or \(q_A\). Solve the two Robin problems on \(Q_\lambda=T_\lambda Q\) with this \(g_\lambda\), the true area \(\mathfrak j_\lambda dS\), and the prescription \(C_\lambda\) below. These are the new traces used in the energy. No fixed-envelope Hadamard formula is applied to the moving objective.

We record the continuity inputs. From any subsequence of starting states and choices of \(\lambda\) one can extract smooth convergence of the two geometries to one common limit, by the compact-family hypothesis and the bounds of B2. After pullback the truncated exterior inverses converge in operator norm on the weak spaces, since the bulk and boundary coefficients converge smoothly on the common charts and the sphere is fixed. The envelope totals have uniform local \(H^2\) bounds at the right angle by the reflected Dirichlet estimate of G2. The convergent local \(H^1\) solutions therefore have gradients converging strongly in \(L^2\) trace on the faces by compactness of the trace from \(H^1\) to \(L^2\). The limiting traces are identified by the weak \(H^2\) convergence and the smooth normal transformations. Thus both recomputed loads have the same strong \(L^2\) limit.

For a concrete choice of moving prescription in (C3), use the following one rule in the common chart, fixed before the updates.

* In the first four powers replace the two pressure rows by the true current \(g_{\lambda,j}\), and use the current geodesic distance \(s_\lambda\) from the edge in \(\chi_{\rm cut}(s_\lambda)s_\lambda^{\alpha_p}\), with the same fixed smooth radial cutoff in a uniform collar.
* Keep the two families of angular intervals on the fixed edge and use their cutoff functions with the current geodesic footpoint coordinate on \(\Sigma_\lambda\). Use the indicated fifth and sixth powers of \(s_\lambda\), unchanged coefficients, indices and exponent \(P\). Define the interior real test functions by unitary transport from the reference face, that is \(\phi^\lambda_{nl}\circ T_\lambda=\mathfrak j_\lambda^{-1/2}\phi_{nl}\) for a step starting with the current tests. Under a succession of steps these are the compositions of the original transports. All tensor products at the new state integrate in its actual surface measure.
* Use one fixed positive \(\epsilon\) with a strict margin for \(H_\lambda\), for example \(1/(4(1+\sup\mathcal B))\) with a uniform bound for the sum of the products of norms in (C3) on the chart neighborhood. Such a bound follows from the uniform pressure bounds, the fixed collar and the count \(O(n^2)\) at each dyadic \(n\), since \(P>2\). Alternatively a strictly admissible starting choice remains admissible on a sufficiently small neighborhood. There is no step-dependent damping.

Each term in this transported prescription is continuous in \(L^2\) factors, by the smooth collar maps and the convergence of the true load just proved. The operator tails converge absolutely and uniformly by the dyadic sum. Hence the corrections \(J_\lambda=C_\lambda-i\,\mathrm{Id}\) are compact, their pullbacks differ from the starting corrections by \(o(1)\) in operator norm, and both converge to the same compact limit on any convergent sequence of the common charts and tests. For the latter assertion the starting test transports are part of the chosen compact smooth chart family, or fixed by a single smooth-geometry identification from a common reference. One may simply use \(C=i\,\mathrm{Id}\) throughout without any such test choices. The proof below needs norm continuity and compactness, without relying on the individual code intervals for descent.

## B6. The simultaneous Robin change

By (G1) on the updated domains and the physical estimate of B4, \(\sqrt{\Phi_\lambda}\le K\tau\) uniformly. In particular the true new load enters the exact identities for each state. We verify that
\[
                      (t_\lambda^\#-t)/\tau\rightharpoonup0              \tag{B6}
\]
along any sequence as above. This passage is included since comparing the size of two norms by fixed constants would not give the coefficient in (B2).

On each state separately use the pairing of G5. For a fixed test transported to the moving faces, let \(z\) solve the corresponding room problem with that test as Robin datum. In single-state notation its bilinear identity for component \(j\) is
\[
           \int_\Sigma h(\chi_j-t_j)
                   =\int_\Sigma (\gamma z)(d_j+C\chi_j),
 \qquad d_1+i d_2=(T_+\widetilde\chi_c)|_\Sigma,
\]
where \(\widetilde\chi_c\) is the zero extension of the complex physical trace to the whole envelope boundary. The outgoing and incoming Dirichlet-to-Neumann maps \(T_\pm\) use the direction into \(E\). The formula follows exactly from subtracting the current \(Z\), whose value on the two faces is zero and whose normal derivative is the current load. Move each of \(T_+,T_-\) by bilinear symmetry to the zero extension of \(\gamma z\), after writing real and imaginary parts by the outgoing map and its conjugate incoming version.

Here are the strong convergence facts for these test functions on the moving domains. The pulled room solutions \(z\) converge in \(H^1\) by continuity of the inverses. Their Neumann data \(h-C\gamma z\) converge in \(L^2\) under transport, by the hypothesis on \(C\) and ordinary trace continuity. As in S4 of the physical transfer proof, approximate the limiting Neumann data by smooth functions supported in the interior of the face. Solve the shifted problem \((-\Delta+1)\widetilde z=2z\) in each room with those transported smooth Neumann data and zero value on the buried face. The shifted inverse and mixed Rellich estimate of G2 make the difference of the traces small in \(H^1\), uniformly late in the sequence. For each approximation the \(\widetilde z\)'s are uniformly bounded in \(H^2\) by the orthogonal-edge estimate. Consequently the traces of \(z\) converge strongly in \(H^1\) after pullback, by compactness of the traces of first derivatives of the approximations. They are zero in the boundary trace sense at the rim. One may use ordinary composition rather than unitary transport for these Sobolev estimates, since the Jacobian multipliers on the single face and their inverses have uniformly convergent smooth bounds.

For the Dirichlet-to-Neumann maps on these zero extensions, approximate the limiting single-face \(H^1_0\) trace in \(H^1\) by smooth functions supported away from the edge. The estimate (G4) is uniform on the moving family, controlling the errors of this approximation after zero extension. For each smooth approximant take smooth Dirichlet lifts away from the edge with uniformly bounded derivatives. The homogeneous-boundary right-angle \(H^2\) estimate after subtracting the lifts, together with weak-form convergence in \(H^1\), gives strong \(L^2\) convergence of the normal derivatives by compactness of the gradient traces. This works for both signs of the radiation condition. The functions paired against the physical trace in the preceding identities thus converge strongly in \(L^2\) to the same limits for the original and new domains. Subtracting after division by \(\tau\) gives (B6) by B4. This reasoning applies to every convergent subsequence of geometries and every fixed transported test. The area change is exactly included by the unitary transformations.

By (D3) in the physical profile proof,
\[
                  \|t-2\chi\|_{H^{1/2}(\Sigma)}\le K\tau
\]
and the same estimate holds after the update and unitary pullback. This estimate follows by reflecting the two Green jump fields across the interface in the true smooth wall chart, with an \(O(d_{\Sigma})\) coefficient difference controlled by the weighted interior energy. Its constants are uniform on the present family. Thus both remainders divided by \(\tau\) form precompact sets in \(L^2\). Their normalized difference is weakly null by B4 and (B6), so it tends strongly to zero. This proves the trace formula of (B2).

Finally the correction to the squared \(L^2\) norm of the pair of traces in the actual objective is \(\Im\langle t,Jt\rangle\). Its change is \(o(\tau^2)\) by (B6), norm convergence to the same compact operator and boundedness of the normalized traces. In the squared \(L^2\) difference the cross term of \(t-2\chi\) against the leading change \(-2\lambda L\) is likewise \(o(\tau^2)\) by precompactness and weak convergence. Therefore
\[
  \Phi_\lambda-\Phi=
       4\left(\|\chi-\lambda L\|_2^2-\|\chi\|_2^2\right)+o(\tau^2)
\]
which gives the last formula of (B2). Uniformity in \(\lambda\) follows by the same reasoning on arbitrary subsequences of \(\lambda\in[0,1]\). This is a nonlinear recomputation estimate. It does not assert that the derivative of the objective along the entire segment has one sign.

## B7. Uniform physical remainder and what the correction leaves

The proof of the physical part of (B2) yields a quantitative estimate, independent of the compactness rate for the auxiliary trace. With \(S(R)=\sqrt{R(1+|\log R|)}\), for sufficiently small states it gives
\[
        \|\chi_\lambda^\#-\chi+\lambda L\|_2
                     \le K\big(S(R)+\tau^{1/4}\big)\tau .              \tag{B7}
\]
Here the norms and input constants of B1 are uniform, with the subpower assumptions used along the given sequence. For the cross-kernel difference in B3, the squared Hilbert-Schmidt norm on the strip is at most \(K R(1+|\log R|)\), by integrating \((s^2+v^2+|\theta-\varphi|^2)^{-1}\) first in \(s,\theta-\varphi\), then in \(0<v<R\). For the boundary operator with kernel bounded by inverse wall distance, the integral in the restricted source variable is at most \(K R(1+|\log R|)\) uniformly in the target. Indeed integrate first along the edge to get a bound \(K(1+|\log|v-v_0||)\) in a local chart, then integrate across the strip, with \(v_0\) the target signed distance. The integral in the other direction is bounded independently of \(R\). Schur's inequality gives \(K S(R)\). These estimates give the same factor on the odd part in (B5). The even-part bound \(K(\tau^{1/2}/l+R)\) in relative units, the nonlinear remainder \(O(\tau^{1-o(1)})\) in relative units and the surface Jacobian error are all covered in (B7).

The estimate explains both the gain and a restriction. A full step with \(\xi=1\) on a region removes its physical parallel component to leading order. The orthogonal component there and the physical trace off the active region remain unchanged to that order. Thus (B3) by itself cannot be iterated without accounting for the error left on the other parts and for the new component directions.

If (B3) or an analogous positive-gain condition were maintained on a controlled family, (B2) gives all-order summable graph sizes along geometrically decreasing errors. The actual presence of sufficient projected mass on successive states is a separate condition. The argument only certifies a nonlinear step on the given small-error sequence.
