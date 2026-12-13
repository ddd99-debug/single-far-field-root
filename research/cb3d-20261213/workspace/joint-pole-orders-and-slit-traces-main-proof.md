# One-plane identification on every algebraic curve of physical wavevectors, including simultaneous changes of frequency and angle

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any original smooth reference \(A\). For a real wavevector \(p\ne0\) let \(k=|p|,\ d=p/k\), so the illumination is \(e^{ip\cdot x}\). On **each real algebraic curve of wavevectors** the set of points permitting even one different original competitor with the identical full complex column is locally polar in the complexified curve parameter on the regular real arcs. In particular its length is zero on every such curve. The competitors may depend arbitrarily on the point. This includes every displaced straight line, and permits both the frequency and incident direction to vary along a curve chosen after the reference has been fixed.

More precisely use a compact connected Riemann surface with meromorphic \(\lambda,p_1,p_2,p_3\), nonconstant \(p\), satisfying \(p\cdot p=\lambda^2\), and remove the finite set of their poles. On real arcs where \(p\) is real and \(\lambda>0\), the exceptional set is contained in a polar set of parameters (locally, including all the arcs at once). The algebraic formulation follows by taking projective normalization and adjoining the square root if necessary. Singular points of the original curves and isolated real points cost only a finite set. At a nonconstant parametrization ramification can likewise be discarded.

Only the one plane at the point in question is measured. This is an exceptional-set theorem. It leaves the original question at a single arbitrary prescribed point open.

## Proof

### The family and the free end

Denote the punctured parameter surface by \(M\), its points by \(t\). Bounded-above subharmonic functions on \(M\) are constant by removability at the punctures. We use the path lemma in the appendix for this \(M\). Write \(U_+\) for the true family with incident \(e^{ip\cdot x}\), continued with frequency \(\lambda\), and \(U_-\) for the family at \((-p,-\lambda)\). They are conjugate on real space at the physical parameters. Their meromorphic dependence, after clearing frequency poles by the factors \(h(\lambda),h(-\lambda)\) of the appended frequency proof, gives holomorphic spatial families on initial charts. In that proof the incident cutoff source is simply replaced by
\[
       f=(-\Delta-\lambda^2)(\psi e^{ip\cdot x})
\]
for the plus family, and with opposite signs for the minus family. The same meromorphic solution operators work on these sources. In detail, the zeros of \(h\) are chosen only in the lower half-plane to remove all possible poles of the localized solution operator of the fixed boundary problem, of sufficient orders, using the meromorphic Fredholm construction there. Upper half-plane and real regularity hold for arbitrary compact volume sources by the decaying resolvent in the upper half-plane, outgoing uniqueness and the layer construction on the real axis (including the static decaying solution). At negative real frequency use conjugation. Thus \(h(\lambda),h(-\lambda)\) never vanish simultaneously.

Use a real open patch of observation directions \(\omega\) chosen as follows. At each deleted point let \(m\ge1\) be the largest pole order of the entries of \(p\). The order \(q\) of a pole of \(\lambda\), taken as zero for finite \(\lambda\), satisfies \(q\le m\). Choose the patch with compact closure avoiding cancellation of the coefficient of order \(m\) in
\[
                              L(t)=\lambda(t)-p(t)\cdot\omega .
\]
This just avoids finitely many proper real analytic sets by the nonzero leading vector of \(p\). The end formulas for \(x=\omega/z\) are
\[
          U_\pm=e^{\pm i p\cdot\omega/z}
                     +z e^{\pm i\lambda/z} a_\pm(z,t).              \tag{V1}
\]
The \(a_\pm\) multiplied by the respective \(h\)'s are holomorphic through \(z=0\) locally in \(t\), on one fixed disk \(|z|<\epsilon\), also locally in complex angular coordinates. This follows by the compact-source formula in the appendix.

At fixed \(\omega\) let \(\mathcal C\) be the reduced union of common curve components of \(h(\lambda)U_+=h(-\lambda)U_-=0\) in \(0<|z|<\epsilon,\ t\in M\). They lie in
\[
             h(\lambda)h(-\lambda)
                 -z^2(h(\lambda)a_+)(h(-\lambda)a_-)=0 .            \tag{V2}
\]
There is no component with \(t\) constant. One of the factors \(h\) is nonzero, and dividing out its outgoing exponential would equate \(e^{\mp i L/z}\) to a function vanishing at zero, impossible even if \(L=0\). There is no component with \(z\) constant by (V2) at a fixed physical parameter for small \(\epsilon\). We assume a physical arc exists throughout the proof. As \(z\to0\), all points on \(\mathcal C\) escape compact subsets of \(M\). Indeed any finite limit must be a zero of one multiplier. In the nonconstant \(\lambda\) case these are isolated parameters. The constant case has none. Locally (V2) gives finitely many Puiseux branches in \(z\) about such a limit. Along each, after uniformizing \(z=w^a\), the equation for the sign with nonzero multiplier at the limit would equate an exponential of a meromorphic germ to a holomorphic function vanishing at zero. Neither a pole nor a removable exponent allows this. To apply the identity, decompose the reduced product equation into branches and use that every one-dimensional common component locally contains an open piece of such a branch. Thus, for small \(|z|\), the analysis can be done separately in each disjoint puncture disk with no points of the common curves near its outer circle.

### Counts and traces at a puncture

Use a local uniformizer \(u=0\) at a puncture. When \(q>0\) choose it so that \(\lambda=u^{-q}\) exactly. We record two polynomial bounds, with an exponent \(B<\infty\) which may be increased finitely many times.

1. For each \(z\) small and nonzero, on \(1/(2T)\le |u|\le 1/T\) the number of common curve points in that fiber with projection multiplicities is \(O(T^B)\), uniformly in \(z\), for \(T\) large.
2. On compact base disks in \(0<|z|<\epsilon\), in the same annulus, the area of that reduced curve for the metric \(|dz|^2+T^2 |du|^2\) is \(O(T^B)\).

Here are details for these assertions when no global bound on the multipliers has been assumed. Use the disk determinants of (5)–(6) of the frequency proof below, with frequency radius \(R_T=C T^m\) enlarged to cover the compact part of \(M\) and all puncture charts cut off at \(1/(8T)\) in their local coordinates, taking the maximum \(m\) over punctures for this purpose. On that region \(|p|+|\lambda|\le C' R_T\). Set
\[
  P_T=D_{R_T}(\lambda)D_{R_T}(-\lambda)
         -z^2 (D_{R_T}(\lambda)a_+)(D_{R_T}(-\lambda)a_-).
\]
It is holomorphic with \(\log |P_T|\le C T^b\) for some finite \(b\), on the indicated region times \(|z|<\epsilon\), by the same estimates as in (5) with the new incident norm at most \(\exp(C R_T)\). It vanishes on the common curve, by analytic continuation from parameters off the discrete poles. For constant \(\lambda\) one can take the determinants to be one and use directly the fixed physical solution operator. There is a fixed physical point \(t_0\) with
\[
                      \log |P_T(z,t_0)|\ge -C T^b
\]
uniformly in this \(z\)-disk after shrinking. In the nonconstant case choose \(t_0\) so \(I+K(\pm\lambda(t_0))\) of (6) are invertible, avoiding a discrete set by the invertibility at frequency zero. The finite determinant factor \(I+\Pi K V^{-1}=(I+K)V^{-1}\) at these two fixed frequencies has inverse of uniformly bounded norm, since \(V=I+(1-\Pi)K\) has bounded norm there. Its restriction to the finite projection space therefore has all singular values bounded below by a fixed positive number, and its rank parameter is at most polynomial in \(T\). At this point \(1-z^2 a_+a_-\) is bounded away from zero by (V1) on a smaller disk. This proves the lower bound.

For each \(z\) apply the submean inequality in the parameter coordinate to the nonnegative superharmonic deficit \(C T^b-\log |P_T(z,\cdot)|\), with the constant enlarged. From the bound at \(t_0\) we get integral bounds polynomial in \(T\) on a fixed compact core and then on the scaled annuli in each puncture. To spell out uniformity, cover paths from \(t_0\) to fixed puncture annuli by finitely many coordinate disks with smaller overlapping disks. An integral bound on a disk supplies a point of bounded deficit (up to a fixed factor) in any predetermined subdisk of a fixed relative radius. Use the mean inequality centered there on a larger disk still in the chart to get the next integral average bound. One can subdivide each path in equal small steps within coordinate charts with larger compact margins and change charts on a fixed overlap, with bounded area distortions. In the puncture chart repeat this on dyadic rings scaled to unit size. A fixed finite chain covers a ring and reaches a disk in the next one, using disks contained in a fixed enlargement away from zero. More explicitly, in each ring use radii at most one sixteenth of the inner radius, advance by at most one fourth of this disk radius and choose the averaging center within one fourth of the radius about the preceding center, using the mean inequality at up to twice that radius. The cost in integral averages is bounded by a fixed factor per ring. There are \(O(\log T)\) rings down to the desired annulus, including a fixed enlargement of it. Thus in the scaled coordinate \(Tu\) the integral of \(|\log|P_T||\) on an enlarged annulus is \(O(T^B)\) for a fixed finite \(B\), uniformly in \(z\).

The one-dimensional zero counting formula with a smooth cutoff on this enlarged annulus now gives assertion 1, since the common curve divides \(P_T\) locally and no fiber equation is identically zero. Integrating the log bound in \(z\) and applying Poincaré–Lelong with smooth cutoffs on a slightly enlarged compact base disk times the enlarged scaled annulus gives assertion 2 as in the appendix. Exponents can be uniform for the compact base disks, with constants depending on the disks.

We will use the following consequence. On an open region of the base consider the portion of the reduced curve at this puncture, possibly selected by angular inequalities with **no finite points on their cutting boundaries**, locally over the region. For any holomorphic weight bounded by \(C|u|^j\) there, \(j>B+2\), locally uniformly over the base, its sum over the fiber with multiplicities is holomorphic. This follows by summing the dyadic bounds and cutting off at \(|u|\simeq T^{-1}\): on the finite part use the Weierstrass trace, and the distributional \(\bar\partial\) of the sum with cutoff costs \(O(T^{B-j})\) because the cutoff has bounded differential in the stated scaled metric. Equivalently integrate by parts on the normalization against a compactly supported base test form as in the appendix. Uniform convergence on compact sets and the same argument apply for holomorphically varying exponents on compact subsets of the allowed range.
### A forbidden ray for a joint monomial

At the chosen puncture write \(L=c u^{-m}(1+O(u))\) with \(c\ne0\). We claim that for sufficiently small \(0<|z|<\epsilon\) the following monomial (multiplied by \(-i\) when \(q=0\))
\[
                             W=z u^{m-q}/c                            \tag{V3}
\]
on the common curve avoids the **positive** real ray. The case \(m=q\) is included. It is enough to argue for each fixed \(\omega\).

If \(q=0\), then the two signs of the fixed-obstacle resolvent at the finite limiting frequencies have at most meromorphic losses in \(u\). In case of constant frequency they are regular. Away from the puncture there are no other poles nearby, after shrinking. Both amplitudes are bounded by \(C |u|^{-b} \exp(C |u|^{-m})\) by the compact incident cutoff formula. Equation (V1) for both signs gives
\[
                   |\sin\arg(L/z)|\le C|z|
\]
on the common curve, since \(|L|\ge c'|u|^{-m}\). Thus the unrotated expression stays close in angle to the real axis. The unrotated expression avoids the positive imaginary ray, so the specified rotation gives the claim.

Let \(q>0\). Put \(z=e^{-x-iy}\), \(\theta=\arg u,\ \gamma=\arg c\). In particular \(\arg\lambda=-q\theta\). If \(|\Im\lambda|\ge e^{-x}\), use the sign with frequency in the upper half-plane. That multiplier is nonzero. The resolvent estimate proved in the appendix bounds that amplitude by \(\exp(C|u|^{-m}+2x+C)\), since \(|p|+|\lambda|\le C|u|^{-m}\). Thus on the common curve
\[
 \operatorname{sign}(\sin(-q\theta))\,
       \sin(\gamma+y-m\theta+\varepsilon(u))\le C(1+x)e^{-x},
                  \qquad |\varepsilon(u)|\le C|u|.                   \tag{V4}
\]
Indeed (V1) equates the modulus \(\exp(\pm\Im(L/z))\) to \(|z a_\pm|\). If \(|\Im\lambda|< e^{-x}\), we have instead
\[
                           |\sin(-q\theta)|\le e^{-x}.                \tag{V5}
\]
These estimates need no bound in the resonant half-plane.

Suppose \(W\) is positive real at points with \(x\to\infty\). By escape, \(u\to0\). Pass to limiting angles \(\theta_0,y_0\) modulo \(2\pi\). Then \(\gamma+y_0-m\theta_0\equiv-q\theta_0\), and (V4)–(V5) force \(\sin(-q\theta_0)=0\). There are just finitely many such pairs of angles. Fix one. We show the entire small angular box about that pair is empty for large \(x\).

Take a fixed integer \(j>B+2\), then \(\delta>0\) sufficiently small that \(j\delta<\pi/8,\ m\delta<\pi/8\). Put \(0<\sigma<\min(m\delta/4,\pi/8)\). Use the strip coordinate \(\xi=x+iY\) with \(y=y_0+Y,\ |Y|\le\sigma\) and the sector \(|\Theta|=|\theta-\theta_0|<\delta\). On its two cutting rays \(\Theta=\pm\delta\), the two sines in (V4) have the same sign and absolute values bounded below for large \(x\). This follows since after their common sign at the multiple of \(\pi\) is removed they are \(\sin(-q\Theta)\) and \(\sin(Y-m\Theta+\varepsilon(u))\). Thus the rays are free of the common curve, even with slight enlargement of the strip. On the upper horizontal edge \(Y=\sigma\) any \(\Theta<0\) gives these same equal signs with the second sine bounded away from zero. Only (V5) is then possible and \(\Theta\ge-C e^{-x}\) there. On the lower edge \(\Theta\le C e^{-x}\) by the opposite calculation.

Sum over the portion in the sector at this puncture:
\[
        T(\xi)=\sum \left(e^{-i\theta_0}u\right)^j
                                     \exp(-j e^{-\xi/2}) .           \tag{V6}
\]
By the trace assertion the sum is holomorphic through the horizontal edges. It tends uniformly to zero as \(x\to\infty\) by escape and the uniform dyadic bound. Every term has strictly positive real part. The additional angle \(j e^{-x/2}\sin(Y/2)\) makes every term have positive imaginary part on the upper edge and negative imaginary part on the lower edge, for all sufficiently large \(x\). Consequently
\[
       I(x)=\int_{-\sigma}^{\sigma}\Re T(x+iY)\,dY\ge0,\qquad
       I'(x)=\Im T(x+i\sigma)-\Im T(x-i\sigma)\ge0 .
\]
As \(I\to0\), there are no points in that sector over the open strip. This contradicts the sequence with limiting angles \(\theta_0,y_0\) and proves the slit claim.

### Complex powers remove all remaining sectors

In all cases sum over the puncture
\[
                          \sum u^j W^s,\qquad j>B+2
\]
with \(j\) an integer. Use \(0<\arg W<2\pi\) in the power, with the constant rotation specified above when \(q=0\). Every \(s\) with \(\Re s>0\) is allowed. The slit makes the summands single-valued and holomorphic on the curve even if its projection has infinitely many sheets. By the trace result these sums \(T_j(z,s)\) are holomorphic on the punctured base disk, jointly with \(s\). They satisfy
\[
                           |T_j(z,s)|\le C_{j,K}|z|^{\Re s}
                                \quad(s\in K\Subset\{\Re s>0\}),      \tag{V7}
\]
by \(m\ge q\) and the uniform count. Here the disk can be shrunk for this puncture but is independent of the exponent. Thus they extend at \(z=0\). The Taylor coefficient of each degree \(n\) is holomorphic in \(s\) by integration on a small fixed circle. By (V7) it vanishes on \(\Re s>n\), so vanishes identically. All traces are zero.

At \(s=1\) and fixed nonzero \(z\) it follows that \(\sum u^{j+m-q}=0\) for every integer \(j>B+2\). A discrete nonempty fiber with the given summability cannot have these vanishing moments. Indeed for a sufficiently large integer \(l\) the function \(\sum u^l/(1-wu)\) of \(w\) is meromorphic on the plane by normal convergence away from the locally finite reciprocals. At each reciprocal its residue is nonzero, since repeated points contribute identically. Its Taylor coefficients at zero would all vanish. Hence the fiber must be empty. This proves that no common curves occur for small \(|z|\), since there were only finitely many punctures.

### Propagation and the physical comparison

Choose a meromorphic linear combination \(\ell\) of \(p,\lambda\) plus a constant, having a pole at every deleted point, with finite zero set avoiding zeros of either multiplier. This is possible by avoiding finitely many linear constraints and countably many constant values. Then \(\ell:M\to\mathbb C\) is proper with finite fibers. The absence of common curves extends throughout one fixed punctured \(z\)-disk for the original observation patch, independent of \(\omega\). Indeed take the fixed small disk where (V2) is nonzero at the finitely many zeros of \(\ell\), using compactness of the closed angular patch. On that punctured disk the supremum of \(-\log|\ell|\) on common curve fibers, with empty value \(-\infty\), is subharmonic or identically \(-\infty\). Properness gives local upper bounds and upper semicontinuity, and the submean inequality at a maximizing root follows by taking the arithmetic average of the log moduli over its local Weierstrass cluster, harmonic by the nonvanishing product. The supremum is \(-\infty\) on an open punctured subdisk by the previous argument, hence everywhere.

On any spatial chart with both holomorphic multiplied families obtained from the end, form the union of the common hypersurface components of their zeros in the product with \(M\). Remove in the spatial base the zero sets of the plus family at the finitely many zeros of \(\ell\). Each is proper because the family there cannot vanish identically back at the end. In (V1), dividing out the outgoing exponential would give an exponential equal to a function zero at zero, which is impossible. The remaining spatial domain is connected. On it the very same fiber supremum is plurisubharmonic or identically minus infinity by the cluster argument. Thus a common hypersurface projecting dominantly to space gives roots over open subsets of every open spatial subchart. The conclusion propagates back along overlaps all the way to the free end. At a real spatial end point of the chosen open patch, any hypersurface root would give a common curve upon fixing \(\omega\) and restricting to \((z,t)\), since a single nonunit equation cuts out a curve there or vanishes identically. The latter case would imply both functions vanish throughout that product, already impossible. Thus over the real open patch there are no such roots. The plurisubharmonic supremum would be minus infinity on a real open set, impossible for a nontrivial such function by successive one-variable restrictions to coordinate disks. This excludes every dominant common hypersurface.

We finish exactly by the spatial resultant and competitor comparison arguments appended below, specifying the parameter changes. On a common chart every remaining common hypersurface projects to a stationary spatial zero hypersurface for all parameters: its projection has rank at most two, so at ordinary rank points it contains open parameter fibers, and analytic identity gives the assertion, extending by continuity. At any physical zero not universal in the parameter, use the spatial Weierstrass resultant in the appendix. One nonidentically zero spatial Taylor coefficient of that resultant as a function of the local curve parameter costs only a discrete exclusion. Countable charts and subcovers therefore give only a countable exclusion for open real zero surfaces to be stationary, including the charts of the physical reference fluid.

The path lemma applies simultaneously to the multiplied families on real continuation paths, since \(M\) has the bounded-above subharmonic Liouville property. At a physical parameter the conjugate continues along such paths together with the plus family, and both multipliers are nonzero there. Off a polar set all needed paths and branch equalities transfer as in the appended comparison. Thus for any two competitors at good parameters the true field on either side vanishes on every part of the boundary of the unbounded joint fluid lying inside that side's own fluid. Each nonempty omitted component gives a Dirichlet eigenfunction. With frequencies bounded above by an integer \(N\) its volume is at least \(c N^{-3}\), so again only countably many different competitors occur. For each different competitor a fixed nonempty omitted component for its pair with \(A\) has discrete spectrum. If \(\lambda\) is nonconstant this permits only countably many parameters. If \(\lambda\) is constant then the plane directions giving the same column for this fixed pair are finite: the true modes on the fixed component are independent for distinct directions by continuation to infinity and averaging squared sums of plane waves over large spheres, while the Dirichlet eigenspace is finite dimensional. Nonconstant meromorphic \(p\) has finite fibers on the compactification. This completes the countable enlargement of the polar exclusion.

### Included frequency and path proofs

The fixed-direction frequency proof provides the compact-source, determinant, spatial resultant and countability arguments used above. Its final appendix proves the path lemma.

