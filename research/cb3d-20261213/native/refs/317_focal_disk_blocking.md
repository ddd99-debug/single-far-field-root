# Every equivalent source intersects the lines through the focal disk

Fix a sound-soft ellipsoid with semiaxes \(a_1\ge a_2>a_3>0\), a frequency \(k>0\), and a coefficient-one incident plane. Write \(F\) for its full complex far field, \(\Sigma\) for its closed focal disk, \(P\) for its plane, \(n\) for a unit normal, \(c\) for its center and
\[
   A=\mathcal H^2(\Sigma)
     =\pi\sqrt{(a_1^2-a_3^2)(a_2^2-a_3^2)}.
\]
Hausdorff measure has the normalization agreeing with area in a plane. An equivalent source is a compactly supported distribution whose outgoing solution has far field \(F\). Its support \(K\) may be disconnected, nonrectifiable or extend outside the ellipsoid.

**Theorem.** Each affine line through any point of \(\Sigma\) intersects every equivalent source support \(K\). Among all equivalent sources the least value of \(\mathcal H^2(K)\) is \(A\). Every minimizer satisfies
\[
   \Sigma\subset K,\qquad \mathcal H^2(K\setminus\Sigma)=0.          \tag{1}
\]
There is an equivalent source supported exactly on \(\Sigma\). Thus the intersection of the supports of all area-minimizing equivalent sources is the focal disk itself.

The physical input is the analytic continuation on \(\mathbb R^3\setminus\Sigma\), the two local analytic face germs which fail to glue on every nonempty interior patch, and the explicit equivalent distribution carried by \(\Sigma\). These are proved for the actual ellipsoid far field in [the focal-disk recovery note](resume-ellipsoid-focal-disk-recovery-10.md). The line obstruction applies more generally whenever a bounded planar screen has these two continuation properties and is the closure of its relative interior. The arguments below use neither an incident-field expansion for the competing support nor a convexity condition on that support.

## Lines and unbounded continuation paths

Suppose first that the line \(y+\mathbb Rv\) meets \(P\) transversely at \(y\) in the relative interior of \(\Sigma\), and misses \(K\). Its distance from the compact set \(K\) is positive. All lines parallel to it passing through a sufficiently small open disk \(U\subset\Sigma^\circ\) about \(y\) therefore also miss \(K\). The outgoing potential of the equivalent source is real analytic in this entire open tube. In the far exterior it agrees with the measured physical germ by Rellich's lemma. Each of the two half-tubes, parametrized by \(q+tv\) for \(q\in U\) and either \(t>0\) or \(t<0\), is connected and avoids the disk. Unique continuation along it identifies the common potential with the corresponding one of the two physical germs. Its extension through the central section consequently glues both physical germs on \(U\), which contradicts the disk theorem.

The distance from \(K\) to a line \(y+\mathbb Rv\) is
\(\min_{x\in K}|(I-vv^\top)(x-y)|\), continuous in \(y,v\) for \(|v|=1\). An omitted line tangent to \(P\), or one meeting the disk only on its rim, would therefore give an omitted transverse line through a nearby interior point. This proves the assertion for all lines. In terms of orthogonal projection \(\pi_v\) onto \(v^\perp\), it says
\[
           \pi_v K\supseteq\pi_v\Sigma \qquad(v\in S^2).              \tag{2}
\]
In particular \(\mathcal H^2(K)\ge \mathcal H^2(\pi_n K)\ge A\) by the Lipschitz bound. The explicit single and double layers on \(\Sigma\) attain this value. It remains to characterize equality.

## Equality for arbitrary compact supports

The following geometric proof uses only (2), compactness and equality of area. Translate coordinates so \(c=0\) and let \(\mu=\mathcal H^2|_K\), \(\mu_0=\mathcal H^2|_\Sigma\), with \(\mu(\mathbb R^3)=\mu_0(\mathbb R^3)=A\).

For each \(v\) transverse to \(P\), every Borel set \(B\subset v^\perp\) satisfies
\[
 \begin{split}
   (\pi_v)_\#\mu(B)
       &\ge \mathcal L^2_{v^\perp}(B\cap\pi_v\Sigma)\\
       &= |n\cdot v|\,(\pi_v)_\#\mu_0(B).                            \tag{3}
 \end{split}
\]
Indeed \(\pi_v(K\cap\pi_v^{-1}B)=B\cap\pi_vK\), and orthogonal projection has Lipschitz constant one. The second equality is the constant area Jacobian for the planar map \(\pi_v|_P\). In particular \((\pi_n)_\#\mu=\mu_0\), since (3) with \(v=n\) already exhausts the mass. For general transverse \(v\) the difference in (3) is a positive measure of mass \(A(1-|n\cdot v|)\). Testing by a complex exponential gives
\[
   |\widehat\mu(\xi)-\widehat\mu_0(\xi)|
          \le 2A(1-|n\cdot v|)
            \qquad(\xi\cdot v=0).                                   \tag{4}
\]
Here hats denote Euclidean Fourier transforms with kernel \(e^{-i\xi\cdot x}\).

Fix \(0\ne\eta\in P\), put \(\xi_s=\eta+sn\) and choose
\[
        v_s=\frac{n-s\eta/|\eta|^2}{\sqrt{1+s^2/|\eta|^2}} .
\]
Then \(\xi_s\cdot v_s=0\). The right side of (4) is \(O_\eta(s^2)\), and the two transforms agree at \(s=0\). Differentiating there is justified by compact support. Since the height \(\ell(x)=n\cdot x\) vanishes on \(\Sigma\), it follows that
\[
       \int \ell(x)e^{-i\eta\cdot\pi_n x}\,d\mu(x)=0
                    \qquad(\eta\in P).
\]
Continuity covers \(\eta=0\). Fourier uniqueness for finite signed measures in the plane gives
\[
                         (\pi_n)_\#(\ell\,\mu)=0 .                   \tag{5}
\]

For completeness, the fiber-counting bound in the equal-area case holds without rectifiability:
\[
  \int_P \#\bigl(K\cap\pi_n^{-1}\{q\}\bigr)\,dq
                     \le \mathcal H^2(K).                            \tag{6}
\]
For \(\delta>0\) let \(N_\delta(q)\) be the maximum number of points in that compact fiber separated by distances at least \(\delta\). It is Borel measurable since \(\{N_\delta\ge j\}\) is the image of a closed subset of the compact \(K^j\). Cover \(K\) by countably many sets of diameters strictly below \(\delta\), replacing them by their closures. No cover element contains two of the separated points. Hence \(N_\delta\) is bounded by the sum of the indicators of the projections of the cover elements. Their projections have planar areas bounded by \(\pi\,\mathrm{diam}^2/4\) by the planar isodiametric inequality. Smaller-diameter covers whose costs approach the normalized \(\mathcal H^2(K)\) now give \(\int N_\delta\le\mathcal H^2(K)\). Monotone convergence as \(\delta\downarrow0\) proves (6). [Maggi, Ponsiglione and Pratelli, equation (1.1)](https://cvgmt.sns.it/media/doc/paper/898/IsodiametricMPP.pdf)

By (2) the multiplicity in (6) is at least one at every point of \(\Sigma\). Equality of total area therefore makes it exactly one for almost every \(q\in\Sigma\) and zero almost everywhere else. On these single-point fibers let \(z(q)\) be the height of the unique point. This is measurable, for instance by taking the maximum height over the compact fiber on \(\pi_nK\), an upper semicontinuous function there. Because \((\pi_n)_\#\mu=\mu_0\), exceptional fibers have zero \(\mu\)-measure in total. Consequently (5) is the equality \(z(q)\,d\mu_0(q)=0\). Thus \(\mu\)-almost every point of \(K\) lies on \(\Sigma\), and in fact \(\mu=\mu_0\). Every neighborhood of every point of the closed disk has positive \(\mu_0\)-measure. Closedness of \(K\) now gives \(\Sigma\subset K\), proving (1).

The possible zero-area remainder in (1) occurs for genuine equal-far-field distributions. For \(x\notin\Sigma\), add \(-(\Delta+k^2)\delta_x\) to the disk source in the convention \(-(\Delta+k^2)s=\sigma\). Its outgoing solution adds \(\delta_x\), with zero exterior field and zero far field, and the new source support is \(\Sigma\cup\{x\}\).

## Physical walls and the scope of the conclusion

For a bounded smooth sound-soft obstacle \(B\) with this datum, the physical boundary-layer representation gives an equivalent source supported on \(\partial B\). Every line through the disk therefore meets the wall. For any unit \(v\), Sard's theorem and local graph integration for the projection of the smooth compact surface give
\[
     \int_{\partial B}|\nu_B\cdot v|\,dS
        \ \ge\ 2\mathcal H^2(\pi_v\Sigma)
        \ =\ 2|n\cdot v|A .                                         \tag{7}
\]
Indeed at almost every projected point the fiber intersects the surface transversely. A transverse line hitting the boundary of a bounded smooth domain must enter and leave it, giving at least two intersection points. Integrating the count gives the left side. The inequality uses no convexity or original ellipsoidal symmetry of \(B\). For a smooth bounded body one in fact has \(\mathrm{area}(\partial B)>2A\) by (7) at \(v=n\), since its compact boundary also has a nonempty open patch with \(|\nu_B\cdot n|<1\).

Properties (2) and (7) concern supports and walls for this measured field. The proof supplies no such planar disk for a general prescribed smooth obstacle. The unrestricted original one-plane, one-frequency inverse obstacle statement remains **OPEN / NOT_LEAN_FORMALIZED**.
