# Rotational starting geometry with its fourth chamber row already balanced

## B1. Purpose

In the scaled chamber coordinates of F1, $p=-u$, $q=a$, let $c_Q,d_Q$ denote the two coefficients in (G.7). We strengthen the *starting* geometry of F, before its subsequent paired deformations, so that
$$
                   c_Q=1+i\cos\theta,\qquad d_Q=0.                \tag{B.1}
$$
The outer estimate $c_E=1+i\cos\theta+O(b)$, the full rotational triplet at one and the uniform estimates of F will still hold. There are new fixed positive length ratios in this geometry. They are chosen before $b$ and the final axial tube radius $\eta$, with constants allowed to depend on the new fixed ratios.

The idea is to open a short annular passage in the central crescent. The region near the seam, on an additional scale $\varepsilon$, approaches a rounded quarter disk with access through a small arc at its bisector. Positivity of the two meridian factors from F4 makes the normalized corner data close to those of the Poisson kernel at that arc. Two fixed rotational deformations tune the fourth coefficient at the two different effective potentials. We give the details because a common scalar tuning of the two angular orders would not suffice.

## B2. An invertible two-by-two derivative on a quarter disk

Use planar coordinates $(P,Q)$, $P+iQ=\varrho e^{i\varphi}$, and the unit quarter disk
$$
                D_0=\{0<\varrho<1,\ 0<\varphi<\pi/2\}.
$$
The distinguished point $P_*$ is on the unit arc at $\varphi_*=\pi/4$. For a constant potential $\lambda$ close to zero let $K_\lambda$ be the Dirichlet Poisson kernel of $\Delta+\lambda$ for a unit boundary point mass at $P_*$. Near the vertex the solution has coefficients $c,d$ in
$$
       c\varrho^2\sin(2\varphi)
         +\varrho^4\left(-\lambda c\,\sin(2\varphi)/12+
                                             d\sin(4\varphi)\right)+\cdots.
$$
Here $c>0$ and $d=0$ by symmetry and separation. For a wall displacement at the arc away from $P_*$ write $\mathcal D=d/c$ for the changed ratio.

For a smooth outward normal speed $f$ supported on the interior of the arc away from $P_*$, the variation of $\mathcal D$ is
$$
          D_f\mathcal D(\lambda)
            =-a(\lambda)\int_0^{\pi/2}
                   f(\varphi)\,\sin(4\varphi)\,
                              \partial_\varrho K_\lambda(1,\varphi)\,d\varphi ,
                                                                    \tag{B.2}
$$
where $a(\lambda)$ is analytic and nonzero near zero. In fact the differentiated solution has Dirichlet data $-f\partial_\varrho K_\lambda$ and no variation of the point source, as is shown also by the cutoff construction in B3. For boundary data on the circular arc the fourth coefficient is obtained by projection onto $\sin(4\varphi)$ and multiplication by the leading coefficient of the regular radial order-four solution normalized to one at radius one. The latter factor equals one at $\lambda=0$. The denominator $c$ is nonzero and $d=0$, proving the formula.

The two densities for the value and first $\lambda$ derivative of (B.2) are independent even on the one side of the bisector. To check this, use the angular sine expansion for the Dirichlet data on the arc. For $l=2,4,\ldots$ the radial solution normalized at one has expansion at $\lambda=0$
$$
       \varrho^l\left[1+\lambda(1-\varrho^2)/(4(l+1))+O(\lambda^2)\right]
$$
by substitution in the radial equation. Hence at zero potential the two kernels $\partial_\varrho K_\lambda$ and $\partial_\lambda\partial_\varrho K_\lambda$ on the arc have sine series with respective coefficients
$$
              \frac4\pi \sin(l\varphi_*)\,l,\qquad
               -\frac4\pi\frac{\sin(l\varphi_*)}{2(l+1)} .
$$
These expressions hold distributionally by testing on smooth data supported inside the arc, or by radial limits and separation. Away from the pole they are ordinary smooth kernels by local boundary regularity. Their singularities at $\varphi_*$ are different. For clarity use the product-to-sum identity for the two sines and put $l=2j$. The leading part of the first series there is a nonzero multiple of $\sum_{j\ge1}j\cos(2j(\varphi-\varphi_*))$ in the Abel sense, equal away from zero to $-1/(4\sin^2(\varphi-\varphi_*))$ by the differentiated geometric series. The second has a nonzero logarithmic leading term since replacing $1/(2j+1)$ by $1/(2j)$ costs a bounded remainder and $\sum_{j\ge1}\cos(2jx)/j=-\log(2|\sin x|)$. The terms at $\varphi+\varphi_*$ stay bounded near $\varphi_*$. Thus the two kernels are independent on a punctured interval adjoining the bisector. The common factor $\sin(4\varphi)$ is nonzero there. The derivative of $a$ adds only a multiple of the first density.

Choose two fixed smooth arc speeds $f_1,f_2$ supported in this interval, away from its endpoints, for which these two rows are independent. Let $\xi=(\xi_1,\xi_2)$ denote the two small wall parameters on the arc. Then the map
$$
             \xi\longmapsto
          \big(\mathcal D(\xi,0),\ \partial_\lambda\mathcal D(\xi,0)\big)
                                                                    \tag{B.3}
$$
vanishes at zero and has invertible derivative there.

## B3. Kernel stability, rounding and two angular potentials

Here are the facts about kernels and changes of domain used below. All the planar domains have two right-angle arms at the origin, smooth near the distinguished point, and keep the same circular arc near that point. All are in a fixed bounded set. Consider a smooth real potential $V$ small in supremum norm so the Dirichlet energy minus potential is coercive by the enclosing-set Poincaré bound. Near an interior point $Y$ of the unchanged arc use a smooth localized version $K^0$ of
$$
                        \frac{1-|X|^2}{2\pi |X-Y|^2}
$$
in the unit disk, with the cutoff equal to one in a neighborhood of $Y$ and supported in the circular patch. The interior function $(-\Delta-V)K^0$ is in $L^p$ for $1<p<2$ since its only singular part there is $-V K^0$. It defines an $H^{-1}$ input by two-dimensional Sobolev embedding. Subtract its zero-boundary inverse from $K^0$ to obtain $K_V(\cdot,Y)$. For any compactly supported smooth interior test $f$, the zero-boundary solution $w_f$ of $(-\Delta-V)w_f=f$ satisfies
$$
                       \int K_V(\cdot,Y) f=-\partial_\nu w_f(Y).
$$
Indeed integrate the cutoff disk kernel against $-\Delta w_f$ using the disk Poisson identity applied to the product of $w_f$ and the cutoff. The cutoff commutator and potential terms are precisely the interior forcing subtracted above. This proves the representation and its normalization. Positivity follows by the weak maximum principle and the boundary point lemma for $w_f$ when $f\ge0$ is nonzero, and interior positivity by the strong maximum principle. In particular $c[K_V]>0$ in the vertex charts here by the corner barrier of F4.

These kernels depend continuously on $Y$ on a smaller fixed arc in $H^1$ near the vertex, since their displayed singular parts and interior forcings vary continuously in $L^p$ and they vanish away from their patch before applying the inverse. Varying the potential in smooth bounded families and varying the domains smoothly by charts equal to the identity near the pole gives the same continuity, including first potential derivatives and the first and mixed shape derivatives in the smooth controls of B2. This follows by differentiating the pulled-back coercive form and forcing. Near the corner the coefficients and their derivatives then converge by the local quadrant expansion of E as adapted in F1. For clarity, a differentiating parameter can first be complexified in a small chart neighborhood of a fixed smooth domain. The energy estimates on the inverse and the extraction bounds are uniform there, so Cauchy estimates give convergence also for derivatives under locally uniform convergence in the parameter. Equivalently the linear strip recurrence may be differentiated on the fixed chart. Here the coefficient $d$ is always taken with the free $\sin(4\varphi)$ convention of (G.7).

Round the two arc endpoints of the quarter disk symmetrically on successively smaller neighborhoods, inward, keeping the selected speeds and a neighborhood of the pole unchanged. A smooth bend in endpoint charts, tangent to the original curves at its two ends, suffices. The map (B.3) at the symmetric center still vanishes by the exchange of $P,Q$. Its derivative matrix converges to that of B2. To check convergence on these changing domains, use the localized kernel subtraction just described. For the subtracted zero-trace solve, extend by zero into the quarter disk. Energy bounds, compactness and testing on compact interiors give the unique limiting solve, and convergence of energies gives strong $H^1$. The same argument applies to the differentiated solves since shape changes are supported on fixed patches and potentials and their derivatives are bounded. For example use the fixed small control diffeomorphisms on the original planes and their pullbacks, with the shapes unaltered near the rounded corners. The differentiated forcing consists of derivatives of forms on already converging solutions, plus the differentiated kernel forcing, hence converges in the dual norm. The unchanged vertex then gives convergence of the extracted coefficients. Thus fix a symmetric rounding for which the derivative is still invertible. It can be chosen so that the two sides of the resulting meridian are graphs over $S=(P+Q)/\sqrt2$ off the pole. In the transverse coordinate $T'=(Q-P)/\sqrt2$ the original sides are the two signs of $\min(S,\sqrt{1-S^2})$. Round the bends of these graphs while preserving single-valuedness. The two controls avoid the pole and retain this property when small.

Now place this rounded domain with its controls at the local rim scale
$$
                   p=\varepsilon P,\qquad q=\varepsilon Q .
$$
Near the vertex make the two walls exactly $q=h(-p)$ and $p=-h(q)$ with the five-jet polynomial of F1 used as $h$ on both sides of zero. Use a fixed cutoff in the small variables $P,Q$ on the straight parts of the arms, with both changes $O(\varepsilon^2)$ in any fixed smooth norm. The resulting meridian still has the two graphs in $S$ just described. By (F.1), the two angular sectors $i=0,1$ in this cell use the potentials
$$
          V_i=\varepsilon^2\left(b^2+
                    \frac{1/4-i^2}{(1+\varepsilon T')^2}\right).
$$
In computing the corner ratios $\mathcal D_i$ of the two corresponding kernels at $P_*$ the degree-four basis includes the graph correction in (G.7) with its scaled coefficient. In particular the ratio for these scaled variables equals $\varepsilon^2$ times the ratio in $(p,q)$.

Uniformly for $\xi$ in a sufficiently small compact ball and $b$ in a bounded small interval, we have
$$
       \left(\mathcal D_0,\,
                   \frac{\mathcal D_0-\mathcal D_1}{\varepsilon^2}\right)
            \longrightarrow
       \left(\mathcal D(\xi,0),\,\partial_\lambda\mathcal D(\xi,0)\right)
                   \quad(\varepsilon\downarrow0)                 \tag{B.4}
$$
on the fixed rounded reference. Indeed both sectors have the same varied shape. Integrate the derivative of the coefficient ratio in the potential along the segment from $V_1$ to $V_0$ and use
$(V_0-V_1)/\varepsilon^2=(1+\varepsilon T')^{-2}\to1$.
The convergences and derivative continuities follow from the coercive inverse and the corner estimates above. In particular no division by a small error from changing the domain is used.

## B4. A positive real connecting passage and the physical tuning

In normalized coordinates $(S,T')$ open an arc of size $O(\ell)$ about $P_*=(1,0)$ on the outer boundary of the cell, leading to a straight narrow passage $|T'|<\ell$ in the increasing $S$ direction. Here $\ell>0$ is small, unrelated to the moment tests of F5. For example flatten the circular arc by translating $S$ by $1-\sqrt{1-(T')^2}$, attach a smooth outward quarter bend on scale $\ell$ at each side of the passage, and undo the translation. The bend enlarges the chamber outward. The original open cell lies inside the new chamber, and its boundary agrees with that of the chamber except on the opened arc. The two perturbed branches remain graphs over $S$: on the upper branch the flattened $S$ increases as $T'$ decreases through the bend, and undoing the translation only increases $S$ further as $T'$ approaches zero. On the straight part $T'$ is constant. The lower branch has the reflected property at the passage.

At $S$ between $2$ and $4$ join the two sides smoothly to the old rotational central crescent of F2, which in these coordinates already has upper and lower graphs $T'=\pm S+O(\varepsilon^2)$ on that interval. This can be done by a smooth cutoff between the two respective pairs of graphs, keeping strict ordering. The physical meridian radius there is $R_c=1+\varepsilon T'$ and $-X=\varepsilon S$. Thus the passage is annular around the $x$-axis. It does not introduce a boundary crossing or another fluid component. Indeed near the seam the upper graph is the exposed negative-side wall and the lower graph the buried one. Prescribe these graphs for negative $x$, and use their reflections for the corresponding positive-side walls. The two pieces of the single $A$-wall join by the chosen five-jet polynomial on a full smaller neighborhood. At each nonzero axial location in the modified region the two ordered radii are positive, with the same strict ordering as before. The modification is supported over a small axial interval in the old graph chart. It preserves the two solid cores, the connected meridian of the chamber, the topological ball property of the two materials and union, and the same visible seam. In particular the modification can be interpolated with the old radii while preserving ordering and the transverse first jet.

For each such positive-width assembly restore the exact rotational triplet by the two end controls of F2. The central change leaves all its arguments valid: the central piece is still contained in a ball of radius $O(b)$, the limiting triplet is on the same negative sphere, and the convergences follow by the same compactness proof. Use the small root of the contraction in F2, so the chosen parameters and the normalized real meridian modes depend continuously on $\xi$. The isolated one-dimensional radial sectors can be oriented by the same limiting signs. The lifted positivity in the entire downstream part used in F4 is unchanged, since the cap cut is fixed and the downstream volume still tends to zero with the small parameters. These statements hold uniformly for $\xi$ in the fixed small compact ball. For example any sequence failing the required convergence as $\eta\to0$ at fixed $b$ has a subsequence with $\xi$ converging, and the same limiting spherical mode and control argument then applies.

Restrict each positive meridian factor, conjugated by $\sqrt{R_c}$, to the original unopened cell. It solves $(\Delta+V_i)w=0$ there with zero traces except on the small opened arc, where the real boundary values are nonnegative and positive on an open subarc. Its corner ratio is a positive weighted average of the ratios of the kernels with poles on that arc. To justify the assertion, test with arbitrary smooth compactly supported interior functions. Integration against their zero-boundary inverse gives the representation as an integral of $K_{V_i}(\cdot,Y)$ times the trace in boundary measure by the identity of B3. The inverse is smooth near the arc, so this argument only uses a lifting there and zero traces elsewhere. On the vertex neighborhood the representation is also an energy-space integral by the uniform kernel bounds, and both corner coefficients pass through it by linearity and continuity. Divide by the positive leading coefficient. The weights are the product of the trace with the positive kernel leading coefficient. Consequently the true ratio differs from $\mathcal D_i$ for the centered pole by $o(1)$ as $\ell\downarrow0$, uniformly for the indicated parameters at fixed $\varepsilon$. This comparison needs no lower bound on the data escaping through the passage.

Fix the small parameter ball for (B.3) on the rounded reference so that subtracting the image times the inverse derivative at zero maps it into the concentric ball of half its radius. This is possible since the value at zero is zero and the derivative is invertible. The same map built with any sufficiently uniform approximation maps the closed original ball into itself, giving a zero by Brouwer's theorem. First fix $\varepsilon>0$ sufficiently small in (B.4), then $\ell>0$ sufficiently small for the normalized ratios of the actual modes to make the divided pair in (B.4) such an approximation. The factor $\varepsilon^{-2}$ is now just a fixed number. For each sufficiently small $b$ and then sufficiently small $\eta$ this gives a $\xi$ for which both actual fourth coefficients vanish. There is no need to differentiate the small passage transmission with respect to $\xi$.

For these fixed $\varepsilon,\ell$ all uniform arguments in F apply on the compact family of central shapes. In particular the scaled central domains are smooth away from the seam with fixed local charts and depend smoothly on $b^2$ with a uniform $O(b^2)$ change from their static shapes. The isolated static monopole and first angular response have strictly positive leading coefficients by the maximum principle and the sector barrier of O2, uniformly by compactness. Neither argument requires star-shapedness. The background at the origin from the remote pair alone has not changed. Take the normalizing $T_b$ of F for each such isolated shape, held fixed after its selection. The return estimate and normalized inverse proof of F3 are uniform in these parameters. The Harnack chain of F4 within the central piece may use constants depending on the fixed two small cell parameters but is uniform in the remaining compact family. The required central collar in F can be restricted to lie strictly inside the new polynomial vertex chart. The axial tube away from this chart and the four end controls are unchanged. Thus all estimates of F with fixed finite norms are available, with uniform constants chosen before $b,\eta$, and (B.1) holds exactly. This proves the balanced prototype.
