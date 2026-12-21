# Positive limiting angular weight without moving the starts after choosing the nodes

We replace the shifted-tail correction by a simultaneous one. This matters because the freedom to discard infinitely many initial finite segments, one on each direction, can remove the entire nonzero limit of the critical weights. The proof retains the weight of the material at exponent $\lambda>1$ in (H30). It uses the differentiated tests of (D20), not the undifferentiated face data of a planar-wall calibration.

## 1. The exact schedule and its weight

Fix $0<\mu<\lambda-1$. Keep the constants and frame of (P20), in particular $L=20$, and put
$$
  c_m=\cos\lambda_m,\quad \gamma_m=\sin\lambda_m,\quad
  a_m=c_m/\gamma_m,\quad
  \alpha_m=\pi/\arccos(\gamma_m^2).
$$
Here $a_m$ is a scalar, not the physical normal coordinate. Choose a large integer $M_0$ and set
$$
   n\in\mathbb N,\quad n\ge e^{M_0^2},\qquad
   m\in I_n=\{0,\ldots,\lfloor(\log n)^{4/5}\rfloor\}.
$$
At $i=(n,m)$ choose the nearest positive index $j_i$ in progression $m$ to
$$
                   \tfrac12(\sqrt n/(\kappa\gamma_m)-D)^3
$$
using the smaller in a tie, with $\kappa=\delta r$ and $D$ the scalar positive shift of the schedule. For $v=0,1$ use
$$
       \rho_{iv}=\kappa[D+(2j_i+v)^{1/3}],\qquad
       w_{iv}=\gamma_m^2\rho_{iv}^2 .
$$
Fix $0<\kappa\le1$ sufficiently small with $\kappa D\le1$, then fix $M_0$ sufficiently large. The bounds of (Z1) and the analytic estimates used for the interpolation and return can be taken uniformly as $M_0$ increases. In (Z2) the positive lower bound may depend on both fixed parameters, and both asymptotics are taken **after fixing** them. In any assertion of uniform costs over Taylor budgets, all budgets use that one schedule with the same fixed choices. Directly,
$$
        |w_{iv}-n|\le C\kappa^3 2^m\gamma_m^3/\sqrt n
                         \le C\kappa^3 n^{-1/4},\qquad
        \rho_{i1}-\rho_{i0}\asymp\kappa^3/\rho_{i0}^2.             \tag{Z1}
$$
Indeed rounding changes the index by at most $2^m$, and $2^m\le n^{1/4}$ for all large $n$ here. The mean-value theorem gives the estimates. In particular the indices do not repeat because the progressions are disjoint and the $w$ intervals in the same direction are disjoint. They can all start past any prescribed finite prefix. All nodes are in the central cone region for the calculation (D27) by enlarging $M_0$.

Writing $n_m=\lceil\exp(\max(M_0^2,m^{5/4}))\rceil$ and summing over $n\ge n_m$ on a fixed direction, we have
$$
 \begin{split}
  W_m&=\sum_{n\ge n_m} j_{(n,m)}^{-\alpha_m/3},\\
  0&<\inf_m W_m\le\sup_m W_m<\infty,\qquad
           \lim_{m\to\infty} W_m=2^{-1/3}\pi\kappa^2,\\
  \#\{n\ge n_m:j_{(n,m)}\le H\}
       &\sim 2^{2/3}(\kappa\gamma_m)^2 H^{2/3}
                                   \qquad(H\to\infty,\ m\ \mathrm{fixed}).
 \end{split}                                                        \tag{Z2}
$$
In fact $j_{(n,m)}\sim n^{3/2}/(2(\kappa\gamma_m)^3)$ uniformly as $n\to\infty$. For every $m$, $\alpha_m>2$. As $m\to\infty$, $p_m=\alpha_m/2-1\sim 2\gamma_m^2/\pi$ and $p_m\log n_m\to0$. The integral test gives $\sum_{n\ge n_m} n^{-1-p_m}\sim1/p_m$, yielding (Z2). In particular the sum of squared physical sampling distances diverges in each direction, but this is below the necessary Blaschke exponent.

## 2. A weighted interpolator of the differentiated trace

Take $B>\sqrt2 L+10$ fixed. For an analytic function $G(t,s)$ define
$$
           W_G=-\partial_x[x\,\mathrm{avg}_{S^2}
                               G(t+i x\omega_1,s+i x\omega_2)] .
$$
Here we will use the ordinary contour on the entire shifted wedge. The expansion at $x=0$ from (P21), with the opposite sign, proves evenness and harmonicity where this integral is analytic by continuation. Put
$$
       \mathcal B G=(\partial_x D W_G)(t,0,s).
$$
Then
$$
       \mathcal B=t^5(\partial_t^2+\partial_s^2)^3
                      +\sum_{j=1}^5 t^{j-1} B_j(\partial_t,\partial_s),
                                                                    \tag{Z3}
$$
with homogeneous constant coefficient $B_j$ of degree $j$ or zero. In $\partial_xD$ the coefficients of derivatives of order $j$ are homogeneous of degree $j-1$ in $(t,x)$. At $x=0$ the order-six term is just $t^5\partial_x^6$, which gives the stated sign after the harmonic recursion. Odd normal derivatives vanish.

Use
$$
   T=t+B,\quad Z=T^2,\quad w=s^2,\quad
   E(t,s)=\exp[-A Z-b w-H(Z)],\qquad H(Z)=Z/\operatorname{Log}^{\mu}(C_0+Z)
$$
as in (P24) with large $C_0$. Fix $b>0$, and $A$ sufficiently large depending on $b$ and the integer $p=16$ used below. We use the interpolation variables
$$
  z_{nm}=(a_m\sqrt n+B)^2,\qquad
  P_{nm}(Z)=\prod_{l\in I_n,\ l\ne m}
        \frac{Z-z_{nl}}{Z+z_{nl}}
        \frac{z_{nm}+z_{nl}}{z_{nm}-z_{nl}} .
$$
They have $P_{nm}(z_{nl})=\delta_{ml}$ and, for $\Re Z\ge-1$,
$$
                    \sum_{m\in I_n}|P_{nm}(Z)|
                           \le C_\epsilon n^\epsilon              \tag{Z4}
$$
for any fixed $\epsilon>0$. Indeed $a_m\asymp m+1$ with derivative comparable to one as a real function of $m\ge0$. The real node ratios satisfy
$|z_{nm}-z_{nl}|/(z_{nm}+z_{nl})\ge c|m-l|/(m+l+2)$.
With $K=\lfloor(\log n)^{4/5}\rfloor$, the constant product is bounded by $(C K)^K/(m!(K-m)!)\le e^{C'K}$. The other factors cost at most $1+2/(z_{nl}-1)$ each, with bounded product by $z_{nl}\gtrsim n(l+1)^2$. This proves (Z4).

Choose $p=16$. Define the entire functions
$$
  \chi(z)=\left(\frac{\sin\pi z}{\pi z}\right)^p,\qquad
  b_0(z)=\chi(z)T_7(1/\chi)(z),\qquad b_1(z)=z\, b_0(z)
$$
where the Taylor polynomial is at zero. Through order seven their jets at zero are those of $1,z$ respectively, and at every other integer they vanish to at least order $p$. For data $(\mu_i,\nu_i)$ use the real Banach norm $N_*=\sup_{i=(n,m)} n(|\mu_i|+|\nu_i|)$. Set
$$
  H_*(Z,w)=\sum_{n\ge e^{M_0^2}}\sum_{m\in I_n}
       P_{nm}(Z)[\mu_{nm} b_0(w-n)+\nu_{nm} b_1(w-n)],
         \qquad G(t,s)=E(t,s) H_*((t+B)^2,s^2).
$$
For $\epsilon=1/8$ and $\Re Z\ge-1$,
$$
 |H_*(Z,w)|\le C N_* e^{p\pi|\Im w|}
       \sum_n\frac{n^{-1+\epsilon}}{(1+|w-n|)^8}
            \le C' N_* e^{p\pi|\Im w|}.                         \tag{Z5}
$$
These follow from (Z4) and the degree at most eight in the entire factors. The series converges locally normally. On $|w-n|\le 2$ the sum is bounded by $C n^{-1+\epsilon}$ by splitting at $n/2$.

In the real shifted wedge use $t+i x\omega_1$, $s+i x\omega_2$. Then $\Re Z=T^2-x^2\omega_1^2\ge x^2\omega_2^2$ and
$$
      -A\Re Z-b\Re w+p\pi|\Im w|
       \ \le -(A-b-2p^2\pi^2/b)\Re Z-b s^2/2 .
$$
Take $A>b+2p^2\pi^2/b+1$. The additional $-\Re H(Z)$ supplies a negative multiple of $\Phi_{1+\mu}(T)$ by the argument bound of (P25), since $|Z|\asymp T^2$ at these points and $\Re Z\ge0$. The same estimates with bounded additive losses hold on complex disks of radius $c/(1+|\xi|)$ in the three coordinates for sufficiently small $c$, because $Z,w$ change by bounded small amounts. Fixed-order derivatives cost only fixed powers. The analytic even harmonic function $W_G$ and each of its fixed derivatives on the wedge thus have bound
$$
               C N_*\exp[-c\Phi_{1+\mu}(|\xi|)].                 \tag{Z6}
$$
This gives the weighted face bound required for (D23). The construction is linear over the reals.

## 3. The six derivatives and the true pair difference quotients

Use $E_0=\mathcal B E$, $R_i=\sqrt n/\gamma_m$. On the complex disk $|w-n|\le1$ of each node write
$$
       s=\sqrt w,\quad t=a_m\sqrt w,\quad
           Z=(t+B)^2,\quad \rho=\sqrt w/\gamma_m
$$
with the positive-real square root on the center. Uniformly there for large $M_0$,
$$
  E_0/E=t^5\big[4A^2(t+B)^2+4b^2 s^2\big]^3(1+o(1)),
                 \qquad |E_0/E|\asymp R_i^{11}.                 \tag{Z7}
$$
Indeed the logarithmic derivative of $E$ in $t$ is $-2(t+B)(A+H'(Z))$ with $H'(Z)=O(\log^{-\mu}|Z|)$, and the $s$ derivative is $-2bs$ in logarithmic form. All derivatives of $\log E$ of orders two through six are bounded there by direct differentiation or Cauchy for $H$ on disks of radius comparable to $|Z|$. In (Z3) only the terms with six first logarithmic derivatives can have size $R_i^{11}$ after division by $E$. The two squared quantities in (Z7) have arguments $O(1/n)$ so do not cancel. The same proof is uniform in the larger disk $|w-n|\le c_1 n$ for fixed small $c_1$, with arguments $O(c_1)$ instead, and at every point $(t/v,s/v)$, $0<v\le1$, with scale $R_i/v$.

By the product rule write
$$
 \frac{\mathcal B G}{E_0}=
     H_*+\sum_{1\le a+b'\le6} C_{ab'}(t,s)\,
                              \partial_Z^a\partial_w^{b'} H_* . \tag{Z8}
$$
The coefficients are bounded uniformly on the larger disks just specified, so their derivatives with respect to the ray variable $w$ at $w=n$ cost $O(1/n)$. Indeed each of the $j$ derivatives in a term of (Z3) costs at most $C R_i$ after factoring $E$, counting a derivative landing on $Z$ or $w$ at its chain rule cost. The prefactor $t^{j-1}$ gives at most $C R_i^{11}$, and (Z7) applies. The same uniform coefficient bound holds on the dilated disks with $R_i/v$.

At $w=n$ the value and first derivative with respect to **the ray parameter** of (Z8) are
$$
             \mu_i+C_{01}(a_m\sqrt n,\sqrt n)\nu_i,\qquad \nu_i
                                                                        \tag{Z9}
$$
up to errors $\le C n^{-2+\epsilon} N_*$ in each component. Here is the detailed derivative check. On the disk $|w-n|\le1$, Cauchy in $Z$ on a disk of radius $cR_i^2$ gives bounds $C_a R_i^{-2a}n^{-1+\epsilon}N_*$ for the needed derivatives of $H_*$ including any fixed number of $w$ derivatives, by (Z5). Terms with $a\ge1$ therefore have the required error size, also after one total differentiation because $|dZ/dw|\le C R_i^2/n$. For terms with $a=0$ the same derivative of $Z$ gives an $O(n^{-2+\epsilon}N_*)$ error, and the coefficient derivative costs $O(1/n)$. The pure $w$ derivatives of orders through seven at fixed $Z=z_{nm}$ give exactly the jet of $\mu_i+\nu_i(w-n)$ by the chosen cardinal functions and (Z4). This proves (Z9). On $|w-n|\le1/2$ the second total derivative of (Z8) is bounded by $C n^{-1+\epsilon}N_*$ by Cauchy. Thus at $w_{i0}$ and in the forward difference divided by $w_{i1}-w_{i0}$ the error in (Z9) is at most
$$
       C N_* n^{-1+\epsilon}(n^{-1}+\kappa^3 n^{-1/4}).
$$
The block triangular maps in (Z9) and their inverses have uniformly bounded norm. This step retains the cost of the six derivatives even though the pair spacings tend to zero.

Use now the actual measurement
$$
 \mathcal V_G(\rho,e_m)=
    \mathcal B G(t,s)+\int_0^1 L_\rho(v)v^{-3}
                               \mathcal B G(t/v,s/v)\,dv .
$$
We divide both terms by $E_0(t,s)$ before taking the ray differences. The preceding estimate was for the first term. For $|w-n|\le1/2$, (Z5)–(Z8) and Cauchy on fixed small $Z,w$ disks at the dilated arguments give
$$
     \left|\frac{\mathcal B G(t/v,s/v)}{E_0(t,s)}\right|
       \le C N_* v^{-11}
               \exp[-cR_i^2(v^{-2}-1)+p\pi|\Im w|/v^2].
$$
To verify the sign of the radial decay, the real parts of $(t/v+B)^2-(t+B)^2$ and of $w/v^2-w$ are at least $c|t|^2(v^{-2}-1)$ and $c n(v^{-2}-1)$ respectively. The difference in $H$ is bounded in modulus by $C(\log R_i)^{-\mu}R_i^2(v^{-2}-1)$ by the derivative estimate along the segment in $Z$. This verifies the asserted bound. The term in $|\Im w|$ is absorbed by halving the decay constant and inserting a fixed factor. As $|L_\rho(v)|\le C\kappa^2 R_i^{-2}v^{3/2}$, the normalized integral is holomorphic on this disk and has bound $C\kappa^2 R_i^{-4}N_*$ there. Indeed integrating any fixed power of $v^{-1}$ against $\exp[-c R_i^2(v^{-2}-1)]$ costs at most $C R_i^{-2}$ by the substitution $1/v^2-1$. Cauchy gives the same bound for the first derivative on the smaller disk of radius $1/4$.

It follows that the operator sending the data to the negative-endpoint value and the pair difference quotient of $\mathcal V_G/E_0$ is boundedly invertible on the sequence space with norm $N_*$. Its distance to (Z9) is at most
$$
          C\sup_{n\ge e^{M_0^2}}
           ( n^{-1+\epsilon}+\kappa^3 n^{-1/4+\epsilon}
                                         +\kappa^2 n^{-1}).
$$
Choose $M_0$ large, with $0<\kappa\le1$. Compose with the uniformly bounded triangular inverse and use the norm-convergent Neumann series. The inverse norm is bounded independently of all larger starts and smaller $\kappa$. This is an operator on the full infinite list. Real data give real functions.

## 4. The prescribed poles and the true material

In (P21) replace $A H(Z)$ everywhere in the regularization, including the normalizing constant, by
$$
                         A_* Z+ H(Z),
$$
where $A_*$ is fixed and larger than $10(A+b+1)$. Call the resulting pole test $\widetilde W_X$. The argument of (P20)–(P25) is unchanged: on the deformed contour $\Re Z_X\ge-C|\xi|$ and the extra possible growth is absorbed by $\Phi_{1+\mu}$. The real part of the derivative of the new exponent on the horizontal tail has the additional positive constant $A_*$. Thus the decay, weighted face bound and singular normalization hold. In the complex disks $|w-n|\le1/2$ used above we have
$$
                  Z_X(t/v,s/v)=\rho^2/v^2+O(R_i/v+1)
$$
uniformly, and $\Re(\rho^2)\ge (1-1/n)R_i^2$. The trace in (P24) and harmonic recursion give
$$
 \left|
  (\partial_xD\widetilde W_X)((\rho/v)e_m)
 \right|\le C\exp[-A_* R_i^2/(2v^2)].
$$
For the fixed derivatives use Cauchy on unit tangential disks at the indicated arguments and absorb the polynomial factors. Hence dividing the Volterra-corrected reading by $E_0(t,s)$ gives a function bounded by $C e^{-c R_i^2}$ on the disk by (Z7) and the choice of $A_*$. The same holds for its first derivative on a smaller disk. The negative of its values and normalized forward differences therefore have bounded $N_*$ norm uniformly in the target and all the fixed small parameters. Invert the preceding operator on these data. Then
$$
               W=\widetilde W_X+W_G
$$
has (P20), the uniform weighted face bound for (D23), and exactly zero corrected readings on every scheduled point in (Z1), since the two tests have the same normalization at each point. The omitted $\rho^3$ factor multiplies a vanishing sum. No direction-dependent deletions have occurred.

Therefore (D20)–(D27) apply directly to this list, with the same uniformity in $\kappa$. In the physical parameter choices of cost9-close §7, fix the modified constants in (D26) in advance, then $c$, the finite family, $M$, $r$ and $\delta$, as for the general tails. Take $M_0$ large enough throughout and the list beyond the finite prefix, using the fixed $\kappa=\delta r$. Every selected point lies over the changed wall in the central half-box by the cone margin. The resulting single physical body has the near-critical wall estimate, the entire analytic exposed open side, all real mirror rows, the finite complex prefix on both endpoints, the isolated doublet and the two independent strict checks, and also **both real endpoint zeros** of every pair in (Z1), with the limit in (Z2). This is not a proof of the desired divergent weights. The nonzero arc precludes such divergence in every fixed direction.
