# The full real pressure test for a wall with algebraic branching

HM author theorem. Use the globally analytic body (A1) in mirror-algebraic-body.md, with the full physical continuation (G5)–(G12) justified there. For every fixed $K=kb>0$, $\epsilon>0$ small as in (G1) and all sufficiently small positive $T$, the comparison law (G13) on the designated exposed patch is impossible for any nontrivial Helmholtz field in the specified clearance neighborhood. In particular (G14) holds with the implications of §5 of mirror-global-analytic-law.md. This gives an obstruction to the full real first shape correction (10) on the **same** real analytic chambered body that fails the first pressure equation in (G22).

In this proof a large vanishing order of the analytic comparison at the terminal graph is allowed. One must handle its *normal derivative* as the possible dominant term. The algebraic branch shift is much larger than a flat perturbation, and simply discarding terms quadratic in it before controlling the comparison would not be justified.

## 1. Componentwise continuation of the actual pressure

Assume the real determinant (G13) vanishes for a nontrivial comparison $Y$. As in §3 of the global analytic law file, it gives an identity along the imaginary longitudinal path for the determinant of the actual characteristic derivative $\mathsf P$ and the continued comparison. Multiply the comparison by $\sqrt h$ and denote the resulting pair by $\mathcal A(s,q,\phi)$. This scalar factor never vanishes. The identity is
$$
                   [\,\mathcal A(m(q,\phi),q,\phi),\ \mathsf P(q,\phi)\,]=0
                      \qquad (0<q<T) .                              \tag{A4}
$$
The bracket is bilinear on the complexified real pairs. We work on the fixed open arc with $A\ne0$ in (A2). In the shifted coordinate $s-m_0$ the analytic comparison solves the same equation as the model solution $V$ in §5 of the transfer file. In particular (A3) applies. No pressure is prescribed for it at the model graph.

Use **any** constant complex basis for the pairs, transforming both entries at once. The determinant condition is unchanged. Each model component has some finite order on the full angular circle, by §5 of the transfer file:
$$
                  \mathsf P_{0,i}=x^{j_i} b_i(x,\phi),\qquad
            b_i^*(\phi)=b_i(0,\phi)\not\equiv0,\qquad i=1,2 .
$$
Each $b_i$ is analytic through $x=0$. Put $L=\partial_\phi^2+K^2+\kappa^2/4$ and $\rho=(2T x)^\eta$ as in (A2). We claim the normalized actual components have the expansion
$$
 \begin{aligned}
    x^{-j_i}\mathsf P_i
      &= b_i+M_* B_i+x^{\sigma+1} C_i(\rho,\phi)
                                  +O(x^{\sigma+1+3\eta}),\\
    C_i(\rho,\phi)
      &=\frac{L(A b_i^*)}{4}
                     \sum_{\ell=0}^2\frac{\rho^\ell}{\sigma+j_i+1+\ell\eta}.
 \end{aligned}                                                       \tag{A5}
$$
Here $B_i=x^{-j_i}\bar H_{s,i}(m_0(q,\phi),q,\phi)$ is meromorphic in $x$ with at most a simple pole. The angular functions in these estimates are bounded on a fixed smaller complex strip for each fixed body.

Indeed the analytic primitive $V=\int_{m_0}^s\bar H\,da$ satisfies the homogeneous equation with initial coefficients $0,\mathsf P_0$ in the shifted variable. By (A3) its coefficient of degree $r+1$ in component $i$ has order at least $j_i-r$. Thus the coefficients of degree $r$ in $\bar H_i$ have order at least $j_i-r$. Uniformly for $|a-m_0|\le C x^\sigma$,
$$
       \bar H_i(a,q,\phi)
            =x^{j_i} b_i+(a-m_0)x^{j_i}B_i+O(x^{j_i+2\sigma-2}).
$$
For the remainder truncate at any sufficiently large fixed order for $j_i$ and use bounded analytic coefficients for the remaining convergent tail. This gives the assertion about $B_i$ and the expansion of the model evaluation at $m$.

For the actual difference $E=H-\bar H$ use (G15), including the full moving endpoint under the angular operator. At $y=T-b$ the first inner integral there in component $i$ equals
$$
             y^{j_i+\sigma}
              \big(A b_i^*(1+(2T y)^\eta+(2T y)^{2\eta})+O(y)\big)
$$
by (A2) and the just proved coefficient bounds. The estimate persists through two angular differentiations on a smaller strip. The operator at fixed $s$ in the terminal square differs from $L$ in its coefficients by $O(x)$. The integrated source is $O(x^{j_i+\sigma+1})$ on the square and the remaining iterated terms have the additional $O(x^2)$ factor by §4 of the transfer file. Evaluating at $s=m$ after integration and integrating the three powers of $y$ explicitly yields exactly the terms $x^{j_i+\sigma+1}C_i$ of (A5). Since $2\sigma-2>\sigma+1+3\eta$, all model remainders are within the stated error. This proves (A5).


## 2. Two possible leading data of the analytic comparison

Let $\mathcal A_r(q,\phi)$ be the coefficient of $(s-m_0)^r$ in the analytic comparison pair. Define the two integers or infinities
$$
             d_r=\min_{i=1,2} \big(\operatorname{ord}_x\mathcal A_{r,i}-j_i\big),
                          \qquad r=0,1 ,
$$
using the order on a connected angular subarc. They cannot both be infinite by analytic Cauchy uniqueness on the noncharacteristic model graph. Since $\sigma$ is not integral, exactly one of $d_0<d_1+\sigma$ and $d_0>d_1+\sigma$ holds. In the first case put $d=d_0$, in the second $d=d_1$, and set
$$
   a_{r,i}=x^{-j_i-d}\mathcal A_{r,i},\qquad b=(b_1,b_2),\quad
               B=(B_1,B_2),\quad C=(C_1,C_2).
$$
The vectors $a_r$ are meromorphic in $x$, with integral powers only. Dividing the two components of both entries of (A4) by their respective $x^{j_i}$ and the first entry additionally by $x^d$ preserves the zero determinant. With $M=M_*$ in this section, the resulting identity is
$$
  0=\left[\sum_{r\ge0}M^r a_r,\
               b+M B+x^{\sigma+1}C+O(x^{\sigma+1+3\eta})\right].     \tag{A6}
$$
Write $D=D_1$ in (A2). The three sets of exponents
$$
        \mathbb Z,\qquad \sigma+\eta\mathbb Z,\qquad
                             2\sigma+\eta\mathbb Z                   \tag{A7}
$$
are disjoint since $\eta=1/4$ and the fractional part of $\sigma$ is $1/16$. Any finite sum of expansions in these three sets up to an error $O(x^\tau)$ must have every coefficient below $\tau$ zero separately if the whole expression vanishes. This is just uniqueness of a finite ordered asymptotic expansion at fixed angle. We will check that no later class enters before the necessary precision.

### Case I. The comparison value dominates

Here $d_0<d_1+\sigma$. We have $a_0$ analytic with $a_0(0,\cdot)\not\equiv0$, $a_1=O(x^{-6})$, $a_2=O(x^{-7})$. By (A3) the tail in the first entry of (A6) starting at $r=3$ is $O(x^{3\sigma-8})$, using a sufficiently high fixed Taylor truncation as before. This entry is bounded. Expand (A6) with threshold
$$
                            \tau_1=\sigma+1+3\eta .
$$
Up to $O(x^{\tau_1})$ the terms are
$$
 \begin{split}
 & [a_0,b]\\
 &+x^\sigma D\,F +x^{\sigma+1}[a_0,C]\\
 &+x^{2\sigma-1}D_2 F+x^{2\sigma}D^2 G
                                +x^{2\sigma+1}D[a_1,C],\\
 &\qquad F=[a_1,b]+[a_0,B],\qquad G=[a_2,b]+[a_1,B].
 \end{split}                                                        \tag{A8}
$$
Indeed the terms cubic in $M$ with $a_2,B$ are $O(x^{3\sigma-8})$. The omitted part of $M F$ in (A2) is of the same order since $F=O(x^{-6})$, and the higher terms of $M^2 G$ are of this order since $G=O(x^{-7})$. All are beyond the threshold. Crucially the last term displayed in (A8) need not be negligible, but it is in the third class of (A7), not the second.

The first line implies $[a_0(0,\phi),b^*(\phi)]=0$ with $b^*=(b_1^*,b_2^*)$. The second line must vanish to the indicated precision by (A7). Dividing it by $x^\sigma D$ gives
$$
                  F+x\,[a_0,C]/D=O(x^{1+3\eta}).                     \tag{A9}
$$
This is used on a smaller open subarc where $A\ne0$ and both leading vectors are nonzero. Such an arc exists by analyticity.

### Case II. The first normal coefficient dominates

Here $d_0>d_1+\sigma$. Now $a_0=O(x^7)$, $a_1$ is analytic with $a_1(0,\cdot)\not\equiv0$, $a_2=O(x^{-1})$. The tail starting at $r=3$ is $O(x^{3\sigma-2})$ by (A3). The first entry of (A6) is $O(x^\sigma)$, so the threshold we can now use is
$$
                           \tau_2=2\sigma+1+3\eta .
$$
The expansion becomes
$$
 \begin{split}
 &[a_0,b]\\
 &+x^\sigma D\,F\\
 &+x^{2\sigma-1}D_2 F+x^{2\sigma}D^2 G
                              +x^{2\sigma+1}D[a_1,C]
                         =O(x^{\tau_2}),                           \tag{A10}
 \end{split}
$$
with $F,G$ still as in (A8). The omitted $x^{\sigma+1}[a_0,C]$ is $O(x^{\sigma+8})$ with $\sigma+8>\tau_2$. All errors of degree at least three in the shift and the shift expansion remainders cost $O(x^{3\sigma-2})$ or smaller, also beyond this threshold. By the second class in (A7),
$$
                       F=O(x^{\sigma+1+3\eta})
$$
on the subarc with $A\ne0$. In particular $[a_1(0,\phi),b^*(\phi)]=0$ since $a_0 B=O(x^6)$. The term $x^{2\sigma-1}D_2 F$ in the third class can now be discarded. Dividing that class by $x^{2\sigma}D^2$ gives
$$
                   G+x\,[a_1,C]/D=O(x^{1+3\eta}).                    \tag{A11}
$$
Again restrict to a smaller subarc where the two leading vectors are nonzero.


## 3. Incompatible angular equations in every basis

In (A9) or (A11) the first term is meromorphic with integral orders. The corresponding vector $a_0$ or $a_1$ is analytic, and its leading value is a nonzero scalar multiple of $b^*$ on the chosen open subarc. Also
$$
                       D=A(1+\rho+\rho^2)+O(x)
$$
by (A2). The coefficients of the two noninteger powers $x^{1+\eta}$ and $x^{1+2\eta}$ in the remaining term must vanish. In the quotient of the polynomial in (A5) by $1+\rho+\rho^2$, the first two nonconstant coefficients are the consecutive differences of that polynomial's three coefficients. Consequently, putting $t_i=\sigma+j_i+1$ and $L_i=L(A b_i^*)$, we obtain
$$
 \begin{aligned}
  0&=\frac{b_1^* L_2}{t_2(t_2+\eta)}
                       -\frac{b_2^* L_1}{t_1(t_1+\eta)},\\
  0&=\frac{b_1^* L_2}{(t_2+\eta)(t_2+2\eta)}
                       -\frac{b_2^* L_1}{(t_1+\eta)(t_1+2\eta)} .
 \end{aligned}                                                       \tag{A12}
$$
The common factors $-\eta$, powers of $(2T)^\eta$, the comparison scalar and $1/(4A)$ are nonzero on this subarc. By analyticity the two resulting equations (A12) hold around the whole angular circle. This derivation holds in **any** chosen constant complex basis, with its own $j_i,d_r$. No uniform bound on any of those orders was used.

If $j_1\ne j_2$, the coefficient ratios differ since $t/(t+2\eta)$ is strictly increasing on $t>0$. Thus $b_2^*L_1=0$. Analyticity and $b_2^*\not\equiv0$ give $L(A b_1^*)=0$ around the circle. At a zero of $\Gamma_x$ the analytic function $A b_1^*$ and its derivative vanish since $A$ has a double zero or higher. Ordinary Cauchy uniqueness for $L$ contradicts $A b_1^*\not\equiv0$.

If $j_1=j_2$, (A12) first gives $[b^*,L(A b^*)]=0$. As in §4 of mirror-global-analytic-law.md,
$$
                        \partial_\phi\big(A^2[b^*,b^*_\phi]\big)=0 .
$$
A zero of $A$ forces the constant to be zero, hence $b^*$ lies on a fixed complex line by the ratio of its components on a subarc and analytic identity. A constant basis change puts that line on the first coordinate axis. The second component now has strictly higher **finite** order by the physical nontriviality proved in §5 of the transfer file. Repeating the already established argument (A12) in this basis leads to the previous contradiction.

This proves (A4) impossible for a nonzero analytic comparison through the whole clearance neighborhood. Section 5 of the global analytic law file gives the physical implications including (10), (G14), independent smooth wall velocities and the fixed negative Sobolev cost bounds. Those implications use only the real-wave experiment and the comparison result, not the flat exponential of (G4). The first-equation tests are instead as specified in §3 of mirror-algebraic-body.md. The result does not require a favorable local jet at the outer crossing or claim that every such jet is compatible. It remains a fixed class exclusion and does not decide the unrestricted mirror problem.

