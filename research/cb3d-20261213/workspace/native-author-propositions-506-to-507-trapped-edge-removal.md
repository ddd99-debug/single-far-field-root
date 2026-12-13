# Proposition 506. Escape over a trapped component forces arbitrarily distant finite returns at every ordinary edge

## statement

Use the two actual signed fields of Proposition 256 for a smooth original reference. Select the common hypersurface components on which \(\nabla U^+\cdot\nabla U^+\) is not identically zero, taking both determinations when available. Use only the literal kernels away from source circles. Let \(\mathcal O\) be a connected component of the open space of oriented wall-avoiding real lines not parallel to \(d\). Suppose a sequence of points on the selected components tends to infinity with limiting line in \(\mathcal O\), in the sense of Propositions 256–257.

Let a boundary line not parallel to \(d\) touch the wall just at \(y\), with nonzero curvature of the normal section along the line. Write \(w=\nu(y)+iv\), where \(v\) is a real unit tangent chosen so \(\nu(y)\times v\) is the oriented line direction. Then there are values of \(s\) of arbitrarily large finite modulus such that
\[
                             y+s w
\]
is an ordinary single contact reached as a limit of selected common hypersurface points. In particular the two signed fields vanish there on the indicated one-sided determination. The approaches can be taken in the fixed complex two-plane with coordinates \(s,a\) given by \(Z=y+s w+a\bar w/2\), in a fixed small sector about positive real \(a\). This result does not assume a rim or an exterior escape path of the line past the material.

## proof

The selected union is locally analytic, since the condition of identical vanishing of the holomorphic marker on an irreducible component is constant on it. In particular the dichotomy of Proposition 257 holds for this selection. In its proof restrict the reciprocal sums and the finite local projections to these components; the same zero counts, local finiteness, and Hankel test apply. The selection is intrinsic under changes of spatial chart and of local labels of the lifts. Hence every fixed line parameter in \(\mathcal O\) has arbitrarily high selected radial points. This also holds in charts translated by the fixed \(y\), since the limiting line in Proposition 257 is intrinsic.

Translate \(y\) to zero and put \(b=\bar w/2,\ \alpha=d\cdot w\ne0\). The boundary line cannot cross the interior of the material, since lines in \(\mathcal O\) avoid the bounded material. The normal section graph in its direction has strictly negative second derivative with respect to the exterior normal. Thus for \(|\arg a|\le\pi/3,\ 0<|a|\le a_0\) small we have the clearance estimate (1) of Proposition 260 on the closed material, with \(Y\) measured from \(y\):
\[
                        |a-w\cdot Y|\ge c(|a|+|Y|^2).
\]
All such lines belong to \(\mathcal O\). Indeed near the boundary line the wall-avoiding side is one connected side by the nondegenerate minimum of signed distance to the wall along the line and uniqueness of the contact; the minimum varies smoothly with nonzero derivative in the outward shift. Remote points have fixed clearance. The sector is connected and contains small outward shifts.

At large \(|s|\) the characteristic polynomial is \(2s(a-w\cdot Y)+(ab-Y)^2\). The preceding bound makes its last part a uniformly small relative correction. Choose \(s=\sigma\tau^2/\alpha\), \(\sigma=\pm1\). The square roots are holomorphic over the sector and the full large \(\tau\) exterior on each sign, continuously over the material. For this step even winding suffices: the lines in \(\mathcal O\) have the even wall windings of Proposition 257. The leading factor has even winding also on material loops. Indeed the map on first homology from the wall onto that of the material is surjective by the Mayer–Vietoris sequence for its decomposition of the three-sphere with the exterior, using a tubular collar and \(H_1(S^3)=0\). Alternatively a spanning chain in the three-sphere cuts the exterior part of a cycle's filling off along the wall. The sector is contractible, so the square-root choices can be made simultaneously. Both signs on the connected wall are retained.

The uniform profile proof of Proposition 260 now applies, including the flat volume extension, since it needs the root on the material but no path to an outside line once the root exists. On each of the finitely many choices the root equations are
\[
                    A_\pm(\tau,a)=e^{\pm ik\sigma\tau^2},              \tag{506.1}
\]
with smooth one-sided \(a\)-jets to zero, holomorphic in \(\tau\), and bounds \(C_j e^{B|\tau|}\) on every fixed \(a\)-derivative of order \(j\), with \(B\) independent of \(j\). The circle at \(a=0\) is an ordinary single contact at large finite \(|s|\), by the same quadratic clearance and \(\Re(1/s)\to0\). All large roots can be represented with \(\Re\tau\) large positive and \(|\Im\tau|\le C\), by the two signs in (506.1) and the freedom to choose \(\sigma\) and the square-root sign.

Suppose the set of finite limiting heights on the closed smaller offset sector \(|\arg a|\le\pi/4\) were bounded. Take a large fixed height \(D\) above them. For sufficiently small offsets there are no selected roots of heights \(\Re\tau\) between \(D\) and \(D+1\), by compactness of the bounded strip segment. At every interior offset there are nevertheless roots above \(D+1\). Over the open smaller sector consider their minimum
\[
              m(a)=\min\Re e^{\tau/L},
\]
where \(L\) is fixed large enough for \(\cos(\Im\tau/L)>1/2\). The minimum is positive, continuous and superharmonic. In fact on a compact radial band the selected restrictions are analytic curves with locally finite projection in \(a\), since a vertical component is impossible by radial growth of one plane along a complex ray. A local branch near any one competitor persists as a finite multigraph, so roots high enough cannot compete locally. The minimum thus uses only finitely many local graphs, with no loss at the lower cutoff. Off branch values it is a minimum of harmonic functions; continuity with multiplicities removes the isolated branch values for the supermean inequality. The same reasoning gives continuity of the minimum height \(h(a)=\min\Re\tau\), and \(|h-L\log m|\le L\log 2\).

There are offsets \(a_j\to0\) in this sector with
\[
                       h(a_j)\le C_1+C_2\log(1/|a_j|).             \tag{506.2}
\]
For detail take \(r_j=(9/10)^j r_0\) and disks \(B(r_j,r_j/100)\) starting at small positive \(r_0\). From any chosen point of one disk the next occupies a fixed positive fraction of the disk of radius \(r_j/4\) centered there, contained in the open sector. The positive supermean gives a point of the next disk with \(m\) at most a fixed constant times its current value. Iteration gives (506.2).

By the supposed absence of high finite arrivals, \(h(a)\to\infty\) as \(a\to0\) in this sector, for a bounded subsequence would give a finite arrival above \(D\). Set \(R_j=h(a_j)\). On the straight segment from zero to \(a_j\), take the **first** occurrence of height \(R_j\), that is the first offset where the continuous minimum is \(R_j\). Choose an actual minimizing root there. On the whole smaller segment every root above the cutoff has height at least \(R_j\). Follow the chosen root toward zero until its height reaches \(2R_j\). This is possible: for fixed \(j\) the closed band of these heights is free of roots sufficiently close to the vertex by the same absence of arrivals. On the remaining compact segment, continuation of a root can pass a branch value by the local power parametrization, with finitely many charts needed in the closed band, enlarging it slightly at its ends. It cannot exit below \(R_j\). The signs in (506.1) can be kept fixed along this path.

We have produced a path across the strip between heights \(R_j\) and \(2R_j\) with \(|a|\le |a_j|\le e^{-c R_j}\) for large \(j\), by (506.2). The functions in (506.1) satisfy Proposition 259 on the required disk about \(3R_j/2\). Its polynomial-image contradiction proves the assertion. This use of the **lowest** branch does not require a uniform upper bound on all radial heights in an interior line chart.

# Proposition 507. Escape forces holomorphic removal on almost every ordinary boundary ruling

## statement

Assume the escape hypothesis and the selection of Proposition 506. In each open chart of its ordinary boundary lines, parametrize the lines by the contact point \(y\) and the real unit tangent \(v\) as there, with smooth three-dimensional measure. Then for almost every parameter, every sufficiently high finite arrival of the type in that proof is a simple root of \(U^+\) along the ruling, carrying a common graph. At almost every parameter two distinct such arrivals have independent vectors of signed ruling derivatives. Hence **all** ordinary single contacts of Proposition 505 on that oriented ruling are removable for both fields on the stated determinations. The conclusion of removal holds on an open dense full-measure subset of each chart.

## proof

We use countably many smaller charts with a uniform large lower cutoff on \(|s|\). Write \(n=\nu(y), w=n+iv,\ e=n\times v\). An ordinary finite contact \(P=y+s w\) has local smooth face coordinates \((y,v,s)\). Indeed its real characteristic circle is tangent there and clear elsewhere. The signed distance minimum along that circle is nondegenerate. It varies smoothly, its differential proportional to \(d\Re(w\cdot P)\) with the covector frozen, by differentiating the complex incidence equation at the critical point. More explicitly the linear constraint on the displacement \(dy_*\) of any point on the circle is \(w\cdot dy_*=w\cdot dP\), so its normal displacement is \(\Re(w\cdot dP)\). A positive displacement is to the clear side. In the stated parametrization
\[
 w\cdot dP=i v\cdot dy,\qquad
 e\cdot dP=(1+s h)t+i s\theta\quad\text{when }dy=t e,
 \qquad h=e\cdot dn[e],\quad\theta=e\cdot dv .
\]
The second map has real rank two since \(\Re(1/s)+h>0\), and the complex \(s\) variation fills the remaining direction \(w\). This proves the coordinate assertion. The nearby tangent lines with one strict contact indeed bound the same line chamber, by the neighborhood argument of Proposition 506.

Work on either available marked germ, with \(U=U^+\). It is holomorphic on the clear side, smooth up to this face, and holomorphic in \(s\) along it, by the smooth one-sided kernel estimates of Propositions 260 and 264. The same holds for ambient derivatives. The ruling order at the high contacts is finite. On the full exterior of a large circle on the radial double cover at the given parameter, the limiting profile continues with the estimates in (506.1). On a ray of quadratic growth of the incident term the layer correction is exponentially smaller. The restriction is therefore nontrivial. The set of limiting contacts in a marked chart can be enlarged to the closed relative trace of the closure of the selected interior hypersurfaces. We keep only contacts in the high region of this argument. This gives measurable sets after imposing any exact ruling order.

Suppose contacts of order \(m\ge2\) project to a set of positive measure. Locally they lie on the smooth graph \(s=s(y,v)\) obtained by solving \(\partial_w^{m-1} U(P)=0\), with \(w\) fixed in the ambient derivative at each parameter. Its complex derivative in \(s\) is nonzero. Countably many such neighborhoods suffice, so on some graph the contact set has positive parameter measure. At almost every parameter in this set all ambient tensors \(d^j U(P)\), \(0\le j<m\), vanish. In fact if the previous tensor vanishes on the set up to a null set, its differential in all parameter directions vanishes at density points of that subset. Thus \(d^j U\) kills the graph directions in one slot with the other slots arbitrary. Those directions together with \(w\) span \(\mathbb C^3\), by the two displayed differential formulas (variations of \(s\) do not change them). And \(d^j U(w,\ldots,w)=0\) by the order. This proves the induction, starting from \(U=0\).

At a density point \(P_0\) of the resulting set freeze \(w_0,e_0\). Use coordinates
\[
 H=\partial_{w_0}^{m-1}U,\qquad
 a=w_0\cdot(P-P_0),\qquad z=e_0\cdot(P-P_0).
\]
They are holomorphic on the clear side with an invertible smooth boundary differential since \(\partial_{w_0}H(P_0)\ne0\). The smooth inverse function theorem gives a chart to the boundary, with clear side \(\Re a>\psi(\Im a,z,H)\), \(d\psi(0)=0\). Here and below it suffices to take smooth extensions to finite order across the face for real differentiation. They can be made after flattening by taking linear combinations of reflected values at finitely many different positive scales, matching normal derivatives by the Vandermonde system.

On \(H=0\) the restrictions of all tensors of order below \(m\) vanish on a positive surface measure subset of its boundary. Indeed the graph map to \((\Im a,z)\) has rank three at the center by the differential formulas, and the chosen subset maps into \(H=0\). The boundary uniqueness proof of Proposition 268 applied in the two complex coordinates \((a,z)\) gives identical vanishing on this one-sided graph. In particular in these coordinates the derivative of order \(m\) of \(U\) on the graph has only its pure \(H\) term, whose coefficient divided by \(m!\) stays bounded away from zero near the center.

There are no other nearby interior zeros. For a point \((H,a,z)\) in the side with \(H\ne0\), the point \((0,a+C|H|,z)\) lies on the interior graph for a fixed sufficiently large \(C\), by bounded first derivatives of \(\psi\). Taylor expand from there using an extension of order \(m+1\) on a smaller chart. The only leading term is the indicated nonzero coefficient times \(H^m\), with error \(O(|H|^{m+1})\). Thus all nearby zeros are on \(H=0\), where \(\nabla U=0\). No selected component can meet this neighborhood by the holomorphic marker condition. This contradicts the closure defining the contact set. It proves the null assertion for multiple contacts.

At a simple contact the same coordinate construction with \(H=U\) gives a connected interior zero graph reaching the face. It contains an interior open piece of the selected common hypersurface by simplicity and arrival. So \(U^-\) vanishes throughout this graph and the marker is nonzero somewhere on it. This also supplies a common simple graph for nearby parameters by the implicit function theorem. Use Proposition 268 for each pair of distinct contacts, on countably many such pair charts. Its final independence argument does not require a return path to the real end here. If a constant linear relation holds on the interior open set, it continues into the small clear offset sector at the contact and along the radial double cover there. The opposite quadratic exponential growth rays in (506.1) force both constants to vanish. All other steps in that argument use just the local simple graphs.

Proposition 506 supplies arbitrarily high finite arrivals for every parameter. Outside the combined null sets there are therefore two distinct simple arrivals with independent vectors. Apply Proposition 505 with \(b=2s\). The two simple graphs and independence persist on an open parameter neighborhood, which proves the last assertion.

This removes an obstruction to continuation at finite radial parameters. It neither bounds the domain of continuation after crossing a source surface nor guarantees escape for a common hypersurface issued from a real zero wall.
