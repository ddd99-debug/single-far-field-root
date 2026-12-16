# N398. Almost linear physical size of very deep angular caps

Use the univalent physical coordinate $\psi$ on the one-sheet chart with a nondegenerate omitted continuum. Write $D(n)=\sqrt{n\log\log(n+10)}$. For a.e. input angle $\xi$ with radial value $a_*$, any fixed $C_0>1$ and any fixed $0<\alpha<1$ there is $C$ such that for all large $n$, $r=e^{-n}$,
\[
 \sup_{|w|\le C_0r,\ \Im w\ge\delta_n}
      |\psi(\xi e^{iw})-a_*|
       \le r\,\exp(C D(n)+2n^\alpha),\qquad
                        \delta_n=\exp(-\exp(n^\alpha)).             \tag{1}
\]
If $\alpha\le1/2$ the extra power can be absorbed by the first exponent. The same assertion holds along every typical projected position of a finite genuine diagram by N361. This includes the portion just above the cutoff of N392 after reducing the exponent. No claim concerns all points arbitrarily close to the circle. The chart may have a remote pole; only a fixed collar of univalence and ordinary bounded values near the rim is needed in the packing argument.

## 1. At ordinary depth

Write $f(z)=\psi(e^{iz})$ on local strips and $x=\arg\xi$. For a.e. $x$,
\[
   |f(x+ir)-a_*|+r|f'(x+ir)|\le r e^{C D(n)}                       \tag{2}
\]
simultaneously at integer $n$. Indeed NPR47-02 (2) applies to standard projected disk Brownian motion. At first hit of each height after a late restart the horizontal distance to the exit is at most $r n^4$ eventually by the Cauchy tail. The physical distance from the first-hit position to the terminal value is at most $r e^{C D(n)}$. Koebe and distortion on the strip, or a chain first going up to height $(2+n^4)r$ then across and down, transfer the derivative and displacement bounds to $x+ir$ with at most polynomial factors. The terminal value is the radial value by the bounded Poisson law on the collar. Thus this angle-only assertion follows for length measure. Enlarge the cost to cover constant multiples of $r$.

Fix a measurable set of good angles where (2) holds at all late scales with common integer constants and common initial cutoff. Their countable union has full measure. On this set the terminal physical values have modulus of continuity
\[
         |a_*(x)-a_*(x')|\le u\exp(C_1 D(\log(1/u))),
                    \qquad u=|x-x'|\ \text{small}.
\]
Use (2) at depth comparable to $u$ and join the two positions there by a horizontal segment, using distortion. Increase $C_1$ for all larger fixed dilates.

## 2. Packing simultaneous long excursions

Put $L_n=\lceil \exp(n^\alpha)\rceil$. Partition the angle interval into cells of length at most $r L_n^2$ with $O(1/(r L_n^2))$ cells. In one cell, the points $f(x+ir)$ for good $x$ lie in a common disk of radius $R/10$ where
\[
                          R=r L_n^2 e^{C_2 D(n)}
\]
with sufficiently large fixed $C_2$, by §1. Call a good $x$ bad at this scale if in the cap of (1) the displacement from $f(x+ir)$ exceeds $2R$. Connect the two parameter points in that cap by first going horizontally at height $r$, then vertically, remaining in a box $|{\Re z}-x|<(C_0+2)r$, $0<\Im z<(C_0+2)r$. Up to the first displacement $R$ this path is covered by at most $C L_n$ disks of radii a small fixed fraction of the local height, with the following properties. Their fixed double dilates stay in the box, consecutive disks intersect, and the enlarged family has bounded overlap. Use an equal grid horizontally and a geometric grid vertically. They can be centered on the stopped path, ending at its last point. Each double image is contained in a fixed dilate of the physical disk of radius $R$ about the cell center. To see this, any such disk has center image at distance at most $R$ from the start, and the local derivative times height is $O(R)$ by univalence and the omitted terminal value $a_*(x)$ within $O(R)$: a Koebe disk around the center avoids it. Apply distortion on fixed relative disks. Equivalently one can stop at the first crossing of a fixed physical annulus about this omitted point.

By Cauchy–Schwarz, the sum of the squares of the image diameters is at least $c R^2/L_n$. Each square is at most a constant times the area of the corresponding double image by univalence and distortion. Thus this box uses area at least $c'R^2/L_n$ in the common enlarged physical disk. For $x$ separated by $3(C_0+2)r$ the boxes are disjoint, and so are their physical images by univalence. This bounds their number in the cell by $C L_n$. A maximal such packing covers the bad angles there by arcs of total length $O(r L_n)$. Over all cells the length is $O(1/L_n)$, summable. Removing a null set and enlarging constants proves (1). Countable choices suffice by enlargement, including replacing $L_n$ by fixed multiples in the argument.

The geometric point is that long detours would have to fit simultaneously into the *same* physical disk for many nearby angles. An estimate from the total area of the whole conformal chart would lose a square root. No differentiability of the boundary correspondence is asserted, and multiplicity is essential in trying to apply the same method to a folded output. This lemma is purely conformal and supplies no purity test by itself.
