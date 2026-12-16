# NRA52-8. A true high pair along two separated approaches must also pay the other sign

This result uses exact incidences and the true nonzero scattered sine, unlike the leading countertest of NRA52-4. It is conditional on an actual persistent pair of high labels and a length estimate. It does not assert that such labels or that estimate exist at every steep record.

Use the genuine one-sheet coordinates and both physical columns of NNT42. Suppose along $t\ge t_0$ there is a continuous chain of simultaneous incidences
\[
                   A(t)\ -\ x(t)\ -\ y(t)\ -\ C(t) .                \tag{1}
\]
Each dash is an actual joint zero with the two determinations continued along it. The low paths $x,y$ are locally rectifiable, have limits $a,c$ on the omitted continuum with $a\ne c$, and remain in the continued physical domain before the limit. The high paths $A,C$ remain exterior to a fixed sufficiently large test circle, after increasing $t_0$ if needed. Define
\[
  Q(t)=1+\sup_{t_0\le u\le t}(|A(u)|+|C(u)|).
\]
Assume a quantitative low tail,
\[
        \int_t^\infty (|dx|+|dy|)\le K_0\exp(-\delta Q(t)),
                               \qquad\delta>0.                       \tag{2}
\]
For example it suffices that the low tails are $O(e^{-\delta' t})$ and $|A(t)|+|C(t)|=O(1+t)$.

For a fixed $h\in\{k/2,-k/2\}$ put
\[
 R_\pm(T)=\max_{t_0\le t\le T}
              \big(0,\Re(\pm h A(t)),\Re(\pm h C(t))\big).
\]
Then on any sequence with $R=R_+(T)\to\infty$ and $Q(T)=O(R)$, one must have
\[
                         \liminf R_-(T)/R>0.                         \tag{3}
\]
In particular no true pair of this kind can run forever with high positions linear in the approach parameter and growing real parts of just one sign. No individual monotonicity or asymptotic derivative of either high label is needed.

## 1. Exterior estimates up to the two budgets

Assume instead that $R_-(T)=o(R)$ on a subsequence, and take $K$ fixed with $Q(T)\le K R$. Use a fixed exterior anchor $b$ on a large test circle of radius $R_0$, with the high labels outside that circle. We can use separate anchors on it at the two low positions. Write
\[
 B_\sigma(t,q)=\sqrt{q-x(t)}\,W_{\sigma h}(q,x(t)),\qquad
 F_\sigma^x(t)=B_\sigma(t,b),\qquad \sigma=+,- .
\]
Use the same notation with $y,C$ in place of $x,A$ where indicated by a superscript. Take exterior determinations on each high edge so the genuine identity at the high argument has the sign
\[
 B_\sigma(t,A(t))=
      \sqrt{A(t)-x(t)}
        \left(e^{\sigma h(A(t)+x(t))}+S_{\sigma h}(A(t),x(t))\right).
                                                                         \tag{4}
\]
The square root on the high path is continued. Signs of the weighted cosines are absorbed in the chosen determinations; they are single-valued in the exterior test variable by NNT42. The prescribed weighted values in (4) have upper log cost $R_+(t)+O_K(\sqrt R+\log R)$ for the plus column, and $o(R)$ for the minus column uniformly up to $T$. This uses the actual compact-source sine bound and no added incident wave.

Take any fixed $K_2>2K+2$. On $R_0\le|q|\le K_2 R$ let $N_\sigma(t)$ be the supremum of the modulus of the $q$ derivative of $B_\sigma$. The mixed equation is
\[
             d_t\partial_q B_\sigma=
                 \left(h^2+\frac1{4(q-x(t))^2}\right)B_\sigma\,dx(t).
\]
The undifferentiated test has supremum at most the prescribed value modulus plus $C K_2 R\,N_\sigma(t)$, by exterior paths of those lengths. At each fixed late starting point $t_1$ the initial derivative has log cost $O_{t_1,K_2}(\sqrt R+\log R)$ by the compact exterior growth in NNT42 §1, including on any fixed compact part. Gronwall from $t_1$ to any time before $T$ adds at most $C K_2 R\int_{t_1}^\infty |dx|$ in the logarithm to the larger of this initial cost and the running prescribed log budget, plus $O(\log R+1)$ to allow fixed constants. This estimate uses only the low variation and the instantaneous prescribed value, even if the high position oscillates very rapidly. It holds identically at $y$.

Taking $t_1$ arbitrarily large after $K_2$ is fixed therefore gives upper log cost $o(R)$ for the minus tests and their $q$ derivatives through $T$, and at most $R+o(R)$ for the plus tests and derivatives. Uniformity also on earlier fixed portions follows by compactness and the same NNT42 estimate. Let $t_*$ be the first reach of $R_+=R/2$. For the plus tests up to $t_*$ the upper cost is $R/2+o(R)$. By (2),
\[
              \int_{t_*}^\infty (|dx|+|dy|)\le C e^{-d R},
                       \qquad d=\delta/(2|h|).
\]
Choose $0<\gamma<\min(1,d)/100$. Integrating the mixed derivative once more from $t_*$, for $t_*\le t\le T$, gives on the whole stated exterior annulus
\[
 \begin{split}
  B_+(t,q)&=F_+^x(t)+O(e^{(1-10\gamma)R}),\\
  B_-(t,q)&=F_-^x(t)+H_x(q)+O(e^{-10\gamma R}),\\
  H_x(q)&=B_-(t_*,q)-F_-^x(t_*).                                  \tag{5}
 \end{split}
\]
Indeed the plus derivative at $t_*$ costs at most $R/2+o(R)$ in log and its increment at most $R-dR+o(R)$. The minus derivative increment costs $-dR+o(R)$. Exterior integration lengths of order $R$ are harmless. The functions $H_x,H_y$ are single-valued with log upper cost $o(R)$. The same choice of $\gamma$ works for **every fixed** enlargement $K_2$, although the starting times of the estimates can depend on it.

## 2. Separated low transfer with an absolute opposite error

For each sign, on the low edge put
\[
       D_\sigma(s,t)=
              \sqrt{x(s)-y(t)}W_{\sigma h}(x(s),y(t)).
\]
Choose a compatible determination on the late parameter rectangle, and move each test argument to its exterior anchor as needed. There are constant unit factors $e_x,e_y$ depending on determinations such that
\[
 M_\sigma(t)=D_\sigma(t,t)-e_x F_\sigma^x(t)-e_y F_\sigma^y(t)
\]
has variation on $[t_*,T]$ bounded by
\[
       O(e^{(1-10\gamma)R})\quad\hbox{for plus},\qquad
       O(e^{-10\gamma R})\quad\hbox{for minus}.                      \tag{6}
\]
Moreover its size at $t_*$ is bounded by $\exp(R/2+o(R))$ and $\exp(o(R))$, respectively. Here is a verification of the required estimates on real continued paths.

Because $a,c$ are distinct boundary points, choose late initial times after which the two low tails lie in disjoint fixed neighborhoods. Connect the second low tail to its fixed remote test for the first by a compact path in the physical domain, and then follow the second tail. These paths stay separated from the limiting first point. After starting the first tail sufficiently late, they are uniformly separated from that tail. Make the exchanged construction for the other leg. The two constructions need not have disjoint initial connecting paths. On the first tail times the second connecting path and tail the potential in the mixed equation is uniformly bounded and both lengths are finite. The test traces on the two initial sides are the exterior anchor and a trace on a compact path followed by a low tail at a fixed interior argument. For this last trace at a fixed interior argument the same log bounds as at the exterior test follow by a compact path of tests to that argument, starting the moving low tail sufficiently late to separate them. This is the bounded-kernel two-leg estimate: the initial traces have the claimed bounds, and successive integrations of the mixed equation on finite lengths cost a fixed factor $\sum_{n\ge0}(C L_1L_2)^n/(n!)^2$. The omitted fixed initial portions cost constants. This proves the uniform bounds $e^{R+o(R)},e^{o(R)}$ respectively on the two products needed after $t_*$.

For the first derivative term in $dM_\sigma$, the difference between the partial derivative at $y(t)$ and at the corresponding exterior test is the integral of the bounded potential times the test over the above second path. Multiply by $dx(t)$, and use the exchanged estimate times $dy(t)$ for the second derivative term. The unit factors account for the exchange of the weight and the fixed comparison of determinations on connected parameter rectangles. This proves (6) by the tail length. Rectifiable paths suffice by parametrization by length separately in the two derivatives. The stated initial sizes follow at once from the two anchor bounds and the bounded prescribed value of $D_\sigma(t_*,t_*)$.

The actual values of $D_\sigma(t,t)$ are given by the low zero identity with bounded entire terms and a regular separated square root. Thus their variation after $t_*$ is $O(e^{-dR})$. Rearranging gives unit constants $\theta,\beta$, and a constant $J$ of modulus at most $e^{o(R)}$, such that
\[
 \begin{split}
    F_+^x(t)-\theta F_+^y(t)&=O(e^{(1-9\gamma)R}),\\
    F_-^x(t)-\beta F_-^y(t)&=J+O(e^{-9\gamma R}) .                   \tag{7}
 \end{split}
\]
The second line is an **absolute** comparison after a single constant subtraction, not relative to the winning price.

## 3. A final real excursion and both true turns

Take the first time the maximum of the two positive real exponents reaches $R$, and the last preceding time it equals $(1-\gamma)R$. On the interval between them the maximum stays in $[(1-\gamma)R,R]$, and the interval starts after $t_*$. Apply (4),(5),(7) there. Up to an error $O(e^{(1-8\gamma)R})$ the two weighted plus planes agree with the factor $\theta$, since the actual sine terms cost $e^{O(\sqrt R+\log R)}$. Consequently **both** real exponents are at least $(1-2\gamma)R$ for large $R$, using the polynomial upper and positive lower bounds on the square-root factors. The error is exponentially small relative to either weighted plane.

Put $v=A(t)-a$ and $u=C(t)-c$. The diameter of at least one of the two excursions is at least $\gamma R/|h|$ by taking the label reaching the final maximum. Interchange the labels if necessary. We can freeze $x(t),y(t)$ at $a,c$ with exponentially small relative error in the plus planes and exponentially small absolute error in the minus sine terms. Indeed their displacement is $O(e^{-dR})$ and the derivatives of the entire sine on these fixed low buffers have upper log cost $O(\sqrt R+\log R)$ by Cauchy. The minus planes now decay exponentially. Thus with $P,D$ of N402 we obtain
\[
 \begin{split}
    |P_a(v)-\theta P_c(u)|&\le e^{-\gamma R}|P_a(v)|,\\
    |C_a(v)+D_a(v)-\beta(C_c(u)+D_c(u))|&\le e^{-\gamma R}.          \tag{8}
 \end{split}
\]
For example without label exchange take $C_a(v)=-H_x(a+v)-J$, $C_c(u)=-H_y(c+u)$ from (5),(7). Branches of the two square roots continue from (4) through the small low shifts. The constants may absorb the corresponding signs.

These are precisely the hypotheses of N404. For its fixed annulus enlargement choose $K_2$ larger still in §1, which is permitted because the exponent $\gamma$ was fixed independently. The shifted even terms are holomorphic single-valued on the resulting test annuli with log upper cost $o(R)$. The two exponents have the required positive real lower bounds, both positions are $O(R)$ and one has the requisite diameter. N404, using N402 and the physical sine on the second turn, gives $a=c$, the contradiction. This proves (3).

The actual compactly supported source and coefficient-one plane are essential in the N402 identification. An added incident belt cannot be included in the same square-root exponential error. The argument has not altered the illumination or projected to finitely many angular modes.

## 4. Relation to the limiting countertest

On any of the three separated low edges of NRA52-4, take $X=\alpha_i e^{-e^{-t}}$ and the true proposed maps there. Both physical low paths have tails $O(e^{-t})$. The high positions at both ends satisfy $hA,hC=p t+O(\log t)$ in real part and have modulus $O(t)$. Thus (2) holds and the opposite budget stays bounded. The theorem excludes an **exact** realization with those asymptotics on even one such persistent separated edge. This applies to any proposed subleading repair preserving these path properties, without requiring the explicit distributions in that test.

The actual problem does not give persistent high slots on two adjacent separated windows through all the necessary earlier scales. At a moving record, loss of an earlier high slot, very large imaginary excursions, nonexponential low variation or an earlier comparable opposite-sign payment may all defeat the hypotheses above. Consequently this is an exclusion of one genuine matching mechanism, not a determination of N.