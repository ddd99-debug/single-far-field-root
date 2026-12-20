# Does the full complex column of one prescribed plane determine all legal three-dimensional sound-soft materials?

## The first scale gap in the tilted pressure comparison

Here (42) of [tilted-integrated.md](tilted-integrated.md) is the necessary amplification to be confronted. One attempt after (34) is to retain **all** higher pressures by ordering them and taking a Hermitian part. This could bypass the dependence on (21). The following countertest uses the exact free propagation involved, disjoint transverse footprints, resonant Dirichlet rooms and two phases per room. It tests an operator estimate. The rooms are not physical obstacles and we do not assign their excitations to the original incident wave.

### 1. Why order might help

Use $k=1$. In one propagating transverse Fourier mode the plane propagation across height $h$ has factor $e^{ish}$, $s=\sqrt{1-|\xi|^2}$. For scalars $a_j$ on ordered planes $z_j$ the one-way model satisfies
\[
 \Re\sum_i\bar a_i\left(a_i+\sum_{j>i}e^{is(z_j-z_i)}a_j\right)
     =\frac12\sum_i|a_i|^2+
                   \frac12\left|\sum_j e^{is z_j}a_j\right|^2 .      \tag{296}
\]
This holds for distinct transverse profiles by Plancherel on a fixed propagating band. There is no loss with the number of levels. A tilted support separates the pressure from a cone above, but a point far enough below it may have arbitrarily many levels above it.

Test this idea with the one-sided sampling needed to access the dark interior. Write a point as $(x,z)$, $x\in\mathbb R^2$, positive $z$ **outward**, so the local normal incident reference is $e^{-iz}$. Let $\eta\in C_c^\infty((0,\infty))$ be real nonnegative of integral one, including any fixed dilation and translation keeping positive support. Let $\beta_j$ be the upper conormal of a Dirichlet eigenfunction on a horizontal room. Put
\[
 \begin{split}
 B(x,z)&=\sum_j\int_{\mathbb R^2}
       G(x-y,z-z_j)\beta_j(y)\,dy,\qquad G(X)=\frac{e^{i|X|}}{4\pi |X|},\\
 Q(\beta)&=\Re\sum_i\int_{\mathbb R^2}\overline{\beta_i(x)}
              \frac{2}{i}\int \eta(t)e^{-it} B(x,z_i-t)\,dt\,dx .  \tag{297}
 \end{split}
\]
Here the $i$ in complex factors denotes the imaginary unit, independently of layer indices. The sign fixes the diagonal response at normal incidence to $+1$. This is the true outgoing kernel including the evanescent branch. The factor $e^{-it}$ removes the reference phase. For a physical pair $B=-F^s$ would have to equal $p$ throughout the material envelope. We impose no such closure on the test conormals.

**Claim.** For every prescribed upper width $\pi+\delta$, $\delta>0$, and every such sampler, the infimum of $Q(\beta)/\sum_j\|\beta_j\|_2^2$ over the arrays below is $-\infty$. Adding a uniformly bounded diagonal term does not help. The room widths are between $\pi$ and $\pi+\delta$, the footprints disjoint, and in every room the real and imaginary components are orthogonal with equal mass in the first vertical mode. Their fraction of transverse Dirichlet energy can be arbitrarily small. One can impose an arbitrarily large lower gap between successive sampling planes.

### 2. Exact resonant rooms

Take $0<p_1<1/4$ so small that $s_0=\sqrt{1-p_1^2}$ satisfies
\[
        \pi/s_0<\pi+\delta,\qquad 0<(1-s_0)\max\operatorname{supp}\eta<\pi.
\]
Then $m(s)=\int\eta(t)e^{-i(1-s)t}\,dt$ satisfies $\Im m(s_0)<0$. Fix the plane count $n$ for the moment. For integers $b\ge2$ put
\[
 L=b\pi/p_1,\qquad h_L=\pi(1-p_1^2-\pi^2/L^2)^{-1/2}.
\]
For large $b$, $h_L\in(\pi,\pi+\delta)$. On $(0,L)^2$ take the normalized Dirichlet modes
\[
 f_L=(2/L)\sin(p_1 x_1)\sin(\pi x_2/L),\qquad
 g_L=(2/L)\sin(\pi x_1/L)\sin(p_1 x_2),\qquad q_L=(f_L+i g_L)/\sqrt2 .
\]
Extend by zero. Take $D=L^{3/2}+O(1)$ with $e^{iD/s_0}=i$ exactly. For $j=0,\ldots,n-1$ put
\[
 z_j=jD,\qquad x_j=-jD(p_1/s_0)e_1,\quad
 \beta_j(x)=a_j q_L(x-x_j),\qquad |a_j|=1 .
\]
The open room is $(x_j+(0,L)^2)\times (z_j-h_L,z_j)$. Its Dirichlet solution
\[
       w_j(x,z)=-(h_L/\pi)\,\beta_j(x)\sin(\pi(z-z_j+h_L)/h_L)
\]
has exactly the stated upper derivative and eigenvalue one since
$p_1^2+\pi^2/L^2+\pi^2/h_L^2=1$. Orthogonality is preserved by multiplication by $a_j$. The transverse energy fraction is $p_1^2+\pi^2/L^2$. Every vertical line meets at most one room. For a finite array the angular footprints are likewise disjoint from a sufficiently distant viewpoint down the negative vertical axis. The rooms are still planar auxiliary objects.

### 3. Exact off-diagonal limit

Use the unitary two-dimensional Fourier transform with phase $-ix\cdot\xi$. Convolution by $G(\cdot,z)$ has multiplier
\[
                 \frac{i}{2s}e^{is|z|},\qquad
                 s=\sqrt{1-|\xi|^2},\quad \Im s\ge0 ,
\]
with the nonnegative real root in the propagating region. For example first use $1+i\varepsilon$ for the frequency, solve the transformed one-dimensional equation with derivative jump $-1$ and decay at both ends, and take the boundary value. At fixed apertures convergence follows by local integrability of $1/|s|$ and the Fourier bounds below, as well as directly in the spatial pairing.

For $j-i=l>0$ the coefficient of $\bar a_i a_j$ before the real part is
\[
   \int |\widehat q_L(\xi)|^2 \frac{m(s)}{s}
                          e^{ilD(s+p_1\xi_1/s_0)}\,d\xi .            \tag{298}
\]
For the reversed pair use $m(-s)$ and change the sign of the linear part in the exponent. These identities hold for $D>\max\operatorname{supp}\eta$. On the diagonal use $m(s)/s$ with no propagation factor. Even for $s$ imaginary, in the reverse direction the product $e^{ilDs}m(-s)$ has modulus at most one by the same separation. Thus the modulus of every multiplier is at most $1/|s|$.

The four frequency packets of $q_L$ are centered at $\pm p_1 e_1,\pm p_1 e_2$, each of limiting squared norm $1/4$. Indeed each fast sine splits into two translated constant-window transforms multiplied transversely by the scaled frequency-one sine transform. After centering, at $\xi=\xi_*+\lambda/L$ with measure $d\lambda$, each packet has a fixed profile up to unit phases and the Jacobian. Their inner products with any bounded multiplier tend to zero for distinct centers by tail truncation in the rescaled variables. The same conclusion holds with the above multiplier bound. To check the circle $|\xi|=1$, each normalized one-dimensional factor centered at $a=0,\pm p_1$ has squared transform bounded by
\[
                          C L(1+L|\xi_i-a|)^{-2},
\]
by scaling and one integration by parts. On $|\xi|\le2$ with $|\xi_i|\ge1/2$ this is $O(1/L)$. For fixed other coordinate the integral of $1/|s|$ over $1/2\le|\xi_i|\le2$ is uniformly bounded by the substitution $\xi_i^2$. The other factor has bounded total squared norm. Outside $|\xi|\le2$ the multiplier is bounded and only tails remain. This justifies removal of every region outside the four packets in the iterated limit $L\to\infty$ and then rescaled packet radius tending to infinity.

The phase in (298) is stationary only at $p_1 e_1$ among these centers. At this center its value before the factor $lD$ is $1/s_0$, and on each fixed rescaled disk the quadratic error after multiplication is $O_n(D/L^2)=o(1)$. At each of the other three centers the linear term in $\lambda$ has frequency of size comparable with $D/L\to\infty$, with the same vanishing quadratic remainder. Use the Riemann–Lebesgue lemma on the truncated squared profiles. For the reverse pairing the unique stationary center is $-p_1 e_1$, with the same phase value. Consequently, writing $\lambda_0=i$,
\[
 \lim_{b\to\infty} Q(\beta)
 =\Re\left[\frac{n m(s_0)}{s_0}
    +\frac1{4s_0}\sum_{j>i}
       \bar a_i a_j
           \left(m(s_0)\lambda_0^{j-i}
                  +\overline{m(-s_0)}\,\bar\lambda_0^{j-i}\right)\right].
                                                                    \tag{299}
\]
Conjugation of the reverse term is permitted **inside the real part**.

### 4. Lost sign and effect of the exact envelope identity

Take $a_j=\lambda_0^{-j}\exp(-2\pi i j/n)$. The first ordered sum divided by $n^2$, without its multiplier, tends to
\[
           \int_0^1(1-t)e^{-2\pi i t}\,dt=-i/(2\pi).
\]
For the second the additional factor is $(-1)^{j-i}$, giving $O(n)$ before division by summing the geometric series and its first partial sums. The diagonal costs $O(n)$. Thus
\[
     \lim_{n\to\infty}\lim_{b\to\infty} Q(\beta)/n^2
                         =\frac{\Im m(s_0)}{8\pi s_0}<0 .
\]
The denominator in the claim is $n$. The stated failure follows, with finite choices at every prescribed loss. For small $1-s_0$ the leading phase error is
$-(1-s_0)\int t\eta(t)\,dt$ in $\Im m(s_0)$. Smallness of that error independently of $n$ does not restore (296).

There is an important limit on this test. If the total outgoing layer were constrained to equal the unit plane in all sampled columns, then (297) could be computed on the right using that plane. The tangential integral of either rectangular mode vanishes when $b$ is even. Along that subsequence the required value of $Q$ would be **zero** whereas (299) gives strictly negative values for all sufficiently large $n$ and then sufficiently large even $b$. These arrays therefore fail the actual matching equation already in this scalar measurement. The countertest blocks a uniform positivity proof based only on ordered signs, small transverse energy, exact resonance and disjoint projections. It gives no obstruction to estimates exploiting the entire physical matching condition in a further way. In particular it does not exhibit a legal obstacle with the local amplification of (42).
