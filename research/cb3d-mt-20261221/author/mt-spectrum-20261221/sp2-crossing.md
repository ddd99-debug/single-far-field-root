# Tilting the illuminating plates across the mirror

MT author result, using **sp-screen.md** §§2–4 and 6. This is a separate test from the nearly coincident wall estimate. It treats separated remote controls that cut across the mirror with a substantial tilt, including collinear forward transfers, oblique illumination and return to all other plates. The true multiple-scattering resolvent is kept. No positive lower bound on the aperture spacing angle as seen from the central receiver is needed.

## 1. Geometry and statement

Use \(k=1,\ d=e_z,\ p=e^{id\cdot X},\ M(x,y,z)=(-x,y,z)\). A fixed smooth bounded physical receiver may be present in a fixed central ball, with its usual outgoing Dirichlet inverse, or it may be absent. For a fixed number \(m\ge1\) take elliptic sound-soft screens
\[
                 \Gamma_j=c_j+hD_j,\quad D_j\subset n_j^\perp,\qquad
                            h\longrightarrow\infty .
\]
The planar ellipses have centers zero and uniformly bounded and bounded-away-from-zero semiaxes. Smooth convex plates with the same uniform chart and cutoff properties also work. All center distances, including the distances from the origin, are between \(a h^2\) and \(A h^2\) for fixed \(0<a<A\). Uniformly in \(j\),
\[
             |n_j\cdot e_x|\ge a_0>0,\qquad
 \min_{\Gamma_j}X_x\le -a_0 h,\qquad \max_{\Gamma_j}X_x\ge a_0 h.       \tag{P1}
\]
Use the closed plates when taking extrema. The constants may be reduced to common positive ones. These assumptions imply \(c_{jx}=O(h)\) and \(|n_j\cdot e_x|\) bounded away from one. No sign choice for a normal is assumed except orienting it so \(\mu_j=n_j\cdot d\ge0\). In particular an incident direction tangent to one plate is allowed.

Let \(U\) be the true field for the receiver and the entire collection of zero-thickness screens, with the one prescribed plane. For any index \(j\) minimizing \(c_j\cdot d\) there is a fixed-size-in-scaled-units subpatch of \(M\Gamma_j\), lying on the incident side at distance comparable to \(h\) from \(\Gamma_j\), with a smooth nonnegative weight \(\chi_h\) of integral one in those scaled units, for which
\[
   h^{-2}\int_{M\Gamma_j} U(X)e^{-id\cdot X}
                   \chi_h((X-c_j)/h)\,dS_X=1+o(1).                  \tag{P2}
\]
In particular one point of that reflected wall has \(|U|>1/2\) for sufficiently large \(h\). A nonzero test persists at each fixed such configuration for all sufficiently small positive smooth thickenings and thin regular tree attachments as described in §5. These positive-thickness bodies cannot match their mirrors. No uniform lower threshold on the physical thickness as \(h\to\infty\) is claimed.

A further restriction is that on a fixed central ball the total incoming contribution from the screens is a bounded scalar multiple of the original plane, up to \(o(1)\) in all fixed smooth norms. This concerns the incoming part *before* applying the central receiver's inverse. The scalar can depend on the layout; the obstruction (P2) does not require that scalar, or the resulting total incoming coefficient, to be separated from zero.

## 2. The full return system when the centers approach the mirror in angle

Use the density norm \(\|f_j\|_*/h\) of **sp-screen.md** and its maximum over the \(m\) plates. The single-layer trace symbol is \(\sigma=i/(2\sqrt{1-|\xi|^2})\) with the outgoing square root. In the notation of that proof \(\|\cdot\|_*^2\) uses the weight \(|\sigma|\) and the dual extension norm \(\|\cdot\|_\natural^2\) uses \(|\sigma|^{-1}\). The bound on the isolated inverse from (S2) is uniform. There is also a useful grazing consequence of that estimate. If a general incoming trace on plate \(j\) is
\[
                 e^{i\tau\cdot y} b_h(y/h),\qquad |\tau|\le1,
\]
where \(y\in n_j^\perp\) is measured from \(c_j\) and the envelopes have uniformly bounded smooth norms in a fixed scaled neighborhood, its isolated density has bounded normalized norm. If \(|\tau|\to1\), this norm tends to zero. Indeed apply a fixed smooth cutoff in scaled coordinates, and write the squared dual norm divided by \(h^2\) as the integral of
\[
 2\sqrt{|1-|\tau+\xi/h|^2|}\;|\widehat b_h(\xi)|^2\,d\xi/(2\pi)^2
\]
with the cutoff included. The weight is continuous and has at most linear growth. Uniform envelope bounds give uniform integrability and the stated limit. This does not require a grazing asymptotic formula for the pointwise density.

Denote by \(T_{ji}\), \(j\ne i\), the negative isolated inverse at \(j\) applied to the incoming trace from an arbitrary outgoing density at \(i\); put \(T_{ii}=0\). Let \(w_{ij}=(c_j-c_i)/|c_j-c_i|\). Each unit normalized input produces at \(j\) a trace with tangential carrier \(\Pi_{n_j} w_{ij}\) and smooth uniformly bounded envelopes by §4 of **sp-screen.md**. Here \(\Pi_n\) projects onto \(n^\perp\). Thus \(T\) is bounded. For a path \(i\to j\to l\) a fixed nonzero mismatch
\[
                    |\Pi_{n_j}(w_{ij}-w_{jl})|\ge c>0              \tag{P3}
\]
makes \(T_{lj}T_{ji}\) tend to zero in operator norm. To see this along any subsequence, take a further subsequence with convergent directions and normals. If the incoming carrier at \(j\) becomes grazing, the preceding estimate applies directly. Otherwise the isolated true density on \(j\) is treated by (S4)–(S5) with the uniformly smooth envelope. Integration by parts on the fixed interior cutoff makes the outgoing envelope at \(l\) tend to zero with all fixed derivatives, and the remainder is arbitrarily small in the stated order of limits. The isolated inverse at \(l\) then gives the assertion also for grazing arrival there.

Every propagation direction has \(x\) component \(O(h^{-1})\). In the limit equality of the two projected directions at a middle plate forces equality of the actual directions, because their difference is parallel to \(n_j\), whose \(x\) component is bounded below in magnitude. We claim
\[
                             \|T^m\|=o(1).                          \tag{P4}
\]
For \(m=1\) this holds by definition. Otherwise take any length-\(m\) path of transfers and pass to a subsequence on which all the scaled centers \(c_j/h^2\) and normals converge. If every middle projection matched, every step in the limit would be in one common direction, with each scaled length at least \(a\). But \(m+1\) vertices from \(m\) plates repeat a vertex. A positive-length straight path in a single direction cannot return to a previously visited point. Thus some pair of successive steps has a limit mismatch and that product has norm \(o(1)\); the remaining factors are bounded. Finiteness of the path list proves (P4) by the subsequence criterion. In particular
\[
                 (I-T)^{-1}=(I+T+\cdots+T^{m-1})(I-T^m)^{-1}
\]
is uniformly bounded. This argument does not truncate the original multiple-reflection system.

Write \(f^{\rm inc}\) for the isolated-screen responses to \(p\). Adding the central receiver modifies the return operator by \(O(h^{-2})\) and the right side by \(O(h^{-2})\) in these normalized norms. The reason is that the list of densities of norm one sends bounded smooth incoming data to the center. Its inverse then gives bounded Cauchy data on an enclosing fixed sphere. The outgoing representation on that sphere yields \(O(h^{-2})\) smooth scaled envelopes at any plate, with its bounded carrier separated out. The same estimate holds for its direct response to \(p\). The dual estimate above absorbs even a grazing carrier. Hence the actual plate densities satisfy
\[
                  f=(I+T+\cdots+T^{m-1})f^{\rm inc}+o(1).          \tag{P5}
\]
All errors in (P5) use the normalized density norm.

For a path starting from the incident plane, any nonzero limiting contribution requires that its first propagation direction is \(d\), by (P3) with \(d\) as input, and every subsequent direction is the same by the same argument. If the initial incidence is grazing the contribution already vanishes. Therefore at a minimal \(c_j\cdot d\) plate,
\[
                          \|f_j-f_j^{\rm inc}\|_*/h=o(1).            \tag{P6}
\]
No positive-length path from an illuminated plate in the direction \(d\) can arrive there. Appending the propagation to the central bounded receiver shows similarly that every surviving path travels in limiting direction \(d\), including its last leg. Its scaled envelope becomes constant to \(o(1)\) on a fixed physical ball, with the last carrier converging to \(e^{id\cdot X}\) up to a constant phase. The uniform smooth bounds and the finite list prove the central assertion of §1, by taking the sum of the values at the origin as the bounded coefficient.

## 3. A reflected patch with a bounded test functional

Use \(c=c_j,\ n=n_j,\ n'=Mn\). Work in scaled coordinates \(Y=c+h y\) on the source \(y\in D_j\), \(X=c+h x\) on the reflected plate with \(x\in (Mc-c)/h+M D_j\). For \(X=MY\) one has
\[
                           n\cdot (X-c)=-2 n_x Y_x .
\]
By (P1) one can select a smooth nonnegative \(\chi_h\) of scaled integral one, supported in a uniform interior subdisk of the reflected plate with
\[
                               n\cdot x\le -b_0<0 .                \tag{P7}
\]
Indeed take a point of the original plate maximizing \(\operatorname{sgn}(n_x) Y_x\), move a small fixed fraction towards the center, and use the uniform lower inradius and upper diameter. The cutoffs in these coordinates have bounded smooth norms of every fixed order. For \(y\) in a bounded planar neighborhood of \(D_j\) and \(x\) on this patch,
\[
     b_0\le |x-y|\le C,\qquad
     w=(x-y)/|x-y|,\qquad n\cdot w\le -b_0/C .
\]

Consider the functional of any source density obtained by pairing its scattered field on this patch against \(e^{-id\cdot X}\chi_h(x)\) and dividing by \(h^2\). Its norm on the normalized density space is uniformly bounded. To prove this, omit the harmless factor \(e^{-id\cdot c}\) and integrate in \(X\) first. Before dividing by \(h^2\), the kernel in \(Y\) is
\[
       K_h(Y)=\frac h{4\pi}\int
            e^{ih(|x-y|-d\cdot x)}
                         \frac{\chi_h(x)}{|x-y|}\,dS_x.             \tag{P8}
\]
On the indicated \(y\) neighborhood \(K_h\) and its first **physical** tangential derivatives in \(Y\) are \(O(1)\). Here are details of the oscillatory estimate.

The tangential phase gradient is \(\Pi_{n'}(w-d)\). At a zero, \(w=d\) or \(w=d-2(d\cdot n')n'\), the only two unit vectors with the same projection. The first is excluded by (P7) and \(n\cdot d\ge0\). In the second case \(|n'\cdot w|=|n'\cdot d|\) must be bounded below, since otherwise \(w\) tends to \(d\), again impossible. By compactness, if the tangential gradient is sufficiently small at any point of the support, then \(|n'\cdot(x-y)|\) there is bounded below. The latter quantity is constant over the affine receiver plane for fixed \(y\). Thus the Hessian, the restriction of \((I-w\otimes w)/|x-y|\) to its tangent plane, is uniformly positive on the convex hull of the support; the distance bounds there follow from (P7). If the gradient is nowhere small, ordinary integration by parts suffices instead.

In the positive-Hessian case the gradient map expands distances by at least a uniform positive factor on this convex hull. Hence the area of \(\{|\nabla_{\rm tan}\varphi|\le s\}\) on the support is \(O(s^2)\) for the phase \(\varphi\). The part with gradient \(\lesssim h^{-1/2}\) costs \(O(h^{-1})\). On smooth dyadic shells \(|\nabla_{\rm tan}\varphi|\asymp s\ge h^{-1/2}\), integrating twice by parts with \(\nabla_{\rm tan}\varphi/(ih|\nabla_{\rm tan}\varphi|^2)\) costs \(O(h^{-2}s^{-4})\) in the integrand including differentiated cutoffs, times area \(O(s^2)\). Summing gives \(O(h^{-1})\) for the integral. Physical derivatives \(h^{-1}\partial_y\) only introduce bounded smooth amplitudes, so the same argument applies. This proves the claimed bound in (P8).

After multiplying (P8) by a smooth source cutoff equal to one on \(D_j\), its \(H^1\) norm in physical coordinates is \(O(h)\), hence also its dual norm \(\|\cdot\|_\natural\) by the multiplier bound. The same holds for its conjugate. Therefore the divided pairing is bounded by \(C\|f_j\|_*/h\). In particular (P6) permits replacing the true density by the isolated one in this pairing to \(o(1)\).

## 4. No jointly stationary return to the upstream side

If a subsequence has \(\mu_j\to0\), then \(\|f_j^{\rm inc}\|_*/h\to0\) by §2. Otherwise, along a further subsequence bounded away from grazing, apply (S4) to replace the isolated density by
\(2i\mu_j e^{id\cdot Y}\chi_-(y)\), where \(\chi_-\) is a scaled smooth interior cutoff with strip width \(\varepsilon\). By §3 the \(\limsup\) cost is \(O(\sqrt\varepsilon)\). For the trial density the divided pairing is
\[
 \frac{2i\mu_j h}{4\pi}
   \iint \exp\!\big(ih(|x-y|-d\cdot(x-y))\big)
           \frac{\chi_h(x)\chi_-(y)}{|x-y|}\,dS_y\,dS_x .             \tag{P9}
\]
A stationary point in the four planar variables would require \(w-d\) parallel to both \(n\) and \(Mn\). These normals are uniformly nonparallel. Indeed \(|n_x|\ge a_0\), and the width of the projection of a uniformly bounded \(D_j\) onto \(e_x\) is at most \(\operatorname{diam}(D_j)\sqrt{1-n_x^2}\), bounded below by (P1). Thus stationarity would require \(w=d\), impossible by (P7). Compactness gives a uniform gradient lower bound. Two integrations by parts already make (P9) \(O_\varepsilon(h^{-1})\). Letting \(\varepsilon\downarrow0\) proves the vanishing of the own-screen term without any pointwise estimate at a rim.

For a different plate \(i\) the field on the scaled patch is a smooth bounded envelope times the carrier \(e^{ih w_{ij}\cdot x}\) and a constant phase. The tangential mismatch \(|\Pi_{n'}(w_{ij}-d)|\) is bounded away from zero. Otherwise a limiting difference of two vectors in the mirror plane is parallel to \(n'\) with nonzero \(x\) component, forcing \(w_{ij}\to d\); but \(w_{ij}\cdot d\le0\) by choice of \(j\). Integration by parts thus gives \(o(1)\) from every such plate. The central scattered field is \(O(h^{-2})\) by its bounded input and the outgoing representation. Finally the plane contributes exactly one. This proves (P2) for the full system.

## 5. Physical obstruction at finite size

Fix a sufficiently large finite \(h\) first. From (P2) a relatively open subset of the reflected subpatch has \(|U|>1/2\). This subset is in the actual fluid of the original array, and has distance at least \(b_0h\) from its own plate. The two intersecting closed plates \(\overline{\Gamma_j}\) and \(M\overline{\Gamma_j}\) have a common point and are convex individually, so their union is star-shaped about such a point. They are separated from all other plate pairs and the central ball by distances of order \(h^2\). On the reflected subpatch a point away from the source plate has access from the side of its reflected face to the unbounded common exterior. One may travel from a short displaced point in the outward normal half-space directly away from the pair along a ray from a common point, then around the finitely many disjoint enclosing balls.

Choose regular finite connecting arcs and their mirrors avoiding an observation point and a compact access path after a short initial normal segment. Finitely many smooth arcs can be avoided by perturbing that path in the three-dimensional open fluid; the observation point itself may be selected off their closed one-dimensional images. Use the positive-thickness ellipsoids and smooth necks of **sp-screen.md** §6. The path and a local normal access segment persist for sufficiently small thickness, with the observation on a nearby reflected wall away from the rim and attachments. For every such fixed configuration the actual original exterior field converges uniformly near this point to the screen field by the variational convergence there and interior estimates, because this neighborhood is separated from the original solids and arcs. Thus the physical total is nonzero at an exposed point of the other wall. Equality of full far fields would force zero there. This excludes the indicated connected physical thickenings, even under further sufficiently small smooth shape changes.

This obstruction reaches transverse, mirror-crossing layouts rather than using an almost coincident patch or a missing double eigenvalue. It assumes a fixed finite number of geometrically separated plate pairs with a scaled width across the mirror and the stated thickness limit. A plate centered well off the mirror, a dense interacting group with separations comparable to its diameter, or a thick connected reflector which is not a small perturbation of the screen problem is outside the proof. In particular (P2) is not a universal high-frequency statement for all bounded materials.
