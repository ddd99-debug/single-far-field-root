# Proposition 375. Variation of the scalar response on actual smooth walls

## statement

Fix \(F\) as in Proposition 372. For a real regular parameter \(t\), the normalized solution \(\mu_{D,t}\) in (372.1) is the surface charge \(q_{D,t}\,dS\) of the hard wall at the mathematical entire incident field
\[
 I_{D,t}=p-(t-ib)E^*r_t+
                   g\{\lambda_D(t)+(t+ib)\langle f,r_t\rangle\}.
\]
Use the corresponding total \(W_{D,t}=I_{D,t}-S^+\mu_{D,t}\) extended by zero in the solid. For two solids \(D,D'\) at the same regular real \(t\),
\[
 \lambda_{D'}(t)-\lambda_D(t)=
       \langle\mu_{D,t}, W_{D',t}\rangle
       -\langle W_{D,t},\mu_{D',t}\rangle .                          \tag{375.1}
\]
The full two surfaces occur, including any traces in bounded common-fluid chambers. Under a smooth normal motion of \(D\) of outward speed \(v\),
\[
             \partial_D\lambda_D(t)[v]
                         =-\int_{\partial D}v\,|q_{D,t}|^2\,dS.       \tag{375.2}
\]
In particular at a match the derivative is independent of the regular \(t\) and uses the actual physical pressure. Along any smooth path of nested, nondecreasing solids sharing a regular real \(t\), the scalar decreases strictly between nonidentical endpoints. If two such endpoints both match, **each** real \(t\) regular at both endpoints has to encounter a singular compression along the path.

## proof

Expanding \(K(t)\) on the affine constraint gives
\[
 K(t)\mu_t=S^+\mu_t-p+(t-ib)E^*r_t-(t+ib)g\langle f,r_t\rangle .
\]
Therefore \(W_{D,t}=\lambda_D(t)g-K(t)\mu_t\) vanishes inside. Its exterior is the stated entire incidence minus a radiating field, with zero trace, and \(L W_{D,t}=-\mu_t\). This proves the charge formula, including smoothness by boundary regularity. Pair \(K(t)\mu_{D',t}\) with \(\mu_{D,t}\) using Hermitian symmetry and the two normalizations. The result is (375.1).

Here are details on stability of the stationary solve for a moving wall. For an entire incident \(I\) let \(\mathcal P_D(I)\) denote \(E\) of its actual hard-wall charge. The unknowns \(r,\lambda\in L^2(S^2)\times\mathbb C\) satisfy
\[
 \mathcal P_D(I)=f+r,\qquad \mathcal P_D(I)(d)=a,\qquad
 I=p-(t-ib)E^*r+g\{\lambda+(t+ib)\langle f,r\rangle\}.
\]
This is Fredholm of index zero since \(E^*:L^2(S^2)\to C^m\) on a fixed housing is compact in every finite order, and scalar rows and columns have finite rank. An element of the homogeneous kernel (drop \(f,a,p\) as inhomogeneous terms) gives a charge \(\nu\) with \(\ell(\nu)=0\), \(E\nu=r\). The displayed incidence without \(p\) equals \(S^+\nu\) in \(D\). Hence \(R\nu+t E^*E\nu\) is proportional to \(g\) in \(D\), so the homogeneous compression gives \(\nu=0\) at any regular \(t\). Then \(r=0\) and the same interior equation forces \(\lambda=0\). Conversely a homogeneous compression vector gives such a kernel element by writing \(R\nu+tE^*E\nu\) as a multiple of \(g\) in \(D\) and using the interior cancellation. In particular regularity of the parameter persists under small smooth motions.

For the operator continuity used here, one may truncate the exterior at a fixed sphere with its exact outgoing Dirichlet-to-normal map and pull back by a smooth collar change equal to the identity away from the moving wall, as in Proposition 248. The form on \(H^1\) with zero inner Dirichlet condition is a smooth perturbation in the parameters. It is invertible at the reference wall by exterior uniqueness and the coercive plus compact decomposition, using the negative leading real part of the outgoing spherical map. More explicitly the static exterior map has eigenvalues \(-(\ell+1)/R_0\) on a sphere of radius \(R_0\), and at fixed \(k\) the difference of the multipliers is bounded, by the spherical Hankel expansion. The trace into boundary \(L^2\) and the volume embedding into \(L^2\) are compact. The Neumann series for the perturbed form gives local smooth dependence. The incident enters only in the outer forcing. Boundary estimates in any smaller inner collar, applied successively to the pulled-back equations and their parameter derivatives, give smooth dependence there in each fixed finite order for smooth data. Alternatively the far coefficient and its point evaluation are bounded through the trace on the housing sphere by the outgoing representation. Thus the angular system above stays invertible locally and its pressure pulled back to the wall converges uniformly with uniform second derivative bounds for the fields. The same argument works for several motion parameters.

In a normal graph of height \(\epsilon v\), for \(\epsilon>0\), the old total evaluated on the new wall is \(\epsilon v_+ q_{D,t}+o(\epsilon)\) uniformly, by zero extension and a one-sided Taylor estimate. The new total evaluated on the old wall is \(\epsilon(-v)_+q_{D,t}+o(\epsilon)\) since the new normal tends uniformly to the old one. Insert both in (375.1) with the area Jacobian tending to one. This gives (375.2) from either side. The pressure is nonzero on a dense open subset by boundary Cauchy uniqueness and nontriviality of the total. Indeed a zero exterior total would make the incident entire field outgoing and hence zero, contrary to the normalized nonzero charge. This proves strict decrease for a nonnegative speed nonzero on an open region, and after integration for every nonconstant nondecreasing path segment. At a match \(\mu_t=q_D\) and \(\lambda_D(t)=0\) by the defining equations and uniqueness. The claimed singularity requirement follows.

# Proposition 376. False zeros with genuine smooth test bodies, even for the limiting scalar at infinite penalty

## statement

For each prescribed \(k,d\) take the target from a ball \(A\) with \(0<kR<1\), centered at zero. There are arbitrarily close but distinct original smooth test solids \(D\) with
\[
        \lambda_\infty(D)=0,\qquad
        \lim_{t\to\infty}t(0-\lambda_D(t))=+\infty .
\]
For any one fixed sufficiently large real \(t_1\), there are also arbitrarily close distinct original \(D\) with
\[
                      \lambda_D(t_1)=0,\qquad \lambda'_D(t_1)>0 .
\]
In both constructions the pattern \(F\) cannot be the scattered FF4 of \(D\) for **any entire incident field**. The two families are separate. They retain the exact target from the prescribed plane. No auxiliary correction turns them into original counterexamples.

## proof

The ball has no interior Dirichlet eigenvalue at \(k^2\), for example by the one-dimensional Dirichlet inequality on its parallel chords of length at most \(2R\). Its scattered field has a Helmholtz continuation to a whole collar of the sphere. For an explicit check, in the axis \(d\) its exterior expansion is
\[
 s_A(r\theta)=-\sum_{\ell\ge0}(2\ell+1)i^\ell j_\ell(kR)
             \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kR)}P_\ell(\theta\cdot d).
\]
The regular coefficient is \(O((kR)^\ell/(2\ell+1)!!)\), and the Hankel ratio on a compact positive interval of radii is \(O((R/r)^{\ell+1})\). The latter follows from the finite Hankel sum in Proposition 219: after division by the highest inverse power term the reversed series converges uniformly to \(e^{-ix}\) for bounded \(x=kr\), since its term of reverse order \(j\) tends to \((-ix)^j/j!\) and is bounded by \((2|x|)^j/j!\). Thus the series converges locally uniformly even into the ball away from zero and solves Helmholtz there by distributional convergence. The expansion follows by matching the spherical plane coefficients at \(R\) with outgoing radial solutions.

Choose two disjoint small patches with \(q_A\ne0\), leaving a third open patch untouched. Take smooth nonnegative nonzero normal speeds \(v_1,v_2\) supported in the respective first two patches, and denote by \(D_{u,v}\) the wall graph of height \(uv_1+vv_2\). All small graphs have the original connectivity and full one-sided smooth boundary. They remain interior nonresonant by the same enclosing-ball inequality.

For every such graph, solve for \(P_D\) in \(D\) with trace \(-s_A\) using the continued field on the moving boundary. Join to \(-s_A\) on the outside, using only the continuation away from zero. The resulting continuous outgoing field has a smooth surface charge \(\sigma_D\) by the normal derivative jump, with \(E\sigma_D=f\). The solution depends smoothly on the graph parameters by pulling back the interior Dirichlet form to the ball and inverting near the nonresonant reference, then applying boundary regularity as in Proposition 375. At the ball \(P_A=p,\ \sigma_A=q_A\,dS\). With \(U_A^{\rm cont}=p+s_A\) in the collar, Proposition 373 and (370.2) for the normalized form give
\[
                    \lambda_\infty(D)
                  =-\langle\sigma_D,U_A^{\rm cont}\rangle .
\]
This is a real smooth scalar, zero at the origin with both partial derivatives
\[
                     -\int_{\partial A} v_j|q_A|^2\,dS<0.
\]
Indeed the continued total is zero on the base surface, so differentiation of the density and area factor costs nothing. The implicit function theorem gives a graph \(v=v(u)\) of exact zeros for all small \(u\), with \(v(0)=0,\ v'(0)<0\). On another such graph the same conclusion holds for \(\lambda_D(t_1)\), by (375.2) and persistence of regularity near the ball for the chosen parameter.

For any sufficiently small nonzero \(u\) on either graph, an entire incident \(I\) giving the target pattern on \(D\) would have scattered field \(s_A\) on the entire exterior of \(D\) by Rellich and continuation there. On the untouched spherical patch \(I=p\). Thus \(I-p\) vanishes on the entire connected sphere by real analyticity and in the ball by nonresonance. Continuation gives \(I=p\) everywhere. At a point with \(v_1>0\) the continued total on the displaced first patch is \(uv_1 q_A+O(u^2)\), nonzero. This contradicts the complete wall condition. Formula (373.1) now gives infinite cost for the first graph, and (372.2) gives strict derivative on the second, since a proportional column would be realized with a scaled entire plane.
