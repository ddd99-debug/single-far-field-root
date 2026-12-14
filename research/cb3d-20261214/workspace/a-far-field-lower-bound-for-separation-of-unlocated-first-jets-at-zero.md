# A far-field lower bound for separation of unlocated first jets at zero

## Statement

Fix any \(k>0\), any unit vector \(d\), and the coefficient-one incident plane \(p(x)=e^{ikd\cdot x}\). Let \(D\) be any nonempty bounded path connected open sound-soft material in three dimensions with connected complete compact smooth one-sided embedded boundary and connected own exterior \(G_D=\mathbb R^3\setminus\overline D\). No restriction on genus is imposed. Let \(U_D=p+s_D\) denote the total Dirichlet field on that whole exterior, solving the Helmholtz equation there, with \(s_D\) outgoing and leading term \(e^{ikr}F_D(\theta)/(4\pi r)\). Write
\[
 W_D=U_D/p,\qquad J_D=(W_D,\nabla W_D)\in\mathbb C^4,\qquad
 P_D=\frac{k^2}{16\pi^2}\int_{S^2}|\theta-d|^2|F_D(\theta)|^2\,d\theta .
\]
With no spatial coordinates carried into the target space, form these finite positive Borel measures for \(0<\epsilon<1/2\)
\[
 \mu_{D,\epsilon}=(J_D)_*
  \left(\epsilon^{-1}{\bf1}_{0<|W_D|<\epsilon}|\nabla W_D|^3\,dx\big|_{G_D}\right).
\]
Use the total mass of the variation measure as the TV norm.

For two such actual obstacles \(A,B\) there is the following dichotomy.

* Translates have identical measures for every \(\epsilon\).
* Otherwise
\[
     \liminf_{\epsilon\downarrow0}\|\mu_{A,\epsilon}-\mu_{B,\epsilon}\|_{\rm TV}
                                      \ \ge\ P_A+P_B>0 .               \tag{1}
\]

In particular a distinct original match, including any exposed crossing with hidden common fluid, would force a gap at least \(2P_A\). It suffices there to keep just the contributions from the bounded components of the two own sets \(\{U_D\ne0\}\). This assertion does not give the jet measures from a single far field. The lower bound uses only far fields. General CB uniqueness is open.

## Proof

### Force and translations

Use the normal \(\nu\) out of the solid and \(q=\partial_\nu U_D\). Denote by \(s\) the scattered field for the body at hand. The outgoing vector \(V=(\nabla-ikd)U_D=(\nabla-ikd)s\) has trace \(q\nu\). At the wall the Helmholtz equation gives \(\partial_{\nu\nu}U_D=-Hq\), with real \(H=\operatorname{div}_\Gamma\nu\). Hence
\[
 \Im(\overline V\cdot\partial_\nu V)=-k(d\cdot\nu)|q|^2 .
\]
Each component has conserved imaginary Green flux, and \(V\) has far pattern \(ik(\theta-d)F_D\). Thus
\[
                    -\int_{\partial D}(d\cdot\nu)|q|^2\,dS=P_D .       \tag{2}
\]
If \(P_D=0\), the continuous pattern vanishes, so by Rellich and continuation \(U_D=p\) in the whole exterior, impossible on its wall. The smooth compact boundary and exterior regularity give smooth traces of every order. The standard differentiated far expansions used here also follow by expanding the free outgoing kernel on a fixed enclosing sphere with the Cauchy data of \(s\).

Under translation by \(h\), \(U_{D+h}(x+h)=e^{ikd\cdot h}U_D(x)\) by uniqueness, giving translate invariance of the measures. The corresponding FF4 multiplier is \(e^{ik(d-\theta)\cdot h}\). It cannot fix a nonzero continuous pattern unless \(h=0\), by taking an open patch of nonvanishing.

### A rigidity property of the interior of the fluid

Below a cell is a connected component of \(\{x\in G_D: W_D(x)\ne0\}\). There is just one unbounded cell since \(W_D\to1\) uniformly at infinity. All remaining cells are confined to a fixed ball and are finite in number. Indeed extension by zero of the total from any one bounded cell belongs to \(H^1_0\) of that cell in the sense of approximation from within. For example, multiply there by a smooth cutoff of \(|U_D|/\delta\) vanishing below 1 and equal to one above 2. It has compact support in the cell, and the added gradient term in the product is bounded by \(C|\nabla U_D|{\bf1}_{0<|U_D|<2\delta}\). This proves the assertion by dominated convergence. Each such function therefore has Dirichlet quotient \(k^2\) by the weak equation. Their disjoint supports and the min-max principle in a larger ball give finiteness. No smoothness of interior zero sets is needed.

Two cells of either experiment, including two from the same one, will be called equivalent if one is an exact translate of the other with the same \(W\) in the translated coordinates. The translation is then unique. A bounded open cell admits no nonzero translation period. In an unbounded cell a period would give equal fields at the free end after translation with the physical incident phase restored, which is impossible by the pattern argument above.

We prove that any positive three-dimensional Hausdorff overlap of the two first-jet images of cells forces equivalence. First, on every own exterior the following two regularity properties hold except for a set of volume zero
\[
   \nabla\Re W\times\nabla\Im W\ne0,\qquad
                     \det_{\mathbb C} \nabla^2 W\ne0 .                \tag{3}
\]
It suffices to establish nonidentity by real analyticity on the connected exterior. Write \(f=F/(4\pi)\), \(a=1-d\cdot\theta\), \(\tau=ra\). On compact charts away from \(d\)
\[
 W=1+e^{ik\tau}\big(a f/\tau+O(\tau^{-2})\big).
\]
The factored expansion is smooth in \(1/\tau,\theta\) near \(1/\tau=0\) by the compact layer formula. For angular \(X\) at fixed \(\tau\),
\[
 \Im(\overline{\partial_\tau W}\,XW)
                 =-\frac{k}{2\tau^2}X(|a f|^2)+O(\tau^{-3}).
\]
This detects rank two since \(|a f|^2\) tends to zero at \(d\) and is positive somewhere.

For the second property fix \(\theta\ne d\) with \(f\ne0\) and put \(b=\theta-d\). After division by \(e^{ik\tau}/r\), the Hessian is
\[
 -k^2 f\, b b^t+O(r^{-1}).
\]
On \(b^\perp\times b^\perp\) its restriction after that division is
\(ik f(I-\theta\theta^t)|_{b^\perp}/r+O(r^{-2})\) as a form. Indeed the Hessian of \(\tau\) gives this term, the first derivatives of the amplitude paired with \(b\) drop out, and its second derivatives are \(O(r^{-3})\) before division. The restricted real projection form is positive definite since \(\theta\cdot b\ne0\). Expansion in an orthonormal frame beginning with \(b/|b|\) gives a nonzero leading determinant of order \(r^{-2}\) after division. This proves (3).

On the regular set, \(J\) is an analytic immersion of real rank three. The image of the exceptional set has zero \(\mathcal H^3\) measure by local Lipschitz continuity. Use countably many small regular embedded graph patches. Positive overlap gives an open patch with an analytic reparametrization \(y=\Phi(x)\) that is a local diffeomorphism and satisfies
\[
                              J_1(x)=J_2(\Phi(x)).
\]
Indeed pull the local analytic defining equations of one graph back to a connected small patch of the other. A common zero set of positive three-measure forces them all to vanish there by analytic uniqueness. One can restrict to countably many open subpatches in these graph neighborhoods, with locally Lipschitz inverses.

Write \(g=\nabla W_2(y)\), \(H_j=\nabla^2 W_j\) at the two points. Then
\[
 g^t(D\Phi-I)=0,\qquad H_1-H_2=H_2(D\Phi-I).
\]
The first identity makes \(D\Phi-I=t\alpha^t\) for real vectors \(t,\alpha\), by (3). The second has symmetric left side of trace zero, since both \(W\)'s obey \(\Delta W+2ikd\cdot\nabla W=0\) with the same first jet. If \(\alpha\ne0\), symmetry forces \(H_2t\) to be a complex multiple of \(\alpha\), and zero trace kills that multiple since \(\alpha\) is real. Invertibility gives \(D\Phi=I\) in every case. On a connected smaller patch the correspondence is translation.

After identifying the coordinates by this translation, equality holds on the connected part of the cell intersection containing that patch by analytic continuation. This part is relatively closed in each cell. At a relative boundary point in one cell the other cell would have to end at a zero, including at a true wall, contrary to the common nonzero limit. Here a point interior to both cells cannot be an endpoint since a small ball connects the intersection locally. This proves equivalence.

For every \(\epsilon\) the contributions of inequivalent cells are consequently mutually singular. In fact the images are countable unions of compact sets by exhaustion, and each pushforward is absolutely continuous with respect to \(\mathcal H^3\) on the image by (3) and the regular graph charts. The masses are finite since \(|W|<1/2\) confines the integrals to a bounded set, with bounded gradient. Equivalent cells give exactly equal contributions.

### A local wall fact

Assume henceforth that \(A,B\) are not translates. After any translation identifying \(W\) on a pair of cells, there cannot be a common open true wall face with the fluid on the same side and these cells on that side. We recall the local proof because agreement need only hold in a possibly bounded joint chamber.

In translated coordinates the two total fields agree after a constant phase adjustment. Let \(E\) be the component of the common fluid containing the cells in the identified position. The agreement extends throughout \(E\). The common same-sided patches adjacent to \(E\) form a relatively open set in both walls. At any limit point the two normals still agree. In a small cylinder the walls are graphs \(z=f(s),z=g(s)\) tangent at the origin with common upper side. The open set above their maximum up to the top is connected and meets \(E\), hence belongs to \(E\). If the graphs differ arbitrarily near zero, for instance on an open set \(g>f\) accumulating there, the field on the \(f\) side also vanishes on that higher graph there. Use a nontrivial real quadrature \(u\) of this field and a smooth extension across its own graph. Then the smooth function
\[
                 \int_0^1 u_z(s,f(s)+t(g(s)-f(s)))\,dt
\]
is zero on that accumulating open set and flat at the origin. By the finite-order lemma in the appendix, \(u\) has a first nonzero homogeneous Taylor term \(P_m\) there. This is harmonic by its equation and zero on the tangent plane. The displayed expression has term of degree \(m-1\) equal to \(\partial_zP_m(s,0)\), since the graphs start at order two. Thus \(P_m\) has zero Cauchy data on a plane and vanishes identically, a contradiction. The other inequality is excluded in the same way. The graphs therefore agree in a neighborhood with the indicated common fluid side. The open set of patches is also closed in both walls. Connected complete walls would then agree after translation, giving equality of the bounded solids in those coordinates, a contradiction. This local form of exposed contact propagation uses the finite-order argument of R17, reproduced below.

### Matching cells and following the two sides of a zero face

Within each equivalence class pair as many cells of \(A\) bijectively with cells of \(B\) as possible, with their exact translations. Call the rest unpaired. There are finitely many cells. By singularity across classes and equality within classes, the TV on the left of (1) before the limit is exactly
\[
         \sum_{C\ {\rm unpaired}} \epsilon^{-1}
          \int_{C\cap\{0<|W|<\epsilon\}}|\nabla W|^3\,dx .             \tag{4}
\]
Here and below each cell belongs to its own labeled experiment, even if the spatial positions overlap. The following argument identifies disjoint portions of (4) that must carry pressure.

Consider points on true walls with \(q\ne0\), and interior points where the zero set is locally a smooth sheet with \(\nabla W\ne0\) on it. At each such point record a side, meaning a choice of normal \(n\) into a local fluid half, and the cell occupying that half. At a true wall there is only the fluid side \(n=\nu\). At an interior sheet include both sides separately, even if they belong to the same cell. At a nonzero-pressure wall point the full fluid half is indeed nonvanishing locally by division by a smooth defining function. Likewise at an interior sheet a suitable real projection of \(W\) has nonvanishing normal derivative, so the two open halves are locally nonvanishing.

There are two reversible operations on these records.

1. In a paired cell, translate the point and the indicated side into the partner. Keep \(n\) and switch the experiment. The translated record exists and is unique. In fact the full cell is a translate, so the translated point is on its boundary, in the own exterior or on its wall. The translated sheet is in the closure of that local half and \(W\) vanishes on it by continuity. The nonzero gradient is preserved by taking the limit within the half. At an interior target a real projection with nonzero gradient makes this the full local zero sheet by the implicit function theorem. At a true wall target the entire local fluid half is nonvanishing and belongs to the target cell. It coincides with the translated half locally, since in the source the indicated half fills its side and its bounding sheet contains no cell points. Equivalently the two smooth zero sheets coincide by the implicit function theorem applied to the same real projection using a smooth extension at the target. All these statements apply on smaller open face patches.
2. At an interior sheet, switch the side at the same point. Reverse \(n\) and keep the experiment.

Both operations preserve the full gradient vector at the point and are involutions on their respective domains. Each operation uses local translations of surfaces, including translation by zero. Locations of points elsewhere on these surfaces are immaterial.

Start at a regular wall point and follow the operations alternately, beginning with the pairing if available. Stop when the next operation is unavailable. In particular an unpaired starting side is already an endpoint. The procedure terminates. To verify this, consider the records just before each proposed pairing, including the starting one. On each return to a given labeled cell the normal is the same, because each pairing followed by a side change switches the experiment and reverses the normal. The sheet germs are translates. On the chosen half the \(W\)-germs are translates as well. For the very first passage through an interior sheet the preceding half-germ gains an analytic extension across it from that interior occurrence. Any two consecutive interior occurrences connected by pairing give the same analytic germ after translation, by equality on the carried open half. Thus all these interiors share the translated analytic extension and the starting half agrees with it on its side. A repeated cell with the same indicated side would now give a translation of that cell to itself preserving \(W\), by the relative closedness argument above applied to the two half-germs. The translation must be zero. This would repeat the exact record. Such repetition is impossible from a starting wall, since the two operations are reversible with unique predecessor at each step and the start has no predecessor of interior-side type. Finiteness of the cells proves termination.

If a path ends at another wall, an odd number of pairings would place it in the other experiment with the same normal as at the start. The two wall germs and adjacent halves then agree after translation with identical \(W\), by the same analytic extension argument or by direct pairing for a single step. This is impossible by the local wall fact. An even number places it on the same body's wall with opposite normal. This pairs those wall points by an area-preserving involution, keeping \(|q|=|\nabla W|\) unchanged. Their contributions to (2) cancel.

All remaining regular wall points end on sides of unpaired cells, allowing the path of length zero. The resulting map from these points on the two walls together into unpaired sides is injective because it can be reversed. In particular an interior record with no pairing reached just after changing sides has a unique reverse path beginning with that side change. A wall with no pairing is recovered immediately. No two starts use the same target side. On such a path the magnitude of the terminal gradient is the original \(|q|\).

For clarity, the surface statements about these maps hold on open patches. A finite path persists on a small patch since cell membership of either adjacent half is locally fixed, translations are fixed per pair, interior occurrences stay interior, and a true wall occurrence with nonzero gradient fills a relatively open patch as proved above. Thus all relevant endpoint sets of starts are relatively open in the regular parts, and the maps there act locally by translation with the side label kept or reversed. For area integration one may use countably many patches and disjoint measurable subdivisions. The unused pressure zeros cost nothing. If \(S\) is the set of starts ending at unpaired sides, (2) gives
\[
                 \int_S |q|^2\,dS\ \ge\ P_A+P_B .                    \tag{5}
\]

### Reading the cost inside the fluid

Take any finite family of pairwise disjoint compact subsets of \(S\), each in one patch of the endpoint map. Their translated images are disjoint as side records. In the corresponding unpaired cells use short inward normal segments on the indicated sides of these compact patches. They can be chosen disjoint in each labeled fluid. Indeed each patch admits an injective local normal tube after shrinking and subdividing. If different arbitrarily short tubes intersect, compactness gives a common base point, necessarily on opposite sides of the same regular interior sheet by injectivity. In a sufficiently small smooth sheet chart these lie on disjoint sides. This also treats two sides of one cell.

At a terminal point \(y\), let \(g=|\nabla W(y)|>0\) and \(t>0\) measure distance on the indicated normal. Uniformly on a compact patch,
\[
     |W(y+tn)|=tg+O(t^2),\qquad |\nabla W(y+tn)|=g+O(t)
\]
with smooth one-sided factorization of the first expression after division by \(t\). For small \(\epsilon\), integration from zero to the level \(\epsilon\) in this tube has length \(\epsilon/g+O(\epsilon^2)\). The volume Jacobian is \(1+O(t)\). Thus its contribution to (4) tends to the integral of \(g^2\) on that patch, which is exactly the starting integral of \(|q|^2\). Approximate \(S\) from within by such finite families using a countable patch cover and inner regularity for the finite surface measure with weight \(|q|^2\). This proves (1) by (5). The proof needs no bound on the area or structure of the remaining zero set.

Finally in an actual equal-column pair Rellich and continuation identify the fields at the free end, so the two unbounded cells coincide in the original coordinates by the same relative closedness argument. Their two contributions cancel. Distinct realizers cannot be translates. This proves the last assertion, without transporting a far-field equality into any hidden chamber.

### Appendix (R17). finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.
