# NFV42-2. A cubic through-cycle obstruction independent of the height equation

Use NBC41-06 §1. All through coordinates $x_i(s)$ are actual analytic functions in a common parameter on an ordinary short disk, with $a_i=x_i'\ne0$ and separated edge endpoints. After the constant balance, the source wave maps on every loop are the identity on arbitrary common input. The exact regular parts of the original physical equations are retained in NBC41-06 when establishing this hypothesis. In this calculation we take differences of inputs so that the regular parts drop out.

Write
\[
 H(u)=(u^{-1}-k^2u)/4,\quad V(u)=-H'(u),\quad
 G(u)=V(u)+H(u)^2/2,\quad \kappa=k^2 .
\]
Use a prime on a time function for $d/ds$. For each edge $i\to j$ put $a=a_i,b=a_j,u=x_i-x_j$ and $L=(a+b)H(u)$. Choose vertex potentials $p_i$ satisfying $p_i-p_j=L$ by the diagonal coefficient in NBC41-06. Define
\[
 M(u)=\frac{-\kappa^2u/2+2\kappa/u-1/(6u^3)}{16},
 \qquad N(u)=\frac{9/u^3-6\kappa/u+\kappa^2u}{16}.
\]
Then in addition to $\sum_C L=0$, every directed cycle satisfies
\[
 \boxed{\displaystyle
 \sum_{i\to j\ \mathrm{on}\ C}
  \left[G(u)(a b'-b a')+\tfrac12(p_i p_j'-p_j p_i')
                  +(a+b)^3 M(u)+ab(a+b)N(u)\right]=0 .}             \tag{1}
\]
Changing all $p_i$ by a common function adds a telescoping contribution. This test is local and uses no continuation of a moving singularity to a pole beyond the actual analytic charts. It applies at any girth. The next-to-diagonal order alone is redundant, but (1) is not a consequence of the first order or all its ordinary time derivatives, as shown below.

## 1. Formal symbols and the actual kernel

Only a finite calculation in jets on the diagonal of Volterra kernels is required. If $P$ is the operator of multiplication by $p_0(s)$ plus integration of $K(s,r)$ from the common base to $s$, its normal symbol is
\[
                     p_0+\sum_{n\ge1}p_n D^{-n},
 \qquad p_n(s)=(-1)^{n-1}\partial_r^{\,n-1}K(s,s),\quad D=\partial_s ,
\]
where the derivative is in the second argument before diagonal evaluation. Composition obeys $D^j a=\sum_{l\ge0}\binom{j}{l}a^{(l)}D^{j-l}$ with integer $j$. Indeed $D^{-n}$ is integration with kernel $(s-r)^{n-1}/(n-1)!$, and Taylor expansion on the diagonal followed by the elementary integral of two such powers gives this rule. Termwise operations to any fixed order use finitely many coefficients. Inversion for normalized symbols is geometric series. The signs in the displayed normal symbol come from expanding in $s-r$. Holomorphic changes of parameter are permitted; in particular $\partial_X^{-1}$ pulls back to $D^{-1}a_i$ for $X=x_i(s)$ by substitution in the integral. No convergence of an infinite symbol or neglect of a lower endpoint is needed.

On one slot in its own coordinate $X$ the response to an arbitrary incident trace at a fixed test $t=T_i$ solves $U_{Xt}=V(X-t)U$ with identity leading symbol, as follows from the exact Riemann leg of NSC22-01. There is a convenient right gauge
\[
 \mathcal G(X,t)=\sum_{n\ge0}g_n(X-t)\partial_X^{-n},
 \qquad g_0=1,\qquad g_{n+1}'=-g_n''-Vg_n.                           \tag{2}
\]
Here primes in (2) are derivatives in the single argument. In fact (2) is the differential equation on the response symbol obtained by applying $\partial_X\partial_t$ before the edge substitution. For the actual Volterra response this equation follows also by differentiating its smooth kernel, including the diagonal evaluation term in the first derivative. Prescribing the symbol at $T_i$ fixes the recursion at every order by integration. Hence the actual symbol equals $\mathcal G(X,t)\mathcal G(X,T_i)^{-1}$, with the inverse on the right using the same $X$ operator. To order three the coefficient functions below are single-valued rational functions on the punctured difference plane. Thus the same choice may be used at every incidence, even when the fixed tests are reached along different compact paths. Alternatively uniqueness of each coefficient follows by continuation of these explicit rational primitives.

Put
\[
 J(u)=(\kappa^2 u-2\kappa/u-1/(3u^3))/16,\qquad J'=V^2.
\]
A direct substitution in (2) gives
\[
      g_1=H,\qquad g_2=G,\qquad g_3=H^3/6+HV-V'-J.
\]
Write $G_{ij}$ for the first three orders and leading identity of $\mathcal G$ pulled back to the common coordinate $s$, with $X=x_i(s)$ and **then** $t=x_j(s)$ in the coefficients. The fixed right factor at $T_i$ has been absorbed at the vertex. The actual closed-operator identity means there are normalized vertex symbols $P_i$ with
\[
                           G_{ij}P_i=G_{ji}P_j                       \tag{3}
\]
to these orders. Indeed carry a common trace along a spanning tree using the true Volterra maps and then use the identity around each chord, with the fixed right factors included in $P_i$. This right-factor change is independent of which edge at a vertex is used.

## 2. Calculation through order three

The three nonconstant coefficients of $G_{ij}$ are
\[
             aH,\qquad -a'H+a^2G,\qquad a''H-3aa'G+a^3g_3 .
\]
For a normalized symbol with coefficients $A,B,C$ the logarithm has coefficients
\[
              A,\quad B-A^2/2,\quad C-AB+AA'/2+A^3/3 .
\]
These are just the first three powers of the logarithm series using the normal-order rule. It follows that the logarithm of $G_{ij}$ has coefficients
\[
 \begin{split}
 A_{ij}&=aH,\qquad B_{ij}=-a'H+a^2 V,\\
 C_{ij}&=a''H-3aa'V-a^3(V'+J)-\tfrac12a^2(a-b)HV .
 \end{split}                                                       \tag{4}
\]
The $V'$ here is in $u$. The corresponding expressions at $ji$ interchange $a,b$ and negate $u$. The logarithm of $G_{ji}^{-1}G_{ij}$ has first coefficient $L$, second $-L'$, and third
\[
                    C_{ij}-C_{ji}+\tfrac12(a b'-b a')H^2 .
\]
For the commutator correction, the coefficient at order $-3$ in $[A D^{-1},B D^{-1}]$ is $BA'-AB'$. Only one commutator contributes up to this order. Subtracting $L''$ from the third coefficient and collecting terms gives
\[
   G(a b'-b a')-ab(a+b)V'-(a^3+b^3)J-\tfrac12(a+b)(a-b)^2 HV
   =G(a b'-b a')+(a+b)^3 M+ab(a+b)N .
\]
Indeed $M=-J-HV/2$ and $N=-V'+3J+2HV$.

By (3) this same logarithm is that of $P_jP_i^{-1}$. Its leading vertex coefficients are $-p_i$ up to the common choice. Its third coefficient is a vertex difference plus $\tfrac12(p_j p_i'-p_i p_j')$. Sum around the cycle. The $L''$ terms and all vertex differences cancel, proving (1).

## 3. Independent obstruction

Here is a coordinate-only countertest to deducing full transfer from the first cycle equation. Normalize $k=1$ and take a four-cycle in the order $1,2,3,4$. Prescribe analytic $x_1,x_2,x_3$ with the following values, velocities and accelerations at zero, for example quadratics:
\[
 (x_1,x_2,x_3)=(0,2,4),\quad
 (a_1,a_2,a_3)=(1,3,2),\quad (a_1',a_2',a_3')=(0,1,-2).
\]
Start $x_4=6$ and solve $\sum L=0$ identically for $x_4'$ as an analytic first-order ODE. The coefficient $H(-2)+H(6)$ is nonzero. Directly one gets at zero
\[
 a_4=32/13,\qquad a_4'=-951/2197,\qquad
 p=(0,-3/2,-27/8,-131/26),\qquad
 p'=(0,-23/8,-15/16,-2945/1352).
\]
All four coordinates move and none of the adjacent slopes is $\pm1$ there. The four contributions to (1) are respectively
\[
                   143/384,\quad -5593/768,\quad
                  109393/421824,\quad -2057607/562432,
\]
whose sum is $-167257/16224\ne0$. Thus an analytic motion satisfying the first cycle equation on a whole disk need not satisfy the third order. For general $k$ one can divide all coordinates by $k$ with the time parameter fixed. This is a test of the differential implication only, not a physical counterexample.

The equations are still conditional on an actual through diagram with one input at each vertex. A proof that (1) contradicts the first cycle equations on every excessively dense graph is not supplied by this symbol calculation.
