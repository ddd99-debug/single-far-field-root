# Does one prescribed unit plane and its full complex far field determine every legal three-dimensional Dirichlet obstacle?

## A bound on the whole material from the measured tail, and a lower power cost of blocking the incident beam

### 1. Two estimates

The original problem fixes a positive frequency $k$ and a unit vector $d$. Each material is a nonempty bounded path-connected open set with compact connected one-sided embedded smooth whole wall and connected own exterior. In the whole exterior the total $U=p+v$ solves the Helmholtz equation and vanishes on the whole wall. Here $p=e^{ik d\cdot x}$ with coefficient one and $v$ satisfies the three-dimensional Sommerfeld condition with leading term $e^{ikr}F(\omega)/(4\pi r)$. The question asks whether distinct such materials can give the same complete complex $F$ on the sphere.

Choose any center $o$, use dimensionless lengths and rotate so $d=e_3$. In these coordinates $x$ corresponds to $o+P x/k$, $P e_3=d$. Remove the constant incident phase, so $p=e^{iz}$ with $z=x_3$. Write $F$ below for the transformed column $k e^{ik(P\omega-d)\cdot o}F_{\rm phys}(P\omega)$, as follows from the leading term at infinity. Use $r=|x|$, $X=(x_1,x_2)$. Let $F_l$ be the orthogonal spherical row of total degree $l$. Define
\[
 H=\max_{\bar A}(r-z),\qquad P_0=\Im F(e_3),\qquad
 S=\min\{j\in\mathbb N,\ j\ge1:\ \|F_l\|_2\le(j/(2l))^l\ \forall l\ge j\}.
\]
The inequality is on full rows, not selected order entries. The set in this minimum is nonempty for each physical column by Taylor expansion of the compact single layer in the observation direction.

**Theorem.** For every realizer $A$,
\[
                          H\le C S.                               \tag{218}
\]
There is no housing or shape condition, and no pressure norm on an unknown wall in this bound. Further, if $x\cdot\nu_A\ge0$ on the wall and $A$ blocks the disk $z=0$, $|X|<D$ (contains this open disk), then
\[
 D^4\le C H\,\big(-\Re F(e_3)+8 H P_0\big),\qquad
 \int_{\partial A}(x\cdot\nu_A)|\partial_\nu U|^2
      \le -2\Re F(e_3)+2 H P_0.                                  \tag{219}
\]
All constants in the conclusions are numerical. In particular when $\Re F(e_3)\ge0$, a measured column with small $P_0$ and effective tail length $S$ cannot support a radial design of inradius greater than $C P_0^{1/4}S^{1/2}$. We prove the two bounds independently before combining them for the complex signed construction (210).

The proofs use the unit incident coefficient and the actual three-dimensional radiation, without any second measurement. The support proof adapts the complex fibers in [bend.md](bend.md), this time with no prescribed housing for $A$ and with a detour behind the source. We need only polynomially bounded equivalent sources. The energy proof uses two plane-adapted radiating multipliers.

### 2. Proof of (219)

Write $q=\partial_\nu U$ in the normal pointing out of the material. The zero extension $Z$ of $U$ satisfies $(\Delta+1)Z=q\,dS_{\partial A}$. Therefore $V=Z-p$ has the outgoing single layer with density $-q$. In particular
\[
             -\int_{\partial A}\bar p q=F(e_3),\qquad
 P_0=\Im F(e_3)=\|F\|_2^2/(16\pi^2)>0 .
\]
For the optical identity integrate the imaginary normal current of $V$ on a large sphere. The limit is $\|F\|_2^2/(16\pi^2)$ by the differentiated outgoing expansion and the wall jump contributes $-\Im\int \bar p q$. If the column were zero, exterior uniqueness from the far field would contradict the unit trace modulus of $p$.

For $T\ge H$ choose
\[
       b_T=\max\{r,z+T\},\quad M_T=x\cdot\nabla+1-i b_T,\qquad
       J_T=2\Re(\overline{M_T V}\nabla V)+x(|V|^2-|\nabla V|^2).
\]
Off the wall direct differentiation using the equation gives
\[
     \operatorname{div} J_T=|\nabla V|^2+|V|^2-
        2\nabla b_T\cdot\Im(\bar V\nabla V)=|\nabla V-i\nabla b_T V|^2 .
\]
Indeed $|\nabla b_T|=1$ almost everywhere and there is no jump in $J_T$ at the kink of the Lipschitz function. The flux at infinity tends to zero. With $b=r$ its radial density is
$r(|V_r-i V|^2-|\nabla_{\tan}V|^2)+2\Re(\bar V V_r)$
and the expansion gives zero in the limit after integration. The correction has $|b_T-r|\le T$ on a cap of solid angle at most $2\pi T/r$, with $\bar V V_r=O(r^{-2})$ for fixed geometry and $T$. Across the wall $\nabla V$ changes by $\nu q$ while $V=-p$, and $b_T=z+T$ there. Expanding gives the outer minus inner radial-wall flux (dotted with $\nu$)
\[
                    (x\cdot\nu)|q|^2-2\Re((1+iT)\bar p q).
\]
There is no extra volume term inside since $V=-p$ there. Integrating yields the exact identity
\[
 \int_{\partial A} (x\cdot\nu)|q|^2+
 \int_{r-z<T}|\nabla V-i e_3 V|^2+
 \int_{r-z>T}|\nabla V-i\omega V|^2
                    = -2\Re F(e_3)+2 T P_0,\qquad \omega=x/r.      \tag{220}
\]
The pressure inequality follows with $T=H$. In the current argument we may discard the wall term because of the sign assumption.

Put $E=-2\Re F(e_3)+16 H P_0$. Use $T=8H$ and $T=H$. In the cylinder $|X|<D$, $-3H<z<0$ we have $r-z<8H$ since $D\le H$. Thus
\[
 \int_{\rm cyl}|\nabla Z-i e_3 Z|^2\le E .
\]
On its bottom third $r-z>H$, $|\omega-e_3|\ge1$. Subtract the two controlled gradients of $V$ there to get
\[
           \int_{\rm bottom}|V|^2\le4E.                           \tag{221}
\]
This is the input of the actual incident power. To transfer it choose a real cutoff $0\le\chi\le1$ on the disk, one on the disk of half radius, supported strictly inside the disk and with derivative at most $C/D$. Let $m_0=\int_{\rm cyl}\chi^2|Z|^2$ and $J=\Im(\bar Z\nabla Z)$. This current is divergence free throughout, also at the wall by the zero trace. Its flux through the top disk vanishes. The test $ (z+3H)\chi^2$ or direct integration gives
\[
 \int_{\rm cyl}\chi^2 J_z
        =-2\int_{\rm cyl}(z+3H)\chi\nabla\chi\cdot J.
\]
The expressions on the right use only horizontal derivatives of $Z$, and $J_z-|Z|^2=\Im(\bar Z(\partial_z-i)Z)$. Thus
\[
           m_0\le C(H/D)\sqrt{E m_0},\qquad
           c H D^2\le 2m_0+8E
\]
where the latter follows from $p=Z-V$ and (221) on the bottom. This proves (219).

### 3. Replacing the scattering charge by polynomially bounded spherical data

We next drop the sign and disk assumptions entirely. By the addition theorem the tail definition gives
\[
   |F(e_3)|\le C S\|F\|_2+C,\qquad \|F\|_2\le C S
\]
using the optical identity. Take $R=10(S+1)$. The outgoing spherical solution determined by this column has on $r=R$ both its trace and its radial derivative bounded in $L^2(d\omega)$ by $C S/R$. Here are details of the required convergence. For each row the radial factor is $i^{l+1} h_l^{(1)}(r)/(4\pi)$, with the outgoing spherical Hankel function and the normalization fixed by the data at infinity. Put $u_l=i^{l+1} r h_l^{(1)}(r)$. Then
\[
 u_l''+(1-l(l+1)/r^2)u_l=0,\qquad u_l\sim e^{ir}.
\]
For $l<S$, the quantity $|u_l'|^2+(1-l(l+1)/r^2)|u_l|^2$ increases to two, by differentiation, and bounds both terms uniformly for $r\ge R$. For $l\ge S$ we use the full condition
\[
              \|F_l\|_2\le (S/(2l))^l .                            \tag{222}
\]

In the finite polynomial for $e^{-ir}u_l$, the modulus of term $j$ is
\[
  \frac{(l+j)!}{(l-j)! j!(2r)^j}
              \le\binom l j(l/r)^j,\qquad 0\le j\le l .
\]
The formula follows by substitution of the polynomial with constant one into the radial equation. Thus $|u_l|\le(1+l/r)^l$, $|u_l'|\le(1+l/r)^{l+1}$. Multiplied by (222) the first bound gives $(11/20)^l$ and the other costs one more polynomial factor. This proves the stated trace bound and normal convergence with all fixed derivatives for $r\ge R$, for example by the polynomial angular estimates from differentiating the addition theorem. Each row agrees with the actual wave far enough out by the outgoing radial equation. Consequently Green's formula on this sphere supplies a compact outgoing representation agreeing near infinity with $v$, even if the sphere itself crosses the physical material. Its single and double layer densities have total $L^1(dS)$ norms at most $C RS\le C S^2$ by Cauchy–Schwarz.

### 4. An escaping contour

Suppose a point of the open material has $r-z=K$ with $K\ge C_* S$ for a sufficiently large numerical constant to be chosen. Scale by $K$, writing $(X,z)$ also for the scaled real variables in this section. The point satisfies
\[
                   s_0=z\ge-1/2,\qquad |X|=\sqrt{1+2s_0}.
\]
Rotate horizontally so it has first coordinate $|X|$ and second zero. In the scaled frame the equivalent source lies in $|y|\le R/K$, as small a numerical constant as needed by increasing $C_*$. Its two layers, in these variables, are linear combinations integrated against measures of total mass in variation $\le C S^2/K$, with kernels
\[
     \frac{e^{iK D_y}}{D_y},\qquad
        \frac{e^{iK D_y}}{D_y}
       \left(i-\frac{1}{K D_y}\right)\frac{n_y\cdot(x-y)}{D_y},
           \qquad D_y^2=(x-y)\cdot(x-y),                           \tag{223}
\]
where $n_y$ is a real unit vector. This is direct scaling of the physical kernels, absorbing constant factors and signs. The dot here is bilinear. We will keep the modulated field small on complex contours for longitudinal curves that can pass through the indicated point and avoid the sphere, including when the point is on the negative axis.

Choose fixed numerical constants
\[
 \alpha=49/100,\quad L=10^5,\quad
 g(z)=\left(1+\frac{z+\sqrt{z^2+L^2}}{L}\right)^\alpha,\quad
 G(z)=g(z)-5\exp(-1000(z+1/2)^2),
\]
with branches positive for real $z$ in the definition of $g$. Use curves
\[
             x(z)=(a+T G(z),u,z),\qquad a>0,\quad |u|<1,          \tag{224}
\]
where $T>0$ is a sufficiently small **fixed** numerical constant. In particular $a_0=\sqrt{1+2s_0}-T G(s_0)>0$. Indeed $G<-1$ when $0\le s_0+1/2\le1/100$, and on the rest of this ray $g(s_0)/\sqrt{1+2s_0}$ is bounded since $\alpha<1/2$.

Take $z=s-i t$ with $t$ running from zero to the lower contour height $t(s)$ and also use its reflection. Here $t(s)=\eta$ up to $s=100$, $t(s)=s/10$ for $s\ge200$, with linear interpolation in between. Choose $\eta$ sufficiently small after $T$, and $R/K$ sufficiently small after both. We prove on the lower contour
\[
 \begin{split}
   & |D_y|\ge c(1+|s|+a),\qquad |x(z)-y|\le C |D_y|,\\
   & \Im(D_y-z)\ge c(1+s_+)^{-1/50},
 \end{split}                                                       \tag{225}
\]
where $s_+=\max(s,0)$. The branch must remain analytic through the strip, and the first line and $\Im(D_y-z)\ge0$ hold on the whole lower half of it. All constants can depend on fixed numerical choices but not $S,K,s_0,a,u$.

Write $p_1=s-y_3$, $a+TG(z)-y_1=b-i v_1$, $D_y=A_1-iB_1$ with $A_1>0$. The real part of the square is $p_1^2+b^2+(u-y_2)^2-t^2-v_1^2$, and $A_1 B_1=p_1t+b v_1$.

* For $s\le-1/4$ the derivatives and values of $G$ in the strip are bounded by numerical constants, so $|v_1|\le t/100$ by choosing $T$ small. Since $p_1<-1/5$, the real part of the square dominates $c(1+s^2+b^2)$, and $B_1\le |b|t/(100 A_1)\le t/10$. This proves the claims on this part even when $b$ changes sign.
* For $s\ge-1/4$ we have $b\asymp a+T(1+s_+/L)^\alpha$ and
\[
    |v_1|/t\le 1/100,\qquad
          |v_1|/(bt)\le 0.492/(s_++L/2) .                           \tag{226}
\]
To check the constants, put $J=\Re\sqrt{z^2+L^2}\ge |s|$ by squaring. The argument inside the power $g$ has real part $(L+s+J)/L$ and imaginary part $-t(1+s/J)/L$. Hence $\Re g\ge1$, and for $s\ge0$ the ratio $|\Im g|/\Re g$ is at most $\alpha t/(s+L/2)$ since $(s+L/2)(1+s/J)\le L+s+J$ and $\tan(\alpha\theta)\le\alpha\tan\theta$ for $0\le\theta<\pi/2$. For negative $s$ in this part use $\alpha t/L$. The real part is comparable to $(1+s_+/L)^\alpha$ by the same formula, so $|\Im g|/t$ is bounded. The Gaussian and its derivative are bounded in this part by $10^{-17}(1+s_+)^{-3}$ from $(s+1/2)^2-t^2$ with $\eta<10^{-3}$. For its imaginary part use the derivative times $t$. Taking $R/K\le10^{-4}T$ gives (226).

Here again the real part of the square dominates $c(1+s^2+b^2)$ since $b\ge T/2$ and $t$ either is small compared to $T$ or is at most $s/10$ for $s\ge100$. For $t>0$ the exact relation is
\[
 (t^2-B_1^2)(t^2+A_1^2)
 = t^2\left[b^2+(u-y_2)^2-2p_1 b(v_1/t)-(b^2+t^2)(v_1/t)^2\right].
\]
The bracket dominates $c b^2$ since
\[
       0.984\frac{s_++1}{s_++L/2}+10^{-4}
                 +\left(\frac{0.492\, t}{s_++L/2}\right)^2 <0.99.
\]
Thus $|B_1|<t$ and $t-B_1\ge c t b^2/(1+s^2+b^2)$. This is bounded below by a positive constant on the remaining bounded portion of the contour. On $s\ge200$ it is at least $c s^{2\alpha-1}$, using $b\ge c s^\alpha$. The estimates prove (225); the positive real part throughout also fixes a holomorphic branch through each closed truncated strip.

### 5. Projection

Write $U^+$ for the continued plane plus the two layers (223) on a fiber and $U^-(z)=\overline{U^+(\bar z)}$ for real fiber parameters, using conjugated parameters inside the reflection to obtain joint holomorphic dependence locally. On the lower contour the scattered term after division by $e^{iKz}$ is bounded by
\[
       \frac{C S^2}{K(1+|s|+a)}
                    \exp[-c K(1+s_+)^{-1/50}].
\]
This is less than one by increasing $C_*$, since $e^{-x}\le C x^{-3}$ gives a uniform bound $C S^2/K^4$ for the expression, so $U^+$ does not vanish. On the upper contour $U^-$ does not vanish. On closing by vertical segments at $|s|$ sufficiently large compared to $1+S^2/K$, use the same estimate without the exponential on the corresponding halves. Fix the truncation also beyond $s_0$ and a neighborhood of it.

At any real parameter $(a,u)$ the common zeros inside the contour are finite. Their existence is a closed locally real analytic condition. Indeed there are none on the boundary, and $U^+$ is not identically zero. Around the common zeros take disjoint small disks with nonzero $U^+$ on each circumference. All common zeros at nearby parameters are inside them by compactness. In each disk the monic polynomial of $U^+$ roots, counted with multiplicities, has holomorphic coefficients by the argument principle applied to powers of $z$ and Newton's identities. The product of $U^-$ over these roots is holomorphic as well, by applying its convergent Taylor series to the companion matrix and taking the determinant, or by symmetric holomorphic dependence. The product over disks vanishes precisely when a common zero exists.

For real parameters close to $(a_0,0)$, (224) at $s_0$ lies in the open scaled material. The real fiber coming from negative infinity stays away from the entire equivalent source ball by the separation above. Its first contact with the material closure is a true zero of the represented field by spherical representation near infinity and continuation through the own fluid along the preceding segment. Truncate the contours above far enough also to include this first contact, uniformly by boundedness of the given material. This gives a common zero for an open set of parameters. The closed locally analytic condition must then hold throughout the connected parameter domain, by applying the identity principle near any relative boundary point of its interior. But with $u$ fixed and $a\to+\infty$, on the fixed compact contour and its interior $D_y=a+O(1)$ with bounded imaginary part. The scattered term tends to zero uniformly while the incident modulus is bounded below. This contradiction proves (218). The argument never identifies solutions in hidden components.

### 6. Application to complex weights and all angular orders

Return to (210) in [saddle-signed.md](saddle-signed.md). Suppose the proposed data are exact for a positive smooth radial wall containing the centered source sphere strictly, as in the common-sphere construction. Then, for fixed $m$ and sufficiently large $a$, 
\[
    \log M\ \ge\ c\,\frac{(a+B)^2}{a^{3/4}}\,
                            \log\!\left(\frac{a+B}{a^{3/4}}\right). \tag{227}
\]
In particular polynomial or even single exponential $e^{C a}$ signed controls cannot produce the missing wall, regardless of the axial span $B$. There is no bound here on arbitrary signed inversions of an unknown column.

Put $A_0=a+B$. By §1 of [saddle-signed.md](saddle-signed.md), $r_c\ge A_0$, $F(e_3)$ is purely imaginary, $P_0\asymp a^{3/2}$. Thus (219) forces $H\ge c A_0^2/a^{3/4}$ and (218) gives the same lower bound on $S$.

We need an upper bound on large harmonic rows with its dependence on $M$. The row (212) must be divisible at $u=0$ by $u^{|n|}$ for $n\ne0$ because the far field is analytic in local transverse Cartesian coordinates on the real sphere. In each homogeneous Taylor term only azimuthal orders up to that degree occur. Thus if $j=|n|\ge1$, the product
\[
                    J_n(a(2-u))\widehat\nu_n(u)
\]
vanishes to order at least $j+1$ at zero. We do not need noncoincidence of Bessel zeros of different orders. By the exponential Fourier representation its derivative of order $j+1$ on the segment from zero to $u$ is bounded by $M A_0^{j+1}e^{A_0|\Im u|}$. The product also vanishes to order $j$ at $u=2$. For simultaneous division write
\[
        L_n(u)=\frac{J_n(a(2-u))}{(2-u)^j}\widehat\nu_n(u).
\]
By the Poisson representation of the Bessel function (or its Taylor series and the beta integral),
\[
 \left|L_n^{(j+1)}(u)\right|
        \le \frac{(a/2)^j}{j!}\, M A_0^{j+1}e^{A_0|\Im u|}.
\]
This follows by factoring the Bessel power and integrating the exponential $e^{ia(2-u)t}$ against a probability on $[-1,1]$ with density proportional to $(1-t^2)^{j-1/2}$. $L_n$ still has the order $j+1$ at zero, including the same assertion with $j=0$ from forward continuity. Taylor division now yields a bound for $L_n(u)/u^{j+1}$ by the last expression divided by $(j+1)!$.

In (212) restore the azimuthal factor by replacing $(u(2-u))^j e^{2in\phi}$ by $(\omega_1\pm i\omega_2)^{2j}$. With $u=1-\omega_3$ the series therefore gives an entire extension on $\mathbb C^3$ bounded by
\[
                  C M A_0^2\exp(C A_0|\omega|),
\]
since $|q|\le C a$ and $\sum x^{2j}/(j!)^2\le e^{2x}$ for $x\ge0$. Cauchy estimates on the lines through real unit vectors, with radius proportional to $l/A_0$, and angular orthogonality to all polynomials of lower degree, give
\[
                 \|F_l\|_2\le C M A_0^2(C A_0/l)^l
                                     \quad (l\ge C' A_0).
\]
Indeed the terms of degree $l$ and above sum geometrically at this radius after Cauchy estimation. Let $j_0$ be the integer part of a sufficiently small fixed multiple of $A_0^2/a^{3/4}$. Thus $j_0<S$ but $j_0/A_0\to\infty$. By minimality some $l\ge j_0$ violates the bound with $j_0$ in (222), so
\[
            C M A_0^2\ge(j_0/(2C A_0))^l .
\]
This proves (227). It uses the actual pressure, the optical identity for the single plane, the complete complex spectrum and the blockage of the disk. It is stronger for this radial application than (211), which applies to a zero on just one ray before any wall has been found.

All these statements concern necessary conditions. In particular, if no common data sphere with positive wall clearance is required, the use of $r_c$ in this application must be removed. The power and support assertions (218)–(220) themselves have no such hypothesis.
