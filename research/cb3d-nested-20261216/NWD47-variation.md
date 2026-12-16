# NWD47-1. A weighted variation identity on the actual moving edge at every infinite opening

Use N327, N333, N335, NEN45-4 §1, NVC46-2 §1 and NVC46-9 under the following hypotheses. The actual finite one-sheet collar of active degree two has a cleared straight axial access at which one opposite root remains in an ordinary compact set, converging to a regular point of the limiting ordinary profile with independent first and second derivatives. The other is a joint root on the same side, at
\[
  x=e^p,\qquad y=e^{\phi(p)},\qquad
  \phi(p)\to-\infty,\quad \phi(p)-p\to+\infty\qquad(p\to-\infty).
\]
All entire signs, turns and axial regularity are those of the genuine two quadratures on this final interval. In particular $\phi$ is real analytic with $|\phi'|\le C$ by the first paragraph of NVC46-7 before its extra speed assumption. There is no lower bound on any derivative or local oscillation of $\phi$. Folds and all multiplicities are allowed. The genuine signed pair is not identically zero by N323 (nonaffineness of the limiting ordinary profile). NVC46-9 excludes exponential decay of both unit-window anchor oscillations. The real coordinates of the anchor consequently have the graph form
\[
  a(s)\to a_*,\qquad w(s)=\psi(a(s))+O(e^s),\qquad\psi''(a_*)\ne0.       \tag{1}
\]
Here and below $s$ denotes physical log time. This follows exactly as in NVC46-8 §2, including the real-germ qualification from NEN45-4 §1. In fact if the limiting parameter germ is not real in these quadratures then its imaginary part has an isolated finite-order zero, forcing exponential decay by the true profile error. The error in (1) has the same bound in its fixed log derivatives. All fixed derivatives of the two coordinates are bounded on the ray by the strip estimate.

We may use as anchor the genuine signed trace at a fixed small upper axial endpoint $b>0$. Relative to the weighted cosine at $b$ used in N333 this adds only a real-analytic function regular down to $x=0$, since the signed entire term and the weight at $b$ have that regularity. Its constant at zero can be absorbed into the affine choice of coordinates and the $O(x)$ part has the same derivative estimates. Thus (1) and the absence of exponential decay are unchanged. Constant subtractions in an anchor do not subtract constants from the mixed solution.

Take $P=256$, $\epsilon=1/100$, and define
\[
 D(s)=\|a-\mathrm{avg}_{[s,s+1]}a\|_{L^P[s,s+1]}.
\]
Use any centers $r=r_n\to-\infty$ for which
\[
       h=h_n=D(r)\ge c e^{\epsilon r},\qquad
       D(r+t)\le h e^{\epsilon|t|}                                    \tag{2}
\]
on the final half-line below a fixed upper cutoff. In particular $h\to0$. With $\bar a$ the unit mean at $r$, put
\[
 f(t)=\frac{a(r+t)-\bar a}{h},\qquad
 f_2(t)=\frac{w(r+t)-\psi(\bar a)-\psi'(\bar a)(a(r+t)-\bar a)}
                      {\psi''(\bar a)h^2/2}.
\]
Extend the unnormalized inputs by smooth cutoffs above the fixed range as in NVC46-7. Their normalized versions satisfy on unit intervals of index $k$
\[
    \|f_j\|_{P/j}\le C (1+|k|)^j e^{j\epsilon |k|},\qquad f_1=f,\quad j=1,2, \tag{3}
\]
by the overlapping means and the Taylor bound there. We use the exact convolution $\mathcal S$ of NVC46-2, with the sign convention $\mathcal S=-H+\text{logarithmic remainder}$ where $H$ has kernel $1/(\pi(t-s))$ acting on input variable $s$.

**Claim.** Put $g=\mathcal S f$, $\Delta=\mathcal S(f^2)-g^2$. On every fixed compact interval one can write, with continuous functions of bounded variation,
\[
                \Delta=2g B+C,\qquad
 \|B\|_\infty+\|C\|_\infty+
    \int(1+|g|^2)(|dB|+|dC|)\ \longrightarrow\ 0.                    \tag{4}
\]
Also
\[
       f(p-r)-g(t)=o(1)\quad
       \text{uniformly for all }p\text{ on the final ray with }
                          \phi(p)=r+t                               \tag{5}
\]
on these windows. This is a weighted variation statement before passage to a subsequence. The weight in (4) uses the late signed transform, not pointwise control of the late input.

## 1. Rectangles whose two coordinates stay separated

Let $Z$ denote the true mixed pair with the constant choice of phase removed and weight $\sqrt{y-x}$, including its fixed signed entire term. On $0<x<y\le b$ it has
\[
 Z_{xy}=VZ,\qquad V(u,v)=\frac1{4(v-u)^2}-\frac{k^2}{4},\qquad
 Z(x,y)=F(x)-G(y)-\int_0^x\int_y^b V(u,v)Z(u,v)\,dv\,du .             \tag{6}
\]
Here $F$ is the just-chosen vector anchor and $G(y)=\lim_{x\downarrow0}(F(x)-Z(x,y))$. This is N327 (4) for the cosine plus its identical elementary identity for the signed entire term; the sign of $V$ uses the physical axial direction $\pm i$. Differentiable terms at fixed $b$ are included. Normalize each component of $F,G$ with the same affine choices defining $f_j$, and $Z$ with their linear parts only. Then (6) holds componentwise and $F_j(e^{r+t})=f_j(t)$ in the small range.

Write $G_j(t)$ now for the normalized $G_j(e^{r+t})$. We need
\[
  G_1=g+\eta_1,\qquad G_2=\mathcal S f_2+\eta_2,\qquad
           |\eta_j(t)|\le C h^{-j}e^{(r+t)/2}                       \tag{7}
\]
in the small physical range. Indeed the Abel extraction of N333 §1 applied to the signed regular diagonal gives the formula before imposing a zero in NVC46-2 §1:
\[
 Z(x,y)=F(x)+\operatorname{pv}\int_0^\infty
        K'(v) F(x+(y-x)v)\,dv+O(\sqrt y).
\]
The same calculation applies to the signed pair, since the diagonal and $b$-anchor additions are regular. The uniform cosine remainder is $O(y^2)$ there by its two extra endpoint factors. Taking $x\downarrow0$ with $y$ fixed gives (7), by the smoothness at the pole and the integrable tails. Constants in $F$ give exactly the same constants in $G$. The affine coefficients before the divisions by $h^j$ stay bounded. Furthermore (3) holds also for $G_j$ on the range to $b$, by the local Hilbert bound with exponential tails, (7), (2), and the crude $C h^{-j}$ on the outer fixed piece. On that piece use the actual anchor, irrespective of the cutoff used for convolution.

On compact translated windows all fixed derivatives of $\eta_j$ are $O(h^{-j})$, and the first derivative tends to zero faster than $h^3$. Here are details ensuring the error is regular before any substitution of inverse positions. The unnormalized diagonal from N327 has fixed log derivatives $O(u^{-1/2})$, by differentiating the twice-integrated upper Abel formula as in NEN45-1: in the singular Abel term move derivatives to a cutoff input near zero using $v=u+w$, with input derivatives $O(v^{-m-1})$ after $m$ differentiations. The smooth Volterra term differentiated $m$ times uses derivatives of order at most $m-1$ at the lower limit, so induction gives the stated estimate. Apply $(y\partial_y)^m$, $m\ge1$, to (6)'s true regular-axis representation N327 (2), at fixed $x$ and $2x<y$. In the variable $\theta=(u-x)/(y-x)$ the only unbounded contribution before differentiation could be the integrand at $\theta=0$ of size $C/\sqrt{\theta(\theta+x/y)}$. To avoid taking a logarithmic bound there, one can instead fix $x$ and differentiate at the upper endpoint by splitting the original $u$ integral with a smooth cutoff in $u/y$. On $u<3y/4$ the ratio $\sqrt{(y-x)/(y-u)}$ and the cosine have log derivatives of positive order bounded in absolute value by $C_m u/y$ for every positive order, including cutoff derivatives on their support. Thus the remaining integral is bounded by
\[
 C_m \int_x^{3y/4}\frac{u/y}{\sqrt{u(u-x)}}\,du\le C_m .
\]
On $u>y/2$ the linear scaling at the upper endpoint and the diagonal estimates give bounded derivatives for $x<y/4$. These are bounds on derivatives of positive order, with no positivity claim on their signs. Taking $x\downarrow0$ gives all fixed log derivative bounds for $G$ by compactness on each buffered interval. The same bounds for the unnormalized transformed anchor follow directly from the strip and the pole subtraction. The asserted first-derivative smallness in (7) follows by interpolation on buffered intervals, since $e^{r/2}\le C h^{50}$.

In particular on each fixed window, by ordinary interpolation in real intervals using (3) and arbitrarily high fixed derivative bounds, one has
\[
 \|f\|_{C^2}+\|G_1\|_{C^2}+\|g\|_{C^2}
                 +\|G_2\|_{C^2}=O(h^{-1/20}).                       \tag{8}
\]
For example smoothing at radius $h^{1/100}$ with sufficiently many vanishing moments costs at most $h^{-(2+2/P)/100}$ from local norms and gives arbitrarily small remainder using fixed high derivatives. Only the first input and its transform will need (8). Also
\[
               G_2-\mathcal S(f^2)\longrightarrow0
                         \quad\text{locally in } C^1.               \tag{9}
\]
Indeed $f_2-f^2$ on each fixed interval is $O(h)$ times an analytic bounded factor times $f^3$, plus a $C^2$ remainder $O(e^r h^{-2})$, so tends to zero in $C^2$ by (8). In the distant tails use (3) for both inputs against the exponentially decreasing kernel and its derivative, then pass to the limit. Use (7) for the remaining error.

For $t=\phi(p)-r$ in a fixed buffered interval define $d=e^{p-r-t}$, $X=e^{p}$ and $Y=e^{r+t}$. At all the true zeros $Z(X,Y)=0$, write
\[
  f_j(p-r)=G_j(t)+E_j(p),\qquad
  E_j(p)=\int_0^X\int_Y^b V(u,v) Z_j(u,v)\,dv\,du.                  \tag{10}
\]
Here $Z_j$ has the normalization in (6). Uniformly on this inverse set $p\to-\infty$ and $d\to0$, so eventually $d<1/4$. The following bounds do not use a derivative of an inverse:
\[
 \begin{split}
 |E_j(p)|&\le C d^{3/4},\\
 |E'_j(p)|&\le C d^{3/4}\big[1+|f_j(p-r)|\big].                       \tag{11}
 \end{split}
\]
For the first, $|V(u,v)|\le C_b/v^2$ on the rectangle, with integral $\le C_b d$. The $|V|$-weighted integral of $|F_j(u)|+|G_j(v)|$ there is $O(d^{3/4})$. In detail the first costs
$C\int_{-\infty}^{\log d} e^z |f_j(t+z)|\,dz$
and the second $C d\int_0^{\log(b/Y)} e^{-z}|G_j(t+z)|\,dz$, bounded by (3) with room to spare. Apply (6) to each subrectangle and integrate in absolute value. The integrated unknown can be absorbed by $C_b d<1/2$. For fixed $Y>0$ and fixed normalization its finiteness before absorption follows from the bounded anchor and ordinary compact estimates of N327. Therefore the same estimate applies to the entire integral term at every point of this rectangle. In differentiating (10) the two resulting faces have factors $X$ and $Y\phi'(p)$ respectively. Bound $Z_j$ on either face by $|F_j(u)|+|G_j(v)|+C d^{3/4}$. The face at $u=X$ costs $C d(1+|f_j(p-r)|)$ and that at $v=Y$ costs $C d^{3/4}+C d|G_j(t)|$. Substitution of (10) gives (11). Equation (5) of the claim is now immediate from (7) and (11).

## 2. Signed pushes measured in the true earlier variable

For regular $t$ write
\[
 \Sigma H(t)=\sum_{\phi(p)=r+t} \operatorname{sgn}(\phi'(p))H(p).
\]
The mass is one, and all such preimages are on a compact subinterval of the final ray for each $n$ and fixed buffered window. This uses the real endpoint limits and the fixed upper cutoff. The map is analytic and nonconstant, so cuts at its finitely many turns there suffice for each $n$, with no uniform count. For $H$ continuously differentiable on that inverse set, the measure derivative $d(\Sigma H)$ is the push of $H'(p)\,dp$ on the window. This follows by ordinary change of variable with orientation on each monotone interval and cancellation of internal endpoints. The sum extends continuously through all critical levels.

For factors with $|H|\le C d^{3/4}$ the sup of the sum is also small if the integrated derivative pulled back to $p$ is small. To see this without counting inverse images, integrate the absolute sum over the buffered window by ordinary change of variable, obtaining the bound $\int |H(p)||\phi'(p)|dp=o(1)$ since $d\asymp e^{p-r}$ on this set and $\sup(p-r)\to-\infty$. Add the total variation. In particular (11), (10), (3) give
\[
 \|\Sigma E_j\|_\infty+
    \int(1+|g|^2)|d(\Sigma E_j)|=o(1).                              \tag{12}
\]
Indeed $|g(t)|\le C+|f(p-r)|$ at every preimage. The product of the weights with (11) is integrable with vanishing integral by division into unit $p$ cells and (3); the exponential factor $e^{3(p-r)/4}$ dominates the loss of at most $4\epsilon$ in the exponent and polynomial factors. This is the use of the actual two-end identity in the variation estimate.

Set
\[
 \Psi(z)=\frac{\psi(\bar a+h z)-\psi(\bar a)-\psi'(\bar a)h z}
                              {\psi''(\bar a)h^2/2}.
\]
Then $f_2(p-r)=\Psi(f(p-r))+R(p)$ with $|R|+|R'|\le C e^p h^{-2}$ by (1). At every preimage define
\[
     D_2(p)=\Psi(G_1(t)+E_1(p))-\Psi(G_1(t))-\Psi'(G_1(t))E_1(p).
\]
The sums $\Sigma R,\Sigma D_2$ satisfy (12) as well. For $R$ use $e^p h^{-2}\le C e^{r} h^{-2} d$ on this set. For $D_2$ use the integral second-order remainder, whose coefficient is uniformly bounded with $z$ derivative $O(h)$. Thus
\[
 |D_2|\le C |E_1|^2,\qquad
 |D_2'|\le C |E_1||E_1'|+C h |E_1|^2(|G_1'(t)|+|E_1'|)
\]
using the forward upper speed bound and (8). The earlier estimates apply.

The mass-one sum of the real graph identities from (10) gives exactly
\[
 G_2-\Psi(G_1)=\Psi'(G_1)B+\Sigma D_2+\Sigma R-\Sigma E_2,
                     \qquad B=\Sigma E_1 .
\]
Define $C$ in (4) by adding to the last three sums on the right
\[
 [\Psi'(G_1)-2g]B + \Psi(G_1)-g^2+\mathcal S(f^2)-G_2.
\]
The two additive errors tend to zero in $C^1$ by (7)–(9), and the coefficient of $B$ does too. Multiplication by bounded $C^1$ coefficients preserves (12), using the local $L^P$ bound on $g$. This proves (4). No individual earlier position was discarded in (5), and no operator with an imposed constant edge was substituted into (10).
