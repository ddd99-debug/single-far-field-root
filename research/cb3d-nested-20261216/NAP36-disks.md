# NAP36-4. Distinct simultaneous real inverse disks in the same normal graph and exclusion of a physical middle edge there

Use the same actual component union as NAP36-3, with unbounded height slope as in N119. We use its selected normal points and the true short-profile access constructed there. There exist scales $s\to\infty$ and **two different low inverse charts** with
\[
        A=su,\quad C=sv,\qquad |u-100|<3,\quad |v-100|<3,             \tag{1}
\]
both univalent, at mutual distance at least $s^{-o(1)}$ and tending uniformly to zero. They are actual marked inverse charts of the **same** high graph in a normal window. Their center prices satisfy (2) of NAP36-1 with $\varepsilon=o(1)$ on every fixed cone ratio. Each has an access path of length $O(1+\log s)$ with initial short-test log costs $o(s)$ for both signs and both marks. The full path hypotheses of NAP36-2 can be imposed for $R=100$, $r=1/100$.

Consequently **there can be no one-dimensional middle incidence on these charts at parameters tending to the common real center**. This is N221 using NAP36-2. The conclusion does not posit continuation of a given four-coordinate incidence into the product of the two charts. The low charts belong to a common connected normalized high region, so their germs are accessible separately by analytic continuation from any germs on that same connected normalization, without a cost claim on that prior continuation.

## 1. A single logarithmic coordinate for several inverse charts

Write $x=b_*\exp(-w u_0)$, $A=A(x)$ for the normal chart of NAP36-3 at scale $s_0$. On any prescribed large fixed disk in $u_0$ one can write
\[
                  \zeta=\log(A(x)/s_0)=u_0+i\phi+o(1),
                    \qquad \phi\in[-\pi,\pi].
\]
Indeed use the branch of the logarithm near one after division by $\gamma e^{u_0}$ as in (1) there. The errors tend to zero with their derivatives on smaller disks. Hence on every fixed convex rectangle in the $\zeta$ plane, using a sufficiently larger disk in $u_0$, there is a univalent inverse $u_0(\zeta)=\zeta-i\phi+o(1)$, with derivative $1+o(1)$, by Rouché on small disks and the derivative bound on the larger convex set. Write
\[
            X(\zeta)=b_*\exp(-w u_0(\zeta)),\qquad d=w|b_*|.
\]
The map $X$ is univalent on the rectangle and
\[
         |X(\zeta_1)-X(\zeta_2)|=(1+o(1))d\,|\zeta_1-\zeta_2|.       \tag{2}
\]
For this estimate integrate $X'(\zeta)/(-wb_*)=1+o(1)$ on the straight segment. In particular $d^{-1}=s_0^{o(1)}$ by N175 and NAP36-3. Over this entire rectangle the true marked height is $s_0 e^\zeta$.

First choose $D_0>1$ large but fixed, and set $s=D_0 s_0$. Put $H=\log(104D_0)$ and $c_j=2\pi j$, $j=1,2,3$. Consider the following compact subset of one large fixed rectangle:
\[
 \begin{split}
             Q&=[-2,2]+i[-6,24],\\
             P_j&=[2,H]+i[c_j-1/20,c_j+1/20]\qquad(1\le j\le3).
 \end{split}
\]
The image of $Q$ contains $b_*$ in its interior. The three disjoint extensions meet the core $Q$ along their left segments. For $|u-100|<3$ the inverse point
\[
                        X(\log(D_0u)+ic_j)                            \tag{3}
\]
lies inside the $j$th extension, by the positive-real branch of the logarithm. Indeed $|\arg(u)|<0.032$ and $|u|<103$. Equation (2) gives a mutual distance at least $6d$ for any two such disks for sufficiently late starts at fixed $D_0$. All compact estimates below are first at fixed $D_0$, with enough room in the normal rectangle.

## 2. Low cost of the approaching path, including an early hit on an extension

Take the path of NAP36-3 from $|x|=r_0$ to $b_*$. Stop at the first contact with $X(Q\cup\bigcup P_j)$. On its entire retained part
\[
          {\rm length}\le C+\log s_0,\qquad j(x)\le C s_0 .
\]
We need a derivative estimate at this first hit even if it is far along an extension. For any fixed $T_0>1$,
\[
  \log^+\sup_{\sigma,\ 1/2\le |t|\le T_0s_0,\ {\rm marks}}
         |\partial_t(\sqrt{t-x}\,s_\sigma(t,x))|
                    \le C_0 s_0+o_{T_0}(s_0)                        \tag{4}
\]
along this retained part, with $C_0$ independent of $T_0,D_0$. Here and below the little-oh may depend on the indicated fixed ratios. To verify (4), use the double-ordered propagation estimate of NMA26-price (4) as in NRA30-access §1. Initialize on the fixed $r_0$ circle. The equation for $H_\sigma=\partial_t G_\sigma$ on $|t|\ge1/3$, with $G_\sigma=\sqrt{t-x}\,s_\sigma$, is
\[
  \partial_x H_\sigma=V(t-x)\left(G_\sigma(1,x)+\int_1^t H_\sigma(v,x)\,dv\right).
\]
The cone includes both turns with margins and the coefficient is uniformly bounded. The homogeneous transport between any two $x$ endpoints costs $\exp(C\sqrt{1+|t|})$ by the separate factorials, using its straight-segment evolution in the entire small $x$ disk. Only the bounded anchor input is integrated along the actual path, giving the additional factor $1+C+\log s_0$. This proves (4). In particular at any actual marked height $A$ on this part with $|A|\ge 2$ and $|A|\le T_0 s_0$ the exact two planes give
\[
                           |\Im A|\le C_4 s_0+o_{T_0}(s_0) .         \tag{5}
\]
Indeed integrate from $t=1$ to the attaining determination, use $G_\sigma(A,x)=-\sqrt{A-x}\exp(\sigma ik(A+x)/2)$, and take the growing sign. We may choose $T_0$ arbitrarily large at each fixed $D_0$. The upper constant in (5) does not increase when that choice is made.

If the first hit is on the core, continue inside the core. If it is on a $P_i$ outside the core, go horizontally **left** inside $P_i$ to the core. Along this segment $A=s_0 e^\zeta$ varies by a positive decreasing factor, so (5) continues to hold. Thus the connecting path enters the core, meeting at most one extension before the core. Choose two of the remaining extensions. Inside the core use paths of bounded $\zeta$-length to their left midpoints and then follow their centerlines to $\log(100D_0)+ic_j$. Along the core the height has modulus $\le e^2 s_0$ and along these last centerlines it is real. In particular all appended segments have $|\Im A|\le C_5 s_0+o_{D_0}(s_0)$ with $C_5$ independent of $D_0$. Their ordinary $x$ lengths are $O_{D_0}(d)=o(1)$ by (2).

For completeness these bounds give, along all the appended low paths, both the short-test bound and the derivative bound in (4) with a fixed larger constant $C_6$ independent of $D_0,T_0$. Enlarge the cone first to include the largest height on the paths and all desired testing values. For a fixed enlarged ratio $T_1$ the true marked anchor has upper log cost $C_7 s_0+o_{T_1}(s_0)$ by the imaginary height control. Integrating from it through the cone bounds $\sup|G_\sigma|$ by that anchor bound in modulus plus $O_{T_1}(s_0)\sup |H_\sigma|$. The equation $\partial_x H_\sigma=V G_\sigma$ has bounded coefficient there. Gronwall along the ordinary length $O_{D_0}(d)$ adds only $o_{D_0,T_1}(s_0)$ in logarithm. Recover the short tests from $G_\sigma$ by adding the bounded plane there. This argument uses both determinations without assuming a bound for a combined incident field.

## 3. Separating the approach paths topologically

We record the details because the original incoming arc can travel through an arbitrarily narrow region. The initial arc can be taken simple piecewise smooth up to the first hit, by polygonal approximation of the path to the interior point $b_*$ with a fixed slack in the cost and length and loop erasure before making the first hit selection. At a fixed scale all sets on the path avoid zero and the short tests are continuous there. The vertices of the polygonal approximation may be perturbed so its first intersection with the analytic boundary arcs is transverse away from corners. Tangency or hitting a corner can also be avoided by a local perturbation at fixed scale within the slack. One may keep the last crossing of the rim to start the incoming part, so it lies strictly inside the rim thereafter.

The continuation from a contacted extension, if present, and the two outgoing centerlines can be joined by a finite simple tree within the indicated compact pieces. In the core use segments to an interior point from the incoming point and the two chosen left midpoints. Choose that point away from the finitely many lines through pairs of these three boundary points so the three segments only meet at it. These connections have uniformly bounded length in $\zeta$ and respect the bounds in §2. The incoming part prior to the first hit is outside the entire compact image. Thus it does not intersect these connections before the first hit. If contact was on the side of an unselected extension, the returning horizontal segment can lie on that side without meeting the earlier incoming arc. A small perturbation into the interior is also possible at each fixed scale.

Make two disjoint nearby copies along the common incoming part up to the branch point, joining one to each outgoing branch. They may be taken with length at most the original length plus a fixed constant. Explicitly, subdivide a simple piecewise smooth regular arc into finitely many pieces admitting narrow normal strips. At the junctions use sufficiently small mutually disjoint disks containing no other part of the tree, and join the two sides in the induced cyclic order on their boundaries. On each smooth piece the offset lengths converge to the length of the piece as the offsets decrease at that fixed scale. At the branch point use the pairing on the two sides of the common arc which does not cross. At the rim connect the two copies from $a=-1,b=1$ in the fixed outer annulus. Assign the two extensions to the two starts in the resulting order. One may interpolate two ordered angles in a lift on the annulus, with their difference always in $(0,2\pi)$, reaching the two nearby rim points. The connector lengths are bounded and a fixed positive distance from the opposite test base point can be retained, for example by keeping the two initial radial pieces unchanged down to radius $1/2$. These outer costs are bounded by compactness for the opposite tests. Neither outer arc has to approach the singularity at the opposite test coordinate. All offsets and joining disks in the small region can be arbitrarily small, preserving the log costs of §2 with harmless additive slack by continuity. Leave the two final real centerline portions unchanged. This provides disjoint paths. No quantitative mutual width of the incoming strips is asserted or needed.

The mutual and own terminal avoidance needed by NAP36-2 is quantitative. For example the closed disks in (3) with $|u-100|\le21/100$ occupy at most $0.003$ in each $\zeta$ direction about their centers. Their distance from the outside of the chosen extensions is $\ge c>0$ in the $\zeta$ plane. By univalence, (2) and the distance to each image boundary, this also gives distance at least $c' d$ in the low plane from the earlier exterior arc to those disks. The core and the unselected returning extension stay at least this far as well. On either of the selected outgoing branches the opposite disk stays at distance $\ge c'd$ throughout. On the own centerline up to $\Re\zeta=\log(99 D_0)$ the own disk is still at least $c'd$ away by the displayed size bound and $\log(100/99)>0.01$. Keep the perturbations in the preceding construction smaller than half all these clearances. The two terminal chart images are also quantitatively separated as already noted. Finally for the last real portion from $99s$ to $100s$ and on the horizontal and vertical final chart segments of N221 the same-side distance $|x-\xi|$ is $\le0.03d$ by (2), whereas $|x-y|\ge6d$ and $|(y-b)/(\xi-b)|\le2$ at late starts. This proves (1) of NAP36-2, and the exchanged assertion. All the reciprocal distance bounds here are $s^{o(1)}$.

## 4. Diagonal choice and conclusion

At fixed $D_0$ the log bounds of §2 are $C_6 s_0+o_{D_0,T_0}(s_0)$, with $C_6$ independent of the fixed ratios. Let $D_0\to\infty$ sufficiently slowly, keeping all the compact-window conclusions, (2) and the errors in §2 on successively larger testing cones. Then $s=D_0 s_0$ makes both costs $o(s)$ while $d^{-1}=s^{o(1)}$. Path lengths remain $O(1+\log s)$ since the appended pieces have length tending to zero and their copies can be chosen with a bounded additive length change at each scale. Each chart (1) is an actual inverse by (3) and the chosen real centers agree exactly. They are distinct and satisfy NAP36-2. Hence the two-chart conclusion of N221 applies to this pair.

In fact the construction permits any fixed finite number of extensions left over after the first contact. Increase the height of the fixed $\zeta$ rectangle and the core, preserving its real bounds. Count one extra extension for the possible incoming use. Then select any two of the remaining ones and repeat the path construction for that pair. This gives exclusion of near-centered middle incidences for every selected pair. It asserts no exclusion for a middle incidence whose other endpoint lies outside these charts. It gives no controlled transport of a marked four-coordinate chain from a shared initial point.