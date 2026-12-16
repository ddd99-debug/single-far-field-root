# NCJ50-02. Infinite price forces arbitrarily long near-reversals at typical inputs

Use NCJ50-01, in particular (1) and (2) there. For almost every $x\in\{h=0\}$ satisfying (1) there, for **every** $a<1$ and every initial cutoff $n_0$,
\[
 \sup_{n\ge j\ge n_0}\ \frac{L_n(x)}{2^{a(n-j)}L_j(x)}=\infty.        \tag{1}
\]
Here the test is over all intermediate relative windows, and is not a power law relative to a fixed initial height. In particular one can find $j_i\to\infty$, $b_i\to\infty$, $\epsilon_i\downarrow0$ with
\[
 \frac{S_{j_i+l}(x)}{S_{j_i}(x)}\ge 2^{-\epsilon_i l}
                   \qquad(0\le l\le b_i).                          \tag{2}
\]
One may replace the dyadic radii in (2) by all intermediate radii after choosing the starting and ending radii continuously. Consequently some half-plane tangent $W$ of the actual output of N396 at this angle, normalized to $W(i)=i$, satisfies
\[
                     \Im W(iy)\ge1\qquad (0<y\le1).                \tag{3}
\]
In particular $\Re W'(i)\le0$. Its normalized hyperbolic derivative need not be zero. A change of radial sign cannot be inferred to be critical as a holomorphic map.

## 1. Whitney accounting

Suppose (1) fails on a positive length set. Pass to a compact positive length subset $E$ on which the inequality with a fixed $a<1$ and common finite bound $C$ holds for all $n\ge j\ge n_0$. This passage uses countably many choices, increasing $a$ if necessary. Cover $\mathbb R\setminus E$, up to endpoints, by dyadic Whitney intervals $I$ of length $\ell_I$ with
$\ell_I\le\operatorname{dist}(I,E)\le4\ell_I$ and choose $x_I\in E$ with $\operatorname{dist}(I,x_I)\le4\ell_I$. Maximal dyadic intervals satisfying the lower bound have the indicated properties. At the scale $\ell_I$
\[
                   \int_I h(t)dt\le C_1 \ell_I^2 L(x_I,\ell_I).
\]
If $x\in E$ and $[x-r_n,x+r_n]$ meets $I$, necessarily $\ell_I\le r_n$ and $|x-x_I|\le6r_n$. Thus $L_n(x)\asymp L_n(x_I)$ by the kernel. The contribution of this interval to $\int_E v_n\,dx$, for $n\ge n_0$, is at most
\[
 C_2\frac{\ell_I^2 L(x_I,\ell_I)}{r_n L_n(x_I)}
           \le C_3\ell_I\,(\ell_I/r_n)^{1-a}.
\]
The sum over $n$ is at most $C_4\ell_I$ because $a<1$. All contributing intervals lie in a bounded neighborhood of $E$, so their lengths sum to a finite number. As $h$ vanishes on $E$, this gives $\int_E\sum_{n\ge n_0}v_n\,dx<\infty$, contradicting (6) in NCJ50-01 and the divergence of $L_n$.

## 2. Continuous windows and genuine output

Put $s=-\log_2 r$ and use the continuous $S(x,r)=r L(x,r)$. For arbitrary $\epsilon_i\downarrow0$ choose by (1) an ending scale $t_i>i$ with
\[
       \log_2 S(x,2^{-t_i})+\epsilon_i t_i
                 \ge i +\log_2 S(x,2^{-a_i})+\epsilon_i a_i
\]
for some $i\le a_i<t_i$. Minimize the left function over the entire interval $[a_i,t_i]$, obtaining $j_i$. Since $S(x,r')/S(x,r)\le r/r'$ for $r'\le r$, we have $b_i=t_i-j_i\ge i/(1+\epsilon_i)$. The minimizing property gives (2) for all real $l$ in its range. Integer minimization instead gives the dyadic assertion.

In the physical application choose the true log-angle branch $w_j$ of N396, and write $r=2^{-j_i}$ with the continuous selection. Every compact subset of $\mathbb H$ lies in the rescaled truncated cap for all large $i$. On these subsets take
\[
       W_i(\zeta)=
       \frac{w_j(x+r\zeta)-\Re w_j(x+ir)}{\Im w_j(x+ir)}
\]
in a fixed input coordinate, equivalently with the origin translated to $x$ as in N396. These maps take values in the upper half-plane. They are normal by the disk transform centered at $i$. A limit takes values there because $W_i(i)=i$. Formula (1) in N396 and $L(x,r)\to\infty$ transfer (2) to (3) for every fixed $y$ simultaneously (the error is $O_x(r)$ at the starting height and $O_x(ry)$ at the ending height). Thus the genuine output has this limiting property. A uniform strictly positive power contraction of all its relative downward windows would already preclude infinite price on a set of positive input mass.

## 3. Scope

The angular law in N396 uses a single density on each of countably many list charts, so Whitney accounting applies, including at the first possible loss along an observed marked path. Neither N398 nor an assertion about nearly linear size relative to a fixed tip controls (2). The profile $W(\zeta)=-1/\zeta$ realizes (3) with hyperbolic derivative of modulus one. Even at a simple limiting pressure contact, a separate argument about the other physical slots is necessary.
