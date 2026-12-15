# One-wave identification with a long thin axial extension, including bodies disjoint from the axis

## Statement

Fix in advance \(k>0,\ d\in S^2\) and **only** the coefficient-one plane \(p=e^{ikd\cdot x}\) in three dimensions. Each obstacle is a nonempty bounded connected open material with smooth compact connected embedded one-sided complete boundary and connected own exterior. Each true exterior total solves Helmholtz, vanishes on the whole wall and is \(p\) plus an outgoing field with far term \(e^{ik|x|}F(x/|x|)/(4\pi |x|)\). Let \(A\) be invariant under rotations about a line parallel to \(d\), with cylindrical coordinates \((\rho,z)\) based on an origin on that line and oriented along \(d\). Let \(B\) be any legal obstacle, without a symmetry or size restriction. Use the entire complex far field.

For every \(R>0\) there is a finite \(H=H(k,R)>4R\) such that for every \(M>H\) there is \(\epsilon_0=\epsilon_0(k,R,M)>0\) as follows. Suppose for some \(0<\epsilon\le\epsilon_0\)
\[
 \bar A\subset B_M(0),\qquad
 \bar A\setminus \bar B_R(0)\subset\{\rho\le\epsilon\},
 \qquad \sup_{x\in A} z(x)>H.                                      \tag{I}
\]
Let \(I=[5R/4,3R/2]\), and write \(A[z]=\{\rho\ge0:(\rho,z)\in\bar A\}\) in the meridian. Assume either of these two arrangements.

1. \(A\) has no points below \(z=-R\), and \(A[z]\) is a closed radial interval starting at zero for every \(z\in I\).
2. On \(I\) and \(-I\), \(A[z]\) is one nonempty closed radial interval. There is a continuous function \(0<b(z)\le\epsilon\) for \(-3R/2\le z\le3R/2\) with \(b(z)\in A[z]\) throughout. In particular the body may have an open axial bore and miss the axis altogether.

Then \(F_A=F_B\) implies \(A=B\).

The same conclusion holds after reversing the height direction and the geometric conditions together. The hypotheses concern the reference alone. The material inside the central ball can vary, with no compactness or curvature bounds on its wall. There is no smallness assumption on \(kR\), or bound on resonance amplification. The height threshold is independent of the final housing \(M\). The thickness threshold need not be. The conclusion is a subclass theorem for the axial question.

## Proof

We include the full supporting annulus theorem and its proof in Part II. We first prove the reference-only result. All section and equation numbers given by Arabic numerals without the prefix I refer to Part II. In Part I all columns and fields use exactly the stated input, with a common coordinate phase removed if necessary.

### I.1. A family of limits on a smaller exterior

Fix \(k,R\). Temporarily drop the height requirement in (I). Let a sequence of references satisfy the remaining hypotheses with \(\epsilon_n\to0\) and one fixed finite \(M>4R\). We can take one arrangement along a subsequence. We claim that after subselection the true totals, extended by zero through each material, have the following properties.

* On \(|x|>2R\) away from the axis they converge smoothly on compact sets to a field \(V\). The latter extends through the axis on \(|x|>2R\) as a smooth Helmholtz field with \(V=p+\) an outgoing solution. Its imaginary flux \(\Im\int_{|x|=S}\bar V\partial_r V\) is zero on every sphere \(S>2R\).
* The extended fields are uniformly bounded on each compact subset of \(|x|>2R\) along this subsequence. For every real quadrature \(v_n=\Re(cU_{A_n})\) with fixed \(c\) and \(v=\Re(cV)\), and every fixed \(S>2R\),
\[
       \limsup_n \max_{|x|=S}|v_n(x)|\le\max_{|x|=S}|v(x)|.          \tag{I.1}
\]
These claims involve one experiment at a time and do not use a competitor. Constants here can depend on the sequence. A separate step will be necessary to make the exterior bound for the limits independent of \(M\).

On the open set \(|x|>R,\ \rho>0\), all compact subsets are eventually free. The far estimate in the appendix of Part II, for housing \(M\), starts the bounds. Propagate them on compact paths from the end using the disk estimate (2) for a real part and an imaginary part. For the imaginary part the distant cosine is simply shifted, so its box ends and sign estimates are obtained by the same proof. One may enlarge the auxiliary box for each compact path. A finite cover and the interior estimates give compact convergence off the axis after subselection. In the region beyond \(M\) we also have smooth local convergence across the axis by the exterior sphere estimates. In particular the correction of the limit is outgoing by its free-sphere representation.

To bound the fields near the rest of the axis we show first that there is a fixed height \(z_+\) in the interior of \(I\) with a bound along the straight radial segment from a small fixed radius \(a>0\) down to the outermost point of \(A_n[z_+]\),
\[
                    |U_{A_n}(\rho,z_+)|\le C(1+|\log(\rho/a)|).
                                                                        \tag{I.2}
\]
The segment is taken from the own fluid. In arrangement 2 choose such \(z_-\) in the interior of \(-I\) as well. To see this use the first two paragraphs of Section 6, the bounded-arm count. Their inputs are only smooth local boundedness off the axis in (3) for this single body, the box bounds and Sections 4–5. Specifically take a fixed center and a small fixed scale \(s=2a\) so the whole local height window lies inside the designated band, with all required cutoffs as in Section 4. Use the actual unscaled real and imaginary parts, in turn. Their controlled high-component counts are unchanged by shifting the far cosine. Among sufficiently many distinct fixed height marks, pass to a subsequence on which the arm maxima for each part are bounded or diverge. The count of diverging arms for each is uniform, by exactly the tree and fixed-\(q\) argument at \(q=1/2\) in Section 6. Hence a common mark remains. The logarithmic bound follows from the fixed-scale \(h\). The argument needs no crossing in \(K\), no pair, and no nonzero limit. We take \(a\) as small as necessary in terms of \(k,R,M\) from the outset, and \(\epsilon_n<a\) for late indices.

Fix \(Z>M+2R\). In arrangement 1 consider the solid cylinder \(\rho<a,\ z_+<z<Z\). Its bottom is controlled by (I.2) and the zero material trace, its top and side by the far and off-axis bounds. In arrangement 2 use the open region \(\rho<a,\ -Z<z<Z\) with the following relatively closed set removed
\[
             z_-\le z\le z_+,\qquad b_n(z)\le \rho<a .
\]
Its new boundary consists of a side on the material and the two annuli \(b_n(z_\pm)\le\rho<a\). Those annuli are controlled by (I.2) and the single-interval hypothesis at the cuts. This region retains the full narrow bore between the cuts if there is one. In both cases restrict the region to the actual fluid. Any further boundary on the material has zero trace. Continuity of \(b_n\) suffices.

The total volume of either region is at most \(2\pi Za^2\). Apply the comparison (9) for each sign of each quadrature with a constant plus one inverse distance per cut, centered at the corresponding axial height. In arrangement 2 these poles may lie **inside** the open region. This causes no difficulty. Excise small closed balls about them for each fixed field, which is bounded there for that index. The positive harmonic comparison diverges on the excision boundaries as the radii tend to zero. The Newton integral estimate in (9) is unchanged on the excised set. Taking \(a\) sufficiently small allows absorption, giving a uniform constant away from the cut poles. In arrangement 1 the lower axis beyond \(|x|=2R\) is in the free half-space \(z<-R\), with compact bounds there by propagation or ordinary interior estimates. For precision one can use (2) in half-disks centered on the axis, starting from the far end along that axis. For these disks the proof of (2) is unchanged, using the axis alternative in the appendix when needed. Thus all compact subsets of the exterior of \(2R\) are covered (choose \(a\) small compared to \(R\)).

The bounded limit solves across the axis by the logarithmic cutoff proof in Section 6. On spheres beyond \(M\) the imaginary flux is zero by passage from the original zero-trace fields. Green's formula for the extended limit gives zero flux for every \(S>2R\). To prove (I.1), choose a subsequence and maximizing points tending to a sphere point \(x_0\). For a real quadrature extended by zero, \((\Delta+k^2)|v_n|\ge0\) distributionally. For example apply the equation on the fluid to \((v_n^2+\delta^2)^{1/2}-\delta\), a convex function with zero value and derivative at zero, and let \(\delta\downarrow0\). The zero extension at the wall produces no negative term. Thus \(e^{ky}|v_n(x)|\) is subharmonic in the four variables \((x,y)\). Apply the ball mean inequality at the maximizing points with \(y=0\), at any sufficiently small fixed radius. Uniform local bounds and almost everywhere convergence give the limiting mean for \(e^{ky}|v(x)|\), also for the moving centers by convergence of ball indicators. Let the radius tend to zero. This proves (I.1).

### I.2. A uniform far bound for the limits independent of length

We claim that the family of **all** such limits as \(M\) varies is bounded on \(|x|=3R\) by a constant depending only on \(k,R\). The members are defined on \(|x|>2R\), have the same plane, are rotational, have outgoing corrections and have zero imaginary flux. These facts alone would not justify the claim. We also need the origin of each limit in I.1.

If the claim fails, choose \(V_j\) with maxima \(L_j\to\infty\) at \(S=3R\). Normalize by \(L_j\). Just as in the appendix, outside this sphere every subsequential limit is outgoing with zero flux, hence zero by Rellich. Thus the maxima on \(4R\le|x|\le5R\) are \(o(L_j)\) before normalization. Choose \(|c_j|=1\) so the real quadrature \(v_j=\Re(c_jV_j)\) attains \(L_j\) at a maximizing point. Let \(M_j(r)=\max_{|x|=r}|v_j|\), and maximize
\[
                M_j(r)(r-5R/2)^{l_j},\qquad 5R/2\le r\le5R ,
\]
with \(l_j\to\infty\) sufficiently slowly. The maximizer \(r_j\) lies strictly between \(5R/2\) and \(4R\). Apply (A1)–(A3) with outward sign and scale \((r_j-5R/2)/l_j\). Choose in advance as many alternating samples as needed for the planar contradiction with a housing of radius \(5R\). After subselection the sample magnitudes are at least \(\beta M_j(r_j)\) with fixed \(\beta>0\), and the outward radial attachments retain their strict signs up to the final sphere where the maximum is less than \(\beta M_j(r_j)/2\). All these finitely many compact attachments are at positive cylindrical radius for each fixed large \(j\), using positive scaled radii also in the axial alternative.

Now hold \(j\) fixed. Approximate \(V_j\) by its **own defining sequence** of single physical experiments from I.1. Smooth off-axis convergence transfers the strict signs along the attachments and the sample lower bounds with arbitrarily small losses. On the entire final sphere (I.1) transfers the upper bound with arbitrarily small loss for this fixed quadrature. Thus we can arrange that each actual sample is more than twice the maximum magnitude on the cut sphere. The sign components inside this sphere now have the zero material condition on the actual obstacle, wherever it lies inside the cut. Parts of that obstacle beyond the sphere are irrelevant. The volume bound in the appendix gives a bound for their number depending only on \(k,5R\). The attachments violate planar noninterlacing. This proves the claim. In particular no uniform convergence in \(j\) or uniform a priori bound in the various larger housings has been used.

The sphere estimates of the appendix applied at \(3R\) now give \(H_0=H_0(k,R)>4R\) such that
\[
                     |V-p|<1/4\qquad(|x|\ge H_0)
\]
for every limit in this family. The same analysis covers the reverse height direction, with the far cosine phases changed according to the sign of the oriented axis.

### I.3. From the reference to the actual filled pair

Take \(H=H_0+4R\). Suppose that for one \(M>H\) there were counterexamples for arbitrarily small \(\epsilon\). Take a sequence with \(\epsilon_n\downarrow0\) and a subsequential limit as in I.1. Fix \(L=R/2,\ z_0=H_0+2R\). Connectedness of \(A_n\), its height in (I), and a point of its closure in the positive cut band imply material at height \(z_0\). It has radius at most \(\epsilon_n\).

Use \(\eta=\eta(k,M)\) from Part II. The closed annular window
\[
              \eta L\le\rho\le L,\qquad |z-z_0|\le L
\]
can be connected to infinity through nonzero values of \(U_{A_n}\) for all sufficiently late indices. Indeed extend its outer radius horizontally out to a fixed radius \(P>M\) so large that the original exterior bound for housing \(M\) gives \(|U_{A_n}|\ge1/2\) beyond \(P\). The enlarged compact annulus stays off the axis at \(|x|\ge H_0\) and is eventually free. Its nonvanishing follows from smooth convergence to \(V\) there. Every horizontal outward ray from the window is thus in the reference fluid with no zeros.

All these rays belong to \(E_n\). Otherwise follow a ray from infinity to its first contact with the competing closed material. On approach through \(E_n\) its true total equals the reference total, and the competing zero trace would contradict nonvanishing. This argument is valid even if the competitor was supposed to surround the projection or make a hidden chamber. Part II at housing \(M\) now forbids the actual material at height \(z_0\) for any distinct matching pair. This contradiction proves the reference-only theorem.

The two arrangements are nonvacuous for arbitrarily large \(kR\) and each \(M>H\). For example one may start with a slender capped solid reaching from a central bulge to a tip at a height between \(H\) and \(M\), leaving the upper cut band a straight solid cylinder of radius less than \(\epsilon\). For the second arrangement take a thin annular straight tube over both bands, with inner radius \(\epsilon/4\), outer radius \(\epsilon/2\), a smooth outward bulge confined to \(|z|<R/2,\rho<R/2\), and smooth rounded closures past both bands within the housing, with the upper closure beyond \(H\). Smooth the ends in the positive-radius meridian keeping the bands and the intervening inner radius fixed. Rotation of the resulting simple closed profile gives a solid torus with connected full boundary and exterior. The bulge size need not tend to zero. No approximation of an incident plane by finitely many modes enters the result.

