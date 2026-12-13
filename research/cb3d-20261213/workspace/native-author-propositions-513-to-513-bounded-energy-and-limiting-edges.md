# Proposition 513. Distinct limiting potential edges at the column of a fixed connected body with bounded energy

## statement

Let \(K_0\) be any original smooth body with \(\lambda_1^D(K_0)<k^2\). For a ball \(B\) strictly containing its closure define the single-body function
\[
 {\cal P}_C(z)=\int_B
      \left[K^2|U_C^0|^2-m\big|\nabla|U_C^0/H-z|\big|^2\right]dx
\]
for original bodies in \(K_0\), including \(K_0\) itself, with the exponential test of Proposition 509. A matched pair would have difference (512) in this notation.

There is a smooth room \(Q\Subset K_0\) with first Dirichlet level \(k^2\), with normalized positive first mode \(\phi\). For any Borel probability \(\mu\) on \(\Gamma=\partial K_0\) and real \(t\ne0\), there are original bodies \(C_j\subset K_0\) with
\[
 F_{C_j}\longrightarrow F_{K_0},\qquad
 U_{C_j}^0\longrightarrow U_{K_0}^0+c\phi^0
        \quad\text{strongly in }H^1(B),\qquad
 c=\frac1t\int_\Gamma q_{K_0}(d,x)\,d\mu(x) .                       \tag{513.1}
\]
Here the prescribed incident coefficient is one. The far convergence holds in all angular derivatives. The construction even yields these limits smoothly in the plane direction, although just one direction is used.

For any fixed \(H\), \({\cal P}_{C_j}-{\cal P}_{K_0}\) converges locally uniformly in \(z\) to \(D_{H,c\phi}\) on \(Q\). For an open full-measure set of tilts the possible limits contain infinitely many linearly independent functions, even when the fields stay within any prescribed positive \(H^1(B)\) distance of the field of \(K_0\). In particular continuous recovery of this function from the column cannot hold at **any** such \(K_0\), even with a local energy bound giving positive slack.

## proof

We use the geometry, real form and signed trace estimates of local sources 1029 and 1030 (receipts 1031 and 1034). We specify the inputs because the detuning here differs from the finite scattering limit in those results.

Take their room \(Q\), small strictly increasing normal offsets \(Q_s\) with first levels on opposite sides of \(k^2\) at the endpoints, and a uniform gap above \(k^2\) for the second level. For a finitely supported probability with positive shares, drill the disjoint thin channels of 1030 from those wall points to the room. Their widths are \(\epsilon u_i\) in the simplex of the \(u_i\), omitting zero widths. The surgery uses a connected corridor, joins the two complete walls by at least one open channel, and leaves connected material and own exterior. In particular every positive-width construction after its smooth joins is an original body \(C\).

Use the space of \(H^1(K_0)\) functions zero almost everywhere on \(C\), the \(L^2\) mass, and the real form
\[
          a(v,w)=\int_{K_0}\nabla\bar v\cdot\nabla w
                         -\langle\gamma v,R\gamma w\rangle ,
\]
where \(\gamma\) is trace on \(\Gamma\), \(R\) the real part of the fixed outgoing exterior Dirichlet-to-Neumann map with material-outward normal. The first two levels tend to those of the limiting room as \(\epsilon\to0\) and \(s\) converges. The lowest level \(\lambda\) is simple with a uniform gap. Its real unit mode \(\varphi\) has trace mass \(a_0=\|\gamma\varphi\|_1>0\) tending uniformly to zero for a fixed finite array. The absolute aperture shares in disjoint neighborhoods vary continuously with \((u,s)\) and respect every simplex face. These are the real variational facts of 1030, independent of the detuning. They use compact trace, the vanishing volume of the channels and the fixed coercive estimate \(a(v,v)+C\|v\|_2^2\ge c_0\|v\|_{H^1}^2\).

Tune instead by
\[
                              \lambda-k^2=t a_0 .
\]
The last residual \(\lambda-k^2-t a_0\) keeps its strict endpoint signs, uniformly for small \(\epsilon\). As in 1030, the map of aperture shares minus their prescribed vector, together with this last residual, has nonzero degree: its straight homotopy to the simplex identity minus the desired vector and the last coordinate \(-s\) has no zero on any boundary face. Thus a tuned geometry exists, with \(s\to0\) by strict domain monotonicity. The sign choice of 1029 gives
\[
       \sigma=(\gamma\varphi)\,dS/a_0,\quad
       \|\sigma-|\sigma|\|_{\rm TV}=O(|\Sigma|^{1/2}),\quad
       \sigma\rightharpoonup\mu
\]
for the aperture set \(\Sigma\). Moreover \(\varphi\to\phi^0\) strongly in \(H^1(K_0)\). Indeed weak compactness and the min–max proof in 1030 identify the only possible limit with that normalized ground mode. The trace tends to zero in \(L^2\). The boundary term \(-R\) is a nonnegative harmonic exterior form plus an \(L^2\)-bounded remainder, as in 1029. Hence the gradient norm has limsup at most \(k\), equal to the limit norm.

For clarity, use the radiating equation of 1029. Let \({\cal B}v\) be the outgoing Poisson far field of \(\gamma v\), \(b_0=k/(16\pi^2)\), \(f_d(v)=\int_\Gamma\overline{\gamma v}\,q_{K_0}(d,x)\,dS\). The true restriction \(w\) to \(K_0\), extended by zero in the material, solves
\[
      a(v,w)-k^2\langle v,w\rangle
                 -i b_0\langle{\cal B}v,{\cal B}w\rangle=f_d(v).
\]
Both the norm of \({\cal B}\) from the form space to each fixed angular smooth norm and the dual norm of \(f_d\) are \(O(|\Sigma|^{1/2})\), also after fixed angular differentiation of their kernels. On the mode one has \({\cal B}\varphi=a_0 Q_\sigma(-\cdot)\) and \(f_d(\varphi)=a_0 Q_\sigma(d)\), where \(Q_\sigma\) denotes the pressure integral. Write \(w=c_j\varphi+v_\perp\) using mass orthogonality. Coercivity on the complement and then the mode equation give
\[
 \|v_\perp\|_{H^1}\le C|\Sigma|^{1/2}(1+a_0|c_j|),\qquad
 |t c_j-Q_\sigma(d)|\le C(a_0|c_j|+|\Sigma|^{1/2}\|v_\perp\|_{H^1}).
\]
In the second inequality the division is by \(a_0\), not its square. Thus \(c_j\) stays bounded, tends to \(c\), and \(v_\perp\to0\). These estimates apply to differentiated right sides as well. The exterior field difference is the fixed outgoing Poisson extension of \(\gamma w\to0\) in \(H^{1/2}(\Gamma)\) by strong convergence to a zero-trace mode. This proves (513.1), with the far limit also immediate from \({\cal B} w\). Approximate a general probability by finite ones and diagonalize, requiring convergence through the current angular derivative order at each stage. The room is fixed throughout.

On \(B\) passing to modulus is continuous in \(H^1\), including for complex functions. For the gradients, use strong gradient convergence and, on a subsequence with almost everywhere value convergence, convergence of radial projection wherever the limit is nonzero. The remaining set has zero gradient of the limit almost everywhere. Bounded convergence against the squared limit gradient suffices. This argument works also for \(z_j\to z\), so compactness gives locally uniform convergence of the functions. The remaining difference is exactly \(D_{H,c\phi}\) on the room.

Choose \(\mu\) at a wall point of nonzero true pressure, which exists by Cauchy uniqueness. The tilts giving a unique nondegenerate maximum for \(\phi e^{\beta\cdot x}\) form an open full-measure set by the argument of Proposition 512. Then \(D_{H,c\phi}(z)=|c|^2D_{H,\phi}(z/c)\), and Proposition 511 gives distinct nonzero outer support radii as \(|t|\) varies. Finite selections with distinct radii are linearly independent by taking the outermost nonzero edge successively. The choices \(|t|\to\infty\) make the limiting distances in (513.1) arbitrarily small. Discard finitely many indices separately for each such choice.

This is a failure test for a continuity implication. At finite width the hard body differs from \(K_0\) and its column cannot equal that of \(K_0\): equality in the exterior of \(K_0\) would give \(\gamma w=0\), so the radiating equation would imply \(a(w,w)=k^2\|w\|_2^2\). More directly in the aperture fluid \(w\) would be a Dirichlet eigenfunction with eigenvalue \(k^2\). To exclude equality for either sign of \(t\) one can use the exposed-contact result of local source 27 (e069ec44db95bf21): distinct original bodies with identical column cannot have an open shared wall patch exposed to the joint unbounded exterior. Such a patch remains on \(\Gamma\) outside the finitely many mouth neighborhoods, taken with total area below half the wall area. For positive \(t\) the strict inequality \(\lambda>k^2\) in the real form already forces \(w=0\), impossible by continuation across a mouth. The limit has an isolated stored mode. It is not a second connected physical solution at the limiting data.
