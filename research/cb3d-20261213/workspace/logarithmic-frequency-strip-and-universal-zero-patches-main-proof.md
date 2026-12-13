# Every fixed reference and fixed incident direction have at most a polar set of exceptional positive frequencies

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any one such \(A\) and any prescribed real unit direction \(d\). The set of positive \(k\) allowing even one different original \(B\) with the identical full complex column at \(k,d\) is contained in a polar subset of the frequency plane. In particular it has length zero. Every competing solid may depend on the frequency. There is no symmetry, convexity, topology, analytic-boundary or a priori compactness requirement on the bodies. Only the single experiment at that \(k\) is given for identification. This leaves possible exceptional individual frequencies and does not resolve the unrestricted CB conjecture.

We prove a stationary-zero-patch assertion outside a countable set of frequencies in the actual fluid. The polar enlargement permits comparison of real continuation paths through different competitors. The argument below is for the frequency variable, which need not satisfy an exponential type bound for general complex frequencies.

## Proof

### Meromorphic dependence and two estimates on an end

Use complex frequency \(\lambda\). Write \(U(x,\lambda)\) for the continuation in frequency of the unit-plane total for \(A\), starting in the physical exterior. For real frequency the reflected family is \(U(x,-\lambda)\) for real \(x\), by uniqueness with the opposite radiation sign. We use the appended path lemma and its meromorphic layer argument. The physical family has no poles on the closed upper half-plane. Indeed at \(\Im\lambda>0\) the scattered wave can be calculated from the Dirichlet resolvent of the nonnegative exterior Laplacian at \(\lambda^2\), which is off its spectrum. More explicitly choose a smooth compactly supported real cutoff \(\psi=1\) near the closed solid. With \(p_\lambda=e^{i\lambda d\cdot x}\), the scattered wave is
\[
         s=-\psi p_\lambda+R_D(\lambda) f_\lambda,\qquad
         f_\lambda=(-\Delta-\lambda^2)(\psi p_\lambda).
\]
Here \(R_D\) inverts \(-\Delta-\lambda^2\) with zero boundary trace. This agrees with the meromorphic layer solution away from its integral-equation poles by decay and uniqueness, and removes any spurious poles there. Use a scalar entire multiplier \(h\) with zeros only at possible **lower** half-plane poles of that layer representation of sufficient orders. Any removals on the upper half-plane hold jointly in a fixed spatial end chart: the negative Laurent coefficients vanish on the real open end, hence identically by analyticity. Equivalently use the cutoff resolvent representation below. Then \(h\) has no zeros on the closed upper half-plane. The appended family lemma applies with this choice, since it requires only joint holomorphy on an initial end chart.

Fix a real open patch of unit directions \(\omega\) with \(\beta=1-d\cdot\omega>\beta_0>0\). Put \(z=1/r\) at \(x=r\omega\), with \(r\) initially real positive and large. For some fixed \(\epsilon>0\) the end expression is
\[
       U(\omega/z,\lambda)=e^{i\lambda d\cdot\omega/z}
                      + z e^{i\lambda/z} a(z,\omega,\lambda),         \tag{1}
\]
where \(a\) is holomorphic through \(z=0\) and meromorphic in frequency. The product \(h(\lambda)a\) is jointly holomorphic on \(|z|<\epsilon,\lambda\in\mathbb C\). These assertions follow by the layer expansion in the appendix or by the following free volume representation. Cut the scattered wave off to zero in a large ball and retain it near infinity. Its free source is supported in a fixed annulus in the true exterior, by applying \(-\Delta-\lambda^2\) to this cutoff wave. The free outgoing potential of that source agrees near infinity by uniqueness, first at positive frequencies and then meromorphically. The amplitude in (1) uses the kernel with
\[
           \text{distance}=z^{-1}(1-2z\omega\cdot y+z^2 y^2)^{1/2}
\]
on the branch near one, removing \(z e^{i\lambda/z}\) from the kernel. The difference of the distance and \(1/z\) stays bounded in this disk for the fixed source annulus. These formulas also hold in local complex \(\omega\)-charts of the quadric.

We need two estimates. The frequency in the second estimate is unrestricted.

* For \(\Im\lambda\ge1\),
\[
                  |a(z,\omega,\lambda)|\le C e^{C|\lambda|}.          \tag{2}
\]
The spectral theorem gives \(\|R_D(\lambda)\|\le(\Im\lambda)^{-2}\) since the distance of \(\lambda^2\) to \([0,\infty)\) is at least \((\Im\lambda)^2\). Use the compact source formula above, the bound \(C(1+|\lambda|)^2 e^{C|\lambda|}\) on the incident cutoff source, and local elliptic estimates on a slightly larger annulus to bound the cutoff commutator. This proves (2).
* For each fixed small nonzero \(z\), the number of points, counted with reduced component multiplicities of intersection with that \(z\)-fiber, on the common **curve part** of
\[
              h(\lambda)U(\omega/z,\lambda)=
              h(-\lambda)U(\omega/z,-\lambda)=0                     \tag{3}
\]
in \(|\lambda|\le L\) is bounded by \(C(1+L)^b\) for absolute finite exponent \(b\) independent of \(z\). Constants may depend on the body. Here the curve part is formed in the two variables \(z,\lambda\).

We prove the second estimate in detail to avoid a global growth hypothesis on a chosen pole-clearing factor. Any curve in (3) is contained in
\[
         h(\lambda)h(-\lambda)
          -z^2(h(\lambda)a(z,\omega,\lambda))
                       (h(-\lambda)a(z,\omega,-\lambda))=0.           \tag{4}
\]
It has no component \(\lambda\) constant. For a fixed nonzero \(\lambda\), at least one of the two multipliers is nonzero, and (1) for that sign would equate a nonconstant exponential in \(1/z\) to a function holomorphic at zero after division by its outgoing factor. At zero frequency the incident term is one and the scattered term \(O(z)\). No component has \(z\) constant either, by evaluation at zero frequency for \(\epsilon\) small. In particular every such curve is also contained in the product equation using **any** local holomorphic denominators clearing \(a\) and its reflected frequency, by restriction to frequencies off their zeros and then analytic identity.

Here is a polynomial count using finite-dimensional determinants on disks. Fix a large radius \(L\ge2\). We produce on \(|\lambda|<2L\) a scalar denominator \(D_L(0)=1\), holomorphic with
\[
          |D_L(\lambda)|+|D_L(\lambda)a(z,\omega,\lambda)|
                                  \le \exp(C L^b)                     \tag{5}
\]
for a possibly enlarged finite \(b\), uniformly for \(|z|<\epsilon\). Use the Hilbert space of \(L^2\) exterior sources in a fixed sufficiently large ball, supported by zero extension. Let \(R_D(0)\) solve the decaying exterior Poisson problem with zero Dirichlet data. It maps these sources boundedly into \(H^2\) on bounded pieces up to the smooth boundary. For instance use the free Newton potential and harmonic boundary correction, or the homogeneous Dirichlet energy space by Sobolev and Lax–Milgram followed by local boundary regularity. The latter solution has a decaying harmonic expansion on the end, since it belongs to \(L^6\) there. Take smooth compact cutoffs \(\chi_1,\chi\) equal to one near the obstacle, with \(\chi=1\) near \(\operatorname{supp}\chi_1\), supported well inside the source ball. Put
\[
 \begin{split}
       Ff&=-\Delta((1-\chi_1)R_D(0)f),\\
       {\cal P}(\lambda) f
          &= \chi R_D(0)f+(1-\chi)R_0(\lambda)Ff ,
 \end{split}
\]
where the first expression is on all space by zero extension and \(R_0\) is the free outgoing kernel. \(F\) maps boundedly to free compact sources inside the same ball. At zero, \(R_0(0)Ff=(1-\chi_1)R_D(0)f\) by harmonic uniqueness. Thus \({\cal P}(0)=R_D(0)\). Direct differentiation gives
\[
      (-\Delta-\lambda^2){\cal P}(\lambda)=I+K(\lambda),\qquad
      K(\lambda)=-\lambda^2\chi R_D(0)
              +[-\Delta,1-\chi](R_0(\lambda)-R_0(0))F .             \tag{6}
\]
In particular \(K(0)=0\); this is a holomorphic compact operator on the indicated source space. On the frequency disk the norm of \(K\) and the local \(H^1\) operator norm of \({\cal P}\) on fixed bounded sets are at most \(\exp(C L)\), directly by the kernel and its integrable first derivative, or local elliptic regularity.

There is one orthogonal projection \(\Pi_L\) of rank at most \(C L^b\) with
\[
                     \|(1-\Pi_L)K(\lambda)\|\le1/2
                         \qquad(|\lambda|<2L).
\]
In the closed upper half-plane the cutoff free resolvent maps into local \(H^2\) with polynomial norm: its kernel is bounded in modulus by the Newton kernel, then use the equation and interior estimates. Consequently the corresponding terms of (6) have \(H^1\) norm on the bounded source region at most \(C(1+L)^b\). The same holds with \(-\lambda\) in that half-plane. A fixed polynomial-size range approximating this bounded \(H^1\) family within \(1/4\) in \(L^2\) is obtained by bounded Sobolev extension to a box and cell averages on a grid of sufficiently small inverse polynomial mesh, by Poincaré on the cells. For the remaining free resolvent difference in the lower half-plane, the kernel of \(R_0(\lambda)-R_0(-\lambda)\) is a constant times \(\sin(\lambda |x-y|)/|x-y|\). On our bounded sets its Taylor sum through \(C_1 L\) terms, with \(C_1\) sufficiently large, approximates this kernel and its first spatial derivatives with arbitrarily small fixed error uniformly on the disk. This follows from the factorial tail using bounded distances and the polynomial derivatives of \(|x-y|^{2j}\), including at zero. It is a polynomial in \(x\) of degree \(O(L)\). Include the range of these polynomials acted on by the fixed commutator in the projection space, allowing for the bounded \(F\). This proves the assertion with a common space for both half-planes. Exponents denoted \(b\) can be enlarged finitely throughout these estimates.

Factor
\[
       I+K=(I+\Pi_L K V^{-1}) V,\qquad V=I+(1-\Pi_L)K .
\]
Here \(V^{-1}\) is holomorphic of norm at most two. Use \(D_L\) equal to the determinant of the first factor on the range of \(\Pi_L\), so \(D_L(0)=1\). By the adjugate formula and the triangular blocks with identity on the quotient, \(D_L(I+K)^{-1}\) is holomorphic with norm \(\le\exp(C L^b)\) for some fixed \(b\). The determinant has the same bound. Apply \({\cal P}\) to this cleared inverse on \(f_\lambda\) in the cutoff formula, with the original source ball chosen to include all fixed cutoffs. This agrees with the physical formula after multiplying by \(D_L\) by uniqueness for real frequencies near zero and analytic identity. It bounds the cleared field in local \(H^1\) on the source annulus. The free volume representation now proves (5).

Replace \(h(\pm\lambda)\) by \(D_L(\pm\lambda)\) in (4). This holomorphic function is bounded by \(\exp(C L^b)\), and at \(\lambda=0\) has modulus at least \(1/2\) by the static bound, on shrinking the fixed \(\epsilon\). Thus Jensen's formula on a circle of radius between \(3L/2\) and \(2L\) gives the second estimate. A reduced common curve contributes at most the fiber multiplicities of this equation by local divisibility. This explains why the bound has no positive power of \(1/|z|\).

### Escape of the common curves and a logarithmic strip

Fix \(\omega\) as above. On the union \(\mathcal C\) of common curve components of (3), one has
\[
                            |\lambda|\to\infty\quad(z\to0).           \tag{7}
\]
Indeed a bounded sequence on such curves has a limit over a zero \(\lambda_*\) of \(h(\lambda)h(-\lambda)\) by (4), necessarily nonzero. Near this point (4) has finitely many local Puiseux branches \(\lambda=\lambda(w)\), \(z=w^q\), holomorphic at zero since the limiting fiber is isolated there. After shrinking, off \(z=0\) the reduced branches are smooth and separate locally, with possible holomorphic repetition removed. A common curve there must give the identity of (3) on an open part of one branch and hence throughout its punctured parameter disk. Use the sign with multiplier nonzero at \(\lambda_*\). Removing the outgoing factor gives \(e^{\mp i\beta\lambda(w)/w^q}\) equal to a holomorphic function through zero. Its essential singularity is impossible. This proves (7).

Write \(r=e^\xi=1/z,\ \xi=x+i y\) and work for \(x\) sufficiently large in a strip \(|y|\le\theta\), where \(\theta>0\) will be small. By (7) we use only \(|\lambda|>1\). On the curve, for \(\Im\lambda\ge1\), (1)–(3) and (2) give
\[
                    \beta\,\Im(\lambda e^\xi)\le C|\lambda|.
\]
For \(\Im\lambda\le-1\) use the same bound with \(-\lambda\). Replace \(\lambda\) by \(\kappa=\lambda\) or \(-\lambda\) chosen with nonnegative real part, and write \(\alpha=\arg\kappa\in[-\pi/2,\pi/2]\). The two bounds together say that for \(|\Im\kappa|\ge1\),
\[
                     \operatorname{sign}(\alpha)\sin(\alpha+y)
                                                        \le C e^{-x}.
\]
For \(|y|\le\theta<\pi/8\) this means \(\alpha\) is between \(0\) and \(-y\), up to errors \(O(e^{-x})\) at the endpoints. To handle \(|\Im\kappa|<1\) **with the same exponential accuracy in \(x\)** we give the additional estimate. For \(0<|\Im\kappa|<1\) the upper sign resolvent bound in (2) gains a factor at most \(C|\Im\kappa|^{-2}\), by the identical spectral proof. If \(|\Im\kappa|<e^{-x}\), then \(|\alpha|\le C e^{-x}\). Otherwise the additional logarithmic cost is at most \(2x+C\), giving an error \(O((1+x)e^{-x})\). Real \(\kappa\) causes no error. We conclude uniformly that
\[
          \min(0,y)-C(1+x)e^{-x}\le \arg(1/\kappa)
                          \le\max(0,y)+C(1+x)e^{-x}.                 \tag{8}
\]
In particular no imaginary-axis ambiguity remains.

Choose an even integer \(j>b+2\) and \(0<\theta<\pi/(8j)\). Form the sum over \(\mathcal C\) at \(z=e^{-\xi}\), with fiber multiplicities,
\[
                T(\xi)=\sum_{\lambda} e^{-j e^{-\xi/2}}\lambda^{-j}.  \tag{9}
\]
The polynomial counting estimate and (7) bound the absolute sum uniformly and give convergence to zero uniformly as \(x\to\infty\) in this strip. The sum is holomorphic also locally across the horizontal edges, using (7) in the punctured disk. Indeed at any base point separate all roots up to a large circle missing the fiber. On a sufficiently small base disk the finite sum inside is holomorphic by the Weierstrass trace formula, with the remainder uniformly small by the polynomial count. For clarity, this local approximation with possibly shrinking disks can be justified by the following distribution argument. On a fixed compact base disk away from \(z=0\), use a smooth cutoff in \(\lambda/L\), one up to \(L\), zero beyond \(2L\), with derivative \(O(1/L)\). The trace is a continuous sum, by finite local Weierstrass charts and continuity of symmetric sums. Its distributional \(\bar\partial\) arises only from the cutoff. We verify that this tends to zero.

On each such base disk the area of the reduced common curve in the product of the disk and \(|\lambda|\le 2L\), using the metric \(|dz|^2+|d\lambda|^2/L^2\), is \(O(L^b)\), increasing the fixed counting exponent \(b\) if necessary **before** choosing \(j\). Indeed (4) with a disk denominator \(D_{4L}\) yields a holomorphic defining multiple in the coordinates \(z,\lambda/L\) on the product \(|z|<\epsilon,\ |\lambda/L|<8\), with log modulus bounded above by \(C L^b\) and bounded below at the origin by a constant. The logarithm has \(L^1\) norm \(O(L^b)\) on compact subsets by the submean estimate for plurisubharmonic functions, or by integration over centered product circles whose mean is at least the origin value. By the Poincaré–Lelong formula and a fixed smooth nonnegative test cutoff equal to one on the desired compact set, this bounds the area of its zero divisor with multiplicities, hence of the reduced subcurve. In the scaled metric the cutoff derivative is bounded. Testing the \(\bar\partial\) of the pushed-down trace against a compactly supported base form, or integrating by parts on the curve normalization, now gives \(O(L^{b-j})\) from the transition annulus, since \(|\lambda^{-j}|\le L^{-j}\). There is no inner boundary term because the curve avoids zero there, and the holomorphic prefactor in (9) is bounded on the test chart. Thus the uniformly convergent traces give a holomorphic sum. The argument is local in the base coordinate, hence applies in \(\xi\).

Every nonempty summand in (9) has strictly positive real part by (8) and the chosen angle, since \(j\) is even and the additional argument in units of \(j\) is \(e^{-x/2}\sin(y/2)\). On the upper horizontal edge every term has strictly positive imaginary part and on the lower edge strictly negative imaginary part, by dominance over the error in (8). Thus
\[
           I(x)=\int_{-\theta}^{\theta}\Re T(x+i y)\,dy\ge0,\qquad
           I'(x)=\Im T(x+i\theta)-\Im T(x-i\theta)\ge0 .
\]
Uniform decay gives \(I(x)\to0\), hence there are no roots on those curves in this open strip. In fact there are no common curves anywhere in \(0<|z|<\epsilon\) after shrinking \(\epsilon\) if needed. As in the projection argument below, the supremum of \(-\log|\lambda|\) on the common curve fibers is subharmonic, with value \(-\infty\) on empty fibers, since at zero frequency (4) is nonzero on the disk. It is already \(-\infty\) on an open subset, so is identically so. The initial disk for this last conclusion can be chosen uniformly for the original angular patch by the zero-frequency estimate. The onset of the empty strip itself did not need to be uniform.

### No moving zero surface in space and frequency

Use spatial charts and real continuation chains of the appendix with the multiplier \(h\). The second family is the first with \(\lambda\) replaced by \(-\lambda\), using its own multiplier \(h(-\lambda)\). For real \(\lambda\) their real spatial zeros coincide, and the multiplied germs extend jointly on the charts being considered. The same holds on charts of the actual fluid independently of the path lemma.

We claim there is no common local hypersurface germ projecting dominantly onto the spatial coordinates on any of these charts. On a connected chart \(X\) take the closed analytic union of the codimension-one components of the simultaneous zero set in \(X\times\mathbb C\). Omit the zero set in \(X\) of the first function at frequency zero, a proper analytic subset by continuation back to the end. On the resulting connected domain the fiber supremum of \(-\log|\lambda|\) on this union is plurisubharmonic or identically minus infinity. Indeed fibers do not contain zero, are discrete, and the supremum is upper semicontinuous and locally bounded above by compactness in bounded parameter disks. At a maximizing root take the Weierstrass cluster there. The average of \(-\log|\lambda|\) over the cluster is pluriharmonic by the product of the roots, giving the submean inequality for the maximum. This also proves the one-variable version used above.

If there were a dominant common hypersurface on any chart, the supremum would not be identically minus infinity. Every nonempty open subchart would then contain a point with a root, projecting locally with an open image by Weierstrass. Propagate this observation backwards on each chain of overlaps to the physical end, and then to charts around any sufficiently distant real free-end patch. This contradicts the preceding conclusion on radial curves. Indeed a common hypersurface passing over a real point in the indicated end patch restricts, with \(\omega\) fixed there, to a nonunit equation in \(z,\lambda\), giving a common curve of (3). An identically vanishing restriction would force the whole radial product to be common zeros, impossible at zero frequency. Thus over a real open end patch the supremum would be minus infinity throughout, impossible by the totally real slice argument in the appendix.

It follows that on each chart the only common hypersurfaces are spatial ones independent of frequency. At a regular point of a reduced equation a nonzero frequency derivative would give a forbidden graph. Otherwise the frequency tangent preserves the regular locus locally, giving product patches, and identity in frequency and then on each irreducible germ gives vanishing for all frequencies there. At a simultaneous real zero which is not such a universal zero there is no common hypersurface germ. For positive real frequency neither spatial function is identically zero by continuation to infinity. Prepare both by Weierstrass in a real spatial axis of finite order for both. Their resultant is nonzero as a holomorphic germ in the remaining two spatial coordinates and frequency, since a common factor would give a common hypersurface. Exclude the discrete set where one chosen nonzero spatial Taylor coefficient of that resultant vanishes in frequency, locally. For every other frequency a smooth real open surface patch of simultaneous zeros in that neighborhood is impossible: its projection in the two base coordinates has finite fibers by preparation, hence rank two somewhere by the constant rank theorem, forcing vanishing of the resultant on an open real set and thus identically in the spatial base. Take a countable subcover of the nonuniversal points and countably many charts. Thus outside a countable set every real open zero patch in any of the charts vanishes at all real frequencies. On the physical fluid alone this conclusion requires no path exclusion.

### From patches to all competitors

Also exclude the polar set of the appended path lemma. Use the countable charts there for real paths, with rational real centers, and the end germs of \(A\). For a good frequency \(k_i\), take any body \(B_i\) realizing the same complete column and put \(G_i=G_{B_i}\). The whole family of \(A\) continues single-valuedly on \(G_i\), since this is true at \(k_i\) and the path lemma transfers all paths and all branch identities. One may first move together along the reference end to a point beyond any chosen bodies. On that exterior the member at \(k_i\) is the actual \(B_i\) field. Given two such bodies at possibly different good frequencies, the families agree on the unbounded common component \(E\). At each point of \(G_i\cap\partial E\), the smooth wall of \(B_j\) has a patch in \(G_i\) with its local fluid side in \(E\). There the continued member at \(k_j\) vanishes by its true trace. By stationarity on the continuation chart the member at \(k_i\) also vanishes. Use this in both directions, without identifying hidden chambers.

Every nonempty component \(W\) of \(G_i\setminus\bar E\) thus has a nonzero Dirichlet mode at \(k_i^2\) given by that true field. Its restriction belongs to \(H^1_0(W)\) by cutting off at small modulus: use a cutoff zero up to \(\epsilon\), one above \(2\epsilon\), with derivative bounded by \(2/\epsilon\), and use the bounded field and gradient up to the smooth own wall, continuity with zero traces at every frontier point, and dominated convergence. Nontriviality follows by continuation to infinity. Sobolev on zero extension and the energy identity give volume at least \(c k_i^{-3}\) with a universal constant.

For each positive integer \(N\), only countably many distinct bodies can occur at good frequencies at most \(N\). The set of pairs of their compact closed materials and compact walls is discrete in the product Hausdorff metric. Otherwise take a sequence of different such bodies converging in this metric to a member of the set. Outside any sufficiently small outward tubular enlargement of that smooth limiting solid the exterior is connected by collar isotopy and belongs to each pair's unbounded common exterior eventually. Compact subsets of the limiting open material lie inside the approximating materials eventually by positive clearance from the walls and convergence of the closed materials. Thus both omitted regions are in an arbitrarily thin fixed collar for late terms. This is impossible since distinct smooth one-sided solids have at least one open protrusion beyond the other's closure and thus a nonempty omitted component of volume at least \(c N^{-3}\). The compact-pair space is second countable by approximation with rational finite sets, proving countability.

For a fixed \(B\ne A\), take one nonempty omitted component of this pair. At any matching frequency the same trace and cutoff reasoning supplies a nonzero Dirichlet mode on this fixed bounded open set. Its spectrum is discrete by compact embedding of \(H^1_0\) by zero extension into a ball. Only countably many frequencies can therefore occur for this \(B\). Taking the countable union over the bodies and bounds \(N\) and adding the polar exclusion proves the assertion.

### Appended continuation argument

