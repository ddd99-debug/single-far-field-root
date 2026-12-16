# N470. Removing the polynomial rate from the high record barrier

Use the setting of N466, with a sequence of genuine high zero paths in $r n^2\le |v|\le R n^2$, $r,R>0$ fixed. Write $L_x,L_v$ for the physical lengths. Suppose all the high profiles based at points of this low path have log cost at most $C n$ on their respective disks of radius $\epsilon n^2$ about the simultaneous positions, $\epsilon<r/2$. This is provided along the radial accesses of N468 by N454. Access the initial high position from $b$ by a path of length $O(n^2)$ as in N466. Write $A\ge 1$ for a bound on the true short moduli along the whole low leg and on $|G(x_s,v)|$ for the whole product of the low leg with this high access. Then
\[
 L_x=o(1),\quad L_v=O(n^2)
       \quad\Longrightarrow\quad
            \max_s \log |P(x_s,v_s)|\le \log A+o(n).            \tag{1}
\]
No rate of convergence of $L_x$ is needed.

## 1. A discounted high history

Let $\ell(t)$ denote cumulative high length from $b$ along the access and the zero path. Place the access at negative parameters, the zero path on $[0,1]$ as in N466. Take positive $\alpha,\delta\to0$ slowly enough that $L_x/(\alpha\delta)\to0$, and put $w(t)=\exp(-\alpha\ell(t)/n)$. Thus $-\log w=O(\alpha n)=o(n)$. Write
\[
          H(s)=\max_{t\le s} w(t)|G(x_s,v_t)|.
\]
This includes the access, is continuous, and uses the product determinations of N466. For $0\le a\le s$ with low length from $a$ to $s$ at most $\alpha\delta/n$, and $t\le a$,
\[
    w(t)|G(x_s,v_t)-G(x_a,v_t)|
          \le 2 A+C\delta\sup_{a\le u\le s}H(u).               \tag{2}
\]
Indeed first subtract the two anchor values. Integrate the actual mixed derivative over this low interval and the preceding high path up to $v_t$. The multiplier remains bounded with the full three-dimensional correction. At every intermediate low point the high interval is already available, and
\[
                  \int^{t}_{b} w(t) w(y)^{-1}\,d\ell(y)
                                               \le n/\alpha .
\]
The estimate equally holds starting from $a=t$ if $t$ belongs to the current low block.

## 2. New records cannot be made on one short block

Partition the low path into at most $1+nL_x/(\alpha\delta)=o(n)$ blocks with the stated length bound (one block if the length is zero). Suppose (1) fails on a subsequence with an excess at least $c n$ for some $c>0$. Include the fixed floor $A e^{cn/4}$ in the running maximum of $H$. Some block must raise that maximum by a factor at least four, since otherwise the final log maximum is at most $\log A+cn/4+o(n)$, whereas it is at least $\log A+cn-o(n)$ by the true high equation and the discount. Use the first time $s$ on such a block when the factor is four, with $H(s)=M$. Denote the start of the block by $a$. Then $A/M=o(1)$ and $\sup_{a\le u\le s}H(u)\le M$.

Let $t_0\le s$ attain $H(s)$. If $t_0\le a$, (2) gives $M\le M/4+o(M)$, impossible. Thus $a<t_0\le s$. Applying (2) from $t_0$ to $s$ shows
\[
          w(t_0)|P(x_{t_0},v_{t_0})|\ge (1-o(1))M .
\]
Use this earlier actual zero as the new center. Put $P_*=P(x_{t_0},v_{t_0})$. **Every** preceding high position through $t_0$ now carries $|G(x_{t_0},v_t)|\le(1+o(1))|P_*|$ since $H(t_0)\le M$ and $w(t)\ge w(t_0)$. On the portion $a\le t\le t_0$, (2) applied from $t$ to $t_0$ gives
\[
                 G(x_{t_0},v_t)=-P(x_t,v_t)+o(|P_*|).           \tag{3}
\]
Also $|P(x_a,v_a)|\le (1+o(1))|P_*|/4$. The varying low arguments differ by $o(1)$. Consequently $|v_{t_0}-v_a|$ is bounded below by a constant $c_h>0$, since for $|v_{t_0}-v_a|\le c_h$ the ratio of the plane moduli is at least $(1-o(1))e^{-|h|c_h}$. Use a fixed $c_h$ with $e^{-|h|c_h}>1/2$.

Apply N466 §2 to $-G(x_{t_0},v_{t_0}+z)/P_*$, with the path backwards through all the high history until the first disk exit, using the access as necessary. The log upper bound and the crossing are as required. Use (3) on the last portion inside distance $c_h$ in place of the unit disk. The limiting entire function has at most square-root exponential growth and equals $e^{hz}$ identically, a contradiction. This proves (1).

## 3. Application to actual radial positions

Both conclusions (2) and (3) of N468 hold replacing its hypothesis (1) by
\[
                   \int_{\delta T}^T |x'(s)|\,ds=o(1)
                                    \qquad(0<\delta<1).         \tag{4}
\]
Indeed all high length, upper growth, starting access and short estimates in N468 hold without a rate in (4). Distortion gives $o(1)$ for the terminal low adjustment too. The high segment after the last crossing of $r T^2$ in that proof has a supposed excess $\ge\eta T/2$ over the log of the available $A$. Apply (1) directly without truncating the endpoint. This proves the real-part comparison, hence the same sharp strip coefficient.

This applies in particular along every rectifiable access ray. The proof allows the angles themselves to vary. It still permits long physical travel on macroscopic intervals of logarithmic chart depth. The gain comes from the actual history of one high root, including the full growing exponential selected at its record. Terminal inverse moments alone do not give (1).
