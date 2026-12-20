# Phase of the outer conormal excludes bounded-energy, cyclically symmetric relaxed limits of unrestricted exact competitors

## Statement

Take any original smooth sound-soft CB body of revolution \(A\), with connected whole wall \(\Gamma\), material and own fluid, arbitrary topology, any \(k>0\) and one prescribed nonaxial coefficient-one plane in direction \(d\). Let \(a>0\) be the maximum meridian radius of its wall. Center the cylindrical frame on the rotation axis, with azimuth zero in the horizontal incident direction. Write \(\lambda=k|d_\perp|>0,\ v=kd_z\) and \(p=p_c e^{ivz+i\lambda r\cos\phi}\), with the known unit translation factor \(p_c\).

At **every** maximum-radius meridian point \((a,z_*)\) the angular Fourier coefficients of the true outward conormal \(q=\partial_\nu U_A\) satisfy
\[
 q_{-m}=q_m,\qquad
 q_m(a,z_*)= p_c i^m e^{ivz_*}\frac{2m}{a}J_m(\lambda a)(1+o(1))
       \quad(m\to+\infty).
\]
Consequently there is no nonzero trigonometric polynomial \(T\) of any finite degree with \(\operatorname{Im}(q(a,z_*,\phi)\overline{T(\phi)})=0\) for all real \(\phi\).

Suppose now that \(A_n\to A\) by smooth normal graphs, \(k_n\to k,\ d_n\to d\), and there exist distinct original \(B_n\) with exactly the same single complex column as \(A_n\) at their respective prescribed experiments. No symmetry, graph assumption or topology restriction is imposed on \(B_n\). They are eventually strictly inside \(A_n\). Consider any subsequence with a relaxed capacitary Dirichlet limit \(\mu\) for the \(B_n\), in the sense of fixed-ball coercive resolvents in relaxed-limits-and-variational-wall-recovery.md (native 20261129T112704Z_5bcd6b77c0ea); some such subsequential limits always exist. There is \(N_0=N_0(A,k,d)<\infty\) such that if the limit form is invariant under rotation by \(2\pi/N\) about the reference axis for any \(N\ge N_0\), the physical inner-shell \(L^2\) norms **must diverge to infinity along that subsequence**. In particular a fully rotationally invariant relaxed limit is impossible with bounded true fields, even when the limit has a complete hard wall, interior resonant chambers, or infinite reaction strength. With diverging fields it must have a genuinely globally trapped mode at \(k^2\), by the cited limit theorem. This retains the original complete one-plane conditions on the actual approximants; it is not a general solution of CB.

We also prove a local trace consequence used in the argument. For a smoothly convergent outer reference (without a symmetry assumption for this consequence), given distinct strictly inner exact matches with bounded true shell fields, let \(h\) be any strong \(L^2\) limit of the true complex fields restricted to the inner shells and zero extended. The variational \(h\) has an \(L^1(\Gamma)\) inward normal quotient \(b\): along almost every inward distance \(\epsilon\downarrow0\), \(h(y-\epsilon\nu(y))/\epsilon\to b(y)\) in \(L^1(\Gamma)\). In fact convergence holds outside a fixed null set of levels. The outer true smooth conormal satisfies
\[
 |\Re(e^{-i\gamma}q(y))|\le|\Re(e^{-i\gamma}b(y))|
 \quad\text{for all real }\gamma\text{ at almost every }y\in\Gamma.
                                                                    \tag{1}
\]
In particular \(q(y)\overline{b(y)}\) is real and \(|q(y)|\le|b(y)|\). Absolute phase comparisons here require the limiting fields themselves, without dividing by a possibly divergent normalization.

## Proof

**Boundary layer of a physical high angular mode.** Remove \(i^m p_c e^{ivz_*}J_m(\lambda a)\) from the positive \(m\)-th meridian scattered amplitude and denote the result by \(S_m\); this factor is nonzero for large \(m\). On the true wall its Dirichlet value is
\[
           - e^{iv(z-z_*)} J_m(\lambda r)/J_m(\lambda a).
\]
For fixed bounded \(r\), \(J_m(\lambda r)=(\lambda r/2)^m(1+O(1/m))/m!\) with its relative series smooth in \(r^2\), by the Bessel power series. On the wall the absolute boundary value is at most \(1+O(1/m)\). The fixed-domain exterior Dirichlet solution operator supplies polynomial \(O(m^C)\) bounds on \(S_m\) on the faces of any fixed cylinder enclosing the body with clearance. To verify the normalization, the full incident coefficient on the wall before division is the product of \(p_c i^m e^{ivz}(\lambda/2)^m(x_1+ix_2)^m/m!\) and a uniformly smooth Bessel series. Its fixed finite order derivatives on the wall, after division by \(J_m(\lambda a)\), grow only polynomially in \(m\), since \(|x_1+ix_2|\le a\) everywhere on that wall. Bounded fixed-geometry exterior solution on a compact fluid neighborhood of the remote faces follows from the ordinary Dirichlet trace bound and local interior estimates for the full three-dimensional mode. Angular projection commutes with the reference scattering equation. No estimate of a growing resolvent at frequency \(m\) has been used.

Write the enclosing cylinder as \(r<R,\ z_-<z<z_+\), with \(a<R\), its end faces separated from the entire obstacle. The meridian operator for \(S_m\) is \(\partial_r^2+r^{-1}\partial_r+\partial_z^2+k^2-m^2/r^2\); its killing coefficient is strictly negative for large \(m\). Fix \(0<\eta<1/R\). The constant one, \((r/R)^{m/2}\), and \(e^{-\eta m(z-z_-)}\), \(e^{-\eta m(z_+-z)}\) are supersolutions for large \(m\) (apply the displayed operator; the radial power contributes \(-3m^2/(4r^2)+k^2\)). The wall bound and the polynomial face bound therefore give
\[
 |S_m(r,z)|\le C\{1+m^C[(r/R)^{m/2}
        +e^{-\eta m(z-z_-)}+e^{-\eta m(z_+-z)}]\}.
\]
For the complex modulus use all constant real quadratures and the scalar maximum principle; the smooth angular mode vanishes on the axis. Thus there is one uniform constant throughout any fixed smaller cylinder containing the maximum-radius point with clearance from the artificial faces.

Use rescaled variables \(X=m(r-a)/a,\ Z=m(z-z_*)/a\). Near the given point the physical boundary has a smooth graph \(r=g(z)\) with \(g(z_*)=a,\ g'(z_*)=0\), own fluid on its increasing-\(r\) side. The rescaled graph tends on bounded sets to \(X=0\) smoothly and its boundary data tend smoothly to \(-1\). Indeed \(m\log(g(z_*+aZ/m)/a)=O_{C^j}(1/m)\) on any fixed compact, and the normalized Bessel series there has the same smooth convergence. The rescaled equation tends locally to \(\partial_X^2+\partial_Z^2-1\). Interior and boundary elliptic estimates after flattening give subsequential convergence in \(C^1\) on bounded closed half-disks to a bounded half-plane solution with boundary value \(-1\). A single uniform bound on the smaller physical cylinder bounds this solution on the entire half-plane, no matter how large the rescaled compact sets. The sole such solution is \(-e^{-X}\): subtract it, reflect the zero-trace solution oddly to a bounded global solution of \((\Delta-1)w=0\), and take the tempered Fourier transform. Hence the outward radial derivative of \(S_m\) at the material point, in physical units, is \(m(1+o(1))/a\). The similarly normalized incident has rescaled radial derivative \(1+o(1)\) there, by the Bessel series. The material-outward normal is the positive radial vector. This proves the factor \(2m/a\). Reflection across the meridian plane of incidence preserves the entire actual boundary value problem and gives \(q_{-m}=q_m\).

Let \(T=\sum_{j=L}^H t_j e^{ij\phi}\) have nonzero endpoint coefficients. If \(q\bar T=\bar q T\), equate the large positive Fourier coefficients:
\[
            \sum_{j=L}^H\bar t_j q_{m+j}
               =\sum_{j=L}^H t_j\overline{q_{m-j}} .
\]
The derived asymptotic has nonzero leading amplitude, \(|q_{n+1}/q_n|\to0\), and \(q_n/\bar q_n=(-1)^n p_c^2 e^{2ivz_*}(1+o(1))\). The left sum is asymptotic to its \(j=L\) term and the right to its \(j=H\) term. Equality of magnitudes forces \(L=-H\); equality of phases would force \(q_{m-H}/\bar q_{m-H}\) to have a limit. Its even and odd limits differ, a contradiction.

**Trace supplied by bounded true inner fields.** Work now in any strictly nested sequence from the statement, with smooth convergence of the outer configurations. The true field \(U_{B_n}\) equals \(U_{A_n}\) on the entire outer fluid, by Rellich. The restriction \(h_n=\mathbf1_{A_n\setminus\bar B_n}U_{B_n}\) is the zero extension of a true shell Dirichlet eigenfunction. In particular \(\|\nabla h_n\|_2^2=k_n^2\|h_n\|_2^2\). From boundedness obtain \(h_n\to h\) strongly in \(L^2\), weakly in \(H^1\) on extraction. The limit is supported in \(\bar A\) and has zero trace on the smooth \(\Gamma\). Smooth normal convergence gives \(q_{A_n}\to q_A\) uniformly after pulling back the boundary: pull the smooth exterior problems back by uniformly smooth diffeomorphisms, use invertibility of the exterior equation on a fixed enclosing ball with the outgoing boundary condition and local Dirichlet regularity up to the fixed wall. Frequency and incident direction convergence preserve these estimates.

For each real phase let \(u_n=\Re(e^{-i\gamma}h_n)\). Both \((\Delta+k_n^2)u_n^\pm\) are nonnegative compactly supported Radon measures on full space. This is the elementary positive-part inequality for a zero-extended real Dirichlet eigenfunction. In the shell it follows from convex smooth approximations to the positive part (or truncation of its weak equation); on either smooth wall the inward derivative of a zero nonnegative part is nonnegative. More explicitly integration up to the smooth wall, or the positive-part truncation and a zero extension, gives for the absolute value the surface term \(|\partial_\nu u_n|\) there: in the inward normal coordinate its one-sided difference quotient converges to \(|\partial_\nu u_n|\) uniformly by smoothness of the underlying signed solution, including at its critical points. Interior nodal contributions are nonnegative. Thus
\[
 (\Delta+k_n^2)|u_n|\ \ge\
     |\Re(e^{-i\gamma}q_{A_n})|\,dS_{\partial A_n}.
\]
This is the nested case of visible-flux-capacitary-reconnection.md and here follows directly from the two disjoint smooth walls. All these measures have uniformly bounded mass by testing with one on their common compact support, since their masses are \(k_n^2\) times the \(L^1\) integral of the relevant part. Strong \(L^2\) convergence identifies their distributional limits as \((\Delta+k^2)u^\pm\), \((\Delta+k^2)|u|\) for \(u=\Re(e^{-i\gamma}h)\). The latter dominates \(|\Re(e^{-i\gamma}q_A)|\,dS_\Gamma\).

For clarity we identify these boundary measures even on an arbitrary irregular hard or relaxed limit inside \(A\). If a real zero-extended \(w\in H^1_0(A)\) has \(\tau=(\Delta+k^2)\widetilde w\) a finite signed measure on all of space, then \(D_w=k^2w\,dx-\tau|_A\) is finite inside and \(-\Delta w=D_w\) there. Let \(G_A^D\) be the ordinary positive Dirichlet Green function of the **interior Laplacian** in the smooth bounded material \(A\), and \(P_A(z,y)\) its positive inward boundary derivative on \(\Gamma\) in the other argument. The representation \(w=G_A^D D_w\) holds almost everywhere. For example, test against a smooth compactly supported source by solving its ordinary smooth Poisson problem with zero outer trace; approximate that solution by interior cutoffs in \(H_0^1\) and boundedly pointwise to justify integration against the finite measure. Green's identity at fixed pole also gives the distributional formula
\[
       \tau|_\Gamma=b_w\,dS,\qquad
       b_w(y)=\int_A P_A(z,y)\,dD_w(z).
\]
Indeed \(-\Delta\) of the zero-extended Green function is its interior point mass minus its Poisson measure on the boundary. Fubini is legitimate: the Poisson kernel has surface integral one and \(\int_A G_A^D(x,z)dx\) is bounded uniformly in the pole by the bounded smooth-domain torsion function.

The true inward quotients \(w(y-\epsilon\nu(y))/\epsilon\) converge to \(b_w\) in surface \(L^1\) outside a null set of levels. For fixed interior pole the Green quotients converge uniformly to the Poisson kernel on the compact smooth boundary. Their \(L^1\) norms are bounded uniformly in both \(\epsilon\) and the pole, for sufficiently small \(\epsilon\). One way to see this is to integrate \(G_A^D(z,x)/\epsilon\) against area on the inner parallel surface \(\delta(x)=\epsilon\), \(\delta=\operatorname{dist}(\cdot,\Gamma)\). Its nonnegative potential with zero outer trace is bounded by a fixed multiple of
\[
        \epsilon^{-1}\{1-e^{-b_0\min(\delta,\epsilon)}\},
\]
where \(b_0>\sup_{\rm collar}|\Delta\delta|+1\). This bounded zero-trace barrier has nonnegative negative-Laplacian in the collar, is constant further inside, and its surface jump at \(\epsilon\) is \(b_0e^{-b_0\epsilon}/\epsilon\). Distributional comparison proves the uniform bound. The parallel-surface area Jacobians are uniformly comparable to those of \(\Gamma\). Dominated convergence in the pole integral, in the \(L^1(dS_y)\) norm, now proves the assertion; the equality of the volume representative with the Green potential is used on almost every level by the smooth collar coarea formula.

Apply this first to the two signed quadratures of \(h\) (their measures are differences of their positive-part measures) to get the complex \(b\). Apply it to \(|\Re(e^{-i\gamma}h)|\); the Lipschitz scalar absolute value makes its quotient limit \(|\Re(e^{-i\gamma}b)|\), and its boundary measure is the one just computed. Its domination proves (1) first at a countable dense set of phases, then simultaneously by continuity. At a nonzero \(b\), choosing the phase whose real projection of \(b\) vanishes forces \(q\) to be a real multiple of \(b\); if \(b=0\), (1) gives \(q=0\). This proves the trace law without regularity of the interior limit. It is stronger than merely saying that some interior cavity reaches a smooth patch.

**Cyclically invariant reactions.** Strict eventual nesting in the problem at hand follows from 206, native 20261129T105153Z_9d1e67819a2e. For any bounded subsequence of the inner fields, the limit \(h|_A\) belongs to the interior Dirichlet eigenspace at \(k^2\) of the relaxed form
\[
       \int_A|\nabla h|^2+\int_A|\widetilde h|^2\,d\mu
       \quad\hbox{on }H^1_0(A)\cap L^2(\mu|_A).
\]
This is the actual shell-limit argument in 214: energy lower semicontinuity puts the limit in the form domain, and on \(\eta\Subset A\) the resolvent cutoff equation for \(\eta h_n\) has weakly converging \(L^2\) loads. Passing to the fixed-ball coercive resolvent and using ordinary smooth-domain Hardy collar cutoffs gives the interior Dirichlet equation. The same proof works for the bounded original complex \(h_n\) as for normalized orthogonal combinations. This uses no boundary identification for \(\mu\).

Let \(M=\lceil ka\rceil\), and assume \(N>2M+1\). Decompose into characters of the rotation of order \(N\). Its finite group projectors preserve the interior form and hence the eigenspace. In a sector whose least absolute Fourier index in that residue class is \(\kappa\), the angular part of the Dirichlet energy alone is at least \(\kappa^2/a^2\) times the squared volume norm. To see this, extend by zero in the smooth rotational \(A\) and use Parseval on the real circles, with weight \(1/r^2\). The reaction is nonnegative. Thus all sectors with \(\kappa>M\) vanish. The same finite group sector restrictions hold for the \(L^1\) quotient \(b\) on the wall: the inward normal maps commute with the rotations, and finite sums of rotations act continuously on \(L^1\).

On the finite **real** vector space of complex trigonometric polynomials of degree at most \(M\), consider
\[
              T\longmapsto \int_0^{2\pi}
                 |\operatorname{Im}(q(a,z_*,\phi)\overline{T(\phi)})|^2\,d\phi .
\]
It is strictly positive on the coefficient unit sphere by the first part and compactness. All sufficiently fine equal-angle grids, at every angular translation of the grid, retain a uniform positive lower bound for the averaged squared values. This follows by uniform convergence of Riemann sums on this compact family of continuous integrands. By continuity of the true conormal this same property holds throughout some open meridian boundary interval around the chosen point, uniformly in grid shift and \(N\ge N_0\) for one \(N_0>2M+1\).

For almost every meridian base point in this interval and almost every angular grid shift, the \(N\) values of \(b\) on that orbit are the samples of some trigonometric polynomial of degree at most \(M\). This follows by discrete Fourier inversion on the orbit: the missing cyclic projectors vanish almost everywhere; discard the union of the rotated null sets. The polynomial may depend on the meridian and the shift. By (1) its product with the measured conormal as above has zero imaginary part at every one of these grid points. The strictly positive finite-grid bound therefore forces the polynomial to vanish. Now (1) forces the true conormal to vanish almost everywhere on the indicated boundary interval times the circle, contradicting its value at the maximum-radius orbit and continuity. No bounded physical-field subsequence can exist under this invariance, so the norms necessarily diverge. The global trapped-mode consequence in 214 follows upon dividing the cutoff complex fields by these diverging norms.