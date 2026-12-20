# Rigidity of the symmetry group of a matched outer envelope

**Original CB question.** Does the complete complex FF4 of the one prescribed coefficient-one plane $e^{ikd\cdot X}$ at any $k>0$ distinguish all legal three-dimensional smooth sound-soft obstacles? This is an author result on the [half-turn constructions](core.md), not a verdict on general CB.

## 1. Results

Rotate coordinates so $d=e_3$, and write $R(x,y,z)=(-x,-y,z)$, $B=RA$. Use the one-circle radial template. In particular the two smooth exposed faces $S_A,S_B$ are connected, the radial graphs exchange order across one transverse seam $\Gamma$, and the common fluid $E$ is connected. Put $O=A\cup B$. Assume the crossing angle is $\pi/2$ throughout and write
\[
       e_1=N_B,\qquad e_2=N_A,\qquad T=e_1\times e_2,\qquad
                           \omega=e_1'\cdot e_2
\]
along the seam, with prime for oriented arclength and the two normals pointing into the respective own fluids. Assume every zero of $\omega$ has finite order, allowing no zeros.

**Theorem A.** If the physical columns match, the full group of Euclidean isometries preserving $O$ consists exactly of the identity and $R$. There is no assumed mirror, axis, planarity of the seam, meridian representation, wall analyticity, or quantitative Taylor growth hypothesis in this theorem. An extra symmetry even of the *outer envelope alone* rules out the match. An affine isometry may be proper or improper.

**Theorem B.** Under the additional one-point condition (T2) of [spectrum-transfer.md](spectrum-transfer.md) at $q=1$ on both walls at **each seam point**, with constants allowed to depend on the point, the same conclusion holds already at the level of a single paired jet. Namely, any Euclidean isometry carrying the complete pair of oriented wall jets at one seam point to the pair at another, possibly interchanging the two, is the identity or $R$. These two points may coincide. The hypothesis on Taylor remainders admits, in particular, Gevrey-2 walls near the seam. No neighborhood congruence or preservation of the seam is assumed of the tested isometry.

For a toroidal two-circle seam we give the different conclusion of §6. In particular we do not infer that the torus orbit has the same symmetry group as the radial orbit.

## 2. A transport fact for arbitrary real field combinations

Assume a match. Let $U$ be the common total on $E$. By Rellich and continuation it is the common restriction of the two true solutions. It is $R$-even by covariance and has end term $e^{ikz}+O(|X|^{-1})$. A Euclidean isometry $J$ of $O$ preserves its unbounded exterior $E$ and the nonsmooth locus of the boundary, which is exactly $\Gamma$ by transversality. It permutes the two connected open faces and carries their outward normals accordingly. We may therefore take real or complex linear combinations of $U\circ J$ and their conjugates **on this actual common exterior**. Each solves Helmholtz with zero traces on the two faces and smooth one-sided jets at every seam point. No extra observed incident is being used. The combinations need not be total fields for the original illumination.

Every nonzero such combination has finite order at each seam point. To verify it, the tilted estimate (C3) of [spectrum-point.md](spectrum-point.md), §2, applies at this wedge with the fixed inward bisector in the tilt in place of the normal of a single fluid. On both smooth faces the outward normal of $E$ has strictly negative dot product with that bisector, uniformly after shrinking. Their radial normal products are $O(r^2)$ measured from the point. Thus the boundary terms in (C4) have the required sign. All integrations with both radial cutoffs are valid by excising a tube about the seam and then shrinking it, since the field and first derivatives are bounded up to the rim, and the artificial surface measure tends to zero for fixed cutoffs. For a zero full jet remove the inner cutoff first for each fixed power, then send the power to infinity as in §5 there. This would give zero on an open set and hence throughout $E$. Equivalently one can use the shifted-center proof in [spectrum-skew.md](spectrum-skew.md), §2.

We recall precisely the jet information used. For a nonzero combination let $m$ be its least transverse degree not identically zero somewhere along the connected seam. Its transverse homogeneous term is
\[
                    r^m A_m(s)\sin(m\theta),\qquad m\ge2\text{ even}.
\]
Here $r,\theta$ are polar coordinates in the ordered normal frame. The two wall angles along the positive rays have expansions $j\pi/2+b_j r+c_j r^2+O(r^3)$, $j=0,1$. Write $J_0=c_0+c_1$. The finite Taylor identity of R147, derived for these germs in [spectrum-skew.md](spectrum-skew.md), §2.1, and [spectrum-point.md](spectrum-point.md), §6.2, gives
\[
          2\omega A_m'+(\omega'+2(m+1)J_0)A_m=0 .                          \tag{S1}
\]
This uses the current orthogonal crossing, not an assumed order two or a constant twist. It comes from the degree-$m$ forcing of the correction of degree $m+2$, keeping the shifted endpoint terms and the longitudinal operator $(\partial_s-\omega\partial_\theta)^2$ after the normal gauge.

At a twist zero of order $h$ one first applies the formal version of (S1) to the first transverse section with nonzero arclength jet there of the actual $U$. The finite-order argument supplies one. If its order in arclength is $\ell$, the comparison gives
\[
      \frac{2\ell+h}{m+1}
            =-2\lim_{s\to s_0}(s-s_0)J_0(s)/\omega(s),                      \tag{S2}
\]
where in this first application $m$ is that local section degree. In particular $J_0$ vanishes to order at least $h-1$. Thus $J_0/\omega$ has at most a simple pole with smooth remainder, independently of the field combination. On any interval off the zeros a nonzero leading coefficient of a given degree in (S1) is a constant times
\[
                |\omega|^{-1/2}
                    \exp\left[-(m+1)\int^s J_0/\omega\right].
\]
At the endpoints this expression is a real power of distance times a smooth nonvanishing function. Smoothness of a surviving section gives a finite nonnegative integer order there and fixes the continuation constant on the next interval by that derivative. There are only finitely many zeros. Thus each leading section obeys (S2) at each zero, and **for a fixed leading degree all real leading coefficients span at most a line on the connected seam**. At a regular point every such coefficient has order zero. This last rank assertion does not bound the total dimension of solutions with different leading degrees.

## 3. Squaring any symmetry

For $J$ preserving $O$, the first nonzero transverse section of $W\circ J$ is obtained from that of $W$ by composition on $\Gamma$ and a sign. Indeed the frame vectors are transported to themselves in order or exchanged. Exchanging the two angles multiplies $\sin(m\theta)$ by $-(-1)^{m/2}$. In particular the supremum of the leading coefficient is unchanged.

We claim
\[
                              U\circ J^2=U .                                \tag{S3}
\]
Otherwise take $u$ equal to the real or imaginary part of $U$ for which $W=u-u\circ J^2$ is nonzero. Along the entire seam the leading coefficient of $W\circ J$ at the same least degree must be a real multiple of the one for $W$, by the line assertion in §2. Its norm is the same, so the multiplier is $+1$ or $-1$. The leading coefficient of $W\circ J^{2l}$ is therefore the same one for every $l$. But
\[
               \sum_{l=0}^{n-1} W\circ J^{2l}=u-u\circ J^{2n} .
\]
The left has leading coefficient $n A_m$ along the seam. The right has uniformly bounded transverse derivatives of order $m$, since the seam is compact, $u$ has bounded derivatives up to it and the transformations are isometries. This is a contradiction. The argument does not require a finite symmetry group or a finite-dimensional space containing the entire orbit of $U$.

Let $c$ be the volume centroid of $O$. Every symmetry fixes $c$, which lies on the incident axis because $R$ fixes it. Write $J(X)=c+C_J(X-c)$ with $C_J$ orthogonal. In (S3) compare end terms along real rays. Two planes with different wave vectors cannot differ by $O(|X|^{-1})$ throughout the end, for example by averaging squared modulus on large balls. Hence $C_J^2 d=d$, and $J^2$ fixes the incident axis pointwise. Its action on the arclength circle of the seam is orientation preserving since it is a square, and fixes the two pole points on that axis. An orientation-preserving circle isometry with a fixed point is the identity. Thus $J^2$ fixes every point of the seam. Also it preserves the two faces individually, so its derivative fixes both oriented normals and the seam tangent at each point. We obtain $J^2=I$ as a Euclidean motion.

In particular **all symmetries commute**, since $(J K)^2=I$ for every two of them. So far the true incident wave entered only in the passage from (S3) to the action on the poles.

## 4. The last possible additional motion

The action on $\Gamma$ is faithful. If an isometry fixes $\Gamma$ pointwise and preserves both faces, it fixes a full frame as above. If it instead exchanges the normals, differentiating $C_J e_1(s)=e_2(s)$ and taking the inner product with $C_J e_2(s)=e_1(s)$ gives $\omega=-\omega$, impossible.

On $\Gamma$ the prescribed half-turn $R$ acts by an arclength reflection because it has fixed poles and interchanges the normal vectors while preserving ambient orientation. If there is an additional motion, compose it with $R$ if necessary to obtain a nontrivial orientation-preserving motion $J$ **on the circle**. By §3 it acts there as the half-period shift. It commutes with $R$, permutes its fixed points and has no fixed point on the circle. Therefore it exchanges the two actual poles. Its linear part sends $d$ to $-d$.

The two fields $W_\pm=U\pm U\circ J$ are both nonzero because their leading end terms are $e^{ikz}\pm e^{ik(2c_z-z)}$. Both are $R$-even. Under $K=R J$ they have opposite parities. On $\Gamma$ this $K$ is another reflection and has a fixed point $Q$. As before all combinations are actual solutions on the very same exterior. No assumption is made that $K$ is a reflection of the three-dimensional space. It might be a half-turn interchanging the two faces.

Take a pole $P$. There $R$ reverses arclength and exchanges the two normal vectors. The function $\omega$ is even there, so its order $h_P$ is even, possibly zero. Let the degrees of the two leading sections be $m_\pm$, with coefficient orders $\ell_{\pm,P}$ at $P$. Those orders have the same parity. For $h_P=0$ both are zero. For $h_P>0$ use (S2), dividing the even numerators by two and cross-multiplying modulo two with the odd denominators. Since the two fields are $R$-even,
\[
              (-1)^{\ell_{\pm,P}}=-(-1)^{m_\pm/2},
                   \qquad m_+\equiv m_-\pmod4 .                            \tag{S4}
\]
At $Q$ the two orders again have the same parity. If it is a twist zero use (S2) modulo four with $m_++1\equiv m_-+1\pmod4$ and odd denominators. Otherwise both orders are zero. At $Q$ the action of $K$ reverses arclength and either fixes the two normals or exchanges them. In both cases the normal harmonic factor acquires the **same** sign for the two degrees by (S4). The arclength factors also acquire the same sign by the equality of order parities. This contradicts the opposite $K$ parities. Theorem A follows.

The rank-one transport in §3 is what permits an arbitrary extra isometry at the outset, including motions not assumed to commute with $R$ or reverse the incidence. The endpoint argument alone would not give that reduction.

## 5. From a pair of formal jets at a single point to a global symmetry

We give the extension used for Theorem B. It is also useful when a tested motion is not known to fix any point of the seam. Under the hypotheses of that theorem let $J$ carry the two oriented jets at $P$ to those at $P'=JP$ in the specified order, or in the opposite order. Compare the original pair near $P$ to its pullback by $J$ from $P'$, relabelling the latter pair in case of exchange.

### 5.1. Local comparison of exposed graphs

The corresponding exposed graphs agree on their local overlap. Here are the details that allow distinct illuminations under a pullback. In the common oriented tangent frame of a compared graph the inward transverse direction $e$ used in (T1) is the same for both pairs. Apply §§2–6 of [spectrum-transfer.md](spectrum-transfer.md) separately to each. This uses only a homogeneous Helmholtz solution on the other fluid side with finite order at the point, zero on the respective exposed graph, and the single-wall estimate (T2). Composing genuine solutions with a rigid motion supplies these inputs for the pullback as well. We do not claim that the two incident planes coincide. Both formal graph series in this comparison are identical, so their Taylor polynomials $b_j$ in (T8) are identical, taking common sufficiently small $\delta$ and dyadic indices for the estimates. The leading polynomials $d_*(\lambda)$ in (T12) for their pressure derivatives can differ. Choose a real parameter interval avoiding the finitely many roots of both. Each actual graph has a complex branch $b_*(z,\lambda)$ on the same bent sector after increasing the bend if necessary. By (T15) the two branches differ by at most $C e^{-c n_j}$, uniformly on $|z|\asymp r_j$. The disk-mean argument of §7 there gives zero difference. Thus the exposed graphs agree for a real open parabolic strip in their intersection.

In the individual common graph plane the two exposed regions have the form $z>g(s)$ and $z>\widetilde g(s)$ with $g,\widetilde g$ smooth vanishing to first order at zero. Hence their small overlap is connected. Each graph is analytic on its exposed part as a smooth zero graph of the true other interior solution. Analyticity extends agreement to that overlap. This argument applies to both compared sheets separately.

### 5.2. The two truncating seams must agree

Use coordinates $X=xN_A+yN_B+s t$ at the comparison point with $t$ the seam tangent. The original compared graphs are $x=a(y,s)$ and $y=b(x,s)$, and likewise $\widetilde a,\widetilde b$ for the pullback. All first derivatives of these functions are small on a sufficiently small chart. Write the two seam curves as $(x_0(s),y_0(s),s)$ and $(x_1(s),y_1(s),s)$. By §5.1 the $a$ graphs agree for $y>\max(y_0,y_1)$ and the $b$ graphs for $x>\max(x_0,x_1)$, locally. At a fixed $s$ pass to the larger of each pair of thresholds by continuity. The seam equations then give
\[
            |x_0-x_1|\le\tfrac12|y_0-y_1|,\qquad
            |y_0-y_1|\le\tfrac12|x_0-x_1| ,
\]
by choosing the transverse graph derivatives less than $1/2$. Thus the seams agree locally, with exact agreement of the ordered exposed sides. This step prevents the smaller analytic patch simply stopping earlier than the other one.

### 5.3. Continuation of the comparison

The set of points of $\Gamma$ mapped by $J$ to a point of $\Gamma$ with the specified two jet identities is closed by smoothness and compactness. It is open along $\Gamma$ by §§5.1–5.2 and passage of all derivatives from the equal exposed sides to their edge. Since the set is nonempty and $\Gamma$ connected it is the entire circle. The isometry maps this circle onto itself. The open exposed faces are now carried to the corresponding faces globally. Indeed agreement of germs on a given open face is open and closed there: at any interior limit point the corresponding point cannot be on the omitted common rim, so both analytic surfaces are interior there, have the same tangent plane by continuity, and their analytic graphs agree by the identity theorem. Connectedness and the inverse comparison give equality. The ambient isometry therefore preserves the outer boundary and its unbounded exterior. For these radial graphs this preserves $O$, so Theorem A proves Theorem B.

In particular an extra mirror need not be present anywhere on a real neighborhood for this test. Even a one-point pair of matching oriented Taylor germs for a motion other than $I,R$ is disallowed under the quantitative hypotheses of B.

## 6. What changes for the two-circle torus

In the torus template let $\Gamma_1,\Gamma_2$ be the two simple closed curves in the plane $\Pi=\{y=0\}$, in $x>0$ and $x<0$ respectively. Their arclength centroids are $(a,0,b),(-a,0,b)$ with $a>0$, and they are interchanged by $R$. The two exposed annuli lie strictly in the opposite open half-spaces of $\Pi$. Write
\[
                  M_y(x,y,z)=(x,-y,z),\qquad
                  M_z(x,y,z)=(x,y,2b-z).
\]

**Torus restriction.** Every isometry of the outer envelope belongs to
\[
                    \{I,R\}\{I,M_y,M_z,M_yM_z\}.                           \tag{S5}
\]
For a matched torus with an orthogonal seam and twist not identically zero on $\Gamma_1$, $M_y$ is impossible and therefore at most one of $M_z,M_yM_z$ can occur. If an additional symmetry does occur and all twist zeros are finite order, the four-field restriction below holds. The argument of Theorem A that used a fixed pole on the **same** circle does not apply here.

For (S5) any isometry permutes the two seams, preserves their common plane, and after composing with $R$ if necessary fixes the two arclength centroids individually. It then fixes the $x$ direction and preserves the plane and its perpendicular, leaving just the listed signs of $y$ and $z-b$. The reflection $M_y$ would fix the whole first circle pointwise and exchange the faces by their half-spaces, forcing $\omega=-\omega$ as in §4.

There is also a **point-jet version of (S5)** with no rate assumptions along the rest of either circle. Let a tested motion $J$ preserve $\Pi$. Suppose at one seam point it takes the oriented jet of one full wall to that of a corresponding wall at another seam point, takes the outward normal of the other wall to the other normal, and the crossing is perpendicular there. Require (T2) at $q=1$ only on the two *other* walls at the point and image point. Then under matching, §5.1 gives exact agreement on an open portion of the corresponding exposed annuli. Since the motion preserves $\Pi$, no interior point of either annulus can map to an omitted rim. The analytic open-and-closed argument extends equality to the whole annulus and the inverse gives surjectivity. Thus the motion maps the two boundary circles as a set to themselves. The centroid argument now gives (S5). Every listed motion commutes with $R$, so equality of the other exposed annulus follows by rotation. The outer envelope is preserved. This version requires only one full graph jet, not both, and permits interchange of the labels at the image.

**Four fields and the two parities.** After composing with $R$ choose the additional motion $J=M_z$ or $M_yM_z$ preserving $\Gamma_1$. Assume the finite-order twist hypotheses on that circle. On $E$ the real and imaginary parts of $U$ and $U\circ J$ are four independent real solutions. In fact a real relation would give $\Re(a_0 U+b_0 U\circ J)=0$. By the end expansion, the real part of the plane combination $a_0 e^{ikz}+b_0 e^{ik(2b-z)}$ vanishes identically. For instance send the horizontal coordinate to infinity for each fixed $z$. The remaining outgoing combination has zero real part and so is also incoming by conjugation. Its far field is zero by the two expansions, hence the outgoing combination is zero by Rellich. The plane combination itself would then have zero trace on the whole outer wall, impossible for nonzero coefficients since the wall heights contain an interval. This proves independence.

Consequently each $J$ parity has two independent real solutions, the two parts of $U\pm U\circ J$. Within each parity choose a basis of distinct least transverse degrees along $\Gamma_1$ by subtracting a multiple to cancel a common leading coefficient if necessary, using §2 on this circle. It suffices to subtract once, since the first coefficient line has dimension one and a nonzero combination cannot be flat at any point. The action of $J$ reverses arclength along this circle, as it preserves the planar curve and acts on its plane by a reflection not fixing it pointwise. At a fixed point use (S2).

* For $J=M_z$ the normals are individually preserved, $\omega$ is odd there and $h$ is odd. Two leading degrees in the same residue modulo four give the same coefficient parity by (S2). Two degrees differing by two modulo four give opposite coefficient parities, by cross-multiplying with the now odd numerators $2\ell+h$ modulo four.
* For $J=M_yM_z$ the normals are exchanged, $h$ is even, possibly zero. The coefficient parities are the same by (S2) or regularity, and the sign of the exchanged normal factor is $-(-1)^{m/2}$.

Thus the two degrees in each parity differ by a multiple of four, and the two parities use opposite even residue classes. In particular these four real **actual outer-field** combinations have a basis with degrees at least $2,6$ in one parity and $4,8$ in the other. This is a local jet restriction on a matched torus carrying the additional symmetry. It does not assert four eigenfunctions in the original difference room when only the envelope is symmetric. A reflected field might have a different hidden wall. If the motion also preserves the full pair up to exchange, the reflected physical matching exists at the opposite plane direction by that geometry. Then the four genuine combinations do extend into the corresponding room and are independent there by unique continuation back into $E$ through the appropriate own fluid. The latter assertion requires that extra whole-pair hypothesis.

## 7. Limitations

Theorem A is specific to a connected seam with the incident half-turn fixing its poles. The finite-order twist hypothesis cannot be dropped from the leading-line proof simply by continuity. An equation singular at a flat zero of its leading coefficient can have smooth branches supported on only one side. Nor does the proof exclude the entirely untwisted case. The formal comparison in B uses the rate at the points where it is reapplied, and makes no automatic assertion about arbitrary smooth graphs. The only incident used for the contradiction is the original unit plane. Replacing the end term by a mixed wave invariant under a larger group can invalidate the end comparison in §§3–4.
