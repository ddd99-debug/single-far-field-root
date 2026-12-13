# A necessary angular correction at a complex contact of an escaping rival

## Statement

Fix the original \(k>0,\ d\in S^2,\ p=e^{ikd\cdot x}\). In testing a route from auxiliary illuminations to this single prescribed plane, retain its atom of coefficient one and write the auxiliary incident field as
\[
 I=p+H\eta,\qquad H\eta(z)=\int_{S^2}e^{ik\omega\cdot z}\,d\eta(\omega).
\]
Here \(\eta\) is a finite complex Rajchman measure on the sphere, meaning \(H\eta(x)\to0\) for real \(|x|\to\infty\), and \(|\eta|(\{d\})=0\). In particular any \(L^1\) density qualifies. At \(\eta=0\) the illumination is exactly the CB plane. Solids below satisfy all the original wall, material and exterior connectedness, smoothness and one-sidedness hypotheses, with unrestricted genus. Each comparison concerns the complete complex FF4 at the stated incident field.

Let \(A,B\) give equal columns for \(I\), and let \(q=\partial_\nu(I+s_A)\) be the actual conormal on the whole wall of \(A\). For a unit \(n\perp d\) suppose \(g=h_B(n)-h_A(n)>0\), where \(h\) denotes the support function of the closed material. For **every** \(0<g'<g\) there are a real \(x\), \(T>g'\), and \(y_*\in\partial A\) such that
\[
 x\cdot n>h_A(n)+g',\quad (x-y_*)\cdot d=0,\quad |x-y_*|=T.
\]
For all these contacts with \(T\) sufficiently large (a threshold of the fixed inner reference geometry), the correction is subject to
\[
 \left|1+\int_{S^2}
        e^{ik(\omega-d)\cdot x}\,e^{-kT(1-\omega\cdot d)}\,d\eta(\omega)\right|
 \le C_A\|q\|_\infty
          \exp\!\left[-kT+k\sqrt{D^2+2\sqrt2 DT}\right],\quad
 D=\operatorname{diam}(\partial A).                                    \tag{1}
\]
The constants \(C_A\) and threshold stay bounded on a smoothly convergent family of inner reference walls. This contact result permits crossed competitors and hidden common fluid. Its meaning for the original plane is the strict incompatibility of a distant contact with bounded physical conormal.

Now take exact auxiliary pairs \(A_j\Subset B_j\) with \(A_j\to A\) smoothly as original bodies. Suppose \(I_j=p+H\eta_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\). No compactness assumption is made on the outer walls. On any subsequence with \(\sup_{\bar B_j}|x|\to\infty\), put \(L_j^\perp=\sup_{\bar B_j}|\pi_d x|\). Then \(L_j^\perp\to\infty\), and there are contacts as in (1) with \(T_j\ge L_j^\perp-O_A(1)\) and
\[
       \int e^{ik(\omega-d)\cdot x_j}
                      e^{-kT_j(1-\omega\cdot d)}\,d\eta_j(\omega)
                         =-1+O(e^{-kT_j+C\sqrt{T_j}}).                 \tag{2}
\]
Consequently the following costs hold for these same contacts.

* If \(\operatorname{supp}\eta_j\subset\{\omega\cdot d\le1-\Delta\}\) for fixed \(\Delta>0\), then
\[
             \liminf_j {\log(2+\|\eta_j\|_{\rm TV})\over kL_j^\perp}
                      \ \ge\ \Delta .                                  \tag{3}
\]
This includes the separated angular bands in the historical two-wall construction with an additional incident term.
* If \(d\eta_j=h_j\,d\sigma\), \(1<p_0\le\infty\), \(1/p_0+1/p'_0=1\), then
\[
       \|h_j\|_{p_0}\ \ge\ (1-o(1))
                   \left({p'_0 kT_j\over 2\pi}\right)^{1/p'_0}.        \tag{4}
\]
* If instead \(\|\eta_j\|_{\rm TV}\le M\), then for every \(a>0\)
\[
 |\eta_j|\big\{1-\omega\cdot d\le a/(kT_j)\big\}
                    \ \ge\ 1-Me^{-a}-o(1).                            \tag{5}
\]
Every weak-star limit of the variation measures along this subsequence therefore has an atom of mass at least one at \(d\), although the complex measures \(\eta_j\) themselves converge weak-star to zero.

In particular a uniform bound in either the class (3) of gapped measures of bounded total variation or the class (4) of bounded \(L^{p_0}\) densities supplies a common bounded housing for all the outer walls in such a sequence. For an application directly testing the pure endpoint, let \(T_A\) be the union of the bounded nonzero components of the fixed original total \(U_A[p]\) in its own exterior. If \(|T_A|<8\pi^4/(3k^3)\), fix **any** open calibration ball of finite positive radius \(V\), any finite norm bound and either of these two angular classes (with fixed \(\Delta\) or \(p_0>1\)). There are a smooth neighborhood of \(A\) and a number \(\epsilon>0\) such that any exactly matched strict pair \(A'\Subset B\) with \(A'\) in that neighborhood and a correction in the indicated norm class satisfies
\[
                              \|H\eta\|_{L^2(V)}\ge\epsilon .            \tag{6}
\]
No bound on the location, size, curvature, topology or clearance of \(B\) is assumed. In particular (6) holds for the previously established references with connected nonzero set. A nonzero correction at a given finite stage still changes the incident field.

## Proof

**Properness in the longitudinal complex planes.** Write \(z=x+itd,\ R=(|x|^2+t^2)^{1/2}\). On every continuous square-root lift \(r_y^2=(z-y)^2\) off the real source cones of the compact smooth wall \(\Gamma=\partial A\), the outgoing and reflected germs are
\[
 I(z)-\frac1{4\pi}\int_\Gamma q(y)e^{ikr_y}/r_y\,dS,\qquad
 I^\sharp(z)-\frac1{4\pi}\int_\Gamma \bar q(y)e^{-ikr_y}/r_y\,dS,\quad
 I^\sharp(z)=\overline{I(\bar z)}.
\]
At real fluid points the positive lift gives the physical totals. These formulas use the direct physical single-layer representation, valid for any entire incidence solving Helmholtz. The key new point about the mixed illumination is boundedness of longitudinal simultaneous zeros on **all** lifts, for each fixed \(A,I\).

Write \(T=|t|\). For \(t<0\) use the outgoing incident term; for \(t>0\) use the modulus of the reflected one. In either case its modulus divided by \(e^{kT}\) is at least
\[
                       1-\int e^{-kT(1-\omega\cdot d)}\,d|\eta| .
\]
The integral tends to zero as \(T\to\infty\), by the absence of an atom at \(d\). On the other hand \(|\Im r_y|\le T\) for any root: with \(r_y=u+iv\), \((T^2-v^2)(T^2+u^2)=T^2|\pi_d(x-y)|^2\) for \(T>0\). The conormal integral on this same side, divided by \(e^{kT}\), is bounded by \(C\|q\|_\infty R^{-1/2}\) when \(R\) is large. This is the full large-target inverse-square-root surface estimate from the enclosed oblique proof, independent of the signs.

If \(T\) is bounded but \(R\to\infty\), \(H\eta(x\pm iTd)\to0\) uniformly for \(T\) in each bounded interval. For any continuous multiplier on the sphere, approximate it uniformly by linear combinations of \(\omega\mapsto e^{ik\omega\cdot v}\), whose algebra separates points, contains constants and is conjugation invariant. The Fourier transform of the multiplied measure then also vanishes at infinity by translation and the uniform error bound. The multipliers \(e^{\pm kT\omega\cdot d}\) on a bounded closed parameter interval are a compact family in the uniform norm and a finite net gives uniform decay. The remaining growing incident plane has modulus \(e^{kT}\), while the normalized layer tends to zero. This proves properness. In particular no product lower bound for two mixed incident waves was assumed.

**Recovering a real contact.** Use the full oblique cap and source-cone proof enclosed below, with \(e=d\) and \(h=h_A(n)+g'\). We specify its use because that proof was originally stated for the uncorrected plane. Above this support level the real lines parallel to \(d\) miss \(\bar A\). A regular top graph of \(B\) above an open set of those lines has its upper ray in the unbounded common fluid. Its trace is a simultaneous zero of the physical and reflected totals of \(A\). The true conormal on the graph cannot vanish on a whole open piece, by zero Cauchy data, continuation in the own fluid of \(B\), and the unit plane plus a field tending to zero at real infinity. A noncritical real top point therefore yields a common nonvertical holomorphic curve germ on the two-dimensional slice \(z=b_0+\zeta n+\lambda d\). On its cone-free root cover the two defining germs are holomorphic because \(I,I^\sharp\) are entire. The curve component has open \(\zeta\)-image. The continuation along the positive real \(\zeta\)-segment in this image must reach a finite endpoint with a real-source contact: boundedness of both real \(\zeta\) and complex \(\lambda\) at simultaneous zeros follows exactly from the longitudinal properness just proved. At a cone-free limit the finite cover, closedness of the analytic component and openness of the nonconstant holomorphic projection would continue past the endpoint. The enclosing oblique proof includes these details, and gives \(x\cdot n>h\). At the limiting contact the circle is in the closed exterior and meets \(\Gamma\) at \(y_*\), with \((x-y_*)\cdot d=0\), \(|x-y_*|=T>g'\). The same actual roots in the two equations converge after subselection outside the contact circle; uniform local integrability at the real contacts permits passage to the two integral identities. These cover, compactness and integration steps use no special form of the incident holomorphic terms beyond the proved properness and the regular top graph. Only the original common unbounded exterior was used in identifying the fields.

Since \(Q_{y_*}=0\), writing \(Q_y=(z-y)^2\) gives \(|Q_y|\le D^2+2\sqrt2 DT\) at the contact. Thus every root satisfies \(|\Im r_y|\le\sqrt{D^2+2\sqrt2 DT}\). By the large-target kernel estimate its integrated reciprocal modulus is bounded uniformly for all sufficiently large \(T\), even in the limit at the cone. Select the outgoing equation at \(t<0\), and the conjugate of the reflected equation at \(t>0\). Either gives the bound on \(|I(x-iTd)|/e^{kT}\) displayed in (1), since division additionally by the unit phase \(p(x)\) yields its left side. For a smoothly convergent wall sequence the area, metric and finite graph-chart bounds in the large-target estimate are uniform: in the null-normalized limit of the complex targets at least one of two orthogonal linear functionals has a tangential derivative bounded below, and compact chart subcovers and that derivative lower bound persist under \(C^2\) convergence. The diameters and containing real ball are uniformly bounded as well.

**The escape costs.** Local \(L^2\) convergence of the entire incident fields gives all local smooth convergences by elliptic interior estimates. The outgoing Dirichlet problem on \(A_j\) with boundary value \(-I_j\) then gives uniform conormal norms on their moving walls: pull the exterior problem back to the fixed smooth geometry by a local diffeomorphism equal to the identity on a fixed exterior sphere, use continuous inversion of the invertible outgoing problem there, and bootstrap up to the wall. This bound is independent of the angular norms of \(\eta_j\).

The full inner compactness theorem in the packet proves that any escaping subsequence of exact strict outer walls with \(A_j\to A,\ I_j\to p\) locally contains every fixed centered closed ball eventually. Thus \(L_j^\perp\to\infty\). Choose a transverse supporting unit \(n_j\) of \(\bar B_j\) with \(h_{B_j}(n_j)=L_j^\perp\), and choose \(g'_j\) within \(1/j\) of its positive gap. Formula (1) gives (2) with \(T_j\ge L_j^\perp-O_A(1)\). All constants here are at the fixed prescribed \(k\).

On the gapped support the modulus of the integral in (2) is at most \(e^{-kT_j\Delta}\|\eta_j\|_{\rm TV}\), proving (3). For densities Hölder's inequality and area measure on the unit sphere give
\[
 \int_{S^2}e^{-p'_0kT_j(1-\omega\cdot d)}d\sigma
             ={2\pi(1-e^{-2p'_0 kT_j})\over p'_0kT_j}.
\]
This proves (4), including \(p_0=\infty\). Splitting the damping at \(1-\omega\cdot d=a/(kT_j)\) proves (5). For an accumulation measure of the variation, every fixed closed cap about \(d\) therefore has mass at least \(1-Me^{-a}\) by the closed-set upper bound in weak convergence. Let \(a\to\infty\) and then shrink the fixed caps. The original signed complex weak limit is zero: bounded total variation gives subsequential compactness and its weak-star limit has \(H\eta=0\) by local convergence. Injectivity follows from uniqueness of the Fourier transform of a finite measure, with the sphere embedded in \(\mathbb R^3\) and \(k>0\). Thus all subsequences have the same complex weak limit.

**Gap on a single calibration ball.** In both norm classes the total variations are uniformly bounded. If (6) failed, the metrizable smooth chart and thresholds \(1/j\) would give \(A_j\to A\) and exact strictly enclosing competitors with corrections tending to zero in \(L^2(V)\). Every weak-star accumulation measure of \(\eta_j\) has Herglotz transform zero on \(V\) by bounded convergence there, hence zero everywhere by analyticity and zero measure by Fourier injectivity. In consequence \(H\eta_j\to0\) locally, uniformly with all fixed derivatives on real compact sets (the exponential multipliers and their derivatives over such compacts form compact families of continuous functions on the angular sphere). The previous escape costs force the \(B_j\) into one ball. The bounded-housing part of the enclosed inner compactness theorem yields \(|T_A|\ge 2|B_{\pi/k}|=8\pi^4/(3k^3)\), a contradiction. In invoking that theorem the two real phases remain independent on the approximating shells for large \(j\), since the unit atom is accompanied only by a real-space decaying correction, and all scatterers and outgoing solutions are genuine. This proves (6).

The previous forward-beam result considers a smooth density alone on a shrinking cap replacing the incident atom, with a positive-order Sobolev growth condition. Here the coefficient-one atom is present at every finite stage and the angular correction can have unlimited angular oscillations. Equation (2) locates its required complex Fourier--Laplace value at an actual contact of the physical source. Neither (6) nor a construction outside its hypotheses decides whether some original fixed pair matches at \(\eta=0\).

