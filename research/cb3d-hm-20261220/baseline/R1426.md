# Real solution spaces in a hidden fluid chamber of the original single-plane problem

## Statement

Fix \(k>0\), \(d\in S^2\), \(p=e^{ikd\cdot x}\), and its entire complex sound-soft far field in three dimensions, with \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). All materials are nonempty bounded connected open solids with smooth compact connected one-sided complete boundary and connected own exterior. Their genera and their common fluid are unrestricted. Take a finite family of distinct physical realizers \(D_i\) of the same datum. Set \(G_i=\mathbb R^3\setminus\bar D_i\), \(\Gamma_i=\partial D_i\), \(K=\bigcap_i\bar D_i\), and let \(U_i=p+s_i\) be the true total. For a connected open set \(C\subset G_i\) write \(V_i(C)=\mathrm{span}_{\mathbb R}(\Re U_i,\Im U_i)|_C\). It has dimension two. Multiplicities below are real Dirichlet multiplicities for the Friedrichs space \(H^1_0\).

1. In any bounded component \(C\) of \(G_i\cap G_j\), write \(b_C=\dim\ker(-\Delta_C^D-k^2)\) and \(r_C=\dim(V_i(C)\cap V_j(C))\). Every common real solution in these two spaces is a Dirichlet eigenfunction on \(C\), so \(r_C\le b_C\). In particular if \(b_C=0\), the four actual real quadratures are independent on every open subregion of \(C\). On the part \(\partial C\cap\Gamma_j\cap G_i\) the boundary values of \(\Re U_i,\Im U_i\) then span two dimensions, and likewise with the bodies exchanged. Each side has two points on relatively open smooth wall patches where the corresponding complex values have a nonreal ratio. If both fields vanish on the entire boundary of \(C\) as limits from within \(C\), then \(b_C\ge 4-r_C\). None of these assertions requires all bounded components to have regular boundaries.

2. If \(V_i(C)=V_j(C)\) on every component of each pair's common fluid, then \(\bigcap_i D_i\) contains an open ball. On each component we permit a different arbitrary constant invertible real \(2\times2\) change of basis, including changes not preserving the complex phase, its orientation or its norm. The matrices on different components are not presumed consistent around loops. Consequently, if a family lacks common open material, somewhere in a bounded overlap at least three independent real analytic continuations of its two measured exterior quadratures occur. If for every bounded overlap both true fields vanish on its whole boundary, such a family requires a bounded overlap with Dirichlet multiplicity at least three at exactly \(k^2\), and hence at least four Dirichlet eigenvalues at or below \(k^2\). This conclusion concerns actual overlap components. For two original realizers, open overlap of the materials themselves was already known without any condition on the hidden fields.

## Proof

A nonzero real linear combination of the two quadratures cannot vanish in an open subset of any \(G_i\). Unique continuation would take the relation to infinity, where the corresponding sinusoid of the incident plane cannot be cancelled by an \(O(1/|x|)\) term. At every point of its own wall the one-sided jets of these same two real solutions are linearly independent as full jets. Indeed every nonzero real combination has finite order there, by Dirichlet boundary strong unique continuation (the detailed historical boundary proof is appended). Its first nonzero homogeneous Euclidean Taylor polynomial is harmonic. A harmonic polynomial cannot contain the square of a real linear factor unless zero: value and normal derivative on its plane determine all coefficients of the polynomial by the harmonic equation. These facts apply to arbitrary fixed real combinations, including at a zero conormal.

For part 1 the boundary of the bounded component \(C\) lies in \(\Gamma_i\cup\Gamma_j\). Where a boundary point is on just one wall and in the other open fluid, it has a smooth local boundary patch; contact points are on both walls. Every member of \(V_i(C)\cap V_j(C)\) tends to zero at every boundary point by approaching from the side whose true Dirichlet wall contains that point. Its gradient and value are bounded up to this bounded region by the corresponding own solution. A continuous real solution with such bounds and zero boundary values belongs to \(H^1_0(C)\): truncate it to \(\operatorname{sgn}(u)(|u|-\varepsilon)_+\), whose support is compact in \(C\), and use \(H^1\) convergence by the Sobolev level-set property. Each compactly supported truncation is approximable by interior mollifications. The weak equation in \(C\) then gives the claimed Dirichlet mode. The same argument applies separately to each phase when the full boundary traces vanish. The real span of the four fields has dimension \(4-r_C\) by linear algebra, and all field relations on an open subregion extend throughout \(C\). If some phase of \(U_i\) vanished on all the indicated \(j\)-wall patches, it would vanish on all of \(\partial C\), since it already vanishes on its own wall including contacts. For \(b_C=0\) this contradicts independence. Thus the real span in \(\mathbb R^2\) of the complex values on those patches has rank two, giving the two points. Rellich's lemma identifies the fields on the unbounded common component.

We prove part 2. First the hypothesis implies
\[
                      U_i=0\quad\hbox{on }\Gamma_j\cap G_i\quad(i\ne j).
                                                               \tag{1}
\]
In a small ball around such a point the \(j\)-fluid side is connected in \(G_i\); an invertible constant change of basis identifies the real field vectors there. Approach the wall from that side. Boundaries can be nonanalytic.

We record the contact argument under (1), to specify which aspects of the earlier common-material theorem are used. At a contact with the same material normal choose local graph heights \(f,g\) over the common tangent plane, with both materials below. On an open base set where \(g>f\), the first field vanishes at both heights by its own trace and (1). If such sets accumulate at the contact, a smooth extension to finite order of any real phase \(u\) of that field gives
\[
      H(y)=\int_0^1 \partial_z u(y,f(y)+t(g(y)-f(y)))\,dt=0
\]
on those open sets. All its jets through the available order vanish at the contact. Straightening only the common tangent plane to \(z=0\), the first nonzero homogeneous Taylor polynomial \(P\) of \(u\) obeys \(P(y,0)=0\), by the own graph, and \(\partial_z P(y,0)=0\), by the leading order of \(H\). Take the smooth extension through at least \(\deg P+1\); the graphs have zero linear jets in these coordinates. This contradicts harmonicity and finite order. The other sign is obtained by exchanging the fields. The two walls coincide locally with the same side. Such germs are open and closed on each connected wall by this same test at limit points, and equality of the complete walls gives the same bounded material. Thus distinct members have no same-normal contact. At an opposite-normal contact use \(D_i=\{z<f\}\), \(D_j=\{z>g\}\); an open gap \(f<g\) accumulating at that point again gives two zero heights for \(u_i\). There is no joint fluid sufficiently near an opposite tangency.

Suppose the total open material intersection is empty. Two opposite coincident germs of distinct walls cannot occur. Here are the details needed when several other bodies are present. Let \(x\) be a limit of such germs for a fixed pair. Its normals remain opposite. If \(x\) lies in another open fluid, its true field vanishes on both sheets there by (1). The same divided difference, now using that third field, shows coincidence near \(x\), since its leading polynomial on each potentially separated patch would have a repeated tangent plane. If \(x\) lies in every other closed material, disregard those containing a neighborhood. Any remaining third wall is transverse to the pair at \(x\), since a parallel normal would agree with one of their normals. On the fluid side of each such third wall the two sheets coincide locally. To see this, take a smooth chart with the third fluid defined by \(y_1>0\) and the other sheets described by heights \(z=f(y),g(y)\) over their shared tangent plane at \(x\), with zero linear parts. The coordinates exist by transversality, using a defining function of the third surface as \(y_1\). The third true field is zero at both heights in \(y_1>0\). If they differed on open sets approaching \(x\), the divided difference and the vanishing on the first graph in the half disk \(y_1>0\) would force its leading polynomial in these coordinates to have a repeated real linear factor. The lowest term is the original harmonic polynomial after an invertible linear substitution, which preserves the impossibility of a repeated linear factor. Thus throughout a sufficiently small box the pair's local open material overlap avoids every active third fluid. It is an open subset of the closures of all other materials and hence of their interiors. Empty common interior excludes it. The opposite-contact argument already excludes a fluid gap. The graphs coincide with opposite orientation. This also proves the closure argument with no other bodies. Opposite coincident germs would therefore propagate to both whole connected walls; the unbounded own exteriors for coincident walls coincide, which gives the same material side. This contradiction excludes such germs.

Every point of \(K\) now lies on at least two transversely meeting walls. With no active wall, or with just one, a small inward displacement lies inside every material. With only parallel active normals, the same-normal exclusion leaves an opposite pair; the other materials contain a neighborhood, so the empty common interior and absence of a fluid gap give the excluded opposite germ. It follows that \(K\) lies in the finite union over pairs of their transverse intersection loci. Each is a countably covered smooth one-dimensional manifold, even if its transverse locus is not closed. In particular \(\mathcal H^2(K)=0\). This geometric part of the earlier argument has used only (1). True fields could still have nontrivial changes of basis between chambers.

We next remove the potential monodromy; scalar identification on all overlaps cannot be assumed. On \(G=\mathbb R^3\setminus K=\bigcup_i G_i\) the local real solution spaces form a rank-two local system, namely the locally constant span of the two germs on each own exterior, with the transition matrices in the hypothesis. At any ordinary point belonging to three or more fluids the transition products telescope because the two solutions are linearly independent as germs. At \(x\in K\), discard materials with \(x\) in their open interior. A sufficiently small ball \(B_x\) meets only the remaining active fluids. For each transverse pair of their walls choose a larger coordinate box about \(x\) in which their joint fluid is one connected open quadrant. Choose \(B_x\) inside all such boxes. Every joint-fluid point of this pair in \(B_x\) has the same transition matrix as the larger quadrant. The joint fluid is absent near \(x\) for opposite pairs. Joining each transverse pair by an edge gives a connected finite graph: the only missing edges join opposite normals, no same normals occur, and at least one transverse pair is present. On each edge the two full one-sided Taylor jets at \(x\) transform by that very matrix, by continuity of every derivative from the open quadrant. Their real-linear independence forces the product of matrices on any graph cycle to be the identity, whether or not the cycle is witnessed by a common triple-fluid point. Consequently one can choose an invertible constant matrix at each vertex so that the transformed physical two-vectors agree on *all* pairwise overlaps in \(B_x\). They give one two-component Helmholtz function \(v\) on \(B_x\setminus K\).

It is locally bounded there together with its first derivatives, since only finitely many fixed changes of basis and own smooth fields enter. Extend it by zero on \(K\). It is locally Lipschitz: on compact subballs each gradient has a uniform bound, and along a segment reaching \(K\) the chosen own fluid containing the initial point has a first zero wall value before or at that contact. Thus the value at an endpoint in the complement is bounded by the gradient bound times the distance to a prescribed point of \(K\); integrate on a segment missing \(K\), or use its first and last contacts otherwise. The weak Helmholtz equation extends across \(K\). For a compactly supported local test, cover the relevant compact portion of \(K\) by balls of radii at most \(\varepsilon\) with \(\sum r_j^2<\varepsilon\); retain finitely many from an open cover. The maximum of the individual ball cutoffs is one near \(K\) on the test support, with gradient of \(L^1\) norm \(O(\sum r_j^2)\) and support volume \(O(\sum r_j^3)\). Remove it from the test and pass to the limit using the bounded field and gradient. Consequently \(v\) is analytic on the entire ball. Its two components remain independent there since its restriction on an actual fluid chart is an invertible transform of the physical pair.

On ordinary fluid balls and on these continued balls the two independent Helmholtz germs give bases which differ by a single constant invertible matrix on any intersecting pair of balls. Indeed a nonempty intersection is convex and has an open patch off \(K\). On this patch the two bases span the same physical germs; equality after changing basis extends analytically throughout the intersection. The constants satisfy the usual cocycle identity on triple overlaps by independence. Thus they give a locally constant two-dimensional real solution system on all of \(\mathbb R^3\). Continuation along subdivided paths now has no monodromy by simple connectivity: subdividing a path does not change transport, and a ball subdivision of a homotopy reduces invariance to the triple-overlap identities. Equivalently the local solutions on all of space form a flat local system on a contractible base. Extend the two actual exterior quadratures from a ball near infinity using it. Their complex combination is an entire Helmholtz function coinciding with the actual total in the exterior of a large ball by continuation. Subtract \(p\); an entire outgoing homogeneous field is zero. Each own field therefore equals \(p\) throughout its connected own exterior, contradicting its smooth nonempty zero wall. For \(K=\varnothing\) the same local-system argument starts directly on all of space without the removability step. This proves the common open material assertion.

All physical germs used here are continuations of the same two real exterior germs along paths in the corresponding individual fluids. If no common ball exists, part 2 forces \(r_C<2\) in some bounded joint component. Under full mutual zero traces there, part 1 gives \(4-r_C\ge3\) independent Dirichlet eigenfunctions. The ground eigenvalue on a bounded connected open set is simple, so is strictly below this eigenvalue. This proves the last threshold.


## Archived proof of the finite boundary order input

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.


## Archived compatible-field theorem and proof for comparison

# A common open material region for compatible physical fields

## Statement

Fix the original three-dimensional CB experiment with arbitrary prescribed \(k>0\), unit incident plane \(p=e^{ikd\cdot x}\), complete complex far field, and connected smooth one-sided complete wall, material and own fluid for each obstacle. Allow arbitrary topology. Let \(D_1,\ldots,D_m\) be a nonempty finite family with identical data. Write \(G_j=\mathbb R^3\setminus\bar D_j\), \(\Gamma_j=\partial D_j\), and \(U_j\) for its true total field. Suppose the true fields coincide on every component of every \(G_i\cap G_j\). In particular this assumption holds if each pair of common fluids has connected intersection.

Then \(\bigcap_j D_j\) contains an open ball. No assumption on analyticity, pairwise wall-intersection area, convexity or the topology of that common material is required. Equivalently, any finite equal-data family with no common material interior must have two representatives with **different physical fields in an actual bounded joint-fluid component**. It then admits no common compact distributional equivalent source supported in \(\bigcap_j\bar D_j\).

Put \(K=\bigcap_j\bar D_j\), \(H=\bigcup_j\bar D_j\). In the compatible case the glued total is the weak Dirichlet scattering solution for the compact hard set \(K\) on its connected exterior. Its restriction to the unbounded exterior of every finite union/intersection expression in these closed materials is also the genuine Dirichlet scattering solution for that exterior with the same one measured column. These new walls can be rough. If \(q\) counts the nonempty mixed open cells, i.e. the bounded connected components of the complement of the original walls belonging to at least one but not all open materials, then
\[
              3q\le N_{H^\circ\setminus K}(k^2).
\]
The count is with Dirichlet multiplicity. In particular the result applies to the entire unrestricted fiber if its fields are compatible, by the existing finite-fiber theorem.

## Proof

Duplicates can be discarded. Compatibility glues all true fields into one analytic Helmholtz solution \(U\) on \(\bigcup_jG_j=\mathbb R^3\setminus K\); this union is connected since every own fluid is connected and reaches the same exterior of a ball. The real part of any constant phase of a true field is nontrivial, by the plane plus decaying radiation at infinity. At an interior fluid point its least Taylor term, if it vanishes there, is a nonzero homogeneous harmonic polynomial. At a point of its own smooth Dirichlet wall its real part has the same finite-order property from within the true fluid. This is the boundary strong unique continuation input in the appended historical proof: after smooth boundary-normal flattening the Dirichlet odd reflection satisfies a uniformly elliptic equation with Lipschitz principal coefficients; interior strong unique continuation excludes infinite order. In the original Euclidean coordinates the leading polynomial is harmonic by the constant-coefficient equation and smooth boundary jets. A nonzero harmonic homogeneous polynomial cannot contain twice the same real linear factor. Indeed on its plane both its value and its normal derivative would vanish, and the Laplace recursion in the normal coordinate would kill every coefficient. These properties concern the actual wave on its own side.

We record three consequences for complete walls. A smooth one-sided field can always be extended smoothly to finite order for statements about jets. No reflected continuation as a real Helmholtz field will be assumed.

1. Two different walls cannot have the same material normal at a common point. Locally write their materials below graphs \(z=f(s),z=g(s)\) tangent at zero. Above both graphs the physical solutions agree by compatibility. On the open set \(g>f\) the field of the first material vanishes on both graph values, by its own trace and the second trace approached from above. If this set accumulates at the contact, the divided difference
\[
        H(s)=\int_0^1\partial_z u(s,f(s)+t(g(s)-f(s)))\,dt
\]
for any sufficiently smooth extension of its real part vanishes on open sets approaching the contact. All derivatives through its available order vanish there. The leading harmonic polynomial of \(u\) then vanishes together with its transverse derivative on the common tangent plane: substitution into the first graph gives the value, and the leading term of \(H\) gives the derivative. This contradicts the preceding finite-order fact. The other sign is identical with the roles exchanged. Thus the graphs agree locally with the same side. The set of such common germs is open and closed along either connected complete boundary, since limits retain the common point and the same normal, where the local proof applies again. Coincidence of the complete walls forces coincidence of both connected unbounded own exteriors and their materials. This proves the first consequence even when the local common fluid is a bounded component.

2. At oppositely normal contact of two different walls, a neighborhood contains no point of joint fluid. In opposite graph coordinates \(D_i=\{z<f\},\ D_j=\{z>g\}\), a gap would be \(f<z<g\). If such fibers existed arbitrarily close to contact, their open base sets would accumulate there. The two true waves agree throughout each by compatibility. The first field consequently vanishes at both heights, giving the same divided-difference contradiction. This conclusion permits a local overlap of the two materials.

3. Let two walls \(S_1,S_2\) be tangent at \(x\), and let a third distinct wall pass through \(x\) transversely to their common tangent plane. On the third fluid side the two sheets coincide sufficiently near \(x\). To see this, use coordinates \((y_1,y_2,z)\) near \(x=0\), where \(y_1\) defines the third wall and is positive in its fluid, \(y_2\) completes coordinates on the common tangent plane, and \(z\) is a linear transverse height vanishing on that plane. Transversality makes this a smooth chart, and \(S_i\) have graphs \(z=f_i(y)\) with vanishing constant and linear jets. Over \(y_1>0\) both graphs are zero sheets of the third true field: they lie in its open fluid there and can be approached on the corresponding true sheet's fluid side, where compatibility gives equality. If \(f_1\ne f_2\) on a sequence of nonempty open sets in \(y_1>0\) approaching zero, apply the displayed divided difference to a finite smooth extension of the third real field. Both end values are zero and the segments remain on its true side. All available derivatives of the divided difference vanish at zero. The restriction of the third field to the first graph is zero on the open half disk, so its boundary jets at zero also vanish. In these coordinates its leading Taylor polynomial is the physical nonzero harmonic homogeneous polynomial composed with the derivative of the inverse coordinate chart at zero. The two jet facts make this transformed polynomial divisible by \(z^2\): its value and its transverse derivative on \(z=0\) are zero. The corresponding Euclidean polynomial has a repeated real linear factor, a contradiction. Thus the two graph values agree on the third fluid side of a smaller box. With opposite material normals, their interiors have **no overlap** on this side, since their vertical orientations stay opposite throughout the box. The same full-neighborhood coincidence holds if \(x\) is in the open fluid of a third material, by the same argument in an ordinary full ball with the analytic third field.

Suppose for contradiction that the total open material intersection is empty. If two distinct walls have an oppositely oriented common germ, fix this pair \(i,j\), and let \(C\) be the set of such germs on \(\Gamma_i\). Take \(x\in\overline C\) on that wall. The other closed wall also contains \(x\), and its normal is opposite at \(x\). If some third body has \(x\) in its open fluid, consequence 3 in a full ball gives \(x\in C\). Otherwise every other body contains \(x\) in its closure. Those containing \(x\) in their interiors impose no local constraint. Each remaining third wall at \(x\) must be transverse to the common tangent plane: any parallel normal would agree with one of the pair, contradicting consequence 1. By consequence 3, in a sufficiently small common neighborhood the open overlap \(D_i\cap D_j\) avoids the fluid of every such third body. Thus that local open overlap is a subset of the closure of every other material. Any open subset of a closed smooth material lies in its interior. The joint open material intersection was assumed empty, so \(D_i,D_j\) have no local overlap. Consequence 2 also excludes any local gap. The two opposite graph functions must therefore be identical near \(x\), proving \(x\in C\). This works also with just two walls. The set \(C\) is now relatively open and closed on \(\Gamma_i\); the same argument applies on \(\Gamma_j\). Connectedness forces equal complete walls with opposite material sides. Their connected unbounded exteriors must agree (each avoids the common wall and reaches infinity), which requires the same material side. This contradiction excludes every opposite common germ under the empty-interior assumption.

Every point of \(K\) must have at least two active boundary constraints, since a single active smooth wall would allow an interior displacement into all materials. If all active normals were parallel, consequence 1 would leave only one opposite pair. All other materials would contain a neighborhood. Empty common interior excludes an overlap and consequence 2 excludes a gap, forcing the forbidden opposite germ. It follows that every point of \(K\) lies on two transversely intersecting smooth walls. The transverse part of the intersection of each fixed pair is a smooth one-dimensional submanifold, with a countable chart cover even if it is not closed. The finitely many pairs therefore give \(\mathcal H^2(K)=0\).

The glued field extended by zero on \(K\) is locally Lipschitz. On a compact ball all relevant own gradients from the fluid side are bounded, including up to each own wall. For \(y\notin K,\ x\in K\), follow the segment from \(y\) toward \(x\) in any own fluid containing \(y\) to its first wall contact. The gradient bound and zero trace give \(|U(y)|\le C|y-x|\). On a segment avoiding \(K\), integrate the bounded gradient of the glued field. If the segment meets \(K\), its first and last contacts give the same Lipschitz estimate. When \(\mathcal H^2(K)=0\), the weak Helmholtz equation extends across \(K\): cover it locally by finitely many open balls of radii \(r_i\le\varepsilon\) with \(\sum_i r_i^2<\varepsilon\), and insert in an arbitrary smooth test a Lipschitz cutoff vanishing near these balls and one outside their doubles. Its gradient has \(L^1\) norm \(O(\sum r_i^2)\), and the affected volume is \(O(\sum r_i^3)\). Testing away from \(K\) and passing to the limit uses only the local Lipschitz bound. If \(K\) is empty the equation already holds everywhere. The entire outgoing scattered part is zero. Hence the field equals the incident plane, contradicting the true zero trace on any wall. This establishes the common interior. If a compact equivalent source were supported in \(K\), its potential would equal the true scattered field on each connected own fluid by Rellich and continuation, furnishing compatibility there. The discrepancy assertion follows as well, since the unbounded overlaps already agree.

For the remaining assertions, local Lipschitz continuity and zero trace on \(K\) hold without any empty-interior assumption by the argument just given. The field is also zero on every original wall outside \(K\): there it is analytic in the union of fluids and its true own trace is zero. Every boundary of a finite closed union/intersection expression belongs to the union of the original walls, and its complement lies outside \(K\). On its unbounded fluid component (and likewise on the exterior of \(K\)) the restriction solves Helmholtz, has locally bounded gradients, continuous zero boundary values, and the required incident plus outgoing behavior. It satisfies the weak hard Dirichlet condition. For a compactly supported localization, cut off within distance \(\varepsilon\) of its boundary with gradient \(O(1/\varepsilon)\). The linear bound on its modulus by distance to the boundary makes the extra gradient bounded in a shrinking interior collar. Dominated convergence gives the local \(H^1_0\) condition, with subsequent interior mollification. Weak uniqueness follows by the usual energy identity with outgoing sphere boundary and Rellich in the connected unbounded fluid. This argument also applies for closed sets with no smoothness on their new boundaries.

In each mixed cell the restriction solves Helmholtz and has zero trace on its entire boundary by the same cutoff argument. Its two real quadratures are independent: a nontrivial real linear combination vanishing on the cell would vanish on the whole connected union of own fluids by continuation, inconsistent with the incident plane at infinity. The simple positive Dirichlet ground mode on this bounded connected open cell is therefore strictly below \(k^2\), and together the ground state and both quadratures yield three independent directions of Rayleigh quotient at most \(k^2\). Zero-extend them into \(H^\circ\setminus K\), which contains every open mixed cell. Different cells have disjoint interiors and orthogonal energies by the \(H_0^1\) extensions. Min-max on any finite selection proves the count, including finiteness by compact embedding on the bounded ambient open set.

The historical contact input below records the finite-order and repeated-plane arguments on the unbounded common component. The proof above uses equality on every component exactly where required and proves the third-wall and opposite-germ propagation steps.

