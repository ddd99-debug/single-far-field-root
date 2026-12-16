# NCY43-09. A derivative test at a multiple direct pole gate

This is the first N299 test, with a single low input $x$ in disk coordinates and physical position $a=\psi(x)$. Work on the common tilted event of N297 with exactly $l\ge2$ pole outputs of that input. Denote their physical values by $q_1,\ldots,q_l$, counting the actual reduced multiplicities. All other outputs tend to $L$ (the omitted continuum). Use a random signed gate $\max_i \sigma\Re q_i=L_0$, $L_0$ uniform in $[S,2S]$, restricted initially to the usual fixed radial buffer $C_0 S$ for all poles. To avoid confusing the level with the continuum use $L_0$ instead of $L$ in the level formulas. Suppose the low depth stayed $\ge S^{-K}$ up to this gate for some fixed $K\ge200$. The estimates of NCY43-04–08 hold for any such fixed cutoff. The tests in this note are at points of that gate, with exceptions tending to zero in probability on the indicated event.

Write $z=(x-x_*)/t_*$ centered at the gate point and scaled by $t_*=-\log|x_*|$. All primes in the calculations below use $z$ as common differentiation coordinate. Put $P\ge1$ as in NNT42 and $\beta=1/(3P)$. Pick $e>0$ sufficiently small depending on $P$ and the fixed degree $d$, for instance $e<\beta/(10^5(d+1))$. In NCY43-04–08 one may replace $\delta$ by any fixed smaller positive number, here taken below $e/(100d)$. Keep $\gamma$ unchanged. The losses expressed as powers of $e$ below are convenient strict inequalities for all large $S$ after localizing constants.

## 1. Genuine inverse derivatives at the gate

Outside the exceptions all $l$ signed real parts lie in $[L_0-O(1),L_0]$. Indeed apply NCY43-08 to each possible winning pole paired with each of the others. Whichever wins, these two-slot races are decided at the common gate. Moreover on $|z|\le 4 S^{-e}$ all the $l$ branches are simple holomorphic roots, with
\[
 \begin{gathered}
 |q_i|\asymp S,\qquad S^{1-e}\le |q_i'|\le S^{1+2e},\\
 |q_i'-q_j'|\le S^{3e},\qquad |q_i-q_j|\ge c>0,\\
 \left|\Re(q_i-q_j)\right|\le C S^{-\beta}+ C|q_i-q_j|/S .        \tag{1}
 \end{gathered}
\]
Here and below a fixed number of disk shrinks is permitted. We verify the claim since inverse ramification of the true correspondence cannot be ignored.

For each pole use its own lower gate and its current chart in NCY43-07. The intervening excursion is within $R/(\log S)^3$ of that lower gate point and has normalized low diameter $o(1)$. Thus each such chart has room around the common gate and depth comparable to $t_*$. 
We first prove a record-local bound that prevents braiding with a much larger pole. On a sufficiently small **fixed** buffered $z$ disk about the gate the $l$ high outputs stay at $|q|>2T_0$, separated from all other outputs. Use the finite Blaschke comparison of NCY43-02 on disk outputs, taking the fixed radius sufficiently small. The estimate is made on the terminal event where the other outputs tend to the physical continuum, equivalently the disk circle. We claim the supremum of the $l$ physical moduli on a smaller fixed disk is bounded by a fixed multiple of $S$. Here are the details, also describing the localization of this assertion.

If the ratio tends to infinity along a sequence of good gate data, let $B(r)$ be the log maximum of the $l$ moduli over $|z|\le r$ in the fixed buffer. It is increasing and convex in $\log r$ by annular comparison for the subharmonic maximum on the finite proper multigraph, with all values bounded by $O_K(\log S)$ by NNT42. Take a radius in that smaller disk with $B(r)-\log S\to\infty$. After increasing the radius by a fixed factor within the buffer one can arrange that the slope in $\log r$ tends to infinity. For this detail note that a ratio already large at a fixed radius need not imply a large slope by convexity from the *point* $r=0$. Instead the elementary symmetric functions of the $q_i$ at zero are $O(S^i)$, and if the maximum is $s\gg S$ at $r$, some elementary coefficient reaches $c_l s^i$ there. Subtract its constant term. Schwarz comparison shows an increase at most linear in the radius in the reverse direction for this coefficient. This only forces a positive slope, not an unbounded one. The needed unbounded slope follows by an additional limit argument.

If the slope at a fixed larger radius stays bounded, normalize the $q_i$ by their maximum $s$ at the chosen radius. The normalized symmetric coefficients are a normal family on a larger disk, with a limiting multiset that is zero at the center and reaches modulus one at the chosen circle. The product of all the normalized roots is zero-free and hence tends identically to zero by Hurwitz. Thus some limiting labels are identically zero. This is impossible by the physical active-root comparison below; it is important here to keep **all** $l$ high outputs, including those shrinking after this renormalization.

In both cases the starting derivative estimate at the gate, uniformly to any fixed multiple of $s$ in the exterior annulus and for either sign, has log cost $o(s)$ when $s/S\to\infty$. Indeed the replacements in NCY43-05 on a prefix to this gate give a low path of polylogarithmic physical length on which the whole fixed test circle costs $O(S)$ in log, uniformly also at interior points of each replacement by the same proof. Use $H=C S$ for either sign by the radial buffer. Extend from the fixed launch circle by radial exterior paths, using the ordinary initial test at large $q$ of log cost $O(\sqrt{|q|}+\log |q|)$ and the bounded mixed coefficient. The ordered double integral gives additional log cost $O(\sqrt{s}\,(\log S)^{O(1)})=o(s)$, including the derivative by a fixed enlargement. The estimates hold with path-dependent constants localized in advance. At any position within the fixed $z$ buffer the low derivative $|a'|$ is $O(t_*^{3/4})=o(1)$ by NCY43-02. Thus on any bounded-length $z$ path in the buffer with high moduli $\le C s$, the transfer of the exterior test derivative gets only an additional homogeneous log cost $O(s t_*^{3/4})=o(s)$. At each point one may use **any** high root to provide the primitive by NNT42 $(1)$, integrating in the exterior annulus as in NCY43-06 $(3)$. In the bounded-slope case there is everywhere on the normalized disk a high root of modulus $o(s)$, uniformly on compact subsets, by the vanishing limiting product. Consequently both full log prices are $o(s)$ by the primitive estimate and Gronwall along straight segments. Some limiting branch is nonconstant and has a point of nonzero real part in the disk, by the open mapping theorem and vanishing at the center. The sign of growth there contradicts NNT42 $(1)$, whose sine term is only $\exp(o(s))$.

In the remaining case take a slightly larger fixed radius with slope tending to infinity, keeping a fixed outer logarithmic buffer. Use the slope-selection argument of NNT42 §3 in the variable $\log r$: on windows $r=r_n e^{v/b_n}$ one obtains
\[
                    B(r_n e^{v/b_n})=\log s+v+o(1)
\]
on compact real $v$ intervals with $b_n\to\infty$ and $s/S\to\infty$. This follows by the same forward doubling of the right derivative and centering with a total displacement $O(D/(\epsilon b_{\rm initial}))$ for any prescribed $D,\epsilon>0$ before diagonal selection. Center at a maximizing point $z_n$ on that circle and use $z=z_n e^{u/b_n}$. The normalized $q_i/(s e^u)$ have a constant limiting multiset by Liouville applied to symmetric coefficients and at least one constant has modulus one. The exterior derivative prices at that point have upper log bound $C s+o_{C_1}(s)$ on $T_0\le |q|\le C_1 s$ for any fixed large $C_1$, with the leading constant independent of $C_1$. This follows by the starting estimate just proved and the primitive argument on the segment from zero to $z_n$, where all selected high roots lie between $2T_0$ and $s$. On compact $u$ paths the moving low derivative is $o(1)$. The proof of NNT42 §4 now applies in the fixed **exterior** test annulus alone: different limiting constants give the smaller exponent along the turned and growing path, while a unit-modulus constant forces the larger exponent. All selected roots stay above $2T_0$, so no bounded-sector test approaching the physical continuum is needed even for a zero limiting constant. Thus all $l$ constants coincide. NNT42 §5 then applies verbatim on the two growing windows, using the same radial term, the two true signs and $l\ge2$. Its nonconstant radial quotient contradiction rules out this case. This proves the record-local bound, by sequential compactness after restricting to fixed bounds in the estimates. It uses a genuine no-spike argument, not a derivative estimate inferred from an upper power bound alone.

By Cauchy on the bounded normalized elementary coefficients, over $|z|\le20 S^{-e}$ each high root now changes by at most $O(S^{1-e/l})$ in the sense of connected clusters: evaluate its displaced monic polynomial at the original center and match within the intersecting neighborhoods. In particular all trajectories in these clusters stay within a sufficiently small fraction of the inverse approximation disk of their initial value. Each root is over a point of the true low disk; use its own initial moderate inverse from NCY43-06, which was chosen before the current gate for that label. On this disk of continuation the nearby-inverse conclusions of NCY43-04 and NCY43-06 hold. In detail the normalized low point stays in the buffered chart, its actual value at each root must approximate one of the bounded inverse branches, and any change of branch preserves the approximation to the original one by the Harnack comparison for their differences. Continue along ordinary paths avoiding branch values and use continuity at branch values. In the growing part now under consideration the signed real displacement from the common gate is $O(S^{1-e/l})=o(M)$, so all these evaluations lie well inside the horizontal range in §2 of NCY43-06. The repeated use of the approximant transfer there gives, uniformly,
\[
                Z_h(q_i,a)=\epsilon_i\sqrt{q_i-a}\,e^{h(q_i+a)}
                                (1+O(e^{-cS})),\qquad
             \sup_{q}|Z_{h,q}(q,a)|\le C S^{-1-\beta}
                            |\sqrt{q_i-a}\,e^{h(q_i+a)}| .
\]
The supremum uses the exterior test annulus up to a fixed large multiple of $S$. The first identity at a true root holds with just the entire sine error; the second follows from the derivative estimate on the approximant and transfer on the arbitrarily short low segment, as in NCY43-06 §2. Since $|h|\ne0$, the full scalar zero for its sign is simple in the physical high variable. Opposite determinations cannot both vanish at one root since the growing exponential dominates the sine term. The reduced analytic high branches are thus disjoint and holomorphic. No two roots can be closer than a fixed small constant: take their quotient on the segment joining them, using the derivative estimate and the analytic entire error with its derivative. For the same determination the log difference of the plane term is $h\Delta+O(|\Delta|/S)$, $\Delta=q_i-q_j$, whereas that of the derivative-controlled trace is $O(S^{-1-\beta}|\Delta|)$. For opposite determinations the ratio cannot be minus one at small distance either. This proves the separation, including the arbitrarily close case.

The approximate inverse identities for each $q_i(z)$ can now be differentiated with Cauchy after shrinking. In normalized coordinates the inverse has derivative $O(1/R)$ and agrees after composition with the identity to arbitrarily high inverse-power accuracy. This gives $|q_i'|\ge S^{1-e}$, and the upper bound follows from Cauchy on the true branches. The same calculation replaces $b_i$ in (2) of NCY43-08 by $a'/q_i'$ to an arbitrary power of accuracy, uniformly on the disk by the just-proved anchor estimates. We obtain
\[
 q_i-q_j-a'(q_i/q_i'-q_j/q_j')
             +\frac1{2h}\log\frac{q_i-a}{q_j-a}
               =\frac{\pi i}{h}n_{ij}+O(S^{-1-\beta/3}).            \tag{3}
\]
Here $m=1$ and $n_{ij}$ is a constant integer on the disk. The logarithm is taken from the two log branches on the same signed half-plane. Its real part is bounded by $C|\Delta|/S$ and its absolute value is bounded, since all signed real parts are $\asymp S$. Also $|a' q_i/q_i'|\le C S^{-\beta}$. Taking real parts and differentiating by Cauchy on a smaller disk gives the remaining estimates of (1).

## 2. Holomorphic symmetric derivative tests

Let $\mathcal M=l^{-1}\sum q_i$, $\Delta_{ij}=q_i-q_j$, and
\[
        D=\sum_{i,j}\Delta_{ij}^2,\qquad
        B=\sum_{i,j}\Delta_{ij}
               \left(\frac{q_i'-a'}{q_i-a}-\frac{q_j'-a'}{q_j-a}\right).
\]
On the symmetric high multiset these are single-valued holomorphic expressions whenever all roots stay separated from $a$. For $B$ explicitly use
\[
 B=2l\left[\sum_i(q_i'-a')-
          (\mathcal M-a)\,\frac{(\prod_i(q_i-a))'}{\prod_i(q_i-a)}\right].
\]
Set
\[
  T_h=(\mathcal M')^2
    \left\{ \frac12(1-a'/\mathcal M')D'
                  -(a'/\mathcal M')'D+\frac1{2h}B\right\}.           \tag{4}
\]
Poles at $\mathcal M'=0$ are cleared before using this expression. Under a change of parameter $T_h$ is a cubic differential. At the gate (1) gives
\[
             |D|\asymp\sum_{i,j}|\Delta_{ij}|^2\ge c .
\]
In (3), replacing $q_i'$ in the denominator by $\mathcal M'$ costs $O(S^{-1-\beta+5e})$ by (1). Differentiate in $z$, multiply by $\Delta_{ij}$ and sum. This proves
\[
                |T_h|\le C |D| S^{1-\beta/5}.                      \tag{5}
\]
Only an upper bound is asserted on the sign at the actual gate. There is a complementary lower bound
\[
                |T_h-T_{-h}|\ge c |D| S^{1-4e}.                    \tag{6}
\]
To justify it one must estimate $B$ with care when some differences stay bounded. From the improved version of (3), the derivative of the small correction and the logarithm difference is bounded by $C |\Delta_{ij}| S^{-1+4e}$ by use of (1) and Cauchy **with comparable differences**. Here is the latter detail. For each fixed pair the bounded error terms on the initial smaller disk give $|\Delta_{ij}-\pi i n_{ij}/h|\le C$ there, and $|\Delta_{ij}|\ge c$. Hence the sup of its modulus there is bounded by a constant times the central modulus. After replacement, the correction is bounded by $C|\Delta_{ij}|S^{-1-\beta}$ and the logarithm difference by $C|\Delta_{ij}|/S$, so differentiation gives the stated bound. In particular
\[
       B=-\mathcal M'\sum_{ij}
           \frac{\Delta_{ij}^2}{(q_i-a)(q_j-a)}
                    +O(|D| S^{-2+6e}).                              \tag{7}
\]
Indeed write the derivative difference as one difference divided by the first denominator, then use the other numerator on the reciprocal difference. Replacing this numerator by $\mathcal M'$ uses the improved derivative differences, all $O(S^{4e})$.

Finally let $u_i=(q_i-a)/S$. The signed real parts differ from their common mean $b$ by at most $C(|D|^{1/2}/S)S^{-1}$ after the improved (3) and the real-part bound on the logarithm. In particular $|b|\asymp1$ and $|u_i|\le C$. Replacing the real parts by $b$ in $\sum_{ij}(u_i-u_j)^2/(u_i u_j)$ costs $O(|D|/S^3)$ by expanding the numerators and denominators. For the resulting numbers $v_i$, the reciprocals $1/v_i$ lie on the circle with center $1/(2b)$ and radius $1/(2|b|)$. Their mean lies inside by distance at least $c l^{-2}\sum|v_i-v_j|^2$, by the identity for the variance of points on a circle and the uniform bounds on their moduli. But $1/v_{\rm av}$, where $v_{\rm av}$ denotes the arithmetic mean of the $v_i$ **without conjugation**, lies on that same circle. Since
\[
 \sum_{ij}\frac{(v_i-v_j)^2}{v_i v_j}
                =2\left[\left(\sum v_i\right)\left(\sum1/v_i\right)-l^2\right],
\]
the absolute value is at least $c|D|/S^2$. Together with (7) and $|\mathcal M'|\ge c S^{1-e}$ this proves (6).

All estimates concern actual normalized low disks with a fixed finite depth exponent on the gate prefix. They do not assume a bounded analytic continuation of a true inverse through an arbitrary singular boundary point. The pair of tests (5), (6) uses differentiation to remove the integer and a symmetric trace to remove the possible ramification away from the gate.