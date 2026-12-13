# Phase-locked enclosures at a true Dirichlet wall

## Statement

Fix \(k>0\), \(d\in S^2\), \(p=e^{ikd\cdot x}\) and a bounded connected smooth sound-soft solid \(B\) with connected entire one-sided wall \(\Gamma\) and connected exterior. Write \(U_B=p+s_B\) for its physical total and let
\[
 \sigma_B=\Im(\bar p\,\partial_{\nu_B} U_B)\quad\hbox{on }\Gamma .
\]
Suppose \(\sigma_B\) takes both signs. For \(\delta>0\) write \(B^{+\delta}=\{x:\operatorname{dist}(x,\bar B)<\delta\}\). Let \(A,H\) be original smooth CB solids at the very same plane, with \(\bar A\Subset H\), \(\bar B\subset H\subset B^{+\delta}\). Assume the complete wall of \(H\) has exact demodulated phase,
\[
 t=\bar p U_A\in\mathbb R\quad\hbox{on }\partial H,\qquad
 \epsilon=\|t\|_{L^\infty(\partial H)} .
\]
Thus for \(\epsilon<1\) the scattered field has precisely the negative incident phase there and \(\epsilon\) is its uniform amplitude error from one. Put \(w=\Im(\bar p U_A)\), \(u=\Re(\bar p U_A)\) on the exterior of \(H\). Let \(\nu\) point out of the material \(H\).

For any nonnegative fixed smooth compactly supported test \(\phi\) in a small neighborhood of a strict-sign patch of \(\sigma_B\), with \(I=\int_\Gamma\phi\sigma_B\,dS\ne0\), the conclusions below hold if \(\partial_\nu w\) has the sign opposite to \(I\), or is zero, everywhere on \(\partial H\cap\operatorname{supp}\phi\). For all sufficiently small \(\delta+\epsilon\),
\[
 2k\int_{\partial H}\phi |t|\,|d\cdot\nu|\,dS\ \ge\ |I|/2.                  \tag{1}
\]
Consequently for a connected *regular* zero wall of \(w\), at least one of any two such fixed test patches of opposite signs satisfies (1). In its projection on \(d^\perp\) the integrated multiplicity of intersections of the wall with lines parallel to the original incident direction is at least \(c/\epsilon\). In particular, when the multiplicities in these two windows have a uniform integral bound, amplitudes on such regular complete phase walls cannot converge uniformly to one as \(\delta\to0\). A bounded number of intervals in each incident line suffices, including convex walls. If a smooth phase wall of bounded projected multiplicity does converge to unit amplitude, the normal phase derivative has both signs in the two specified windows and the wall contains a critical point of \(w\).

There is also a lower bound on the *exterior* energy of the same physical field. With \(h=L(\delta+\epsilon^2)\) for a sufficiently large fixed \(L\), the same wrong-sign patch satisfies
\[
 \int_{(B^{+h}\setminus\bar H)\cap\operatorname{supp}\phi}
         |\partial_d\Re(\bar p U_A)|^2\,dx
          \ \ge\ \frac{c}{\delta+\epsilon^2}.                               \tag{2}
\]
All constants may depend on the fixed experiment \(B,k,d,\phi\); lengths are taken in fixed coordinates. Neither bound assumes uniform curvatures, a fixed topology for the trial bodies, an area bound, or an a priori bound on the incoming body's pressure. A concrete outer wall admitting three disjoint resonant room balls is the sphere of radius \(7/k\), which satisfies the two strict sign requirements.

## Proof

Write \(v=\bar p U_A=u+iw\). It solves \(\Delta v+2ik\partial_d v=0\). Its imaginary part has \(\Delta w=-2k\partial_d u\) and vanishing Dirichlet trace on \(\partial H\). With compactly supported smooth \(\phi\), two integrations by parts in the exterior, using the outward normal of that fluid equal to \(-\nu\), give
\[
 \int_{\partial H}\phi(\partial_\nu w+2k\,t\,d\cdot\nu)\,dS
 =\int_{G_H}(w\Delta\phi-2ku\,\partial_d\phi)\,dx .                       \tag{3}
\]
For \(B\) and its own total the \(t\)-term vanishes and \(\partial_{\nu_B}\Im(\bar p U_B)=\sigma_B\). Both complex volume fields below are set to zero inside their corresponding walls for purposes of integration.

On any fixed large truncating ball enclosing \(\operatorname{supp}\phi\) and the walls in its interior,
\[
 \|{\bf1}_{G_H}\bar p U_A-{\bf1}_{G_B}\bar p U_B\|_2\le C(\epsilon+\delta).  \tag{4}
\]
Indeed \(U_A-U_B\) is outgoing outside \(H\) with boundary trace \(pt-U_B\), bounded by \(\epsilon+C\delta\) since \(U_B\) vanishes smoothly on \(\Gamma\) and the relevant shell is in its own fluid. In \(H\setminus\bar B\), \(U_B=O(\delta)\) and the shell volume is \(O(\delta)\). Here is the uniform outgoing Dirichlet estimate needed on the rest. In the ball truncated by a fixed remote sphere \(S\), solve \((-\Delta+1)l=0\) with the given trace on \(\partial H\) and zero on \(S\). The maximum principle (or positive Poisson measure for complex data) bounds \(l\) by the trace supremum and fixed collar estimates bound \(\partial_\nu l\) on \(S\) by the same supremum. The difference from the outgoing solution has zero inner trace, a volume forcing \((1+k^2)l\), and an outer forcing \(-\partial_\nu l\) for the exact outgoing DtN boundary condition. These problems have uniformly bounded \(H^1\) solution operators as the offset tends to zero. To see this, extend all zero-inner-trace functions by zero into \(H\). The spaces converge in the sense of Mosco to the fixed zero-inner-trace space for \(B\): weak limits vanish on \(B\), and approximation by smooth functions zero near \(\bar B\) gives strong recovery for the smooth \(B\). The exact spherical outgoing form has a uniform Gårding estimate by a fixed \(L^2\) compact remainder (the principal part of minus the exterior DtN is positive and the lower-order boundary trace is compact). An unbounded inverse gives normalized solutions of unit \(H^1\) norm, forcing tending to zero, a strongly convergent \(L^2\) subsequence, and a limiting homogeneous outgoing Dirichlet solution by testing on recovering functions. Exterior uniqueness gives zero, and the energy estimate contradicts normalization. This proves (4), including for arbitrarily folded intermediate walls.

Equations (3) and (4) show, with the same fixed test,
\[
 \left|\int_{\partial H}\phi(\partial_\nu w+2kt\,d\cdot\nu)\,dS-I\right|
       \le C_\phi(\epsilon+\delta).
\]
The specified sign gives (1), and indeed
\(\left|\int_{\partial H}\phi t\,d\cdot\nu\,dS\right|\ge |I|/(4k)\).
Orthogonal projection of a smooth wall onto \(d^\perp\) has surface Jacobian \(|d\cdot\nu|\). The area formula, also when the wall has tangent or planar pieces, gives the multiplicity assertion. A regular zero wall has nonzero normal derivative of constant sign by connectedness. More generally if the projected integrals are bounded, the last inequality rules out the wrong weak sign separately in each window. Continuity along the connected wall then yields a critical point.

For (2) choose a smooth cutoff of \(\operatorname{dist}(x,\bar B)/h\), equal to one up to \(1/2\), zero from \(1\), and of derivative bounded by \(C/h\) after rescaling. Use only its restriction to \(G_H\), within the smooth exterior normal collar wherever it varies. Choose \(L>2\), so the cutoff is one on \(\partial H\). Integrate the \(d\)-derivative of its product with \(\phi u\) in \(G_H\). The absolute signed boundary integral just bounded below is at most
\[
 C_\phi\sqrt h\,\|\partial_d u\|_{L^2((B^{+h}\setminus\bar H)\cap\operatorname{supp}\phi)}
  + C_\phi h^{-1/2}\|u\|_{L^2(B^{+h}\setminus\bar H)}
 \le C_\phi\sqrt h\,\|\partial_d u\|_2+
       C'_\phi\big(h+(\epsilon+\delta)/\sqrt h\big).
\]
The fixed collar has volume \(O(h)\), the smooth \(\bar p U_B=O(h)\) there, and (4) gives the last estimate. Choose \(L\) so the term with \(\epsilon/\sqrt h\le1/\sqrt L\) is smaller than one quarter of the lower bound. Shrinking \(\epsilon+\delta\) absorbs the terms \(h+\delta/\sqrt h\). This proves (2).

For the explicit outer sphere scale and rotate to \(k=1,d=e_3\). Put \(R=7\), \(m=d\cdot x/R\). Its conormal by separation of variables and the spherical Wronskian is
\[
 q(m)=\sum_{\ell\ge0}(2\ell+1)i^\ell
            \frac{-i}{R^2 h_\ell^{(1)}(R)}P_\ell(m).
\]
At \(m=-1\) one has \(-2.032<\Im(e^{-iRm}q)<-2.030\); at \(m=7/10\) it is in \((.092,.094)\). Reproducible interval arithmetic is given in the accompanying short script. For completeness the finite computation uses \(h_0=-ie^{iR}/R\), \(h_1=h_0(1/R-i)\), \(h_{\ell+1}=(2\ell+1)h_\ell/R-h_{\ell-1}\) and the usual Legendre recurrence through \(\ell=45\). The interval tests give \(|h_{44}/h_{45}|<1/10\), \(|1/h_{45}|<2\cdot10^{-30}\). All successive ratios are at most \(1/10\) since \(91/7-1/10>10\). With \(|P_\ell(m)|\le1\), the omitted absolute tail is less than \(10^{-29}\) from the geometric sum of \((91+2j)10^{-j}\), \(j\ge1\), multiplied by \(2\cdot10^{-30}/49\). The strict signs hold on open wall disks. Three radius-\(\pi\) balls fit strictly inside the radius-seven ball, by placing their centers at the vertices of an equilateral triangle just larger than side \(2\pi\) about the origin. Scaling gives the asserted experiment at every preassigned \(k,d\).

The normal derivative in (1) concerns the scalar imaginary part of the one demodulated complex total. An exact common zero wall is allowed to have critical points of this scalar. Such walls remain within the original question.


## Finite arithmetic for both signs

```python
"""Rigorous signs for the demodulated sound-soft spherical pressure (python-flint)."""
from flint import acb, arb, ctx


def check_at(mu, lower, upper):
    radius = 7
    imag = acb(0, 1)
    h_old = -imag * acb(0, radius).exp() / radius
    h_now = h_old * (arb(1) / radius - imag)
    p_old, p_now = arb(1), mu
    partial = -imag / (radius**2 * h_old)
    partial += 3 * imag * (-imag) * p_now / (radius**2 * h_now)
    for ell in range(2, 46):
        h_old, h_now = h_now, (arb(2 * ell - 1) / radius) * h_now - h_old
        p_old, p_now = p_now, ((2 * ell - 1) * mu * p_now - (ell - 1) * p_old) / ell
        partial += (2 * ell + 1) * imag**ell * (-imag) * p_now / (radius**2 * h_now)
    assert abs(h_old / h_now) < arb(1) / 10
    assert abs(1 / h_now) < arb(2) / 10**30
    tail = arb(1) / 10**29
    value = (acb(0, -radius * mu).exp() * partial).imag
    assert lower < value - tail and value + tail < upper
    print(mu.str(7), lower.str(7), upper.str(7), value.str(18), "tail < 1e-29")


if __name__ == "__main__":
    ctx.prec = 192
    check_at(arb(-1), arb(-2032) / 1000, arb(-2030) / 1000)
    check_at(arb(7) / 10, arb(92) / 1000, arb(94) / 1000)


```
