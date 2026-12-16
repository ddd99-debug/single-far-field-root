# NBR43-4. At most two projected links, with a four-copy bounded-cell obstruction at equality

Apply NBR43-3 with the additional condition that there is no open arc of the actual inner wall contained in $L$, e.g. $L\subset K^\circ$. Keep the bipartite path convention (two copies of the pole space). Count distinct **projected analytic germs** in the ordered physical coordinates after putting the first through component first and the second through component second. Multiple chart or color presentations of the same projected analytic germ are not counted again.

There are at most two distinct such links between the two marked through components. In case of two different links the following simultaneous restrictions hold.

1. In the coordinates $x,t$ of the first ordinary mark there are four distinct affine maps $h_0=1_{\rm id},h_1,h_2,h_3$, each of slope $1$ or $-1$. The second ordinary mark in exchanged order is $(h_1(x),h_1(t))$. The two joint links are $(h_i(x),h_i(t))$ for $i=2,3$. The four genuine field determinations satisfy **two independent constant product identities**, with any two of the four determining the other two.
2. Write $D_i=h_i^{-1}D$, $L_i=h_i^{-1}L$. For each argument $x,t$, take its ordinary comparison component $C$ in the intersection of all four $D_i$. Both components are bounded. At every relative boundary point of each $C$, at least three of the $L_i$ meet. Consequently $C$ is already the full corresponding component of $D_i\cap D_j$ for every distinct pair $i,j$.
3. At the terminal center for the first argument precisely the three copies $L_0,L_2,L_3$ occur. For the second argument the three are $L_1,L_2,L_3$.

No assertion that two complements of full continua must have connected intersection is used.

## Proof

In NBR43-3 the relative factors $\theta_a$ take at most two opposite values. To see this with the true weights, use the common horizontal reference $F(s)=\sqrt{s-T}\,W(s,T)$ of NBC41-01 for the cosine part of both types of vertex. A joint relation normalized to input coefficient one has opposite coefficient $\pm i$. Changes of determination at the same ordered arguments only contribute signs, whereas the exchange of $\sqrt{x-y}$ to $\sqrt{y-x}$ contributes $\pm i$. The full half-sum belongs to the regular terms here. Each step of tree normalization therefore contributes a factor of $\pm i$ or its inverse, and the same is true at the final link. The path from one chosen root to the other across the selected link has parity determined by the two colors. Its product has one fixed value modulo sign. Ordinary root normalization can be fixed once on each side. The two factors conclusion also follows with any fixed common change of phase on the two root inputs.

Equal factors imply by NBR43-3 a full affine product comparison of the actual two-entry determinations. Dividing by the common square root changes the scalar by a nonzero constant only. N264 applies, exchanging the signed radial arguments first if necessary. Its nonidentity alternative requires a full open arc of the inner material boundary to belong to $L$, excluded here. Thus the comparison is the identity, yielding the same projected germ. This proves the bound of two.

For two distinct links use §5 of NBR43-3. Put $t=d=\delta(y)$, $e=\epsilon(x)$. For each selected edge,
\[
  f_i(x)=\alpha x+b=\beta\epsilon(x)+c,\qquad
  g_j(y)=\alpha\delta(y)+b=\beta y+c .
\]
Hence $\delta,\epsilon$ are affine and mutually inverse. Use $h_1=\epsilon$ and the two $f_i$ for $h_2,h_3$. The four maps are distinct. Indeed $x_*$ is singular but $h_1(x_*)$ is ordinary, $t_*$ is ordinary but $h_1(t_*)$ is singular, and both external pairs are singular in both slots. Equality of the two external maps would give the same projected germ. This proves the terminal membership statement.

In a common product germ, divide the four equations of NBR43-3 by the same $\sqrt{x-t}$ and use the radial exchange on the second mark. Every affine change or exchange contributes a fixed nonzero constant. Thus for suitable constant normalizations the four genuine unweighted determinations $U_i$ at $(h_i(x),h_i(t))$ satisfy
\[
                 U_2=U_0-\theta_2 U_1,\qquad
                 U_3=U_0-\theta_3 U_1,
                         \qquad \theta_2\ne\theta_3,\quad \theta_2\theta_3\ne0 .
\]
All two-row minors of this representation are nonzero.

Fix either comparison component $C$. If a boundary point belongs to two of the open $D_i$, those two determinations extend locally there in this variable with the opposite coordinate in its ordinary open chart. Continue the identities to a nearby piece of $C$ first. The two regular determinations continue both others across the boundary on that piece. As in N264, choose the fixed opposite argument away from the contact and transport it to the remote profile by a compact path avoiding the contact. For each missing copy this gives a contradiction inside the material. At a point on a true wall the argument of N264 §2 also excludes an exterior half and requires a whole open arc of missing points if there is a material-only relative boundary. To give the detail for this use of N264, shrink to a disk contained in the same two open $D_i$. Every boundary point in that disk belonging to a missing copy must be on its material wall, by the preceding interior continuation. If the boundary point is on exactly one missing copy, the disk can also be taken inside the other three domains. The single smooth arc argument of N264 then gives the forbidden open arc. In the remaining case every such boundary point nearby belongs to both missing copies and lies on both smooth walls. The boundary is locally contained in either chosen wall. Since the point is a boundary point, a smaller wall box has at least one of the two half boxes entirely in $C$. If both are in $C$, extension on the exterior half of a missing copy gives analytic entrances by the physical two-trace argument of N264, including its pole treatment. If only one is in $C$, each point of the intervening arc is a boundary point and hence lies on both missing copies, again forbidden. In the case $L\subset K^\circ$ only interior continuation was necessary. This proves the triple membership restriction and shows $C$ is relatively closed in every $D_i\cap D_j$, hence a full component.

Finally if $C$ is unbounded, move that coordinate to infinity within $C$ and make one large circuit as in N264. The unweighted cosine signs all switch. Adding the returned equations separates entire identities of the prescribed half-sum. A three-term identity with three distinct $h_i(s)=\alpha_i s+b_i$ and three nonzero constant coefficients is impossible. If signs are not all equal, the exact axial plane in the first entry with the singleton sign cannot cancel. For example take the real physical radial variable to infinity at fixed real $z$, using the decay of the compact angular density integral as in N264. If the signs are all equal, the nonzero continuous angular density of the actual scattering correction and uniqueness of Fourier transforms imply a linear dependence of the functions $\exp(k b_i u)$ on an open interval of $u=\omega_z$, after the common change of orientation. Distinct exponents give an invertible Vandermonde system. The nonvanishing density is the actual one in N264, forced by the nonvanishing prescribed plane on the full wall. This proves boundedness.

## Scope

The copy count uses actual signs, the two physical entries, and the pure plane continuation. It does not imply that the required four-copy components cannot occur. Nor does it force distinct links between any particular two components. In particular one link per pair of classes on a nonperiodic tree evades this test. For arbitrary mixed incidences the argument concerning the singleton axial atom and nonvanishing continuous remainder would need new hypotheses.
