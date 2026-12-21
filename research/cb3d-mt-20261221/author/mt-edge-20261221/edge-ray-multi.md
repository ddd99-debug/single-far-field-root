# One spherical receiver geometry for finitely many lines through one wall point

This is a geometric construction for the exact spherical continuation in edge-ray-reflection.md. It supplies a finite collection of contact charts, the supported receiver and plate positions, and a one-sided departure from the symmetric position. It does not assert solvability of the physical trace equations.

## 1. Coordinates at a common vertex

Take the vertex $P=0$, $M=\{x=0\}$, oriented orthonormal directions $n,n^\perp$ in this plane and a finite nonempty set of distinct
$$
 e_i=\cos\theta_i\,n+\sin\theta_i\,n^\perp,\qquad
               0<\theta_i\le\pi/12 .
$$
Write $B_i=n\cdot e_i$. The sphere has radius one and center
$$
 O_\varepsilon=-n_\varepsilon,\qquad
 n_\varepsilon=n\cos\varepsilon+e_x\sin\varepsilon,\qquad
                     \varepsilon=\eta^2\ge0 .
$$
The two intersections with the line through $e_i$ are $0$ and $-2B_i\cos\varepsilon\, e_i$. The two mirrored core patches are transverse at the origin for a sufficiently small nonzero $\varepsilon$. The pair of normal directions there is $n\cos\varepsilon\pm e_x\sin\varepsilon$.

For $X\ne0$ with orthogonal plane projection $X_M$, put
$$
 u=|X|^{-2},\qquad w=(X_M+n\cos\varepsilon)u,\qquad
 v_i=e_i\cdot w,\qquad x_*=(x+\sin\varepsilon)u.
$$
A meridian measurement about $e_i$ uses exactly the two coordinates $(u,v_i)$, since the axial coordinate is $t_i=v_i/u-B_i\cos\varepsilon$ and $\rho_i^2=1/u-t_i^2$. The chart is regular when $u>0,\rho_i>0$. For points of sign $\sigma=\pm1$ in $x$, one has
$$
 x=\sigma\sqrt{\Delta_\varepsilon}/u,\qquad
 \Delta_\varepsilon=u-|w-u\cos\varepsilon\, n|^2 .
$$
At fixed primary meridian position the free coordinate $w\cdot e_i^\perp$, for a unit vector $e_i^\perp$ in the mirror plane perpendicular to $e_i$, is a regular azimuthal variable whenever $x\ne0$.

Let $\mathcal I_\varepsilon$ be inversion in the sphere, $q=|X-O_\varepsilon|^{-2}$. Under inversion $u'=u/q$, $w'=w$ and
$$
             u'=1+2\cos\varepsilon\,n\cdot w
                    +2\sin\varepsilon\, x_*-u . \tag{M1}
$$
Indeed $|O_\varepsilon|=1$ gives $|\mathcal I_\varepsilon X|^2=q|X|^2$ and $\mathcal I_\varepsilon X-O_\varepsilon=q(X-O_\varepsilon)$. At $\varepsilon=0$ the affine coordinates $(U,w)$ defined by
$$
 U=u-\tfrac12-n\cdot w
$$
make inversion the reflection $J(U,w)=(-U,w)$, and the exterior of the core corresponds to $U<0$. The two affine projections we will use are
$$
 P_i^+(U,w)=(\tfrac12+n\cdot w+U,v_i),\qquad
 P_i^-(U,w)=(\tfrac12+n\cdot w-U,v_i).
$$
At a physical exterior point these are respectively its direct and its inverse meridian projections. All the convex geometry in §§2–5 is at $\varepsilon=0$.

## 2. A strictly convex body containing all the image paths

Write $w_n=n\cdot w$ and use the compact body
$$
 \mathcal K_\mu=\left\{U^2+|w|^2+
       \mu\left(\frac{uu'}{u+u'}\right)^2\le\tfrac14+w_n\right\},
 \qquad u=\tfrac12+w_n+U,\quad u'=\tfrac12+w_n-U . \tag{M2}
$$
Here $\mu>0$ will be sufficiently small and fixed. At zero it is the Euclidean ball of center $(0,n/2)$ and radius $1/\sqrt2$ in these coordinates. The displayed denominator is bounded below by $2-\sqrt2$ on that ball, and we take (M2) there. The left minus right side has positive definite Hessian there for small $\mu$ and a regular zero surface, by the unperturbed quadratic and compactness. Consequently the body is smooth and strictly convex with positive principal curvatures. It is $J$-invariant. Also
$$
       \Delta_0=uu'-|w|^2\ge w_n^2+
                     \mu(uu'/(u+u'))^2 .
$$
Thus $u,u'>0$ and $\Delta_0>0$ except for the two points $(U,w)=(\pm1/2,0)$, where respectively $u'=0$ or $u=0$. They are the core center and the compactified infinity in the direct chart. In particular all other lifts have two real branches off the mirror. The sign of the $U$ component of the outward normal is that of $U$ by evenness and strict convexity.

For an inverse point $Y$ strictly inside the sphere, use $(u,w)$ to denote its own coordinates, so $u>u'$ now, and let $q=|Y-O_0|^2=u'/u<1$. On the straight segment $Y_\lambda=O_0+\lambda(Y-O_0)$ the normalized quantity
$$
 \frac{\Delta_0-w_n^2}{uu'}
 =\frac{x(Y)^2-[(Y+n)\cdot n]^2}{|Y+n|^2}
$$
is constant for $0<\lambda\le1$. The required lower bound from (M2) is $\mu q/(1+q)^2$ and on the segment the argument is $\lambda^2 q$. The lower bound strictly decreases toward the center. Therefore if $Y$ is in the represented body away from the two exceptional points, the open segment is strictly inside (M2). When it starts at a boundary point with $q<1$, its inward derivative at $\lambda=1$ has a strictly positive normal margin. The same strict interior conclusion for $0<\lambda<1$ holds when $q=1$, without a claim about that derivative.


Let $S_i=P_i^+\mathcal K_\mu=P_i^-\mathcal K_\mu$. Each is a compact smooth strictly convex planar disk with positive curvature. For example parametrize the boundary by the outward dual unit direction, lift that direction by the linear transpose of $P_i^+$, and take the unique support point. The positive curvature of the original surface gives strict positivity of the derivative in the projected tangent direction by the positive definite inverse second form. All points of a projected disk represent $\rho_i>0$ when $u>0$. This follows by lifting, since $x\ne0$ away from the exceptional points and the center is off every line. The center projection $(1,0)$ is strictly interior to every $S_i$: at the center lift the normal is proportional to $(1,-n)$ in $(U,w)$, which is not a direct lifted covector $(\alpha,\alpha n+b e_i)$ since $e_i$ is not parallel to $n$.

## 3. Common faces and the connecting component

The two-dimensional planes of lifted covectors are
$$
       H_i^\pm=\{(\pm\alpha,\alpha n+b e_i):\alpha,b\in\mathbb R\}.
$$
They are pairwise distinct. The following is the full list of coincidences of a supporting normal on their unit circles.

1. Two direct projections meet only at the two radial normals for the coordinate $u$, and the reflected projections at their $J$ images. All direct labels share each such radial normal when there is more than one direction.
2. The two projections of the same axis meet at the two normals $(0,\pm e_i)$.
3. A direct $i$ and inverse $j$ with $i\ne j$ meet on one line through the origin, giving two unit normals with
$$
                    2\alpha n=b_j e_j-b_i e_i .
$$
All three coefficients are nonzero for these intersections. No third plane contains either normal: it would share a same-sign radial normal, excluded by the nonzero coefficients.

Include the two radial normals for each sign even for a single direction. Take the resulting finite set $\mathcal A$ of unit normals, closed under $J$. For $a\in\mathcal A$ let $h(a)=\max_{\mathcal K_\mu} a\cdot z$, with $z=(U,w)$. Use the inequalities
$$
                   a\cdot z\le h(a)-\epsilon_a . \tag{M3}
$$
The depths are sufficiently small and positive, equal for $a$ and $Ja$. For the normal cutting off $u=0$, take the depth that gives $u\ge1/(8L^2)$ with $L$ large, and also its $J$ counterpart. All other depths can be fixed before this large $L$. Whenever $a\in H_i^\pm$, (M3) defines a cutting line and half-plane in the corresponding projection. Use those cuts on each $S_i$, which gives the same planar disk with cuts for either sign by $J$-symmetry. Denote it by $S_i^c$. Take all cut caps sufficiently small that the closed portions of $\mathcal K_\mu$ removed by different normals, including their faces, are pairwise disjoint. This is possible by finite distinctness of the unique supporting points. The cuts in each planar projection are likewise disjoint. All center projections stay strictly interior.


The image paths of §2 for points in the cut body remain within all direct projected cuts, with strict inequalities on their open segments. Here is the compactness argument including possible limiting points. At a boundary support point with $U>0$ other than the center, the inward normal derivative from §2 is strict. In a whole neighborhood of that point and for $\lambda$ near 1 the derivative of $a\cdot z(Y_\lambda)$ with respect to $\lambda$ stays positive. The other portions of the segments stay below the support maximum by a fixed margin, by compactness and the strict interior assertion of §2. For this compactness one can use all the lifts with $U\ge0$, on which $u$ is bounded away from zero. The only exceptional lift in this set is the center, whose segment is constant. It is strictly below every *direct* support maximum under discussion by §2. A support point with $U<0$ cannot occur on these paths, by separation from the compact set $U\ge0$. At the remaining direct normals, $(0,\pm e_i)$, the cuts bound $v_i$ from above and below by constants strictly on the respective sides of zero. In fact for $\mu=0$ its extrema are $B_i/2\pm1/\sqrt2$, and the property persists. Along the segment
$$
   v_i(Y_\lambda)=
   \frac{\lambda|Y|^2}{1-2\lambda n\cdot(Y+n)+\lambda^2q}\ v_i(Y).
$$
The multiplier increases from zero to one with derivative
$|Y|^2(1-\lambda^2 q)/|Y_\lambda|^4$.
Thus these cuts hold too, with strict inward derivative at a contact whenever $q<1$. This proves the asserted path statement for sufficiently small depths. It concerns the direct cuts of the path, not a further reflection of the whole path. The same proof gives strict first-order clearance at the image endpoint whenever a projected face is active and $q<1$.

The interior of the cut body with $U<0$ is convex in $z$ and hence connects all its physical lifts on a fixed sign branch in the strict admissible region
$$
 \Omega=\{X: |X-O_0|>1,\ X\in\bigcap_i T_i,\
                [O_0,\mathcal I_0 X]\subset\bigcap_i T_i\},
$$
where for now $T_i$ is the open rotation about $e_i$ of the interior of $S_i^c$ in its meridian coordinates. Only finitely many compact paths will be retained for the final smooth sections. Both branches approach the core near $(U,w)=(0,0)$, an interior point of the cut body whose extensions from the two sides of the core here have strict projected margins. These positions permit separate attachment disks on opposite sides of the mirror.


There is one common component of $\Omega$ containing the two branches just used. For this check first put $\mu=0$ in (M2) and take $Y=-n+\lambda n^\perp$ for $0\le\lambda\le1$ and slightly beyond $1$. Then
$$
 u=(1+\lambda^2)^{-1},\qquad w=\lambda u n^\perp,\qquad U=u-1/2 .
$$
These positions lie on the unperturbed ball boundary in $z$. Its outward normal is $(2U,-n+2\lambda u n^\perp)$. A direct support direction would require $b e_i=-2u n+2\lambda u n^\perp$, impossible by the signs of the two components and $\theta_i>0$. Thus the direct projections are strictly interior along the compact curve, including the center. Fix some $\lambda_0>1$ sufficiently close to one. At this fixed radius about $O_0$, rotate $\lambda_0 n^\perp$ toward $\pm\lambda_0 e_x$ through the two quarter circles. The remaining direct projections and the full segments of the image points stay strictly interior: for $\mu=0$ the ball inequality is strict whenever the $x$ component of $Y+n$ is nonzero on these rotated rays, and at zero component we have the preceding check. This includes the images at radius $1/\lambda_0$ and all their radii down to zero. By compactness the strict projection inequalities persist for $\mu$ sufficiently small and all sufficiently small cuts. The two ends of the quarter circles are themselves strictly in the cut body with $U<0$. They provide an interior connection across the mirror. Choose $\mu$ and the cuts with these properties. This establishes a self-reflected component; no claim on other components of $\Omega$ is needed.

## 4. Lifting the planar boundaries and smoothing the cuts

Use the direct or inverse chart for each desired boundary point. Equivalently we first lift a point of $\partial S_i^c$ by $P_i^+$ to $z$, then use it directly if $U<0$ and use its image under $J$ as the exterior source if $U>0$. An active support normal with nonzero $\alpha$ makes the correct alternative uniform in a neighborhood, by the sign rule in §2. Thus direct contacts have $\alpha<0$ and inverse contacts have $\alpha>0$ when $\alpha$ is the first coordinate of the active projected normal on the primary chart. The boundary pieces have the following choices.


* At an uncut smooth point the unique support lift of $S_i$ on $\mathcal K_\mu$ satisfies every other projection constraint strictly. In fact any other active uncut projection would give a shared normal, and those points were removed. For any other cut, the support lift can be close to its cut cap only if the corresponding normal is in $H_i^+$: the compact support curve of $P_i^+$ misses every other supporting point. Take the cut depths small enough to enforce this finite separation. A cut from $H_i^+$ is already included in $S_i^c$.
* At one of the two ends of a new flat chord use the same uncut support lift. In all other projections carrying this same cut, the points are strictly inside their original smooth disks, hence in the relative interiors of their cut faces. Otherwise the uncut normal at the lifted point would be a new common normal arbitrarily close to the cut normal but distinct from it. The finite normal list excludes this when the cuts are small. Off these faces every other constraint is strict.
* Interior points of the chord admit the convex combination of its two endpoint lifts. The strict inequalities persist by convexity, and the lift is strictly inside the smooth body. For a chord at $(0,\pm e_i)$ the sign of $U$ changes along the chord. This is the self-inverse platform. At a zero of $U$ strictly between the ends the lift can be moved slightly in the free variable at fixed $(u,v_i)$ in either direction. This changes $U$ because $n\cdot e_i^\perp\ne0$. The moved points remain in the permitted face and provide **both** alternatives on an open overlap. At the ends of the platform the two distinct uncut normals have nonzero $U$ components: a zero component would correspond to the removed extremizer of $v_i$. Their signs are opposite by reflection. A finite cover therefore gives choices with a fixed positive minimum $|U|$ on the chosen compact arcs.

At all these lifts an entire small open interval of the free angular variable remains admissible. Indeed every active secondary face is either the same affine inequality on the full three-dimensional chart or absent. The primary position is unchanged by the free variation. For the image segment, the strict inward derivative at any active image endpoint follows from §2 or §3. At a primary uncut or chord-end lift, the active uncut image boundary, if present, is supported by its lifted normal and inherits the derivative from (M2). At self-platform interiors use the explicit $v_i$ formula and the choice $q<1$. The open segment and the center are strictly inside all projected restrictions. Compactness away from the endpoint and the derivative margin near it keep this property for nearby lifts satisfying the same projected inequalities. In particular the intervals of angular freedom are literal intervals for the real wall positions, including the variants near the handoff.


Round each corner of each $S_i^c$ from inside in an arbitrarily small neighborhood, leaving nonempty flat subsegments. One may take a smooth maximum of the two local convex outward defining functions using a nonnegative symmetric convolution in their scalar arguments with sufficiently small support. This operation rounds the intersection inward and agrees exactly with the relevant constraint away from the corner on the new boundary. The gradient is a convex combination of the previous outward gradients and cannot vanish there. The resulting disks, now denoted by $D_i$, are smooth, and we redefine $T_i,\Omega$ using their interiors. The smoothings can be made without losing any of the lifts:
 
1. At any old corner the accompanying points of other projections are in the interiors of their own flat faces or strictly within their disks. Hence the other smoothings are absent in that neighborhood. Use the same local section of the angular coordinate on the new rounded arc. The common affine constraint still holds, with nonnegative inward primary gap through the transition.
2. If the endpoint of the image segment sees the smoothed corner, its inward derivative was strict against both original normals, hence remains so against the convex combination. At other contacts a secondary flat face can be met only in its relative interior. Segment points away from the contact are strictly inside the disks. These statements persist on smaller open neighborhoods as above. They give the result by a finite cover of the old boundary including the corner neighborhoods.
3. Each local contact lift can be connected from its interior side to the self-reflected component of §3. Before smoothing, move the lifted point in the cut face or on the smooth support toward an interior point of the cut body on the same branch. All active normals give a strict inward derivative along this direction. Use a short initial segment within the neighborhood where only those constraints matter, followed by a path in the interior. For a small change of the angular lift and for a rounded corner this same argument applies by the common strict direction, with the far end of the short initial segment kept interior to the cut body. The further finitely many compact connecting paths, including the bridge and core approaches in §3, have positive projection and segment margins and survive sufficiently small inward roundings.

On an active chart use $s$ for primary meridian arclength, $z'$ for an angular increment and $y$ for signed primary normal distance positive outward. For an image chart these coordinates are pulled back by sphere inversion. In a common-facet neighborhood the secondary inequality is exactly the corresponding affine supporting inequality on the primary coordinates at $\varepsilon=0$. It is independent of the free angle. The secondary meridian parameter varies with nonzero derivative in $z'$ at fixed $(s,y)$. For a different axis this uses $\partial_{w\cdot e_i^\perp}v_j=e_j\cdot e_i^\perp\ne0$ and the fact that the tangential derivative lies along the shared face. For the self-inverse axis the variable coordinate is $u'$ with derivative $2n\cdot e_i^\perp\ne0$. At an endpoint transition the same statement is read in a continued coordinate along the flat face. Thus the secondary surface is locally a graph $y=B(s)\ge0$ wherever it can touch, with strict transverse angular change of the secondary parameter. At points where no secondary surface can touch the separation is a fixed margin on smaller compact charts.

## 5. Disjoint short tracks and multiplicity

We detail how to retain as many independent angular positions as any prescribed finite number. Work first on the positive physical branch and use its mirror at the symmetric base. In the local sections of §4 the free coordinate may be taken to be $w\cdot e_i^\perp$ of the **primary** position. It has the same value on the physical point and its image by (M1). In an open interval of choices one can use constants, or affine functions of a local linear meridian parameter. Make the charts small enough that on every flat subsegment the latter parameter is a nonconstant affine coordinate along that face. On a curved transition we can use a smooth local parameter agreeing with the linear coordinate where it is flat. Each compact chart needs at most one common-facet neighborhood. A finite open cover of the contour with interior margins suffices.

Take several families of separated choices in these charts. Tracks for the very same primary label and same orientation (direct or virtual) can be taken disjoint: for a fixed axis use constants in the common coordinate $w\cdot e_i^\perp$, chosen pairwise distinct over the finite list. Affine slopes can then be made sufficiently small that their ranges remain disjoint. Different labels or opposite orientations can intersect only along a shared flat face of the original system. In fact in every such case the secondary restriction in the other chart is in the interior of its flat face. Hence any common point of two chosen primary tracks is on the flat portions of both. In the plane of a shared face the two meridian parameters are independent affine coordinates. The independence follows from the derivative in §4. A primary track there can be taken as a straight segment, with slope in these two coordinates chosen generically and arbitrarily close to the constant-choice slope. We may in particular ensure that the direction of every track in a common plane has nonzero projection on every meridian coordinate present there, and that the directions of tracks in that plane for different labels are not parallel. There are only finitely many directions to avoid. The change in the free offset moves the line transversely since it leaves its own primary meridian parameter fixed.

Consequently intersections are finite and transverse. They can be made pairwise distinct, with no endpoint involved, and with distinct abscissas for all cuts made on one projected contour, except for the two sides of a single crossing when these refer to that same contour. Here is a justification of the last generic condition. Vary the offset of each track independently. For two distinct intersecting pairs with a free track in only the first pair, moving that track moves its crossing along the other line of the pair, with nonzero derivative in every participating meridian coordinate. Thus equality of the two relevant projected abscissas has empty interior. If both ends of one crossing project to the same label with opposite contact types, their meridian positions cannot coincide: they have respectively $u$ and $u'$ with $U\ne0$. Coincidences on other portions are absent by the strict projected inequalities. This excludes only finitely many exceptional offset conditions. Mirror crossings give precisely the same cuts and are treated together.

Delete short parameter intervals from both tracks at every crossing. The deletion closures can be disjoint on any one primary contour by the finite separation above. The remaining tracks, including their reflected tracks, are mutually disjoint. Starting with at least two more choices than the desired multiplicity on each local covering interval leaves that multiplicity in the interiors after shrinking. Extra mesh cuts to produce finitely many arbitrarily short pieces can likewise be staggered among the choices, away from the finitely many earlier cuts. Thus the multiplicity can be imposed with open coverage and compact margins. For phase selection one may use triples on the retained tracks, and after the margins are obtained introduce nearby disjoint copies of the compact tracks in their now disjoint neighborhoods before further subdivision. All copies of a contact carrying a specified primary label may take the same sign of $x$ for the eventual active control. The reflected copies are installed too.

The actual short capsules can now be placed using the same local primary coordinates as in §4. Take
$$
                  (1+y/a)^2+(z'/a)^2+\zeta(s)<1
$$
with $a>0$ small and a nonnegative end cutoff $\zeta$ zero on the desired contact interval, rising smoothly above one and crossing one regularly. The closed contact arcs are disjoint with a free open extension for every active support. The capsule boundaries have $y=-A(s,z')z'^2$ at these contacts with $A(s,0)>0$. The secondary graph and common inward normal of §4 put the closures in all permitted projected domains, with strict inequalities off the prescribed contact arc. The near-endpoint transversality of the image paths controls the entire segments. In particular a self-inverse platform gives an inward derivative at a secondary image there, since $v_i$ has fixed nonzero sign at the extremum and the multiplier in §3 has strictly positive derivative at $\lambda=1$ when $q<1$. Away from the endpoint the path inequalities are strict. The capsules touch the boundary of the strict admissible region only in closed arcs, with no complete contact circle or interior cross section.

## 6. Plate access and the tree of connections

The distance $L$ used to place plates affects only the cut at the minimum of $u$ and its reflected cut. An open cap of plate directions around $e_x$ can be chosen small and fixed. For $X=(L+O(1))\omega+O(\sqrt L)$ there, one has
$$
  u=L^{-2}(1+O(L^{-1/2})),\quad
  w=O(L^{-1}),\quad
  \Delta_0-w_n^2=L^{-2}
           [\,\omega_x^2-(\omega\cdot n)^2+O(L^{-1/2})\,] .
$$
This is strictly positive with a fixed coefficient and the right side required in (M2) is $O(\mu L^{-4})$. These plate positions are strictly in the cut body on its physical branch: $u>1/(8L^2)$ and the limiting point $(-1/2,0)$ is strictly separated from all other cap cuts. The reflected plates have identical meridian projections at this stage. Thus any fixed finite mirror-paired array from this cap can be chosen with all the required positions for sufficiently large $L$, first fixing the other cuts and then taking the smooth corner roundings small enough. Ideal shifts in bounded intervals and sufficiently small positive thickenings preserve the margins. The positions near this cap have $d$ not parallel to the mirror normal, as required in the paired-plate argument.

Each lift from §5 has an interior path to the component of §3 on its own sign side. The plate pieces and sufficiently small auxiliary balls chosen in that same open component have the same property. They can all be connected to the central sphere by a tree on each side using one attachment disk per side near $(U,w)=(0,0)$. All initial positive-side paths can be kept in $x>0$ and then reflected. As in edge-ray-base.md §5, paths through existing pieces can be detoured around them. A capsule boundary minus its contact arc is connected and available from the strict interior, and the compact connection portions may be chosen disjoint from all contacts. Take general-position disjoint interiors, distinct attachment disks, thin tubes and then smoothed junctions. No additional material except the prescribed closed arcs and the core is outside $\Omega$. The body is connected, with one smooth embedded connected boundary and connected exterior, since the attachment graph is a tree of ball pieces. On either side the attached surface off the sphere is a disk with only finitely many mutually disjoint closed arcs removed by the strict admissibility condition. Thus removal of these assemblies preserves connection between the available collar and auxiliary points in the component and its mirror. For clarity, a transverse path in the open component meeting an assembly can be detoured from its first to last crossing along a compact path on this punctured disk, then displaced slightly to the fluid side. Compact paths there stay away from the sphere and the closed contact arcs. The construction does not require connectivity of every component of $\Omega$.

## 7. Turning the sphere while keeping every active fold

Keep the **coordinate** disks $D_i$ fixed and use the $(u,v_i)$ meridian map of §1 for each new $\varepsilon$. For fixed finite $L$ they stay away from the axis by compactness. In each primary chart keep the primary meridian and free angular coordinates as the parameters. At a direct chart realize these by the physical branch formula of §1. At an inverse chart realize them at the internal image and invert back about $O_\varepsilon$. These changes are smooth on the small charts with all needed finite derivatives, since the $x$ components and $|U|$ at the unperturbed contacts have positive margins. The physical sign at an inverse contact agrees with the image sign at the base and for small tilts. Apply these local coordinate changes to the entire corresponding capsules. A self-inverse supporting constraint in $v_i$ persists exactly by (M1). Shared same-type radial faces are exact as well, since the coordinate $u$ of the primary location itself is common to every direct projection of that location.

Consider a primary location (exterior or image) at which the secondary contact is in a mixed face for two different axes. Write the primary outward linear form as $\alpha u+b_i v_i$. From §3 the secondary form, with its constant adjusted, is $-\alpha u'+b_j v_j+\alpha$ and $2\alpha n=b_j e_j-b_i e_i$. By (M1) the difference of the secondary form minus the primary form is exactly
$$
   2\alpha(1-\cos\varepsilon)n\cdot w-2\alpha\sin\varepsilon\,x_*
            =-2\alpha\varepsilon\,\sigma\sqrt{\Delta_0}
                      +O(\varepsilon^2). \tag{M4}
$$
The expansion is smooth with all fixed derivatives on these charts. The constants of the supporting inequalities agree in this comparison since the same cut (M3) was used. Choose the **active** branch with $\alpha\sigma>0$. Thus a direct primary contact on a mixed face uses $x<0$, an inverse one $x>0$. The secondary restriction gains a positive margin of order $\varepsilon$ for the entire small closed active chart, including the transition away from the face. On the other side of the mixed pairing the roles interchange: $-\alpha$ is its outward coefficient, so it takes the opposite sign. This prevents the two secondary inequalities from displacing the active primaries in opposite required directions on the same branch. In the contact selection one may simply take the negative branch for every direct primary and the positive branch for every inverse primary, even on the pure faces where that choice is optional. At an overlap of contact types the two choices have independent copies on their respective short arcs.

Move the passive reflected copy of each capsule inward in its primary normal coordinate by $C_0\varepsilon$, with a smooth cutoff equal to one throughout a neighborhood of its contact arc and the nearby regions of possible coincidence. The constant can be taken large and fixed. Indeed at every possible secondary contact the shared supporting inequality has strictly positive outward derivative in the primary normal direction, including on a slightly extended neighborhood of the shared face. The secondary error from the tilt is bounded by $C\varepsilon$ in each such chart. The indicated inward motion dominates that error; outside the neighborhoods there is already fixed clearance. For self and same-type faces the zero-error comparisons need no such movement but allow it. All changes vanish at $\eta=0$ and are smooth functions of $\eta$ by $\varepsilon=\eta^2$. The primary and secondary gaps on active charts, in signed primary collar coordinates, therefore have the following description. In the shared regions the old secondary gap $B(s)\ge0$ persists unchanged for exact affine coincidences if the collar uses the fixed meridian coordinates. In the mixed case the implicit graph is displaced outward by $\eta^2 b(s,z',\eta)$, $b>0$ with bounded fixed derivatives, after shrinking the charts. This follows from (M4) and the positive normal derivative. Using Euclidean meridian normal coordinates instead makes only smooth positive changes to the gap formula. The transverse angular derivatives stay nonzero by continuity. This is the geometric one-sided assertion. No differentiability of a nonlocal integral operator in the square root of a gap is inferred solely from the smooth moving surfaces.

For the radial tails use the uniform strict inward derivatives on the compact contact charts from §4 and positive margins away from the initial endpoint. At the new position every endpoint satisfies all projected inequalities by the preceding argument, so the entire segment stays admissible. In particular a platform in $v_i$ still has the same strict inward multiplier formula using $O_\varepsilon$ and its current $q<1$, because (M1) preserves $w$. The sphere centers remain strictly inside every projected disk. All fixed free pieces and tubes away from the attachment collars have positive margins. The attachment disks move with the sphere, preserving all strict projected margins there. These deformations can be joined by local ambient isotopies, since the charts are disjoint and the changes of the thickened pieces are smooth and small at fixed positive dimensions. Small additional plate shifts on the already free positions are permitted. The two spherical patches and all the other axial sphere intersections remain clear of attachments by the strict separation of the projected disks from their axes. The new body still has the stated legal topology. The self-reflected-component assertion of §3 was needed at the symmetric base, and no global connectivity assertion for the tilted admissibility region is made.

The unbounded projected complements contain the exterior portions of the chosen axes. At this stage the statement is geometric. The returned physical pressure and angular ranks, the effect of the radial tails on the linearized operators, and exact control of the projected readings are separate issues.
