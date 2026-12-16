# N221. A two-chart exclusion with unrestricted intermediate branching

In the physical single puncture alternative of N119 only the outer high projections will need separate ordinary inverse charts here. Between them we impose no bound on branching, degree or monodromy. Small fixed disks centered at the same positive real height suffice.

## 1. Hypotheses

Let $s\to\infty$, fix $R>32r>0$, and take independent parameters $u,v$ in $D_{24r}=\{|\cdot-R|<24r\}$. Suppose
\[
             (su,x(u)),\qquad (sv,y(v))
\]
are genuine marked high incidences with holomorphic low coordinates nonzero and tending uniformly to zero. At $x(R),y(R)$ assume the scattered derivatives of N203 for both signs, $1/2\le |t|\le Ls$ on both marks, have upper log cost $o(s)$, with $L>4(R+24r+1)$. Take $T_x=-1,T_y=1$. Assume initial paths from $T_x,T_y$ to $x(R),y(R)$ avoiding zero, of lengths $\le s^{o(1)}$. Include each entire corresponding low image in its path set. The two enlarged path sets are at distance at least $s^{-o(1)}$. On the initial $x$ path the tests $\sqrt{T_y-t}\,U_\sigma(T_y,t)$ have upper log cost $o(s)$ on both marks and for both signs, and likewise on the initial $y$ path with $T_x$.

**Claim.** No point $u_0,v_0\to R$ lies on a one-dimensional analytic component of the actual simultaneous equations at $(x(u),y(v))$, with any radial determination.

Count the one-dimensional part with distinct marks and reduced multiplicities, ignoring isolated incidences. Both determinations can be made on the product. Put $h=\sigma ik/2$.

## 2. Expansion in two independent variables

Write $B^x_h(u),J^x_h(u)$ for the terms of N203 (4) with $D=su$, low coordinate $x(u)$, test $T_y$ and derivatives in $u$. Use exchanged expressions for $y(v)$ with $D=sv$, test $T_x$ and derivatives in $v$. Thus on compact disks $B_{-h}^x=-B_h^x$, $B_h^x=o(1), J_h^x=o(1/s)$ and similarly at the other end. Put
\[
 r_{xy}=x'(u)\left[h^2(y(v)-T_y)-\frac1{4(y(v)-x(u))}
                                     +\frac1{4(T_y-x(u))}\right],
 \qquad D_h^x=B_h^x+J_h^x+\frac{r_{xy}}{hs},
\]
and define $r_{yx},D_h^y$ by exchange. The functions
\[
 w_h=v-u+\frac{y-x}{s}
    +\frac1{2hs}\log\frac{sv-y}{su-x}+\frac{D_h^y-D_h^x}{hs}            \tag{1}
\]
are holomorphic on smaller fixed products, using the difference of right-half-plane logs. Uniformly there
\[
 w_h=v-u+O(|v-u|/s)+o(1/s),\qquad
 w_h-w_{-h}=\frac{1}{hs}\log(v/u)+o(s^{-2}).                           \tag{2}
\]
The $r$ terms cancel in the second formula because they depend on $h^2$. The $B$ terms cancel by parity.

Uniformly on $|u-R|,|v-R|\le 5r$, every joint zero has
\[
                            \Im(v-u)=o(1).                           \tag{3}
\]
Where $\Re(hu)$ has a fixed positive lower bound, every such zero satisfies
\[
                w_h=t+O(s^{-3+o(1)}),\qquad
        t=\frac{i\pi N}{2hs}\in\mathbb R,\qquad N\ \text{odd}.        \tag{4}
\]
On these latter portions the scalar equation for that sign has simple roots in $v$, so the one-dimensional joint components have ordinary local graphs. The integer in (4) is locally constant there.

For details take $Z=\sqrt{x-y}U_\sigma(x,y)$ with compatible sign choices. Use the paths of §1 followed, in the first chart, by $x$ along the real parameter to $\Re u$ and then vertically to $u$. Take the analogous path in $v$. The mixed equation $Z_{xy}=(h^2+1/[4(x-y)^2])Z$ gives the rectangular propagation of N203 §2. The $x$ input after its initial path contributes at most
\[
                  \exp\{s(\Re hu)_++o(s)\}.
\]
When $\Re hu$ has a fixed positive lower bound its contribution equals
\[
       \epsilon_x \sqrt{su-x}\,\exp\{h(su+x)+D^x_h\}
                                      (1+O(s^{-2+o(1)})).            \tag{5}
\]
Here $|\epsilon_x|=1$. The $y$ input has the exchanged formula and $\epsilon_y/\epsilon_x=\pm i$, since interchange negates the squared weight and the radial sign for the odd part contributes only a sign. The factors are constant on connected products of growing rectangles with the chosen determinations. All earlier inputs and the corner cost $\exp(o(s))$. The same estimates hold on products with radii up to $21r$.

To check the use of N203, integration from the plane root on a strip in $t$ of length $O(s)$ and the equation $\partial_u G_t=x' V G$ give the bound $\exp\{s(\Re hu)_++o(s)\}$ for the test throughout the chart. Indeed the root value costs $O(\sqrt{s})\exp(s\Re hu+O(1))$, the homogeneous Gronwall cost is $\exp(O(s\sup|x'|))=\exp(o(s))$ on bounded paths, and the signed plane exponent first stays zero on the real segment and then changes monotonically. For the growing endpoint use the last vertical piece with a fixed positive margin in the growth exponent. N203 (3)–(6) apply with derivatives in $u$: equivalently rotate that segment to the horizontal in that proof, leaving the derivative ratios and $J$ unchanged. This gives (5) initially without $r_{xy}/(hs)$. The entire even term at fixed test costs $O(1)$.

In the mixed rectangle the contributions separate by linearity, using N203 (7)–(8) without inverting either operator. In the $x$ input the opposite path now ends at $y(v)$ independent of the integration variable $w$ going up to $u$. The one-integral coefficient is $x'(w)\int_{T_y}^{y(v)} V(t-x(w))\,dt$, with endpoint value $r_{xy}$. All higher terms have an extra factor $|u-w|$ on the last vertical piece. Their sum there is bounded by
\[
              P_s |u-w|\exp(P_s|u-w|),\qquad P_s=s^{o(1)}
\]
after increasing $P_s$, by ordering the $x$ integrals. The same order bounds the change of the first coefficient. Integration with $\exp(hs(w-u))$ gives $r_{xy}/(hs)+O(s^{-2+o(1)})$ relative to the last anchor. The remaining factor of that anchor after removing $\exp(hsw)$ has bounded logarithmic derivative on a smaller growing rectangle by the formulas and Cauchy. Earlier parts separated by a fixed margin cost exponentially less even after the full rectangular bound $\exp(s^{o(1)})$. This establishes (5), including the signs by the same odd part comparison as in N203.

If the imaginary parts in (3) differ by a fixed amount along a subsequence, for at least one sign the larger positive growth strictly dominates both the other input and the initial costs. That is impossible. When the two signed exponents grow, divide (5) and its mate, giving $\exp(2hsw_h)=-1+O(s^{-2+o(1)})$, hence (4). On a disk of radius $O(1/s)$ in $v$ about such a zero, after normalization by the first main term and the change $v\mapsto v+\xi/s$, the scalar function equals $1-\exp(h\xi)+o(1)$ on a fixed small $\xi$ disk by (1),(5). Its derivative is nonzero for large $s$. This uses the scalar equation on the actual mark. We use no converse from a scalar zero to a joint zero.

## 3. A localized analytic trace of the entire low correspondence

For $|u-R|\le4r$ the number of $v$ on the normalized joint set with $|v-R|\le4r$ is $O(s)$, with multiplicities, and likewise on exchanging the variables. Indeed fix the first scalar sign $h=ik/2$. At $v=R-7ir$ its $v$ contribution dominates uniformly by (5), giving a lower log bound $\ge -Cs$ on each mark. The upper log bound is $Cs$ in the $v$ disk of radius $13r$ about that point by the same inputs. Jensen gives the asserted count in the radius $11r$ disk. No vertical components occur. Projection multiplicities of the reduced joint set cost at least that many scalar zeros, as follows by perturbing the base point. The area formula now bounds the areas of **both** projections on this product with multiplicity by $O(s)$.

Choose a smooth real $0\le\chi\le1$ equal to one on $[-r,r]$ and zero outside $(-2r,2r)$. Put
\[
  b=500/r^2,\qquad W(t)=\exp(-b(\log s)t^2),\qquad
  T_h(u)=\sum_{|v-R|<4r}\chi(\Re(v-u)) W(w_h(u,v)),\quad u\in D_r .
\]
By (3) no nonzero term approaches the $v$ cutoff. By (1)–(3) we have $|T_h|\le s^{1+o(1)}$, and on the derivative support of $\chi$ the weight has modulus $\le s^{-400}$. In distributions,
\[
                       \|\bar\partial T_h\|_{L^1(D_r)}\le s^{-390}.
\]
Indeed on regular sheets the bound for each differentiated summand is $Cs^{-400}(1+|dv/du|)$. Use Cauchy–Schwarz and both area bounds. There are no extra point terms at a critical value because the trace is locally bounded and each active compact part of the normalization has only finitely many critical points. One can delete little circles in each relatively compact subdisk and let the radii decrease.

Consequently $T_h$ has a holomorphic approximation $Q_h$ in $D_r$ with $L^1$ error at most $s^{-380}$ and $|Q_h|\le s^{1+o(1)}$ on $D_{3r/4}$. Subtract the Cauchy transform of the distributional derivative extended by zero. The kernel is locally integrable, and the absolute integral of its translate on this bounded disk is uniformly bounded. Use the holomorphic mean bound in the interior. These estimates do not require properness of the whole projection over $D_r$.

## 4. Identify constants on the two sides

Choose $0<\eta\ll r$ fixed so small that $\log 16/\log(r/(2\eta))<1/12$. Let $B_h$ now denote the disk of radius $2\eta$ centered at $R-\sigma 3i\eta$ for $h=\sigma ik/2$. Here (4) holds uniformly. In this disk the complete list with $|t|\le 3r/4$ continues as ordinary graphs, counted on its marks. Indeed $v-u=t+o(1)$ keeps such a branch in the interior of the product along any continued path. A limiting branch exists by compactness and local simplicity. It is still joint by analytic continuation on the one-dimensional component, and the integer cannot change. Conversely any such term anywhere in the disk continues back to its center. All other active terms have $|\Re(v-u)|\ge 2r/3$ and total modulus $\le s^{-100}$ for either weight by (2),(3). The retained terms have $\chi=1$.

Define real constants using these lists
\[
 c_h=\sum_t W(t),\qquad M_h=\sum_t |t|W(t),\qquad M=\max_h M_h .
\]
If the asserted central incidence exists, $M\ge s^{-1-o(1)}$. To see this start on the normalization at $u_0,v_0$ and run conformal Brownian motion until either coordinate leaves $D_{r/2}$. Both clocks can be stopped earlier. Lifts persist by compactness on the marked product and local finite projection, also from a critical start by time change. The exit occurs almost surely since the $u$ projection is planar Brownian motion in its own clock. The imaginary part of $v-u$ is uniformly $o(1)$ before exit by (3). The bracket identity for real and imaginary increments and the maximal inequality imply that $\sup|v-u|=o_{\Pr}(1)$ since the initial difference tends to zero. A projected Brownian path has a fixed positive probability to enter the concentric half of $B_h$ before exiting $D_{r/4}$. Extend it independently if stopped earlier. With probability tending to one no earlier $v$ exit occurs before this smaller $u$ exit. Hence some actual point on that window has $|v-u|=o(1)$, so $t=o(1)$ but $|t|\ge\pi/(ks)$. Its contribution proves the bound.

By (4), on $B_h$
\[
               |T_h-c_h|\le s^{-3+o(1)} M.
\]
Indeed the derivative of $W$ within $O(s^{-3+o(1)})$ of each retained $t$ has modulus at most $C\log s\,|t|W(t)$, using the odd lower cutoff. The $L^1$ approximation and holomorphic mean bound give the same estimate for $Q_h-c_h$ on the concentric radius $\eta$ disk. Apply three circles at this center with radii $\eta,8\eta,r/2$. On the outer disk the bound is $s^{1+o(1)}$, and $M\ge s^{-1-o(1)}$. The choice of $\eta$ gives on **both** $B_h$ and $B_{-h}$
\[
                       |Q_h-c_h|\le s^{-5/2} M.                       \tag{6}
\]
The smallness to be propagated is relative to the larger weighted first moment. Merely propagating an absolute $O(s^{-2})$ bound would lose the smallest lattice shift.

## 5. A signed contribution from every retained shift

Use a sign with $M_h=M$ and work on $B_h$. For each retained term, (2),(4) give uniformly
\[
        v-u=t+o(|t|),\qquad
        w_{-h}=t-\frac{1}{hs}\log(1+t/u)+o(|t|/s).
\]
Since $R>32r$, $\Re\log(1+t/u)$ has the sign of $t$ and magnitude at least $c|t|$. This follows by integrating $\Re(1/(u+q))$ on the real segment from $0$ to $t$. Thus the imaginary parts of $W(w_{-h})$ all have the **same** strict sign, and each has absolute value at least
\[
                      c\frac{\log s}{s}\,t^2 W(t).
\]
Indeed the linear change in the exponent is $-2b(\log s)t(w_{-h}-t)$, whose imaginary part has that magnitude and sign, while the quadratic term and the exponential remainder are $o((\log s)t^2/s)$. Using $|t|\ge\pi/(ks)$ and adding the discarded tail gives throughout $B_h$
\[
                   |\Im T_{-h}|\ge c'\frac{\log s}{s^2} M .
\]
This contradicts (6) for the opposite sign after integration on the disk, since $c_{-h}$ is real and the $L^1$ approximation error is negligible. This proves the claim.

The integer parity comes from interchange of the weighted meridional coordinates. The logarithm producing the common strict sign comes from the three-dimensional radial weight. Both growth formulas in (5) use the true scalar plane anchors and the actual even remainder; they would require new terms under mixed illumination. The argument removes the need for a common inverse chart of the intermediate relation. It still needs access to the two high charts in the same incidence with the path and cost conditions of §1. None of those conditions has here been inferred from the original real walls.
