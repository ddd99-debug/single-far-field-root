# N319. A growing disk and a two-root differential at an ordinary high gate

Work under N317 with $\eta=S^{-1/4}$, $d=2$. In particular the full high pair is present, $\Delta=o(S)$ throughout the ordinary band with probability tending to one. Fix either sign, use $g=\sigma h$ with $h=k/2>0$, and choose a level $L$ independently and uniformly on a fixed nonempty interval $[J S,(J+1)S]$ with $hJ>C_0+1$. Stop on the **first tag** $Q=q_1$ at $\sigma\Re Q=L$, before the ends of a fixed radial band. All following conclusions on this event have failure probability tending to zero, without dividing by the probability of the event.

Use $D=\Delta^2$, $M=(q_1+q_2)/2$ and
\[
 B=\Delta\left(\frac{q_1'-a'}{q_1-a}-\frac{q_2'-a'}{q_2-a}\right),
 \qquad
 T_g=(M')^2\left\{\tfrac12(1-a'/M')D'-(a'/M')'D+\frac{B}{2g}\right\}.   \tag{1}
\]
This is the two-slot cubic differential used in NCY43-09, with an immaterial common numerical factor omitted. The scalar representative when primes are in $a$ is denoted by $T_g^a$. The expressions in (1) extend across branching as long as the two roots stay high: the denominators $M'$ cancel on expansion and the other denominators can be handled as in N315. The change rule follows directly since $a'/M'$ is invariant. At the gate,
\[
       |D|\ge c,\qquad
       |T_g^a|\le C e^{3b}|D| S^{.1},\qquad
       |T_{-g}^a|\ge c e^{3b}|D| S^{.9},                            \tag{2}
\]
with $b=-\log\mathrm{dist}(a,L_{\rm miss})$ at the gate. The lack of a power bound on the derivative of the physical inverse chart is important here. We use the true coordinate $a$ throughout and take one more order of accuracy than the leading root comparison.

Use a small fixed $e=10^{-6}$, $R=S^{1-e}$ and $m=S^{1-3e}$. All constant buffers can depend on the fixed parameters. We give the construction and estimates in detail.

## 1. The inverse at the last ascent

Use the polylogarithmic list of normalized physical disks from N317, with the smaller segments contained in $|z|\le1/2$ and a fixed larger buffer, made independently of $L$. Up to the high-probability cutoffs the full monic equation has a fixed power bound in each buffered disk. Use the polynomial inverse argument of NCY43-04 locally with these coordinates. We recall the points needed. Approximate the quadratic coefficients by Taylor polynomials of degree $O(\log S)$, with precision an arbitrarily high fixed inverse power. Exclude in the $Q$-plane the critical and exceptional values from projection of the square-free polynomial curve, including losses of degree and constant components. Their list is $O((\log S)^2)$ by discriminants. Outside disks of radius $20R$ about these values, bounded inverse branches of the polynomial are analytic on a buffered $Q$ disk of radius comparable with $R$, with derivatives $O_j(R^{-j})$. For the bounded/large separation, on a disk without exceptional values each inverse branch is regular; to ensure that one small at the center does not become unbounded on the buffer one also excludes images of a finite selection of fixed outer $z$ values as in the local proof of NCY43-04. This supplies bounded branches and control of the large product there. In particular any true position in $|z|\le1$ on a smaller $Q$ disk is within $S^{-A}$ of some such bounded inverse, with arbitrarily large fixed $A$. This conclusion uses monicity in $Q$ even when an inverse leading coefficient is small (NCY43-04, local estimate (1)). All cutoffs are obtained from the disk and its fixed original polynomial, independent of the selected level. Since $R/S=S^{-e}$, uniform level choice avoids all the exceptional real intervals also after translation to $L-m$.

At first passage of $L-m$ by the tag use the containing disk. Write $Q_0$ for the tag there, $Q_f$ for the final tag at $L$. The intervening high excursion stays inside $|Q-Q_0|<R/(\log S)^3$ apart from probability tending to zero, by the ordinary planar line test since $m=o(R/(\log S)^3)$. The inverse diameter estimate NCY43-04 (2) then prevents escape from the buffered low disk during this excursion. As in NCY43-06 §1, there is a **single** analytic approximant $a_*(Q)$ on $|Q-Q_0|<cR$ matching the whole excursion to arbitrarily high polynomial accuracy in the normalized low variable. Indeed any two different bounded branches have a nonvanishing difference. Harnack for its negative log after a fixed normalization propagates a contact within $2S^{-A}$ to a bound $C S^{-c'A}$ on the smaller disk. Join intersecting closed tests along the motion, using only $O(\log S)$ distinct indices. The same observation applies to any further genuine connected continuation within the buffers. Each $a_*(Q)$ on this smaller disk has at least one genuine high root $Q'$ with $|Q-Q'|\le S^{-100}$ by monicity in $Q$ and polynomial approximation. Here and in all endpoint transfers increase the initial fixed powers to pay for any polynomial factors from the bounded coefficients. In physical units, with $r$ the initial low disk scale,
\[
  |a_*^{(j)}|\le C_j r R^{-j}\quad(j\ge1),\qquad r\le C .
\]
The initial position and $a_*(Q_0)$ can be joined in the ordinary low domain by a segment of arbitrarily high power smallness in the normalized coordinate. Every point on it admits a true root within $S^{-100}$ of $Q_0$ by polynomial perturbation. N317 (1) at that earlier time gives log price $h(L-m)+O(S^{.65})$ on the desired fixed scaled test annulus for the present sign. It remains an upper bound, up to an additive constant, at $a_*(Q_0)$ by the mixed equation applied on that tiny segment, using the nearby genuine root for the primitive and a length $O(S)$ for any test path. The signed budget in N317 here uses **only the first tag**.

## 2. A local calculation on the approximant

Put $Z(t,Q)=Z_g(t,a_*(Q))$, $p(Q)=\sqrt{Q-a_*(Q)}\,e^{g(Q+a_*(Q))}$. Use a buffered rectangle around the last ascent with horizontal direction $\sigma$ and vertical direction imaginary, running from $Q_0$ to $Q_f$ with vertical margin $4m$ and extending horizontally to level $L+2m$. Its width in the vertical direction is $o(R)$. For the tests below work in a fixed scaled annulus containing this rectangle with large fixed margins. Take the sup of $|Z_t|$ with moving weight $\exp(-\theta\,\mathrm{dist}(Q,t))$, $\theta=S^{-1+6e}$ as in N317. The known nearby genuine root gives the weighted primitive estimate
\[
              \|Z\|\le C |p(Q)|+C\theta^{-1}\|Z_t\|,\qquad
                       Z_{tQ}=a_*' V Z .                            \tag{3}
\]
The vertical transfer on the line through $Q_0$ adds at most $O(\theta R+R S^{-1+e}\theta^{-1})=o(m)$ in log, using the same Gronwall estimate as N317. On the horizontal travel the homogeneous exponent per unit distance is at most $C(\theta+S^{-1+e}\theta^{-1})=o(1)$; the forcing is $C S^{-1+e}|p|$. Since $|p|$ grows at exponential rate $h$ up to bounded factors, after horizontal advance $m/2$ the weighted derivative is $\le C S^{-1+e}|p|$. These estimates hold throughout a $Q$ disk of radius $c m$ about $Q_f$. In particular
\[
         Z(Q,Q)=\epsilon p(Q)(1+O(S^{-90})),\qquad \epsilon=\pm1,    \tag{4}
\]
by the tiny displacement to $Q'$, the actual root identity, and the sine estimate. Continuity gives the same sign on the whole disk. No actual approximate root has been substituted for an exact one in the mixed differential equation.

Unweighting (3) on a fixed small scaled $t$ disk about $Q_f$ costs $\exp(C S^{6e})$. To avoid that loss in a logarithmic derivative use the analytic function
\[
 Y(t,Q)=\frac{Z(t,Q)}{\epsilon p(Q)}
                     \exp(-g a_*'(Q)(t-Q)).
\]
It is bounded by $\exp(C S^{6e})$ there and $Y(Q,Q)=1+O(S^{-90})$. We claim
\[
       |Y-1|\le C S^{-1+20e},\qquad |Y_t|\le C S^{-2+20e}             \tag{5}
\]
on a smaller $Q$ disk with the same $t$ disk. To prove this let $P=\log(\epsilon p)+g a_*'(Q)(t-Q)$ with any local log. Its derivatives satisfy
\[
 P_Q=g+O(S^{-1+2e}),\quad P_t=g a_*',\quad
 E=a_*'V-P_{tQ}-P_t P_Q=O(S^{-2+3e}).
\]
The cancellation uses $V=g^2+1/(4(t-a_*)^2)$. Hence
\[
                 (Y_t)_Q+P_Q Y_t=-P_t Y_Q+E Y .
\]
If the current sup of $Y$ is $B_*$ on a buffered $Q$ disk, Cauchy with loss $w=S^{1-14e}$ bounds $Y_Q$ on its shrink by $C B_*/w$. Integrate the displayed equation on a horizontal segment of length $w$ ending at each point of a $3w$ shrink. The initial $Y_t$ bound can always be taken as $\exp(C S^{6e})$ by (3) and the explicit normalization. The homogeneous term costs $\exp(-h w/2)$. Therefore
\[
              |Y_t|\le C S^{-2+15e}B_*+e^{-h w/3}.
\]
Integrate in $t$ from $Q$ using (4). This replaces the sup by at most $2+C S^{-1+15e} B_*$. Iterate $\lceil S^{8e}\rceil$ times: $S^{8e}w=o(m)$, and the factor raised to this power absorbs the initial exponential bound. One more step proves (5). In particular with $t$ near the other high root as well as the first,
\[
                Z_t/Z=g a_*'(Q)+O(S^{-2+20e}).                      \tag{6}
\]
The proof only needs $r=O(1)$, not $r\le S^{-\gamma}$.

## 3. A disk of true low positions

Return to the actual low argument $a_f$ at the gate and write $z=(a-a_f)/r_f$, $r_f=e^{-b}$. The earlier normalized disk has comparable physical scale and a fixed buffer at this point. We need quantitative control of both roots on a whole $z$ disk.

On $|z|\le S^{-e}$ the product of the moduli of the opposite disk values is comparable with $S^{-2}$. Indeed the negative log of this product is positive harmonic, with center value $2\log S+O(1)$ and variation $O(S^{-e}\log S)$ there by interior estimates. The two values both tend uniformly to zero on this disk: their bounded symmetric analytic coefficients give the root displacement estimate $O(S^{-e/2})$ from their central positions. Hence the physical roots are uniformly large, their modulus product is comparable with $S^2$, the smaller modulus is $O(S)$, and even the larger is $O(S^2)$.

Let $B(r)$ denote the maximum of both physical moduli on $|z|\le r$, for $r\le S^{-e}$. For tests $2t_0\le|t|\le 2B(r)$, initial at $a_f$, the global bound in N317 gives log derivative price $C S+2\eta B(r)$ by area mean. At any point along the low radii use the available smaller root of size $O(S)$ to bound the primitive value by $\exp(C S)$, and integrate along exterior test paths of length $O(B(r))$. Gronwall from the center with physical travel $O(S^{-e})$ therefore bounds the full log price on this disk by
\[
                  C S+C (\eta+S^{-e}) B(r).
\]
Both actual signs are available. At a root whose signed height exceeds $C'\sqrt{B(r)}$ in the growing sign the plane dominates the sine term, after fixing $C'$ sufficiently large. Thus the largest absolute real part is at most $C S+C S^{-e}B(r)$, including the other case since $\sqrt{B(r)}=O(S)$. The root sum is holomorphic and bounded by $O(S)$ at the center. The real-part estimate and the disk Borel–Carathéodory inequality bound the sum on the half disk by $CS+C S^{-e}B(r)$. Since one root is always $O(S)$, this gives
\[
                   B(r/2)\le CS+C S^{-e}B(r).
\]
Iterate a fixed number greater than $3/e$. The resulting bound on $|z|\le c S^{-e}$ is $CS$. This step uses the whole two-root product, as well as the actual two opposite signs at large tests.

On $|z|\le S^{-40e}$ Cauchy on symmetric coefficients and quadratic root perturbation now bound the movements of either root by $O(S^{1-19e})$ up to a fixed factor. This includes connected clusters if the initial disks overlap. In particular the continuation of the first label stays in the $Q$ disk of (5), and the second stays in the fixed scaled $t$ disk of (6) since $\Delta(0)=o(S)$ by N311. Continue along ordinary paths in this $z$ disk. The coherent inverse observation of §1 gives
\[
                       |a_*(q_1(z))-a(z)|\le r_f S^{-100}
\]
throughout (increase all previous approximation orders in advance if needed). The two roots at the approximant and at the true point can be matched with errors $O(S^{-90})$, using monic perturbation and the polynomial bounds with sufficient extra precision. For the approximant position itself (6) excludes two roots within some fixed small distance of one another. Indeed at a true root over the approximant the normalized odd value is nearly constant on a small fixed test disk, and the square root times the plane has logarithmic derivative $g+o(1)$ there. As in N313 the corresponding scalar root is simple and unique. This excludes projection ramification there as well: a simple scalar root can carry at most one graph germ over the low argument, and the other sign of the half-sum is separated. Thus the matched true roots are separated by a fixed constant on the whole disk by continuity and no ramification or crossing can obstruct the continued labels. This argument can first be made until a possible first collision, since the inverse closeness holds on the whole preceding path and persists at its limit. As the disk is simply connected the two true labels can now be taken holomorphic on it.

Use primes in $z$ temporarily. On a slightly smaller disk Cauchy gives $|q_j'|\le C S^{1+40e}$. Differentiating the coherent inverse estimate gives $a_*'(q_1)q_1'=r_f(1+O(S^{-80}))$, so $|q_1'|\ge c S^{1-e}$ by §1. Integrate (6) between the matched approximant roots. The difference of logarithms of the two genuine plane factors includes the radial logarithm and an integer depending on the marks. The sine error is exponentially small throughout the test disk since it lies in the signed growing region. Transfer the endpoint expressions by the matching just proved, with $a(z)$ in the radial quotient and $r_f/q_1'$ in place of $a_*'$. We obtain
\[
 \Delta(1-a'/q_1')+\frac1{2g}\log\frac{q_1-a}{q_2-a}
              =\frac{\pi i n}{g}+O(S^{-2+21e}|\Delta|),\qquad n\in\mathbb Z .
                                                                    \tag{7}
\]
Here the log is the small branch around one. Use of (6) in the integration is relative, since (5) makes $Y$ nonzero throughout. The endpoint transfers require closeness of the coordinates and roots, not of uncontrolled low derivatives of the fields. The signed integer in (7) is constant by continuity because $|\Delta|\le C S$, and it is nonzero by separation and (7).

## 4. Removing that integer

By (7) the modulus of $\Delta$ is comparable with its central modulus on the disk, and
\[
 |\Delta-\pi i n/g|\le C S^{-1+e}|\Delta|.
\]
Cauchy on a smaller disk yields $|\Delta'|\le C S^{-1+42e}|\Delta|$. Hence $|M'|\ge c S^{1-e}$, and replacing $q_1'$ in (7) by $M'$ costs at most $C S^{-2+45e}|\Delta|$, using $|\Delta|\le C S$. Differentiate this analytic estimate on a smaller disk, multiplying by $\Delta(M')^2$. It gives
\[
                      |T_g|\le C |D| S^{170e}.
\]
Indeed differentiation costs $O(S^{40e})$ and $(M')^2$ costs $O(S^{2+80e})$. Next
\[
 B=\frac{(M-a)\Delta\Delta'-(M'-a')D}{(q_1-a)(q_2-a)}.
\]
The first numerator term is $O(S^{42e}|D|)$ and the second has modulus at least $c S^{1-e}|D|$. Thus $|T_g-T_{-g}|=|(M')^2B/g|\ge c |D| S^{1-3e}$. Returning to the physical coordinate multiplies the two scalar representatives by $e^{3b}$. This proves (2). All implicit constants may depend on the fixed band and initial allowance, and no fixed bound on the integer in (7) was taken.

The test is local at a randomized real gate on an ordinary excursion. Its upper bound alone is not a contradiction. Across all intermediate regions with the given scaled bands one also has
\[
                \log^+|T_{\pm h}^a|\le 3 b+C\log S                  \tag{8}
\]
by the disk estimate for the symmetric coefficients of N315, now with up to two derivatives and total differential degree three. For fixed band constants the coefficient of $\log S$ can be taken absolute for large $S$, since the opposite height sum at the center is always $2\log S+O(1)$ and Harnack on the half disk costs at most three.
