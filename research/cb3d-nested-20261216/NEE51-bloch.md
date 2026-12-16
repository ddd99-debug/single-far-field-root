# NEE51-5. Exponential cost of physically close active sheets over a whole ordinary history

Use the actual finite active collar $0<t(X)=-\log|X|<b_0$ with $t(Y)\ge\lambda t(X)$ for all $d$ output sheets. Shrink $b_0$ inside the active collar if necessary for compact interior buffers. Write $r_X=1-|X|$. Put
\[
           G(X)=\prod_{j=1}^d
             Y_j(X)\big(\psi(X)-\psi(Y_j(X))\big),\qquad
                         H(X)=\log|G(X)| .
\]
Here $\psi$ is the univalent meromorphic disk chart to the physical exterior, with a simple pole at zero. The symmetric product is holomorphic, bounded, nonzero, by expansion and properness, including over branch points. Then
\[
                    |\nabla H(X)|\le C/r_X .                       \tag{1}
\]
The constant is independent of all branching in the collar. In particular from compact collar launches there are $C,c>0$ such that, for every fixed $\epsilon>0$ (allow $C,c$ to depend on it), off probability $C e^{-c T}$, throughout the ordinary stopped trajectory with
\[
                    T\le \log(1/(1-|X|^2))\le 2T
\]
one has **for all active sheets**
\[
                        |\psi(X)-\psi(Y_j)|\ge e^{-\epsilon T}.    \tag{2}
\]
The trajectory can stop earlier from other causes. The statement means all visits to this depth range before the collar launch ends, not just first hits. On the same range one has
\[
   \operatorname{dist}(\psi(X),L)\le e^{-(1-\epsilon)T},\qquad
                       |X-Y_j|\ge e^{-\epsilon T}                  \tag{3}
\]
after changing the constants. The angular-coordinate inequality in (3) means complex disk distance and in particular gives angular separation when both endpoints have comparable tiny depths. In the near-diagonal regime left by N420, when the two depths are comparable and the physical gap is $O(\max(\operatorname{dist}(x,L),\operatorname{dist}(y,L)))$, the probability of any such visit on this launch is exponentially small in $T$. Thus each of the geometric pressure obstructions at such scales has exponential ordinary price. The result concerns probabilities and does not rule out extremizers selected by a deterministic supremum.

## 1. Uniform variation across a branched family

Fix $X_0$ in the outer part of the collar. Work on $|X-X_0|<a r_{X_0}$ with a fixed small $a$. Let $\phi_u(v)=(v-u)/(1-\bar u v)$ and
\[
                   B(v)=\prod_{j=1}^d \phi_{Y_j(X_0)}(v).
\]
On the normalized finite correspondence the ratio $B(Y)^d/(X-X_0)$ is holomorphic across the whole fiber of $X_0$: each local order of the denominator is at most $d$ and $B(Y)$ vanishes at every point of that fiber. The boundary maximum principle on every finite component over this disk gives
\[
             |B(Y)|^d\le |X-X_0|/(a r_{X_0}).
\]
Use a slightly smaller radius and pass to a limit if needed. Consequently on $|X-X_0|\le \eta a r_{X_0}$ every $Y$ is in a pseudohyperbolic ball of radius $\eta^{1/d^2}$ about some initial output. Clusters of overlapping such balls have arbitrarily small hyperbolic diameter as $\eta\downarrow0$ since there are at most $d$ centers. Each cluster contains the same count with multiplicity over the small disk. This follows by proper continuity of the finite multiset and the positive separation of the clusters after slightly enlarging the balls or grouping the touching ones. Hence one may match the two multisets with all paired disk distances arbitrarily small in the hyperbolic metric. This did not select globally unbranched maps.

The pseudohyperbolic distance between $X_0$ and every $Y_j(X_0)$ is at least a fixed $\delta>0$ by the ratio $t(Y_j)\ge\lambda t(X_0)$. On the range where a matched $Y,Y_0$ stay outside a fixed tiny disk about zero, the physical separation $D_0=|\psi(X_0)-\psi(Y_0)|$ dominates the conformal radii at **both** initial points up to a fixed constant, by local Koebe distortion. Indeed the images of fixed small pseudohyperbolic disks free of the pole contain Euclidean disks of radii comparable to $(1-|Z|^2)|\psi'(Z)|$, and the other point is outside the corresponding image. The small hyperbolic movements therefore change the two physical positions by at most $D_0/4$ each, taking $\eta$ small enough. The factors $|Y|$ and $|Y_0|$ are comparable too. If $Y_0$ is in the tiny disk, both products $Y(\psi(X)-\psi(Y))$ and the initial one are bounded above and below by positive constants from the simple pole and bounded collar positions. Thus $|H(X)-H(X_0)|\le C$ on the small disk. The interior gradient estimate for harmonic functions proves (1); remaining compact rings follow directly.

## 2. Ordinary costs

Use the disk clock in which both real components have quadratic variation $ds$. Up to the first hit of depth $3T$, and earlier collar termination, the hyperbolic clock
$\mathcal T=\int (1-|X|^2)^{-2}ds$
is at most $C_1T$ except with probability $C e^{-cT}$. The depth $\log(1/(1-|X|^2))$ has drift $2\,d\mathcal T$ and bracket at most $4\,d\mathcal T$, so this follows by the exponential martingale inequality at the clock cap, as in N416. Apply that inequality to the stopped harmonic $H$, whose bracket is $\le C\, d\mathcal T$ and whose starting values on the compact launch sets are bounded. The chance to reach $H<-\epsilon T/2$ before the cap is exponentially small. After reaching depth $3T$ the chance ever to return to depth $2T$ before termination is $O(e^{-T})$ by the positive harmonic $t(X)$. This proves (2), since every individual factor of the product is bounded above and a physical gap $<e^{-\epsilon T}$ would violate the lower bound on the whole product.

For the disk separation apply the same argument to $\prod_j(1-Y_j/X)$. This product also has a harmonic logarithmic modulus satisfying (1), by the same matched hyperbolic motion and the pseudohyperbolic gap, or because the sum of the principal branch logs is analytic with imaginary part bounded by $d\pi/2$. For the physical distance assertion use the log derivatives of $1/(\psi-p)$ as in N416 §1, with $p$ a fixed point of $L$: these maps are univalent holomorphic through the pole and their derivative logs have the same bracket estimate by univalent distortion. Thus $|\psi'(X)|\le C e^{\epsilon T/2}$ in the collar before the cap with the same exceptional form. Schwarz–Pick on the physical disk centered there and free of $L$ gives $\operatorname{dist}(\psi(X),L)\le(1-|X|^2)|\psi'(X)|$. This proves (3). For comparable-depth outputs apply the latter estimate in their own ordinary disk clocks by completing each of the finitely many ordered motions from compact initial outputs; the comparable depths are in the enlarged range $[T-O(1),2T+O(1)]$. This proves the assertion following (3).

The exponential bounds sum over all dyadic ranges with lower endpoint $\ge T$ at the same exponential order. They also sum over a finite tree of expected launch count $\le C_2^J$ with bound $C_3 C_2^J e^{-cT}$, provided the launches start on uniformly compact sets. For this uniformity one may start children only at crossings of $t=b_0/2$ and use immediate starts at smaller depths only if already necessary. In fact a newly observed child of a parent crossing this cut has $t\ge\lambda b_0/2$, so along this prescription all later collar launches begin exactly on the cut. The original pole start is also treated by waiting for that cut. For each launch from the cut the conditional probability of returning to the inner $b_0$ before termination is at most $1/2$. Thus $C_2$ may be taken larger than $2d$ by NHI50-1 §1. No estimate here conditions a marginal on later success.
