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



# One plane tests all spatial continuation paths and branch coincidences of a fixed smooth scatterer outside a pluripolar set

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such reference \(A\) without an analyticity or genericity condition on its shape. Only the measurement for a single plane is given. We make a statement about which paths and branches this datum detects, not about the numerical values for other illuminations.

Use one of the following sets of parameters:
* all positive frequencies and real unit directions;
* all directions at **any one prescribed** \(k>0\);
* all positive frequencies for **any one prescribed** \(d\).

For each choice there is an exceptional set \(P_A\), locally pluripolar in its own complexified parameters. It has real parameter measure zero. For the last choice it is polar in frequency. The set may depend on the choice. Fix any experiment outside that exceptional set.

1. Consider the analytic total-field germ at a fixed real point on the free end, determined by the single full complex column and the given plane. Along **every** spatial path from there in \(\mathbb C^3\) on which this germ continues, the germs for **all** the parameters in the chosen set continue. For any two such paths with the same endpoint, equality of the two resulting germs for the one experiment implies equality for every parameter. Both assertions are equivalences if stated as a test against the entire family, since the experiment belongs to it. They include arbitrary real paths, paths through zeros and all sheets reachable from the specified germ. On each lifted chart there is joint holomorphic dependence, with continuation to all complexified parameters after multiplication by one scalar entire pole-clearing factor in frequency. This factor can be chosen nonzero on the entire real frequency axis. No finite complexity or prescribed list of paths is required.
2. For either choice allowing variation of direction, the conclusions include incident angular distributions of every finite order at each available positive frequency. For the full parameter choice they include **all exterior harmonic Dirichlet responses to harmonic polynomial incidence** at frequency zero, using decaying scattered solutions. The fixed-direction varying-frequency choice also includes the capacitary experiment with incident constant one at zero. Coincidence of branches always refers to the corresponding family member on the two paths.
3. In particular if any original \(B\) matches this one column, the entire indicated family for \(A\) admits single-valued continuation from the free end throughout \(G_B\). In any hidden common-fluid chamber, agreement of the physical fields of this experiment is equivalent to agreement throughout that chamber of the two continuations of every family member of \(A\), one via \(G_A\), one via \(G_B\). There is **no** assertion of a zero trace of the other family members on \(B\).
4. Simultaneously at all real centers, the smallest exterior-ball continuation radii read from this one column equal the suprema of those radii for the family, allowing the auxiliary incidences of item 2 in the suprema. In particular the profile of radii for a fixed solid is the same outside a locally pluripolar exception in the chosen parameters. Likewise, for every connected real open set containing the end, single-valued continuation from infinity for this one experiment is equivalent to single-valued continuation for the whole family there.

This is conditional on the stated parameter exclusion, which is not imposed in the original CB problem. The result does not prove that one of the two obstacles in a hypothetical collision can be treated as generic at the prescribed experiment.

## Proof

### A continuation lemma for holomorphic families

Let \(M\) be a connected second countable complex manifold on which every bounded-above plurisubharmonic function is constant (allow also the identically minus infinity function). Consider a scalar function jointly holomorphic on \(M\times V\), with \(V\) a connected spatial neighborhood in complex Euclidean space, with a fixed spatial base point. We show that outside one locally pluripolar set of parameters, the corresponding spatial germ tests all continuable paths and all germ coincidences for the entire family.

First work at a point \(z_0\) of any already constructed common spatial chart, with a polydisk of fixed radius \(r_0>0\) there for **all** parameters and joint holomorphy. Take the homogeneous Taylor polynomials \(P_j(\lambda,h)\) of degree \(j\) in \(h=z-z_0\), with parameter \(\lambda\in M\). Put
\[
         u_j(\lambda)=j^{-1}\log\max_{\|h\|_\infty\le1}
                              |P_j(\lambda,h)|,\qquad j\ge1 ,
\]
with \(\log 0=-\infty\). These are plurisubharmonic by the submean inequality for a maximizing vector and upper semicontinuity. Cauchy estimates on compact parameter neighborhoods give local uniform upper bounds and
\[
             \limsup_j u_j \ \le\ -\log r_0
\]
locally in the sense of upper regularization of the limiting tails. Indeed for every smaller radius \(r\) one has \(u_j\le-\log r+(\log C)/j\) on each compact neighborhood by one-variable Cauchy along \(h\).

Let \(w_N=(\sup_{j\ge N}u_j)^*\) be the upper semicontinuous regularization. By the plurisubharmonic envelope theorem and the Bedford–Taylor theorem that negligible sets are pluripolar (e.g. Błocki, Theorem 3.1.2, https://academicweb.nd.edu/~jdiller/teaching/archive/spring11_80380/blocki1.pdf ), \(w_N\) is plurisubharmonic and equals the unregularized supremum off a locally pluripolar set. An identically minus infinity tail is harmless. These are local statements on coordinate balls, and we use the usual countable-union property of locally pluripolar sets there. The decreasing limit is plurisubharmonic or identically minus infinity and bounded above by \(-\log r_0\), so is a constant \(w\) on \(M\). Thus everywhere
\[
                       \limsup_j u_j\le w ,
\]
with equality off one locally pluripolar set. For every \(b>w\) and compact parameter set, all tails are eventually bounded by \(b\) there, by compactness and the decreasing upper semicontinuous \(w_N\). This also works for every finite \(b\) when \(w=-\infty\). Consequently the series converges normally jointly on \(M\) times the open polydisk of radius \(R=\exp(-w)\), possibly infinite, on all compact subsets. Off the exception this is the exact polydisk Taylor radius. Indeed any holomorphic extension to a larger concentric polydisk would contradict the Taylor growth formula by Cauchy's estimate. In particular the disk for all parameters extends as far as the disk for one parameter off the exception.

Now choose the initial common polydisk about the base point small enough to lie in \(V\). At every point with rational real and imaginary coordinates in that disk apply the preceding step. Make a new chart for each rational radius less than its common Taylor radius, keeping the history of the chart even when two polydisks intersect. Repeat over all finite generations. This is a countable collection with a countable union of exceptions. For every pair of charts with nonempty intersection, either the jointly holomorphic functions agree on the intersection for all parameters, or the set of parameters at which their spatial functions agree on it is contained in a proper analytic zero set. Indeed choose a fixed point of the intersection at which the difference is not identically zero in the parameter. Exclude those zero sets too. Polydisk intersections are connected, so agreement of spatial germs anywhere in one suffices.

This construction sees every path of the one tested member outside the resulting exception. For details, a continuation along a compact path interval is represented by successive spatial functions on finitely many open neighborhoods of successive subarcs, agreeing near their successive transition points. Subdivide further so that each subarc has diameter much smaller than its distance to the complement of its representing neighborhood, which is possible by compactness and uniform continuity. Starting with the initial chart, take a rational center in it arbitrarily near the initial path point in the overlap of agreement. The tested member has its Taylor disk there at least up to the distance to the complement of the next representing neighborhood. Hence a rational radius large enough to contain the subarc with margin, and small enough to stay in that neighborhood, occurs in the next generation. The chart agrees with the tested function along that subarc by Taylor identity. At its endpoint repeat using a nearby rational center in the overlap of agreement. This yields a simultaneous continuation through the final point. The same procedure for a second path uses the comparison of endpoint charts already made, and detects germ equality. This proves the lemma. All arguments concern spatial analytic elements, without global single-valued assumptions.

### An entire parameter space for the physical germ

Use \(M=\mathbb C\times\mathcal Q\), \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\), or \(\mathcal Q\) or \(\mathbb C\) for the two restricted choices. These have the Liouville property of the lemma. On each complex frequency line this follows by the subharmonic Liouville theorem. On the smooth connected affine quadric use the complex rotation flows \(d\mapsto\exp(tS)d\) for arbitrary complex skew-symmetric matrices \(S\), entire in \(t\in\mathbb C\). A bounded-above plurisubharmonic function is constant along each flow. The tangent vectors span since for \(b\cdot d=0\) one can use \(S=b d^t-d b^t\). The flow orbits are therefore open and the quadric is connected, so constancy follows.

We give details of the fixed spatial neighborhood for these unbounded parameter spaces. On the true wall use the outgoing kernel \(\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)\), with the Laplace kernel at zero, and take the combined double layer minus \(i\) times the single layer, using the normal into the fluid. The exterior trace is \(\tfrac12 I+K_k-i S_k\) in the usual double and single layer notation. On a smooth compact surface the last two terms are compact on continuous densities and depend holomorphically in operator norm on all complex \(k\). For instance off the diagonal this is immediate, and both kernels are bounded on compact frequency sets by \(C/|x-y|\) on the surface, using the quadratic vanishing of the normal chord for the double layer. Uniform smallness of the deleted diagonal part gives the assertions by approximation. We use the classical smooth-surface layer jump formulas and elliptic regularity for the Dirichlet problem. For the homogeneous integral equation the density is smooth by the order-minus-one smoothing of the two surface operators on a smooth surface, or by the standard weakly singular layer bootstrap. At real nonzero \(k\) the zero exterior trace gives a zero exterior field by uniqueness, with incoming uniqueness at negative \(k\), and at zero use decay and harmonic uniqueness. The interior trace is then minus the density and the interior normal derivative is \(i\) times that trace by the jump formulas. The imaginary part of Green's identity gives zero interior trace, so the density vanishes. The Fredholm alternative gives invertibility at every real \(k\), including zero.

By analytic Fredholm theory the inverse is meromorphic in the whole frequency plane with poles in a discrete set, of finite order at each pole. Choose an entire multiplier \(h(k)\) by the Weierstrass product theorem with zeros precisely there, of sufficient orders. It is nonzero on the real axis. The boundary data \(-e^{ikd\cdot y}\) are jointly holomorphic with values in continuous functions on the wall. Thus the densities multiplied by \(h(k)\) are jointly holomorphic on all \(M\). Near any fixed real free-end point, the complex distance roots to the whole wall have single-valued determinations positive on the real part of a sufficiently small common polydisk. The integral, plus the multiplied incident term, gives the required joint holomorphic function there. This works without any bound on the growth of the inverse as \(k\) tends to complex infinity. The physical parameter spaces are maximally totally real analytic submanifolds of these complex parameter spaces. Locally pluripolar sets meet them in measure zero. One can see this by straightening such a submanifold by holomorphic coordinates, then using one-variable polarity on real intervals and induction by slices: if a plurisubharmonic function is \(-\infty\) on a set of positive real measure, a positive measure of real base slices have positive length, hence are identically \(-\infty\) in the last complex variable; then for each fixed last complex coordinate apply induction. Use a countable local cover.

Apply the lemma and divide by \(h(k)\) at the real parameters. This proves item 1. In fact the multiplied family on the continued charts still satisfies the corresponding Helmholtz equation by analytic identity. Adding or subtracting an entire incident field does not affect paths or agreement of branches of any particular member.

### Auxiliary solutions and competitors

A distribution on the compact real sphere may act on the holomorphic family in direction on every common chart at any available real frequency, by derivative estimates on compact sets. The resulting continuations agree on all required overlaps and start as the true linear scattering response by the integral equation. For the full parameter choice let \(Y_m\) be any spherical harmonic of degree \(m\). Integrate the incidence with density \(Y_m(d)\) and take the coefficient of \(k^m\) at zero. This gives a nonzero constant multiple of the solid harmonic \(|x|^mY_m(\hat x)\) for \(Y_m\ne0\), by the spherical plane expansion or the harmonic addition formula. All lower coefficients vanish by orthogonality. The density of this integrated scattering solution likewise vanishes through degree \(m-1\) since the inverse is holomorphic at zero. Thus its coefficient of degree \(m\) is precisely the decaying Laplace scattered solution for that harmonic polynomial incidence, with the same constant multiple, directly by the zero-frequency layer formula. These coefficients exist on every continued chart by joint holomorphy and \(h(0)\ne0\). Harmonic polynomials are sums of such solid harmonics. For a fixed direction evaluation at zero directly gives the constant incidence. This proves item 2.

If \(B\) gives the tested column, the germ continues single-valuedly through \(G_B\) by Rellich and the true solution there. Every path in that connected open set from the free end has a spatial analytic continuation by interior analyticity. If needed, move the base point to a larger real radius along the fixed free end of \(A\), beyond both bodies, using that same initial path in all comparisons. The lemma gives the continuation of the entire family on \(G_B\) and path independence, since the tested germ has both properties. In any component of \(G_A\cap G_B\) compare paths through the two exteriors to an interior point. Apply the coincidence statement and unique continuation on that component. There is no use of connectivity of the common fluid. The same reasoning applies to every connected open set containing the end, including each strict exterior of a closed ball, even if chosen after the experiment. The infimum of the radii of these exteriors agrees with the supremum of the family infima: first the tested member belongs to the family, and every radius strictly larger than its infimum works simultaneously by restriction and the lemma. This proves items 3 and 4.

