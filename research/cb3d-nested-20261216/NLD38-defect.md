# NLD38-5. Polylogarithmic integrated width of the near-diagonal mismatch

In the one-axial-puncture physical alternative of N245, write $D_* = 1+\log(1/\operatorname{cap}K_{3N}^{\rm orig})$, where the one-sign or common original level may be used up to a bounded change. We obtain
\[
                L_N=O(D_* \log^2 N).                                \tag{1}
\]
In particular the **square-averaged probability** of this entire close competition is $O(\log^3 N/N)=o(N^{-1/2})$. This is not $L_N=o(1)$. The subscript $N$ here is the $n$ of N245. The original two thresholds stay in $[N,2N]$. We retain the full annular short test and the actual two marked projections. Every comparison below is prior to a genuine stop or concerns only a Brownian marginal from that stop.

## 1. Paying for strong geometric separation

Use the notation of NLD38-1 in one orientation. Fix a sufficiently large **constant** $L$. The first decision under consideration is the short hit at $X=x$ of the sign $j$ at $u$, with $Y=y$ and
\[
               0<D=|x-y|<N^{-\beta}.
\]
At $D=0$ the other projection also reaches the short gate, and there is no relevant mismatch except a null set of level ties. By the common tube estimate and the single-path switching charges of NLD38-1 we may delete, at integrated cost $O_L(p_N)=o(1)$, the following possibilities:
* $Y$ has already reached the same sign at $u-3L$;
* the distance of $x$ from the same-sign target at $q=u+L$ is larger than $2D$.

For the first assertion, the mismatch requires the $Y$ record up to its own opposite decision to lie in $[u-3L,u]$ on these paths. For the second, the straight segment to $y$ gives a bounded chain in the complement of the raised same-sign target, and the static charge (2)–(3) of NLD38-1 applies. Equivalently compare the $Y$ probability of the opposing win to the $X$ probability of switching to an opposing win at $q$. These arguments integrate in $du\,dv/N$ and apply to the whole near event before further subdivision. The distant line cannot be within $2D$ at this short hit.

Use the smooth comparison $F$ of NLD38-3 with this sign. Delete visits to the very small safety circle up to $T_*$ as there. The stopped $x,y$ are both in $\Omega_q$, with
\[
       d_x\le2D,\qquad d_y\le3D,\qquad |x|,|y|\le C\ell_q .
\]
Indeed the comparison compactum contains the original short superlevel, and $\ell_q\ge N^{-o(1)}$ by the original level bound at $3N$. For the two positions use directly $|x|\le\ell_q+2D$, $|y|\le\ell_q+3D$ and $D\ll\ell_q$. The actual histories give
\[
    \text{$X$ has not exited at }p_X=u+1,\qquad
    \text{$Y$ has not exited at }p_Y=u-3L+1                           \tag{2}
\]
for $F$. Use the compact bound on the rest of the physical plane where the short test is cut off. The imminent comparison will use (11) of NLD38-3 with the respective fixed gaps $L-1$ and $4L-1$.

## 2. Charges on distance bands

We can delete $D<\exp(-N^{6/5})$ at integrated cost $O(N D_* /N^{6/5})=o(1)$ by the same stopped log argument as NLD38-1. Divide the remaining range into at most $C\log N$ bands
\[
         e^{-B}\le D\le e^{-B/2},\quad
         2\beta\log N\le B\le 2 N^{6/5},
\]
starting at $2\beta\log N$ and doubling. For each band take the first joint entrance into $|X-Y|\le e^{-B/2}$ up to $T_*$ as admission for NLD38-3. Its mass is at most $p_B=C D_*/B$, with this upper bound used also if the true probability is smaller. It is eventually below 1 uniformly. Take
\[
                   H=\exp(C_* B)
\]
in the entropy estimates for the whole block, where $C_*$ is sufficiently large depending on $\beta$. Then (5) of NLD38-3 has upper bound
\[
             {\cal E}_B\le C B p_B\log(e C_0/p_B)
                            \le C' D_* \log N.                       \tag{3}
\]
This weighted estimate is needed for small distances. Using the full angular entropy budget $C_* B$ without the admission factor would not suffice.

The estimates of NLD38-3 now apply to **both** projected values at the short stop (2). In doing this for each $u$, use simply the stopping time of the first $j$ short hit by $X$ at $u$, killed at $T_*$. All requirements to compare the past, membership in the distance band and the preceding admissions are known at that time. No opposing level or future winner is required to define it. Hence an exceptional set of integrated $du$ width also gives that same upper bound on its $du\,dv/N$ contribution. In particular the stopping argument does not condition the law of future completions on a later mismatch. We can treat the two projections separately and take the union of the exceptional sets.

Let $\delta=L^{-2}$. For each projection choose an angle $\zeta_i$ at $q$ as in NLD38-3, including the cone, sharp and all-deficit bounds below. Write
\[
            h_i=g_q(x_i),\quad m_i=m_q(\zeta_i),
                      \qquad x_1=x,\quad x_2=y .
\]
Here and below whenever the endpoint is at depth greater than a fixed small $t_*$, the early suppression (2) of NLD38-3 applies throughout that leg and no angular control at small depths is needed there. By (11) of that note, outside an integrated cost $O_L(\mathcal E_B)$ we may require
\[
 \begin{array}{ll}
    m_1 h_1\ge(1-\delta)(L-1) &\text{unless }m_1\ge H/2,\\
    m_2 h_2\ge(1-\delta)(4L-1)&\text{unless }m_2\ge H/2 .
 \end{array}                                                        \tag{4}
\]
For each leg use the two possible bends of NLD38-4. Every point $\xi$ on a bend at logarithmic depth $t\in[h_i,t_*]$ lies in a cone of fixed aperture at $\zeta_i$, choosing that aperture after the completion aperture. The posterior estimates of NLD38-3 therefore give
\[
 \begin{split}
 e^{F(\xi)-u}&\le
           \exp\{L+1-m_i t/(1+\delta)\}
                         &&(m_i t\le 10 T),\\
 e^{F(\xi)-u}&\le C_P e^L(1+m_i t)^{-P}+e^{L-N/3}
                         &&(t\le t_*).                               \tag{5}
 \end{split}
\]
Here $P$ is any sufficiently large fixed exponent, and $T$ an arbitrarily large fixed constant to be chosen. The first bound follows by taking the next positive integral deficit $A$ above $q-F(\xi)$, or using its size directly if it already exceeds $20T$. Use (7) there through all these fixed deficits. For the second use the same rounding through $N/2$ with (8) of NLD38-2 and a sufficiently small $b$ depending on $P$, using $t\asymp1-|Z_q(\xi)|$. The elementary inequality $A e^{b A}\le C_b e^{2b A}$ suffices. Larger deficits give the exponential remainder. These are implications for $F$ and hence bounds for the original short tests at these small physical coordinates. Constants and exceptional costs may depend on $L,P,T$ in what follows. The coefficient $C_P$ can depend on the chosen aperture, hence on $L$, but need not depend on $T$.

There is a final angular deletion. Whenever $h_i\le T/H$, require that the physical length of either bent arc from its endpoint through depth $2T/H$ is at most $e^{-2B}$. To impose it, use the cone of the completion angle and distortion on disks of fixed hyperbolic radius. The squared length is bounded by
\[
 \frac{C_{L,T}}{H}
       \int_0^{2T/H}|\Phi_q'(e^{-t}\zeta_i)|^2\,dt .
\]
The angular mean of the integral is bounded absolutely by the univalent area estimate on a fixed outer collar. Thus the additional integrated angle cost, before conditioning at the short stop, is bounded by $C_{L,T} N e^{4B}/H$. Incorporating it in the conditional angle selection of NLD38-3 changes only its fixed multiplier. Choosing $C_*$ large makes the sum of these costs negligible. This assertion holds regardless of $m_i$, but will only be needed on the capped alternatives of (4).

All the above events can therefore be imposed jointly on the remaining actual stopped pairs at total integrated cost $O_{L,P,T}(D_*\log^2 N)+o(1)$, by summing (3). The choices of completion angles only witness deterministic estimates for the two separate physical legs.

## 3. The two true legs

Use the initial points $a,b$ and the disjoint bends of NLD38-4. Its pseudohyperbolic separation and metric constants do not depend on the aperture of the selected completion angle. Choose $P$ larger than twice the power exponent in (2) of that note on $t\le t_*$, increasing it by 10 if necessary. After fixing the large $L$ choose $T$ much larger than $L$ and large enough for all tails below.

The Riemann formula on the true marked product is
\[
 0=Z(x,b)+Z(a,y)-\mathcal R(a,b)Z(a,b)
        -\int_a^x \mathcal R_\xi(\xi,b) Z(\xi,b)\,d\xi
        -\int_b^y\mathcal R_\eta(a,\eta) Z(a,\eta)\,d\eta ,            \tag{6}
\]
by the actual joint zero and NAP36-kernel. Here $Z=Z_j$ with transported determination, and the absolute values of the two leg entries are bounded by the corresponding $J_j$. We prove that after division by $e^u$ the two integrals are small and that the first term has modulus close to one.

For an uncapped leg with $h=h_i\le t_*$, $m=m_i<H/2$, begin with the regular segment of NLD38-4. Its physical speed in $t$ is at most $C D/h$ by the terminal Koebe estimate and distortion. For subsequent points through $t_*$, (2) there gives
\[
              |d\mathcal R|\le C(t/h)^C\,dt/t .
\]
The regular segment has the same bound by (1) there. This uses fixed constants independent of $L$ and $T$. Integrate first over $m t\le10T$ using the first line of (5). For the first leg set $z=t/h$. The full normalized cost here is at most
\[
 C\int_1^\infty z^C
       \exp\{L+1-z(1-\delta)(L-1)/(1+\delta)\}\,dz
                           \le C'/L .                                \tag{7}
\]
The constant in the last estimate is absolute for large $L$ because $\delta=L^{-2}$. For the second leg the same bound uses $4L-1$ and is exponentially small in $L$. For $m t>10T$ the first term of the coarse line (5) has normalized integral bounded by
\[
            C C_P e^L\int_{10T}^\infty z^C(1+z)^{-P}\,dz ,
\]
using $mh\ge1$ and now $z=mt$. This is arbitrarily small after increasing $T$. The exponentially small remainder in (5) is estimated below using (3) of NLD38-4.

For a capped leg $m\ge H/2$, suppose first that $h\le T/H$. Use the full initial portion through depth $2T/H$, whose length is at most $e^{-2B}$ by the final angular deletion. The displacement is $o(D)$, so (1) of NLD38-4 applies there and the crossing from $h$ to $2T/H$ covers the required fixed initial metric fraction. The normalized integral there is at most $C e^L e^{-B}$. Thereafter the bound $C(t/(2T/H))^C\,dt/t$ applies through $t_*$ by (2) of that note, and $m t\ge T$. Use the coarse line of (5), as above with lower limit $T$. If $h>T/H$ instead, the ordinary regular segment suffices and one starts already with $mt\ge T/2$; the same coarse bound with lower limit $T/2$ applies. This last case cannot occur on the first leg, since $F(x)\ge u$ and (7) of NLD38-3 gives $m_1 h_1\le(1+\delta)L$ for $h_1\le t_*$. In fact $h_1\le t_*$ by (2) of NLD38-3 for large $N$.

On each leg after the chosen initial portion the total metric length is $O(B+D_0+1)$. Indeed the starting physical circle has disk radius comparable to the capacity, and at the small-depth end either $h\gtrsim H^{-1}$ by (4), the cap case begins at $2T/H$, or the leg already starts at a fixed positive depth. At depths $t\ge t_*$ the barrier gives relative suppression $O(e^{L-c N/D_0})$, and the exponential remainder in the last line of (5) is smaller still. These factors absorb the total metric length and the common kernel bound
\[
         \exp\{C\sqrt{B+D_0+2}\log(B+D_0+2)\}
                              =\exp(o(N/D_0))
\]
from NLD38-4 (3), since $B\le2N^{6/5}$. Portions of the ordinary initial segment crossing $t_*$ have bounded integrated kernel cost by their length bound. The corner in (6) is also negligible by boundedness of both true entries on the fixed compact set of possible physical starts. The two weighted planes were never substituted for either scattering field in (6).

## 4. The winning anchor and the contradiction

We have $|Z(a,y)|\le e^{u-3L}$, since the partner's physical short test has not reached the lower level. For $Z(x,b)$ compare to the actual maximizing opposite test in the closed short annulus along a bounded path in that annulus, including an extra turn if needed to match the radial mark. Use the mixed equation on a rectangle whose other side runs from the indicated earlier point on the first bend to $x$. The mixed coefficient is uniformly bounded there by the radial separation. Its integrand after normalization is bounded by $C e^{F(\xi)-u}$ at every physical point on the bend. The earlier endpoint gives two short values, and possible square-root signs do not affect the final lower bound.

For the uncapped first leg choose the earlier point at depth $(1+c_0')h_1$ for a sufficiently small fixed $c_0'>0$ inside the ordinary regular segment. This is possible for large $N$ since $h_1=o(1)$, and $m_1 h_1\le(1+\delta)L$. By (4)–(5) the earlier relative short values are bounded by $C e^{-c'L}$, and the integrated cost is at most $C D/L$ by the speed estimate and the same exponential integral as (7). On the capped first leg choose depth $2T/H$. There $T\le m_1 t\le2T$, so the earlier values are negligible by the sharp estimate (5), and the entire length costs at most $C e^L e^{-2B}$. In either case $|Z(x,b)|/e^u\ge 1-C e^{-c'L}-o(1)$ after choosing $T$ sufficiently large.

Choose $L$ so large that the fixed bounds $C'/L$ and the decaying errors are together less than $1/4$, then $T$ so large that all the coarse tails are together less than $1/4$. For large $N$ this contradicts (6). All remaining paths have therefore been charged in §§1–2. The identical calculation applies to the exchanged projections and the other physical sign, proving (1).

The role of the full PDE in this proof is the exact two-leg kernel with the radial term and the terminal comparison to the full physical short annulus. The role of the actual joint path is the prior simultaneous short-test bounds, the common tube admission and the winner changes. A pointwise zero with arbitrary prescribed earlier radial paths as in NLR37-endpoint cannot pay for the required conditional exit estimates. No pure-plane uniqueness follows from (1). A mixed field would still require its own growth, compactness, activation and distant-gate arguments. In particular the logarithmic integrated bound is too large in N245 (2), and this note neither treats other continuation alternatives nor supplies the missing sign on a radial double cover.