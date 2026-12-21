# Contour separation at widened bandwidth

## HJ1. Combined estimates on the real angle

Continue the proof of HW, with all conventions of that chapter. In this chapter $B_n$ denotes the **linear expression of (HS.20)**. All estimates in $\theta$ use the real $L^2$ norm denoted $\|\cdot\|$. Write $P_n=P(\psi_n)$, $B_n=B_n(\psi_n)$ with the converted cylinder inputs (HW.4). Decompose
$$
                  \psi_n=cP_n/|c|^2+J_0 c\,v_n,
           \qquad J_0(c_1,c_2)=(-c_2,c_1),
$$
and put
$$
  \begin{split}
      \rho_n&=\sqrt n+ K^2/n,\qquad D_n=(n\rho_n)^{1/2},\\
      X_n&=\|B_n\|+\|\omega' v_n\|+n^{-1/2}\|v_n\|,\\
      Y_n&=X_n+\rho_n\|P_n\|.
  \end{split}                                                    \tag{HJ.1}
$$
All fixed angular derivatives of the displayed functions, including of $\omega v_n'$, have the real estimate
$$
         \|\partial_\theta^a f\|
                    \le C_a K^a\|f\|+e^{-\tau K}
                                                               \tag{HJ.2}
$$
for some fixed $\tau>0$. Here and below $a$ is bounded in terms of $I$ and the value of $\tau$ can be decreased finitely many times. Indeed each of the functions has analytic supremum $\le C e^{C K}$ on a fixed narrower strip by (HW.4) and nonvanishing of $c\cdot c$ there. Truncate the Fourier series at a sufficiently large fixed multiple of $K$ and sum the differentiated exponential tail. This proof also applies to the intermediate expressions below.

The first-order identity at the end of HS6 and (HJ.2) imply
$$
                    \|\omega v_n'\|\le C n Y_n+e^{-\tau K}.
                                                               \tag{HJ.3}
$$
Indeed the action of $B_n$ on the parallel component costs at most $C(1+K^2/n)\|P_n\|+e^{-\tau K}$, and the other undifferentiated term of the identity involves $\omega' v_n$ only.

In estimates up to fixed order we suppress additive errors $C_I e^{-\tau K}$, including the absorption of polynomial factors by decreasing $\tau$. Temporarily omit subscripts on $\rho,D,Y,\psi,P,v$. When the regular leading $c$ is paired against angular derivatives on the singular input,
$$
 \|c\cdot\partial^d\psi\|\le C_I
 \begin{cases}
                 Y/\rho,&d=0,\\
                 D Y/\sqrt\rho,&d=1,\\
                 D^d Y/\rho,& 2\le d\le I.
 \end{cases}                                                    \tag{HJ.4}
$$
The first two inequalities follow from $c\cdot\psi=P$, (HJ.2) and $\|v\|\le \sqrt n Y$. For the third we give details. The parallel part already obeys this inequality by (HJ.2). In the other part the term involving $\partial^d v$ vanishes. Up to numerical factors and signs the next two terms are
$$
                    \omega\, \partial^{d-1}v,\qquad
                    \omega'\,\partial^{d-2}v .
$$
The first has norm at most $C_I n D^{d-2}Y$ by differentiating $\omega v'$ and using (HJ.2)–(HJ.3). The lower terms from this differentiation have at most $d-2$ derivatives on $v$, costing $C_I \sqrt n D^{d-2}Y$. This latter estimate includes the second term and all terms left over. Since $D^2=n\rho$ this proves (HJ.4).

When a regular coefficient at relative order two or three is used instead of $c$, the needed bound is $C_I D^d Y$. In fact its endpoint derivative is a constant combination of $c$ and $L_0 c$ by (HS.5), since the grade-four sine is absent. For the second expression, $(L_0 c)\cdot \psi$ at $d=0$ costs $C_I Y$ by $\det(c,L_0 c)=\omega'$. At $d>0$, differentiate that product using (HJ.2) and pay for the lower terms by $C_I D^{d-1}\sqrt n Y$. The remaining regular coefficients from relative order four on can all use the rough bound $C_I D^d \sqrt n Y$.

## HJ2. Low relative indices

For the singular product of (HS.18), or that of HE2 with the factor two removed, we claim
$$
 \begin{split}
  \|[L^j]A_{n,i}\|&\le C_I \rho_n^{\lfloor i/2\rfloor-1}Y_n
                                                   +C_I e^{-\tau K},\\
  \|[L]A_{n,i}\|&\le C_I n \rho_n^{i/2-3}Y_n
                        +C_I e^{-\tau K}\qquad(i\ge4\text{ even}),
 \end{split}                                                     \tag{HJ.5}
$$
for $0\le i\le I$, $i\le n$, and all log powers in the first line. In particular the log estimate is important beyond the leading log of (HS.20).

A chain of singular inversions has cost at most the product over its shifts $l$ of
$$
              C_I n^{m-1} D_n^a,\qquad m+a\le2,
                                                               \tag{HJ.6}
$$
before applying the angular pairing estimates. Here $m$ counts transverse differentiations and $a$ counts angular differentiations at the shift. Each estimate with a total of $d$ angular derivatives remaining on the input uses $D_n^d$ in these factors.
 Indeed for $n>2I+2$ the Dirichlet pencil inversions each cost $C_I/n$ in the scaled norm, including log primitives, with successive transverse differentiations costing $C_I n$ as in the proof of (HS.21). The ray derivative of the final singular factor is divided by $n$. For bounded $n$ the same estimates hold by changing $C_I$, using only finitely many fixed inversions, also at degree zero. All derivatives falling on fixed coefficients cost $C_I$ each here, saving the corresponding factor $D_n$.

Every factor without $C_I$ in (HJ.6) is bounded by $\rho_n^{\lfloor l/2\rfloor}$, since $m=0$ at $l=2,3$, and $n\le\rho_n^2$ for later shifts. It is also bounded by
$$
               \rho_n^{l/2}\big(n^{1/4}/\sqrt{\rho_n}\big)^{l-a}
$$
using $4m+3a\le l+4$ as in HW3. Therefore for a log of singular origin one can take the saving $n/\rho_n^2$ in the bound with half-integer exponents, by HW2. Here we use the zero free constants of the singular recursion, and the cancellation of the sum of terms with total difference less than four *before* the pairing with the regular factor. It is legitimate to count all the derivative symbols in $a$ for this purpose, since terms in the cancelled sum have angle-independent coefficients.

For the leading regular $c$, the extra saving $1/\rho_n$ now follows from (HJ.4) except if exactly one derivative reaches $\psi_n$. In that case (HJ.4) gives $1/\sqrt{\rho_n}$. If another angular derivative has fallen on a fixed coefficient, the additional $1/D_n$ suffices. Otherwise the unique operator with $a=1$ is at $l\ge6$. Indeed angular differentiation enters only through the squared angular derivative, and its transformed first-order or mixed terms have the additional contribution from $f_\theta=O(r^5)$ or higher, times one loss of $r^{-1}$ and the leading $r^2$. The corresponding factor in (HJ.6) costs at most $D_n=\sqrt{n\rho_n}$. Compared with $\rho_n^{\lfloor l/2\rfloor}$ this already saves $1/\sqrt{\rho_n}$. For a log the same factor alone saves $(n/\rho_n^2)/\sqrt{\rho_n}$ compared with $\rho_n^{l/2}$ by $l\ge6$. This handles the exception without reducing the log saving.

For a regular factor of relative order two or three the estimate following (HJ.4) saves $1/\rho_n$ from its own relative order. At relative order $l\ge4$ it suffices that $\sqrt n\le\rho_n^{\lfloor l/2\rfloor-1}$. If the log comes from the regular factor, then $l\ge8$ since there are no regular logs through field degree eight and the next odd degree is not resonant. In this case $\sqrt n\le n\rho_n^{l/2-3}$, supplying the full saving. Fixed Jacobian coefficients have no logs and only add relative order. In the ordinary bound use $\sum\lfloor l/2\rfloor\le\lfloor i/2\rfloor$ over the shifts contributing to index $i$. These observations prove both inequalities of (HJ.5).

## HJ3. Separation

Take the density without remainder in (HS.18) with $\delta$ there replaced by $r_0$, $t=e^{iv}$, and sum over the relevant grades, calling the result $F(t,\theta)$. Take either list of converted cylinder inputs as in (HW.4). We show
$$
         \|F(e^{iv},\theta)\|_{L^2([0,2\pi(I+4)]\times S^1)}
                                \ge M^{-20}.                    \tag{HJ.7}
$$
If this fails, the tail bound at the end of HW4 and the polynomial interpolation in HS6 give
$$
       \left(\sum_{k\ge0}\|b_{k,j}\|^2\right)^{1/2}\le M^{-19},
      \quad
       b_{k,j}=\sum_{\substack{n-i=k\\0\le i\le I}}
                              r_0^i [L^j] A_{n,i}.
                                                               \tag{HJ.8}
$$
The cost of interpolation on the $I+3$ successive arguments $\log r_0+i v+2\pi i l$ is only $C_I(1+|\log r_0|)^{I+2}$. Orthogonality in $v$ on the first turn gives the bound. Use $X,Y,P,B$ for the combined $\ell^2$ norms in grade of $X_n,Y_n,\|P_n\|,\|B_n\|$ respectively. Write
$$
                      \epsilon=r_0^2(M^{3/2}+K^2)=o(1).
$$
Thus $r_0^2 n\rho_n\le\epsilon$. Positive grade indices differing by a bounded amount have comparable $n,\rho_n$ with constants depending only on $I$. Also $r_0^{-1}\le M^2$ and the powers used below have $r_0^{-6}\le M^7$ upon reducing the upper limit on $\eta$ to $1/10$.

From $k=n,j=0$ the leading term is $2P_n$, the others start at $i=2$ or later.
 By (HJ.5) their combined norm is at most $C_I r_0^2 Y+M^{-20}$. Thus
$$
    P\le C_I r_0^2 Y+M^{-18},
         \qquad \|\rho_n P_n\|_{\ell^2 L^2}
                               \le C_I\epsilon Y+M^{-15}.       \tag{HJ.9}
$$
For the chamber, the coefficient $k=0,j=0$ begins at $r_0^2 B_2$. For $n\ge4$ take $k=n-3,j=0$. The order-one contribution is zero, so these start with $r_0^3(\sqrt2 B_n+b_n P_n)$ with the bounded constants of (HS.20). The subsequent relative indices are $5,7,\ldots$. Once divided by $r_0^3$, (HJ.5) bounds them in total by $C_I\epsilon Y+M^{-20}$. The same bound holds for the relative orders $4,6,\ldots$ in the first equation after dividing by $r_0^2$. Thus
$$
                        B\le C_I \epsilon Y+M^{-14}.
                                                               \tag{HJ.10}
$$
For the exterior use $k=n-2,j=0$ including $n=2$. After the leading $r_0^2 B_n$ the relative orders start at six. Hence one gets even the estimate
$$
                          \|n B_n\|_{\ell^2 L^2}
                                  \le C_I \epsilon Y+M^{-14}
                                                               \tag{HJ.11}
$$
because $n r_0^4\rho_n^2\le\epsilon^2$ and the analogous estimates hold for the higher terms.

For the chamber at $n\ge8$ use
$$
                   r_0^{-6} b_{n-6,1}
                         -\lambda_{n-2}r_0^{-2} b_{n-2,0}.
$$
By (HS.20) the term in $P_{n-2}$ cancels.
 In the first summand the orders $i\ge8$ are even and the second estimate of (HJ.5) gives a combined bound $C_I\epsilon Y+M^{-20}$, since $r_0^{i-6}n\rho_n^{i/2-3}\le\epsilon$ there. In the second summand the first estimate of (HJ.5) gives the same bound at the orders $i\ge4$, using $|\lambda_{n-2}|\le C n$. Consequently
$$
         \|\lambda_n B_{n-4}(\psi_n)-\lambda_{n-2} B_n\|_{\ell^2 L^2}
                                     \le C_I\epsilon Y+M^{-11}.
$$
One can replace $\lambda_{n-2}$ by $\lambda_n$ by (HJ.10) since their difference is bounded. For the exterior at $n\ge10$ use $r_0^{-6} b_{n-6,1}$ alone. By (HE.2) it begins with $\lambda_n^E B_{n-4}(\psi_n)$ and the analogous bound on all subsequent terms applies. Subtract $\lambda_n^E B_n$ by (HJ.11). Reversing the sign gives the same result for both lists,
$$
            \|\lambda_n(B_{n-4}(\psi_n)-B_n)\|_{\ell^2 L^2}
                                    \le C_I \epsilon Y+M^{-10}.
$$
In this display and the next, take only the indicated higher $n$. From the definition of $B_n$, $|\lambda_n|/(n-5)\ge c>0$, and (HJ.10) or (HJ.11), it follows that
$$
              \|(L_0 c)\cdot\psi_n\|_{\ell^2 L^2}
                                \le C_I\epsilon Y+M^{-9}.
$$
Indeed the difference in parentheses in the preceding bound is $2c\cdot L_0\psi_n/((n-5)(n-1))$. By (HJ.9) the same estimate with increased constants holds for $\omega' v_n$.

For the low grades $n=2,4,6$ present in the list, use the first-order identity and (HS.29). Their $\|v_n\|$ are bounded by $C_I\epsilon Y+M^{-8}$ by (HJ.9)–(HJ.11), including the cost $C \rho_n \|P_n\|$ of the parallel term as in (HJ.3). Thus all $\|\omega' v_n\|$ obey the required small combined bound. In using (HJ.3) at the higher grades we can sharpen its right side to
$$
     C n\big(\|B_n\|+\|\omega' v_n\|+\rho_n\|P_n\|\big)+e^{-\tau K}
$$
by its proof.

It remains to control $n^{-1/2}\|v_n\|$ uniformly. At every grade,
$$
          n^{-1/2}\|v\|\le C\big(\|\omega'v\|+n^{-1}\|\omega v'\|\big).
                                                               \tag{HJ.12}
$$
Off small intervals around the finitely many simple zeros of $\omega'$ the first term alone suffices. Near a zero use local coordinate $x$ from that zero, with $|\omega'|\ge c|x|$ and $|\omega|\ge c>0$. For a smooth cutoff $\chi$ supported in that interval and one on a smaller concentric interval,
$$
                   \|\chi v\|^2
                      \le 2\|x\chi v\|\|(\chi v)'\|
$$
by integrating the derivative of $x|\chi v|^2$. The derivative of the cutoff is paid away from the zero. Dividing by $n$ and using the arithmetic and geometric mean inequality gives (HJ.12). The required assumptions on the zeros were imposed in HW1.

Combining these bounds gives $Y\le C_I\epsilon Y+M^{-7}$. This implies $\|\psi\|_{\ell^2 L^2}\le C\sqrt M\,Y=o(1)$, contradicting (HW.4). This proves (HJ.7). In particular the large angular frequencies have not been estimated by paying a power $K^{C_I}$ at each low relative step.
