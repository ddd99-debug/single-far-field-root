# N127. Horizontal passage and cost of earlier peaks at a physical puncture

Retain N119 and N123 on a selected closed common curve \(D\) in the unresolved punctured case. The variables are \(a=ty,\ X=y/t,\ b=1/X,\ Y=1/a\). The two radial determinations are retained. In particular \(M(r)=\max_{|X|=r}|a|\) grows faster than every power and \(G(s)=\log M(e^s)\) is ultimately increasing and convex. No projection is presumed finite at the missing points.

## A passage across every large contour

Let \(D_0\) be the connected normalization of a component with unbounded \(a\), and let \(z_0\in D_0\) have \(a(z_0)=u+iv\), \(u>0,\ |a(z_0)|>8\). Such a choice is available by the rotating near-maxima from N119, on choosing a component from a physical arc and its reflected mate, and if necessary reversing the horizontal sign. The argument works on a reduced union as well, using the component containing the selected point. On **every** bounded open subset \(O\) of the \(X\)-plane containing \(X(z_0)\), some point with \(X\in\partial O\) has \(a=u'+iv,\ u'\ge u\). The same holds for every starting value on the component, with a ray to infinity staying a positive distance from zero. Vertical multiplicity and sheet changes are immaterial.

Indeed on the preimage of \(\bar O\) the values of \(a\) are bounded, and the subset with \(|a|\ge\delta>0\) is compact. Escape with \(X\to0\) and \(|a|\ge\delta\) is impossible by the compact-angle estimate and the uniform little-oh escape in R2243, since \(t^2=a/X,\ y^2=aX\). The remaining assertion follows from properness on compact subsets of the two nonzero coordinates, using the two-sheet change and local normalization. No component in question has \(a\) constant. Otherwise its image in the fiber is open and closed there, contradicting the same exclusion at \(X\to0\). Thus the image of the open preimage of \(O\) is open in \(a\). If no boundary point above the designated ray exists, the image restricted to the ray is also relatively closed by compactness on its finite subsegments. It cannot contain the whole ray, a contradiction.

Equivalently, let \(C>\lvert v\rvert\) and project to \(X\) the roots with \(\Re a\ge u,\ |\Im a|\le C\). The component of this closed projected set through \(X(z_0)\) is unbounded. To see this strengthened version directly, follow \(a=u+t+iv\) on the normalization, starting at \(z_0\). Local complex power charts permit continuous lifting through a critical point in the forward direction without demanding a two-sided analytic selection. More formally, exhaust the curve by compact domains. On each domain the critical set is finite, so there is continuation up to the boundary unless the ray is exhausted, using compactness and isolated preimages at each finite time. Continue step by step to larger domains and cut at first passage out of each. Since the \(a\) values cannot go to zero on the path, escape through every compact set implies unbounded \(X\) by the compactness just proved. Even if a lift has a finite terminal \(a\), its \(X\)-path must leave every compact subset: a bounded subsequence would have a cluster point, with the power chart giving continuation. No endpoint uniqueness of the lift is needed.

## The null series cannot be large radial records on this passage

At a point on this passage write \(s=|X|\). For each sign put
\[
 B_\sigma(X)=\max(1,\sup_{0\le v\le1}|A_\sigma(vX)|).
\]
For large \(s\) and \(|a|\ge 8\), \( |\Im a|\le C\), let \(N\) be any integer with \(N\ge s^3\), \(|a|/(s N)=o(1)\) and \(\sqrt{s|a|}=o(N)\). We have the following stronger, non-record form of the estimate:
\[
 \begin{split}
 |A_\sigma(X)|\ \le\ & C_1\exp\!\big(C_1 N\log(2s)\big)\\
 &+C_1\bigg(\frac{|a|}{sN}+\frac1{s|a|}+2^{-N/2}\bigg)
           \sup_{1/s\le v\le1}v^{-N}|A_\sigma(vX)| .                  \tag{1}
 \end{split}
\]
Constants depend on the fixed experiment and the strip width. In particular take \(N=\lceil s^3+|a|/\sqrt s\rceil\). If on the passage \(\log|A_\sigma(X)|\gg N\log(2s)\) in the sense of a ratio tending to infinity, there must be an earlier point on the **same ray** where the weighted modulus \(|A_\sigma(vX)|v^{-N}\) exceeds its current value by a factor tending to infinity. This is a simultaneous requirement on the two entries wherever each is large.

To prove (1), put \(D_N=\sup_{1/s\le v\le1} v^{-N}|A_\sigma(vX)|\). In the ray norm of N123, \(\|(A_\sigma)_{\ge N}\|_N\le D_N+C_0(2s)^N\). For \(m>N\) the identical computation gives
\[
           \|(A_\sigma)_{\ge m}\|_m
               \le s^{m-N}D_N+C_0(2s)^m .
\]
The radial Taylor terms through \(2\lfloor N/4\rfloor\) and the angular terms through \(N\) are therefore the identity plus an error of at most \(C(|q|^2/N+|\eta|)\) in \(N\)-norm, with \(|q|=k\sqrt{|a|/s}\), \(|\eta|=1/(s|a|)\). The omitted raw exponential Taylor terms with polynomial indices at most \(N\) cost \(O(2^{-N})\) there because \(|q|=o(N)\). For angular index \(j>N\) or radial polynomial index \(l>N\) apply the preceding bound with \(m=\max(j,l)\) to the absolute sum as in N123. The cost relative to \(D_N+C_0\) is at most
\[
 C e^{|q|}\sum_{\max(j,l)>N}(2/|a|)^j(4s|q|)^l/l!
                   =O(2^{-N/2})
\]
since \(s|q|=o(N)\). The low degrees cost at most \(C(2s)^N e^{2|q|}\). The plane side of (N5) and its mate is at most \(C\sqrt{|a|/s}\), which is absorbed in the first term. This proves (1), including small values of the series.

On a normal circle of N119 an unweighted version follows by using disk norms instead: at **every** such passage point there
\[
        |A_+(X)|+|A_-(X)|\le C_2\frac{\log s}{s}e^{L(s)}.            \tag{2}
\]
Indeed take the disk cutoff \(\lfloor L/(4\log s)\rfloor\) as in N119; the radial error is \(O(\log s/s)\) by \(kM(s)\le(2+o(1))L(s)\), and the angular one is \(O(1/s)\). The low terms and the plane are negligible on this scale. Consequently any proposed exhaustion with all sufficiently large boundary points supporting a large record in at least one entry **and** excluding the earlier weighted peak in (1) would rule out this end. A radial first-hit set does not automatically have such a boundary. Past a local maximum a lateral connecting segment can contain points with neither property, and (2) allows loss even when the recorded maxima are huge.

The contour argument uses the radial escape bound of the actual two-entry physical continuation; the quantitative bounds use the two prescribed planes in (N5). A true mixed incident field changes these right sides. This does not prove that the required exhaustion exists.
