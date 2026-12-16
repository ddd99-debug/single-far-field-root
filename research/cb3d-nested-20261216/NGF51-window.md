# NGF51-07. The ordinary mark is a uniformly regular relative coordinate through a critical or degenerate output window

Use the simultaneous finite lists of NGF51-06, with any prescribed $\epsilon>0$, taking $\epsilon/2$ in that result. Use a common sufficiently small closed relative disk $B$ in the output and $\mathcal D_c$ defined there. Also take a maximizing point at the center alone, so the lower test may be used with the direction $(G'(c),1)$ there and with the maximizing direction for $B$ simultaneously. At every sufficiently late time all but at most an $\epsilon$ fraction of the members satisfy
\[
 |[p_i,P_i]|\ge c_0(1+|G'(c)|),\qquad
                     D_i\ge c_0\mathcal D_c,                        \tag{1}
\]
where we decrease the fixed positive constant for the finite list. Call them retained at that time. The retained subset may vary with time.

Suppress the member subscript. Use the earlier scale $D_*$ denoted $D_i$ there, and $D$ now for the actual second column. Use normalized input $z=z^0+r(\zeta-i)$ at the penultimate slot, output $w=w^0+S(v-i)$ and $v=W_n(\zeta)$, with normalized complex derivative $\omega=W_n'(i)$, where $n$ denotes the current center. Angle coordinates are consistent with NSP49-01. On the retained members there are constants $b,\eta>0$ independent of time such that

1. The exact scale relation
\[
          D_* \asymp |\partial_\zeta A(i)|
                       +|\omega| d_c (1+|G'(c)|)                   \tag{2}
\]
holds. The mark and final angular derivatives cannot both become arbitrarily small in their respective scales.
2. Whenever $|\omega|<\eta$ **or** $D_*>\mathcal D_c/\eta$, the actual ordinary mark as a function of $\zeta$ is univalent on $|\zeta-i|<b$. Its derivative at the center has modulus comparable to $D_*$. Its image contains an ordinary Euclidean disk of radius $b' D_*$ about its central value, for a fixed $b'>0$.
3. With $D_*/\mathcal D_c\to\infty$ along such centers, the mark normalized by its complex derivative at the center converges subsequentially to the same normalized univalent physical profile as **both** earlier positions on that input disk. In particular this occurs at simultaneous pressure degeneration for the retained members by (3) of NGF51-06. The assertion also holds for any individual sequence with $D_*/\mathcal D_c\to\infty$ without the retention test.

## Proof

At the center (1) of NGF51-01 is the physical vector relation
\[
  [C\ \ D]\binom{\partial_\zeta a}{\partial_\zeta u}
       =p\,\partial_\zeta A+P\,\omega\,\partial_v c .
\]
The left vector has norm comparable to $D_*$ by NGF51-04 and the regular nonzero scalar pivots. The two columns $p,P/(1+|G'|)$ are bounded, with determinant bounded below on the retained members by (1). Also $|\partial_v c|=d_c$. This proves (2). The upper bound on $P$ suffices to give $|\partial_\zeta A(i)|\ge c D_*$ in either of the two regimes of assertion 2, using $|\omega|\le2$ eventually by NPR47-08. For the regime of a large earlier scale the test (1) is unnecessary.

Work first on a small fixed normalized input disk. By the single-valued graph and compact upper half-plane estimates of NSP49-01 the output lies inside $B$ there, shrinking the input disk. The two earlier physical displacements and their derivatives on that disk are bounded by $C D_*$ by univalence and the normalized angular charts. The changes and derivatives of $c,G(c)$ along the output there are bounded by $C\mathcal D_c$ by Koebe and the bounded normalized angular derivative on compacta. The mark and the regular state formulas apply on these compact sets by the same continuation argument as NSP49-01 §1. More directly one may solve the ordinary marked equation for $A$ and use (1) of NGF51-01 in a nonzero coordinate of $p$; the independent memories are controlled by their small physical displacements via integration on a fixed disk. Hence $|\partial_\zeta A|\le C D_*$ there by (1), or just by the large earlier scale in the second regime. A Cauchy estimate on a smaller disk bounds its second derivative by $C' D_*$. The segment test after further shrinking proves univalence with a fixed lower chord bound in units of $D_*$. The image disk then follows by the argument principle.

When $\mathcal D_c=o(D_*)$, the normalized $P\,\partial_\zeta c$ term, interpreted as $\partial_\zeta G+E\partial_\zeta c$, vanishes uniformly on the chosen disk after division by $D_*$. Freezing the regular coefficients at the center has error $o(1)$ in this equation since the selected chart variations tend to zero. Thus
\[
 \frac1{D_*}\binom{\partial_\zeta a}{\partial_\zeta u}
   =[C^0\ \ D^0]^{-1}p^0\,\frac{\partial_\zeta A}{D_*}+o(1).
\]
Both entries of the vector multiplying the normalized mark derivative have nonzero limits by the two bracket pivots. Integrate and normalize each increment by its own derivative at the center, which is comparable in modulus to $D_*$. Normal compactness of the earlier charts gives assertion 3. This uses both physical columns. A transverse scalar combination alone loses the ordinary mark.

## A joint algebraic countertest

The following example is only for the **limiting first-order** relations. Take a common normalized output chart $c(v)=v-i$, zero increment in the two-component $G$, and for all $1<t<2$ let
\[
   p=(1,t)^T,\qquad P=E=(0,t^2)^T,\qquad
              C=(P-p)/2,\quad D=(P+p)/2.
\]
The rows $\theta_2-t\theta_1+t^2\theta_3$ with Lebesgue $t$ have no conditional line mass. The matrix $[C\ \ D]$ is nonsingular and both transverse bracket pivots are nonzero. With
\[
   U(z)=z-i,\qquad V_0(z)=-1/z-i,\qquad
   W(z)=(z-1/z)/2,\qquad A(z)=(V_0(z)-U(z))/2
\]
the exact limiting equation is
\[
                  C U+D V_0=p A+P c(W).
\]
The first two charts are univalent, the mark has nonzero derivative at the critical center $i$, and $W$ has the inverse windows and scalar all-base comparisons of NCJ50-05. Therefore even the simultaneous full-rank lower tests and the retained normalized mark do not alone contradict this type of limit. The example does **not** assign all charts as rescalings of a single physical $\psi$, nor satisfy the original two-entry equations away from first order. It is not a physical pair.
