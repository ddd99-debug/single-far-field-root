# N353. Polynomial pressure growth and square-root control of the lesser height

Under N351 in the actual degree-two collar put $\delta=g(a)$, $s=\log(1/\delta)$ and work at $s\ge s_0$ with $s_0$ sufficiently large. The two-entry weighted cosine $Z$ has **polynomial**, not just iterated-exponential, growth on fixed exterior tests. More precisely, on a fixed remote anchor circle $\mathcal T=\{|\phi|=r_*\}$, $r_*$ small,
\[
 \max_{b\in\mathcal T}|Z(a,b)|\le C e^{Cs},\qquad
 \min(|q_1(a)|,|q_2(a)|)\le C\sqrt{1+s}.                            \tag{1}
\]
The first bound also holds on each fixed compact set in the ordinary opposite domain $D$, with constants depending on that set. No comparable-distance condition on the two opposite positions, finite physical length of all inverse chart rays or regularity of $L$ is imposed.

## 1. A length density and the smaller root

Take the remote circle far enough that $|\phi(q)|<2r_*$ implies $q$ is in a fixed large exterior annulus away from every low position. Use
\[
 L(s)=\max_{g(a)=e^{-s}}\operatorname{dist}(a,L_{\rm miss}),\qquad
 P(T)=\max_{s_0\le s\le T,\ g(a)=e^{-s},\ b\in\mathcal T}
                                  \log(2+|Z(a,b)|),
\]
using $L_{\rm miss}$ for the omitted set. On radial or fixed-slope bent radial paths in the outer disk chart, physical arclength per $ds$ is bounded by $C L(s)$ by the local Koebe comparisons. We have
\[
                       \int_{s_0}^\infty L(s)^2\,ds<\infty.         \tag{2}
\]
Indeed the square at each point is bounded by a constant times the physical area of the image of a disk in the chart centered there of radius a fixed fraction of $1-|X|$. This follows by Koebe and the submean inequality for $|\psi'|^2$ in the chart $X=\phi(a)$. These disks are contained in enlarged annular bands with bounded overlap for the unit $s$ intervals. The image of the outer collar has finite area by univalence and boundedness. This proves also square summability of the unit-interval maxima. Thus the maximal path lengths up to $T$ are $O(1+\sqrt T)$.

At any such $a$ and $R\ge 1+T+P(T)$,
\[
                      \log(2+\mathcal P_R(a))\le C_0 R.             \tag{3}
\]
Use the true derivative norm of N351. To check it, transport along a radial low path from the fixed $s_0$ circle and along a large-variable path from the remote anchor, of length $O(1+|q|)$ with fixed clearance from the low region for $|q|\ge r_0$. Start with the two traces on this rectangle. The first costs $e^{P(T)}$, the second at most $C e^{C\sqrt{|q|}}$ by the fixed compact low argument estimate of NNT42. For the known term at the fixed anchor one can also include fixed compact turns. The bounded kernel and ordered integral series, with a factorial for each variable, give at most the extra factor
\[
                C\exp(C\sqrt{(1+\sqrt T)(1+|q|)}).
\]
Cauchy with fixed physical radius on the exterior tests gives the derivative as well. Maximizing with weight $e^{-R^{-1/3}|q|}$ costs at most $C(1+\sqrt T) R^{1/3}$ in log, proving (3).

Use (3) with $R=\max(1+T+P(T),|q_1|,|q_2|)$ in N351. This yields
\[
                   \min |q_i|\le C\sqrt{1+T+P(T)}                   \tag{4}
\]
on the whole range, and a fixed constant in place of the right side when a modulus exceeds $1+T+P(T)$. At ramification take ordinary limits. We need no upper estimate on the larger root.

## 2. A steep record and exterior tests

Suppose on a sequence $T\to\infty$ that $P=P(T)$ has $P/T\to\infty$. Put $Q=C_1\sqrt{1+T+P}$ with $C_1$ large enough for (4) and the fixed anchor sizes. With $M$ a large **fixed** number, choose a maximizing triple $(s,a,b_*)$ for
\[
               \log(2+|Z(a,b)|)-M s-M Q\int_{s_0}^s L(v)\,dv
\]
on the defining set of $P(T)$. Denote $U=2+|Z(a,b_*)|$. By (2), $Ms+M Q\int_{s_0}^s L=o(P)$ uniformly in this range. Thus $\log U\sim P$ and $s\to\infty$. On all earlier levels $u\in[s_0,s]$ the full circle data are bounded by
\[
               U\exp\left(-M(s-u)-M Q\int_u^s L(v)\,dv\right).       \tag{5}
\]
The change in $Z(a,b)$ along the entire fixed circle at this position is at most $O(U/M)+O(1)$ on any chosen determination of bounded turn. Indeed $(Z_b)_a=VZ$ gives the derivative by integration in the low variable, using (5), and the starting derivative is bounded. Hence every anchored test at $a$ has norm $\ge U-O(U/M)-O(1)$.

Let $q$ be an actual smaller root at the maximizing point, $|q|\le Q$. If $|\phi(q)|<2r_*$, compare directly to the anchor by the mixed equation on the exterior rectangle. With low point $a(u)$ on its radial path and the fixed test path from $b_*$ to $q$ of length at most $C Q$, let $D(u)$ be the supremum of $|Z(a(u),w)-Z(a(u),b_*)|$ over that test path, taking the transported determination. Then
\[
 D(u)\le C e^{C\sqrt Q}
          + C Q\int_{s_0}^u L(v)\big(D(v)+|Z(a(v),b_*)|\big)\,dv.
\]
Variation of constants and (5) give
\[
           D(s)\le C\exp(C\sqrt Q+C Q(1+\sqrt T))
                           +\frac{C}{M-C} U .
\]
Indeed the second term integrates $C Q L(v)\exp(-(M-C)Q\int_v^s L)$, dropping the other negative exponent. The first term is $o(U)$. At an actual root the weighted cosine has modulus at most $e^{C(1+Q)}$ by the genuine plane and sine estimate in NNT42. This is impossible for $M$ sufficiently large.

## 3. The near-diagonal kernel with terminal-distance weights

It remains that $|\phi(q)|\ge2r_*$. Write $x=a,y=q$ and take the two bent radial legs from the remote circle to these positions as in NNT42-order §1 (disjoint initial paths). Their radial chart gap is bounded below by a fixed multiple of $1-|\phi(y)|$ since $g(y)\ge\lambda g(x)$. In detail the curves are
\[
        z_j(r)=r\exp(i(\vartheta_j\pm\kappa(R_j-r))),\qquad
                      r_*\le r\le R_j ,
\]
where $R_j$ are the terminal radii and fixed opposite bends increase separation on moving backwards, with $\kappa$ sufficiently small. At any two radial parameters the chart separation is at least $c\max(1-r,1-r')$, by the radial gap or the sum of the backward distances as in that note. Separation from the opposite starting point is uniformly positive in physical coordinates. Use coordinate $\tau=\log((1-r)/(1-R_j))$ from the terminal point backwards on each leg. Let $b,c$ be the respective physical starting points.

For the exact Riemann function of NAP36-kernel (2) along the leg $\eta=c$ we claim
\[
             |\mathcal R|+|d\mathcal R/d\tau|\le C e^{C\tau},       \tag{6}
\]
and the exchanged estimate on $\xi=b$. This is an estimate **from the terminal end**, with no multiplicative loss depending on the full depth at $\tau=0$. We include the details, as a full-length polynomial cost at this step would not close the argument.

In the notation $A=(x-\xi)(y-c)$, $D=(x-y)(\xi-c)$, $\theta=A/D$ of that identity, a small fixed interval $0\le\tau\le\tau_0$ has $|\theta|\le1/2$ and $|\theta'|\le C$ by distortion, chart separation from $y$ and the fixed opposite start. The same holds with the roles exchanged, because the terminal separation bounds both terminal physical depth scales from above up to constants. Thus (6) holds initially by the regular series. After that interval $|\xi'|/|\xi-x|$, $|\xi'|/|\xi-y|$, $|\xi'|/|\xi-c|$ are bounded by the same chart separation, local univalent covering and the fixed distance from $c$. Therefore $|(\log\theta)'|+|(\log(1-\theta))'|\le C$. The two-component Fuchsian system of NNT42-order §1 for $(F_0,\theta\,\partial_\theta F_0)$ yields (6) for the zeroth term. For each $n\ge1$ use on the actual backward continuation
\[
          A^n F_n(\theta)=D^n n\int_0^\theta
                          (\theta-u)^{n-1}F_0(u)\,du .
\]
Here the path of integration is the already traversed part from the terminal zero. On this path $|\theta|+|\theta'|\le C/|x-y|$ by fixed separation from $c$ and bounded physical speed. At the current point $|D|\le C|x-y|$ and $|D'/D|\le C$. Thus the expression and its derivative in $\tau$ cost at most $C^n(1+n)^3 e^{C\tau}$, with the $n=1$ derivative read at the upper limit. The factorial series proves (6). The estimates apply at the starting corner as well. The Riemann formula uses the branch continued from the terminal side, as verified on the product of the disjoint paths in NAP36-kernel.

Use NAP36-kernel (3) to compare $Z(x,y)$ with $Z(x,c)$. On the first leg, whenever the current level $u$ is at least $s_0$, $s-u\ge\tau$ since $-\log r$ divided by $1-r$ increases as $r$ decreases. On the second leg $s-u\ge\log\lambda+\tau$. The true anchored data with exchanged variables have the same norm by NRS-8, allowing a fixed weight phase. Thus the sum of the two integrals on these ranges is bounded by $C U/(M-C)$ by (5),(6). The other endpoint term $Z(b,y)$ is bounded by $U e^{-M\log\lambda}$ if at a level $\ge s_0$. All terms at smaller levels and the corner term cost at most $C e^{C(1+s)}=o(U)$ by compactness there and (6). It follows that
\[
            |Z(x,y)|\ge U\left(1-\frac{C}{M-C}
                           -C e^{-M\log\lambda}\right)-o(U).
\]
Choose $M$ large before taking the sequence. This contradicts the bounded weighted cosine value prescribed at a true bounded root on either mark. Thus $P(T)=O(1+T)$. Equation (4) proves (1). For a fixed ordinary compact set transport from the anchor over fixed bounded paths with clearance from the final low collar, starting later if needed. The same bounded-coefficient integral estimate as in §2 with fixed path lengths in the test variable gives the claimed extension of (1).

The quantitative bound concerns the smaller height and the anchor, not the other root. An isolated large root would still have to satisfy its own two true plane equations. The proof has not discarded the case that the two heights are bounded.
