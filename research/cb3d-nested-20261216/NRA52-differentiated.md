# NRA52-1. A differentiated pressure comparison on two distinct limiting angular windows

Use NNT42, N420, N424 and the subsequential scalings of N426, NEE51-7 to NEE51-9. This concerns actual active zeros at a steep record of the single prescribed plane wave. Let $p=14/3$, $r_j,U_j$ as in N424. For a finite list of fixed angles $\alpha$, take remote profiles $F_\alpha(z)$ for the same signed entry with one chosen anchor determination per window on $\Re z>1$. In particular $|F_\alpha(z)|\le(\Re z)^{-p}$. Put
\[
 f_\alpha(s)=F_\alpha(e^s),\qquad
 M_\alpha=\sup_{s>0}e^{ps}|f_\alpha(s)| .
\]
Only real $s$ occurs in these definitions. Nonvanishing of $F_\alpha$ as a holomorphic function implies $M_\alpha>0$.

Suppose a genuine limiting active step between **different** fixed angles $\alpha,\beta$ has real slope $\Lambda>1$, in the sense that for each $z$ with $\Re z>1$ the window $\alpha e^{-r_j z}$ has an active output $\beta e^{-r_j(\Lambda z+o(1))}$. Write $l=\log\Lambda$. There is a fixed $\omega\in\{i,-i\}$ and an error $E$ on $s>0$ such that
\[
 f_\alpha(s)-\omega f_\beta(s+l)=E(s),\qquad
 |E'(s)|\le \frac{37}{38}\max(M_\alpha,e^{-pl}M_\beta)e^{-ps}.       \tag{1}
\]
Each profile is zero if and only if the other is zero. The derivative estimate uses physical movement of both endpoints. It is uniform in the angles, slopes and relative sizes of the physical images **after the limiting passage**.

## 1. Actual profile identity

Use the two radial paths at angles $\alpha,\beta$ with initial points on the same remote circle as N424. These are disjoint and the starting points are separated. N420 applies with zero bend here. Indeed its angular separation is now fixed, the radial ratios and the estimate there for $\Re(c/w_x)$ hold with zero bend, and the compact initial pieces have fixed mutual separation. The parts of the paths with $1-|X|$ small remain separated from the opposite start, and their disk distances from the opposite terminal point tend uniformly to one in pseudohyperbolic metric. Thus N420 gives the same weighted kernel tail and passage to the leading hypergeometric term. In particular no $h^2$ term is being dropped before this limit.

Apply the NAP36-2 Riemann formula at $X=\alpha e^{-r_j e^s}$ and $Y=\beta e^{-r_j e^{s+l}}$. The normalized physical values there tend to zero. This follows by normality from N424 (2) on compact product neighborhoods, since the actual root positions converge in these coordinates and their actual prescribed values have bounded modulus before normalization, by NNT42 (1). Use the same determinations on simply connected exhaustions as in N426. On the first leg the anchor limit on fixed radial windows is $f_\alpha(v)$ up to a fixed sign. Changing a fixed remote test to the initial point on the other ray changes the limit only by a sign, by the anchor comparison N426 §1. On the second leg the input is $f_\beta(v+l)$ times a factor differing from the first by $\pm i$. This is because exchanging variables preserves the cosine up to sign and negates the square of the weight. All these comparison factors remain fixed along the positive real parameter intervals by continuation, after a subsequence for the finitely many choices. The cutoff and corner terms disappear by N424. The surviving terms have the form
\[
 f_\alpha+D_\alpha=\omega\big(f_\beta(\cdot+l)+D_\beta\big),\qquad
 D_\alpha(s)=\int_s^\infty k_\alpha(s,v)f_\alpha(v)\,dv,\quad
 D_\beta(s)=\int_s^\infty k_\beta(s,v)f_\beta(v+l)\,dv.               \tag{2}
\]
The sign in each correction corresponds to measuring the kernel derivative in the backwards direction.

To describe these kernels set
\[
 X_j(z)=\psi(\alpha e^{-r_j z}),\quad Y_j(z)=\psi(\beta e^{-r_j\Lambda z}),
 \qquad d_j=X_j(1)-Y_j(1).
\]
Subtract $Y_j(1)$ and divide by $d_j$ in both charts. On the right half-plane the limits are holomorphic and, for each chart, univalent or constant. Indeed the charts are eventually univalent and holomorphic on compact exhaustions and their ranges there are disjoint. The scaled derivatives at 1 are bounded by Koebe's covering estimate using the excluded other center; local distortion on a chain of disks gives normality, followed by the ordinary univalence alternative. The limiting ranges remain disjoint by Hurwitz applied to their difference, which is 1 at $(1,1)$. For example, restriction to complex line segments from $(1,1)$ suffices here. Denote the limits evaluated at $e^s$ by $x(s),y(s)$, respectively. For $v\ge s$ put
\[
 g=\frac{x(v)-y(s)}{x(s)-y(s)},\quad t=1-g,\quad
 a_v=\frac{x'(v)}{x(v)-y(s)},\quad
 B(g)=F_0(1-g),\quad V(g)=g B'(g),\quad W(g)=g V'(g)
\]
where $F_0$ is the NAP36-2 hypergeometric factor. Then
\[
 k_\alpha(s,v)=a_v V(g),\qquad k_\alpha(s,s)=-a_s/4.                \tag{3}
\]
Interchange $x,y$ for $k_\beta$. In fact $1-\theta$ of N420 converges to $g$ on each bounded window with derivatives in $v$, since the additional remote ratio involving the initial anchor tends to 1. The physical displacement on a fixed window tends to zero by area and distortion as in N420. If $x$ is constant the first kernel is zero. Otherwise $t\ne0$ for $v>s$ and $g\ne0$ everywhere, so all continuations and their convergence follow from the regular germ and the hypergeometric equation on every compact path. In this passage $\tau=v-s$ is the limit of the backwards variable of N420 on finite windows; their differentials also converge. The exponent 4 tail bound there, N424 and $p>4$ justify (2) on the full half-lines. Signs can be selected simultaneously for any fixed finite family of these edges.

## 2. Koebe estimates on the limiting charts

A dot or prime on $x,y$ denotes the derivative in the real logarithmic variable. Disjointness and the Koebe quarter theorem give
\[
 |a_v|+|b_v|\le 2,\qquad b_v=\frac{y'(s)}{x(v)-y(s)}.                \tag{4}
\]
Indeed the two image disks about $x(v),y(s)$ of radii $|x'(v)|/2,|y'(s)|/2$ are disjoint. These radii use the conformal radii $2e^v,2e^s$ in the right half-plane. The statement includes a constant chart, in which case the other omits its value.

For a nonconstant first chart, write $u=v-s>0$ and $d(u)=1-e^{-2u}$. Then
\[
 \left|\frac{x'(v)}{x(v)-x(s)}\right|\le\frac2{d(u)},\qquad
 \Re\frac{x'(v)}{x(v)-x(s)}
                      \ge\frac{2}{e^{2u}-1}-\frac73.               \tag{5}
\]
To see this, precompose the first univalent chart by $e^v(1-w)/(1+w)$ so $w=\tanh(u/2)$ corresponds to $e^s$. For its normalized univalent reciprocal $G(w)=1/w+c_0+\cdots$ as in N420 §1, the ratio is $G(w)/2$. The growth lower bound $w/(1+w)^2$ for normalized univalent functions gives the first inequality. For clarity this lower bound follows by the standard distortion derivative estimate on the inverse image of a radial segment to the closest point of the image circle. The constant $|c_0|\le 2$ by the second coefficient estimate. At $w\le .9$, N420 (4) gives $\Re G/2\ge1/(2w)-1-.65$, and $2/(e^{2u}-1)=(1-w)^2/(2w)$. For $w\ge .9$, N420 (3) gives $\Re G/2\ge-1-1/w$, also sufficient.

Since $t(v)=(x(s)-x(v))/(x(s)-y(s))$ at fixed $s$, (5) yields for $0<r<u$
\[
 \frac{|t(s+r)|}{|t(s+u)|}
              \le e^{(7/3)(u-r)}\,\frac{d(r)}{d(u)}.                \tag{6}
\]
In particular this controls the ratio when the path has turned, without any assertion about a principal branch of the hypergeometric function.

## 3. Two Laplace bounds including a first variation

Fix $s$, and suppress the fixed parameter in the notation. N420 (6) and the hypergeometric equation give
\[
 V=-\frac B4+\frac1{4t(s+u)}\int_0^u t(s+r)a_{s+r}V(r)\,dr,\qquad
 W=\frac{g}{t}(V+B/4).                                             \tag{7}
\]
Here $B(0)=1$ in the path parameter and $B'_u=a_{s+u} V$. All quotients start at their regular germs. Using (4),(6) in the first identity, put $A=\int_0^\infty e^{-pu}|V(u)|\,du$. On truncated intervals the integral inequality gives
\[
 A\le\frac1{4p}+\frac12\left(\frac1p+\frac1{p-7/3}\right)A,
 \qquad A\le\frac3{38},                                             \tag{8}
\]
where the final bound passes by monotone convergence. For the second identity use $|a_{s+u}g/t|\le2/d(u)$ by (5), obtaining
\[
 |a_{s+u}W|\le \frac{1}{d(u)^2}
          \int_0^u e^{(7/3)(u-r)} d(r)|V(r)|\,dr.
\]
Write $A_m=\int_0^\infty e^{-(p+2m)u}|V(u)|\,du$. Expanding $d(u)^{-2}$ in a nonnegative series and integrating yields
\[
 \int_0^\infty e^{-pu}|a_{s+u}W|\,du
 \le \sum_{m\ge0}\frac{m+1}{p-7/3+2m}(A_m-A_{m+1})\le A/2,           \tag{9}
\]
since $p-7/3\ge2$. In particular the coefficient of the variation of the actual Riemann argument is controlled even near the starting endpoint.

At fixed $v$ the exact variation is
\[
 \partial_s k_\alpha
    =a_v b_v V + a_v(-b_v-a_s+b_s)W .
\]
This follows by differentiating the continued analytic germs in (3). By (4), $|a_v b_v|\le1$ and $|-b_v-a_s+b_s|\le4$. Thus (8),(9) give
\[
 \int_s^\infty e^{-p(v-s)}|\partial_s k_\alpha|\,dv\le3A\le9/38.
\]
The same holds on the other leg. The lower-end derivative terms cost at most $1/2$ together by (3),(4). Hence (2) gives (1) with constant $1/2+18/38=37/38$. Differentiation is valid in the distributional sense by Fubini on compact $s$ intervals using the absolute bounds, and then pointwise by holomorphicity of the left side. If one profile is zero, (2) forces the weighted supremum of the other on the indicated real ray to be at most $2A$ times itself by (3),(4),(8). This vanishes since $2A<1$, and the holomorphic identity theorem gives the claim on the entire profile.

This comparison uses only the two accesses of an actual limiting edge. It does not assert pointwise contraction in (2). In particular the single-edge construction of NEE51-7 is compatible with it.