# N404. One signed high excursion, allowing unbounded imaginary offsets

Use N402. Freeze the low arguments $a,c$ in a fixed compact set, with $\theta,\beta$ in fixed compact subsets of $\mathbb C^*$. These four parameters may vary from test to test. Consider $R\to\infty$ and a continuous parametrized pair $(v,u)$ with
\[
 |v|,|u|\le K R,\quad \min(\Re(hv),\Re(hu))\ge d_0 R,\qquad
                  \operatorname{diam}\{v\}\ge d_0 R                 \tag{1}
\]
for fixed $K,d_0>0$. Fix $\gamma>0$. There are $K_1>1$ large and $\epsilon>0$ small depending on the indicated fixed bounds such that the following is true. Use two single-valued functions $C_a,C_c$ on $R/K_1<|\cdot|<K_1 R$, holomorphic with $\log^+|C_i|\le\epsilon R$. Assume on the pair, with square roots continued,
\[
 \begin{split}
 |P_a(v)-\theta P_c(u)|&\le e^{-\gamma R}|P_a(v)|,\\
 |C_a(v)+D_a(v)-\beta(C_c(u)+D_c(u))|&\le e^{-\gamma R}.
 \end{split}                                                       \tag{2}
\]
Then necessarily
\[
               |a-c|+\sup_{\rm pair}|u-v|\longrightarrow0 .         \tag{3}
\]
Thus even an unbounded pure imaginary difference of size $o(R)$ cannot be hidden in the choice of the plane branch. The $C_i$ need not agree, satisfy any extension across the low set, or have nonzero lower size. They model the weighted single-valued cosine and allow independent additive constants.

## 1. Exact replacement of the growing plane

In the common half-plane of (1) use the determination of $\log(u/v)$ given by subtracting the two logs there. With $\kappa=2h$, set $\lambda=\theta^{-2}e^{2\kappa(a-c)}$. By (2) there is one $\Delta$, $e^{\kappa\Delta}=\lambda$, such that throughout the paired path
\[
                   u=v+\Delta-\kappa^{-1}\log(u/v)+O(e^{-\gamma R}).
\]
Indeed after squaring and taking the logarithm the integer is locally constant on the parameter interval. Thus $\Re\Delta=O(1)$, $|\Delta|\le C_* R$. On a fixed small proportional enlargement into the same signed half-plane, still with $\Re(hv)\ge d_0 R/2$, the exact equation
\[
                     s=v+\Delta-\kappa^{-1}\log(s/v)               \tag{4}
\]
has a holomorphic solution $s=s(v)=v+\Delta+O(1)$ by contraction on a fixed large disk about $v+\Delta$. The logarithm is uniformly bounded there and the contraction ratio is $O(1/R)$. Uniqueness gives $s(v)-u=O(e^{-\gamma R})$ along the curve. This calculation also works in the unbounded half-plane to the right or left in question; the ratio stays in a bounded annulus. By Cauchy on proportional disks and N402 §1, replacing $u$ by $s(v)$ preserves the second inequality in (2) with exponent $\gamma/2$ for $\epsilon$ small. Choose $K_1$ to accommodate every boundedly enlarged annulus below in the initial $R$ calculation.

## 2. Extraction by one simultaneous turn

Put $M=1+|\Delta|$. On $|v|>C_2 M$ for a sufficiently large fixed $C_2$, use (4) with the logarithm near one, again a contraction. The solution is single valued, $s(v)=v+\Delta+O(M/|v|)$, and agrees with the preceding determination on the remote part of the half-plane by uniqueness. Choose $K_2$ large so $K_2 R>10 C_2 M$ for all tests. On the initial half-plane chart out to radius $2K_2R$, continued to the full ring about $K_2 R$, the functions in the second equation are holomorphic with log upper bound $\epsilon R+O(\sqrt R+\log R)$ on each fixed turn. Here $v,s(v)$ stay at radii bounded above and below by fixed multiples of $R$. Thus $K_1$ can be chosen before $\epsilon$.

The improved bound $e^{-\gamma R/2}$ on the projected curve gives $e^{-cR}$ on a disk of radius comparable with $R$ and then on the whole circle $|v|=K_2 R$ including an extra turn, with $c>0$ uniform for sufficiently small $\epsilon$. Here are details of the propagation used in this argument. After scaling by $R$ take a subarc reaching a sufficiently small fixed displacement from its initial point, available by (1). Within an enlarged disk contained in the chart, a planar Brownian motion starting near the center has probability bounded below of hitting the subarc by a loop in a smaller annulus. Such a loop has positive probability by following a fixed winding polygon in small tubes with a transverse crossing at its ends. Apply subharmonic sampling to the log modulus, with the given upper bound elsewhere. Propagate to the ring along a bounded number of overlapping disks of fixed scaled radii in these charts, using three circles on each. All constants are independent of the tests: a path through the signed half-plane to the far end and then around the ring has bounded scaled length and positive scaled clearance. Thus the saving has a fixed positive coefficient, with only a fixed multiple of $\epsilon$ lost. This proves the asserted smallness after both continuations; the two determinations at each comparison point are reached with compatible analytic signs.

Both $v$ and $s(v)$ wind once. The $C_i$ remain unchanged and the two $D$ terms change sign. Subtract and divide by the first square root. For a choice $\beta'$ equal to $\beta$ up to sign,
\[
 B(v)= f_a(v)-\beta'\sqrt{s(v)/v}\,f_c(s(v)),\qquad
       \max_{|v|=K_2 R}|B(v)|\le e^{-c'R}.                         \tag{5}
\]
The quotient square root is near one in the exterior $|v|>C_2 M$. On this entire exterior $B$ is holomorphic and single valued. Crucially it now has only the square-root log growth of N402, including for radii much smaller than $R$.

## 3. Bounded offsets

Pass to a subsequence on which all bounded parameters and $\Delta$ converge. On a common exterior annulus the functions $B$ converge locally uniformly by (4). Every fixed Laurent coefficient of the limit vanishes, by integrating on the circles in (5), where the exponential beats every fixed power. Thus (5) is an exact identity of the limiting germs. Squaring (4) in the sense of the squared plane relation gives $s e^{\kappa s}=\lambda v e^{\kappa v}$, hence the first relation of N402 (1) with a fixed nonzero factor on a test disk. Its second relation follows from $B=0$. Therefore $a=c$ in the limit and $s=v$, so $\Delta\to0$ by (4) at infinity. On the original path the logarithm is from the same half-plane and $s=v+\Delta+O(1)$, hence $|u-v|\to0$ uniformly.

## 4. Offsets tending to infinity

Suppose $|\Delta|\to\infty$. By three circles with inner radius $2 C_2M$, (5) implies
\[
                    \max_{|v|=4 C_2M}|B(v)|
                           \le \exp(-c_3 R/\log(2+R)).
                                                                    \tag{6}
\]
Indeed the outer log value has weight at least $c_4/\log(2+R)$, and the inner upper cost is $O(\sqrt M)$ by N402. Constants can be reduced whenever needed. We next take a turn about $v=0$ alone. All the following disk comparisons are made at scale $|\Delta|$. Use $v=\Delta z$ and follow a path from the outer circle on the positive real $z$ ray to $z=1/4$, once positively around $|z|=1/4$, and back to a neighborhood of $1/4$. The bounded scaled charts avoid both $0,-1$. Along them $s=\Delta(z+1)+O(1)$ by continuing (4) with the corresponding logarithm; the same contraction proof works since the logarithm stays bounded on the entire finite chain with its new determination. The continuing $B$ has upper log cost $O(\sqrt M)$, negligible compared with $R/\log(2+R)$. Propagate (6) along this chain as in §2. For an initial disk use three circles as above on a small fixed relative annulus about $4 C_2M$, still well inside the outer radius. At $z$ near $1/4$, both values of $B$ are bounded by $\exp(-c_5 R/\log(2+R))$.

Write $s_0,s_1$ for the two solutions there. The logarithm of $s/v$ has lost $2\pi i$ in its branch relative to the original local one, while $s_1-s_0=O(1)$. Thus
\[
 s_1=T(s_0),\qquad T(w)=w+2\pi i/\kappa-\kappa^{-1}\log(T(w)/w)
                       =w+2\pi i/\kappa+O(1/w)
\]
with the last logarithm near zero. This defines a single holomorphic germ for **all** $|w|$ sufficiently large, independent of the offsets. The square-root ratio in (5) picks up an extra minus sign, in addition to the factor $\sqrt{T(w)/w}$ near one. Subtraction of the two estimates yields
\[
              |f_c(w)+\sqrt{T(w)/w}\,f_c(T(w))|
                           \le e^{-c_6 R/\log(2+R)}
                                                                    \tag{7}
\]
on a disk of radius comparable to $M$ at modulus comparable to $M$. This disk is present because $s_0=\Delta(z+1)+O(1)$ there, by Rouché. All divided factors are bounded away from zero. The expression in (7) is single-valued in a common exterior and has log cost $O(\sqrt M)$ on any fixed larger relative annulus. A bounded chain of disks propagates the smallness to a full circle of radius $3M$, reducing $c_6$. Extract a convergent subsequence of $c$. The Laurent argument from §3 gives the identity of (7) with right side zero at that limiting $c$. But $T e^{\kappa T}=w e^{\kappa w}$, and N402 at that same $c$ forces $T(w)=w$, a contradiction. This completes (3).

### Scope

In the one-sheet physical system the even terms are the weighted cosine at the two frozen low arguments, with their actual determinations and allowed additive constants. Their single-valuedness on the exterior annuli is exactly NNT42, before its alternative. The conclusion requires absolute smallness of the opposite comparison in (2) and a sufficiently small upper log cost for those even terms. A comparison merely small relative to a large accumulated pressure need not satisfy these bounds. Nothing here assumes a second matching experiment or identifies arbitrary high contacts with pole trajectories.
