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



# Supporting proof oblique-signed-contacts.md

# Oblique common zeros and the signed real-source contact for original CB pairs

## Statement

Let \(D\) be any original CB obstacle in \(\mathbb R^3\), let \(p(z)=\exp(ikd\cdot z)\) be its one prescribed unit plane, and let \(q=\partial_\nu U_D\) be its actual material-outward conormal on the entire wall \(\Gamma\). Use the outgoing convention \(U_D=p-S^+_\Gamma q\), with kernel \(e^{ikr}/(4\pi r)\). Write \(z=x+iv\), \(R=(|x|^2+|v|^2)^{1/2}\), \(L=z\cdot z\), and \(Q_y=(z-y)\cdot(z-y)\), using the complex bilinear dot product. If \(Q_y\ne0\) on the source, a continuous square-root family \(r_y^2=Q_y\) on \(\Gamma\) is called a lift. For any lift define the two fields
\[
 U^+(z)=p(z)-\frac1{4\pi}\int_\Gamma q(y)\frac{e^{ikr_y}}{r_y}\,dS,\qquad
 U^-(z)=p(z)^{-1}-\frac1{4\pi}\int_\Gamma \overline{q(y)}\frac{e^{-ikr_y}}{r_y}\,dS.
\]
They agree near the real fluid with the physical and reflected analytic germs on the positive lift. At any simultaneous zero on any lift with sufficiently large \(R\), constants depending on the fixed obstacle, origin, \(k,d,q\) give
\[
 |L|^{1/2}+|d\cdot v|\ \le C\,R/\log(2+R).                                      \tag{1}
\]
In particular the simultaneous zero targets with \(v=t e\), \(|d\cdot e|\ge c>0\), \(e\) any real unit vector, lie in a bounded set. The bound is uniform in those \(e\) and in the transverse base. Characteristic contacts are excluded only when evaluating a lift before taking limits.

Suppose now \(A,B\) have equal complete original far fields. Let \(h_D(n)=\sup_{\bar D}n\cdot x\), assume \(h_B(n)>h_A(n)\) for a real unit \(n\), and let \(e\perp n\) be any unit vector with \(d\cdot e\ne0\). Write \(\pi_e\) for orthogonal projection to \(e^\perp\). Choose \(h_A(n)<h<h_B(n)\). For **every** regular value \(b_0\in\pi_e B\) of \(\pi_e|_{\partial B}\) with \(b_0\cdot n>h\) for which the top point in direction \(e\) has nonzero physical \(q_B\), there is a contact at
\[
 b_*=b_0+Tn,\quad T>0,\qquad z_*=b_*+(s+it)e,\quad s,t\in\mathbb R,\ t\ne0.
\]
Such starting bases fill a nonempty open subset of the cap. The real characteristic circle
\[
 C_*=\{y:y\cdot e=s,\ |\pi_e y-b_*|=|t|\}
\]
meets \(\Gamma_A\), and its tangent line belongs to \(T_y\Gamma_A\) at each intersection. There is one limiting square-root family \(r_*(y)\) continuous locally on \(\Gamma_A\setminus C_*\) with \(r_*^2=Q_y(z_*)\), for which **both** equalities hold:
\[
 4\pi e^{ikd\cdot z_*}=\int_{\Gamma_A}q_A(y)\frac{e^{ikr_*(y)}}{r_*(y)}\,dS,\qquad
 4\pi e^{-ikd\cdot z_*}=\int_{\Gamma_A}\bar q_A(y)\frac{e^{-ikr_*(y)}}{r_*(y)}\,dS .       \tag{2}
\]
The integrals use surface measure, converge absolutely, and ignore the measure-zero contact circle. The statement covers crossing pairs and bounded hidden common fluid. It does not assume fields agree there. Every strictly nested pair has the stated support gaps in the outward order. For pairs without a support gap in a particular direction the contact assertion makes no inference in that direction.

## Proof

### The far-target product estimate

For any fixed compact smooth wall there are constants with
\[
   \int_\Gamma |Q_y|^{-1/2}\,dS_y\le C R^{-1/2}                                   \tag{3}
\]
for all large \(R\). For a sequence tending to infinity take a limiting normalized \(z/R=u+iw\). If its bilinear square is nonzero, \(Q_y\) has magnitude comparable to \(R^2\) uniformly. Otherwise \(u,w\) are nonzero orthogonal real vectors of equal lengths. On every real two-dimensional tangent plane to the source, at least one of \(u,w\) defines a nonzero linear functional. In finitely many fixed surface rectangles covering the wall, choose a source coordinate in which either \(\Re(Q_y/R)\) or \(\Im(Q_y/R)\) has derivative of fixed sign bounded away from zero, uniformly sufficiently far along this subsequence. The derivatives converge to those of the linear functions \(-2u\cdot y,-2w\cdot y\). They are also bounded above. For the chosen real component \(a\), change variable in that coordinate and use \(|Q_y/R|^{-1/2}\le |a|^{-1/2}\) and bounded integrals of the latter over real intervals of bounded length at arbitrary positions. This proves (3) by subsequence contradiction, including near characteristic targets.

For all \(y\), \(|Q_y-L|\le C_0 R\) for \(R\ge1\), increasing \(C_0>0\) if needed. Suppose first \(|L|>2C_0R\). In the disc \(|w-L|\le C_0R\), a chosen analytic square root has size comparable to \(\sqrt{|L|}\) and derivative bounded by \(C/\sqrt{|L|}\). Connectedness of the full wall makes any lift equal to this choice everywhere or to its negative everywhere. Thus the oscillation of \(\Im r_y\) over \(\Gamma\) is at most \(C R/\sqrt{|L|}\). At a common zero multiply the two bounds of the integrals in the definition. The product of the moduli of the two prescribed incident terms is exactly one. It follows that
\[
                  1\le C |L|^{-1}\exp(CR/\sqrt{|L|}).                              \tag{4}
\]
Since \(|L|>2C_0R\), \(\log(|L|/C)\ge c_0\log(2+R)\) for all sufficiently large \(R\). Taking logs proves the bound for \(\sqrt{|L|}\) in (1). In the other case it is at most \(\sqrt{2C_0R}\), which obeys the same conclusion. Equation (3), applied to the incident term of larger modulus in the two equalities, then gives
\[
  e^{k|d\cdot v|}\le C R^{-1/2}\exp\!\left(k\sqrt{|L|+C_0 R}\right).
\]
This proves (1). If \(R\) tends to infinity along such zeros, \(L/R^2\to0\), so \(|x|/R\) and \(|v|/R\) both tend to \(1/\sqrt2\). This contradicts the remaining bound in (1) when \(|d\cdot v|\ge c|v|\). It also excludes large real targets. No frequency variation is used.

### A cap in the unbounded common exterior

Fix \(e,n,h\) as stated. On every line \(b+\mathbb R e\) with \(b\cdot n>h\), material \(A\) is absent. For \(b\in\pi_e B\) a regular value of the compact wall projection, its top boundary point is transverse to \(e\), and its upward ray goes to infinity outside both materials. The top sheet is a smooth local graph: regular fibres are finite, the projection is locally invertible at their points, and compactness excludes additional sheets near that fibre. The upper side is in the unbounded common exterior. This cap in \(\pi_e B\) has nonempty interior by \(h_B(n)>h\) and openness of \(B\). Sard's theorem and compactness of the set of critical values give a nonempty open set of regular values there. On an open top graph the conormal cannot vanish identically; zero Cauchy data would force the physical exterior total field to vanish, contradicting its incident wave and radiation condition. Hence the eligible starting set is open and nonempty.

Rellich and unique continuation give equality on the upper side of the top graph. The true \(U_A\) is analytic through it, and its trace on the graph vanishes. At an eligible base \(b_0\), \(\partial_e U_A=(e\cdot\nu_B)q_B\ne0\). The graph is real analytic there by the real implicit function theorem for a suitable real component of \(U_A\). On the complex plane \(z=b_0+\zeta n+\lambda e\) its real restriction to \(b=b_0+\zeta n\) thus supplies a common holomorphic curve germ for the actual outgoing and reflected fields. Its \(\zeta\)-projection is nonconstant.

### A contact on every indicated ray

Take the open component where every \(Q_y\) on \(\Gamma_A\) is nonzero, through the starting target, in this complex two-plane. The continuation of the positive roots is on a one- or two-sheeted cover. Local lifts follow by the square-root series uniformly on the compact source, and at one target two lifts differ only by a common sign on the connected wall. The two integrals are holomorphic on this cover. The irreducible component \(Z\) of their simultaneous zero set through the indicated germ is a closed analytic curve there, since one field has nonzero \(\lambda\)-derivative at the starting point. Projection to \(\zeta\) is open on \(Z\) by normalization and the open mapping theorem. No branch can be locally constant for this projection on an irreducible nonvertical curve. By (1) the interval issuing from zero along the positive real ray in that projection has a finite right endpoint \(T>0\), and all \(\lambda\)'s over its real points are bounded. Take a sequence \(\zeta_j\uparrow T\), with corresponding lifts in \(Z\), and extract a convergent subsequence of \(\lambda_j\). In the absence of a real-source zero at the limiting target an evenly covered neighborhood and closedness give a point of \(Z\) over \(T\); openness would extend the interval. Thus at least one \(Q_y(z_*)=0\).

The real and imaginary parts yield \(C_*\) as in the statement; \(t\ne0\) since \(b_*\cdot n>h_A(n)\). A transverse intersection between \(C_*\) and the source would give rank two for \(d_y(\Re Q_y,\Im Q_y)\) restricted to the wall and hence a real-source zero for every nearby complex target by the real implicit function theorem. The preceding targets are source-free. Thus every intersection is tangent.

It remains to retain the signs and phases at this limit. On each sufficiently small connected precompact rectangle in \(\Gamma_A\setminus C_*\), a fixed nonvanishing local root at \(z_*\) extends to nearby targets. Relative to that choice each preceding lift has a constant sign there. A countable cover of such rectangles and diagonal extraction give simultaneous locally uniform convergence to a continuous root on their union, with consistent values on intersections. At every source zero at \(z_*\), the ambient real differentials of \(\Re Q_y,\Im Q_y\) are independent: the two vectors \(x_*-y,v_*\) are perpendicular and have the same nonzero length. As in (3) one real source-coordinate derivative of one component is bounded away from zero on each of finitely many small rectangles near the contact set. Away from it use ordinary uniform bounds. Fix \(1<p_0<2\). Changing a coordinate and integrating \(|a|^{-p_0/2}\) yields a uniform \(L^{p_0}(\Gamma_A)\) bound for \(|Q_y|^{-1/2}\) at nearby targets. The exponential factors are uniformly bounded there. A circle has zero two-dimensional surface measure on a smooth wall. Uniform integrability and the pointwise limit off that circle now give convergence of **both** complex source integrals on the very same subsequence, proving (2). No regularity of \(q_A\) across a complexified source was assumed.


# Supporting proof transverse-source-cone-contacts-for-nested-walls.md

# Nonreal source-cone contacts forced by every strictly enclosing zero wall of a true plane

## Statement

For one original smooth sound-soft obstacle \(A\) at arbitrary fixed \(k>0,d\in S^2\), let \(\Gamma=\partial A\), \(q=\partial_{\nu_A}U_A\), \(p=e^{ikd\cdot x}\) and \(Q_y(z)=(z-y)\cdot(z-y)\) with bilinear dot. For any \(z=x+iv\) avoiding all \(Q_y=0,\ y\in\Gamma\), and any continuous choice \(r_y^2=Q_y(z)\) on the connected source wall, form the two continued layers
\[
 L_+(z)=e^{ikd\cdot z}-\int_\Gamma {e^{ik r_y}q(y)\over4\pi r_y}\,dS_y,\qquad
 L_-(z)=e^{-ikd\cdot z}-\int_\Gamma {e^{-ik r_y}\overline{q(y)}\over4\pi r_y}\,dS_y .  \tag{1}
\]
At the real positive branch these are the actual total and its conjugate continuation. At every simultaneous zero on any such sheet,
\[
    k(|v|-|d\cdot v|)\ \ge\ \tfrac12\log(1+|v|)-C_A .              \tag{2}
\]
For \(v\) parallel to \(d\) all these simultaneous zeros, including both signs of the roots, are contained in a single fixed compact set of \(z\). Constants may depend on this physical experiment; no analyticity of \(\Gamma\) is required.

Suppose an original \(B\) with \(\bar A\Subset B\) produces exactly the same full complex far field for the very same unit plane. Fix **any** transverse unit \(e\perp d\). Write \(h_A(e),h_B(e)\) for the solid support heights. For every \(h_A(e)<h<h_B(e)\), there must exist a *nonreal* \(z_*=b_*+(s_*+it_*)d\), \(b_*\perp d,\ b_*\cdot e>h\), with \(0<|t_*|\) bounded by the above compactness, such that
\[
 \{y\in\Gamma:\ y\cdot d=s_*,\quad |y-(y\cdot d)d-b_*|=|t_*|\}\ne\varnothing . \tag{3}
\]
In particular \(|t_*|\ge h-h_A(e)\). The two equalities \(L_+(z_*)=L_-(z_*)=0\) still hold as absolutely convergent integrals for limiting root signs on the complement in \(\Gamma\) of this characteristic circle. The *same* limiting signs are used in the two equalities. These contacts are limits of simultaneous zeros on the holomorphic source-root cover; so a circle intersecting \(\Gamma\) without the two integral conditions is insufficient. A strict nesting cannot admit a continuation free of such obstructions on the indicated exterior projection half-plane. This is a necessary test in the original geometry, and does not exclude all possible contacts or settle the unrestricted conjecture.

## Proof

The physical formulas follow from the outgoing representation of the zero-extended total and conjugating on the real positive branch. Off all source cones the two square root signs, when available continuously over \(\Gamma\), give a holomorphic two-sheeted covering over the open base where they exist. Indeed nearby \(Q_y(z')/Q_y(z)\) are uniformly close to one on the compact wall and have the unique roots close to one. If a continuous root exists there are exactly two by connectedness. Existence or failure is locally constant within the cone-free base. The integrals are holomorphic on this cover by uniform separation from zero.

**A uniform absolute majorant at large imaginary part.** For a fixed compact smooth embedded wall there is a constant \(C\) with
\[
       \sup_x\int_\Gamma |Q_y(x+iv)|^{-1/2}\,dS_y\le C |v|^{-1/2}
                                          \quad(|v|\ge T_0).          \tag{4}
\]
The singular kernel at a circle is integrable. Here are details uniform in \(x\) and the direction of \(v\). Write \(T=|v|\). Where \(|Q_y|\ge cT^2\) the integrated bound is \(C/T\). Where \(|Q_y|<cT^2\), take a sufficiently small fixed \(c>0\). The vectors \(u=(x-y)/T\) and \(w=v/T\) there have lengths comparable to one and satisfy \(|u\cdot w|\le c/2\), since \(\Re Q=|x-y|^2-T^2,\ \Im Q=2(x-y)\cdot v\). At least one of their projections onto the two-dimensional tangent plane of \(\Gamma\) has length bounded below by a fixed positive number. Use a finite cover by small fixed smooth parametrized patches, with bounded derivative and inverse tangent metric, and a smaller cover by rectangular chart boxes. Choose each patch sufficiently small that its coordinate tangents change by a fixed small amount. If the small-\(Q\) region meets a box, one coordinate derivative of either \(\Re Q/T\) or \(\Im Q/T\) has fixed sign and is bounded away from zero throughout that box, by the above projection at one meeting point, bounded chart distortion and \(|(x-y')/T-u|\le \operatorname{diam}\Gamma/T\) for large \(T\). The same derivative is uniformly bounded above. Along a fixed coordinate line the range of this chosen real component thus has bounded length (its center may vary). Integrating its inverse absolute square root on this interval is uniformly bounded, also when the interval contains zero. Since \(|Q/T|\) dominates that component, integrating along the other coordinate and summing the finitely many boxes proves (4). The same local argument at bounded parameters with \(v\ne0,\ Q_y=0\), taking small boxes about the circle intersections and a positive lower bound on \(|v|\), gives locally uniform integrability even for \(|Q_y|^{-p/2}\) for each fixed \(1<p<2\). Away from those boxes use continuity and compactness.

For any branch of the square root one has \(|\Im r_y|\le|v|\), by squaring the formula for the imaginary part of a square root and using \(|Q_y|\le|x-y|^2+|v|^2\). Thus when (1) both vanish, choose the sign whose plane modulus is \(e^{k|d\cdot v|}\). Its layer modulus is at most \(C\|q\|_\infty e^{k|v|}/\sqrt{|v|}\) for \(|v|\ge T_0\), proving (2) after enlarging \(C_A\). For \(v\parallel d\) the imaginary part is now bounded; as \(|x|\to\infty\) the kernel denominator grows uniformly and both exponential moduli stay bounded, whereas the larger plane modulus is at least one. This proves compactness on all real-transverse fibers. No continuation through the complete source wall is used.

**An obstruction in every exterior height strip.** Put \(D=\{b\in d^\perp:b\cdot e>h\}\), a connected real half-plane. The set of possible sheets in (1) includes the positive real sheet at all \(b+s d,\ b\in D\), since these lines miss \(\bar A\). Let \(Y\subset D\) consist of the real transverse coordinates \(b\) of all simultaneous zeros above \(z=b+\lambda d\) on the cone-free root cover, where \(\lambda\) is complex. This set has nonempty interior. Indeed there is a point in the material of \(B\) with transverse height greater than \(h\); its projection has an open neighborhood in the projection of \(B\), within \(D\). Choose there a regular value of the smooth projection \(\partial B\to d^\perp\) by Sard's theorem (the boundary of a bounded open body is encountered on the line). A neighboring open set of projected wall points gives actual real simultaneous zeros, since \(U_A\) vanishes on all of \(\partial B\) by equality of the single far fields and strict nesting. All these real points use the physical positive root.

Suppose for contradiction that no sequence of simultaneous zeros with \(b_j\in D\), \(b_j\to b_*\in D\), hits a source cone in the limit. By the compactness on longitudinal fibers, every such sequence has a convergent target subsequence, and the assumption makes its limit cone free. Root choices, of which there are only two locally, then converge after extraction as well. In particular \(Y\) is closed relative to \(D\). For each fixed \(b_0\in D\) the simultaneous zeros on its complex longitudinal fiber form a compact complex analytic set on the root cover of an open subset of the \(\lambda\)-plane. It must be finite: otherwise an accumulation would give an entire open component in the common set by one-variable analyticity, but a compact complex analytic curve cannot have the nonconstant holomorphic local coordinate \(\lambda\) (equivalently apply its maximum modulus principle). This includes the possibility of an empty fiber.

Near a nonempty finite fiber the projection has a local finite analytic description, also for real \(b\). Around each lift choose a small isolating \(\lambda\)-disk in a cone-free product neighborhood over complex transverse parameters. At least one of the two functions is not identically zero on the central disk and has an isolated zero there. Weierstrass preparation or a finite contour factorization gives a monic polynomial in \(\lambda\) representing its nearby zeros in that disk. Divide the other holomorphic function by that polynomial and take the resultant with the polynomial remainder. The vanishing of this one holomorphic function of the two complex transverse coordinates describes the projected common zeros on that neighborhood, including the case of identically zero resultant. Shrink if necessary so that all polynomial roots remain in the disk. An empty central fiber has a real neighborhood with empty projection by the compactness argument. Near a nonempty fiber no further common zeros can occur for real \(b\) outside the finitely many selected neighborhoods, again by compactness and local lifting. Thus \(Y\) is locally on the real plane a finite union of complex-holomorphic zero loci restricted to real arguments. If a point is in the closure of its interior, the product of the finitely many defining functions vanishes on a real open subset of a connected neighborhood; the real analytic identity theorem makes the entire neighborhood part of \(Y\). The interior of \(Y\) is therefore closed as well as open relative to \(D\). Since it is nonempty, it would fill this unbounded half-plane, contrary to the boundedness from (2) and (4).

There must consequently be a sequence of simultaneous zeros converging over some \(b_*\in D\) to a cone contact in that fiber. It cannot be a real target since the half-plane's longitudinal lines miss \(\Gamma\). The real and imaginary parts of \(Q_y=0\) give exactly (3), and taking the transverse \(e\)-projection gives the claimed lower bound on \(|t_*|\). Outside the contact circle, along the chosen subsequence the square roots converge locally uniformly in \(y\) after further extraction: fix a base point in each component of the relatively open surface complement of the circle (there are at most countably many), select converging signs there by diagonalization and continue along compact paths in that component using the nonvanishing of the limiting \(Q_y\). This also rules out incompatible signs around any closed path there, as the approximating roots were single-valued on the real wall. The exceptional circle has surface measure zero. The locally uniform \(L^p\) bound above, \(1<p<2\), and bounded exponentials at the finite target give uniform integrability. Passing to the limit in the two zero equations (1) by Vitali convergence establishes both absolutely convergent contact conditions.


# Supporting proof 2026-12-02-inner-compactness-enclosure-dichotomy-and-escaping-beam-volume.md

# Limits of exactly matching double walls when only the inner body is compact

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p(x)=\exp(ikd\cdot x)\). An original body is a bounded path-connected smooth solid with compact connected entire boundary and connected exterior, as in CB.md. Let \(A_j\Subset B_j\) be original bodies and let \(I_j\) be entire complex Helmholtz solutions. The sound-soft scattered fields of \(A_j\) and \(B_j\), for the same \(I_j\), have exactly equal complete complex far fields. Assume \(A_j\to A\) smoothly as original bodies, for example by smooth normal graphs over \(\partial A\) with their bounded material sides. Write \(U=U_A[p]\), \(G_A=\mathbb R^3\setminus\bar A\),
\[
  N_\infty=\text{unbounded component of }\{x\in G_A:U(x)\ne0\},
  \qquad T_A=G_A\setminus N_\infty,\qquad
  v_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
All distances and volumes below are Euclidean. The assumptions on the illumination are stated separately in each case.

1. Suppose all \(\bar B_j\) lie in a compact set \(K\) contained in an open ball \(Q\), and \(I_j\to p\) in \(L^2(Q)\). Then
   \[
     2v_k\ \le\ \liminf_j|B_j\setminus\bar A_j|
          \ \le\ \limsup_j|B_j\setminus\bar A_j|
          \ \le\ |T_A\cap K|.                                             \tag{1}
   \]
   Also
   \[
      \limsup_j\operatorname{dist}(\bar A_j,\partial B_j)
                    \le\operatorname{dist}(\bar A,N_\infty).               \tag{2}
   \]
   In particular a limit \(A\) with connected physical nonzero set rules out the entire bounded construction. A single point of \(\partial A\) in \(\overline{N_\infty}\) rules out uniformly positive clearance in that construction. The exterior bodies need no uniform geometric regularity for (1) or (2).

2. Under the same bounded-housing hypotheses, assume \(\operatorname{dist}(\bar A_j,\partial B_j)\ge\delta>0\). Take any Hausdorff-convergent subsequence of the compact outer walls and call its limit \(M\). Then \(M\Subset G_A\). If
   \[
               (U(x),\nabla U(x))\ne(0,0)\qquad(x\in M),                  \tag{3}
   \]
   \(M\) is the compact connected real-analytic boundary of an original body \(B\), the outer walls on this subsequence converge smoothly to \(M\), \(A\Subset B\), and \(A,B\) give **exactly equal complete complex far fields for the prescribed single unit plane**. A sufficient condition for (3) is a uniform positive lower bound on the absolute values of the actual complex normal derivatives on the approximating outer walls. In particular failure to yield a smooth outer wall on a given Hausdorff subsequence requires at least one point of \(M\) where the full complex first jet vanishes. This statement applies to arbitrary genera and nonconvex solids.

3. Now assume \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), with no common housing assumption on \(B_j\). On any subsequence on which \(\sup_{x\in B_j}|x|\to\infty\), every fixed centered closed ball is contained in \(B_j\) eventually. Thus, if \(|T_A|<2v_k\), every exactly matching sequence must exhaust space in this sense. The same conclusion holds if there is a uniform positive clearance and \(\operatorname{dist}(\bar A,N_\infty)=0\).

   There is a quantitative version for \(I_j=H\alpha_j=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha_j(\omega)\), where \(\alpha_j\) are finite complex measures. Assume \(\alpha_j(S^2)\to1\) and both absolute moments
   \[
      s_j^\perp=\int_{S^2}|\omega-(\omega\cdot d)d|\,d|\alpha_j|,\qquad
      s_j^\parallel=\int_{S^2}(1-\omega\cdot d)\,d|\alpha_j|
   \]
   tend to zero. On every such escaping subsequence, all sufficiently large \(B_j\) contain the cylinder
   \[
      |x-(x\cdot d)d|<\frac1{16k s_j^\perp},\qquad
      |x\cdot d|<\frac1{16k s_j^\parallel}.                              \tag{4}
   \]
   A zero denominator means the corresponding extent is infinite and therefore prevents escape through such indices. If \(\|\alpha_j\|_{\rm TV}\le M_0\) and the supports lie in forward caps of half-angle \(\delta_j\downarrow0\), the required transverse radius and axial half-length are respectively at least \(c/(M_0 k\delta_j)\) and \(c/(M_0 k\delta_j^2)\). The required outer volume is at least \(c'/(M_0^3 k^3\delta_j^4)\), with absolute positive constants. The mass hypothesis remains in force.

4. Under \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), even escape through **exact spherical** outer walls is impossible if their centers stay bounded. More generally take \(I_j=H\alpha_j\) with finite complex measures. Suppose \(R_j\to\infty\), the centers \(o_j\) stay bounded, and each point of the sphere \(S(o_j,R_j)\) is within distance \(\eta_j\) of \(\partial B_j\), where
   \[
                        R_j\eta_j(1+\|\alpha_j\|_{\rm TV})\to0.            \tag{5}
   \]
   Such a sequence is also impossible. The condition is one-sided in the distance from the comparison sphere. For exact spheres no bound on the growth of the entire incident fields at infinity is needed.

## Proof

**Convergence from the inner body.** Let \(u_j=I_j+w_j\) be the total field for \(A_j\). The functions \(I_j-p\) solve the Helmholtz equation. Interior estimates give smooth convergence on compact subsets of every open set on which the stated local \(L^2\) convergence holds. On any fixed housing ball compactly containing the inner solids this gives convergent Dirichlet data, with every derivative, after pullback to \(\partial A\). The usual exterior Dirichlet solution then gives \(w_j\to w_A[p]\) smoothly on compact subsets of \(G_A\) and convergence of the far fields in every smooth norm. One way to see this is to truncate outside the inner solids at a fixed sphere inside the calibration ball. Pull back by diffeomorphisms equal to the identity near the sphere and use its exact outgoing exterior Dirichlet-to-Neumann map. The pulled-back variational operators converge in norm \(H^1\to (H^1)^*\) on the subspace with zero inner trace. The limiting operator is invertible by exterior uniqueness and the Fredholm alternative, so the inverses converge as well. Subtracting smooth lifts of the inner data gives \(H^1\) convergence. Interior elliptic regularity gives convergence in all smooth norms on interior compact sets. The outgoing representation on a slightly larger, fixed sphere also gives this convergence on arbitrary compact exterior patches and
   \[
            |w_j(x)|+|\nabla w_j(x)|\le C/(1+|x|)
                       \quad\text{outside a fixed ball}.                   \tag{6}
   \]
   The second assertion concerns the scattered fields, whose entire exterior propagation is determined by their Cauchy data on the fixed sphere. To choose this sphere for an arbitrary calibration ball \(Q\), use its own center and a slightly smaller radius enclosing the compact housing. Relation (6) does not require \(\|\alpha_j\|_{\rm TV}\) to be uniformly bounded.

Rellich's lemma and connectedness of \(G_{B_j}\) give equality of the two total fields in \(G_{B_j}\). Strict nesting and continuity give \(u_j=0\) on the entire \(\partial B_j\), inside \(G_{A_j}\). The unit modulus of \(p\) and the outgoing decay give \(U\ne0\) outside a fixed ball, so \(N_\infty\) is well defined and \(T_A\) is bounded.

**Trapped volume and clearance.** A fixed point \(x\in N_\infty\cap K\) can be joined inside \(N_\infty\) to a point outside \(K\) by a compact path inside \(Q\). Indeed, start with a path to the unbounded region and stop it at its first hit on a sphere compactly contained in \(Q\) and enclosing \(K\). The minimum of \(|U|\) on the path is positive. The \(u_j\) converge uniformly there and hence the path meets no \(\partial B_j\) eventually. Its endpoint lies outside \(\bar B_j\), so \(x\) also lies outside \(\bar B_j\). Every fixed interior point of \(A\) lies inside \(A_j\) eventually. Integrating the resulting upper bound for the pointwise upper limit of \(\mathbf 1_{B_j\setminus\bar A_j}\) on \(K\), using that \(\partial A\) has measure zero, gives the upper bound in (1).

For any \(x\in N_\infty\), the preceding argument applies if \(x\in K\), and \(x\notin\bar B_j\) holds automatically if \(x\notin K\). For \(y\in\bar A\), choose \(y_j\in\bar A_j\) tending to \(y\). The segment from \(y_j\) to \(x\) must meet \(\partial B_j\). Taking the limiting upper bound and then the infimum over \(x,y\) proves (2).

No real phase multiple of \(U\) is real-valued on an open fluid ball. Such real-valuedness would extend through connected \(G_A\) by unique continuation of the missing quadrature, whereas evaluating \(p+O(|x|^{-1})\) along \(x=td\) arbitrarily far away gives every phase. Consequently for large \(j\) no real linear combination of the two quadratures of \(u_j\), with unit coefficient vector, vanishes identically in its own fluid. Otherwise extract a limiting real unit vector and pass to the limit on a fixed fluid ball in \(Q\). Unique continuation also gives independence on every nonempty open subset of that fluid. The real and imaginary parts on \(W_j=B_j\setminus\bar A_j\) are therefore independent, vanish on the whole boundary and are Dirichlet eigenfunctions at \(k^2\). Choose a nonzero real combination with integral zero over \(W_j\). Both its positive and its negative parts have nonzero \(L^2\) norm. Each belongs to \(H^1_0\) of its respective sign domain, by truncating at positive levels and using the zero trace on the smooth shell walls. Testing the eigenfunction equation on the signed parts gives Rayleigh quotient \(k^2\) for both. The Faber–Krahn inequality in dimension three gives volume at least \(v_k\) for each sign domain. This proves the lower bound in (1). If the nonzero set is connected then \(T_A\) is a zero set of a nonidentically vanishing real-analytic function, for instance \(|U|^2\), and has volume zero.

**Smooth recovery of a bounded outer wall.** The positive clearance, smooth inner convergence and uniform housing imply \(M\Subset G_A\cap Q\), with \(\operatorname{dist}(M,\bar A)\ge\delta\). The Hausdorff limit of nonempty connected compact sets is nonempty, compact and connected. For every \(x\in M\) choose \(x_j\in\partial B_j\) tending to \(x\). Smooth local convergence gives \(U(x)=0\). Equation (3) gives a real quadrature \(f\) with nonzero gradient at \(x\). In a small coordinate cylinder around \(x\), \(\{f=0\}\) is a single real-analytic graph over a disk. Choose its smaller concentric disks and its top and bottom so that \(f\) has fixed opposite signs on the two faces and its vertical derivative is bounded away from zero in the closed cylinder. The corresponding quadrature \(f_j\) of \(u_j\) then has exactly one smooth graph in this cylinder, converging to the graph of \(f\) in every smooth norm after restricting to a smaller disk.

Every point of \(\partial B_j\) in the open cylinder lies on this graph. The set of graph points belonging to \(\partial B_j\) is relatively closed and relatively open. Openness follows since two embedded surfaces of equal dimension, one locally contained in the other, agree locally by the inverse function theorem. The graph is connected and the chosen \(x_j\) intersect it for all sufficiently large \(j\). Thus the **whole graph** belongs to \(\partial B_j\). Hausdorff passage shows the same whole graph belongs to \(M\); every point of \(M\) in the smaller cylinder belongs to that graph by the limit equation. These neighborhoods prove that \(M\) is a compact connected embedded real-analytic surface without boundary. A finite cover and the local smooth graph convergence imply that, for large \(j\), the nearest-point projection makes \(\partial B_j\) a single global normal graph over \(M\), converging smoothly. In detail, Hausdorff convergence puts all of \(\partial B_j\) in a tubular neighborhood; any two points above the same base point of \(M\) would eventually lie in one of these smaller cylinders, in which the normal projection of the converging single graph is locally injective with a uniform inverse neighborhood. Surjectivity follows by compactness and openness of the projection on the connected \(M\).

Jordan–Brouwer separation gives a bounded inside \(B\) and connected unbounded outside. The sidedness of the convergent graphs identifies the inside as the limit of \(B_j\): exterior points far from the housing are outside all bodies, and a small ambient isotopy supported in the tubular neighborhood carries \(M\) onto \(\partial B_j\) and thus carries its bounded side onto \(B_j\). Smooth convergence of \(A_j\) and the clearance give \(A\Subset B\). The zero trace \(U|_M=0\) and the same incident and outgoing conditions identify \(U\) in \(G_B\) as the physical field of \(B\). Its complete far field agrees with that of \(A\). Finally \(\nabla u_j\) on \(\partial B_j\) is the complex scalar normal derivative times the real unit normal. A positive uniform lower bound there passes to \(|\nabla U|\) on \(M\), proving the sufficient condition and its contrapositive.

**Escape and the angular moments.** Fix any sufficiently large \(R\) with \(U\ne0\) on \(S_R=\partial B_R(0)\) and \(\bar A_j\subset B_R(0)\) for large \(j\). Local convergence gives no zeros of \(u_j\) on \(S_R\) for all sufficiently large \(j\). On a subsequence escaping in circumradius, \(B_j\) has a point outside \(S_R\) eventually. A material path from \(A_j\) to this point gives \(B_j\cap S_R\ne\varnothing\). Since \(S_R\) is connected and misses \(\partial B_j\), it lies entirely in \(B_j\). If a fluid point were inside \(S_R\), it could not reach infinity in the connected open \(G_{B_j}\). No boundary point can be inside the sphere either, since every boundary point has fluid points arbitrarily close. This proves \(\bar B_R(0)\subset B_j\). Apply this to every fixed sufficiently large \(R\). Under either extra hypothesis in part 3, (1) or (2) forbids every bounded subsequence, so the full sequence escapes.

For the angular version write \(x_\perp=x-(x\cdot d)d\). Factoring out \(p(x)\) and using \(|e^{it}-1|\le|t|\) yields
\[
  |I_j(x)-p(x)|\le|\alpha_j(S^2)-1|
           +k s_j^\perp |x_\perp|+k s_j^\parallel|x\cdot d| .             \tag{7}
\]
This implies local convergence and is \(<1/4\) on (4) for large \(j\). Take a fixed \(R\) so large that \(|w_j|<1/4\) outside \(B_R(0)\), by (6). The part of the cylinder (4) outside the closed ball is connected for large \(j\); every radial direction contains its segment of radii between \(R\) and \(2R\), and each other point can be joined to the sphere of radius \(3R/2\) along its ray. The whole connected set misses \(\partial B_j\) by (7), and it meets \(B_j\) since \(\bar B_{2R}(0)\subset B_j\) eventually. The portion inside the closed ball already lies in \(B_j\). This proves (4), including the infinite-extent interpretation. The cap estimates follow from \(s_j^\perp\le M_0\sin\delta_j\) for small \(\delta_j\), \(s_j^\parallel\le M_0(1-\cos\delta_j)\), and the cylinder volume formula.

**Large spherical walls.** Pass to a subsequence on which \(o_j\to o\) and \(e^{-2ikR_j}\to\tau\), \(|\tau|=1\). Use orthonormal complex spherical harmonics \(Y_{\ell m}\). The regular expansion of \(I_j\) about \(o_j\) has coefficients \(a_{j,\ell m}\) multiplying \(j_\ell(kr)Y_{\ell m}(\theta)\). For each fixed \(\ell,m\), convergence on a fixed ball about the moving centers yields
\[
    a_{j,\ell m}\longrightarrow
       a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}\overline{Y_{\ell m}(d)}.
\]
For example, project onto that spherical harmonic at one fixed radius with \(j_\ell\ne0\). The scattered expansions outside a common large sphere about those centers have coefficients \(b_{j,\ell m}\) multiplying \(h_\ell^{(1)}(kr)Y_{\ell m}\), and each converges to \(b_{\ell m}\), the corresponding coefficient of \(w_A[p]\) about \(o\). This follows by the same projection at a fixed radius, using smooth scattered convergence and the nonvanishing of \(h_\ell^{(1)}\) on positive real arguments.

For exact spheres \(u_j(o_j+R_j\theta)=0\). Under (5), a segment of length at most \(\eta_j\) joins each sphere point to a wall point in the far fluid of \(A_j\), where \(u_j\) is smooth. The full gradient is bounded there by \(k\|\alpha_j\|_{\rm TV}+C/R_j\). Hence the trace on the sphere is uniformly \(o(1/R_j)\). Project it at each fixed \(\ell,m\) and use the fixed-order asymptotic \(h_\ell^{(1)}(z)\sim(-i)^{\ell+1}e^{iz}/z\). In both cases
\[
  b_{\ell m}=-\tfrac12 a_{\ell m}\bigl[1+(-1)^{\ell+1}\tau\bigr],
\]
since \(j_\ell=(h_\ell^{(1)}+\overline{h_\ell^{(1)}})/2\) on the positive axis. In the specified \(e^{ikr}/(4\pi r)\) convention the centered far-field coefficient is \(4\pi(-i)^{\ell+1}b_{\ell m}/k\). All these coefficients together are those of the distribution
\[
       \frac{8\pi^2 i}{k}e^{ikd\cdot o}
                   \bigl(\delta_d-\tau\delta_{-d}\bigr).
\]
Here \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\). The true centered far field is \(e^{ik\theta\cdot o}F_A(\theta)\), a smooth function. It cannot equal a distribution with two distinct nonzero atoms. This contradiction proves part 4.

The bounded recovery criterion isolates the remaining existence step. It requires actual exact matches calibrating throughout a housing of the inner body and the prospective second wall. The compact double-wall construction with calibration on a slit exterior does not supply that hypothesis. The unbounded estimates allow outer walls departing sufficiently from spheres, and they do not control families in which the inner body also escapes.


# Supporting proof resume-forward-aperture-07.md

# One forward angular band and two complete sound-soft walls

For \(k>0\), \(d\in S^2\), put \(p(x)=e^{ikd\cdot x}\) and \(Hh(x)=\int_{S^2}h(\omega)e^{ik\omega\cdot x}\,d\sigma(\omega)\), with ordinary area measure. Fix \(0<\alpha<\beta<1\), including arbitrarily narrow bands with \(\alpha\) arbitrarily close to one.

**Result subject to the historical central section.** The corrected C095 local-input section and its two control-loop estimates imply the existence of a smooth zonal \(h\), supported in \(\{\alpha\le\omega\cdot d\le\beta\}\) and real analytic in the interior of the band, with the following property. Two strictly nested bounded materials \(A\Subset B\), each diffeomorphic to a ball and bounded by a single embedded real analytic sphere of revolution, have identical nonzero outgoing scattered fields in the exterior of \(B\) for the same incidence \(p+Hh\). The interior fluid shell has the two complete zero traces. Each obstacle has connected exterior. The angular measure of the incident field has exactly one atom of mass one at \(d\). The continuous density can alternatively be analytic on the *whole* open forward hemisphere and smooth on the sphere, with support in the closed forward hemisphere.

The deduction from the two historical interfaces, the restricted-support approximation, and the energy and spectrum calculations are given below. Global angular real analyticity has a different consequence. A density real analytic on all of the connected sphere and zero on an open hemisphere vanishes identically. That reading gives precisely the original single-plane problem. The original problem remains **OPEN / NOT_LEAN_FORMALIZED**.

## Provenance and exact interfaces

The full corrected source is the Git blob **aad2488611d5e0b451474284eecbd49bc3db2687** in the local bare repository *history.git*, SHA-256 **cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff**. It is the C095 *CORRECTED_PROOF_MINIMAL.md*. The companion statement *A continuous section of the central two-wall problem* is blob **e06af665f52f2aa49f4f700d5cabad77438100bb**, SHA-256 **f5e34dd2ac699929e7b6aafac5fc625fc54e1c487740805337fc5919f574fe75**. Either can be read with *git --git-dir=history.git cat-file -p* followed by the blob ID. The pre-erratum C093 proof has SHA-256 **77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f**. The historical C095 review-status blob **6b71860d670e5831c23ba6804b101cf9993d776f** records an editorial-equivalence and package-completeness review, publication status NOT_SENT_NOT_PUBLIC and formal status NOT_FORMALIZED. This audit checks which mathematical interfaces the corrected proof supplies and how the deduction uses them. It does not independently recertify each interval-arithmetic inequality in the historical infinite inverse.

1. **Spherical seed, Module I.C.** Scale to \(k=1,d=e_3\). Put \(H_\ell=j_\ell+i y_\ell\), \(\mu=x_3/r\), \(T=(-15+\sqrt{160\pi^2-375})/4\), \(a=-\pi+\sqrt{\pi^2+T}\), \(b=a+2\pi\), and \(\bar q=a/b\). The cylinder is \(\mathcal L=[.08,.09]\times(\mathbb R/2\pi\mathbb Z)\), \(\lambda=(u,\chi)\), \(\zeta=u+i/10\). The regular seed is
   \[
   q_0(\lambda)=e^{i\chi}\big[-iH_0(a)j_0(r)-i\zeta H_3(a)j_3(r)P_3(\mu)\big].
   \]
   The total seed replaces each regular term by \(e^{i\chi}\phi_0\) or \(e^{i\chi}\zeta\phi_3P_3\), where \(\phi_\ell(r)=j_\ell(r)y_\ell(a)-y_\ell(r)j_\ell(a)\). Both radial factors vanish at both \(a,b\). In degree three this is the elementary identity \(2T^2+15T+75-20\pi^2=0\). The outgoing seed has degree-zero coefficient \(i e^{i\chi}j_0(a)\ne0\). The historical finite core and infinite-tail bound determine a real two-by-two matrix \(C(u)\) for the *full* plane mismatch. Solving all shifted rows of index at least three leaves rows one and two. The degree-zero real constraint is supplied by the physical shell flux. The rigorous endpoint bounds are \(\det C(.08)>53365\) and \(\det C(.09)<-41181\).

2. **Physical propagation and the real inverse, Module I.N,R.** For the common holomorphic meridian map \(\Phi\) on \(D_H=\{e^{-H}<|v|<e^H\}\), the two actual walls are the revolutions of its circles of radii \(Q\) and one. The shape norm is \(\max_{0\le j\le12}\sup_{\overline D_H}|(v\partial_v)^j(\Phi-bv)|\), with \(Q\) in a small compact interval \(I\subset(0,1)\) about \(\bar q\). Fix \(H_0>H_\infty>\max_{Q\in I}\log(1/Q)+\sigma_*\), \(\sigma_*>0\). The two angular widths at every step are \(\sigma=H-\log(1/Q)\) and \(H\). For \(Y_{\ell0}=\sqrt{(2\ell+1)/(4\pi)}P_\ell\),
   \[
   \|f\|_{\mathcal A_\tau^s}^2=\sum_{\ell\ge0}e^{2\tau\ell}(1+\ell)^{2s}|(f,Y_{\ell0})|^2,\qquad s_0=1/4 .
   \]
   The word *propagation* denotes the whole-wall outgoing Dirichlet solution for the true inner obstacle evaluated on the true outer wall. After the explicit meridian multipliers and \(Q^{-\mathcal N}\), where \(\mathcal N Y_{\ell0}=\ell Y_{\ell0}\), its map is an isomorphism on \(\mathcal A_\sigma^{s_0}\). Its unnormalized output has width \(H\). In R5–R9 the two controls \(Q_1(\lambda),Q_2(\lambda)\) are actual entire degree-one and degree-two incidences with real coefficients in each update. The real inverse maps the entire nonconstant projected output into \(\mathcal A_\sigma^{s_0}\times\mathbb R^2\); the outer normal displacement lies in \(\mathcal A_H^{s_0}\). For the high-row inverse the weighted tail has off-diagonal row sum below \(0.1\) and column sum below \(1.2\) past one uniform index, hence operator norm at most \(\sqrt{0.12}<1/2\). Its bounded solution agrees with the all-row solution, including its previously determined finite head. The degree-zero residual left by R9 lies in the real line \(\zeta\mathbb R\); the coefficient of that real scalar in the actual shell flux is nonzero at the base and stays separated from zero, as in R12–R14.

3. **A convergent two-wall update, Module I.J,K.** The J1 erratum is necessary. If \(D(z)=\Lambda_{X_z}-\Lambda_b\) and \(f_z=f\circ R_z\), then the physical variational argument bounds each \(\partial_z^jD(z):H^{1/2}\to H^{-1/2}\) by \(C\epsilon\). The differentiated output is bounded by \(C_r\epsilon\sum_{j=0}^r\|\partial_z^j f_z\|_{H^{1/2}}\). Rotation moments yield \(D:\mathcal A_\tau^{s_0+r}\to\mathcal A_\tau^{s_0+r-1}\) at the same angular width, for \(r=0,4\) as used in the proof. The resulting *actual* normal multipliers have input-driven bounds in \(\mathcal A_\sigma^{s_0+3}\) and \(\mathcal A_H^{s_0+3}\). These bounds require incident traces of order \(s_0+4\) on the intervening weighted circles. Pole disks have a fixed spatial margin. J uses the corrected domain \(H-3\delta\) for the twelve-derivative increment of the conformal map. With \(e_n=\|F_n\|_{\mathcal A_{H_n}^{s_0}}\) the full true outer trace, the iteration gives
   \[
   e_{n+1}\le C\delta_n^{-40}e_n^2,\quad
   \|\Phi_{n+1}-\Phi_n\|_{12,H_{n+1}}\le C\delta_n^{-15}e_n,\quad
   |\Delta Q_n|+|\Delta c_n|\le Ce_n .
   \]
   Here \(\delta_n=\delta_0 2^{-n-1}\), \(H_{n+1}=H_n-8\delta_n\), with limiting width as fixed above. Small \(e_0\) gives doubly exponential decay, summable increments and positive limiting separation. Each step imposes zero on the entire inner wall by solving the outgoing problem, and \(e_n\to0\) imposes zero on the entire limiting outer wall. The maps remain real-symmetric and small in the above norm, giving embedded near-round spheres with both poles and each entire meridian. Module I.J10 alone concerns a finite span of incidences. K computes for the converged section at \(q_\lambda=(1-t)q_0(\lambda)+tp\)
   \[
   c(q_\lambda,\lambda)=tC(u)(\cos\chi,\sin\chi)^T+O(t^2)
   \]
   uniformly on the cylinder. The first step gives the leading coefficient by the high-row inverse, the remaining steps contribute \(O(t^2)\). Both controls and the residual are evaluated on actual fields.

4. **The full input ball, Module II §§1–5.** The input norm necessary here is
   \[
   \psi_\ell(x)=(2\ell+1)!!\,j_\ell(r)P_\ell(x_3/r),\qquad
   X_L=\bigl\{\textstyle\sum a_\ell\psi_\ell:\ \sum_{\ell\ge0}|a_\ell|L^\ell<\infty\bigr\}.
   \]
   Its elements are complex valued. The physical solver regards the space as real. Choose \(L\) *after* fixing the geometry widths, with all complex rotated embeddings in a spatial compact \(|x|\le M\) satisfying \(3M<L\), with room for Cauchy estimates. The homogeneous harmonic-polynomial bound \((3M)^\ell\) and the Bessel radial series control these compositions and all required finite derivatives by \(\|g\|_{X_L}\). Thus the \(s_0+4\) incident traces of item 3 are controlled at the required widths, and the initial residual satisfies \(e_0\le C\|g-q_0(\lambda)\|_{X_L}\). Module II supplies one continuous selection
   \[
   (g,\lambda)\mapsto(A,B,c,w),\qquad
   \|g-q_0(\lambda)\|_{X_L}<\rho_0 ,
   \]
   uniform on \(\mathcal L\). Here \(c\in\mathbb R^2\), \(w\) is the *actual outgoing solution on the entire exterior of* \(A\), and \(g+c_1Q_1+c_2Q_2+w=0\) on \(\partial A\cup\partial B\). It also gives continuous Cauchy data for \(w\) on a fixed enclosing sphere and retains K's control expansion for this very selection. The subscript restriction in the former finite-span version of J does not supply this statement on its own. The extension uses only the incident traces, their outgoing Dirichlet responses, the local Helmholtz equation in the real shell, and the two controls. The statements on these four inputs and the common width occur in the full blob under “General local analytic input section”, §§2–5.

5. **The historical remote components.** Modules III through V concern actual additional common tori and a coupled return to an unmodified plane. Those obstacles comprise a central component and common remote components. The present argument uses none of III–V. It keeps both central materials single-component by prescribing the specified regular forward incident density. The root obtained below sets the two auxiliary control coefficients to zero. It does not set this forward density to zero.

## Approximation in the norm used by the section

With \(k=1\), let \(\rho=(x_1^2+x_2^2)^{1/2}\). The average of plane waves on the real latitude \(\omega_3=s\) is
\[
 V_s(x)=e^{isx_3}J_0(\sqrt{1-s^2}\,\rho)
       =\sum_{\ell\ge0}\frac{(2\ell+1)i^\ell P_\ell(s)}{(2\ell+1)!!}\psi_\ell(x).
\]
The last equality follows by longitude averaging of the plane-wave expansion and the addition theorem for spherical harmonics. The Bessel series removes the apparent square root. On each compact subset of the complex \(s\)-plane, the three-term Legendre recurrence bounds \(|P_\ell(s)|\le C^{\ell+1}\). The double factorial then gives uniform \(X_L\) convergence. In particular \(s\mapsto V_s\) is an entire Banach-valued map for *every already chosen finite* \(L\). [NIST DLMF, equation 10.60.7](https://dlmf.nist.gov/10.60.E7)

Define \(m(s)=\exp[-1/((s-\alpha)(\beta-s))]\) on \((\alpha,\beta)\) and zero off this interval. The fields
\[
 V[P]=\int_\alpha^\beta m(s)P(s)V_s\,ds,
 \qquad P\in\mathbb C[s],
\]
are dense in \(X_L\). To verify this, a continuous complex linear functional \(\Lambda\) annihilating them satisfies \(\int_\alpha^\beta m(s)P(s)\Lambda(V_s)\,ds=0\) for every polynomial. Polynomial approximation to \(\overline{\Lambda(V_s)}\) on the real interval gives \(\Lambda(V_s)=0\) there. Entire continuation gives the same equality for \(-1\le s\le1\). Termwise integration against \(P_n(s)\), by Legendre orthogonality, gives \(\Lambda(\psi_n)=0\) for every \(n\). The finite sequences are dense in \(X_L\). Hahn–Banach proves density, including for the underlying real norm since the subspace is complex linear. In area-measure normalization \(V[P]=H[m(\omega_3)P(\omega_3)/(2\pi)]\). For the whole-open-hemisphere assertion take \(m(s)=e^{-1/s}\) on \(s>0\) and zero on \(s\le0\), integrate on \([0,1]\) and use the identical proof. Composing this weight with \(\omega\mapsto\omega_3\) is analytic near the north pole as well.

## A simultaneous exact zero

Choose a sufficiently small \(0<t<1\) at which item 4 applies on the entire seed cylinder. At its endpoints in \(u\) the control loops have respective winding \(+1\) and \(-1\), by the determinant signs and the uniform expansion. Their distance from zero is positive for this *fixed* \(t\). Compactness of the parameter circles and continuity of the selected section give \(\epsilon_t>0\) such that every continuous perturbation \(v(\lambda)\) of sup \(X_L\)-norm less than \(\epsilon_t\) stays in the section on the whole cylinder, and the paths \(c(q_\lambda+\theta v(\lambda),\lambda)\), \(0\le\theta\le1\), avoid zero at both boundary circles. For example, failure of such a radius would yield perturbations tending to zero and a convergent subsequence of boundary parameters violating the positive margin.

Approximate just the two fixed fields \(j_0(r)\) and \(j_3(r)P_3(\mu)\) by two fields \(V[P_0]\) and \(V[P_3]\). The continuous seed coefficients are uniformly bounded, so their same linear combinations \(\widetilde q_0(\lambda)\) approximate \(q_0(\lambda)\) uniformly on the entire cylinder to arbitrary \(X_L\) accuracy. Write \(\widetilde q_0(\lambda)=H[mP_\lambda/(2\pi)]\). Choose the error \(\eta\) so that \((1-t)\eta<\epsilon_t\) and define \(g_\lambda=(1-t)\widetilde q_0(\lambda)+tp\). If \(c(g_\lambda,\lambda)\) never vanished, its normalization would homotope the \(+1\) loop to the \(-1\) loop. Hence some interior \(\lambda_*\) has \(c_1=c_2=0\). The whole-wall assertion of item 4 now applies to \(g_{\lambda_*}+w\). The fixed-sphere degree-zero outgoing coefficient remains nonzero by continuity from the compact seed cylinder, on choosing \(t\) and then \(\eta\) sufficiently small. Uniqueness of each exterior Dirichlet solution identifies \(w\) on the exterior of \(B\) with the scattered wave for \(B\).

Divide both solutions by the one fixed nonzero number \(t\). The complete traces remain zero, and \(w/t\) remains the same nonzero outgoing solution outside \(B\). The incidence is exactly
\[
 p+Hh,\qquad h(\omega)=\frac{1-t}{2\pi t}m(\omega_3)P_{\lambda_*}(\omega_3).
\]
The densities are smooth, with the stated support and analyticity. The division requires no uniform limit as \(t\to0\). Rotation taking \(e_3\) to \(d\) and spatial dilation by \(1/k\) give the assertion at the prescribed \(k,d\).

Two quantitative checks distinguish this solution from a single-plane collision. First, for the pure plane the degree-one far fields of the two seed balls differ, since \(|j_1(b)y_1(a)-j_1(a)y_1(b)|=(b-a)/(a^2b^2)>0\). Physical forward continuity near these smooth balls preserves a positive pure-plane discrepancy throughout sufficiently small neighborhoods. The actual pair can be kept there by the choices of \(t,\eta\). Second, let \(c_0=\min_{\lambda\in\mathcal L}\operatorname{dist}_{X_L}(q_0(\lambda),\mathbb Cp)>0\). This follows from compactness, the closedness of the complex line, and the nonzero degree-zero seed with no degree-one term, whereas the degree-one coefficient of \(p\) is nonzero. Since \(V_1=p\) and \(\sup_{[0,1]}\|\partial_s V_s\|_{X_L}=M_L<\infty\), every zonal cap density satisfies
\[
 \|Hh-(\textstyle\int h\,d\sigma)p\|_{X_L}\le M_L(1-\alpha)\|h\|_{L^1(S^2)} .
\]
Using \(\eta<c_0/2\) in this construction gives \(\|h\|_1\ge(1-t)c_0/[2tM_L(1-\alpha)]\). This bound refers to the approximants of the displayed nonplane seed and explains the cost of squeezing the aperture toward its single direction.

## Entire illumination, local current and physical evanescence

The *incident field by itself* has no open real surface of zeros for any \(h\in L^1(S^2)\) added to a unit atom. For completeness, put \(x=b+\lambda d\), real \(b\in d^\perp\), complex \(\lambda=s+iy\), and \(f=p+Hh\), \(f^\sharp(x)=\overline{f(\bar x)}\). As \(y\to-\infty\), \(e^{ky}f(b+(s+iy)d)\to e^{iks}\) uniformly in \(b,s\), by dominated convergence away from the area-zero pole \(d\). The reflected field is nonzero uniformly for large positive \(y\). On a bounded \(y\)-strip the regular term tends to zero at real spatial infinity, uniformly in \(y\), by approximation in \(L^1\) by spherical harmonics and compactness of the set of densities \(h(\omega)e^{-ky\omega\cdot d}\). Therefore the common roots of the two slices, for real \(b\), lie in a compact subset of \(d^\perp\times\mathbb C\). Their projection is locally the zero set of a real analytic resultant. Indeed choose a large circle containing all common roots and missing both individual slice zero sets at the basepoint; the argument principle, its power sums, and Newton's identities give two holomorphic monic polynomials for the enclosed roots in a neighborhood. The projected common set is compact, so a local real analytic description prevents it from containing an open subset of the connected plane. A real surface patch would either project submersively somewhere or have \(d\) tangent throughout. The second case gives a zero segment parallel to \(d\), then a whole complex zero line, contradicting the half-line estimate. A full proof also treats the constant-polynomial cases in [the archived entire-field result](./plane-regular-divisor.md). Thus the scattered field matters in the two-wall construction.

Purely forward incident directions permit negative *pointwise* longitudinal current. Take a nonnegative smooth weight \(a(s)\) supported on \([\alpha,\beta]\), of integral one, analytic in the band, and set \(\bar s=\int s a(s)\,ds\). For \(1<c<1/\bar s\), the unit atom plus the regular forward density giving \(I=p-c\int a(s)V_s\,ds\) has at the origin
\[
 J_d(I)=\Im(\overline I\,\partial_d I)=k(1-c)(1-c\bar s)<0
\]
after the usual rescaling of \(V_s\) to \(k,d\). For an upward propagating angular spectrum with square integrable transverse Fourier amplitude \(A(\xi)\), supported strictly inside \(|\xi|<k\), Plancherel instead gives a nonnegative *whole-plane* current proportional to \(\int\sqrt{k^2-|\xi|^2}\,|A(\xi)|^2\,d\xi\). The spatially uniform incident plane atom has infinite transverse integrated flux. On a bounded smooth shell with homogeneous Dirichlet eigenfield \(U\), \(\int J_d(U)=0\) follows by integrating \(\operatorname{div}[(d\cdot x)\Im(\overline U\nabla U)]\); this shell integral gives no pointwise sign.

Every nonempty obstacle under the original pure plane has an evanescent scattered spectrum above *any* plane that separates it from the observation half-space. In the convention \(w=e^{ikr}F(\widehat x)/(4\pi r)+O(r^{-2})\), write \(z=x\cdot n\), \(\xi\in n^\perp\), \(\gamma=\sqrt{k^2-|\xi|^2}\) with the outgoing root. For \(z>\sup_{y\in\overline D} n\cdot y\), the tangential Fourier transform of the outgoing layer potential is
\[
 \widehat w(\xi,z)=\frac{i\,e^{i\gamma z}}{2\gamma}
 F((\xi+\gamma n)/k).
\]
Indeed the transformed fundamental solution is \(i e^{i\gamma|z-z'|}/(2\gamma)\) by its derivative jump. The physical surface source is compactly supported and its Fourier transform gives the indicated holomorphic extension of \(F\) to the connected quadric \(\zeta\cdot\zeta=1\). For \(|\xi|>k\), \(\gamma=i\sqrt{|\xi|^2-k^2}\); the parametrization uses real values of two independent local holomorphic coordinates \(\xi\). Vanishing of the amplitude on any open evanescent sector would therefore force \(F\) to vanish identically, by the holomorphic identity theorem. Rellich and the nonzero trace of the pure plane on the sound-soft wall exclude this. Consequently the evanescent amplitude is nonzero on an open dense subset of \(\{|\xi|>k\}\), for every plane orientation. The same conclusion applies to the two-wall fields above because their far field is nonzero. Even above the entire scatterer the outgoing angular spectrum generally includes these decaying modes; the free real-direction forward incidence does not describe the full shell field. The detailed transform convention is also given in [the equivalent-source calculation](./exact-convex-source-faces-nonanalytic-wall.md).
