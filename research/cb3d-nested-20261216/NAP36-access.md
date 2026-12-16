# NAP36-3. A true normal height window with short low-plane access

We use the single axial puncture alternative, with the full actual plane, its conjugate and the radial determinations of N173. Let $D$ be a union of the marked components as in N173 with unbounded height and the unbounded-slope law of N119. The symmetric union carrying a real wall is allowed. Let
\[
     J(x)=\max_{\sigma,\ {\rm marks},\ 1\le|t|\le2}
                       |\sqrt{t-x}\, U_\sigma(t,x)|,\qquad
     j(x)=\max(1,\log J(x)),\qquad 0<|x|\le r_0
\]
where $r_0$ is fixed sufficiently small, less than $1/16$. We prove that the N173 and N175 window can be selected with an additional property. Namely, for $s_0\to\infty$, $b_*\to0$, $w\to0^+$, $|\gamma|=1$, in
\[
             x=b_*\exp(-w u)
\]
there is an actual high graph with
\[
 \frac{A(x)}{s_0}=\gamma e^u+o(1),\qquad
        \log(1/|b_*|)+\log(1/w)=o(\log s_0),\qquad
                    \lambda^\circ(b_*)\le C s_0.                    \tag{1}
\]
The graph and asymptotic hold uniformly on all fixed $u$ disks. There is a rectifiable path in the punctured $r_0$ disk from its rim to $b_*$ with
\[
             {\rm length}\le C+\log s_0,\qquad
                        \max j\le C s_0 .                            \tag{2}
\]
The path does not prescribe either low mark. The price uses both.

## 1. The price of an approach

Let $\lambda^\circ$ be the strengthened derivative price of NRA30-access §1, with the large cone constants of N173. For all $x$ in the punctured disk set
\[
    P(x)=\inf_{\Gamma}\ \max_{0\le t\le1}
              \exp({\rm length}(\Gamma|_{[t,1]}))\, j(\Gamma(t)),
         \qquad
    \Lambda(x)=\max\{1,\lambda^\circ(x)/B,\ P(x)/C_*\}.               \tag{3}
\]
The infimum uses rectifiable paths from the rim to $x$ in this disk. The constants $B\ge1,C_*\ge1$ will be fixed below. The function $P$ is finite by ordinary punctured compact paths and $P\ge j$. Concatenation of a nearly optimal path with a short segment from $x$ to $x'$ gives
\[
            P(x')\le e^{|x'-x|}
                           \max\{P(x),\ \max_{[x,x']} j\}.            \tag{4}
\]
The reverse estimate and continuity of $j$ imply continuity of $P$ at each interior point. In particular where $P>j$ its logarithm is locally Lipschitz with constant one. The floor in $j$ gives the length bound whenever $P$ is bounded above.

The useful clipping estimate of N173 still holds with $\Lambda$ in place of its price. More explicitly, in the large bands used there there is a lower clip $T\to\infty$ and a joint height $a$ satisfying
\[
             R<|a|<e^9 T
\]
where $R>4$ is the fixed large inner radius of N173. Then $\max(\log\Lambda,\log T)$ is locally Lipschitz with a uniform constant. All ratios in the stops of N173 §§1–5 are strictly below $e^9$, and its cone constant $L$ may be taken greater than $e^{12}+R$.

Indeed at a point with $\Lambda\ge T$ the available height lies on the derivative weight plateau at parameter $B\Lambda$. On either sign integrate the weighted scattered derivative from its true value $-\sqrt{a-x}\exp(\sigma ik(a+x)/2)$ at the actual root to the whole short test. A path of length $O(1+|a|)$ on the two turns suffices. By $\lambda^\circ\le B\Lambda$, the plateau price and the bounded short plane this proves $j\le C_1\Lambda$ for fixed $C_1$ depending on $B$ and the cone data. Choose $C_*>4 C_1$. If the access term attains $\Lambda$, then $P>j$ with room. If the derivative term attains $\Lambda$, the clipped derivative bound is exactly NCT23-01 and NRA30-access, because $|a|<L\lambda^\circ$ with room there. Each active term therefore has the required local bound, including ties with the lower clip. Inactive terms may be omitted locally by continuity. Nonconstant projections preserve the height witness on an open neighborhood. Thus the Green oscillation estimate of NCT23-01 §2 applies on every stopped subregion exactly as in N173. No derivative of a height selection was used.

## 2. Unbounded available heights

There is a fixed $B$ for which heights $|a|\ge\Lambda(x)$ are unbounded after taking $C_*$ sufficiently large. Here are details to avoid assuming accessibility of arbitrary height maxima.

Take a sufficiently late controlled high start as in NRA30-planar, available in this setting by NCT23-01 §3. The additional short annulus of $\lambda^\circ$ is harmless for existence: the straight lift argument there uses $|t-x|$ uniformly bounded away from zero; after entering $|x|<1/16$ repeat it on a fixed strip with inner radius $1/2$ and margin, with the same bounded coefficient estimate. Equivalently in the setting where a sequence of controlled germs is already specified, begin with one of these. Fix one sufficiently large $S$ and a successful entrance of NAP36-1 §1 in this projection. Use the **same** infinite drawing with one admissible $z$. Every finite horizon has continuation with restored price at every vertex. Along any one infinite sequence of edge choices the vertices have $|a|\ge S_j/2$, $\lambda^\circ\le C_0 S_j$, where $S_j=M^j S$. The edges at all stages have ordinary length at most 1 for sufficiently large start, lie in the punctured $r_0$ disk, and have $j(\cdot)\le C_2 M S_j$ there. The last bound is the earlier-stage estimate of NAP36-1 §2. Here and below the stage index in $S_j$ is separate from the function $j(\cdot)$.

Choose $B>4 C_0$ and the preceding clipping constants accordingly. From a fixed finite access price $P_0$ at the initial vertex, estimate (4) in its path-concatenation form gives at the next vertex
\[
                   P_{j+1}\le e\max\{P_j,C_2 M S_j\}.
\]
Since $M>e$, the ratios $P_j/S_j$ are bounded by $2e C_2$ after a finite initial segment. Increase $C_*$ once to absorb this last bound with room. Thus arbitrarily large heights satisfy $|a|\ge\Lambda$. The drawing uses $\lambda^\circ$ only, so there is no dependence of its availability on this choice of $C_*$. All later arguments refer to the modified price, not to a length assumption on the original high branch.

## 3. The needed superlevel property

We explain the sole modification needed in the deterministic filling of N173 §5. There, at the adverse point $u_*$ one has $\Lambda(x(u_*))>T_*$ with $T_*=s e^{\Re u_*}/2$. On a fixed small disk about this point in the $u$ plane the original argument needs a crossing with price bounded from below, so that the lifted Brownian path has to encounter a fixed positive log change. The available margin permits a bound $(3/4)T_*$ on this crossing. The whole disk lies where $x$ is small and its image has vanishing diameter. In fact $x(u)=\exp(-z_0-wu)$ there tends to zero uniformly on a larger compact set by N173 §4, so $\sup|x'(u)|\to0$ on that disk, even before using N175.

If $\lambda^\circ/B>T_*$ at the point, the fixed-test maximum principle of N173 applies literally. Otherwise $P(x(u_*))>C_*T_*$. Within the disk look for the nearest point of the closed set
\[
                     j(x(u))\ge (7/8)C_* T_* .
\]
If this set meets the center, use the argument below from that center. If empty, take a straight segment to the rim. Otherwise use a segment to a nearest point of the set. Every such segment maps in the low plane to a path of length $o(1)$. Until first contact with the set the access price must stay above $(3/4)C_* T_*$ by concatenation in the **reverse** direction: a cheaper point together with the segment back to the center would give $P(x(u_*))\le e^{o(1)}(7/8)C_*T_*$. If an intrinsic high point is reached inside the disk, one of the fixed short tests on the true determination attains $j$ there. Its log modulus is subharmonic on the whole parameter disk with the continued mark. The connected part of its strict superlevel at threshold $(3/4)C_*T_*$ through that point reaches the disk rim in closure by the maximum principle. Joining to the preceding segment gives the required crossing at the relaxed price threshold. These are crossings in the $u$ disk; no uniform injectivity of the exponential chart is needed for the argument.

In N173 §5 use the same Brownian tube and winding test to hit this crossing. Its probability is bounded below by a positive constant on the specified compact region. The initial clipped price there is at most $T_*/2$; the displacement to $(3/4)T_*$ is still bounded below by a fixed positive logarithmic amount. The height upper stop is impossible before this displacement by the same available-height bound, and the lower stop probability tends to zero. The Green oscillation gives the same contradiction as before. Thus the full deterministic bound (13) of N173 applies.

## 4. Transfer of the remaining selection

For precision the inverse function is now the minimum of $\log|1/x|$ among roots of $D$ with $|a|\ge e^t$ and $|a|\ge\Lambda(x)$. By §§1–2 and compact local properness it is nondecreasing, finite at each large $t$, attained and tends to infinity. In §§1–4 of N173 the only price properties used are continuity, unbounded available heights, the clipped Green oscillation on the stopped bands, the openness of strict availability, and one common price value at each projected coordinate for the exceptional-width packing. These have all been established for (3). In particular projection onto an annulus does not delete a high access cost. The cylinder area overlap used in (9) there still follows since the single function is $\log\Lambda$ at every point. Use its width bound (4), exceptional-width estimate (5), neighboring-width estimate (10), variation (11) and positive-step mesh selection with this replacement. Its deterministic passage in §5 has just been justified. Recentering in §6 then gives $\Lambda(b_*)\le s_0/2$ and the complete normal bound (1) there. The cone cost needed by N169 and N171 follows from $\lambda^\circ(b_*)\le B s_0/2$ by NCT23-02 with the same sublinear growth in fixed cone ratio. N175 gives $w\to0$ and the two logarithmic bounds in (1) by the identical width argument. In particular the transfer uses the unbounded-slope assertion **for this chosen union**. For subcollections where it has not been supplied, this note makes no such selection claim.

Finally $P(b_*)\le C_*s_0/2$. A nearly minimizing path in (3) with price $\le C_*s_0$ satisfies (2). Polygonal approximation on a compact punctured subregion and erasure of loops give a simple arc if desired with a fixed enlargement of the price and an $O(1)$ additive length change. Both operations are for each fixed path at each fixed level. They need no uniform lower bound on the annular width. This proves (1)–(2).