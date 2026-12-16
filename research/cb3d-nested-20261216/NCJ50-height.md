# NCJ50-01. The dilation increase must be paid by survivors higher than the current output scale

Use the fixed nonnegative bounded measured survivor density $h=h_j$ of N396 in one angular input chart, extended by zero outside its interval. Use Lebesgue measure on that line. The following assertion holds at a.e. point $x$ with $h(x)=0$ and
\[
                    \int\frac{h(t)}{(t-x)^2}\,dt=\infty.             \tag{1}
\]
It is useful with the genuine tested lists of N396; no free choice of a new density at each scale is allowed. Put $r_n=2^{-n}$ and
\[
 \begin{split}
  L_n(x)&=1+\frac1\pi\int\frac{h(t)}{(t-x)^2+r_n^2}\,dt,\qquad
             S_n(x)=r_n L_n(x),\\
  w_n(x)&=\frac{L_n(x)-L_{n-1}(x)}{L_n(x)},\qquad
             A_N(x)=\sum_{n=1}^N w_n(x),\\
  v_n(x)&=\frac{1}{\pi r_n^2 L_n(x)}
                         \int_{|t-x|\le r_n} h(t)\,dt .
 \end{split}                                                       \tag{2}
\]
Then $A_N\asymp \log L_N$ as $N\to\infty$, and for **every fixed** $K>0$
\[
 \liminf_{N\to\infty}
 \frac1{A_N(x)}\sum_{n=1}^N
     \frac{\int_{|t-x|\le r_n,\ h(t)\le K S_n(x)} h(t)\,dt}
          {\pi r_n^2 L_n(x)}=0.                                    \tag{3}
\]
Thus for an absolute $c>0$,
\[
 \limsup_{N\to\infty}\frac1{A_N(x)}\sum_{n=1}^N
      \frac{\int_{|t-x|\le r_n,\ h(t)>K S_n(x)} h(t)\,dt}
           {\pi r_n^2 L_n(x)}\ge c .                                \tag{4}
\]
There is one sequence of terminal indices $N$ on which the retained fraction in (4) holds simultaneously for all fixed $K$. Also the inverse-square integral (1) still diverges on the set
\[
                 h(t)>K\, |x-t|\, L(x,|x-t|),                     \tag{5}
\]
where $L(x,r)$ denotes the formula in (2) with continuous $r$. The reciprocal of distance alone in (5) would miss the additional divergent dilation factor. In the physical application the comparison is with the actual imaginary height of the last slot from an input at the current depth, up to a fixed factor, not with an imposed small height.

## 1. Localized increase accounting

One has $1\le L_n/L_{n-1}\le4$, so $0\le w_n\le3/4$ and $A_N$ is comparable to $\log(L_N/L_0)$. In particular $A_N\to\infty$ at (1). Direct subtraction of the two kernels gives
\[
    L_n-L_{n-1}=\frac1\pi\int
           \frac{3r_n^2h(t)}{[(t-x)^2+r_n^2][(t-x)^2+4r_n^2]}\,dt .
\]
Consequently $v_n\le C w_n$, and partitioning the outer regions into dyadic annuli gives
\[
          w_n\le C v_n+C\sum_{l=1}^{n-1} 4^{-l} v_{n-l}
                             +C_h4^{-n}.                            \tag{6}
\]
Indeed for radius $2^l r_n$ the subtracted kernel is at most $C4^{-l}/(2^l r_n)^2$ and $L_n\ge L_{n-l}$. The exterior part beyond a fixed radius uses bounded integrable $h$. Thus $A_N\le C\sum_{n\le N}v_n+C_h$. For $|t-x|\le r_n$, all $L_j(t),L_j(x)$, and also $w_j(t),w_j(x)$, are comparable by absolute constants for $j\le n$, by the explicit positive kernels. In particular $A_n(t)\le C A_n(x)$.

## 2. Cost at a fixed survivor

Set $F_n(t)=h(t)/S_n(t)$. The exact identity
\[
                 F_{n+1}=2(1-w_{n+1})F_n
\]
implies, for every $K'>0$ and consecutive indices $a\le b$,
\[
         \sum_{n=a}^b F_n(t)\,1_{\{F_n(t)\le K'\}}
                         \le C K'\big(1+A_b(t)\big).                \tag{7}
\]
Indeed $f_n=\min(2K',F_n)$ satisfies
$f_{n+1}\ge f_n+F_n1_{\{F_n\le K'\}}-2K'w_{n+1}$. Sum and use $w_{b+1}\le1$. The recurrence controls how many times a survivor can contribute at subcritical size, without an integrability assumption on height divided by gap width.

## 3. A stopped Fubini estimate

Let $E$ be any compact set in $\{x:h(x)=0,\ (1)\text{ holds}\}$, with the representatives fixed, and $B=\{t:h(t)>0\}$. For $M>1$ use the consecutive indices satisfying $A_n(x)\le M$. Denote the summand in (3) by $v_n^{\le K}$. For late indices $n\ge n_0$, integrate their stopped sum over $E$ by reversing the order of integration. If a term at $t$ occurs then
\[
 t\in B,\quad \operatorname{dist}(t,E)\le r_{n_0},\quad
                A_n(t)\le C M,\quad F_n(t)\le C K .
\]
The integral in $x$ of the kernel for this $t$ is at most $C F_n(t)$ because its allowed interval has length $\le2r_n$ and $L_n$ is comparable there. By (7), with the consecutive cutoff applied now at $t$ and with finite truncations if necessary,
\[
    \int_E\sum_{n\ge n_0,\ A_n(x)\le M} v_n^{\le K}(x)\,dx
            \le C K(1+M)\,|B\cap\{\operatorname{dist}(t,E)\le r_{n_0}\}| .
                                                                    \tag{8}
\]
The rightmost length tends to zero as $n_0\to\infty$ by compactness and disjointness. The omitted initial part costs at most $C n_0 |E|$. Divide by $M$, take $M\to\infty$ and then $n_0\to\infty$. Fatou gives zero lower limit a.e. for the nonnegative normalized stopped sum. At (1) the final index $N$ before crossing $M$ is finite and has $A_N=M+O(1)$, proving (3). Compact exhaustion proves the assertion up to a null set. One may choose the vanishing sequence by successively increasing integer thresholds $K$, by monotonicity. Equations (4) follow by (6).

Finally if $|t-x|=d\le r_n$ then $d L(x,d)/S_n(x)$ need not be bounded independently of $d/r_n$. To verify (5) we therefore localize to a fixed number of outer shells. For every $l\ge1$ the contribution of $d\le 2^{-l}r_n$ to $v_n$ is
\[
                 4^{-l}\frac{L_{n+l}(x)}{L_n(x)}v_{n+l}(x).
\]
This need not be small during a long sharp rise, so the following argument avoids discarding those rises. Write $D_j=\pi^{-1}\int_{r_{j+1}<|t-x|\le r_j}h(t)/(t-x)^2\,dt$ and $P_j=1+\sum_{i\le j}D_i$ with negative scales included in the finite initial term. If the restricted integral in (5) were finite, denote this finite part by $C_*$. On the other part of shell $j$,
\[
            D_j\le D_j^{\rm restricted}
              +C K\,L_j(x)\,\frac{|B\cap(x-r_j,x+r_j)|}{r_j}.
\]
The last density tends to zero at a.e. $x\notin B$, so $D_j=o(L_j)$ using $L_j\to\infty$. Also $L_j\asymp P_j+\sum_{i>j}4^{j-i}D_i$ and $L_j=o(2^j)$ by the Lebesgue point condition and Poisson convergence. Hence $L_j\le C P_j$ eventually. To see this, for $j$ large put $U_j=\sup_{l\ge j}2^{j-l}L_l<\infty$ and use $D_i\le\delta L_i$ for $i>j$. For $l\ge j$ the bound on $L_l$ gives
\[
             2^{j-l}L_l\le C P_j+C'\delta U_j
\]
by summing the two geometric series. Absorb with $\delta$ small. This proves the assertion and $P_{j+1}/P_j\to1$. Thus $L_{n+l}/L_n\le C 2^l$ on the tail. The total inner-shell contribution through $N$ is now bounded by $C 2^{-l}(A_N+l)$ using (6) and $v_j\le C w_j$. Choose one fixed large $l$ so this is smaller in upper ratio than half the universal constant in (4). On the retained shells $2^{-l}r_n<d\le r_n$ we have $d L(x,d)\le C_l S_n(x)$. Apply (4) with $K C_l$. The resulting divergent sum comes entirely from (5), impossible since each such $t$ contributes at most $C h(t)/|t-x|^2$ in the full sum, by geometric summation and $L_n\ge1$. This proves (5).

## 4. Application

N396 uses countably many list buffers and initial angle intervals, so the preceding null exclusions hold at the genuine inputs in question. By its Poisson comparison the height at depth $r_n$ is $S_n(x)+O_x(r_n)$ (use the same real jet estimate for these dyadic depths), and this also holds for intermediate depths with continuous $S(x,r)=rL(x,r)$. At (1) the relative error tends to zero. Thus arbitrarily high relative survivors are necessary on the **actual** earlier marked returns. At first failure $j=m+1$, their return distance is exactly the shortest directed marked length $m$. The high payments can still be restricted to N400 (3) in the simple case: the excluded contributions are absolutely integrable against $d^{-2}$ by that estimate. No new boundary regularity of a true survivor is being used. In particular (8) is not an assertion that the remaining high payments are integrable.
