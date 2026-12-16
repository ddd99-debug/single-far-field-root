# NHI50-1. Instantaneous transmission on a finite actual tree at a first pressure contact

Use the genuine one-sheet finite expanding alternative of NLG49-3. The short maximum $f(x)$ is logarithmic and uses both signs and both determinations, with the cutoff of N287. Physical variables $x=z+i\rho,y=z-i\rho$ are continued as there, with $h=k/2$ and disk variables $X,Y$. Fix a thin active collar $0<t(X)<b_0$ as in NNT42, physically in the small disk. At every point of this collar use all $d\ge2$ active outputs $Y$ with $t(Y)>t(X)$, satisfying $t(Y)\ge\lambda t(X)$ for fixed $\lambda>1$. Use each output in the collar as a new input, counting words with multiplicity.

Fix a depth $J$. From a fixed ordinary marginal disk start, at the first short hit $f(x)=n$ before circle exit form this active tree through depth $J$ at that very instant. Integrate real thresholds $n\ge1$ with $dn$. The following assertions hold at the hit outside a set of finite integrated probability, also summable for integer thresholds.

* Every point is either low, meaning a short-pressure point still in the collar, or a high leaf of physical modulus greater than one outside the collar. The root is low. Each low parent has at most one high child.
* At every low point $z$ the current value is $f(z)=n+O(e^{-cn})$ and an original winning sign $\sigma$ has that same log size to exponential accuracy. Its disk depth and physical distance to $L$ are $\le e^{-cn}$. At every high leaf $A$, for any fixed $\delta\in(0,1/4)$,
\[
             |A|\le n^{1+\delta},\qquad
             -\sigma h\Im A=n-\tfrac12\log|A|+O(1).               \tag{1}
\]
* If high leaves $A,C$ are attached to low points $a,c$ separated by $m$ low edges along a word, then
\[
 \left|(A-a)\exp(i\sigma k(A+a-C-c))-(-1)^m(C-c)\right|
                            \le e^{-c'n}.                          \tag{2}
\]
Thus all the leaves use the same growing sign.
* For any fixed sufficiently small $\eta>0$, all earlier short maxima of the observed low slots are at most $(1+\eta)n$, and all their outputs throughout the observed histories obey $h|\Im y|\le(1+\eta)n$. Histories refer to actual lifts from the launches below. The exceptional constants can depend on $\eta,J$.

All estimates apply also to an observation stopped earlier by any actual ancestor's death or chart loss. An assertion at a hit then concerns only reached hits.

## 1. Bookkeeping of ordinary launches

Start the root motion in the collar, or wait for its first hit of $t=b_0/2$, and follow active lists until $t=b_0$ or actual death. Restart at each subsequent arrival at $t=b_0/2$ after that return. This captures all sufficiently large short contacts. For each output while it exists do the same, launching also at the beginning if its initial depth is $\le b_0/2$. Off countable branch values all ordered lifts are genuine under Brownian continuation. Use ordinary starting charts and generic collar levels; comparisons on compact starting sets below can first be proved away from the countably many projected branch values for all finite diagrams, and then extended for harmonic functions by continuity.

For fixed $J$ this uses a finite expected number of intervals. From depth $b_0/2$ the chance for a full disk motion to reach the circle before the inner cut $b_0$ is $1/2$ by the log martingale. Earlier termination only reduces the number of crossings. Iterate this bound and multiply by the fixed $d$ at each generation. At fixed depth the starting pairs for all launches lie in fixed compact sets including possible limiting branch values. At a collar cut the parent lies on a compact circle with proper finite outputs, and immediate starts from the preceding tuple preserve compactness. Separation of the two initial positions of an active pair follows by expansion. Conditional exceptional estimates below have uniformly finite integrated cost on these sets. Sum them over intervals of this fixed construction before selecting a hit or label. In particular a last entry before a hit is never treated as an unconditioned initial law.

## 2. Earlier records

Fix $0=\eta_0<\eta_1<\cdots<\eta_{2J+2}\le\eta$. If a parent has short record at most $(1+\eta_{2l})n$, an output having an earlier hit of $(1+\eta_{2l+1})n$ costs finite integrated probability. Apply the proof of NLG49-3 with the attaining slot now the output and the bounded opposing slot the parent. Its only use of ordering is the terminal diagonal estimate and the initial compactness. The pseudohyperbolic separation is symmetric and the parent remains bounded. The bounded product $(\psi(X)-\psi(Y))Y$ of NLG49-3 §1 is used with the parent denoted by $X$. Its logarithmic estimate holds to any earlier killing, completing the projected motions after that stop. The two-leg proof uses just the ordinary marginal clocks and actual zeros on the rectangular continuations. All summable estimates there integrate also over $dn$, since the exponential errors are integrable and the log tail in (2) there integrates by the same layer formula. Proceed recursively down the tree.

An output cannot hit either line $h|\Im y|=(1+\eta_{2l+2})n$ on a launch where the parent history through that time stays below $(1+\eta_{2l})n$, off an integrable error. Use NLG49-4 §3 with the parent in $\Omega_{(1+\eta_{2l+1})n}$. At this first line the parent's radial leg has length at most $n^{7/12}$ off cost $O(n^{-7/6})$ by the area estimate, and $|y|\le n^{1+\delta}$ by the ordinary strip bound off an exponentially small error. The weighted scattered term costs at most
\[
        (1+\eta_{2l+1})n+O(1+\sqrt{(1+n^{7/12})(1+n^{1+\delta})})
\]
in log by the ordered rectangle and compact-source high-end estimate, strictly below the true growing plane. The same strip bound gives the modulus bound throughout the history if that vertical cap holds. This argument uses first strip crossings, not a last high position selected retrospectively.

## 3. Low transfer at the observation instant

Let $u,v$ be the physical endpoints of an active edge at the observation instant. Suppose $u$ has $f(u)=n+O(e^{-cn})$ and the record bounds of §2 hold. Here take $|v|\le1$. Use the **same** chart of $\Omega_{(1+2\eta)n}$ for both points. The whole observed pair since launch has stayed in that exterior. Choose $0<\gamma_0\ll\gamma\ll1$ sufficiently small before taking $\eta$ still smaller. Off a finite integrated error,
\[
 |u-v|\ge e^{-\gamma_0 n},\qquad
 \operatorname{dist}(u,L)\le e^{-c_0n},\qquad
                 1-|\phi(u)|\le C e^{-a n/2}.                     \tag{3}
\]
Here $\phi$ is the disk chart of $D$, $a>0$ from NLG49-3 (3), and $c_0>0$ is fixed before choosing the gammas. The last estimate follows from the short value and polynomial pressure, the middle one by the stopped marginal completion and radial area bound of NLG49-3 §2, and the first by NLG49-3 §1. This works at an arbitrary observation stop within a launch subject to these conditions; $u$ need not be at its own first pressure contact.

Draw the increasing-separation bent legs of NLG37-low from modulus-2 anchors to $u,v$ in the shared exterior. Each part with disk depth below $e^{-\gamma n}$ has length at most $e^{-\gamma n/4}$ off an integrable error by the stopped marginal area bound there and NLG49-3 §2, using both possible bends. At points of depth $\ge e^{-\gamma n}$, $g_D\ge g_{\Omega_{(1+2\eta)n}}\ge e^{-\gamma n}$, hence both short logs are bounded by $C(1+\gamma n)$ by polynomial pressure. The terminal parameter of $u$ has depth at most $C e^{-a n/2}$. The terminal parameters have separation at least a fixed fraction of the larger of their depths. Otherwise the depths are comparable and local distortion at $u$ bounds physical separation by $C\operatorname{dist}(u,K_{(1+2\eta)n})\le C\operatorname{dist}(u,L)$, contrary to (3). Thus the path separation estimate of NLG49-3 §3 applies.

Use the actual Riemann formula NLG37-low (5) with the continued inverse-square kernel. On either terminal part of depth $<e^{-\gamma n}$ the cross ratio is in the regular disk with variation at most $C e^{-\gamma n/4+\gamma_0 n}$ by (6) there. Thus that integral costs at most $C\exp((1+2\eta-\gamma/4+\gamma_0)n)$. On both earlier legs the kernel and its integrated variation cost at most $\exp(C(1+\gamma n))$. Indeed use NLG49-3 §3: start with a small relative terminal fraction if that regular portion is longer, then use the separated parameter estimates over the remaining metric length $O(1+\gamma n)$. The two-component Fuchsian estimate and integrated higher terms preserve this bound. The earlier integral and corner costs are consequently $\exp(C'(1+\gamma n))$. Choose $C'\gamma<1/3$, $\gamma_0<\min(c_0,\gamma/32)$ and $2\eta<\gamma/32$. Since $Z_j(u,v)=0$ on the actual determination,
\[
                 Z_j(u,b)+Z_j(a,v)=O(e^{(1-\kappa)n})              \tag{4}
\]
for its two legs starting at $a,b$, a fixed $\kappa>0$ and both true signs $j=\pm1$.

At $u$ all short anchors on either turn for the same entry agree up to a weight sign and additive $O(e^{(1-\kappa)n})$, decreasing $\kappa$ as needed. Compare along the terminal leg from depth $e^{-\gamma n}$ and a fixed bounded test path in the annulus as in NLG49-3 (6), using initial log cost $C(1+\gamma n)$. Thus (4) forces the opposite entry of $v$ in the winning sign to have size $\ge e^n(1-O(e^{-c'n}))$. This puts $v$ also in the tiny disk collar. The same anchor comparison applies at $v$, giving also the upper bound for both signs. Consequently $f(v)=n+O(e^{-c'n})$. Set $Q_j(u)=Z_j(u,b_*)^2$ for a fixed anchor $b_*$ with any actual determination. By exchange and the factor $u-v$ from squaring the weight, (4) gives
\[
                     Q_j(v)=-Q_j(u)+O(e^{(2-c')n}).                 \tag{5}
\]
Choices of anchor determination in (5) may be made independently for the finitely many edges.

## 4. High leaves

If $1<|v|\le n^{1+\delta}$, propagate the weighted scattered term of N287 from a fixed remote test along a path of length $O(1+n^{1+\delta})$ in the exterior. On the radial $u$ leg in the shared short chart use the initial part down to depth $e^{-\gamma n}$. Its length is $O(n^{7/12})$ off the preceding integrable error. On this earlier rectangle the scattered cost in log is at most $C(1+\gamma n)+o(n)$ by the two factorial estimate and compact-source high-end bound of N287. Start at the opposite exterior angle and allow either turn as in NLG49-4 §3. On the terminal part $u$ moves by at most $e^{-\gamma n/4}$ in length, the multiplier is bounded, and the fixed-anchor data cost at most $C e^{(1+2\eta)n}$. The mixed integral therefore changes the scattered value from its final fixed anchor by $O(e^{(1-\kappa)n})$, by absorption as in NLG49-3 §4. At the actual zero the scattered value is exactly the negative weighted plane. Thus
\[
                Q_j(u)=(u-v)e^{i j k(u+v)}+O(e^{(2-c')n}).         \tag{6}
\]
The comparison before squaring proves (1) and the high leaf is outside the collar. Two such high outputs of the same parent are excluded by NLG49-6 §1: use the same radial leg of length $\le n^{7/12}$ at the stopped parent and upper threshold $(1+2\eta)n$ in the log price, obtaining $Q_{\max}Q_{\rm second}\le C\max(n,Q_{\max})$ for the physical moduli. This application does not require a first hit at the parent. There is always at least one further low choice.

Induct through the fixed depth $J$. The exponents in the errors may decrease finitely many times. Combining (5),(6) for one original winning sign and dividing by the final exponential of modulus at least $e^{2n}/n^{O(1)}$ proves (2).

The proof retains the radial weight and both radiation determinations. The exterior estimates, the polynomial pressure and the product bound use the prescribed incident wave; see NRY47-6 §2 for the failure of the compact-source bound with the R998 belt. There is no second growing phase at these high contacts.
