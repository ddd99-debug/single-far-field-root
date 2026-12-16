# NCJ50-04. Recurrent degeneration or arbitrarily accurate inverse Möbius windows on the genuine motion

Use the one-sheet finite expanding case of N396 and a first unpriced edge of a finite word from a genuine mark. In particular this applies at the first possible length $m+1$ with the full survivor interpretation there. Keep one of the eligible fixed pressure representations of NSP49-01 and the actual final segment in its regular charts. In the log coordinate $z$ of the penultimate projection and $w$ of the last projection put
\[
       \omega=\frac{\Im z}{\Im w}\frac{dw}{dz}.
\]
Use the ordinary holomorphic derivative, with its **phase**. Let $W_p,H_p$ denote the angular graph and the intrinsic primitive of NSP49-01 normalized at the current ordinary point $p$, both in moving half-plane frames with positive real scaling and centers at $i$.

On a.e. such genuine motion at least one of the following is necessary.

* There is a sequence $p$ tending to the end with $H_p\to0$ on every compact relative disk. For a two-term representation both earlier normalized univalent physical charts then agree in the limit and the normalized coefficients are opposite on any further convergent subsequence.
* There is a sequence of **actual ordinary times** tending to death with
\[
                \omega\longrightarrow-1,\qquad
                W_p(\zeta)\longrightarrow-1/\zeta                  \tag{1}
\]
locally uniformly in $\mathbb H$. In particular relative inward height increases arbitrarily closely to its maximum possible factor throughout arbitrarily long fixed windows, and the radial phase reverses. This is stronger than the existence of a point at which $\Re\omega\le0$ and does not mean that the limiting graph has a critical point.

The second conclusion is needed only if degeneration in the first alternative is absent; both are allowed. All assertions concern the actual projection motions. The pressure need not be defined on their entire ideal boundary.

## 1. Detecting a nonidentity limit at ordinary times

Use the original marked input log coordinate $u$, the single bounded density $h_j$ of N396 for the word, and the notation of NCJ50-01. On the unpriced event $h_j(x)=0$ and $L_n(x)\to\infty$ at its terminal input angle $x$. By NCJ50-02, at a.e. such input the set of dyadic indices
\[
          \mathcal I(x)=\{n:\ S_{n+1}(x)\ge 0.9 S_n(x)\}
\]
is infinite. All choices of angular charts and measured lists may be made countably as in N396. In particular this test depends only on the angle and on the fixed list choice.

For each fixed $\delta>0$ the original projected Brownian path a.s. has first hits $u_n$ of height $r_n=2^{-n}$ with $|\Re u_n-x|\le\delta r_n$ infinitely often in this set, whenever the set is infinite. Here the first hits can be taken from a disk Brownian start and the angle distance is local. To check the selection assertion, first start at the center. Given the exit angle $x$, the angle at the first hit of radius $\exp(-r_n)$ has conditional density given by the Poisson kernel at that radius translated to $x$ (rotation invariance and the strong Markov property). Thus each indicated success probability is bounded below independently of $n$ for all large $n$. For two such levels $n<n'$ the joint density of their angles $\theta,\theta'$ conditional on $x$ is the product of the Poisson kernels with radii $\exp(-(r_n-r_{n'}))$ and $\exp(-r_{n'})$ centered successively at $\theta',x$, in backward order. In particular conditional on the later small-angle success, the earlier success probability differs from its unconditional-given-$x$ probability by $O_\delta(2^{n-n'})$ when $n'\ge n+1$. Indeed the center changes by at most $\delta r_{n'}$, the height by $r_{n'}$, and the angle and height derivatives of the kernels at comparable height are $O_\delta(r_n^{-2})$ on the earlier test interval. Integration over that interval gives the bound. Consequently the number of successes in any first $N$ indices of the selected infinite set has conditional variance $O_\delta(N)$, and its conditional mean is at least $c_\delta N$ for large $N$. Use Chebyshev along squares. For a fixed ordinary interior restart the final assertion is the same by conditioning at a fixed intermediate circle, where the first-hit density from that start is absolutely continuous relative to the centered law. Compact-source and finite-lift null transfers use N361. We have never conditioned a fresh pressure trial on its desired terminal angle.

Take a subsequence of these successful hits with $\delta\downarrow0$. At a dyadic depth the N392 graph agrees at the actual first hit and on fixed normalized neighborhoods containing $x+i r_n,x+i r_n/2$. For clarity, for the integer natural-log scale in N392 choose the next coarser depth. Between these consecutive comparable first hits the path remains above the finer depth. It also stays inside the larger side of the cap a.s. eventually, by the half-plane excursion bound $O(r_n/r_n^{.99})$ and summation, using the first-hit horizontal bound of N396. Equivalently use the cap construction with dyadic depths. No excursion after the first hit is needed.

Normalize the total angular graph from the original input at $x+ir_n$, with its output real center subtracted and height scaled to one. N396 gives imaginary part at least $0.9-o(1)$ at $i/2$, since the error in each height is $O_x(r_n)$ and $L_n\to\infty$. The normalized graphs on exhausting compact sets therefore have a subsequential nonidentity limit. Replacing the base by $u_n$ leaves that limit unchanged, by the $o(1)$ shift in relative coordinates and normality. At these actual times all earlier steps have finite positive dilation because this is a first loss. The normalized earlier angular maps converge to the identity by NSP49-01 §1 (or N394 on the forced segment). Thus a subsequential limit $W$ of $W_p$ is not the identity.

## 2. A polar charge has a point-mass rescaling

If the intrinsic primitive limit at the selected centers is zero we have the first alternative. Otherwise take the joint convergent subsequence of NSP49-01. The disk normalization of $W$ satisfies NCJ50-03. On the upper half-plane write
\[
    V(x,y)=\Im W(x+iy)= b y+\int_{\mathbb R}\frac{y}{(t-x)^2+y^2}\,d\nu(t)
\]
with $b\ge0$, $\nu\ge0$ and $\int(1+t^2)^{-1}d\nu(t)<\infty$. The positive real-line measure is the finite-angle part of the positive disk boundary measure for this height, with its smooth Cayley weight. Were it zero, $W(i)=i$ would force the identity. Thus some bounded interval carries positive mass. By NCJ50-03 the measure on any compact interval is carried by a set of logarithmic capacity zero: include also its countably many atoms. This property is unaffected by compact smooth coordinate changes and locally bounded weights.

For $t$ in a fixed compact interval put $Q(t,r)=rV(t,r)$. For any compact interval carrying positive mass there are centers $t_l$ in the interval and radii $r_l\downarrow0$ with
\[
                        \frac{Q(t_l,r_l/2)}{Q(t_l,r_l)}\to 1.       \tag{2}
\]
Indeed $Q$ is nondecreasing in $r$. If all sufficiently small ratios were at most $1-c$, iteration would imply $Q(t,r)\le C r^\epsilon$ uniformly there for some $\epsilon>0$. But $\nu([t-r,t+r])\le2Q(t,r)$, giving a nonzero restricted measure with a power upper bound and hence finite logarithmic energy. For centers outside the interval use a point of the interval in the test ball and double its radius. This contradicts the carrier just proved.

Translate and scale the graph at $t_l+ir_l$ to take $i$ to $i$, using positive real factors and a horizontal shift. By (2) the normalized imaginary part at $i/2$ tends to $2$. Every normal limit must therefore be $-1/\zeta$. Indeed for a normalized positive harmonic imaginary part the bound $V(0,1/2)\le 2V(0,1)$ is saturated only by the Poisson mass at $0$, by the displayed representation. Thus at points of the limit half-plane the normalized complex derivative has values arbitrarily close to $-1$.

## 3. Transfer to the actual motion

We record the quantifier at this step. For each fixed $\varepsilon>0$ it is impossible on an event of positive mass that $|\omega+1|\ge\varepsilon$ throughout the eventual motion, that some actual centers yield the limit in §1, and that the selected limit has nonconstant intrinsic primitive. In fact choose a rational restart with the first assertion imposed at **all** later ordinary times on the selected charts, and the usual retained finite terminal event of NSP49-01. The conditional probability of that event tends to one along the path on it, by martingale convergence; take countable restarts and fixed buffers. The argument does not require the subsequence of centers or a limiting profile to be predictable.

Choose one **fixed interior ball** of the limit half-plane where the normalized derivative differs from $-1$ by less than $\varepsilon/3$, by §2. Over a fixed compact corridor leading there, the angular maps at the chosen actual centers are holomorphic and converge with derivatives. The normalized derivative of the actual graph at every reached point of that ball is eventually within $2\varepsilon/3$ of $-1$, shrinking the ball first. Earlier maps are univalent on this fixed enlarged compact region with their normalized inverses by NSP49-01 §1. A fresh completed penultimate projection has fixed positive probability to reach the ball by this corridor. On the retained event it really continues over that corridor, with the indicated derivative by the same separated actual graph; compare NSP49-01 §3. The probability of losing the retained event is $o(1)$, impossible. One can take countably many rational balls and corridors. This rules out an eventual avoidance of any fixed neighborhood of $-1$ unless the selected pressure degenerates. Passing to a sequence of actual times gives the first limit in (1); normality and Schwarz equality give the second. The two-term assertion in the first alternative is immediate from NSP49-01 (3).

## Limitation

The argument does not assert that the infinite dilation of a general Pick function is impossible. The inverse Möbius branch has hyperbolic speed one and can in principle occur between sparse intervals of actual defect. Degeneration, when present, is cancellation of the full leading univalent profiles, not a vanishing of the total physical wall pressure. The uses of actual marked returns, the fixed density, and the true scalar pressure comparison are essential to this alternative.
