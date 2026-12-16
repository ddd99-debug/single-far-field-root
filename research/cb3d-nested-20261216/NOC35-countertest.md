# NOC35-04. An exact countertest to recovering the occupied fraction from all bounded-scale record laws

This is a countertest to a proposed deduction, **not** a physical counterexample. It verifies the whole two-sign record law of NOC35-01 with $\alpha_n\to0$ on one fixed symmetric analytic correspondence with two real nested meridians. Its artificial observable violates a different physical test at low labels. There is no claim of a Helmholtz solution producing it.

Take the marked divisor of NMA26-model, preserving its constants $0<b<1/4$, a large fixed $R$, $\lambda=R^4/b^4$, $c=3R$. In coordinates $w=1/x,v=1/y$, radial mark $s_0^2=xy$, it is
\[
             s_0 [e^{(w+v)/2}
             +\lambda(e^{bw}-1)^2(e^{bv}-1)^2]=c .
\]
The two geometric real walls and their full connectedness are verified there by the two simple positive roots of the radial limit $t+t^{-3}=3$. In particular these assertions are independent of the test used below. Write
\[
               Y(w)=c^2 w e^{-w},\qquad h(x)=x e^{1/x}=c^2/Y(w).
\]
The proof there gives the uniform large-root facts: $|y|\to\infty$ implies $x\to0$, $|Y|\to\infty$, and conversely at $|Y|\to\infty$ there is exactly one marked large root $y=Y-1+o(1)$, simple. All other roots tend to zero there. If $|h|\to\infty$ with $x\to0$, all roots tend to zero. These follow from the fixed divisor, including its radial sign, not an asymptotic replacement of it.

Change the model tests to
\[
      \log\widehat J_\sigma(x)=
          \max\{-\sigma\Im Y(w),\ e^{((\Re w)_+)^2}\},\qquad |w|\ge4.
                                                                    \tag{1}
\]
Units here are $k/2=1$. The second term is convex in $\Re w$ and is itself the supremum of the log moduli of the entire functions
\[
             \exp\!\left(e^{t^2}[1+2t(w-t)]\right),\qquad t\ge0.
\]
This uses the supporting tangent lines, including $t=0$. They tend to zero locally uniformly as $t\to\infty$, so one may include the zero function for a compact family. The first term in (1) also is a holomorphic log modulus. The tests are continuous subharmonic maxima off $x=0$, with both signs and conjugate symmetry, but are not the physical short tests of N183.

Use the compacta, first stops, high counts and prior log records $Q_s$ of NOC35-01 and NOC35-03, now for (1). Write $L=\log n$. We claim
\[
 \ell_n\sim L^{-1/2},\qquad
        \alpha_n\sim\beta_n\sim L^{-1/2},\qquad
        f_n\sim\sqrt L,\qquad D_n\sim\tfrac12\log L.                 \tag{2}
\]
The law (3) and comparison (8) of NOC35-01 hold along **all** levels with these normalizers. Yet the full unconditioned first-height record satisfies, at every $r>0$,
\[
       \Pr\{\log Q_s<r(\log s)^2\}\longrightarrow
                                 \frac{\sqrt r}{1+\sqrt r}.          \tag{3}
\]
In particular $Q_s>s^p$ with probability tending to one for every fixed $p>0$. Thus even all the fixed factors in the two separate direction tests can miss almost the whole first-height history in a nonphysical projection.

## 1. Arrival at a genuine height circle

Under inversion, the motion from infinity has the law of ordinary Brownian motion in $w$ from zero up to time change. One can start after its first small concentric circle if desired, since the records begin far outside this circle. Before the first height $s$, one has $|Y|\le s+O(1)$, and a circle $|Y|=s-O(1)$ must be reached before that height. The two constants can be fixed once for large $s$ by the uniform large-root facts. Filling changes no first stop.

For a right vertical barrier at $\Re w=b_L$ with $b_L$ between $c_1\sqrt L$ and $C_1 L$ for fixed positive constants, and any fixed $\delta>0$,
\[
 \Pr\{\text{reach } |Y|=\delta n\text{ before the right barrier}\}
                \sim\frac{b_L}{L+b_L}.                               \tag{4}
\]
The same holds with the first genuine height $\delta n$, or with bounded changes of these radii. In fact the first exit at the left side $\Re w=-L-C\log L$ before the right forces the required success for large $L$. The upper bound comes from replacing this left side by $-L+C\log L$: before that line, if $|w|\le L^2$ then $|Y|\le c^2 L^2 n/L^C$, which is too small. Escape to $|w|>L^2$ before either line has probability $O(\exp(-c_2 L))$ by the usual strip harmonic barrier after rotating and scaling the strip. The side probabilities are given by the real coordinate martingale on each strip. This proves (4).

For (3) use $n=s$ and $b_L=\sqrt r L$. Before first height, the other record $|\Im Y|$ is bounded by $s+O(1)$ and hence is irrelevant at level $e^{rL^2}$. Boundary ties have zero effect in (4) by the same two bounding barriers. This proves (3). For the power test $p>1$, taking $b_L=\sqrt{pL}$ even gives
\[
                    \Pr\{Q_s<s^p\}\sim\sqrt{p/\log s}.
\]

## 2. The profile-side counts

The profile stop at $n$ is first contact with the right barrier $b_L=\sqrt L$ or either of the lines $|\Im Y|=n$ in the $Y$ image. These boundaries are all at $|w|\ge4$ for large $n$. The outermost $x$ point has modulus $1/\sqrt L$ since $|Y|\le c^2\sqrt L\,e^{\sqrt L}$ in the smaller $w$ disk. This proves the radius and $D_n$ assertions of (2).

The chance of reaching either $Y$ line first is at most the right side of (4) times $1+o(1)$ by testing $|Y|=n$. For the lower bound stop first at $|Y|=\delta n$, for small fixed $\delta<1$, before the right line. Further restrict to paths that have stayed left of $(1-\epsilon)\sqrt L$ up to then. This costs only an asymptotic fraction $\epsilon$ by (4). From this stopping time $Y$ in its own clock is planar Brownian motion: $Y(w)$ is holomorphic with isolated critical points, and bounded annular paths can be stopped by recurrence of $w$ to the vicinity of zero. Run until $|Y|=dn$ or $|Y|=Mn$ with $d<\delta$ small and $M>2$ large. The inner exit has probability $\log(M/\delta)/\log(M/d)$. Until the exit the right line cannot be reached except with vanishing probability. Indeed with $|w|\le L^2$ and $|Y|\ge dn$ one has $\Re w\le -L+O(\log L)$, and $|Y|\le Mn$ in this band also gives $\Re w\ge-L-O(\log L)$ for large $L$ (here $|w|\ge1$). Reaching $|w|>L^2$ before leaving this band has negligible probability even after conditioning. For precision, before the initial circle the same strip estimates of (4), with $L^2/2$ in place of $L^2$, apply. Afterwards the motion must cross a distance of order $L^2$ in the transverse direction inside the displayed logarithmic strip. The standard barrier gives a vanishing upper bound uniformly from $|w|\le L^2/2$. Thus the second term of (1) is just 1 throughout this subsequent band, up to this negligible event.

The probability that $Y/n$ reaches modulus $M$ before either horizontal line at imaginary part $\pm1$ is $O(e^{-c M})$, by the strip barrier. Let first $d\downarrow0$, then $M\to\infty$, and then $\epsilon\downarrow0$. This proves probability asymptotic to $1/\sqrt L$ for the $Y$-side contact. There the unique large mark has modulus at least $n-O(1)$ and no others exceed 1.

At a right-side contact with $|w|\le L^2$, $|h|\to\infty$ uniformly, and no mark exceeds 1. Exceptional distant right contacts have negligible count and weight. Here is one verification to account for their possible multiplicities. If $|w|=B>L^2$ at right contact, the chance of visiting this distance before contact is at most $C e^{-c\sqrt B}$ for large $B$, uniformly for $B\ge L^2$ after adjusting constants. Indeed earlier passage to $\Re w=-2\sqrt B$ forces $|Y|\ge c^2\sqrt B e^{2\sqrt B}$, which has probability at most $C \exp(-c' e^{\sqrt B})$ before the $Y$-strip exit by planar time change and the strip barrier. Otherwise one must reach radius $B$ in a strip of width at most $3\sqrt B$. At the right line the squared equation in $v=1/y$ is entire with value $e^w$ at zero. Its log maximum on $|v|=2$ is at most $C(1+\sqrt L+\log(1+|w|))$. Jensen bounds both the count in $|v|<1$ and its log weight by this same order, with actual radial multiplicities. Integrating the preceding tail bound proves the asserted negligible error. Similarly on the $Y$ side a log weight beyond $\log n+C$ has bounded mean on the full law by the exponential tail of the maximum of $|Y|/n$ before strip exit. This proves the remaining assertions of (2).

## 3. The two-sign record law really persists

Fix $\gamma<1$ for the common threshold $n$. Before first height $\gamma n$, $|Y|<n$, so success is exactly arrival before the right side. Its probability is asymptotic to $1/\sqrt L$ by (4). Start the preceding argument at $|Y|=\delta n$ with $0<\delta<\gamma$. Up to that earlier stop use the right barrier $(1-\epsilon)\sqrt L$. Then the two records divided by $n$ are at most $\delta+o(1)$, since $\exp((1-\epsilon)^2 L)/n\to0$. From there until the height stop one can use the same annular argument with $M>\gamma+1$, excluding the inner exit with probability at most $\log(M/\delta)/\log(M/d)$ and the escaping transverse paths just estimated. On the retained part of the path both records therefore come from the signed imaginary parts of the **same** Brownian height $Y/n$. The normalized authentic root of this analytic divisor differs from it by $o(1)$ uniformly on that annulus. First hits of any prescribed finite list of larger height radii agree in the limit with the corresponding Brownian circle hits, by the bounded-radius sandwich of §1 and immediate crossing on the Brownian paths. The lost relative mass is at most $\epsilon$ plus the inner-exit error and $o(1)$ by (4), so sending $d,\epsilon,\delta$ down in this order gives the complete law (3) of NOC35-01. Using a larger fixed reference factor as in that note gives its entire comparison (8), with unequal positive levels and arbitrary $\gamma>0$.

## 4. Why this does not realize a physical puncture

In addition to using a nonphysical test family, this example still violates the low-neighbor exclusion in NPA27-model. On the $Y$ side, except on a negligible relative set, $|w|\le L^2$ and $\Re w\le-L+O(\log L)$ by the estimates above. Thus $L/2\le |w|\le L^2$. The proof of (2) in NPA27-model applies here without changing the Rouché disk: all terms containing $e^{bw}$ or $e^{w/2}$ remain exponentially small against any fixed power of $|w|$, and $\log|w|\to\infty$. It gives an additional mark with $|y|\sim4b/\log|w|$, much larger than $\ell_n=L^{-1/2}$. This violates the actual one-sided low bound on a set of order $L^{-1/2}$, exceeding every fixed power-small exceptional allowance in $n$. The example refutes the interchange of record scales from the short list of high observations alone. It does not address the combined force of the low-neighbor equation and all physical pressures.
