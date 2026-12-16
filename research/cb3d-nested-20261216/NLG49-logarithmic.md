# NLG49-1. The full logarithmic fiber trace and the actual survivor tail

Use the genuine finite expanding alternative of NNT42-1 on the one-sheet disk with nondegenerate omitted continuum, not an arbitrary correspondence in the proof of the ordinary bound below. Use the same real disk chart on both physical coordinates $z+i\rho,z-i\rho$, writing $X,Y$ for the disk values. Write $t(X)=-\log|X|$, $m=\min(t(X),t(Y))$ and $\nu=-\Delta m$. Write $M$ for the set of input angles carrying an ordinary output $b(\xi)\in\mathbb D\setminus\{0\}$, unique a.e. by NLT43-4. The set is defined from the retained normalized curves only. By N301 (first paragraph) the actual rims are interior to the chart. Use $d\ell=d\theta/(2\pi)$, $P_x$ for the probability Poisson extension, and
\[
 G(x,b)=\log\left|\frac{1-\bar b x}{x-b}\right|,
 \qquad -\Delta_x G=2\pi\delta_b .
\]

The following formula concerns **every** normalized fiber member, including the opposite-active members and all real or extra ties. At regular disk values $x$ use multiplicities, and read the identity area a.e.:
\[
 F(x):=\sum_{X=x} t(Y)
       =P_x[1_M t(b)]-\int_M G(x,b(\xi))\,d\ell(\xi).
                                                               \tag{1}
\]
In particular $1_M t(b)$ is integrable. The circular means are known exactly, for a.e. $0<r<1$:
\[
 \int_{\mathbb T}F(r\omega)\,d\ell(\omega)
                 =\int_M (\log(r/|b|))_+\,d\ell.                 \tag{2}
\]
A nonnegative subharmonic representative has value zero at the disk pole. Its supremum for $|x|<r<1/4$ is at most $4\int_M(\log(2r/|b|))_+\,d\ell$; the same upper bound holds for the original fiber sum, at **every** ordinary point in this disk, interpreted by normalization multiplicity. Thus an actual high escape into $|X|<r$ requires ordinary survivors in $|b|<r$ on a set of positive length. In fact
\[
 \inf_{\mathcal C}|X|=\operatorname*{ess\,inf}_M |b|.
                                                               \tag{3}
\]
These claims also apply separately on a retained component invariant by exchange, with its own actual mark set.

## Proof

By NLT43-1 and the finite collar, $m$ is a bounded minimal potential, the support of $\nu$ is compact, and the full charge is finite. On the genuine collar write $Y_j(x)$, $1\le j\le d$, for its active roots with $t(Y_j)>t(x)$. The harmonic function $\sum_j t(Y_j(x))$ has absolutely continuous outer boundary measure by N293, N295, NLS45-09 §§1–3 and NLS45-10. Its boundary density is $1_M t(b)$: on ordinary projected motion all $d$ active labels have their actual limiting values, on a circle arrival the height is zero, and ordinary outputs are unique over the given input. Equivalently use the boundary limits of the symmetric holomorphic coefficients, the ordinary lists of NLT43-1 §2 and the collar condition. This use of absence of singular height measure, including on a separate component by nonnegativity, is essential. Compact tests of holomorphic functions of $Y$ alone would not suffice.

On the punctured disk put
\[
 A(x)=\sum_{X=x}(t(Y)-t(X))_+ .
\]
On each compact subannulus the contributing part with ties included is proper by the compact-fiber estimate NNT42-1 and the active inequality. Thus $A$ is continuous and subharmonic locally, with $\Delta A=X_*\nu$ by tracing the positive part and conformal change. One can use finite local proper projections around each contributing fiber point and discard a term on the nonpositive side. There are no isolated charges at ramification points by continuity. Near zero $A=0$ by compactness of the positive superlevels of $m$ (NLT43-1 §1). Thus the distributional relation extends to the disk. In the outer annulus $A=\sum_j t(Y_j)-d\,t(x)$, so harmonic representation after adding the compact source potential gives
\[
 A(x)=P_x[1_M t(b)]-\frac{1}{2\pi}\int G(x,X)\,d\nu.
                                                               \tag{4}
\]
Indeed the harmonic function on the whole disk obtained by adding the potential is nonnegative, and the compact potential has zero outer boundary measure.

By NLT43-1 §2 (4), $\sum_{X=x}m$ a.e. is that compact potential **minus** the potential of the interior $X$ arrivals from the full source $\nu$. Every interior $X$ arrival has $Y$ dying with its price $m/t(Y)$ exactly one. Hence their law is the pushforward of $1_M d\theta$ by $b$, by NLT43-1 §2, NLT43-4 and exchange. Adding (4) proves (1). In particular there is no residual source from the two real loops left in this full trace.

Circular averaging of $G(x,b)$ gives $\min(-\log r,t(b))$, hence (2). The right side of (1), a Poisson extension less a finite Green potential, is subharmonic. It is nonnegative by its a.e. identity and the upper semicontinuity of that representative. Its value at zero is exactly zero by integrability. The submean inequality in a disk of radius $r$ about any point with modulus less than $r$, followed by (2) on the centered disk of radius $2r$, proves the supremum bound. At exceptional projection values any finite set of fiber contributions persists in a neighborhood with continuous sum by local properness. Its sum is therefore controlled by the same upper bound. If $|b|\ge r$ a.e., the same argument using (2) on all smaller circles gives no fiber over $|x|<r$. Conversely any strict lower bound for $|X|$ passes to essential limiting values by actual projected arrivals. This proves (3).

## A signed finite-radius test

No first moment of $1/b$ is needed. Write $H(\xi)=1_M t(b)$ and $\widehat H(1)=\int H\bar\xi\,d\ell$. Then
\[
 \left|2\widehat H(1)+\int_M\bar b\,d\ell
       -\int_M\frac{\bar b}{\max(r^2,|b|^2)}\,d\ell\right|
                   \le {2\over r}\int_M(\log(r/|b|))_+\,d\ell .
                                                               \tag{5}
\]
This follows by taking the first angular coefficient of (1), using the inside or outside Laurent expansion of $\log|x-b|$ as appropriate and bounding the coefficient by (2). Truncation or circular integration of the logarithmic singularity allows a.e. radii, and continuity gives every radius. If $1_M/|b|\in L^1$, the right side tends to zero by $\log(r/|b|)\le r/|b|$ for $|b|<r$. Then $\int_M (1/b-\bar b)\,d\ell=2\widehat H(1)$. Without a tail estimate this limiting equality for ordinary integrals would not follow. In particular the $O((1+\log(1/t))^{5/2})$ interior bound on physical roots in NLS45-09 is not a uniform $L^1$ estimate.

The unscaled log-period balance itself is compatible with abstract annuli such as N68. The physical use in (1) is the extinction of singular log height on the actual collar, whose high-label argument uses the unit plane and fails with the genuine additional R998 belt (NRY47-6 §2).
