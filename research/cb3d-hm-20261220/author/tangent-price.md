# Uniform over budgets on a fixed critical collar

HM author proof. Use any one fixed finite gate (G5). Keep a small open part $P$ of the pressure face $\Sigma$ containing a collar along some open rim arc. Neither the rest of the measured face nor the positive chamber will be needed. Use the physical operator and data of ports.md. For every $\delta>0$ there is a constant $C_\delta$ such that for $M_0\ge2$
$$
 \inf_{\|a_{\rm in}\|_{L^2(I)}\le M_0}
         \|\beta-Ta_{\rm in}\|_{L^2(P)}
                 \ \ge\ \exp(-C_\delta M_0^\delta).              \tag{TP1}
$$
The same assertion holds for the norm of any one fixed real projection of the residual, uniformly over the choice of phase. Constants can depend on the body. This concerns the whole tail at **every** budget, complementary to the fixed power bound along unspecified bands from the mechanism of rim-price.md. The proof uses continuation of the actual wall only in a shrinking region. It does not assume smoothness of the physical envelope solution at its corner.

## 1. Nonflat mass of the fixed exterior solution

Take an interior point $O_*$ of that edge arc, reflecting the chart as in tangent-disk.md §4 so the own domain is $D=G_B$ locally. Write $Z_*$ for the projected reflected exterior solution, which is nonzero on every local exterior region by the incident plane and analyticity. Uniformly over real phases there are $c>0$, $L_0<\infty$ with
$$
       \| Z_*\|_{L^2(E\cap B_r(O_*))}\ge c r^{L_0}
                                      \quad(0<r\ll1).             \tag{TP2}
$$

Here is a justification for this actual corner. Use the orthogonal parabolic coordinates of rim-moments.md §1 for the model exterior quadrant. Up to exchanging the two coordinates, the true faces are graphs over its axes with perturbations flat to all orders at the edge. One can arrange an orthogonal normal coordinate to each face **on that face** by the following explicit chart. Denote the original Euclidean parametrization by $F(s,t,\phi)$ and one face by $X(t,\phi)=F(h(t,\phi),t,\phi)$ for $t\ge0$. Add to $F$ near this axis
$$
 \chi(s/t)\{X-F(0,t,\phi)+s(N-\partial_sF(0,t,\phi))\},
$$
where $\chi=1$ near zero and vanishes for $|s/t|\ge1/3$, and $N$ is the unit normal to the perturbed face into the quadrant multiplied by $|\partial_sF(0,t,\phi)|$. The bracket and all its derivatives are flat there as $t\to0$ for $|s|\le t/3$ by orthogonality of the original coordinates. Extend by zero for $t\le0$. Do the same on the other axis with variables interchanged. The corrections have disjoint supports off the edge, and the result is a smooth chart by the inverse function theorem. Rescale the three coordinates at the origin to make the differential orthonormal.

Lift by $e^{k t_4}$ in a fourth variable and reflect oddly in both axes. Test by successive odd differences of test functions. The divergence matrix is extended by conjugation by the reflection matrices and is uniformly positive Lipschitz since normal mixed entries vanish on each reflected face. The reflected weak solution has local $H^2$ by difference quotients: in the equation for a difference quotient the additional flux is a bounded difference quotient of the coefficients times a translated gradient, so an interior cutoff energy estimate bounds its gradient uniformly in $L^2$. Thus the integrated frequency computation of rim-moments.md §5 applies for a.e. radius, using the divergence identities for $W^{1,1}$ fluxes and radial absolute continuity. The frequency at a fixed sufficiently small outer radius is uniformly bounded by compactness over phases. In fact the denominator cannot vanish since zero sphere trace gives zero inside by the homogeneous energy identity, contradicting exterior nonvanishing. Integrating the lower bound on the weighted surface mass and undoing the lift and bounded chart distortion yields (TP2).

## 2. Real approximate gluing and blow-up

If (TP1) fails for some projection, possibly varying, there is a sequence of budgets tending to infinity with projected residuals $\Delta\le \exp(-M_0^\delta)$. Indeed bounded budgets are covered by weak compactness, compactness of the phase circle and tangent-disk.md. Set
$$
                  n=M_0^{\delta/2},\qquad r_0=1/n.
$$
In the reflected chart glue the projected negative room and exterior fields along the pressure face near the arc. As in tangent-disk.md they have the same zero trace on the joining sheet. Their distributional Helmholtz defect has local $H^{-1}$ norm at most $C\Delta$ by the trace inequality. Subtract the solution of this defect with homogeneous Dirichlet values in a sufficiently small fixed Lipschitz ball portion of $D$ touching the arc. Coercivity follows by Poincaré after zero extension to the small ball. The correction has $H^1$ norm $\le C\Delta$. The corrected field $w$ is a true Helmholtz solution with zero trace on the own wall, and by boundary regularity and the impedance estimate,
$$
 \|w\|_{C^s}\le C_s M_0,\qquad
 \|w-Z_*\|_{L^2(E)}+\|w\|_{L^2(\text{joining sheet})}\le C\Delta
                                                               \tag{TP3}
$$
locally in a smaller chart for every fixed $s$. In particular at sheet points in this chart at distance $\gtrsim r_0$ from the rim the value is at most $e^{-c n^2}$. Indeed use the derivative bound on surface disks of radius $e^{-n^2/3}$ and the $L^2$ trace bound. The reflected joining sheet is precisely the prescribed exposed $A$ side of (TD2).

Take the degree $j_0$ Taylor polynomial of $w(O_*+r_0 X)$ in $X$ and let $D_n$ be the maximum modulus of its coefficients in fixed orthonormal coordinates. Choose $j_0$ so large that $M_0 r_0^{j_0+1}=o(r_0^{L_0+10})$. By (TP2)–(TP3) and Taylor approximation, $D_n\ge c r_0^{L_0}$ for large $n$. The same Taylor estimates hold at all real points of the closed own side in each fixed scaled box. They follow for instance by a smooth extension of fixed finite order with bounded norm in the chart. After dividing by $D_n$ and passing to a subsequence we obtain a nonzero polynomial $P_*$ in the scaled coordinates, with convergence through any prescribed few derivatives. It is harmonic by the scaled equation, and vanishes on the limiting open joining half-plane by (TP3). Therefore it vanishes on that whole plane. Its derivative in the fixed direction $v=e_x$ transverse to that plane is a nonzero polynomial there by Cauchy uniqueness.

By the uniform Green estimate of tangent-disk.md §2 the normalized values and first scaled derivatives have the same polynomial approximation with error tending to zero at the following complex points. Move the center to a rim point $O_n$ at signed arc distance $r_0\ell$ from $O_*$ for any fixed real $\ell$ and use (TD2) there with $|t|\asymp r_0$, $\Re(1/t)>C$, $|u|\le K|t|^2$. Indeed the Green estimates and the real smooth bounds are uniform over the smaller rim chart, and one can first expand to any sufficiently high order about $O_n$ to offset the fixed polynomial losses. Re-expanding the degree $j_0$ jet about $O_*$ costs $O(M_0 r_0^{j_0+1})$ in values and first scaled derivatives by Taylor translation, with longer jet terms costing the same. The constants depend on $j_0$, which is now fixed.

## 3. Loss of the real flat factor

In the orthonormal frame at $O_*$ choose fixed real $\ell$ and $\alpha\in(1,2)$ such that
$$
          \partial_v P_*(\ell e_3-i a\sqrt2\,e_1/\alpha)\ne0.
$$
This is possible by polynomial uniqueness in the two variables on the plane. Use that choice of $O_n$ above. Put $S_*=1/(nt)$ and $s_n=4\log(n)/n$. On the rectangular region
$$
          s_n\le\Re S_*\le 3,\qquad 0\le\Im S_*\le 3
$$
the complex (TD2) offset has size $O_a(n^{-4})$ since $\Re(1/t)\ge4\log n$. Thus both the model $u=0$ and the actual offset with their entire connecting segments lie in the domain of tangent-disk.md §2. There $|t|$ ranges from $c/n$ to $1/(4\log n)$, and the real Green bounds give at most polynomial growth in $n$ for
$$
          f_n(S_*)=w(\gamma(t)+u_*(t)v)/D_n .
$$
On the lower boundary interval $1\le S_*\le2$ it is at most $e^{-c' n^2}$ by (TP3). The two constants inequality on the rectangle gives
$$
       |f_n(5\log(n)/n+i\alpha)|=O(n^{-L})\qquad
                                          \text{for every fixed }L.
$$
Indeed the harmonic measure of that bottom interval at this point is at least $c\log(n)/n$. For an elementary comparison translate the left side to zero, fit a fixed rectangle of width $5/2$ and height 3, and use a fixed nonzero smooth nonnegative bottom function at most 1 supported in $(1.2,1.8)$ with zero data elsewhere. Its harmonic extension has strictly positive inward derivative on the open left edge by the boundary point lemma.

The same superpolynomial smallness holds for $w(\gamma(t))/D_n$ at the specified complex point, by a different argument. On $1\le S_*\le 2$ the actual offset is exponentially small in $n$. By (TP3) and the derivative bound this makes the model value smaller than every inverse power there. Expand the model value in $nt$ on this real interval and at the specified complex point by the real and complex Taylor estimates. For any prescribed power, a fixed sufficiently large Taylor degree gives remainder smaller than that power since $M_0/D_n$ grows at most polynomially. The resulting polynomial is bounded at the complex point by a constant depending on this degree times its sup norm on $1/2\le nt\le1$ by finite dimensionality. This proves the assertion without extending an uncontrolled flat error from its real values.

At this same complex point the actual displacement has modulus asymptotic to a positive constant times $n^{-5}$ by (TD2). The scaled derivative of $w/D_n$ on the whole connecting segment tends uniformly to the chosen nonzero derivative of $P_*$, since $nt\to-i/\alpha$ and $\gamma'(0)=a\sqrt2\, e_1$ in the limiting frame. Integrating along the segment shows that the difference of the two normalized values has modulus at least $c n^{-4}$. This contradicts the two bounds above. The proof of (TP1) is complete.

## 4. Whole-face tests

For explicit complex rows at integer budgets $j\ge2$ take the residual at the nearest point to $\beta_P$ in the image by $T_P$ of the closed input ball of radius $j$, divide by its norm and extend by zero off $P$. Equivalently use the full spectral filter $\lambda(T_PT_P^*+\lambda)^{-1}\beta_P$ before normalization, choosing $\lambda>0$ so the regularized solution has norm $j$ as in ports.md. Here partial-face $T_P$ has dense range by the same adjoint trace and open-disk uniqueness proof, and the norm increases to infinity by the exact exclusion. Thus no finite mode selection enters the rows. Projection onto the compact convex image gives
$$
  \Re\langle\beta,\psi_j\rangle-j\|T^*\psi_j\|
                                  \ge \exp(-C_\delta j^\delta).
$$
These tests witness failure of (5) directly. The argument gives no bounded power exponent for the lower bound on *every* budget. It uses a prescribed exposed collar, with the chamber entering via its actual equation and bounded response at each fixed finite housing.
