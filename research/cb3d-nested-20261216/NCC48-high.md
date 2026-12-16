# NCC48-02. High contact excludes a missing reverse price at any marked-start length

In the actual finite expanding branch of N371, take **any** fixed-length directed joint path from an ordinary marked vertex, and form the moving ordinary disagreement order $m$ of NPR47-04 for its final step. Almost surely every such step with $m\ge5$ has finite angular dilation. In particular no such test can give an infinite reverse list of the kind in NPR47-07. No hypothesis on deaths during fresh trials, nor on earlier prices, is required.

Suppose otherwise and impose the zero-reverse-price terminal test with the specified order and chart restrictions as in NPR47-07. Use an actual eligible member of the infinite list and finite support as in NCC48-01. Write $u=\psi(X)$ for the penultimate physical argument, $c=\psi(Y)$ for the final one, $r=-\log|X|$, $S=-\log|Y|$, and $a,A$ for initial low argument and ordinary mark. Work near an arbitrary sufficiently late point of the actual path. In angular coordinates $z,w$ of the two final slots we have $\Im z=r,\ \Im w=S$. Below $O_*(S^b)$ denotes a bound $S^{b-o(1)}$ in absolute value at such centers or on their stated fixed relative disks. The small exponent may change finitely many times. By NPR47-07, $r=S^{1+o(1)}$. All derivative estimates below are in ordinary charts, including the mixed equation with its actual radial weight.

## 1. A cap and a sufficient univalence test

By NPR47-08 the last step is single-valued over a small relative $z$ disk of radius $\delta r$ about every such center. Its image lies in a relative $w$ disk of arbitrarily small *fixed* radius times $S$, choosing $\delta$ small by the half-plane interior estimate for $\Im w$. We choose buffers on both disks. The two physical derivatives of the univalent angular charts have moduli $S^{o(1)}$ at their centers by NPR47-02, and fixed distortion on the disks. Thus in the rescaled input coordinate $\zeta=(z-z_0)/r$ with a fixed small disk, we have
\[
 |u_\zeta|+|c_\zeta|=O_*(S),\qquad
 |u(\zeta_1)-u(\zeta_2)|\ge S^{1+o(1)}|\zeta_1-\zeta_2|.             \tag{1}
\]
The latter follows from Koebe or by shrinking $\delta$ to keep $u_\zeta$ in a fixed small relative disk about its center value. On the physical $c$ image of the relative $w$ disk, the intrinsic anchor obeys
\[
         |G^{(j)}|\le O_*(S^{-(j-3)_+})\qquad (1\le j\le 5).          \tag{2}
\]
Indeed $G''$ is a regular evaluation on the selected finite common diagram by NCC48-01. All low depths there are $\le S$ by expansion. Its remaining variation is bounded by $S e^{C D(N)}$ on the actual path by N347 and NPR47-02, where $N=\log(1/S)$ and $D(N)=\sqrt{N\log\log(N+10)}$. Apply the intrinsic derivative argument of NPR47-03 §1 and NPR47-05 on relative disks to this single intrinsic function. Cauchy and distortion then give (2). The first two derivatives remain close to their center values there by integration. Only the derivative envelope needs this supporting diagram.

It suffices to obtain a holomorphic function $B(c)$ (depending on the current center) on the simply connected physical image of the relative $w$ disk such that
\[
                       u_\zeta=B(c)c_\zeta+O_*(S^2)                  \tag{3}
\]
on a fixed relative input disk at every sufficiently late center. Indeed $B$ has a primitive on that image. Equal $c$ values imply a difference of the two $u$ values bounded by $O_*(S^2)|\zeta_1-\zeta_2|$, by segment integration, contradicting (1). Thus the forward angular map is univalent on every such disk. NPR47-08 §2 then rules out zero reverse price. The primitive is used to obtain injectivity **on the input disk** even when no a priori inverse branch exists.

## 2. Reduced equations on the input disk

Use the notation $P_j,p_j,\lambda,\mu$ of NPR47-04 and NCC48-01, $x=c-u$, $y=A-a$, $U=V'/V$, $Q=U'/V$. The ordinary mark cannot have constant $y$ by NPR47-04 §3. If $x$ is constant use (3) with $B=1$. Otherwise the ordinary nonzero rational pivots of $x,y$ have nonzero limits. For $m\ge5$ the true differential identities are
\[
 dA=\lambda dc,\qquad d\lambda=\mu dc,\qquad
 da=f\,du,\qquad f=\frac{V(x)}{\lambda V(y)}.                      \tag{4}
\]
These use the order of the determinant in NPR47-04 §2. The values $\lambda,\mu$ are regular with $\lambda$ bounded away from zero on the chosen late centers.

Here are details justifying all uses of (4) on the input disk. The variables $u,c$ are given there. Continue the two endpoint profile states by their ordinary analytic equations, using (4) for $a,A$. The low inputs at $u,a$ may be replaced using the two actual zero equations, which have fixed nonzero coefficients on these inputs. In particular in the independent evaluation charts the low memory differentials are regular analytic kernels times their solved inputs and $du,da$, as in NSC22-01. The $c$ leg uses the intrinsic $G(c)$ and its ordinary memories and $dc$. The $A$ leg stays in a regular physical disk. For $\lambda$ use $P_1^1/p_1^1$, with the pressure pivot as in NPR47-04, and for $\mu$ the first entry in $P_2=\lambda^2p_2+\mu p_1$. The only nonstate quantities required for them are $G',G''$ on the indicated $c$ disk. By (2) both vary by $O_*(S)$ there. Thus the analytic ODE in $\zeta$ has right side of norm and state Lipschitz bound $O_*(S)$ on fixed buffered state neighborhoods. Ordinary holomorphic integration or contraction on a fixed smaller disk gives the continuation and $O_*(S)$ variation throughout, with the original pivots retained. This is a continuation of the actual endpoint germs by identity, using the analytic formulas, without requiring an extension of the intervening tuple or of the physical field at a missing point. In particular all identities between these continued quantities holding on the initial ordinary germ still hold. They include $d\lambda=\mu dc$ and all the test-jet identities. No continuation of the other inverse histories to this disk is asserted.

## 3. Orders six and higher

For $m\ge6$ we have
\[
                      \mu=\lambda[U(x)-\lambda U(y)] .
\]
Moreover $d\mu=\nu\,dc$, where $\nu$ is the third derivative of the scalar test inverse at the current center. This follows by differentiating the second agreement in (1) of NCC48-01 and using (4), exactly the cancellation in NPR47-04 §3. Consequently
\[
   \nu\,dc=L\,dc+M\,du,\qquad
       M=-\lambda V(x)[Q(x)-Q(y)],                                 \tag{5}
\]
where $L$ is the regular derivative of the displayed formula for $\mu$ with $u,a$ fixed and $dA=\lambda dc$, $d\lambda=\mu dc$. If $M$ is a nonzero germ it is bounded away from zero at all late centers. From the third agreement of NCC48-01, (2) and §2,
\[
            \nu=b_0\,G^{(3),1}(c)+b_1+O_*(S),
\]
with constants $b_0,b_1$ taken at the center. Indeed only the term displayed from the third intrinsic derivative is not a state or a term with $O_*(S)$ variation. Freezing also $L,M$ at the center gives (3).

If $Q(x)=Q(y)$ identically, differentiation gives
\[
              (Q'(x)-\lambda Q'(y))\,dc=(Q'(x)-fQ'(y))\,du .
\]
If the left coefficient is not identically zero both coefficients have nonzero limiting pivots, and freezing the reciprocal ratio gives (3). If it vanishes identically, $f=\lambda$, and NPR47-04 §3 applies directly from the displayed identity and $V(x)=\lambda^2 V(y)$. Either $du=-dc$, or the affine coincidence excluded by the genuine NRY47-1 profiles occurs. This use of that argument only requires the formulas (4)–(5) and $Q(x)=Q(y)$, without an assumption on the exact next vanishing order.

## 4. Order five

Put
\[
                     \Delta=U(x)-\lambda U(y)-\mu/\lambda .
\]
The determinant computation in NPR47-04 §2 for leading order $l=1$ gives
\[
                        R_5\,dc=K\,du,                              \tag{6}
\]
where $K$ is a nonzero numerical factor times
\[
       V(x)\Delta\,\frac{\det(P_1,P_2)}{\lambda p_1^1}.
\]
Indeed the linear coefficient of $J$ there is $V(x)\Delta\,du/dc$, and the coefficient in the determinant is $1/8-1/3$, nonzero. All factors in $K$ are regular by NCC48-01. In particular $\Delta$ is a nonzero germ by the exact disagreement order, so $K$ tends to a nonzero value and has $O_*(S)$ variation on the input disk.

We verify the approximation
\[
                      R_5=\widehat R_5(c)+O_*(S)                     \tag{7}
\]
where the hat is the fifth derivative of the scalar residual with the opposite bases $a,u$ and their memories **fixed at the current input center**. The independent variable $t$ in that residual runs throughout the physical $c$ disk of §1, with the same intrinsic test data. Its first marked component is inverted to obtain $\widehat A(t)$, starting at the center mark. This is holomorphic throughout the disk since the first derivatives are bounded by (2), its path diameter there is $O_*(S)$ by distortion and the marked pivot is regular. Thus $\widehat R_5$ is indeed a holomorphic function of the physical $c$ alone.

For clarity, write $h_j$ for the derivatives of the graph of the second marked entry over its first, and use superscripts $1,2$ on columns. At the actual moving tests
\[
 h_1=p_1^2/p_1^1,\quad h_2=\det(p_1,p_2)/(p_1^1)^3,\qquad
 R_5=P_5^2-h_1 P_5^1-5h_2 P_1^1P_4^1+\mathcal B_5 ,
\]
where the remaining polynomial uses only marked derivatives and $P_j$ through order three. The corresponding formula holds at the frozen tests. By (2) the third jet is $O_*(1)$, fourth $O_*(S^{-1})$ and fifth $O_*(S^{-2})$. Although $P_4$ can be large, $P_4^2-h_1P_4^1=O_*(1)$ by $R_4=0$, and the same projected estimate holds for $G^{(4)}$ by the memory formula.

Here the cancellations of NPR47-06 §2 can be used deterministically on the whole input disk, because (4) already provides a regular endpoint continuation. We give details. The two evaluations agree at the center. Their regular data have $O_*(S)$ differences. For $2\le j\le4$,
$\widehat P_j-P_j=O_*(S)$ by (2) and the memory formula, since the same top intrinsic derivative cancels. For $j=5$ the only extra term is a scalar coefficient difference times $G^{(4)}$, so the row $(-h_1,1)$ gives $O_*(S)$ again. The sharper first-derivative bound $\widehat P_1-P_1=O_*(S^2)$ follows from $d(\widehat P_1-P_1)=(\widehat P_2-P_2)\,dc$ using the mixed equation at the actual zero. Also $\widehat h_j-h_j=O_*(S)$ for fixed $j$. Since the opposite derivative of $h_2$ at a true zero is zero ($\partial_a p_1=0$, $\partial_a p_2=V(y)p_1$), we have
\[
              d(\widehat h_2-h_2)
                    =(\widehat h_3\widehat P_1^1-h_3P_1^1)\,dc .
\]
Indeed the marked graph is differentiated in its own first entry using (4). This gives $O_*(S^2)$ for the difference. The same derivative formula one order lower gives $O_*(S^3)$ for $\widehat h_1-h_1$. These are segment integrations on the rescaled disk with (1), not derivative bounds across unknown critical values. In the expression for $R_5$, the cubic error pays the fifth jet, the quadratic errors pay the fourth jet, and all lower polynomial terms give $O_*(S)$ by (2). This proves (7).

Finally choose $B(c)=\widehat R_5(c)/K_0$ with $K_0$ the center value. Equation (6), (7), the $O_*(S)$ variation of $K$ and (1) yield (3), without needing any small upper bound on $R_5$ itself. The univalence contradiction of §1 proves the claim.

The use of the true pure-field comparison is through NPR47-04, the marked state and derivative estimates, and the exclusion of affine moving coincidence. This argument does not justify a fifth-order assumption on a general edge. The remaining possible disagreement orders are one, two and four, as order three is impossible by NPR47-04.
