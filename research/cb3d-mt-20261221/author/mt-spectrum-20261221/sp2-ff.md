# The exterior return cannot pass through a collapsing entrance to a shared support

Author continuation of **sp2-order.md**. Keep all its assumptions and notation. Let
\[
                  D=\|F_A-F_B\|_{L^2(S^2)}
\]
for the actual full complex FF4 columns. No measurement on another incidence is made.

**Theorem.** In the specified compact smooth family, reduce the thresholds \(d_*,s_*\) in (A2) and (A9) by a factor two. If the opposite-side configuration (A9), or its exposed zero-length version, occurs, then \(D\) has a uniform positive lower bound. If (A2) occurs with its exposure requirement, at sufficiently small \(D\) the entire \(\partial B\) is a normal graph over \(\partial A\) and
\[
       \|h\|_{C^j}\le C_{j,L}\,[1+\log^+(1/D)]^{-L}
                 \quad\text{for all fixed }j\ge0,\ L>0.              \tag{B1}
\]
At zero use the limiting bound. In particular a fixed positive lower bound on symmetric difference or one retained exposed orthogonal crossing rules out arbitrarily small \(D\) in this near-contact class. No uniform exterior access path to the **auxiliary contact** is assumed. Compactness of the family is essential to the argument and no computable universal threshold over the full CB class is claimed.

## 1. The end of the actual exterior under limits

We record a topological point because uniform accessibility may fail for unrelated sequence limits. Suppose \(A_i,B_i\) converge smoothly to \(A,B\) and \(D_i\to0\). Their limiting true exteriors have the same complete far field by continuous dependence. If \(A\ne B\), there are no tangential intersections of the two walls on \(\partial E\), by the last conclusion in **sp2-order.md** and Rellich uniqueness. Consequently
\[
  \overline E\ \text{is relatively open and closed in }\
                      \mathcal C=\mathbb R^3\setminus(A\cup B).       \tag{B2}
\]
Here the **open** interiors are removed. At any point of \(\partial E\) on just one wall, \(\mathcal C\) locally consists of a closed fluid half-chart. On two walls the transverse defining functions give the closed fluid quadrant times an interval. The open fluid in either local model is connected and meets \(E\), so the whole model lies in \(\overline E\). This proves relative openness. Closedness is automatic. The same relative openness holds if \(A=B\) by the single-wall model.

If \(Z_i\in\overline E_i\) form a bounded sequence converging to \(Z\), then \(Z\in\overline E\). Otherwise choose nearby points of \(E_i\) tending to \(Z\) and paths from these to a common large sphere outside all the solids, truncated at first exit. Pass to a Hausdorff convergent subsequence of their compact connected images in the closed ball. For instance the distance functions to these images are uniformly bounded and 1-Lipschitz; a uniformly convergent subsequence identifies their Hausdorff limit by its zero set. Connectedness passes to the limit since disjoint closed parts of a disconnected compact limit have disjoint separated neighborhoods. The limit contains \(Z\), meets the large sphere and lies in \(\mathcal C\), since compact subsets of either limiting interior are eventually inside the corresponding moving body. By (B2) it lies in \(\overline E\). This proves the assertion. The argument never equates the two fields on a bounded common fluid.

Consider any sequence with \(D_i\to0\) and the reduced opposite-side condition. The limiting gap if positive supplies a fluid interval in \(\overline E\) by the argument just given; the open interval lies in \(E\) by the double chart. A zero limiting gap gives an exposed intersection with the opposite-normal inequality. In both cases §6 of **sp2-order.md** yields a contradiction. This proves the positive lower bound. For the reduced same-facing condition (A2), take a point on the common roof just above the limiting pair in the uniform chart. Its approximants lie in \(E_i\); thus it is in \(E\). The limiting normal intersection satisfies (A2) with the original thresholds. The real discrepancy at \(\partial E\) is zero by exterior equality. Equation (A3) gives \(A=B\).

It follows that for all such same-facing pairs with sufficiently small \(D\) the walls are already globally close normal graphs in each prescribed finite smooth norm. If this failed, compactness would give a violating sequence whose limiting bodies coincide as just proved. Smooth convergence to the same embedded boundary gives the asserted small graph by tubular projection. At this qualitative step there is no rate. We next obtain (B1).

## 2. The full field on an exterior ball

Set \(W=U_A-U_B\) on \(E\) and \(T=1+\log^+(1/D)\) for \(D>0\). Choose \(R\) fixed with all bodies inside radius \(R/2\). The outgoing expansion for \(r\ge R\) has the form
\[
 W(r\omega)=\sum_{n,m} c_{nm} h_n^{(1)}(kr)Y_{nm}(\omega),\qquad
               \sum_{n,m}|c_{nm}|^2=k^2D^2/(16\pi^2)
\]
with spherical harmonics orthonormal for ordinary area. Separation of the radial equation and the outgoing condition give the expansion, and the FF4 normalization gives the coefficient identity by projection. The \(L^2\) norm on \(r=R\) is uniformly bounded by smooth dependence.

For \(2R\le r\le3R\), write \(h_n=h_n^{(1)}\). Then
\[
   |h_n(kr)|\le [C(n+1)]^{n+1},\qquad
   |h_n(kr)/h_n(kR)|\le C\,2^{-n-1}.
\]
The first follows by the three-term recurrence. For the second, the modulus polynomial in **sp-j5.md** §3 follows directly by differentiating the equation for \(rh_n(r)\) three times in squared modulus. In its notation \(c_{n,n-l}/c_{nn}\le (2/n)^l/l!\) for \(n\ge1\). Bound the numerator by its value at \(2kR\), factor out its top inverse power, and bound the denominator below by its top inverse power. This gives the stated bound with a fixed factor at most \(\exp(4k^2R^2)\); degree zero is immediate. This use of the polynomial does not require the numerical certificate in that file.

Truncate at degree \(\lfloor c T/\log(2+T)\rfloor\) with \(c>0\) sufficiently small. The low degrees have \(L^2\) norm on the annulus bounded by \(C\exp(-T/2)\) for large \(T\). The rest have norm at most \(C\exp(-c'T/\log(2+T))\) by the estimate at \(R\). Interior elliptic estimates give the same latter bound for the sup norm on a fixed ball in a smaller annulus.

## 3. Returning to the entire exposed wall

Use the preliminary small global graph from §1. Fix a sufficiently small positive height \(t_0\) in the uniform normal tube of \(A\). By reducing the threshold on \(D\), take \(\|h\|_{C^1}<t_0/10\). Both exteriors lie above their graphs in the charts. Above the outer wall \(X_0=Y+\max(0,h(Y))\nu_A(Y)\), each \(X_s=X_0+s\nu_A(Y)\) for \(0<s\le t_0\) has clearance at least \(c s\) from both solids, by the uniform graph bounds. The balls at \(s=t_0\) are connected to the exterior observation ball by uniformly many interior balls of uniform positive radius after shrinking their radii if necessary. To verify this, a sequence violating such a bound as \(D\to0\) would converge with the two bodies equal and with the observation point and each selected roof point in the same connected exterior. A fixed path in that exterior has a compact image with positive clearance and still works for all sufficiently large indices, after short endpoint adjustments. More explicitly, if no uniform bounds held for any sufficiently small threshold, take \(D_i<1/i\) that cannot be joined with clearance \(1/i\) and at most \(i\) balls with neighboring overlap bounded below on their scale. A finite covering of the limiting path by balls of fixed radius contradicts this choice. Hence these roofs and the intervening local vertical intervals are in \(E\), and every point of \(\partial E\) has such a representation.

To quantify the propagation, \(e^{kx_4}\Re(\eta W)\) is harmonic in one more real coordinate. On overlapping interior balls one propagates a power of a small sup norm at each step. Indeed the squared spherical mean of a harmonic function is a sum of nonnegative multiples of \(r^{2l}\) by its harmonic expansion, and is log convex in \(\log r\). Interpolation at three fixed radii and the Poisson bound on a smaller concentric ball give
\[
        \sup_{B_{2r}}|V|\le C(\sup_{B_r}|V|)^\theta
\]
when \(B_{8r}\) lies in the common fluid and the function has the uniform global bound there, with \(0<\theta<1\) and constants independent of \(r\le t_0\). Apply the harmonic statement to the lift centered at extra coordinate zero. The larger real-space bound is uniform by continuous dependence up to the individual walls. The fixed chain to the roof costs a fixed positive power. From the roof to \(X_s\) use scales comparable to the distance to the wall, with a fixed sufficiently small ratio of step length to clearance. The count is at most \(C(1+\log(t_0/s))\). The multiplicative constants under the repeated power estimates stay bounded since \(\sum\theta^i<\infty\). For some \(p>0\) we thus obtain
\[
       |V(X_s)|\le C\exp[-c s^p T/\log(2+T)] .                     \tag{B3}
\]

For any fixed integer \(m\) interpolate the one-sided function of \(s\) at \(s=u,2u,\ldots,mu\) back to zero. Both true fields have uniform \(m\)-th derivative bounds through the closed fluid side. The error of this extrapolation is at most \(C_m u^m\), and the coefficients of the values depend only on \(m\). Take \(u=T^{-1/(2p)}\), at large enough \(T\). By (B3) the values are exponentially small in \(\sqrt T/\log(2+T)\). Thus \(\epsilon\le C_L T^{-L}\) for any fixed \(L\). Bounded ranges of \(T\) are absorbed by increasing the constant. Applying (A3) with one fixed positive exponent, and choosing the power of \(T\) accordingly, proves (B1).

## 4. Consequence for actual sampling

In the fixed mirror setup with an exterior access path for the **sampling cone** as in the main MT finite-block estimate (**tail.md**), that estimate gives \(D\le C N^{-c}\) after \(N\) successful sign pairs with the original schedule. On any compact family covered by that estimate, the presence of even one exposed auxiliary site with the reduced same-facing condition therefore implies
\[
             \|h\|_{C^j}\le C_{j,L}(1+\log N)^{-L}
\]
for all fixed \(j,L\) and all sufficiently long successful prefixes. Here \(h\) is the entire boundary graph. For the alternative schedule there, \(D\le C\exp(-cN^{1/12})\) yields arbitrary inverse powers of \(N\). In particular a positive lower bound on \(|A\triangle MA|\), or the maintained right-angle crossing at the observation point, bounds the length of the successful prefix. An exposed opposite-side narrow gap already provides the positive \(D\) lower bound from §1. These applications require the indicated finite-block input. The theorem itself concerns full complex FF4 data without a sampling assumption.

Consequently replacing disjoint illumination parts by exactly common exposed walls, or by arbitrarily close same-facing exposed returns within a single compact geometry family, cannot continue the proposed mirror construction indefinitely with a nonzero core contrast. Neither a number of controls nor the incident-to-field multiple-return operator was truncated to obtain this conclusion. Genuinely transverse supports with angles kept away from tangency and ordered parts at non-small separation can escape these tests. The constants cannot be transferred across families with deteriorating smooth bounds, topology or reach.
