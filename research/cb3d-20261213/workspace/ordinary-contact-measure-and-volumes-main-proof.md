# Ordinary contacts alone bound the sum of the volumes of all realizers outside a natural axial core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\) and \(d=e_3\), choosing Euclidean coordinates about an axis parallel to the incident direction and normalizing the constant incident phase. Suppose one attainable column has rotationally invariant end total and a single-valued real spatial Helmholtz continuation \(U\) in the exterior of a smooth rotational core \(C\), smooth up to that core from the fluid side. The core has all the topology and regularity hypotheses on original solids, meets the axis, and no real analytic Helmholtz germ through any point of its wall agrees with this continuation nearby on the exterior side. No zero trace is assumed there.

Let \(K\) be the closed signed disk section of \(C\), in \(\alpha=r+iz\) with signed radius \(r\) and axial height \(z\), and \(E=\mathbb C\setminus K\). Use the continuation of \((U,\bar U)\) from the real exterior into independent \((\alpha,\beta)\in E\times\bar E\) on the two-sheeted cover in the appendix, with \(\bar E\) denoting the conjugated open set. Put
\[
 g=\log|\Phi|,\qquad \Phi:E\longrightarrow\{|w|>1\},
\]
using the exterior conformal map normalized at infinity. We use boundary values and derivatives from the open side. Write \(\beta(\psi)\) on \(\partial\bar E\) in angle \(\psi=\arg\overline{\Phi(\bar\beta)}\).

For each \(\psi\) consider all zeros of the pair with \(\beta=\beta(\psi)\) and \(\alpha\in E\) on either determination, using the smooth edge values. There is **at most one** counting sheets for almost every angle. Write \(P(\psi)=\alpha\) there if present. Let \(\lambda\) be the image by \(P\) of \(d\psi\) restricted to this set of existence, ignoring the exceptional null set. Its mass is at most \(2\pi\). In particular this measure uses **only** contacts at which the first coordinate stays in the open exterior.

Every original realizer \(H\) contains \(C\) and has a signed meridian oval \(\Gamma_H\). The following estimates hold for every finite set of distinct realizers of the given column, with no restriction on trace contacts or the number and dynamics of simultaneous approaches to both edges.

1. For every continuous nonnegative subharmonic function \(q\) in \(E\), continuous with value zero at \(\partial K\) and of at most polynomial growth at infinity,
\[
         2\sum_H\int_{\Gamma_H\setminus\partial K}
                       q(\alpha)|\partial_n g|\,ds
                             \ \le\ \int_E q\,d\lambda ,              \tag{S1}
\]
where \(n\) points out of the oval. In particular if \(\lambda\) has bounded support in the plane, every entire section lies in the filled hull of \(K\cup\operatorname{supp}\lambda\), i.e. the compact set with all bounded complementary components filled in.

2. Define, for \(s\ge0\),
\[
  M(s)=\max_{0\le g(\alpha)\le s}
                \frac{\pi|\Re\alpha|}{|\nabla g(\alpha)|^2},\qquad
  J(\rho)=\int_0^\rho M(s)\,ds,\qquad
                         B=\tfrac12\int_E J(g)\,d\lambda .
\]
The maximum includes the edge of the exterior. Then
\[
                          \sum_H |H\setminus C|\le B .                \tag{S2}
\]
The integrals on the right in (S1) and (S2) may take the value \(+\infty\). If \(B<\infty\), the number of original realizers is at most
\[
                    1+\left\lfloor B/V_k\right\rfloor,\qquad
                  V_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
In particular \(B<V_k\) gives uniqueness at this single experiment, even when many joint contacts occur. If \(\lambda=0\) the realizer has to be the core.

The axial natural-core assumption and the quantitative test on the ordinary contacts have not been established for general data.

## Proof

### 1. Geometry and choice of the test

We include the earlier unweighted proof as an appendix for the analytic continuation and local geometry. In Sections 1–3 there, every realizer is rotational and contains \(C\), the actual \(U\) agrees with each of its totals on the whole own exterior, and the two-sheeted meridian pair has smooth one-coordinate edge limits. The ordinary contact result in Section 3, with the coordinates interchanged, gives the asserted almost-everywhere count. In addition, almost everywhere a contact is simple in the open coordinate for one of the entries. The contact relation over compact parts of the open coordinate is closed on the cover. Exhaust by compact sets, using countably many local charts. Existence and the inverse images of open sets on the unique-contact part are measurable by compact projection and countable union. The same procedure for two distinct points separated by a positive distance on compact parts gives measurability of the multiple-contact set.

On the normalization \(\mathcal S\) of the reduced union of common curves on this cover set
\[
          u=g(\alpha),\qquad v=g(\bar\beta),\qquad
          f=\min(u,v),\qquad \mu=-\Delta f\ge0.
\]
Both \(u,v\) are positive harmonic by Section 2 of the appendix, with nonconstant projections. We use Laplacian times area in conformal parameters. Section 7 there gives, along each realizer off the core, density \(2|\partial_n g|\) for the jump measure in the \(\alpha\) coordinate wherever the normal derivative is nonzero, apart from a length-null set. Distinct ovals cannot count the same positive length. Thus to prove (S1) it suffices to show \(\int_{\mathcal S}q(\alpha)\,d\mu\le\int_E q\,d\lambda\).

The estimate at infinity (Section 2, proof of (7)) says that at simultaneous zeros escaping in modulus the smaller coordinate modulus is little-oh of the larger and the real part of the larger coordinate is little-oh of its modulus. Choose a positive integer \(l\) with \(4l\) larger than the polynomial growth exponent of \(q\). Then the harmonic function on \(\mathcal S\)
\[
                  L=C_0+\Re(\alpha^{4l}+\beta^{4l})
\]
is at least one for a suitable constant \(C_0\), and is asymptotic to the larger modulus to the power \(4l\) at infinity. Use the weight
\[
                       Q_\epsilon=(q(\alpha)-\epsilon L)_+
\]
with \(\epsilon>0\). This is continuous nonnegative subharmonic on \(\mathcal S\). Its support is confined to bounded coordinates and, crucially, to the first coordinate in a compact subset of \(E\), because \(q\) tends to zero at the edge and \(L\ge1\). The same bounds hold in limits on its support. This subtraction avoids a product of subharmonic cutoffs and removes simultaneous boundary approaches without a valence estimate.

### 2. Integrating the weighted jump

For all sufficiently small regular \(t>0\), on the support of \(Q_\epsilon\) the set \(f=t\) is just \(v=t\) and \(u>t\). Indeed \(u\) is bounded below there. Choose \(t\) avoiding the countably many critical values of \(v\). We have
\[
          \int_{\{f>t\}}Q_\epsilon\,d\mu
               \le \int_{\{v=t\}}Q_\epsilon|\nabla v|\,ds .          \tag{S3}
\]
To verify this use the distributional Laplacian of \((f-t)_+\), which on a neighborhood of the weight support equals \(-{\bf1}_{\{f>t\}}\mu\) plus the positive jump of density \(|\nabla v|\) at \(v=t\). This follows by the usual harmonic level computation there and locality elsewhere. Pairing with the weight equals the integral of \((f-t)_+\) against \(\Delta Q_\epsilon\), hence gives a nonnegative value. For rigor the intersection of the two closed supports is compact, by properness on compact parts of the open product. Insert a smooth compact cutoff one near the intersection on \((f-t)_+\). Its derivatives introduce no terms on the weight support. A continuous function with measure Laplacian and compact support can be approximated uniformly here with weakly convergent measure Laplacians of uniformly bounded variation: decompose with a smooth partition in conformal charts and convolve there. The cutoff function times \((f-t)_+\) is locally Lipschitz so the partition terms have measure Laplacians as well. This proves the symmetric integration by parts with the continuous subharmonic weight.

Project the right hand side of (S3) to the smooth level \(g(\bar\beta)=t\), with exterior angle \(\psi\). The element \(|\nabla v|\,ds\) pulls back \(d\psi\) in absolute value at a regular level by conformality. Count each normalized inverse point separately. Only a fixed compact range of the open coordinate \(\alpha\) enters the nonzero integrand. These counts are uniformly bounded for fixed \(\epsilon\) as \(t\downarrow0\). Indeed near a fixed boundary target cover this compact range on both sheets by finitely many coordinate disks in \(\alpha\) with boundaries free of zeros of the relevant entry at the limit. Nonidentity in that coordinate at every target and smooth edge limits are proved in Section 2 of the appendix. The argument principle bounds the total count there for nearby targets; at a regular level every distinct normalized inverse point costs at least one order in the entry, since the distinct local graph factors all divide it. A finite target cover gives the uniform bound.

At almost every limiting angle the contact is absent or unique and simple. In the latter case at most one inverse point in this compact range can contribute in the limit, by the implicit function theorem and compactness. Its upper limiting weight is bounded by \(q(P(\psi))\). In the former case the count in this range eventually vanishes. Dominated upper convergence therefore bounds the upper limit of the right hand side by \(\int q\,d\lambda\). Let \(t\downarrow0\) and then \(\epsilon\downarrow0\) on the left by monotone convergence. This proves (S1).

If the measure has bounded support, take the compact plane union of its closed support with \(K\), including any limit points on \(K\). For any point outside its filled hull, a polynomial \(P_0\) has modulus greater than one at that point and less than one on the union (the one-variable polynomial hull theorem, or Runge approximation on the filled hull plus the point). Use \(q=(|P_0|-1)_+\). No open arc of a realizer in the positive set can have \(\partial_n g\) identically zero. Indeed on such a connected arc the conformal angle would be constant by the Cauchy–Riemann equations. The complex branch there with a constant ratio of the two conformal coordinates would extend along the whole graph of that ratio by holomorphic identity on the cover, impossible at comparable infinity by Section 2 of the appendix. Explicitly, if \(\arg\Phi(\alpha)=\theta\) along that arc then \(\widehat\Phi(\beta)=e^{-2i\theta}\Phi(\alpha)\) there, and this graph on \(E\) lifts along every path out to large modulus on the two-sheeted cover. Use a smaller regular subarc to begin. Therefore (S1) confines each oval to the hull and hence also its enclosed section.

### 3. From logarithmic area to volume

The map \(\Phi\) extends smoothly with nonvanishing derivative to the smooth edge, as follows locally by harmonic boundary regularity and the Hopf lemma for \(g\), with its harmonic conjugate. Near infinity \(g=\log|\alpha|+O(1)\) and \(|\nabla g|\sim 1/|\alpha|\). Hence \(M\) is finite continuous nondecreasing (maximize a continuous function over the closed cylinder in log-polar coordinates) and \(M(s)=O(e^{3s})\). Consequently \(J(g)\) is nonnegative continuous subharmonic, zero at the edge, and of at most polynomial growth.

Write \(D_H\) for the open signed section enclosed by \(\Gamma_H\). By divergence and \(J(0)=0\),
\[
 \begin{split}
  \int_{\Gamma_H}J(g)\partial_n g\,ds
       &=\int_{D_H\setminus K} M(g)|\nabla g|^2\,dA\\
       &\ge \int_{D_H\setminus K}\pi|\Re\alpha|\,dA= |H\setminus C|.
 \end{split}
\]
Indeed extend \(J(g)\nabla g\) by zero in \(K\). It is locally Lipschitz with no boundary jump, so arbitrary smooth tangencies to the core require no boundary regularity of the difference set. The last equality uses both signs of the radius. Inserting this test in (S1) proves (S2).

For distinct realizers \(H,H'\) at least one of \(H\setminus\overline{H'}\), \(H'\setminus\bar H\) is nonempty by regular openness. In the first case \(U\) solves Helmholtz there, is nonzero somewhere, and vanishes continuously on its frontier because it agrees with both exterior totals up to their walls and the whole region is outside the core. Nontriviality also follows from the true \(H'\) exterior. On this bounded open set it belongs to \(H^1_0\): truncate by the Lipschitz small-modulus cutoff \((1-\delta/|U|)_+U\), set to zero at zeros. The truncations are compactly supported there, with gradients bounded by a constant times \(|\nabla U|\), and converge in \(H^1\) by dominated convergence and smoothness to the core (the zero set in the region has measure zero). Testing yields Rayleigh quotient \(k^2\). Faber–Krahn and the first ball eigenvalue \(\pi^2/R^2\) give volume at least \(V_k\). Hence \(|H\setminus C|\ge V_k\), or the same holds with the roles reversed. At most one realizer can have excess volume below \(V_k\). Applying (S2) to arbitrary finite lists proves the count, the uniqueness test and the zero-measure conclusion by regular openness.

## Appendix. Analytic continuation, edge regularity, ordinary uniqueness and the real jump calculation

