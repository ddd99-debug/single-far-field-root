# Local complex rotation exposes ordinary point-source poles on the real inner side of an analytic wall

## Statement

Let \(D\) be any bounded sound-soft material in \(\mathbb R^3\) with smooth full wall and connected exterior. Let \(p\) be a point on a real analytic open piece of its wall. There is a real spatial neighborhood \(O_p\), determined by the wall geometry, with the following properties at *every* \(k>0\).

* All true plane total fields \(U_D(\,\cdot\,;d)\), \(d\in S^2\), extend from the exterior through the wall to the inner side in \(O_p\), on the genuine branch there.
* For every finite set of distinct material-side points \(X_1,\ldots,X_m\in O_p\), the \(m\) rows \(d\mapsto U_D(X_j;d)\) are linearly independent over \(\mathbb C\). In particular each such point is visible to some physical plane and the auxiliary trace rank of any open smooth surface piece there is infinite. Arbitrary complex values on those \(m\) points can be prescribed by a finite superposition of real-direction incident planes.
* If the complete wall is analytic, a finite cover gives a single geometry-dependent positive inward depth at which every point is visible and every nonempty relatively open inner surface piece has infinite auxiliary rank, for every \(k>0\). The simultaneous finite-point statement is local to one coordinate neighborhood. It does not assume that a competitor was varied.

The detecting sources are actual point poles on an elliptically deformed copy of the exterior. A second explicit computation below shows why the same two-variable diagonal argument need not work on the original undeformed real exterior. The theorem concerns blindness to **all** auxiliary incident directions. A match for one prescribed plane alone does not supply that hypothesis.

## Proof

### Real coordinates and an elliptic family

After rigid coordinates choose \(Y(w',t)=(w',g(w')+t)\) with \(Y(0)=p\), \(D Y(0)=I\), \(t>0\) exterior. The graph function \(g\) is real analytic near zero and holomorphic on a complex neighborhood. Take \(R>0\) small so that its complex derivatives keep \(D Y\) uniformly close to \(I\) throughout \(|w|\le 2R\), and the real closed half-ball \(t\ge0, |w|\le R\) is in a wall chart. Choose \(0<r_0<R\) and a radial cutoff \(\chi(r)\) equal to one for \(r\le r_0\) and zero for \(r\ge R\). On the intervening annulus set
\[
 \chi(r)=P\!\left(\frac{\log(r/r_0)}{\log(R/r_0)}\right)
\]
with \(P\) a fixed polynomial decreasing from one to zero and with its first two derivatives zero at both endpoints. This cutoff is globally \(C^2\), is real analytic on all three regions up to each interface from its own side, and satisfies \(\sup r|\chi'(r)|\le C/\log(R/r_0)\).

For complex \(b\) in one connected open rectangle containing
\[
             |\operatorname{Re}b|\le h,\qquad
             0\le\operatorname{Im}b\le\pi
\]
with \(h>0\) small, put
\[
 \Psi_b(Y(w))=Y(e^{b\chi(|w|)}w)
\]
on the wall half-ball and use the identity elsewhere. Work on the original real exterior as the parameter manifold. At a complex parameter the displayed map takes complex Euclidean values and defines the following differential operator; it need not give a map of the real exterior into itself. For real \(b\) in the rectangle it is an actual diffeomorphism preserving the wall and equal to the identity off the chart: \(r\mapsto e^{b\chi(r)}r\) is strictly increasing, the normal coordinate has its original sign, and the boundary of the support is fixed. Put \(J_b=D\Psi_b\) in original physical coordinates. Then uniformly on the rectangle
\[
     J_b=e^{b\chi}(I+E_b),\qquad
      \|E_b\|_\infty\le C\!\left(\sup\|DY-I\|
                                  +\sup |b|\,r|\chi'(r)|\right).
\]
Indeed the radial derivative factor before the two changes of chart is \(I+b\, w\otimes\nabla\chi\). First shrink \(R\), then make \(r_0/R\) sufficiently small. The displayed error can be made arbitrarily small. The geometric radii are independent of \(k\).

The bilinearly symmetric operator on the parameter exterior is
\[
        L_b u=\operatorname{div}\!\big((\det J_b)J_b^{-1}J_b^{-T}\nabla u\big)
                            + k^2(\det J_b)u .                              \tag{1}
\]
The transpose is algebraic, with no conjugation. Outside the chart this is the original Helmholtz operator. The principal coefficient in divergence form is \(e^{b\chi}(I+O(\|E_b\|_\infty))\). Multiplication of the equation by \(e^{-b\chi}\) gives uniformly strongly elliptic principal part close to \(I\) and lower-order terms. The multiplier equals one at the outer enclosing sphere. With zero Dirichlet wall condition and the exact outgoing boundary operator on that fixed sphere, \(L_b:H^1_{\partial D=0}\to(H^1_{\partial D=0})^*\) in its usual weak form is Fredholm of index zero at all parameters. More explicitly the multiplied weak form has the usual Gårding inequality by strong ellipticity, the bounded lower order terms and the unchanged outgoing spherical boundary form. The negative \(L^2\) term is compact on the enclosing bounded region, giving the Fredholm property; the index also follows by homotopy to \(b=0\). Multiplying a distributional equation by the nonvanishing smooth scalar is an invertible operation on the weak codomain. The original form in (1) depends holomorphically on \(b\) in operator norm. It is invertible for real \(b\) by the ordinary exterior Dirichlet problem. The analytic Fredholm theorem for index-zero families now leaves a discrete exceptional set for each fixed \(k\). Only the invertibility at one parameter
\[
                      b_*=u+i\pi,\qquad -h/2<u<h/2                       \tag{2}
\]
is needed; choose it outside that set. The same \(b_*\) works for all incidence directions, point locations in the fixed core, and list lengths at this frequency.

### Identification of the continued physical branch

Let \(u_{b,d}\) denote the outgoing-deformation total driven by the plane on the unchanged enclosing sphere. It is meromorphic in \(b\). At real \(b\) it equals \(U_D(\Psi_b(\cdot);d)\). Inside \(|w|<r_0\) the chart is complex analytic spatially on either side and \(\Psi_b(Y(w))=Y(e^b w)\). Local point evaluation at a fixed \(t>0\) is meromorphic: away from parameter poles, interior elliptic estimates on nested compact balls applied to the holomorphic weak solutions and their parameter equations give holomorphy in \(C^j\) on the core. Equivalently average over small test balls and use the same uniform interior estimates.

For each fixed \(k,d\), analytic elliptic Dirichlet wall regularity and the noncharacteristic analytic Cauchy theorem give a holomorphic solution germ through \(p\) on a possibly small complex ball. For sufficiently small \(w\) all points \(Y(e^b w)\) remain in this ball on the chosen parameter rectangle. Thus the analytic identity for real \(b\) identifies \(u_{b_*,d}(Y(w))\) with this very germ at \(Y(-e^u w)\), also when the meromorphic family has isolated poles elsewhere. The identity theorem is applied to the meromorphic scalar and the holomorphic germ. On the complete spatial core \(t>0, |w|<r_0\), \(Y(w)\mapsto Y(-e^u w)\) at (2) is an ordinary real diffeomorphism onto an inner half-ball. The transformed solution there solves the ordinary real Helmholtz equation. It agrees with the physical wall germ on the nonempty open set just proved and thereby supplies its unique real continuation on the full inner half-ball. This last argument permits the initial holomorphic germ radius to depend on \(k,d\). One may fix the material-side region \(|Y^{-1}(X)|<e^{-h/2}r_0\) independently of both. On the smaller common overlap with the ordinary wall extension along the patch, connectedness and analytic continuation identify the preceding branch. Overlapping local constructions around a compact wall may be glued in a sufficiently shallow tubular collar using the real fibers from the wall; locally both solutions agree on the outer side and their restrictions agree on overlap portions connected to it. A finite cover gives a uniform depth for the local rank conclusions. [Analytic elliptic boundary regularity](https://doi.org/10.1002/cpa.3160100204)

## Finite point-source poles

Fix distinct targets in the specified inner core. Each is the real image of a different parameter point \(x_j=Y(w_j)\), with \(w_{j,3}>0\). Suppose \(\sum_j c_jU_D(X_j;d)=0\) for all \(d\). At \(b_*\) solve the outgoing, zero-Dirichlet problem
\[
                            L_{b_*}W=-\sum_j c_j\delta_{x_j}.              \tag{3}
\]
For existence first insert compactly cut-off local fundamental poles and then apply the invertible weak problem to the smooth or \(L^2\) residual. In each such neighborhood the real diffeomorphism onto the material-side core pulls the ordinary fundamental solution back; the sign of its real Jacobian determines the nonzero constant multiplying the local pole. Thus any nonzero \(c_j\) gives a genuine \(1/|X-X_j|\) singularity. The source norm in (3) refers to the real parameter coordinates in (1).

The free far coefficient of \(W\) in direction \(-d\), in the \(e^{ikr}/(4\pi r)\) convention, is \(\sum_j c_j u_{b_*,d}(x_j)\). Apply the bilinear Green identity between (1) for \(W\) and for \(u_{b_*,d}\) on an enclosing sphere, accounting for (3) distributionally or by deleting small pole balls. Inner wall terms vanish. The two outgoing parts have zero skew boundary pairing, and pairing the outgoing part of \(W\) with the physical incoming plane produces its far coefficient by the ordinary exterior representation. No conjugate-symmetry or complex-coefficient radiation condition inside the chart is used. Our putative relation therefore gives zero far field and \(W=0\) outside a large ball by Rellich.

In the ordinary exterior outside the wall-attached half-ball, constant-coefficient continuation gives \(W=0\). This region is connected: any path through the small removed cap can be replaced on its exterior rim by a path in a slightly larger half-spherical collar, which is connected. Across an open part of the outer interface \(r=R,t>0\) the weak transmission conditions give zero trace and conormal for the annular solution. Its annular coefficients are analytic up to this interface from within and extend analytically a short distance beyond it by the displayed annular formula. They remain elliptic there. Extension of \(W\) by zero to the other side solves this analytically extended elliptic equation locally, so analytic elliptic regularity and the identity theorem force \(W=0\) on the annular side. Real analytic continuation covers the connected annular half-ball. Repeating this argument across \(r=r_0,t>0\) shows that \(W\) vanishes in the connected punctured core. The finitely many actual poles in (3) then force every \(c_j=0\). This proves independence, and finite-dimensional linear algebra gives the interpolation assertion.

A smooth inner surface patch contains arbitrarily many different points within one such open core, proving infinite trace rank without choosing a new collar depth as the requested rank increases. For an open patch in the full shallow collar pick a nonempty subpatch in one chart. By analytic dependence on the incident direction, one can also test the linear independence of any one local list using incident directions in any prescribed nonempty open angular aperture.

## A real reflected pole for a true ball at every wavenumber

Here is a direct test of the domain of the proposed two-variable continuation. Let \(D=B_a(0)\). Each plane total continues to every \(r>0\) separately, as follows for instance from its spherical expansion and the factorial decay in the regular incident partial waves. Yet after continuing one receiver to \(x=r\omega\), \(0<r<a\), the scattered Dirichlet Green row has a pole to leading order in the *true exterior source* on the same ray. Put \(s_*=a^2/r\). With the physical outgoing normalization,
\[
 G_D^s(r\omega,s\omega)
       =-\frac{a}{4\pi r(s-s_*)}
                    +O\!\left(1+\left|\log(s-s_*)\right|\right),
                          \qquad s\downarrow s_* .                         \tag{4}
\]
For \(s>s_*\) the continued row is given by the absolutely convergent series
\[
 -\frac{ik}{4\pi}\sum_{\ell\ge0}(2\ell+1)
       \frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}
       h_\ell^{(1)}(kr)h_\ell^{(1)}(ks)
\]
on the aligned ray. The series is obtained from the usual outer Dirichlet partial waves and extends the physical receiver continuously along its radial path whenever its product of source and receiver radii exceeds \(a^2\). For \(s\) in a fixed one-sided neighborhood of \(s_*\), the fixed-argument large-order expansions make the \(\ell\)-th term
\[
        -\frac{a}{4\pi r s}
            \left(\frac{a^2}{rs}\right)^\ell(1+O((1+\ell)^{-1}))
\]
uniformly for large \(\ell\). Summing the leading geometric series and bounding the error by the logarithmic series proves (4). The free term \(\Phi_k(r\omega-s\omega)\) remains bounded there, as \(s_*>a>r\). Consequently no interior ball point with \(r>0\) can be blind to all real incident planes: its remote scattered row would be \(-\Phi_k(r\omega-y)\) by mixed reciprocity and Rellich, contradicting (4) along the true continuation interval. The induced exterior source singularity is present for every positive \(k\), even though the individual physical plane fields extend across that entire radial segment. [Large-order Bessel and Hankel asymptotics](https://dlmf.nist.gov/10.19)

The local pole argument and (4) are author deductions. They distinguish incidence completeness from equality at a single specified direction. The unrestricted one-plane conjecture, and all-incidence blindness at arbitrary depths in an arbitrary analytic continuation domain, are open here.
