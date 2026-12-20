# Does the far field of one unit incident plane determine every legal three-dimensional Dirichlet obstacle?

## Checks of the signed pressure and the two frequency caps

Author-side countercheck of [directed-caps.md](directed-caps.md), §§2–3 and (325). The inspected file had SHA-256 032a45c514922e19101be28688958d6dd9e4a9a0962514130674ee893e1a0a65. I use the notation of that draft and of [tilted-integrated.md](tilted-integrated.md), denoted by D. This check does not cover the additional frequency test of §4 or its imported flux estimate.

I found no failure of (329)–(331) or (325) for the stated matched pairs with $M\ge1$. The pressure coefficient comes with opposite signs at the two carriers, using the same complex field. The pressure commutator remains smaller than the integrated cap norm. I give the checks explicitly, including the effect of arbitrarily large initial phases, the absolute pressure test and its differentiated kernel.

### 1. Chart and first sine

Use $L=4096R^{5/2}$, $B(x)=b_L(x)$ and $M=\|Bw\|_2\ge1$. The bound from §2 of [directed.md](directed.md) is $N\le CS^3$, with $S$ larger than every fixed power of $R$. Its derivation was checked in [stress-tail-pressure.md](stress-tail-pressure.md) §1 and does not require the extra assumption (304). Thus at $D_0=S^{.1}$ the old polynomial bounds (306) are sufficient. For example $L\le S^{.01}$ eventually, so $B$ at distances at least $cD_0$ is bounded above by $\exp(-c'S^{.0135})$. Multiplying any of the rough bounds of (306) by this factor gives $O_m(S^{-m})$ for every fixed $m$. No uniform bound on the local common fluid is needed.

Set $\widetilde w=w(x_*+\Theta(Y))$, $B_c=B(x_*+\Theta(Y))$, $v=\psi B_c\widetilde w$, $v_1=\eta B_c\widetilde w$, where $\eta=1$ through $4D_0$ and is zero past $6D_0$ with gradient $O(D_0^{-1})$. Each occupied interval meeting the support of the test lies wholly in $\{\eta=1\}$ because its length is at most four. The chart metric satisfies
\[
      g_{zz}=1,\qquad g_{iz}=0,\qquad
      g_{ij}=(1+z/S)^2\left(\delta_{ij}+\frac{y_i y_j}{S^2-|y|^2}\right).
\]
In particular its volume factor differs from one by $O(D_0/S)$. The use of $B_c$ keeps the exact spatial weight throughout. The weighted gradient bound $\|B\nabla w\|_2\le CM$ follows by testing the zero-trace room equation with $B^2\bar w$ and using $|\nabla\log B|\le C/L$.

For either $V=v,v_1$, test D(13) with the corresponding physical cutoff times $B$. The angular terms control the two chart derivatives in $y$. The radial term is initially the deficit for $(S+z)V$. On each ray
\[
 \int|\partial_z((S+z)V)|^2\,dz
                  =\int(S+z)^2|V_z|^2\,dz
\]
by integration by parts at the zero endpoints. When replacing the volume factor by one, bound the absolute radial energy and mass separately by $CM^2$ before multiplying by $O(D_0/S)$. The weight derivative and cutoff costs are $O((L^{-2}+D_0^{-2})M^2)$. Thus (330) holds with $o(M^2/R)$ metric errors. The mass comparison uses the superpolynomially small weighted tails and $M\ge1$.

At a single interval $[t_a,t_b]$ of length $h\ge\pi/2$, write $v_{\rm first}=A\sin(\pi(z-t_a)/h)$. Then
\[
       \int e^{-i\zeta z}v_{\rm first}\,dz
                =A e^{-i\zeta t_a}\,
                           h\int_0^1 e^{-i\zeta h q}\sin(\pi q)\,dq .
\]
The last factor is uniformly Lipschitz in $(h,\zeta)$ on the ranges in question. At $h=\pi,\zeta=\sigma$ it equals $-i\sigma\pi/2$. Removing the same factor $e^{-i\zeta t_a}$ on both sides of any comparison is essential. Replacing that factor itself by $e^{-i\sigma t_a}$ could cost $|t_a|/R$, with no useful bound on $|t_a|$. The value of the integral in modulus at the central parameters gives $\sqrt{\pi/2}\,\|v_{\rm first}\|_2$. D(16) and $W-\pi=O(R^{-1})$ yield the stated error $C(E(y)+R^{-1}\|v(y,\cdot)\|_2)$, including the first-projection error. For $h<\pi/2$, use the full $H^1$ bound by $CE(y)$.

The transverse derivative of $A_\zeta$ is obtained by differentiating inside the full integral of the zero extension, without differentiating a variable phase at $t_a$. The weak derivatives vanish off the intervals. Therefore
\[
    \|A_\zeta\|_2\ge cM,\qquad
    \|\nabla A_\zeta\|_2\le2\|\nabla_y v\|_2\le C M/\sqrt R.
\]
The norm of its transform outside $|\xi|\le K/\sqrt R$ is at most $CM/K$. These estimates are uniform over both unit signs and the full stated frequency intervals.

### 2. Physical pressure transfer

Let $G$ be a transverse $L^2$ unit test supported in frequency on that disk. With
\[
             D_1=R^{-1}(1+|\cdot|^2/R)^{-3}*|G|
\]
the two stated pointwise bounds with $C_K$ follow by inserting a smooth reproducing multiplier on the disk. The logarithmic derivative estimate follows from the kernel before applying the convolution. Thus $D_1$ is positive and has bounded $L^2$ norm, with no requirement for a uniform positive lower bound as geometry varies.

In passing to the chart, $B_c$ is exact, while $G(y)e^{-i\zeta z}$ evaluated at the output of $\Theta$ differs from its value at the input by at most $C_K (D_0^2/S)D_1(y)$. Indeed $|\zeta|\le2$, the displacement is $O(D_0^2/S)$, and $D_1$ is comparable along those segments. D(2) controls the pressure integral of an enlarged cutoff times $B_c D_1$ by $CM$. To see the uniformity, divide this test and its gradient by $B_c$ and take the $L^2$ norm only on the occupied set. The bound follows from the four-unit length and $\|D_1\|_2+\|\nabla D_1\|_2\le C$, using the chart metric. Pair with $B_c\widetilde w$ and $B_c\nabla\widetilde w$ in $L^2$. The use of the absolute pressure inequality before any change of the measure avoids an assumption on graph slope.

For $J_1,l,a_1,\tau$ of (331)'s proof, the three useful estimates are
\[
 \begin{split}
 |J_1|+|l|+\|(J_1)_z\|_{2,z}&\le C,\qquad
           a_1|l|\le C(E_1+\tau M D_1),\\
 D_1\left(|\nabla_y J_1|+|\nabla_y l|\right)
       &\le C\left(\frac{\|\nabla_y v_1\|_{2,z}}{\tau M}
                                                 +|\nabla D_1|\right).
 \end{split}
\]
They follow by D(16) on $v_1$ and differentiation of the Hilbert norm and vertical integral. The bound in the second line is a common majorant for all $z$ on each ray. The denominator is bounded below on the compact chart at every fixed geometry and fixed nonzero test, ensuring the quotient factors are admissible for the weak pairing.

The residual upper pairing against $\psi B_c G e^{-i\zeta z}l$ is bounded by $C_K(\tau+R^{-1/2}/\tau)M$ plus $C_K(L^{-1}+D_0^{-1})M$. For a check even with the full-gradient version of D(2), on the relevant intervals
\[
     \|B_c\partial_z\widetilde w\|_{2,z}\le C(a_1+E_1),
       \qquad
     \|B_c\nabla_y\widetilde w\|_{2,y,z}\le C R^{-1/2}M.
\]
The first estimate uses $\eta=1$ throughout. After dividing the test by $B_c$, its value and its radial derivative (also accounting for $B_c$'s own derivative) are bounded by $C_K D_1|l|$, with cutoff derivatives harmless. Thus the radial pairing costs at most $C_K\int D_1|l|(a_1+E_1)\,dy$, and a cross product with the transverse room gradient costs $O_K(R^{-1/2}M)$. The transverse test derivative divided by $B_c$ has occupied $L^2$ norm at most $C_K(R^{-1/2}/\tau+D_0^{-1}+L^{-1})$ by the quotient estimate. Even paired against the full weighted room gradient this is acceptable. Unlike the larger transverse scale in the previous tail estimate, the full-gradient bound does not spoil the power needed here.

For the weak signed equation, put $q=e^{-i\zeta z}J_1$ and $b=\psi B_c$. The difference between the two radial products before and after moving the cutoff is exactly
\[
  \widetilde w_z(b q)_z-(b\widetilde w)_z q_z
                       = b_z(\widetilde w_z q-\widetilde w q_z).
\]
Multiplication by $G$ and integration cost $C(L^{-1}+D_0^{-1})M$ since $\|q\|_{2,I_y}+\|q_z\|_{2,I_y}\le C$ on the occupied interval. The chart volume factor can be replaced at absolute cost $C(D_0/S)M$. The transverse products cost $o(M)$ by (330) and the same quotient bounds. The lower trace is exactly zero.

For the resulting radial form on $v$, integration by parts on its first sine gives
\[
 -(\pi/h)A e^{-i\zeta t_b}(1-l)
       +(\pi^2/h^2-1)\int v_{\rm first}e^{-i\zeta z}J_1\,dz .
\]
The last term and the error from projecting $v$ cost $C(E+R^{-1}\|v\|_{2,z})$ before pairing with $G$. Also $|A|\le C\|v\|_{2,z}\le C a_1$ on the longer intervals, giving the required $l$ error. At $h=\pi,\zeta=\sigma$ the leading term without $l$ is $A e^{-i\sigma t_a}$, consistent with
\[
                  (2i\sigma/\pi)(-i\sigma\pi/2)=1 .
\]
Comparison away from the central parameters uses the same lower-end phase as in §1. On short intervals one uses the deficit bound without a first-derivative trace estimate. Consequently the signed error in (331) is $O_K(R^{-1/4}M)+o(M)$, uniformly for the tests and for real $\zeta$ in both intervals. The bilinear duality reflects $\xi$ to $-\xi$ but preserves the disk. This proves the pressure lower bound (329) without complex conjugation of the scattered field.

### 3. Commutator and cap constants

For fixed $K$ take $Q_\sigma$ as in the draft. The full Fourier convention contributes only an absolute constant. The longitudinal interval length $2/R$ in (329) gives the factor $R^{-1/2}$ in
$\|Q_\sigma(D)(B\beta)\|_2\ge c R^{-1/2}M$.

Write $k$ for the kernel of $Q_\sigma(D)$. The two transverse scales are $\sqrt R$ and the longitudinal scale is $R$. With the harmless transform constant absorbed one can write
\[
           k(y,z)=R^{-2} e^{i\sigma z}
                              k_0(y/\sqrt R,z/R).
\]
Here $k_0$ and its first derivatives decay like $C_K\exp(-c_K|(u,v)|^{1/2})$ by the compact Gevrey-2 symbol. In $\partial_z k$ the carrier produces $i\sigma k$, so no full factor $R^{-1}$ should be assigned to that derivative. One has, with $t=(y,z)$,
\[
   \int (1+|t|/R)(|k|+|\nabla k|)\exp(C(|t|/L)^{.15})\,dt\le C_K .
\]
This uses $R/L\le1$ and $.15<1/2$ after scaling. All constants may depend on the fixed exponent coefficient in the weight.

The inequality
\[
  |\log B(x)-\log B(x')|\le(|x-x'|/L)^{.15}
\]
follows from the Lipschitz bound for the Japanese bracket and the concavity inequality for the $.15$ power. Also the absolute logarithmic derivative is at most $C/L$. For a smooth unit test $g$ consider the transposed commutator
\[
      h(x')=\int g(x)\,k(x-x')\,[B(x')-B(x)]\,dx .
\]
The following pointwise majorants of its normalized kernels are valid, with $t=x-x'$:
\[
 \begin{split}
  &C|k(t)|\frac{|t|}{L}\exp(C(|t|/L)^{.15}),\\
  &C|\nabla k(t)|\frac{|t|}{L}\exp(C(|t|/L)^{.15})
                                           +C|k(t)|/L .
 \end{split}
\]
The first is for $h/B(x')$ and the second for $(\nabla_{x'}h)/B(x')$. The second includes differentiating the weight difference. Young's inequality gives
\[
                  \|h/B\|_2+\|(\nabla h)/B\|_2\le C_K R/L .
\]
This bound is the one needed for applying D(2) on $|h|$, including its weak derivative. It does not assume the pressure has an $L^2$ density in three dimensions. At fixed geometry one can multiply by a cutoff which is one on a neighborhood of the whole room closure, so no derivative of the cutoff enters the room integral. Thus
\[
        \|Q_\sigma(D)(B\beta)-B Q_\sigma(D)\beta\|_2
                    \le C_K (R/L) M .
\]
The kernel bound and density allow arbitrary $L^2$ tests.

Since $Q_\sigma\Pi_\sigma=Q_\sigma$, the distributional identity $Q_\sigma(D)\beta=Q_\sigma(D)(\Delta+1)\Pi_\sigma(D)Z$ is exact. For $\eta=\sqrt R\,\xi$ and $v=R(\zeta-\sigma)$,
\[
        1-|\xi|^2-\zeta^2=R^{-1}\big(-|\eta|^2-2\sigma v-v^2/R\big).
\]
Multiplication by $Q_\sigma$ yields an $R^{-1}$ times a uniformly compact Gevrey-2 symbol in these variables. The same kernel estimate, now only with the weighted zeroth moment, gives
\[
       c R^{-1/2}M
            \le C_K(R/L)M+C_K R^{-1}\|B\Pi_\sigma(D)Z\|_2 .
\]
In particular the relative size of the commutator against the left side is $O_K(R^{3/2}/L)=O_K(R^{-1})$. The power $\sqrt R$ of (325) follows. If the lower constant is desired independent of every larger fixed $K$, one can freeze the intermediate test $Q_\sigma$ with a single sufficiently large $K_0$ once (329) is known at $K_0$. Its support is contained in the plateau of every $\Pi_\sigma$ at $K\ge K_0$. This avoids any dependence on a growing support in the last symbol estimate.

The incoming plane and the actual outgoing prescription enter through the physical identities and radius bound of D. The local cap extraction uses neither a sign assumption on $n\cdot e$ beyond the support setup nor a pointwise estimate of $Z$ near the chart. No assertion here bounds the two projected norms from above.
