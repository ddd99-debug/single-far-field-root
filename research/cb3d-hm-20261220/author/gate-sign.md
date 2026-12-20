# A nonlinear observation gap with a completely uncontrolled internal throat

HM author theorem. This changes the limits in gate.md. Here one high resonance per opening can be arbitrary, including parameters with unlimited amplification in the chamber. The conclusion is a **uniform lower bound on the observation of the true single body**, with no affine term. No equality of the physical fields is assumed when taking limits. The outer surface need not be a sphere or real analytic.

## 1. Setup

Use a fixed finite number of distinct points $P_i$ of the mirror plane. Let $a\to0$. The primary version has one point. The true material is legal, within a fixed ball. Away from the balls $B_a(P_i)$ its own fluid consists of an exterior $G_{D_a}$ and open chambers $C_{i,a}$, all disjoint there. The outer reference bodies $D_a$ are smooth bounded bodies with connected exteriors and lie in $x>0$. Their walls converge in smooth charts to a smooth limiting wall with connected exterior $G_D$, with the bodies converging on compacts off that wall. Assume $\bar D$ meets the plane precisely at the $P_i$ and lies in $x\ge0$. Each listed point belongs to $\partial D$. Off the balls all boundaries between these fluid pieces and the material are genuine zero walls. Use $C_{i,a}$ for open subsets of the true fluid in $x>0$ with
$$
            \partial C_{i,a}\setminus\bar B_a(P_i)\subset\partial A_a .
$$
Take them disjoint, with no other unlisted fluid parts off the balls. At a given opening the chamber attributed to it may be disconnected. For the localized test assume the other chambers miss $B_{4r_0}(P_i)$ for a common small fixed $r_0>0$ with disjoint such balls. Inside $B_a(P_i)$ the genuine material and passage are arbitrary. No smooth convergence or uniform regularity in or on the chambers is required. For instance one may use $C_a=D_a\cap G_{A_a}$ in the one-point case. The completed exterior above is a geometric decomposition of the true fluid off those balls, not an altered physical experiment.

**Theorem.** There is a constant $K_0$ such that if
$$
                \lambda_2(C_{i,a})\ge1+K_0 a^3
                      \quad\text{at each opening},             \tag{N4}
$$
then (G1) holds for every fixed observation patch compactly away from those points. In a $J$-symmetric problem with each point and chamber fixed by $J$ one may take $\lambda_2$ on the even subspace. There is no lower bound for $|\lambda_1-1|$ or upper bound on chamber diameter apart from the housing, nor any requirement that the resonators converge. The constant can be chosen uniformly for sufficiently small $a$ under the indicated housing and fixed separations. In particular it suffices for the volume of the chambers attributed to **each** point to be at most $2|B_\pi|$ less a fixed positive margin, by Faber–Krahn on the two signs of a second mode or on the components (equivalently the second Dirichlet volume inequality).

## 2. Selecting a bounded sign at each mouth

Take $R<\min(r_0,1/4)$, normalize the actual total by
$$
       M_a=1+\sup\{|U_{A_a}(X)|:X\in G_{D_a},\ 
                         |X-P_i|\ge R/2\ \text{for every }i\},
       \qquad u=U_{A_a}/M_a .
$$
This is finite by smoothness and the far behavior. Fix one mouth and one real component. For its two signs $v$ (nonnegative parts) take
$$
        T=\sup_{G_{A_a}\cap B_{2a}(P_i)} v,\qquad
        N=\|v\|_{L^2(C_{i,a})}.
$$
The proof of (N3) in throat-sign.md works **without mirror equality**. Measure radius from $P_i$. In the exterior portion of $2a<r<R$ compare with $C j_0(r)+C T a\cos r/r$, now with only zero Dirichlet values on all the additional boundaries of this portion. On the chamber portion the outer bound $C N x$ follows as there by the subharmonic positive part on the zero extension. Compare with $C N\sin x+C T a\cos r/r$. On $r=L a$ the combined bound is $C(1+L aN+T/L)$, and comparison in the full own fluid inside this sphere gives the required absorption. Hence
$$
                 \sup_{G_{A_a}\cap B_{4a}(P_i)}v\le C(1+aN).
$$
If $N>1/a$ for both signs, the two radial cutoff tests of throat-sign.md §4 give $\lambda_2\le1+C' a^3$ on this chamber. Take $K_0>C'$. Thus at least one sign has $N\le1/a$ and consequently $T\le C$. Its whole exterior portion in $2a<r<R$ has a uniform bound by the first comparison, independent of all throat details. Make the selection for the two real components separately at each mouth, fixing the finitely many choices on a subsequence. This is a bound on one sign, not yet on the full field.

## 3. Compactness through the outer boundary away from the contacts

Both signs on any fixed compact subregion of the limiting open exterior are now bounded. Within a small fixed chart about a mouth the local exterior is a smooth one-sided graph, varying smoothly on that chart. Apply the interior harmonic Harnack inequality to $B-e^t w(X)$ in the product with $|t|<1$, where $w$ is a signed real component with upper bound from §2 and $B$ is a sufficiently large fixed constant. This positive harmonic function is bounded at a point of radius between $R/2$ and $R$ on the free side. Fixed chains to any compact part away from the contact and the wall give the assertion. Shrink $R$ initially so such paths are available within the chart, for example by first moving outward in the negative $x$ direction and then laterally along the free side. Outside the small charts use the normalization.

Here is a bound **through** any fixed wall patch avoiding the contacts. By the same Harnack estimate down geometric chains in a collar, in the exterior
$$
                  |u|\le C d^{-C'},\qquad d=\operatorname{dist}(X,\partial D_a)
$$
locally, since a point at distance $d$ costs at most $C(1+|\log d|)$ links from the fixed inner region of the fluid. The wall is genuinely Dirichlet. Extend just this outer part of $u$ by zero across the wall in the patch. For each member $|e^t u|$ is subharmonic across that boundary by zero extension of its modulus, or by the nonnegative subharmonic comparison with balls crossing the wall. The bound gives uniform local $L^p$ control of that lift for some fixed $0<p<1$ in all these charts, since the wall strip volume is $O(d)$. Subharmonicity gives uniform sup bounds on smaller balls: if $S(r)$ is a supremum on a four-dimensional ball of radius $r$, the mean bound gives
$$
          S(r)\le C(R'-r)^{-4} S(R')^{1-p}\int_{B_{R'}} |e^t u|^p .
$$
Iterate with successively halved gaps and use $\sum j(1-p)^j<\infty$, first for each single member which has finite outer sup. Thus there is no divergent concentration at the normalizing radius or at any other fixed radius off the contacts. Boundary elliptic estimates give compactness with every fixed derivative on smaller chart patches.

## 4. Removing the contact sources

Extract a limit $u_*$ on $G_D$ with zero boundary values off the contacts. Take $M_a^{-1}\to\tau$. At the end $u_*=\tau p+$ outgoing, with far-field convergence by the representation from a fixed enclosing sphere. It is nonzero. If $\tau>0$ this follows from the plane at infinity, and if $\tau=0$ the normalized supremum in §2 tends to one and cannot be lost by §3 on that fixed region. In the latter argument the unbounded portion is controlled uniformly from the free sphere by $C/|X|$ for the scattered part.

If either observation tends to zero, the real Cauchy and outgoing argument of gate-tail.md §3 implies evenness on the unbounded common exterior of $D,MD$. The plane minus the finitely many points lies in that component. Reflect $u_*$ from $x<0$ evenly to obtain a field smooth off the $P_i$ and agreeing with $u_*$ on the entire connected $G_D$ by continuation. For each real component at each $P_i$ there is a uniform one-sided bound by §2 in a punctured ball. Consequently the only possible singularity there is a monopole. Indeed the signed mean is $O(1/r)$ by the radial equation, so the one-sided bound gives the same estimate for the mean absolute value. At each fixed $l\ge1$ this excludes the singular $r^{-l-1}$ solution for every harmonic coefficient. After removing the order-zero singularity the remaining regular expansion extends, for instance by solving from a small sphere of radius below one with the regular radial basis.

A nonzero monopole is unbounded in modulus along the approaching wall, while the field is zero at every nearby wall point except the contact. Thus each singularity is removable. The resulting entire field must be $\tau p$ by outgoing uniqueness, which either vanishes identically or has no zeros. Both alternatives contradict the nonzero limit with a true zero wall. This proves (G1) under (N4).

A regularity bound was used on the outer housing away from the chamber. A highly excited second chamber level can still invalidate the sign selection. The proof does not infer compactness of the entire fluid field from the measurements. It uses a separate contact-removal argument after extracting just the outer field.
