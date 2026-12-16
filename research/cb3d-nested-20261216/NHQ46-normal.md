# NHQ46-02. Many pressure maxima with a genuine two-sided normal limit

Use the one-sheet finite expanding collar of NHQ46-01. Let $P(v)$ now denote the **single-level** maximum of $\log(2+|Z(x,b)|)$ over the two entries and $g(x)=e^{-v}$, $b\in\mathcal T$. Suppose $\beta=\limsup P(v)/v>0$, equivalently positive growth in N359. Fix $0<\alpha<\beta$. The following choice of N359 maxima will be useful. At diverging $T$ with $P(T)>(\alpha+c)T$ there are $\gtrsim T$ distinct unit intervals in $[c_0 T,T]$ providing a maximizing input of depth $s$ and a value $U=e^{P(s)}$. After discarding end strips of width $o(T)$ and $o(T)$ additional intervals one can arrange, for any sequence of such choices, as follows.

1. For $v\le s$, $v\ge s_0$,
\[
           e^{P(v)}\le U\,e^{-\alpha(s-v)-KQ_T\int_v^s L},
          \qquad Q_T/\sqrt T\to\infty,\quad Q_T=o(T).                \tag{1}
\]
The numerical sequence $Q_T$ may grow slowly relative to $\sqrt T$ and $K$ is a sufficiently large fixed constant. One has $\log U\ge\alpha s+c_1T$ and $Q_T\int_{s-A}^{s+A} L\to0$ for every fixed $A$.
2. With $X=\phi(x)=\xi e^{-t}$, $|\xi|=1$, $t=e^{-s}$ at such a peak, write $x(w)=\psi(\xi e^{-tw})$ on compact subsets of $\Re w>0$. The anchored weighted cosine columns divided by $U$ converge after subselection to one column $f$ independent of the fixed remote anchor on coherent determinations. For $\|\cdot\|$ the maximum of the two moduli,
\[
     \|f(1)\|=1,\qquad
     \|f(w)\|\le
       \begin{cases}
       (\Re w)^{-\alpha}, &\Re w\ge1,\\
       C(\Re w)^{-B}, &0<\Re w<1 .
       \end{cases}                                                  \tag{2}
\]
Here $C,B$ are fixed. Thus the conclusion is not merely a backwards envelope on the older half-plane.
3. At the central peak N359 applies to **every** root with $|q|\le Q_T$. All such roots are low and coalesce physically in the sense of that note. On each compact subset of the $w$ half-plane the full active list consists of a low group and at most one distinguished root tending locally uniformly to infinity. The low group approaches the same physical point as $x(w)$ uniformly after subselection. Moreover at every $w$ with $f(w)\ne0$ the exceptional root, if present, satisfies $|q(w)|/\sqrt T\to\infty$ locally uniformly. This does not compare the different low prime ends.

## Choice of levels

Write $I(v)=\int_{s_0}^v L(u)du$. Since $I(T)=o(\sqrt T)$ by N353, take $Q_T/\sqrt T\to\infty$ slowly enough that $Q_T I(T)=o(T)$ and $Q_T=o(T)$. Set
\[
 G_T(v)=P(v)-\alpha v-KQ_T I(v),\qquad
 R_T(v)=\max_{s_0\le u\le v}G_T(u).
\]
The needed uniform local growth estimate is
\[
           R_T(b)\le R_T(a)+M(b-a)+C_*,\qquad s_0\le a\le b\le T.   \tag{3}
\]
We need it only when $R_T(a)\ge c_1T$ for a fixed $0<c_1<c/4$, which is the range proved below.

Suppose (3) fails with constants $M,C_*$ to be chosen. Maximize $G_T(v)-M(v-a)_+$ through $b$. Some maximizing $s>a$ has $G_T(s)-M(s-a)>R_T(a)+C_*$. Set $U=e^{P(s)}$. We have (1) with an additional factor $\exp[-M(s-v)]$ on $a\le v\le s$ and $\exp[-C_*-M(s-a)]$ on $v\le a$. Also $\log U\ge\alpha s+c_1T$. The estimate $P(s)=O(1+s)$ gives $s\gtrsim T$. Along the whole remote circle each fixed component at this input differs from its value at a maximizing anchor by $o(U)$ on bounded continuations. Indeed integrate $(Z_b)_x=VZ$ along the low radial leg and then on the circle as in N359. The normalized derivative is at most
\[
          O(1/U)+C\int_{s_0}^s L(v)e^{-\alpha(s-v)}\,dv=o(1).
\]
Pick one of the roots of size at most $C_1\sqrt T$ from NLS45-09. If $|\phi(q)|<2r_*$ apply (2) of NHQ46-01 and (1), bounding $|x-x(v)|$ by $C\int_v^s L$. The relative integral cost is at most
\[
 C Q_T\int_{s_0}^s L(v)
    \exp\left(C\sqrt{Q_T\int_v^sL}-KQ_T\int_v^s L\right)dv
        \le C\int_0^\infty e^{C\sqrt r-Kr}dr .
\]
This is arbitrarily small with fixed large $K$. The initial term is $o(U)$ and the plane plus sine value at such a root has log at most $O(1+\sqrt T)$. This is a contradiction for the maximizing component. The same proof works up to $Q_T$.

On the bounded legs of N357 use (3) of NAP36-kernel with $\epsilon<\alpha/2$ in N357. The corner and compact pieces divided by $U$ tend to zero. As in N359, on either leg above $s_0$ the depth difference $s-v$ is at least the backwards time $\tau$, and on the second also at least $\tau+\log\lambda$. The two integrals in that formula divided by $U$ therefore cost at most
\[
         C_\epsilon/(M+\alpha-\epsilon)
                + C_\epsilon e^{-C_*}/(\alpha-\epsilon)
\]
in total, by splitting at $v=a$. The second endpoint term costs at most $\max(\lambda^{-M-\alpha},e^{-C_*})$ or $o(1)$ on a compact piece. Choose $M,C_*$ sufficiently large, depending on $\alpha$ and the fixed configuration. The first endpoint still has relative size $1-o(1)$, inconsistent with the bounded prescribed value at a true root. This proves (3) on the indicated range.

Now $R_T(T)>(\alpha+c)T-\alpha T-o(T)$. After $R_T$ first reaches $c_1T$, there must be $\gtrsim T$ unit intervals of increase, by (3). On each one choose a level attaining a new running maximum, which gives (1). Its depth is $\gtrsim T$ by $P(s)=O(1+s)$. For every fixed $A>0$ the sum of $Q_T\int_{s-A}^{s+A}L$ over these choices away from the ends is $O_A(Q_T I(T))=o(T)$ by bounded overlap. Discard $o(T)$ intervals and use a slow diagonal choice in $A$ to obtain the assertion at all fixed windows. For $v\ge s$ through $T$, (3) gives
\[
          P(v)-P(s)\le C_*+(\alpha+M)(v-s)+KQ_T\int_s^v L.         \tag{4}
\]
This proves the two-sided bound on every fixed window.

## Normal limits and labels

On compact subsets in $w$, the levels are $s-\log\Re w$. The analytically chosen determinations exist on each fixed simply connected exhaustion for all large $T$. Equations (1),(4) give normality and (2), by the circle derivative estimate above which also applies at $x(w)$ with normalization $U$ on compact sets. For a maximizing component moving with $T$ take a subsequence. Coherence of transported signs suffices.

At $w=1$, the preceding exterior argument and (1) exclude every $|\phi(q)|<2r_*$ with $|q|\le Q_T$. On the bounded legs use N359 verbatim with (1), in particular with the fixed gap $\lambda^{-\alpha}$. Only coalescing bounded low roots remain. There is at most one other by NLS45-09. After subselection their number is fixed. For clarity, a disk-valued multiset of $d$ analytic images on a simply connected parameter disk, with a prescribed image $Y$ over $w$, has an image at the center within pseudohyperbolic distance $\le r^{1/d}$ of $Y$ when $w$ has disk modulus $\le r<1$. This follows by Schwarz applied to the product of the automorphisms taking $Y$ to zero. Apply this on disks uniformizing larger and larger fixed subdomains of the half-plane with center 1. Thus each low cluster stays in a bounded hyperbolic neighborhood of its central values on every fixed compact set. Koebe distortion, $d_y\to0$ and N359 give the claimed physical collapse. The possible nonlow central image in the disk tends to zero. Its cluster remains separated on each fixed compact set so it is a single holomorphic branch there on a slightly larger exhaustion. These disk values never vanish, and hence tend uniformly to zero on compact subsets by Hurwitz. The corresponding physical position diverges.

Finally suppose along $w_T\to w$ with $f(w)\ne0$ the exceptional label has size $O(\sqrt T)$. Use (2) of NHQ46-01 with the low radial leg for $x(w_T)$, whose level $s'=s+O(1)$. Through $s'$ the prices relative to $U$ are bounded by
\[
        C_w \exp\left(-KQ_T\int_v^{s'} L\right)
\]
by (1),(4) and the vanishing local cost. The integral in (2) now costs $O_w(\sqrt T/Q_T)=o(1)$ after division by $U$, by the same substitution $r=Q_T\int_v^{s'} L$. The initial and prescribed terms are $o(U)$, contradicting the nonzero limit. This proves all assertions.

The conclusions concern actual active roots. The extension to the full half-plane does not regularize $\psi$ at its boundary or preclude collapse into several distinct access regions at the same physical point.
