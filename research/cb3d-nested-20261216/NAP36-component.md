# NAP36-5. The selection can be made inside one specified connected high component

Take the full marked incidence of the physical one-puncture alternative. We use N119 for its full symmetric union. Fix $H>0$ and let $\mathcal T$ be one connected component of $|A|>H$ on the normalization. Suppose $\mathcal T$ contains a sufficiently large controlled start of price $\lambda^\circ\le C S$ at height modulus comparable to $S$, with the lower height margin of the NRA30-planar entrance and transitions above $H$. For example one can take $H<S/10$ when $S$ is the starting modulus. Then NAP36-3 and NAP36-4 can be made **within $\mathcal T$**. Thus even without knowing the growth order of the height maximum restricted to $\mathcal T$, distinct cheap disks can be selected on this same connected component, with the local exclusion of N221 given there. Independent continuations from two germs already in $\mathcal T$ may stay above $H$. No short length or low price is claimed along an arbitrary prior connecting path in the normalization.

## 1. Restricted availability and a normal upper bound

The graph of NAP36-1 §1 from the controlled start supplies unbounded available points within $\mathcal T$ by NAP36-3 §2, since all entrance and transition heights stay above $H$. In NAP36-3 restrict the availability minima to $\mathcal T$. There is no loss of attainment: for large thresholds the relevant portions of this component are closed on compact nonzero coordinate bands and bounded off its lower boundary. Indeed on the normalization a connected component of the open set $|A|>H$ is relatively closed there, and one uses compact local properness. The projection is open near every point retained in the minima. All stopped lifts in the selection stay on this component if their fixed lower threshold is taken greater than $H+1$. This threshold can be enlarged once because $H$ is fixed before passing to the normal sequence. The lower-cut cost $O(1/t_i)$ in N173 is unchanged, with constants allowed to depend on $H$.

Use $\Lambda$ of NAP36-3, which remains a **single** function of the low coordinate. The same packing, width selection, price superlevel and recentering arguments of N173 and NAP36-3 therefore give
\[
 \begin{gathered}
      x=x(u)=b_*\exp(-w u),\qquad
      x(u)\to0\quad\text{uniformly on fixed disks},\\
      |A|\le (1+o(1))s_0 e^{\Re u}
             \quad\text{on every fixed disk for points in }\mathcal T,\\
      A_*=s_0(\gamma+o(1))\text{ at }u=0,\quad |\gamma|=1,\qquad
      \Lambda(x(u))\le C_D s_0\quad (|u|\le D).
                                                                    \tag{1}
 \end{gathered}
\]
The last inequality on disks follows from the deterministic estimate (13) in N173 before the slow recentering. At $u=0$ one can keep $\Lambda\le s_0/2$. The width selection may discard the summable small steps specified in N175 to give $\log^+(1/w)=o(\log s_0)$, independently of any upper bound on $w$.

## 2. Filling this restricted graph by the complete multiplicity bound

We give a direct argument using N201 so no claim on a lift after crossing the lower boundary of $\mathcal T$ is required. Fix $D>2$. By (1) and N201, in $|u|<D+5$ any height $|A|\ge c_D s_0$ is single with its full local projection multiplicity, for any sufficiently small **fixed** $c_D>0$ and all late indices. This uniqueness is for the **whole** incident normalization. Thus the projection of the high part of $\mathcal T$ in this range is a holomorphic graph on an open set of the $u$ plane. The parameter $x(u)$ is locally conformal, which is sufficient even before $w\to0$ is known. There is an upper height bound on that graph by (1). Use a threshold $a=c_D s_0$, with $0<2c_D<e^{-D-5}/4$, and work where $|A|>a$. Local graph continuation is available down to $a/2$ by the same N201 estimate. One may use a regular threshold anywhere between $a$ and $2a$ below.

Start ordinary Brownian motion in the $u$ plane at zero on the high graph, stopping on exiting $|u|<D+5$ or dropping to $2a$. There is no earlier loss by the compact-band graph continuation. On this path
\[
                  F(u)=A(x(u))/(s_0\gamma e^u)
\]
is a bounded complex martingale of modulus at most $1+o(1)$, initially tending to 1. The second moment and maximal inequality show that its maximum deviation from one tends to zero in probability, including at the stop. In particular dropping to $2a$ costs $o(1)$. This is the single-height argument in N169 §1 with the path stopped inside $\mathcal T$.

One can surround the closed disk of radius $D$ by a contour on which $F=1+o(1)$ uniformly. Here are details not requiring a priori access to every point of a deterministic circle. The unrestricted Brownian motion has a fixed positive probability, before exiting $|u|<D+5$, of making a closed subloop in $D+1<|u|<D+4$ with nonzero winding around zero. For example use a thin tube about a curve making a radial crosscut through a small rectangle in that annulus, then going round the center once and recrossing the same rectangle in the transverse direction. The two crossings meet by planar separation. The tube can be fixed to preserve the winding of the intervening subloop; the tube probability is positive by elementary Brownian support. The stopped martingale result gives an actual such loop avoiding the drop and having uniformly small error. The open, single-graph region where $|F-1|$ is less than twice a vanishing tolerance contains that loop. Approximate the loop within this region by a polygon in general position, keeping the winding. Split at intersections to obtain a simple polygon of nonzero winding, still in the same annulus. This encloses the disk of radius $D$.

On this polygon the winding of $A$ is zero since $F$ lies in a small disk about 1 and $e^u$ has zero winding. On its interior take the high region next to the boundary for a regular $|A|$ threshold between $a$ and $2a$. There are only finitely many interior boundary curves, by compactness, local properness, the upper height bound and the noncritical level choice in the extended high graph. Each is a regular threshold boundary: no boundary of $\mathcal T$ can occur at these heights. The flux of $\log|A|$ at the polygon is zero by winding, and any such inner boundary would give strictly negative outward flux. The divergence theorem excludes them all. Hence the graph exists on the whole interior. The maximum principle applied to $F-1$ proves $F=1+o(1)$ throughout the disk of radius $D$. This proves the required graph asymptotic on all fixed disks on the stated component.

## 3. Using unbounded slope of the full union

If $w\ge c>0$ on a subsequence, the angular ranges $|\Im u|\le2\pi/c$ on the lines $\Re u=0,1$ traverse the two complete low circles. The preceding graph supplies a height $(1+o(1))s_0$ or $(1+o(1))e s_0$ at **every** point of the corresponding circle. By (1) and N201 applied to the **whole** incidence no larger height can coexist there. Thus the full log-height maximum $G$ of N119 has a secant of length $w\ge c$, beginning at $\log(1/|b_*|)\to\infty$, and slope $(1+o(1))/w$, which is bounded. This contradicts its unbounded increasing slope. It proves $w\to0$ without any slope assumption on the restricted component.

The final width argument of N175 gives $\log(1/|b_*|)=o(\log s_0)$ for the restricted selection. Indeed if its minimum available logarithmic radius were not sublinear, the exceptional-width and variation bounds of N173 would permit a selection with $w$ bounded below, contradicting what was just proved. Short access follows from $P$ exactly as in NAP36-3. The whole construction of NAP36-4 now stays on this graph for its high inverse disks. This completes the claim.

The starting margin must apply to this component, and two prescribed starts on different components above a cutoff are not identified by this argument. A prior path inside a common component can avoid the countable discrete critical points of its nonconstant height projection by small detours in the connected Riemann surface. It need not continue any middle low relation.