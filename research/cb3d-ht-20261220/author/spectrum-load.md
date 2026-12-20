# Remote pressure transfer at a pair of exchanged spherical chambers

**Native Rethlas author calculation, 20 December 2026.** The half-turn problem remains open. This file tests a replacement for the remote part of [the finite-order construction](spectrum-global.md), §§11–12. It gives an exact infinite-dimensional transfer for one chamber, then an obstruction when a second exchanged copy must be illuminated by the *same* wave. The hypothesis on the phases at the sheets is a model assumption. Its precise relationship to shape variation and its limitations are given below. No claim of formalization, independent adjudication or an exact counterexample.

## 1. Model and result

Use wavelength units in which $k=1$, put $p=e^{iz}$ and write $H_j=j_j+i y_j$ for the spherical outgoing Hankel function of degree $j$. For fixed sufficiently small $a>0$ set
\[
 f(r)=y_1(a)j_1(r)-j_1(a)y_1(r),\qquad
 b=\min\{r>a:f(r)=0\}.
\]
The interval has no intermediate zero and the two zeros are simple. As $a\downarrow0$, $b$ tends to the first positive zero of $j_1$, which lies in $(\pi,3\pi/2)$. Indeed $f/y_1(a)$ converges smoothly to $j_1$ on compact positive intervals. A second zero before the first zero of $j_1$ would contradict separation of zeros of independent radial solutions. Thus $b<5$ for our choice of $a$.

One local model for two real chamber modes has mixed total
\[
 U_* = e^{i\alpha+is\phi} f(r)\sqrt{1-t^2},\qquad
 t=\cos\theta,\quad s\in\{1,-1\}.
\]
The polar direction is $e_z$. This is a regular incident spherical wave plus an outgoing wave, by $y_1=(H_1-j_1)/i$. The real and imaginary phases use independent degree-one eigenfunctions on $a<r<b$. Both conormals lie in the same varying real line $e^{i\alpha+is\phi}\mathbb R$, with opposite signs of $f'$ in the increasing radial coordinate. Unlike a prescribed finite-mode forcing, the pressure condition for a real displacement of these two walls allows arbitrary angular spectra. At first variation any change of the total at a fixed point, denoted by $V$, satisfies
\[
 V(r,\omega)=-e^{i\alpha+is\phi}\sqrt{1-t^2}\,f'(r)h_r(\omega),
 \qquad r=a,b, \quad h_r\ \text{real}.
 \tag{L1}
\]
Here the displacements are in the increasing radial coordinate on both surfaces. At this stage the two $h_r$ can be chosen separately. This explains the load tested here. Existence of a differentiable physical family realizing the variation is not assumed.

Take centers $c_1=(-L/2,0,0)$ and $c_2=(L/2,0,0)$ with $L>2b$, fixed horizontal axes and azimuth measured from $+x$. Let $r_i=|X-c_i|$, $t_i=z/r_i$. Consider arbitrary outgoing solutions $v_i$ of the three-dimensional Helmholtz equation for $r_i>a$, smooth to the inner sphere, and
\[
 V=\lambda p+v_1+v_2,\qquad
 \Im(e^{-i\alpha_i-is_i\phi_i}V)=0\quad(r_i=a,b,\quad |t_i|<1).
 \tag{L2}
\]
The extra scalar $\lambda\in\mathbb C$ allows normalization. The required incident term has $\lambda=1$. A single outgoing wave outside the two closed source balls has this decomposition whenever it is smooth to the spheres. Use the two summands in its exterior Green representation, which also gives smooth own-side traces by subtracting the smooth partner. There is no restriction on the number of spherical harmonics or on the amplitudes. The real lines can be related by the half-turn, or chosen independently. In particular the conditions allow all loads with (L1).

**Theorem.** For all sufficiently small fixed $a$ and then all sufficiently large $L=L(a)$ or larger, (L2) forces $\lambda=v_1=v_2=0$. In the one-center version, for the same $a,b$ and any $\lambda$, there are smooth real displacements satisfying (L1) with $V=\lambda p+v$, $v$ outgoing. The only homogeneous freedom in the one-center version is one real dipole coefficient. Even allowing that coefficient to grow without bound when the centers separate cannot restore (L2).

The result concerns a nonlocal load problem. It does not identify the material of a legal pair with two disconnected balls, nor the remote sheets of a general crossing with these spheres.

## 2. A projection that sees the remote radiation

At one center reverse the orientation of the azimuth if necessary so $s=1$ in local coordinates. Write $Z=V_1$ for the coefficient of $e^{i\phi}$ in the Fourier expansion, using the average with factor $1/(2\pi)$. Then $\Im(e^{-i\alpha}Z)$ is real and satisfies
\[
 (\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2+1-\rho^{-2})w=0,
\]
with zero data on the two spheres. Angular expansion with associated Legendre polynomials $P_j^1(t)$ shows that
\[
 \Im(e^{-i\alpha}Z)=q f(r)P_1^1(t),\qquad q\in\mathbb R .
 \tag{L3}
\]
In fact for degree $j$ the conjugated radial operator is $-\partial_r^2+j(j+1)/r^2$ on $[a,b]$. Its first Dirichlet eigenvalue is $1$ at $j=1$ by absence of interior zeros, and strictly higher for $j>1$. No conclusion is needed about the $m=0$ sector here.

The rotation averages exist and are analytic throughout the connected meridional set
\[
 \rho>0,\quad \rho^2+z^2>a^2,\quad (\rho-L)^2+z^2>a^2 .
\]
These are exactly the circles avoiding the two closed balls. Thus (L3) propagates to infinity. Choose $d\in\mathbb C$ uniquely so that $\Im(e^{-i\alpha}d H_1)=q f$, using the real basis $j_1,y_1$. At infinity the order-one coefficient of $p$ is zero, so $e^{-i\alpha}(Z-d H_1 P_1^1)$ is real and outgoing. Its angular coefficients are constant multiples of outgoing $H_j$, none of which can stay real on an interval after a nonzero scalar multiplication. The difference vanishes there and by continuation in the displayed meridional set. On $a<r<L-a$, the partner field is regular at the origin of these local coordinates. Expanding in $P_j^1$ and using the independence of $j_j,H_j$ separates the two fields. Consequently
\[
 (v_{\rm own})_1=d H_1P_1^1,\qquad
 (v_{\rm partner})_1=0 .
 \tag{L4}
\]
The second identity holds also at infinity by the same meridional continuation. The first identity imposes precisely one real free parameter, since the inner trace after rotation must be real and the radial ratio $H_1(b)/H_1(a)$ is real. This argument remains valid with the partner absent.

The exact vanishing in the second part of (L4) is stronger than smallness of the partner on a bounded neighborhood. The purpose of the next two sections is to justify passage from that vanishing to a test of the *isolated* transfer in a regime with no budget on the unknown outgoing waves.

## 3. Inverting all the other angular rows

Let $W$ be the regular input at the chosen center, either $\lambda p$ or $\lambda p+v_{\rm partner}$. Its first azimuthal coefficient vanishes in our application. For $\sigma=e^{2i\alpha}$ the remaining real-line conditions are
\[
 V_{-k}=\sigma\overline{V_{k+2}},\qquad k=0,1,\ldots,
 \quad r=a,b.
\]
Here $k$ indexes azimuthal pairs. Let $\mathcal T_k$ act diagonally on the real basis $P_j^k$, $j\ge k$, by the numbers $T_j=H_j(b)/H_j(a)$. This is the exact outward transfer between the spheres for an outgoing wave. Then
\[
 V_m(b)=\mathcal T_{|m|}V_m(a)+G_m,\qquad
 G_m=W_m(b)-\mathcal T_{|m|}W_m(a).
\]
The unknown common inner trace $S=V_{-k}(a)=\sigma\overline{V_{k+2}(a)}$ must solve
\[
 (\overline{\mathcal T}_{k+2}-\mathcal T_k)S
     =G_{-k}-\sigma\overline{G_{k+2}}
     =\sum_{j\ge k}d_jP_j^k.
 \tag{L5}
\]
Bars over operators conjugate the diagonal entries. This is a difference of two compactly smoothing transfers. We use the faster decay of the incident coefficients, not a bounded inverse on arbitrary smooth data.

Use $P_j^k=(-1)^k(1-t^2)^{k/2}P_j^{(k)}(t)$ with $P_j$ the ordinary Legendre polynomial. The exact identity
\[
 P_l^{k+2}=-(l-k)(l-k-1)P_l^k+
       2(k+1)\sum_{\substack{k\le j\le l-2\\j\equiv l\ (2)}}(2j+1)P_j^k
 \tag{L6}
\]
follows from differentiating the Legendre equation $k$ times. In the resulting $2(k+1)tP_l^{(k+1)}$ term, differentiate
$P_l'=\sum_{i=l-1,l-3,\ldots}(2i+1)P_i$ another $k$ times and use
$(2i+1)tP_i^k=(i-k+1)P_{i+1}^k+(i+k)P_{i-1}^k$.
Set
\[
 S=\sum_{l\ge k+2}A_l P_l^{k+2},\qquad
 U_j=\sum_{l=j+2,j+4,\ldots}A_l,\qquad
 D_j=i\,\frac{(j-k)(j-k-1)}{(k+1)(2j+1)}\frac{\Im T_j}{T_j},
 \qquad P_j^{\rm in}=-\frac{d_j}{2(k+1)(2j+1)T_j}.
\]
In these expressions $U_j,D_j,A_j$ depend on $k$. For $j\ge k+2$, $A_j=U_{j-2}-U_j$. The coefficient of $P_j^k$ on the left in (L5) is
\[
 2i(j-k)(j-k-1)\Im(T_j) A_j+
 2(k+1)(2j+1)\sum_{l=j+2,j+4,\ldots}(\overline T_l-T_j)A_l,
\]
where the first term is zero for $j=k,k+1$. Thus for all $j\ge k$
\[
 (1+D_j)U_j-D_j U_{j-2}
  =P_j^{\rm in}+\sum_{l=j+2,j+4,\ldots}
             \frac{\overline T_l}{T_j}(U_{l-2}-U_l).
 \tag{L7}
\]
There is no $U_{j-2}$ term in the first two rows.

We record the analytic estimates including the dependence on the angular orders. With $(-1)!!=1$, for $0<r\le5$,
\[
 (2j-1)!!\,r^{-j-1}\le |H_j(r)|\le e^5(2j-1)!!\,r^{-j-1},
 \qquad |j_j(r)|\le C\,r^j/(2j+1)!! .
 \tag{L8}
\]
For the lower bound, $q=|rH_j(r)|^2=\sum_{h=0}^j c_h r^{-2h}$, $c_0=1$. The finite expression follows from
\[
 H_j(r)=(-i)^{j+1}\frac{e^{ir}}r
   \sum_{h=0}^j \frac{i^h(j+h)!}{h!(j-h)!(2r)^h}.
\]
With $V=1-j(j+1)/r^2$, the equation $q'''+4Vq'+2V'q=0$ gives
$c_{h+1}=(2h+1)(j(j+1)-h(h+1))c_h/(2h+2)$, hence positivity and $c_j=((2j-1)!!)^2$. For the upper bound divide the finite expression by $-i e^{ir}(2j-1)!!\,r^{-j-1}$ and write $n=j-h$. The $n$-th term is
\[
 \frac{(-2ir)^n}{n!}\prod_{\ell=0}^{n-1}\frac{j-\ell}{2j-\ell}.
\]
It has absolute value at most $r^n/n!$. The product after extracting $2^{-n}$ differs from $1$ by at most $C n^2/j$ by telescoping. This also gives $H_j(r)=-i(2j-1)!!\,r^{-j-1}(1+O(1/j))$ on bounded positive $r$ as $j\to\infty$. The regular estimate and $j_j(r)=r^j(1+O(1/j))/(2j+1)!!$ on each fixed bounded interval follow from its power series.

Use the weights
\[
 w_{j,k}=\|P_j^k\|_{L^2(-1,1)}
   =\left(\frac{2(j+k)!}{(2j+1)(j-k)!}\right)^{1/2},
 \qquad \|U\|_R=\sup_{j\ge k} R^j w_{j,k}|U_j|,\quad R=1,2 .
\]
For $l\ge j$ we have $|T_l/T_j|\le C(a/b)^{l-j}$ and
$w_{j,k}/w_{l,k}\le\sqrt{(2l+1)/(2j+1)}$. Also $\Re D_j\ge0$ and
\[
 |D_j|\le C(j+1)\frac{5^{2j+1}}{(2j-1)!!(2j+1)!!},
\]
because $|\Im T_j|/|T_j|$ is at most the sum of $|j_j|/|H_j|$ at the two radii. The left operator in (L7) has a bounded inverse in both norms uniformly in $k$ and small $a$. Indeed the diagonal entries have modulus at least one, and the normalized lower entries are bounded by $4|D_j|w_{j,k}/w_{j-2,k}\le C(j+1)|D_j|$ for $j\ge k+2$. Beyond a fixed row this is less than $1/2$, and the finitely many preceding recursions are bounded. The sum operator on the right has norm at most $C(a/b)^2$, by the ratio bounds for $l$ and for $l-2$. Thus for all sufficiently small $a$ the Neumann inverse exists in both norms with a uniform bound. Smooth actual traces have summable tails and yield $U$ in the $R=1$ space for each fixed $k$. The inverse at $R=2$ agrees with them whenever the data belong to that space.

Take a fixed $D=100b^2/a$ and suppose $W$ is regular on a neighborhood of the closed radius-$D$ ball with sup norm there at most $M$. For either inner or outer radius $r$, each spherical coefficient satisfies
\[
 w_{j,|m|}|[P_j^{|m|}]W_m(r)|\le C_D M(b/D)^j.
\]
This follows by separation and the fixed-$D$ large-degree expansion of $j_j(r)/j_j(D)$. For finitely many small degrees use any auxiliary radius below $D$ at which the regular radial function is nonzero. By (L6), only degrees $l\ge j$ in the $k+2$ expansion contribute to the degree $j$ projection in the $k$ expansion. Each such projection in normalized bases has modulus at most one. Thus $w_{j,k}|d_j|\le C_D M(b/D)^j$, and division by $T_j$ gives $\|P^{\rm in}\|_2\le C_a M$. The factorial ratios also give
\[
 w_{l,k+2}|A_l|\le C_a M(l+1)^2 2^{-l}.
\]
For order $k$ the same type of bound follows by projection from degrees at least $j$. This yields convergent smooth traces over all $k$ and continuous dependence on the incoming field in every trace Sobolev norm. In particular it gives a genuine outgoing realization via $H_j(r)/H_j(a)$ times the coefficients of $V(a)-W(a)$. Convergence to the boundary with derivatives follows by the Hankel recurrence and the exponentially decreasing coefficients. Since the tails in (L7) tend to zero, reconstruction by differences has exactly the stipulated $U_j$. This proves sufficiency as well as necessity of the inverse.

## 4. A meridian obstruction for the isolated solution

For $W=\lambda p$ only $k=0$ is driven. The plane wave expansion gives
\[
 d_j=\lambda(2j+1)i^j[j_j(b)-T_j j_j(a)].
\]
All azimuths outside $0,1,2$ vanish by the inverse and (L4). The traces indeed give smooth real $h_a,h_b$ in (L1). At each radius the mode $2$ vanishes to order at least two at the poles, with a smooth quotient by $1-t^2$, and the same then holds for the mode zero by the real-line equality. The dipole contributes a constant to $e^{-i\alpha-i\phi}V/\sqrt{1-t^2}$. The other two modes contribute a real combination of the smooth horizontal coordinate functions with smooth coefficients of $t$. This proves the isolated existence assertion.

Use centered far amplitudes in the convention $e^{ir}F/(4\pi r)$. Write $F=F_0(t)+e^{i\phi}F_1(t)+e^{2i\phi}F_2(t)$ for the isolated outgoing solution. We claim that if these amplitudes vanish at both $\phi=0$ and $\phi=\pi$ for all $-1<t<1$, the incident and outgoing parts are both zero. This statement includes the unknown dipole. At those two meridians the difference forces $F_1=0$ and the sum forces $F_0+F_2=0$.

To test the latter identity let $\lambda\ne0$ and put
\[
 B=b^2/a,\qquad q=(a/b)^2,\qquad Z_j=B^j/(2j+1)!! .
\]
For this paragraph the $U,A,D$ coefficients have $k=0$. As $j\to\infty$ at fixed $a$,
\[
 P_j^{\rm in}=-\lambda i^j\frac b{2a}Z_j(1+O(j^{-1})),\qquad
 U_j=-\lambda i^j\frac b{2a(1-q)}Z_j(1+O(j^{-1})),\qquad
 A_j=\lambda i^j\frac b{2a(1-q)}Z_{j-2}(1+O(j^{-1})).
 \tag{L9}
\]
The first estimate follows from (L8) and the large-degree formulas, since $j_j(a)$ is exponentially smaller than $j_j(b)/T_j$. For the second, move $\overline T_{j+2}U_j/T_j$ in (L7) to the left. The new diagonal is $1-q+O(1/j)$, bounded away from zero at high degrees. On a tail with norm $\sup |U_j|/Z_j$ the lower off-diagonal is $O(j^2|D_j|)$ and all higher entries together are $O(j^{-2})$, using $Z_{j+2}/Z_j=B^2/((2j+3)(2j+5))$. Fix the two preceding entries of the already constructed solution as data, then invert on this tail. Its unique solution lies in the earlier $R=2$ space and agrees there with the original tail. Indeed the same small-sum estimate of §3 works for the difference on a tail with zero preceding entries. The row formula now gives the second estimate, and taking differences gives the third.

Let $g_j=4\pi(-i)^{j+1}/H_j(a)$. The Legendre coefficients in the *same ordinary* basis are
\[
\begin{split}
 [P_j]F_0
   &=g_j\big[-j(j-1)A_j+2(2j+1)U_j-\lambda(2j+1)i^j j_j(a)\big],\\
 [P_j]F_2
   &=-j(j-1)\sigma g_j\overline A_j
       +2(2j+1)\sigma\sum_{l=j+2,j+4,\ldots}g_l\overline A_l .
\end{split}
\]
Here $A_0,A_1$ are taken zero. The first expression uses (L6) on the inner trace, the second uses it after the outgoing propagation. By (L9), $U_j/A_j=O(j^{-2})$, the regular incident term is negligible compared with $j(j-1)A_j$, and the higher $g_l A_l$ tail is $o(|g_j A_j|)$ by (L8)–(L9). Therefore the denominator below is nonzero for every sufficiently large $j$ and
\[
 \frac{[P_j]F_2}{[P_j]F_0}
   =\sigma\frac{\bar\lambda}{\lambda}(-1)^j+o(1).
 \tag{L10}
\]
Even and odd degrees cannot both give $-1$. If $\lambda=0$, all modes except the dipole are zero by §3 and $F_1=0$ disposes of it. This proves the claim. Reversing the azimuth orientation does not change these two meridians.

## 5. The two-center contradiction

Suppose that nonzero solutions exist along $L\to\infty$, with possibly varying phases and signs. Divide by a positive real number to make
\[
 |\lambda|+\|v_1(a)\|_{L^2(S^2)}+\|v_2(a)\|_{L^2(S^2)}=1 .
\]
A zero value before division would already force zero by outgoing uniqueness. Take a subsequence on which the signs, phase factors, $\lambda$ and the bounded dipole coefficients converge. The partner's outgoing field is $O_a(1/L)$ on each fixed radius-$D$ ball at the other center. To see this, propagate from $a$ to $2a$ by $H_j(2a)/H_j(a)$. The trace and normal derivative on $2a$ have bounded smooth norms by (L8) and the differentiated recurrence. Then use the outgoing Green formula there. Thus the regular inputs converge on the requisite balls to $\lambda_\infty p$. The inverse of §3 is continuous for the non-dipole modes, including variation of the phase factors in the forcing, so each trace converges strongly to that of an isolated solution. The limiting centered far amplitudes are also smooth limits, by the same representation on $2a$. At least one isolated response including its incident coefficient is nonzero by normalization.

But the projection of core $i$ in the azimuth of the *other* center $j$ must vanish at infinity by (L4). With the original fixed azimuth and centered far amplitude $F_i^{(L)}$ this means exactly
\[
 0=\int_0^{2\pi}e^{-is_j\phi}e^{\pm i L\sqrt{1-t^2}\cos\phi}
       F_i^{(L)}(t,\phi)\,d\phi,\qquad -1<t<1.
 \tag{L11}
\]
The sign is determined by the horizontal displacement; the conclusion is independent of it. With $\tau=\pm L\sqrt{1-t^2}$, the two leading terms after multiplication by $\sqrt{|\tau|/(2\pi)}$ are
\[
 e^{i\tau-i\,{\rm sgn}(\tau)\pi/4}F_i^{(L)}(t,0)
   - e^{-i\tau+i\,{\rm sgn}(\tau)\pi/4}F_i^{(L)}(t,\pi)
   +o(1).
\]
The error is uniform on compact subintervals of $(-1,1)$, since all angular derivatives are uniformly bounded. For the elementary asymptotic, integrate by parts away from the two stationary points. Near zero use the variable $2\sin(\phi/2)$ and its translated version near $\pi$, subtract the constant amplitude times an even cutoff, then integrate the remainder divisible by the new variable by parts. The constant terms are the two Fresnel integrals. For each $t_0\in(-1,1)\setminus\{0\}$, perturb $t_0$ by $O(1/L)$ to prescribe the phase $\tau-{\rm sgn}(\tau)\pi/4$ modulo $2\pi$, once as zero and once as $\pi/2$. The two equations force both limiting meridians to vanish at $t_0$, hence everywhere by continuity. Section 4 contradicts the nonzero limiting response. This proves the theorem.

## 6. Relationship to an actual crossed pair

This transfer solves the linear real displacements in (L1) for an isolated local model. It does not continue them to a nonlinear exact moving zero wall. Nor does a pair of translated copies of $U_*$ supply an exact two-center mixed starting field. The negative result uses only (L2), so it does not require such a starting point. A route asking for a common correction of this outgoing form in the indicated two-center geometry fails even with all angular rows available. A path with extra incident terms would have to remove their own projected contributions before (L4) and (L10) could be used. A bridge carrying additional sources outside the two balls is not covered by the model. These are material restrictions in transferring the calculation to a legal connected obstacle.

The projection by itself suggested a different step that does apply directly to the true walls. The [circular rigidity theorem](spectrum-load-rigidity.md) treats a locally rotating, meridionally accessible orthogonal crossing with exchanged profiles. It uses the prescribed plane at every angular order around a **nonparallel** axis and excludes matching in the specified radial one-circle class. It is independent of the two-center estimates here.
