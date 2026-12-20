# The incoming plane cannot feed a bounded parabolic scale at the back pole

Author derivation for the positive radial half-turn question, using the estimates of [polar.md](polar.md). All fields below come from the one incident plane. A free evolution in two transverse variables appears as a distributional limit of the actual three-dimensional exterior solution. It is never imposed as a model for any one geometry.

## 1. Result and strategy

Keep the original legal smooth three-dimensional sound-soft materials, the single fixed coefficient-one unit-direction plane at the prescribed positive frequency, the Sommerfeld outgoing condition and equality of complete complex far fields. Assume the radial half-turn geometry of §1 of polar.md, including transversality, with any number of seams. In lengths multiplied by $k$ let $L$ denote the maximum radius and $W$ the maximum absolute difference of paired radii. Put $\epsilon=1-\pi^2/W^2>0$.

**Claim.** On every sequence of such exact matches with $\epsilon\to0$ one has
\[
                                L\epsilon\longrightarrow\infty .    \tag{B1}
\]
Thus for each $K<\infty$ there is an $\epsilon_K>0$ such that no match satisfies $0<\epsilon\le\epsilon_K$ and $L\epsilon\le K$. In particular the $L^{-1}$ term in (P1) cannot be attained up to a fixed factor as $W\downarrow\pi$. No positive lower volume fraction is required.

Here is the mechanism. A radius of order $\epsilon^{-1}$ and angle of order $\sqrt\epsilon$ allow transverse compactness at scale $\epsilon^{-1/2}$. The radial room thickness remains bounded in physical coordinates. The demodulated outer pressure in the limit consists of countably many layers with disjoint angular supports and square-summable transverse gradient costs after an explicit phase correction. At each layer the whole angular support must become a persistent shadow of the incident plane, because the real obstacle fills its rays to the origin. Unitarity and the two-dimensional support inequality force a first layer. At that layer the incident column would have to jump by a nonzero constant on its support. Its modulus cannot have the required Sobolev regularity.

## 2. Input estimates and the physical field

Suppose to the contrary that $R=\epsilon^{-1}\to\infty$ and $L\le K R$, with $K\ge1$ fixed. In this note $R$ denotes the scale and $\mathscr R$ the half-turn. Adopt the normalized coordinates of polar.md, including $p=e^{iz}$. Write $O=A\cup B$, $Q=B\setminus\bar A$ and $\Sigma=\partial B\cap G_A$. We suppress the sequence index. As there, $Z$ is the common exterior total extended by zero in $O$, $w=U_A|_Q$ is extended by zero, and
\[
  (\Delta+1)Z=\beta=(q_B\,dS)|_\Sigma+
                              \mathscr R_*((q_B\,dS)|_\Sigma).
\]
The density $q_B$ is the true derivative out of $B$. In particular $(\Delta+1)w$ has density $-q_B$ on the upper face and a further term on the lower face.

We use (P1)–(P5), (P8) and the conclusion of §§6–7 of polar.md. They give, with $d\omega$ unit spherical area,
\[
 \begin{gathered}
 c R\le L\le K R,\quad W\le4,\quad |O|\le C_K R^2,\qquad
 N=\int r^3|w|^2\,dr\,d\omega\in(0,C_K R^2],\\
 D=\int r|\nabla_\omega w|^2\,dr\,d\omega\le C N/R,\qquad
 \int e_v^2\,d\omega\le N/R,\quad
 e_v^2=\int \big(|v_r|^2-\lambda |v|^2\big)\,dr,\quad
 v=r^{3/2}w,\quad\lambda=\pi^2/W^2 .                               \tag{B2}
 \end{gathered}
\]
Each $e_v^2\ge0$ by radial Poincaré. A fixed positive fraction of $N$ lies in
\[
                 \omega_3<0,\quad
           \sqrt R|\omega_\perp|\le C_0,\qquad r\ge c_0 R           \tag{B3}
\]
for numerical $c_0,C_0>0$. Here and below one may decrease $c_0$.

We need a bound for $F^s=Z-p$ even outside the housing. For each fixed $T>K$,
\[
                     \|F^s\|_{H^1(B_{TR})}^2\le C_{K,T}R^2 .       \tag{B4}
\]
Indeed in the second multiplier of §4 of polar.md replace $\max(r,L)$ by $\max(r,TR)$. The divergence controls exactly $|\nabla F^s|^2+|F^s|^2$ for $r<TR$, and the discarded outer and wall terms have the same nonnegative signs. The wall amplitude is now $1+i(TR-z)$. In (P10) for the second multiplier all bounds scale by at most $C TR/L$, bounded for fixed $K,T$ by (B2). The summation giving (P17) bounds the pressure pairing in absolute value by $C_{K,T}\sqrt{\epsilon N L^3}$ since $|A|/L^3\le C\epsilon$. This is $O_{K,T}(R^2)$. The full positive bulk in that multiplier proves (B4).

## 3. Free propagation above the material

Use coordinates $x_\perp=\sqrt R\, y$, $z=-Rs$ with $y\in\mathbb R^2$, $s>0$. Put
\[
    f_R(s,y)=e^{iRs}F^s(\sqrt R\,y,-Rs).
\]
Then $1+f_R$ is the demodulated zero-extended total. For every fixed bounded interval of $s>0$, (B4) and $dx=R^2dy\,ds$ give a local weak $L^2$ subsequential limit $f$, with
\[
                  f\in L^2_{\rm loc}((0,\infty);L^2(\mathbb R^2)).
\]
For the global transverse norm exhaust the $y$ plane after passage to the limit. Every fixed transverse disk and bounded $s$ interval eventually fit in the same $B_{TR}$ if $T$ exceeds the upper endpoint of that interval and $K$. Use a diagonal subsequence. The exact equation before taking limits is
\[
    (\Delta_y-2i\partial_s+R^{-1}\partial_s^2) f_R=\gamma_R,\qquad
  \langle\gamma_R,\Phi\rangle
       = R^{-1}\int e^{-iz}\Phi(-z/R,x_\perp/\sqrt R)\,d\beta(x) .   \tag{B5}
\]
Test pairings are bilinear. In particular $R^{-1}\partial_s^2 f_R\to0$ distributionally.

The initial condition at large $s$ is
\[
                        f=0\quad\text{for }s>K+3 .                 \tag{B6}
\]
Indeed $F^s$ there is outgoing. Represent it by its Cauchy data on a sphere of radius between $(K+1)R$ and $(K+2)R$ where the integrated squared norms of both densities are $O_K(R)$ by (B4) and averaging. Their $L^1$ norms are $O_K(R^{3/2})$. For a source point $x'$ on this sphere the demodulated kernel phase is
$|(\sqrt R\,y,-Rs)-x'|+Rs$.
Its $s$ derivative is at least $R$ on the test region and all higher derivatives are $O(R)$ on fixed compact sets there. After the exponential is removed the kernel and its physical source-normal derivative are $O(R^{-1})$, with the same bound for any fixed number of $s$ derivatives. Integration by parts in $s$ against a smooth compactly supported test makes the outgoing contribution tend to zero. This step uses the actual radiation condition and upstream location. The nonzero constant in $1+f_R$ is fixed by the prescribed incident plane.

## 4. Concentration on disjoint layers

Fix $s_0$ with $0<s_0<c_0/4$. In the backward hemisphere introduce
\[
 q=\sqrt R\,\omega_\perp,\quad \vartheta_R(q)=\sqrt{1-|q|^2/R},
 \qquad \sigma=r/R,\qquad
          s=\sigma\vartheta_R,\quad y=\sigma q,\quad
              d\omega=\frac{dq}{R\vartheta_R}.
\]
Choose $0\le\chi\le1$ smooth and supported in $s_0/4<\sigma<K+2$, equal to one on $[s_0/2,K+1]$. Choose a smooth angular cutoff $\zeta_R(q)$ equal to one on $|q|<\sqrt R/2$, supported in $|q|<3\sqrt R/4$ with derivatives of order one bounded by $C/\sqrt R$. Define on all of $\mathbb R^2$ by zero extension
\[
 \begin{gathered}
 \alpha_R=\sqrt N/R,\qquad
 Y_R(r,q)=\alpha_R^{-1}\chi(\sigma)\zeta_R(q)w(r\omega(q)),\\
 m_R(q)=\|Y_R(\cdot,q)\|_{L^2(dr)},\qquad
 d_R(q)=\|\sigma Y_R(\cdot,q)\|_{L^2(dr)},\qquad
 G_R(q)=\int e^{ir}Y_R(r,q)\,dr .
 \end{gathered}
\]
Take a further subsequence with $\alpha_R\to\alpha\in[0,C_K]$. No positive lower bound for this limit will be needed.

The functions $Y_R$ are bounded in $H^1_q(L^2(dr))$. Indeed $r\asymp R$ on the cutoff and $\int |w|^2 dr\,dq\le C N/R^2$ there. The angular derivative in $q$ costs $O(R^{-1/2})$ times the unit sphere gradient, so its squared integral is bounded by $C D/R\le C N/R^2$ before normalization. Angular cutoff derivatives are harmless. The radial supports of $Y_R$ and its first angular derivatives have length at most four on almost every ray, by the single interval and zero extension. Hence $m_R,d_R,G_R$ are bounded in $H^1(\mathbb R^2)$ by the norm derivative inequality and Cauchy–Schwarz. In $G_R$ we have deliberately used $e^{ir}$, which has zero derivative at fixed $r$ in $q$.

Pass to strong $L^2_{\rm loc}$ and almost everywhere limits $m,d,G$. Then
\[
    \mathcal D=\{q:m(q)>0\},\quad 0<|\mathcal D|<\infty,\quad
           \mathcal D\cap(-\mathcal D)=\varnothing\ \text{a.e.},
                   \qquad |G|\le 2m .                               \tag{B7}
\]
Indeed (B3) gives a uniform lower bound for $\int_{|q|\le C_0}m_R^2\,dq$. A ray meeting the radial cutoff has $b\ge s_0 R/4$, so the $q$-area of $\{m_R>0\}$ is bounded by $C R |B|/R^3\le C$ using the star volume. Fatou gives the upper bound, and the two open room direction sets at $q,-q$ are disjoint. Here and in subsequent local estimates constants may depend on $K,s_0$.

For almost every $q\in\mathcal D$ we have
\[
          \frac{b(\omega(q))}{R}\longrightarrow S(q)=d(q)/m(q)
                               \in [s_0/4,K].
\]
In fact the difference between $d_R$ and $(b/R)m_R$ is bounded by $4m_R/R$ on each ray. Also $\{q\in\mathcal D:S(q)>s_0\}$ has positive measure. For example on the set in (B3), any contributing interval has $b\ge c_0R$; the $L^2$ mass of $m_R$ on those directions within the fixed disk stays bounded below. On the part where $m=0$ it tends to zero by strong convergence, and on the part where $S\le s_0$ the indicator of $b\ge c_0 R$ tends to zero almost everywhere. This proves the assertion.

**Discreteness.** For any Borel set $I\subset\mathbb R$,
\[
                 m\,\mathbf1_{\{S\in I\}},\qquad
                 G\,\mathbf1_{\{S\in I\}}
               \quad\text{belong to } H^1(\mathbb R^2).            \tag{B8}
\]
Set the products to zero off $\mathcal D$. To prove this, insert a smooth function $\varphi(\sigma)$ of modulus at most one in the integrands defining $m_R,G_R$, choosing $0\le\varphi\le1$. That is, use $\|\varphi(\sigma)Y_R\|_2$ and $\int e^{ir}\varphi(\sigma)Y_R\,dr$. Their $H^1_q$ bounds are uniform in $\varphi$ since no radial derivatives are taken. Their limits are $\varphi(S)m,\varphi(S)G$ by the single interval bound and local strong convergence. Approximate the indicator in the finite measure $S_*(m^2 dq)$ and use the weak $H^1$ bound and $|G|\le2m$.

For disjoint $I$ these pieces have square-summable $H^1$ norms bounded by that of the original function. This follows from locality of Sobolev gradients, including their vanishing on level sets. Recall the planar estimate for $g\in H^1(\mathbb R^2)$ vanishing outside a set of finite area $A_0$:
\[
                       \|g\|_2^2\le C A_0\|\nabla g\|_2^2 .         \tag{B9}
\]
For a direct proof split its Fourier norm at radius $c/\sqrt{A_0}$. The low-frequency part is at most $C c^2\|g\|_2^2$ by the $L^1$ bound, absorbed for small $c$. Plancherel bounds the rest by the right side. Apply (B9) to the parts of $m$ from (B8). The nonatomic part of $S_*(\mathbf1_{\mathcal D}dq)$ can be partitioned into finitely many Borel sets of mass at most any prescribed positive $\eta$. On their union the integral of $m^2$ is at most $C\eta\|\nabla m\|_2^2$. Let $\eta\to0$. Thus $\mathcal D$ is covered almost everywhere by countably many level sets of $S$.

For $s>s_0$ denote the distinct positive-area levels by $s_j$, and put
\[
 D_j=\{q\in\mathcal D:S(q)=s_j\},\qquad
                  G_j=G\mathbf1_{D_j}.
\]
At least one such level exists, $\sum|D_j|<\infty$, and
$\sum\|\nabla G_j\|_2^2\le\|\nabla G\|_2^2$.
No continuity of the radii in the limit was assumed.

## 5. Identification of the limiting physical source

We claim that on $s>s_0$
\[
 \gamma_R\longrightarrow \gamma=\sum_j g_j(y)\delta_{s=s_j},
 \quad
 g_j(y)=-\frac{2i\alpha}{\pi}\, e^{-i|y|^2/(2s_j)}
                  \big(G_j(y/s_j)+G_j(-y/s_j)\big)                 \tag{B10}
\]
in distributions. It is essential here that $\beta$ is the outer conormal of a true match. The full signed room conormal would give a different limit.

### 5.1. Local bounds and the upper endpoint

Fix a smooth compactly supported $\Phi(s,y)$ with $s>s_0$. On its pullback in the room, $q$ is in a fixed compact disk, $r\asymp R$, and $\chi=\zeta_R=1$ on whole contributing radial intervals for large $R$. These statements also hold on a slightly larger window, chosen once for Kato testing. Below only these windows matter. On a contributing ray put
\[
   a_0=\|w\|_{L^2(dr)},\quad b_0=\|w_r\|_{L^2(dr)},\qquad
   e_0^2=b_0^2-\lambda a_0^2\ge0 .
\]
Then in $dq$ on the window,
\[
 \|a_0\|_2+\|b_0\|_2+
       \left\|\|\nabla_q w\|_{L^2(dr)}\right\|_2\le C,\qquad
                          \|e_0\|_2\le C R^{-1/2}.                 \tag{B11}
\]
For the first two terms use (B2) and $\int|v_r|^2dr\,d\omega\le N$, following from the radial energy in (B2). For the third use the angular estimate in §4. For the last, on each ray $r=b+O(1)$ and $b\asymp R$. Expanding $v_r$ shows
$|e_v^2-b^3 e_0^2|\le C R^2(a_0^2+b_0^2)$.
Integrate after division by $b^3$, using $dq\le R\,d\omega$ and (B2).

For fixed $\delta>0$ put
\[
 \gamma_0=\frac{\pi}{2\sqrt{2W}},\qquad
 f_0(r,q)=\frac{\gamma_0\int_0^r|w|\,dr'}{\delta+a_0},
 \qquad l=1-\frac{\gamma_0\int|w|\,dr}{\delta+a_0}.
\]
Outside the window one can use $\chi\zeta_R w$ in all these definitions to make the global norm estimates immediate. The selector is zero at the lower wall and $1-l$ at the upper wall. The elementary first-sine estimates (P11)–(P12) of polar.md give
\[
  |f_0|+|l|\le C,\quad |l|a_0\le C(\delta+e_0),\quad
   \|(f_0)_r\|_{L^2(dr)}\le C,\quad
  |\nabla_q f_0|+|\nabla_q l|\le C\delta^{-1}\|\nabla_q w\|_{L^2(dr)}. \tag{B12}
\]
For the angular derivatives these are bounds on the window. They follow also by the norm derivative inequality, using the uniform radial support length. All multipliers are locally Lipschitz at fixed geometry.

For convenience all conormal pairings in this section include $R^{-1}$ as in (B5). In these coordinates the physical volume after this normalization is $(\sigma^2/\vartheta_R)dr\,dq$. Physical tangential derivatives cost at most $C R^{-1/2}$ times $q$ derivatives on the window, by the spherical chart and $r\asymp R$. Test the Kato inequality for the two real components as in §5.1 of polar.md with $|l|$ times a nonnegative smooth cutoff in $(\sigma,q)$ supported on the larger window and equal to one on the original one. The volume term costs at most $C\int |l|a_0\,dq$. The radial cutoff derivative costs $O(R^{-1})$, and the angular terms cost at most $C_\delta/R$ by (B11)–(B12) and the bounded radial length. Thus
\[
    R^{-1}\int_\Sigma |l|\,|\Phi(-z/R,x_\perp/\sqrt R)|\,|q_B|\,dS
                              \le C\delta+o_\delta(1).              \tag{B13}
\]
The constant on the first term is independent of $\delta$; $o_\delta(1)$ tends to zero for fixed $\delta$.

### 5.2. The signed radial calculation

Write $\phi_R(r,q)=\Phi(\sigma\vartheta_R,\sigma q)$. Pair $(\Delta+1)w$ with $e^{ir\vartheta_R}\phi_R f_0$, including the prefactor $R^{-1}$. The upper density is $-q_B$ and the lower one is killed by the selector. The angular terms in the weak pairing cost $O_\delta(R^{-1})$ because $|\nabla_q(r\vartheta_R)|$ stays bounded on the fixed window. By (B13), the contribution of $\Sigma$ in (B5) therefore differs by at most $C\delta+o_\delta(1)$ from
\[
  \int \frac{\sigma^2}{\vartheta_R}
     \left[w_r\partial_r(e^{ir\vartheta_R}\phi_R f_0)
                      - w e^{ir\vartheta_R}\phi_R f_0\right]\,dr\,dq .
                                                                    \tag{B14}
\]
On intervals of length $h=b-a<\pi/2$ the whole radial integral is $O(e_0)$ raywise by (B12) and radial Poincaré. On other occupied rays write
\[
      w_1=A(q)\sin\big(\pi(r-a)/h\big)
\]
for the first radial sine projection. The orthogonal part has $H^1(dr)$ norm at most $C e_0$ by the gap above the first sine, since $h\le4$. We also have $|A|\le C a_0$ and $(W-h)a_0^2\le C e_0^2$. Replace only $w,w_r$ in (B14) by $w_1,(w_1)_r$, retaining the original test. This costs $C e_0$ per ray. Now integrate by parts in $r$ on this single interval. The derivative of $\sigma^2/\vartheta_R$ is $O(R^{-1})$, and $|1-\pi^2/h^2||A|\le C(e_0+R^{-1}a_0)$ because $W-\pi=O(R^{-1})$. The resulting expression per ray is
\[
     -\frac{\pi A}{h}\frac{(b/R)^2}{\vartheta_R}
                 e^{ib\vartheta_R}\phi_R(b,q)(1-l)
                    +O(e_0+R^{-1}a_0).                             \tag{B15}
\]
We may omit $l$ at cost $C(\delta+e_0)$.

For $h=\pi$ and $\vartheta_R=1$ the scalar radial identity used next is
\[
              - e^{i(a+\pi)}
                 =-\frac{2i}{\pi}\int_0^\pi e^{i(a+x)}\sin x\,dx .
\]
For $h\in[\pi/2,4]$ the error in replacing
$-(\pi/h)e^{ih\vartheta_R}$ by
$-(2i/\pi)\int_0^h e^{ix\vartheta_R}\sin(\pi x/h)\,dx$
is bounded by $C(|h-\pi|+|\vartheta_R-1|)$ by smoothness. The common phase $e^{ia\vartheta_R}$ is left untouched. On this window $|\vartheta_R-1|=O(R^{-1})$, and $(\sigma^2/\vartheta_R)\phi_R$ varies by $O(R^{-1})$ on each interval. Thus (B15), after removing $l$, differs by $C(e_0+R^{-1}a_0)$ from
\[
       -\frac{2i}{\pi}\int
               \frac{\sigma^2}{\vartheta_R} e^{ir\vartheta_R}
                          \phi_R(r,q) w(r\omega(q))\,dr .          \tag{B16}
\]
Here the higher sines and the short intervals cost at most $C e_0$ as well. Integrate over the fixed disk, use (B11), and let first $R\to\infty$ and then $\delta\downarrow0$. This identifies the limit of the conormal pairing on $\Sigma$ with the limit of the integral of (B16) over $q$.

### 5.3. Passing to the layers

In (B16) use $w=\alpha_R Y_R$ on the window and
\[
            e^{ir\vartheta_R}=e^{ir}
                     \exp\!\left(-i\sigma |q|^2/(1+\vartheta_R)\right).
\]
The smooth coefficient of $e^{ir}Y_R$ can be evaluated at $\sigma=b/R$ with error $O(R^{-1})$ times $m_R$, by interval length. For almost every $q\in\mathcal D$ it tends to
$S(q)^2 e^{-i S(q)|q|^2/2}\Phi(S(q),S(q)q)$
before the fixed numerical factor. Off $\mathcal D$ the convergence of $G_R$ to zero suffices. Local strong convergence and bounded coefficients justify the limit. On each level the substitution $y=s_j q$ eliminates the factor $s_j^2$. Adding the rotated copy gives (B10).

In particular,
\[
      \sum_j\|g_j\|_2
         \le C_K\sum_j |D_j|^{1/2}\|\nabla G_j\|_2<\infty            \tag{B17}
\]
by (B9), the bounded $s_j$ and Cauchy–Schwarz. Here differentiation of the quadratic phase is unnecessary. Only $G_j$ is estimated in $H^1$.


## 6. A first layer is impossible

By (B5), (B6), (B10) and (B17), for almost every $s>s_0$,
\[
 f(s)=-\frac i2\sum_{s_j>s}
                       \exp\big(-i(s-s_j)\Delta_y/2\big)g_j
                     \quad\text{in }L^2(\mathbb R^2).               \tag{B18}
\]
The transverse evolution is the unitary Fourier multiplier with symbol $e^{i(s-s_j)|\xi|^2/2}$. The series converges absolutely in $L^2$ and differentiation in distributions gives $(-2i\partial_s+\Delta_y)f=\gamma$. For uniqueness subtract this solution and take the transverse Fourier transform. On each bounded frequency set, multiplication by $e^{-is|\xi|^2/2}$ leaves a distribution constant in $s$. The zero data for $s>K+3$ make that constant zero. This proves (B18) without a time-regularity assumption on the original sequence.

On the other hand, for almost every $s>s_0$ the actual zero extension forces
\[
 f(s,y)=-1\quad\text{for almost every }
       y\in \bigcup_{s_j>s} s\big(D_j\cup(-D_j)\big).               \tag{B19}
\]
To see this in fixed angular coordinates, test $1+f_R$ after the change $y=s q/\vartheta_R(q)$. On compact sets with $s>s_0$ this change is a smooth diffeomorphism onto its image for large $R$, and it converges smoothly to $y=s q$. Local weak $L^2$ convergence is preserved, by change of variables in smooth tests and density; the pullback limit is $1+f(s,s q)$. For almost every $q\in D_j$ the physical radius is $Rs/\vartheta_R(q)$, strictly less than $b(\omega(q))$ eventually for every $s<s_j$. Hence these pulled back fields vanish eventually there by the actual filled radial interval of $B$. The rotated directions are filled by $A$. On any fixed compact subset in $(s,q)$ the exceptional indicators tend to zero almost everywhere in the stipulated set, and the fields have uniformly bounded $L^2$ norm. Testing on that set gives zero by Cauchy–Schwarz and dominated convergence on the test. Exhaustion and Fubini give (B19). This argument uses the exact physical zero extension; it would fail for an arbitrary collection of radiating sheets.

By (B7) the sets in (B19) are disjoint at each such $s$. The lower bound from (B19), unitarity in (B18), and (B17) applied to the partial sum give
\[
 2s^2\sum_{s_j>s}|D_j|
   \le\|f(s)\|_2^2
   \le C_K\left(\sum_{s_j>s}|D_j|\right)
                      \left(\sum_{s_j>s}\|\nabla G_j\|_2^2\right).
                                                                    \tag{B20}
\]
Let $s_*=\sup_j s_j>s_0$. For almost every $s\in(s_0,s_*)$ the first sum is strictly positive. Cancelling it and taking $s\uparrow s_*$, the summable second sum must have a nonzero atom at $s_*$. This proves the existence of a largest active level, even if the remaining levels are dense below it.

Denote its index by $*$. By (B17)–(B18), as $s\uparrow s_*$ along times where those identities hold, the strong $L^2$ limit is $-i g_*/2$. Indeed the contributions from $s<s_j<s_*$ vanish in norm by absolute summability, and the single propagator is strongly continuous. By (B19) this limit is $-1$ on $s_*(D_*\cup(-D_*))$. For example apply the strongly continuous dilation $v(y)\mapsto s v(s q)$ to the convergent functions. By (B10) this is impossible if $\alpha=0$. Otherwise it forces
\[
                    |G_*|=(\pi/\alpha)\mathbf1_{D_*}
                                  \quad\text{almost everywhere}.
\]
The modulus is in $H^1(\mathbb R^2)$ by (B8), and its gradient vanishes almost everywhere on both level sets. Thus it is constant, necessarily zero by square integrability. This contradicts $|D_*|>0$ and proves (B1).

## 7. Scope and checks

The proof excludes **all bounded values of $L\epsilon$ along a sequence with $\epsilon\to0$**. It does not yet exclude escape to $L\epsilon\to\infty$. The fixed ratio entered the global scaled $L^2$ bound, the area and gradient estimates on the angular plane, and the use of a finite upstream end in (B6) and (B20).

The two halves of a mixed illumination need not give the upstream value used here. In particular a decaying incident wave cannot give the same persistent unit shadow lower bound (B19) with the zero initial value (B6). A pure standing plane on two infinite parallel sheets likewise fails the finite-area hypotheses in (B7) and (B9). The radial first-sine comparison concerns the full complex room field and controls the remainder in the true pairing. It never restricts the dimension of the real eigenspace. Small data residuals do not provide the signed conormal identity used in (B14).

This author derivation gives no formal review verdict or full decision of the half-turn problem.
