# N156. No finite joint lower order at the isolated toroidal pair

Use the actual physical nested hypothesis with a toroidal inner body in the isolated-pair alternative of NTG-7 and NMQ. Fix the large-intersection component $V$ from NPH-1 reaching $x=1$, hence $|a|=\infty$, in the cusp $\zeta\to0$. Use its focus $e$, logarithmic coordinate $\eta=-\log(c-e)$ and the two full anchor profile maxima $M_+,M_-$ of NPH-4. The marks and frames are those of NMQ-1 and NPH-4. The estimates below include the real conjugate entry, with its incoming determination. In particular the two whole planes are $\exp(\pm k(a+c)/2)$.

We claim that a true match in this alternative forces
\[
       \liminf_{T\to\infty}\ \frac{\log\log\max(M_+(e^{-T}),M_-(e^{-T}))}{T}
                         =+\infty .                                  \tag{1}
\]
The finite alternative contradicted below only requires an upper bound at common radii in the sense of NPH-4. The maximum in (1) matters. No comparison of different lower-order subsequences is presumed. The proof removes integer slopes as well as noninteger ones under this common bound. This is an exploratory argument for a necessary condition. Neither that common bound nor the isolated-pair reduction is part of the question.

## 1. A weak penalty and a long row of translates

Suppose for an unbounded sequence of $T$ and a fixed $K$ both anchor bounds are
\[
                     \log M_\pm(e^{-T})\le\exp(KT).                    \tag{2}
\]
Use the same sufficiently large $R_1$ and fixed half-plane $\Re\eta>t_0>2$ as in NPH-5. In particular at $|a|\ge R_1$ and $\Re\eta>t_0$ on $V$ there is no lateral cut in the chosen $x$ disk or at a cusp boundary. In this half-plane define holomorphic nonvanishing functions
\[
             B(\eta)=1+\log\eta,\qquad B_T(\eta)=1+T^{-2}\log\eta,
\]
using the principal logarithm. For either $b=B,B_T$ put
\[
 U_b(\eta)=\max\left(0,\ \sup_{V,\ |a|\ge R_1\ \text{over }\eta}
                    \log\left|\frac{a}{R_1 b(\eta)}\right|\right),
 \qquad G_b(t)=\max_{\Re\eta=t}U_b(\eta).
\]
These functions have the same subharmonicity, compact vertical support on bounded $t$ ranges, and convexity as in NPH-5. In more detail, $|b|\ge1$ and grows to infinity as $|\Im\eta|\to\infty$ on bounded $t$ ranges. N152 bounds $|a|$ there as the opposite variable lies in a compact ordinary annulus. The positive part is attained on local finite projection charts by N149, NMQ and the absence of lateral exits. The positive-part cutoff kills the lower geometric edge. Thus one can take the continuous subharmonic maximum and compare it with its chords on vertical strips. The lower bound at the points NPH-3 (2) shows $G_B$ is unbounded, hence its limiting slope is positive.

The limiting slope $\beta$ of $G_B$ is finite. For completeness the normal-window argument of NPH-5 (7)–(9) uses only the following features of its former weight $\eta$. At a normal radius $t$, write $\beta(t)=G'_{B,+}(t)$ and choose a maximizing pair $\eta_0,a_0$. On a fixed $z$ disk with $\eta=\eta_0+z/\beta(t)$ the upper bound on
\[
    \left|\frac{a/B(\eta)}{a_0/B(\eta_0)}e^{-z}\right|
\]
is $1+o(1)$, and the weight quotient is $1+o(1)$. The latter follows here from $|B'/B|\le1/t$ locally with the corresponding lower real part. The former follows from convexity off a set of finite length as in NPH-5. Taking the subharmonic supremum of the positive real parts of the ratios, equal to one at zero, gives almost full area with a ratio close to one by the disk mean inequality. One can take this supremum with a harmless lower floor $e^{-G_B(t)/2}$ on each fixed disk so the geometric cut lies strictly below the floor. Hence one can force a sector in which a plane grows at rate $\exp(d |a|)$, $d>0$. The anchor estimate NPH-4 yields
\[
 d |a|\le \log M_\pm(e^{-(t+O(1))})+
                  C\sqrt{|a|}+ C\log(2+|\eta|).
\]
In this use the last term is absorbed since $|a|\ge c |B(\eta)| e^{G_B(t)}$. Take normal radii a bounded distance below $T$, with enough room for the disk and within a fixed interval eventually free from exhausting exceptional length. The bound (2) applies on the needed ordinary annulus, so $G_B(t)\le KT+O(1)$. Convexity gives $0<\beta<\infty$. No integrality assertion is needed below.

We have $G_B\le G_{B_T}\le G_B+2\log T$, since $|B_T|\le|B|\le T^2 |B_T|$. Fix $L_0>2$ so large that $\beta L_0>K+3$, and put $t=L_0 T$. Then $G_{B_T}(v)=\beta v+o(T)$ uniformly for $T/2\le v\le 3t$. By convexity all its slopes on $[T,2t]$ are $\beta+o(1)$ uniformly, by using secants of length a fixed small multiple of $T$. Choose a maximizing pair $\eta_0,a_0$ at $t$ and write
\[
      s=|a_0|=R_1 |B_T(\eta_0)|e^{G_{B_T}(t)},\qquad
                         J=\lceil s^2\rceil .
\]
In particular $\exp(KT)=o(s)$, and $\log(2+|\eta_0|)\le C T^2 |B_T(\eta_0)|=o(s)$. Choose $\varepsilon\in\{1,-1\}$ so that $\eta_j=\eta_0+\varepsilon 2\pi i j$ moves away from the real axis, $0\le j\le J$. For every fixed bounded $z$ range, uniformly for this entire list,
\[
 \frac{B_T(\eta_j+z)}{B_T(\eta_0)}=1+o(1),\qquad
                   \log(2+|\eta_j+z|)=o(s).                            \tag{3}
\]
Indeed the change of the logarithm in the numerator costs at most $C+2\log s$ before division by $T^2$, by the choice of direction. After division by $T^2|B_T(\eta_0)|$ this tends to zero since $\log s=O(T)+\log|B_T(\eta_0)|$. The second bound follows by addition and the same estimates. This construction does not presume an upper bound on the number of turns near the puncture.

## 2. Local suprema at moving translates

Write $G=G_{B_T}$ and
\[
       F_j(z)=\exp\{U_{B_T}(\eta_j+z)-G(t)-\beta\Re z\}.
\]
On each fixed disk these are nonnegative subharmonic functions bounded by $1+o(1)$ uniformly over the list. For **any** sequence of indices $j=j(T)$, pass to a subsequence on which the supremum on the unit disk tends to $p\in[0,1]$. Then on every fixed disk the supremum tends to the same number, and $F_j\to p$ in local area mean. To check this, circular disk maxima of a subharmonic function are convex in the log radius, by comparison with a radial harmonic function. A fixed increase between any two fixed radii centered at zero would violate the common upper bound on a sufficiently large fixed disk. This proves the assertion on concentric disks. A near-maximizer in the unit disk and the submean inequality on a larger disk centered at it now give the local area assertion and the claim on arbitrary disks. In particular consecutive unit-disk suprema differ by $o(1)$ uniformly, since translating $z$ by $\varepsilon2\pi i$ does not change the real exponent.

For $p>0$ one also has a *phase* statement. Choose a point $z_0$ of the unit disk approaching the local maximum and a root realizing the positive envelope there. Normalize the argument by a unit constant so this root makes
\[
                 \frac{a}{R_1 B_T(\eta_j+z)}e^{-G(t)-\beta z}          \tag{4}
\]
positive at $z_0$ after that rotation. The supremum of the real parts, with the small floor as above, is subharmonic and bounded by $p+o(1)$ on fixed disks, and is $p+o(1)$ at $z_0$. Disk means show that on asymptotically full relative area of each fixed disk some root realizes (4) within $o(1)$ of a single complex constant of modulus $p$ (after a subsequence for its argument). This does not make a holomorphic selection of the maximizer. The conclusion for $j=0$ has $p=1$.

We claim
\[
                 \sup_{|z|\le1} F_j(z)>1/2
                         \qquad (0\le j\le J)                         \tag{5}
\]
for all large members of the sequence. Otherwise choose the first failure and pass to a subsequence. By the consecutive comparison its $p$ is exactly $1/2$. On a common bounded $z$ range, select a point where the two phase statements, for $0$ and for the first failure $j$, hold simultaneously. Require also that the large root $a^{(0)}$ on the $0$ window has $\Re a^{(0)}\ge0.95s'$, with
\[
                s'=s e^{\beta\Re z},\qquad
                |a^{(j)}|=(1/2+o(1))s'.
\]
This is possible by varying $\Im z$ over a fixed interval of sufficient length and taking $|\Re z|<1$, using (3),(4). Avoid the polar projection exceptions for actual continuation, as in NPH-6. The opposite coordinate $c$ is exactly the same for both. We next check that these two points are incompatible with the positive plane.

## 3. A controlled retreat from a nonmaximal translate

Use the smaller starting point $a_*=a^{(j)}$, $\eta_*=\eta_j+z$, $t_*=\Re\eta_*=t+O(1)$. The key difference from a sole chord argument is to use the **local** maximum for a first fixed traverse and use the full upper chord only afterwards.

In the rectangle
\[
     T<\Re\eta<t_*+1,\qquad |\Im(\eta-\eta_*)|<C_4t_* ,
\]
take the affine chord $L$ of $G$ at $T,t_*+1$ and use its affine holomorphic extension. Its slope is $\beta+o(1)$. Stop the $\eta$ Brownian motion upon leaving the rectangle or when $|a|=R_1|B_T(\eta)|$. As in NPH-6, compactness for each fixed $T$ and polarity give a lift up to the stop. We have
\[
 Q=\frac{a}{R_1 B_T(\eta)}e^{-L(\eta)},\qquad |Q|\le1,\qquad
                   |a|\le C s' .
\]
For the last bound $B_T(\eta)/B_T(\eta_*)=1+o(1)$ uniformly in the rectangle, since the arguments have positive real part at least $T$ and their distance is $O(T)$, and $L(t_*)=G(t_*)+o(1)$. The nonnegative harmonic deficit $-\log|Q|$ is at least $G(T)\ge cT$ on the geometric lower cut. At the start $|Q_*|\to1/2$.

First use a fixed thin tube running left to $t_*-D$, for a large fixed $D>2$. Impose the additional stop on leaving that tube, choosing its sides so that the right edge is strictly to the left of $t_*+1$. On this entire bounded window the upper bound for $|Q|$ is $1/2+o(1)$, by §2 for this sequence of indices and the fixed-size chord comparison. The stopped holomorphic martingale has mean-square displacement $o(1)$ from $Q_*$, by subtracting the initial squared modulus from the terminal second moment. Hence with probability bounded below it traverses the tube to the left with $Q$ staying within $o(1)$ of $Q_*$ and without hitting the lower cut. Indeed free Brownian traversal has fixed positive probability, and the lower cut would require $|Q|$ to be exponentially small. The tube's rightward width can be taken so small that along this successful part
\[
                           |a|\le 0.6 s'.
\]
The new chord deficit is bounded by a fixed number, say 2, **independent of $D$** for all sufficiently large $T$ depending on $D$.

From the left end of the tube use the event of reaching $T$ before returning to $t_*-D/2$ or leaving the vertical buffer. Its free probability is at least $c_1D/T$ by the interval formula and the half-plane vertical displacement bound of NPH-3, with $C_4$ large enough, uniformly for fixed $D$ and sufficiently large $T$. The loss from the lower cut is at most $2/(cT)$ by optional stopping of $-\log|Q|$ **from this new point**. Choose $D$ large enough that the former exceeds twice the latter. On this second traverse $|a|/s'\le 2\exp(-\beta D/3)$ by the global chord, which may be made below $0.6$ as well. Thus the event of reaching $T$ while keeping $|a|\le0.6s'$ has probability at least $b_D/T$ for some $b_D>0$. In particular the price of the narrow initial tube is not compared to an unconditional error of order $1/T$.

The same statement, with bound $2s'$ in place of $0.6s'$, holds at any regular start in the $0$ window realizing the phase statement there with relative error $o(1)$, regardless of the phase. Use the identical proof with initial local maximum one. The constants need only be fixed for each of these two applications. In either case $\log(2+|\eta|)=o(s')$ throughout the stopped path by (3). In the cusp basis the complementary coefficient has magnitude the fixed $m>0$ of NPH-1, and other coefficients cost at most $C(1+|\eta|)$. This follows by continuing the chosen $\log\zeta$ along the component. The bounded-sector basis changes are a fixed matrix and the cusp shear, and the scale sign is immaterial. The integration constant of the reference comparison is fixed on the initial cusp component, since a loop has zero cusp winding by NMQ-4. The comparison between $\eta$ and $\pm\ell$ has the fixed analytic unit correction in NPH-5.

## 4. Reverse estimate on an entire annulus in the large variable

Write $u_0=0.6$ for the first application and $u_0=2$ for the second. Stop additionally at $|a|=u_0s'$ (or an arbitrarily small fixed increase, using strict margins in the preceding choices). For any fixed sufficiently large test factor $C_7$ the weighted transported cosine column $Y(q,c)$ at the starting $c$, in either entry where (2) is known, satisfies
\[
   \log^+\sup_{R_2+2\le |q|\le (C_7-1)s'}|Y(q,c)|
                          \le (ku_0/2+o(1))s'.                       \tag{6}
\]
The square root in this column is $\sqrt{(q-c)/2}$ as in NPH-6. We recall the estimates to check the dependence on $C_7$ and on the large winding. Use $R_2$ large and fixed, with $R_1>R_2+3$ allowed from the beginning. Along the moving root the weighted profile equals the negative of the weighted entire entry. Hence the anchor value costs a polynomial times $\exp(ku_0s'/2+C\sqrt{s'})$ by the plane and the compact sine layer. For $Z=Y_q$ on $R_2<|q|<C_7s'$ the differential is exactly
\[
                  dZ=\tfrac14(k^2+(q-c)^{-2})Y\,dc .
\]
This is the radial-weighted equation and does not impose an extra radiation condition on a cut. Apply NPH-6 (16)–(18) with
\[
 \mu=\max(1/s',\sqrt{e^{-T}/s'}),\quad
 E=\int |Z|^4 e^{-4\mu\sqrt{|q-a|^2+\mu^{-2}}}\,dA(q),\qquad
 D_0^{1/4}=(s')^C\exp(ku_0s'/2+C'\sqrt{s'}).
\]
Here the constants in the polynomial and $C'$ may depend on $C_7$. The two-sided drift bound and martingale bracket bound for $\log(E+D_0)$ are constant multiples of $\mu^2d[a]+\mu^{-2}d[c]$. They follow from the primitive bound (17) there on the annulus, the anchor value, the Itô formula and the mixed derivative. Their expected total is $O_{C_7}(1+s'e^{-T})$ by the bounded coordinate clocks in expectation. For any fixed $\gamma>0$ the probability of displacement exceeding $\gamma s'$ is $o(1/T)$ by the drift and martingale maximal bounds. The test factor can be arbitrarily large but fixed before taking $T$ to infinity.

At a successful retreat endpoint the full anchor bound (2) and the rectangular Goursat estimate of NPH-4 give a log cost $\le \exp(KT)+O_{C_7}(\sqrt{s'}+\log s')+o(s')=o(s')$ on the annulus, also for the derivative by Cauchy with fixed buffers. The last term includes $\log(2+|\eta|)=o(s')$ for the actual mark. Therefore the success probability $b_D/T$ bounds the *deterministic starting* value of $\log(E+D_0)$ by $4(ku_0/2)s'+\gamma s'+o(s')$. Removing the weight costs $O_{C_7}(1+\mu s')=o(s')$ in logarithm. Area mean and integration from the true anchor give (6), since $\gamma$ is arbitrary. The leading constant is independent of $C_7$.

In the comparison yielding (5) the change to the larger point is at most a common sign and a fixed multiple of $j$ times the short period. Indeed the difference in the two lifted logarithms is $\varepsilon 2\pi i j$. The analytic unit for the change from $\zeta$ to $c-e$ is fixed on the small $x$ disk, and does not wind there. The short period is holomorphic across $c=e$ at the ordinary anchor and costs $\exp(O_{C_7}(\sqrt{s'}+\log s'))$ by the compact continuation estimate in NPH-6. Thus (6) for the plus entry with $u_0=0.6$ persists as an upper bound with the same leading constant at $a^{(0)}$, since $j\le J$. The entire sine term has the same subexponential bound as before. The prescribed plus plane has log modulus at least $0.95 ks'/2+O(1)$ there. The simultaneous zero is impossible. This proves (5).

## 5. Charging all translates to a single zero count

By (5) and §2, uniformly over $0\le j\le J$, on all but $o(1)$ area of $|z|<1$ there exists at least one root in the $j$ window with
\[
             c_1s\le |a|\le C_1s,\qquad
                      c=e+\exp(-\eta_0-z) .                            \tag{7}
\]
Here $c_1,C_1>0$ are fixed. Otherwise take an offending sequence of indices and apply the area conclusion with $p\ge1/2$, using (3). By integration, choose a common $z$ satisfying (7) for at least $J/2$ different indices, and also realizing the $0$-window maximum to $o(1)$ in (4). Projection-critical or singular values and their translates may be avoided, by countability. The normalized points have distinct projected $a$'s, since the logarithm on $S$ is single-valued with its correction on this disk and a regular projected germ has just one marking. Equivalently use the nonzero shear intersection as in NPH-5. In the rest of the proof fix this $c$ for each $T$. 

Choose the unweighted complementary and short periods $P,D$ on the large annulus in the first variable, with $D$ the one regular at the focus. Write $P^w=\sqrt{(q-c)/2}P,\ D^w=\sqrt{(q-c)/2}D$. These are single valued in $q$ there, since a full large turn acts by $-I$ canceled by the weight. The comparison with the actual $0$-window mark in (6) at $u_0=2$ gives
\[
        \log^+\sup |P^w|\le C_2s+o(s),\qquad
        \log^+\sup |D^w|=O(\sqrt s+\log s) .                          \tag{8}
\]
Indeed its complementary coefficient has absolute value $m$, and the other has log cost $o(s)$ by (3). We may choose a bounded-sector convention extending the regular column at $c=e$, since any remaining change to its complement costs at most the indicated shear term. Both entries are included. On every fixed enlarged annulus $\epsilon_1s<|q|<C_3s$ the constant $C_2$ can be taken independent of the outer factor $C_3$, choosing $C_7$ in (6) accordingly and using $s'/s$ bounded above and below. The constant in the short estimate may depend on these factors.

Let $H(q,c)$ be the unweighted entire pair with its planes. Each point (7) is a zero of the single holomorphic function
\[
       \mathcal D(q)=
       \frac{q-c}{2}\det(H,D^w)^2 - m^2\det(P^w,D^w)^2 .              \tag{9}
\]
In fact taking the determinant with $D^w$ removes the short coefficient and squaring removes the scale sign. No derivative of a period with respect to the small coordinate is used here. The bound on each fixed rescaled annulus is $\log^+|\mathcal D|\le C_4's$. We verify a lower test as well.

The minus entry $D^w_-(q,c)$ is not the zero germ. Otherwise the short angular period on this entry would vanish by continuation, and the elementary nonparallel collision monodromy of the two cycles would make both periods zero. But the physical cosine entry is nonzero, since a compact source with zero exterior cosine gives an entire physical scattered wave (the remaining sine layer), impossible for the outgoing or conjugate incoming determination of an obstacle with nonvanishing plane trace. The short germ is regular across $c=e$ on the large outer $q$ annulus by the regular companion construction of NPH-6, continued there by the same rectangular equation. Choose one fixed large $q_0$ for which it is not identically zero in $c$. Its Taylor expansion at $e$ gives
\[
                  \log |D^w_-(q_0,c)|\ge -C(1+T)
\]
since $-\log|c-e|=t+O(1)$. Take $L$ a large fixed positive number and the disk $|q-Ls|<Ls/8$. At some point of this disk $\log |D^w_-|\ge-o(s)$ in the sense of a lower bound $-C_L(\sqrt{s}+T+\log s)\log s$. To prove it, choose a fixed inner radius below $|q_0|$ in the region of the large-variable continuation, and outer radius $3Ls$. Up to the outer circle the log upper bound is $O_L(\sqrt s+\log s)$ by the same regular compact estimate. Brownian motion from $q_0$ reaches the small test disk before either annulus rim with probability at least $c_L/\log s$. One can first hit modulus $Ls/2$ by the annular probability formula, then use a fixed rescaled tube probability to the test disk, uniform by compactness on that circle. Apply the subharmonic inequality at $q_0$ with a smaller closed test disk. This proves the lower assertion since $\log s\ge cT$.

At this point $\sqrt{(q-c)/2}\det(H,D^w)$ has modulus at least $\exp((7kL/16)s-o(s))$ up to subexponential factors. Indeed the plus plane multiplies $D^w_-$, and the minus plane and the sine layers cost at most $\exp(o(s))$ there. On the other hand the second determinant in (9) costs at most $\exp(C_2s+o(s))$. Choose $L$ large enough, using the independence of $C_2$ from the outer test factor. Thus $\log|\mathcal D|$ has a lower bound zero at a point in a fixed compact rescaled annulus, and (9) is not identically zero.

In the variable $q/s$ a fixed finite chain of overlapping disks inside a slightly enlarged annulus now gives a lower bound $-C s$ on the log maximum in every disk of a finite cover of $c_1\le|q/s|\le C_1$, by three circles as in N151. Jensen centered at points of these lower bounds yields $O(s)$ zeros counting multiplicity on the entire indicated annulus. This contradicts the at least $\lceil s^2\rceil/2$ different roots of (7). It proves (1).

### What this leaves

The entire argument after NPH-4 would also work with much later, unbounded individual growth scales if both weighted profiles could be controlled at a suitable reverse stopping circle. Here (2) was used simultaneously, especially for (8). No sector supporting just one of the signs has been substituted for that condition. The proof also uses the finite slope of the weakly penalized envelope from §1. Superlinear growth of that envelope is not excluded by this argument. The planes, their opposite signs, the regular short cycle, and their sizes on large first-coordinate sectors are essential. Neither arbitrary smooth admixtures nor unconstrained source truncations satisfy the estimates by assumption. No assertion on a full matching pair in the remaining cases follows from the zero count.
