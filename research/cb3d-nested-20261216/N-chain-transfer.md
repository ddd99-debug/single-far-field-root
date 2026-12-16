# N203. Two high ends of a chain, including all small wall coordinates

Work on the physical puncture alternative of N119, with both true signs. This conditional exclusion concerns a chain of actual marked zeros, without identifying nonconsecutive vertices. It uses the terminal asymptotic to better than order $1/s$.

## Statement and access hypotheses

Suppose $s\to\infty$ and on disks $|u|<D_s\to\infty$ there are nonzero holomorphic coordinates
\[
                  A,\ x_1,\ \ldots,\ x_m,\ C
\]
with every consecutive pair a marked joint zero. The number $m\ge2$ is fixed. Use the actual analytic determinations, which may vary between edges. Suppose on compact disks
\[
                A/s,\ C/s\ \longrightarrow a(u),c(u),\qquad
                     x_j=o(1)                                         \tag{1}
\]
with $a,c$ holomorphic, their values and first derivatives nonzero everywhere. Use smaller growing disks on which $A',C'$ do not vanish. Put $h=\pm ik/2$. For each sign there is a fixed closed rectangle of positive width and height in the $u$-plane on which
\[
   m_D=\Re(h(D+x)),\qquad m_D\ge c_*s,\qquad
                 \partial_{\Re u}m_D\ge c_*s                         \tag{2}
\]
for $(D,x)=(A,x_1),(C,x_m)$, with $c_*>0$. Rectangles for the signs may differ. Use these access conditions.

* For the sign of the rectangle the weighted scattered derivative $H_h(t,x)=\partial_t(\sqrt{t-x}\,s_h(t,x))$ on the left side for $x_1,x_m$ has upper log cost $\le m_D+o(s)$ on $1/2\le |t|\le Ls$, both turns, for a fixed $L$ with ample room for both large roots on the rectangle. Use $s_h$ for the true scattered part of that sign.
* Use fixed test coordinates $T_j=(-1)^j$, and write $T_{\rm nb}(j)$ for the common value at neighbors of $j$ on the low chain. On each horizontal line of the rectangle take paths from $T_j$ to the left-side $x_j$, followed by the curve $x_j$ across the line. They can be chosen separately for each edge. For each neighboring pair the two traces so obtained are disjoint, avoid zero and have lengths and reciprocal mutual distance $\le s^{o(1)}$. On the initial paths (up to the left side) the log modulus of the true $\sqrt{T_{\rm nb}(j)-t}\, U_h(T_{\rm nb}(j),t)$ on both marks is bounded by $\min(m_A,m_C)$ at the left side plus $o(s)$, uniformly. In particular the adjacent differences on the rectangles have reciprocal $\le s^{o(1)}$. Elsewhere on the growing disks we put **no separation condition** on them.

Under these hypotheses $m-1$ must be even, and $A-C=o(1)$ on fixed smaller disks in each rectangle. In particular $m=2$ is impossible. The two rectangles need not intersect.

## 1. The high end seen on a fixed test

Let $D$ be one of the two high ends, $x$ its low neighbor. Set $T=T_{\rm nb}(j)$ and $P(D,x)=\sqrt{D-x}\,e^{h(D+x)}$. On any smaller rectangle separated from the left side the actual total at $T$ satisfies, in a consistent determination,
\[
   E(u)=\sqrt{T-x}\,U_h(T,x)
       =-\epsilon\,P(D,x)\exp(B_h(D,x,T)+J_h(D,x))\,(1+O(s^{-2})),       \tag{3}
\]
where $\epsilon=\pm1$, and
\[
\begin{split}
 V(w)&=h^2+1/(4w^2),\\
 B_h(D,x,T)&=\frac{x'}{hD'}\left(h^2(T-D)-\frac{1}{4(T-x)}
                                              +\frac{1}{4(D-x)}\right),\\
 l&=h x'/D',\qquad q=(D'-x')/(2(D-x)),\\
 J_h(D,x)&=-\frac{1}{hD'}
       \left[-D l' -D q l + \tfrac12 D^2 l'l\right].
\end{split}                                                           \tag{4}
\]
Thus $B_{-h}=-B_h$ and $J_h=o(1/s)$ on each compact disk. Keeping $J_h$ allows continuation of the error bound with a power to spare.

Use $G=\sqrt{t-x}\,s_h(t,x)$ with a lift on the test strip containing the actual mark at $D$ and extending by two turns if needed. Then
\[
          G(D,x)=-P(D,x),\qquad (G_t)_u=x'V(t-x)G .
\]
Integrate in $t$ from $D$ over paths of length $O(s)$ with $|t|\ge1/2$ and angle in a fixed bounded range. As in N171 §1, $M=\sup|G_t|$ bounds $|G|$ by $|P(D,x)|+O(s)M$. Integration horizontally in $u$ and (2) give, after a fixed margin,
\[
             M=o(1)|P(D,x)|/s,\qquad G=-P(D,x)(1+o(1)).
\]
Indeed $\delta=\sup|x'|=o(1)$ and the homogeneous growth rate $O(s\delta)$ is absorbed by (2). The initial term is $\exp(m_D(\mathrm{left})+o(s))$. These estimates hold on the entire strip with both marks, taking the root argument continuously on the rectangle. It has bounded range by (1). Adding the test plane back at $T$ costs only exponentially small relative error. Continuing to the other radial mark with the original square-root weight instead changes the sign up to an exponentially small relative error, since the sum of the two unweighted scattered determinations at fixed $T$ is the regular sine layer. This also follows by going around one extra turn of the weighted strip.

Write $L_1=G_t/G$, $Q=G_u/G$ with $t$ fixed. By the logarithmic derivative on the anchor and by the mixed equation,
\[
 Q=h(D'+x')+q-D'L_1(D)+\int_D^t (L_1)_u,\qquad
                 (L_1)_u+Q L_1=x'V(t-x).                            \tag{5}
\]
Here and below each Cauchy bound in $u$ is on a slightly smaller rectangle with a fixed margin. The estimates give $L_1=O(1/s)$, $Q=hD'+O(1)$, hence with $g=x'V(t-x)/(hD')$,
\[
       L_1=g+O(s^{-2}),\qquad
       Q=hD'+h x'+q+\partial_u\int_D^t g+O(s^{-1}).
\]
Use (5) once more to obtain
\[
 L_1=g-\frac{g_u+(h x'+q+\partial_u\int_D^t g)g}{hD'}+O(s^{-3}).       \tag{6}
\]
All remainder bounds are uniform along the paths. To integrate the correction term one may replace $g$ by $l$, including $g_u$ by $l'$. The differences are $O(s^{-1}|t|^{-2})$, and the absolute integrals of $|t|^{-2}$ are bounded along the radial and fixed-turn paths. Also $\partial_u\int_D^t(g-l)=O(1/s)$ including the lower limit. This replacement costs $O(s^{-2})$ after the outside division by $hD'$. Since $lD'=hx'$, the integrand of the correction numerator becomes
\[
                     l'+(q+l'(t-D))l.
\]
Replacing the final upper endpoint $T$ by zero in this polynomial integral costs another $O(s^{-2})$ after division. This proves (3)–(4), using the exact rational integral of $g$.

## 2. The actual small edges

On the low anchors write $E_j$ for $\sqrt{T_{\rm nb}(j)-x_j}\,U_h(T_{\rm nb}(j),x_j)$ in a chosen analytic determination, replaced by its odd part under the radial mark. This replacement costs only $O(1)$ on horizontal lines since all coordinates there stay small. The even part consists of the unit plane and a regular sine layer, bounded on fixed compact sets including the missing point by the entire squared-range kernel. Formula (3) is unchanged with the indicated error.

On one horizontal segment write $u_0$ for the left end, $u$ for the variable point, $v$ for a variable of integration along it. For an edge $i,j=i+1$, the marked identity at $(x_i(u),x_j(u))$ gives a Volterra relation
\[
 (I+K_{ij}) E_i(u)=\epsilon_{ij} i_{\mathbb C}
             (I+K_{ji}) E_j(u)+O\big(\exp(\mu_0+o(s))\big),            \tag{7}
\]
where $i_{\mathbb C}=\sqrt{-1}$, $\epsilon_{ij}=\pm1$ is constant on this line, $\mu_0=\min(m_A,m_C)(u_0)$, and
\[
\begin{split}
 K_{ij} E_i(u)&=\int_{u_0}^u K_{ij}(u,v)E_i(v)\,dv,\\
 |K_{ij}(u,v)|&\le P_s e^{P_s|u-v|},\\
 K_{ij}(u,v)&=r_{ij}(u)+O(P_s|u-v| e^{P_s|u-v|}),\\
 r_{ij}(u)&= x_i'(u)\left[
 h^2(x_j-T_j)-\frac1{4(x_j-x_i)}+\frac1{4(T_j-x_i)}\right].
\end{split}                                                          \tag{8}
\]
Here $P_s\ge1$ can increase finitely many times, always with $P_s=s^{o(1)}$. The order of the indices specifies the anchor and the direction of integration. In $r_{ji}$ use $T_i$ in place of $T_j$.

To see this, use the exact rectangular equation (6) of N183 along the two specified paths in place of the bent arcs there. The values of the weighted total on either initial leg fix the solution. Decompose it as a sum of the two boundary inputs and the negative corner constant, with each input propagated by the same iterated mixed integral. This is a decomposition of the integral equation, requiring no compatibility of the separate summands at the initial corner. The absolute coefficient integral is $\le s^{o(1)}$ on the whole rectangle by the specified lengths and separations. Ordering one coordinate gives a factorial. Thus the two initial parts of the inputs, the corner, and the even parts of the remaining inputs contribute at most the error in (7). Interchange of the coordinates reverses the sign of the squared weight, while continued radial choices of the odd part differ only by a sign. This gives the factor $\pm i_{\mathbb C}$ in (7), fixed on each continuous line with its chosen paths and square roots. The radial determinations need not agree for adjacent edges.

In the term with $j_0\ge1$ mixed integrals on the $i$ input, fix its innermost $i$ variable at $x_i(v)$. The other $j_0-1$ ordered $i$ variables range from $v$ to $u$, and all $j_0$ opposite variables lie on the path ending at $x_j(u)$. Their absolute integrals, including $|x_i'(v)|$, are bounded by
$P_s^{j_0}|u-v|^{j_0-1}/(j_0-1)!$. The one-integral contribution is
\[
            x_i'(v)\int_{T_j}^{x_j(u)} V(t-x_i(v))\,dt .
\]
It equals $r_{ij}$ at $v=u$, and differs from it by $O(P_s|u-v|)$ by the uniform separation and the Cauchy bounds for $x_i',x_i''$. This proves (8). All paths with their initial parts were fixed for the full horizontal line, so the formula applies coherently up to any $u$ on it.

Each $I+K_{ij}$ has inverse $I+\widetilde K_{ij}$ with the same bounds and coefficient $-r_{ij}$ by ordered integration, since every product of two or more kernels has a factor $|u-v|$. Finite products of these operators add the coefficients and preserve the bounds. Errors of size $\exp(\mu_0+o(s))$ stay of this size. Consequently
\[
  E_m=\epsilon i_{\mathbb C}^{\,m-1}(I+K)E_1+O(\exp(\mu_0+o(s))),
  \qquad r=\sum_{i=1}^{m-1}(r_{i,i+1}-r_{i+1,i})                    \tag{9}
\]
for some sign, where $K$ satisfies (8) with coefficient $r$. This is an exact comparison up to the stated exponentially smaller terms. No assumption on intermediate individual growth was required.

## 3. Cancellation of the first transport correction

Use (3) with $D=A$ on a final smaller rectangle. The contribution to $K E_1$ far to the left of this rectangle is exponentially small relative to $E_1(u)$ by (2) and the bound $\exp(m_A(v)+o(s))$ on the full line from the same Gronwall calculation. On the last fixed-length horizontal portion
\[
           \frac{K E_1(u)}{E_1(u)}=\frac{r(u)}{h A'(u)}
                                       +O(s^{-2+o(1)}).              \tag{10}
\]
Indeed (8) allows replacement by the diagonal value at this cost by integrating $|u-v|P_s e^{-(c_*s-P_s)|u-v|}$. In (3) the prefactor after removing $\exp(hA)$ varies in ratio by $1+O(|u-v|)$ on this piece, up to the stated $O(s^{-2})$ error, by (1), (4) and Cauchy. Integrate $\exp(h(A(v)-A(u)))$ once by parts using $1/(h A'(v))$, whose derivative is $O(1/s)$. This gives (10).

The two actual large-end formulas in (3), (9), (10), upon squaring, imply on a fixed smaller disk of the rectangle
\[
\begin{split}
 L_h={}&h(C+x_m-A-x_1)+\tfrac12\log\frac{C-x_m}{A-x_1}\\
       &+B_h(C,x_m,T_{\rm nb}(m))-B_h(A,x_1,T_{\rm nb}(1))\\
       &+J_h(C,x_m)-J_h(A,x_1)-\frac{r(u)}{h A'(u)}
                    =i_{\mathbb C}\pi N_h/2+O(s^{-2+o(1)}),          \tag{11}
\end{split}
\]
where $N_h$ is an integer congruent to $m-1$ modulo 2. The sign ambiguity in (9) does not affect this parity. More explicitly the exponential of $2L_h$ differs from $(-1)^{m-1}$ by $O(s^{-2+o(1)})$. The value of $N_h$ is constant by continuity on the smaller disk. The logarithm is common to the two signs and is fixed with bounded imaginary part at zero, hence is bounded on each fixed disk by (1). In particular $N_h=O(s)$.

Multiply $L_h-i_{\mathbb C}\pi N_h/2$ by
\[
                         \prod_{j<m}(x_j-x_{j+1}).
\]
This clears all possible meromorphic poles on any fixed disk for large $s$. The result there is bounded by $O_D(s)$ from (1),(4),(8). Apply three circles about the smaller disk of the sign in (11), with outer radius sufficiently large and fixed that the interpolation weight of the outer boundary is below $1/8$ on a compact set containing both smaller disks. Returning to either smaller disk, division by the product loses at most $s^{o(1)}$. Thus there (11) holds for **both** signs with errors $o(1/s)$. Addition cancels the full $r$ term, because it depends on $h$ only through $h^2$, and the two $B$ terms. Both $J$ terms are $o(1/s)$. We get
\[
              \log\frac{C-x_m}{A-x_1}
                  = i_{\mathbb C}\pi(N_h+N_{-h})/2+o(1/s).           \tag{12}
\]
The possible sign of the resulting ratio must be checked. Divide (11) by $s$ and differentiate the limiting holomorphic identity on a smaller disk: $c-a$ is constant. In detail pass first to a subsequence where $N_h/s$ converges, and use (1) and the reciprocal separation to discard every other term. By (12) either $c=a$ or $c=-a$ there along a further subsequence. The latter contradicts the nonzero derivative of $a$. Thus the ratio in (12) is $1+o(1/s)$, so $C-A=o(1)$ because $x_1,x_m=o(1)$. Now all the terms of (11) except the logarithm are $o(1)$, and the exponential of twice the logarithm term tends to one. It follows that $m-1$ is even, as asserted.

The real axisymmetric weight gives the logarithm in (11). The coefficient-one plane gives the high anchors and the same two opposite values $h$ in every equation. A mixed illumination generally changes those anchors. A fixed diagram of germs reached at first contact need not have the holomorphic moving disks or the separated paths in the hypotheses. Even an even-length tie has not been ruled out by this argument. There is no inference from a single high label to the two high ends of this test.
