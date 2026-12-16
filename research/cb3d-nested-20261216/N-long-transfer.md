# N199. The two exact plane powers exclude the remaining graph of much greater height

This note concludes a conditional exclusion on the **single axial puncture alternative**. The input graphs are just (1) of N197. Let $s\to\infty,\ M/s\to\infty,\ M\le s^{1+1/20}$, and use the graphs $A(u),B(u)$ and their actual radial marks on every fixed disk for sufficiently large index. We have
\[
 A/(s e^u)\to\eta,\quad B/M\to\xi,\quad b(u)\to0,\quad
                   |\eta|=|\xi|=1,\quad b(u)\ne0.
\]
The cost at the center in (2) of N196 is at most $C_0 s$ in parameter $T$. In particular on either sign and both radial determinations, for **each fixed** $C$,
\[
    \log^+\sup_{R<|t|\le CM}|H_\sigma(t,b(0))|
                              \le C_1 s+o_C(s),                      \tag{1}
\]
with a common $C_1$. Under these hypotheses we show a contradiction. A relative estimate over the entire distance $M$ is necessary here; a relative error of order $o(1/s)$ per unit distance would not suffice.

## 1. Growth up to a disk dominated by the plane at the smaller root

Take either $h=\pm ik/2$. Use the corresponding physical weighted scattered term $G(t,u)=\sqrt{t-b}\,s_\sigma(t,b)$ and $H=G_t$, retaining the actual unit plane. Put
\[
        P(t,u)=\sqrt{t-b}\,e^{h(t+b)},\qquad
        H_u=b'V(t,b)G,\quad V=h^2+\frac1{4(t-b)^2}.
\]
Thus $G(A,u)=-P(A,u)$ on the actual mark. We use the following elementary estimate for propagation in $u$ on the high test annuli. For an initial and final point on a straight segment of length $v$ in a fixed compact set, fix an annulus in $t$ with inner radius $c s$ and outer radius $C M$, containing all $A$ on that segment. Use the double turn, or a sufficiently long bounded interval of arguments on the logarithmic cover, and take continuous choices of the weight and actual anchor. Then
\[
 \|H_{\rm end}\|_\infty\le e^{C_2\sqrt{M v}+q_s v}\|H_{\rm start}\|_\infty
       +C_2\int_0^v e^{C_2\sqrt{M(v-l)}+q_s(v-l)} |P(A,u_l)|\,dl.              \tag{2}
\]
Here $q_s=o(s)$ uniformly on this compact set. Indeed the homogeneous operator is
\[
 f\mapsto b' V(t,b)\int_{A(u)}^t f(w)\,dw .
\]
As its lower limit varies, an arbitrary product is not immediately bounded by a Volterra factorial. We justify the estimate below with the error from the varying limit included.

Let $\delta=\sup|b'|=o(1)$ there. Split the operator at a fixed $t_0$ with $|t_0|\asymp s$. The evolution with fixed lower limit has norm at most $e^{C\sqrt{\delta M v}}$ by the double factorial estimate of NSH26-exponent §1. In detail the $j$ nested integrations in $t$ can be taken on successive initial subarcs of the same path from $t_0$, of length $O(M)$ including the turns. This gives a factor $C^j M^j/j!$ besides the time-ordered factor $(\delta v)^j/j!$. The remainder with moving limit is bounded by $C\delta s$ times the norm on the inner subannulus $c s<|t|< C_3 s$ containing all anchors. The evolution restricted to that subannulus is bounded by $e^{C\delta s v}$ by the ordinary integral inequality using paths of length $O(s)$. Variation of constants for the full homogeneous evolution now costs at most
\[
   e^{C\sqrt{\delta M v}}\left(1+C\delta s\int_0^v e^{C\delta s l}\,dl\right),
\]
which yields (2), including its forcing, with $q_s=O(\delta s)$. All constants may depend on the fixed compact set and angular lengths. Paths and primitive operators on the logarithmic cover use a common continuous lift of $A$ over the $u$ compact; such choices have uniformly bounded argument range there by the asymptotic for $A$.

Choose $\theta\in[-\pi,\pi]$ with $h\eta e^{i\theta}=k/2$. Work on the rectangle $x_0<\Re u<x_0+2$, $|\Im u-\theta|<1/10$, with $x_0$ sufficiently large and fixed. Put $m(u)=\Re(h(A+b))$. Estimate (2) from zero to the left edge, with (1), bounds the log norm of $H$ there by
\[
              s\max(C_1,(k/2)e^{x_0})+o(s).
\]
Indeed $M=o(s^2)$ and on the straight segment the real part of $u$ never exceeds $x_0$. Throughout the rectangle $\partial_x m\ge c s$, and on $x_0+1\le\Re u\le x_0+2$ the cost at the left edge is below $m(u)-c's$. Apply (2) horizontally from there, using
\[
       C_2\sqrt{M v}+q_s v-c s v\le C_4 M/s
\]
for large $s$. After integration in $t$ from the actual smaller anchor, this yields
\[
     \sup_{t}|G(t,u)/P(A,u)|\le
                  \exp\!\big(C_5 M/s+C_5\log s\big).                \tag{3}
\]
We can use an annulus with ample margin for $B$ and a fixed finite number of turns. All estimates in this section may first be made on the same larger annulus and restricted afterwards.

## 2. Uniform relative error despite the longer path

On a disk in the last subrectangle put
\[
 \phi=\log P(A,u),\quad l=\frac{h b'}{A'},\qquad
    G(t,u)=-\exp\big(\phi+l(t-A)\big)F(t,u).
\]
Use the actual mark and weight at $A$, so $F(A,u)=1$. Work on the product of the $u$ disk with the fixed annular logarithmic strip in $t$, itself of path diameter $O(M)$ for the $|dt|$ length. The letter $l$ now denotes the displayed holomorphic function, not a path length. With
\[
                    D=\phi'+l'(t-A)-l A'
\]
we have
\[
      (F_t)_u+D F_t=-l F_u+(b' V-l'-lD)F .                           \tag{4}
\]
By holomorphic convergence on the enlarged disk, $|A'|\asymp s$, $\phi'=h A'+O(1)$, $|l|+|l'|=O(1/s)$. Hence $\Re D\ge c s$, $|D-h A'|\le C M/s$ and $|b'V-l'-lD|\le C M/s^2$. We have retained the leading effect of $b'$ in this cancellation.

Equation (3) bounds $|F|$ by $\exp(C s^{1/20}+C\log s)$ on the product. The same bound with an increased constant holds for $|F_t|$ by a unit-disk Cauchy estimate using an enlarged strip, since its inner radius is a fixed multiple of $s$. For a concentric disk shrunk by $2q$, $q=s^{-1/4}$, integrate (4) along the final horizontal segment of length $q$ to an arbitrary point in the smaller disk. The initial derivative term is bounded by $e^{-c s q+C s^{1/20}+C\log s}$. With $N$ the sup of $|F|$ on the larger disk and fixed $t$ strip, the Cauchy estimate gives $|F_u|\le N/q$ on the segment. Thus
\[
    \sup_{\rm smaller}|F_t|
       \le e^{-c' s^{3/4}}+C\left(s^{-2}/q+M/s^3\right)N .
\]
Integrate in $t$ from $A$ along paths of length $O(M)$ in the same strip. The larger disk bound times $C s^{-7/10}$, plus an exponentially small error, bounds $\sup_{\rm smaller}|F-1|$. Iterating on $\lfloor c_0 s^{1/4}\rfloor$ nested disks inside a fixed margin makes the original exponential bound negligible, since $(C s^{-7/10})^{\lfloor c_0 s^{1/4}\rfloor}\exp(C s^{1/20}+C\log s)\to0$. On a fixed small disk one obtains, on the full indicated strip,
\[
                         F=1+O(s^{-7/10}).                           \tag{5}
\]

## 3. The opposite signs disagree

Take the lift of $B$ in the strip giving its actual mark, using the necessary turn. From (5), squaring the two root identities to remove the weight signs, the holomorphic function
\[
       L_h=h(1-b'/A')(B-A)+\tfrac12 \log\frac{B-b}{A-b}
\]
equals $i\pi m_h+O(s^{-7/10})$ on this disk for a single integer $m_h$. Use the **same** logarithm for both signs, fixed on every required compact $u$ disk by the asymptotics in (1) of N197, for instance a branch equal to $\log(M/s)+\log(\xi/\eta)-u+o(1)$. The error statement follows by taking the logarithm of the near-one factor on the small disk and using connectedness. For either $h$ the function $L_h-i\pi m_h$ is holomorphic on arbitrarily large fixed disks for all sufficiently late indices and bounded there by $C_D s^{1+1/20}$. The integer has this bound by evaluating on its own small disk. Apply the three-circle inequality centered at that disk and with outer radius so large that the weight of the outer log bound is less than $1/4$ on any prescribed compact containing both small disks and 0. Thus for both signs, at 0 for example, $L_h=i\pi m_h+o(1)$. Addition gives
\[
                  \Re\log\frac{B-b}{A-b}=o(1).
\]
This is impossible since $M/s\to\infty$. The square-root radial weight is essential. Omitting $b'$ would not give the uniform relative estimate. Using a different illumination would change both anchor values in (2) and in the final logarithmic identity.

## Consequence in this end alternative

Combined with N195–197 this excludes **any sequence** of distinct marked simultaneous heights on the normalized incidence above the same $b$, with smaller modulus $s\to\infty$, larger modulus $O(s)$, and $\lambda_*(b)=O(s)$. This is an exploratory proof, not yet independently verified. The condition concerns a joint curve at a puncture, not a geometric condition required of all physical walls. The argument does not prove that two real ovals force such pairs, or that the continuation of a general matching physical pair has this puncture form.
