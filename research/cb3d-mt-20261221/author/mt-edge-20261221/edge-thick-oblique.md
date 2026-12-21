# Finite families of genuinely oblique rays at the individual exponent with logarithmic loss

This is an author argument for the analytic estimates of the true Kelvin test space. It uses the definitions and normalization of kelvin.md and lattice.md in the sibling mt-20261221 directory. In particular the node kernels $Q_\rho$ below include the entire Helmholtz correction (L3) and the physical functionals are those of lattice.md §5. The verification here concerns the simultaneous dual system. The separate nonlinear and spectral construction in that directory is needed to apply it to an obstacle.

## 1. Statement

Fix any nonempty finite set $\mathcal M$ of the assigned directions, with cardinality $J$. For $m\in\mathcal M$ write
$$
 \gamma_m=\sin(\pi/(12(m+1))),\quad c_m=(1-\gamma_m^2)^{1/2},
 \quad \psi_m=\arcsin(c_m/\sqrt2),\quad
 \alpha_m=\frac{\pi}{2\psi_m},\qquad
 \beta_m=\frac{\alpha_m}{\alpha_m-1}.
$$
Thus $2<\alpha_m<3$, $1<\beta_m<2$. Choose any fixed $p_m>1$. We exhibit paired nodes on the prescribed progressions with at least
$$
 C_m H^{\alpha_m/3}/\log^{p_m}(e+H) \tag{O1}
$$
pairs of index at most $H$ on each of these directions, for all sufficiently large $H$ after fixing the scale $r>0$. All constants may depend on the finite family, its logarithmic exponents and the wall weight exponent $\lambda>1$.

Take the polynomial tests of kelvin.md §3, allowing the temporary enlargement through degree two. For every finite combination $q=q_{\rm pol}+\sum b_d Q_d$ of these polynomials and arbitrary nodes from this list put
$$
 \alpha=\max_m\alpha_m,\quad \beta=\min_m\beta_m,\quad
 T_y=(1+|y|)^{\alpha-1},\quad
 v_*(y)=(1+|y|)^{(B-3)/2}(|y_1|+T_y^{-1})^2 e^{-\Psi(|y|)}.
$$
With $W$ denoting the original Hilbert weight of (K1), the uniform assertions are
$$
 \|v_*q\|_2\asymp\|Wq\|_2,\qquad
 |q(y+i\theta)|\le C T_y v_*(y)^{-1}\|Wq\|_2,\qquad
 |\theta|\le c/T_y . \tag{O2}
$$
These hold at all sufficiently small $r$, with no dependence on the number or degrees of tests. One crucial distinction is that the high frequency estimate uses the angular separation of finitely many directions. No uniformity in their number or in a limit $\gamma_m\to0$ is asserted.

## 2. The quadrant dual and the precise tube

In this section $W_{\rm aux}$ is a harmonic function, distinct from the Hilbert weight. For complex variables $t,s$ consider
$$
 \mathcal T=\{\Re t>0,\ (\Re t)^2>(\Im t)^2+2(\Im s)^2\}.
$$
Introduce $Z=t^2+s^2$, $v=s/\sqrt Z$. The defining inequality is $\Re Z>|s|^2$, equivalently $|\arg Z|<\pi/2$, $|v|^2<\cos(\arg Z)$ with the chosen component $\Re t>0$. The square root uses the right half-plane branch. In particular the line $(t,s)=(c_m\rho,\gamma_m\rho)$ has $Z=\rho^2$, $v=\gamma_m$ and $|\arg\rho|<\psi_m$ since $\cos(2\psi_m)=\gamma_m^2$.

Let $G$ be holomorphic on this tube, with the boundary bounds specified below. The Cauchy solution of the harmonic equation in $(t,x,s)$ with zero value and derivative $G$ at $x=0$ is initially
$$
 W_{\rm aux}(t,x,s)=x\,\operatorname{avg}_{\omega\in S^2}
          G(t+ix\omega_1,s+ix\omega_2)
$$
as in lattice.md §3.2. The undeformed formula need not be valid at $|x|=t$. To continue it to $0\le x<t$, write $(\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)$ with $0\le h\le1$. For each $h$ deform the angular contour to
$$
 \varphi+i\chi(\varphi),\qquad
 \sinh\chi(\varphi)=\sin\varphi,\qquad 0\le\varphi\le2\pi .
$$
The contour differential is $(1+i\chi'(\varphi))\,d\varphi$ with bounded factor. At $X=xh$ and
$$
 t'=t+iX\cos(\varphi+i\chi),\qquad s'=s+iX\sin(\varphi+i\chi)
$$
one has $\Re t'=t+X\sin^2\varphi$ and
$$
 (\Re t')^2-(\Im t')^2-2(\Im s')^2
     =t^2-X^2+2X(t-X)\sin^2\varphi .
$$
Thus the deformed contour lies in $\mathcal T$ for $x<t$ and in its closure up to $x=t$. For sufficiently small $x$ the interpolation from the real circle to this contour stays in the tube and the end segments cancel by periodicity. Thereafter the deformed integral is real analytic for $x<t$ by compactness of the contours locally in the open region. It is the harmonic continuation from small $x$ by the identity theorem. Use oddness for $-t\le x<0$. Along all these contours
$$
 |t'^2+s'^2|\asymp (t+|s|)^2 .
$$
Indeed use homogeneity on $t+|s|=1$. Vanishing would give $s'=0$ by $\Re Z\ge |s'|^2$, then $t'=0$, inconsistent with $\Re t'\ge t$ and the normalization.

For each $G$ used below the integrand and its first derivatives are bounded up to the contour endpoint, rapidly decreasing at infinity, with the boundary norm estimates made explicit below. Thus $h_G(u,s)=W_{\rm aux}(u/\sqrt2,u/\sqrt2,s)$ for $u>0$, extended oddly, is an admissible dual. By the Poisson and odd reflection calculation of lattice.md §3.2, including (L3), it obeys
$$
 \langle h_G,Q_\rho\rangle=\frac{\rho^3}{2}
   \left[G(c_m\rho,\gamma_m\rho)
    +\int_0^1 L_\rho(b)b^{-3}G(c_m\rho/b,\gamma_m\rho/b)\,db\right]. \tag{O3}
$$
The pairing here is bilinear. By Green's formula on the quadrant it annihilates all allowed polynomial terms except possibly $u$ and $us$. Indeed even terms in $u$ vanish by oddness. In the constrained degrees the odd-in-$u$ part of the corresponding harmonic is odd in both $a,u$ and antisymmetric under their interchange by orthogonality to the symmetric subspace. Its two boundary values are zero and its two derivative pairings with the antisymmetric $W_{\rm aux}$ coincide. Their sum vanishes by Green, using bounded first derivatives near the edge and rapid decay at infinity.


For the two exceptional coefficients use the polynomial
$$
 P_{\rm all}(t,s)=\prod_{j\in\mathcal M}(s-\gamma_j t/c_j)
$$
and the two functions
$$
 e^{-Dt-At^2-Cs^2}P_{\rm all}(t,s)^2\,s^h,\qquad h=0,1 ,
$$
with $D,C>0$ and $A>C$ fixed. They are entire and one can use the undeformed sphere integral, whose integrand has Gaussian decay in real $s$ and exponential decay in $t$ because $t^2-x^2\omega_1^2\ge x^2\omega_2^2$. In particular $\|h_G/v_*\|_2<\infty$. Both annihilate all poles by (O3). Their moments against $u,us$ form, up to a common nonzero scalar, the real Gram matrix for $1,s$ with measure
$$
 t^2 e^{-Dt-At^2-Cs^2}P_{\rm all}(t,s)^2\,dt\,ds,\quad t>0 .
$$
To see this, integrate in $s$ first at $x=t$. The shift $s\mapsto s+it\omega_2$ leaves the integral unchanged, and its extra term for the $us$ moment is odd in $\omega_2$. Then rotate $t(1+i\omega_1)$ to the positive real ray. The contour at infinity is harmless up to angle $\pi/4$ by the linear exponential. The angular weight is $\tfrac12\int_{-1}^1 (1+ib)^{-3}db=1/4$. The Gram matrix is positive definite. Thus the two exceptional coefficients are bounded by $C\|v_*q\|_2$ without assuming an estimate on any pole coefficient.

## 3. Extending one angular trace by Mellin inversion

Fix one $m$ and omit its subscript from $c,\gamma,\psi$, writing $\alpha_0=\alpha_m$ and $p=p_m$. Put $\vartheta=2\psi=\arccos\gamma^2$. Suppose $f(\rho)$ is holomorphic on $|\arg\rho|<\psi$ and smooth up to its sides away from zero. In the variable $w=\log\rho^2$, suppose the function $F(w)=f(e^{w/2})$ and all its derivatives decay integrably and uniformly on $|\Im w|\le\vartheta$, tending to zero at both ends. Specifically below each of these integrals is bounded by $C_j M$, for a common size $M$. Contour shifting in the Fourier transform of $F$ on the real axis and integrating by parts $N$ times on the sides gives
$$
 |\widehat F(\nu)|\le C_N M e^{-\vartheta|\nu|}(1+|\nu|)^{-N}.
$$
For example one may shift first to the interior and use the uniform estimates as the side is approached.


Take $n(\nu)=\lceil 2|\nu|\cot\vartheta\rceil$ and use
$$
 \mathcal E f(Z,v)=\frac1{2\pi}\int_{\mathbb R}
       \widehat F(\nu)e^{i\nu\log Z}(v/\gamma)^{n(\nu)}\,d\nu .
$$
For $\omega=|\arg Z|$, the maximum over $[0,\pi/2)$ of
$$
 |\nu|\omega+|\nu|\cot\vartheta\log(\cos\omega/\gamma^2)
$$
occurs at $\omega=\vartheta$ with value $|\nu|\vartheta$. Rounding up costs at most $1/\gamma$. Hence the integrand on the full tube is dominated by an integrable majorant and the result is bounded by $C M$, holomorphic there and continuous on the indicated boundary away from $Z=0$. The same holds for any fixed derivatives in $\log Z,v$. Indeed, after $j$ derivatives in $v$ there are only powers with $n\ge j$, multiplied by at most $C_j(1+|\nu|)^j$. If $n-j$ is smaller than $2|\nu|\cot\vartheta$, lower $|\nu|$ in the maximization by a fixed constant depending on $j,\gamma$, absorbing the bounded change in the angular exponential. The remaining bounded $\nu$ interval is elementary. On the selected ray $v=\gamma$ the extension equals $f(\rho)$ by Fourier inversion.

Let $P_m$ be $P_{\rm all}$ with the $m$-factor removed, and use
$$
 G(t,s)=P_m(t,s)\,Z^3 e^{-D t}\phi(s)\,\mathcal E f(Z,v) . \tag{O4}
$$
Here $\phi$ is the entire function in lattice.md §3.1 with $1<\lambda_0<\lambda$, nonzero and with bounded logarithmic derivative on a strip about the real axis. In particular $|\phi(s)|\ge e^{-C(1+|s|)}$ there and
$$
 |\phi(S+iV)|\le C\exp(C|V|-c|S|/\log^{\lambda_0}(e+|S|)).
$$
The bound holds for its first derivative by Cauchy. On the deformed contours $\Re t'\ge t$, $|s'-s|\le C' t$. With $D$ sufficiently large all estimates in §2 hold, and
$$
 \|h_G/v_*\|_2\le C M .
$$
Indeed the exponential in $t$ absorbs the imaginary growth and all polynomial losses when $|s|\le 2C't+1$. Outside this region the faster seam decay remains. Near the origin $Z^3$ absorbs all first derivative costs by $|Z|\asymp(t+|s|)^2$. The multiplier $P_m$ annihilates every other direction exactly, also under the $b$ integral in (O3). On direction $m$ the restriction is
$$
 G(c\rho,\gamma\rho)
    =\kappa_m \rho^{J+5}e^{-Dc\rho}\phi(\gamma\rho) f(\rho),\quad
 \kappa_m=\prod_{j\ne m}(\gamma-c\gamma_j/c_j)\ne0.
$$


## 4. Paired interpolation up to a logarithmic loss

Use
$$
 \Lambda(\rho)=\log(K+\rho),\quad
 w(\rho)=\rho^{\alpha_0}/\Lambda(\rho)^p,\quad
 E(\rho)=\rho^{\alpha_0}/\Lambda(\rho)^{p-1}
$$
on $|\arg\rho|\le\psi$ with principal powers and a fixed large $K$. The sampling coordinate $w(\rho)$ is distinct from the logarithmic variable in §3. It increases on the positive axis. At large radii on this closed sector
$$
 \Re E(\rho)\ge c |w(\rho)| . \tag{O5}
$$
Indeed by conjugation consider $0\le\arg\rho\le\psi$. The argument of $E$ is $\alpha_0\arg\rho-(p-1)\arg\Lambda(\rho)$. For angles bounded away from $\psi$ it has fixed cosine margin. On the remaining interval $\arg\Lambda(\rho)\asymp1/\log|\rho|$ and $\alpha_0\psi=\pi/2$, giving (O5).

Write $R_i=w^{-1}(i)$ for large integers on the positive axis. Choose $\rho_i^\pm$ from the exact progression for this fixed $m$ as in lattice.md §1 by rounding toward $R_i$. Since the spacing is $O_m(r^3/R_i^2)$, we have
$$
 w_i^\pm=w(\rho_i^\pm),\qquad
 |w_i^\pm-i|\le C_m r^3 R_i^{\alpha_0-3}/\log^p R_i
                  \le C_m' r^3 i^{-\epsilon_m}
$$
for some $\epsilon_m>0$, and $\Delta_i=\rho_i^+-\rho_i^-\asymp r^3/R_i^2$. In particular these are disjoint pairs. Distinct directions use distinct progressions. Taking $i\le w(c' r H^{1/3})$ with small $c'>0$ proves (O1). The index sum on each direction at the angular exponent is finite since
$\sum R_i^{-\alpha_0}<\infty$. All larger reciprocal powers converge too.

Define
$$
 D_i(w)=(w-w_i^-)(w-w_i^+),\quad
 B(w)=\sin^2(\pi w)\prod_{j\ge i_0}\frac{D_j(w)}{(w-j)^2},
 \quad B_i=B/D_i .
$$
Away from disks of radius $1/8$ about the centers the product factor is bounded above and below by positive constants by splitting the sum of $j^{-\epsilon_m}/|w-j|$ into $j<|w|/2$, comparable $j$ and $j>2|w|$. The middle part costs $O(|w|^{-\epsilon_m}\log(e+|w|))$ for large $|w|$. Removal of the $i$ factor gives uniform upper and lower bounds for $B_i$ on $|w-i|\le1/4$.


Use
$$
 f(\rho)=e^{-A E(\rho)} B(w(\rho))
       \sum_{j\ge i_0}\frac{\alpha_j+\delta_j(w(\rho)-w_j^-)}
                               {D_j(w(\rho))},
 \qquad M=\sup_j j(|\alpha_j|+|\delta_j|).
$$
The product before the exponential is entire in $w$ with bound $CM\exp(2\pi|\Im w|)$ by the same sum with $j^{-1}$ and removable singularities. The same bound holds for fixed order derivatives in $w$ by Cauchy. Near zero the function before the exponential is $O(M|w|^2)$. All logarithmic derivatives of $w,E$ are polynomially bounded at infinity and $O(|\rho|^{\alpha_0})$ near zero. Thus for sufficiently large fixed $A$, (O5) yields all the hypotheses of §3, including integrability of every derivative on the boundary lines.

On $|w-i|\le1/4$ take the local holomorphic inverse $\rho=\rho(w)$, with $|\rho-R_i|\le C R_i/i$. For justification, $w(R_i z)/i$ tends locally uniformly to $z^{\alpha_0}$ near $z=1$ with uniformly nonzero derivative there on a sufficiently small fixed disk, and the image contains a fixed neighborhood of 1. In (O3) divide by
$$
 \tfrac12\kappa_m\rho^{J+8} e^{-Dc\rho-AE(\rho)}\phi(\gamma\rho) B_i(w).
$$
All factors are nonzero there since $|\Im\rho|\le C R_i/i\to0$. The direct term in the value and the divided difference in $w$ at the pair gives $(\alpha_i,\delta_i)$. The normalized integral on this disk costs at most
$$
 C M r^2 R_i^{-2}
 \int_0^1 b^{-J-7}
       \exp[-c E(R_i)(b^{-\alpha_0/2}-1)]\,db
 \le C' M r^2/(R_i^2 E(R_i)). \tag{O6}
$$
Here $b^{-J-7}$ covers $b^{-3}$, the factor $b^{3/2}$ from $L_\rho$, and $b^{-J-5}$. To verify the exponent, $\rho$ has angle $O(1/i)$. On $b\in[1/2,1]$ one has $|\Im w(\rho/b)|\le C$ by the logarithmic derivative bound. On $0<b<1/2$ it is $\le C|w(\rho/b)|/i$. On the whole range the real growth of $E$ on the near-real ray satisfies
$$
 \Re(E(\rho/b)-E(\rho))\ge c E(R_i)(b^{-\alpha_0/2}-1).
$$
Indeed $\Re(z E'(z))/\Re E(z)\ge\alpha_0/2$ there for large $i$. For $b<1/2$ the difference is at least a fixed fraction of $|E(\rho/b)|$, absorbing the possible growth of $B$ and the meromorphic sum. The $\phi$ ratio costs at most $C\exp(CR_i(b^{-1}-1))$ by the strip logarithmic derivative when $b\ge1/2$, and by the real-axis lower bound and global upper bound otherwise. The negative linear exponent with $D$ large absorbs this. This proves (O6) including holomorphic dependence on the disk.


Cauchy estimates control the divided difference by the same majorant up to a constant. Since $i=w(R_i)$, the map on sequences differs from the identity by an operator of norm $O(r^2)$. For the single paired targets $(1,1)$ or $(0,\Delta_i)$ and zeros elsewhere, use the analytic target $1$ or $\rho(w)-\rho_i^-$ divided by the displayed normalization. Cauchy bounds give sequence norm $\le C\exp(C E(R_i))$. The Neumann inverse and (O4) therefore supply the same cost for the dual. Normalize $\|v_*q\|_2\le1$. Combining with the exceptional coefficient estimates of §2 gives
$$
 |b_i^-+b_i^+|+|\Delta_i b_i^+|\le C e^{C E(R_i)} . \tag{O7}
$$
This proves linear independence in the sense of separating each pole coefficient from the polynomial span and all other poles. In particular one has the coarser cost $\exp(C\rho_i^{\alpha_m})$ on each direction.

## 5. Propagating the actual Fourier multiplier on a complementary sector

Use Fourier phase $-i(ku+ls)$, $D_0=\sqrt{k^2+l^2}$, and put
$$
 z=(D_0+ik)/\sqrt2,\qquad b_0=(D_0-ik)/\sqrt2,\qquad
 P=c z+i\gamma l .
$$
Here $P$ concerns the selected direction. On this direction the full transform of the pole terms is $b_0 f_0(P)$ where
$$
 f_0(P)=\sum_{d\ {\rm on}\ m} b_d\rho_d^3
 \left[e^{-P\rho_d}+\int_0^1 L_{\rho_d}(b)b^{-3}
                          e^{-P\rho_d/b}\,db\right]. \tag{O8}
$$
Indeed (L3) follows the very same ray through every scaling and the Fourier transform of the uncorrected kernel is $\rho^3 b_0 e^{-P\rho}$. In this section $f_0$ is independent of the interpolation function $f$ above.

Let
$$
 \theta=\frac\pi2-\psi,\qquad
 \tan\theta=\sqrt{1+\gamma^2}/c,\qquad
 \beta_m=\pi/(2\theta).
$$
First we prove
$$
 |f_0^{(J-1)}(P)|\le C,\qquad P=X+iY,\quad
 X\ge A_0+\cot\theta |Y|, \tag{O9}
$$
for a fixed sufficiently large $A_0$. For this purpose set
$$
 L=2\gamma Y/(1+\gamma^2),\qquad z(l)=(P-i\gamma l)/c .
$$
For real $|l-L|\le1$ write $z(l)=A+iB'$. Direct calculation gives
$$
 A^2-(B')^2-l^2/2=
 [X^2-c^2Y^2/(1+\gamma^2)-(1+\gamma^2)(l-L)^2/2]/c^2 .
$$
It follows that $A-|\Re\sqrt{l^2-z(l)^2}|\ge c' A_0$ there. In detail, $A\asymp |P|$, and for $\zeta=z(l)^2-l^2/2$ the inequality
$(\Re z(l))^2-(\Re\sqrt{l^2-z(l)^2})^2\ge\Re\zeta$
follows by subtracting the squared real parts using $|l^2/2+\zeta|\ge|l^2/2-\zeta|$.


Choose a smooth unit integral function $\chi$ supported in $[-1,1]$ with
$$
 \|\chi^{(n)}\|_\infty\le C^{n+1}n!\log^{\lambda_0 n}(e+n).
$$
The summable box convolution of kelvin.md §1 has this property by differentiating $n$ separate factors and estimating the next factor in supremum norm. Use
$$
 G(t,s)=P_m(t,s)\int \chi(l-L)e^{-z(l)t-ils}\,dl .
$$
The harmonic Cauchy solution for one exponential without the polynomial is
$$
 e^{-zt-ils}\frac{\sinh(x\sqrt{l^2-z^2})}{\sqrt{l^2-z^2}}. \tag{O10}
$$
To multiply the data by $P_m(t,s)$, apply $P_m(-\partial_z,i\partial_l)$ with $z,l$ independent before setting $z=z(l)$. The quotient is entire in $l^2-z^2$. In fixed small complex perturbations of $l,z$ the margin in (O9)'s calculation stays uniformly positive. Indeed the derivative of the square root is bounded when its modulus is a fixed fraction of $|P|$ or larger. For smaller modulus, the margin is already a positive fraction of $|P|$ and any such perturbation changes the square by only $O(|P|)$. Cauchy therefore bounds the differentiated factors, after extracting $e^{-ils}$, by a fixed polynomial in $t,|s|$ times $e^{-c t}$ for $|x|\le t$ on a fixed complex disk in $l$ about each real integration point. Here the factor $e^{-ils}$ is extracted before taking this disk bound, with its derivatives represented as polynomial factors in $s$. The quotient estimate uses its integral as $x\int_0^1\cosh(bx\sqrt{l^2-z^2})\,db$.

Further derivatives of order $n$ in the integrated variable $l$, after the substitution, cost $C^{n+1}n!$ on the smaller disk. Integration by parts against $e^{-ils}$ with $n$ a small constant times $|s|/\log^{\lambda_0}(e+|s|)$ gives rapid decay $\exp(-c|s|/\log^{\lambda_0}(e+|s|))$. A fixed first spatial derivative may introduce polynomial factors in $|P|$, which cause no problem in the Green identity at each fixed $P$. The undifferentiated dual has uniform $\|h_G/v_*\|_2\le C$. All other directions vanish from (O3), and on this one $P_m$ supplies $\kappa_m\rho^{J-1}$ also at each scaled radius. Thus (O3) equals $\kappa_m(-1)^{J-1}f_0^{(J-1)}(P)/2$ after summing the poles. The bounds for the exceptional coefficients establish (O9).


We next remove near radii and use a Cauchy correction to obtain the endpoint exponent without a loss at every scale. Write $N=J-1$, $\beta_0=\beta_m$, and on the translated sector in (O9) let
$$
 H(P)=(P-A_0)^{\beta_0}.
$$
Its real part is nonnegative and zero on the boundary. Use a smooth radial partition $\chi_j(P)$ with bounded overlap on $1+|P|\asymp T_j=2^j$, $\bar\partial\chi_j=O(T_j^{-1})$, $j\ge0$. Let $F_j$ be $f_0^{(N)}$ omitting pairs whose first radius is at most $\epsilon T_j^{\beta_0-1}$, with sufficiently small fixed $\epsilon>0$. On the support of $\chi_j$ an omitted pair contributes at most
$$
 C\exp(C\rho_i^{\alpha_m}-c T_j\rho_i)
       \le C' e^{-c'T_j\rho_i}, \quad \rho_i=\rho_i^- .
$$
Here use (O7) in the paired decomposition, the mean value theorem in $\rho$ and $X\gtrsim |P|$. The integral in (O8) and one radius derivative obey the same estimates with a polynomial loss absorbed in the exponential, since $|L_\rho|+|\partial_\rho L_\rho|\le C b^{3/2}$ and $e^{-X\rho/b}$ absorbs every fixed negative power. The inequality uses $(\beta_0-1)(\alpha_m-1)=1$. Each shell has polynomially many nodes. On overlaps the differing groups are at radii comparable to $\epsilon T_j^{\beta_0-1}$, so
$$
 |F_j-F_{j'}|\le C e^{-c''T_j^{\beta_0}} .
$$
Now use $U=e^{\kappa H}\sum_j\chi_j F_j$ with $\kappa>0$ sufficiently small. This vanishes at infinity for each finite list, is bounded uniformly on the boundary by (O9) and the omitted-group estimate, and satisfies $|\bar\partial U|\le C\exp(-c'''T_j^{\beta_0})$ on each support by the difference estimate. Extend the area density $\bar\partial U$ by zero, take its Cauchy transform with kernel $1/(\pi P)$, and subtract the transform from $U$ in the sector. The transform is uniformly bounded by the uniform $L^\infty$ and $L^1$ bounds of the density, continuous by local integrability and translation continuity of the kernel on compact sets and vanishes at infinity for each finite list. The remainder is holomorphic, so the maximum principle gives a uniform bound throughout. Restoring the transform and then the omitted pairs gives
$$
 |f_0^{(N)}(P)|\le C(e^{-\kappa\Re H(P)}+e^{-c|P|}). \tag{O11}
$$
The bound holds for $f_0$ itself with adjusted constants. When $N>0$, integrate $N$ times to the right to infinity. Each finite list decays with all the needed derivatives there, and
$\partial_X\Re H\ge c|P-A_0|^{\beta_0-1}$
because $(\beta_0-1)\theta<\pi/2$. Along a segment of positive real length $h$ the integrated increase is at least $c' h^{\beta_0}$, so all factors in the integration are harmless.


## 6. Returning to the actual two-dimensional frequencies

Use a smooth cutoff $\chi_1$ equal to 1 on $[-1,1]$, supported on $[-2,2]$, with the derivative bounds used in §5. Denote by $K_T$ the inverse Fourier kernel of $\chi_1(k/T)\chi_1(l/T)$ with the normalization giving integral one. Consider the difference of scales $2T,T$, written as the two products
$$
 [\chi_1(k/(2T))-\chi_1(k/T)]\chi_1(l/(2T))
 +\chi_1(k/T)[\chi_1(l/(2T))-\chi_1(l/T)].
$$
On their supports $|k|+|l|\asymp T$ for real variables. Set $d_T=T^{2-\beta}$, where $\beta=\min_m\beta_m>1$ as in §1. Deform $k$ to $k-i y'$ for $0\le y'\le d_T$. The quantities $D_0,z,b_0$ are analytic on this deformation and on fixed small complex disks in $l$, with magnitude $\le CT$ and first derivatives $O(1)$ for large $T$, by scaling and distance from the branch locus. For real $l$ and on the bottom contour
$$
 X=\Re P=c(D_0(k,l)+d_T)/\sqrt2+O(d_T^2/T),\qquad
 Y=\Im P= c k/\sqrt2+\gamma l+O(c d_T/\sqrt2)+O(d_T^2/T),
$$
where the first-order change in $Y$ is exactly $-ckd_T/(\sqrt2 D_0(k,l))$. At real frequencies $\left| c k/\sqrt2+\gamma l\right|\le D_0(k,l)\sqrt{1+\gamma^2}/\sqrt2$. Since $\cot\theta<1$ for each of these finitely many directions, it follows that
$$
 X-A_0-\cot\theta|Y|\ge c' d_T,\qquad
 \Re H(P)\ge c'' d_T T^{\beta_m-1}\ge c'' T
$$
for sufficiently large $T$. The second inequality follows by comparing cosine to angular distance from either boundary in the sector map. Thus (O11) gives an actual pointwise Fourier bound $Ce^{-cT}$ on the bottom contour, summed over the finite family and including the common factor $b_0$.

Near the real axis we need a different bound to control the cutoff error. We give it in integrated form for the whole pole sum $F_{\rm full}(k,l)=b_0\sum_m f_{0,m}(P_m)$, where here $P_m$ denotes the frequency parameter in (O8), and not the polynomial of §3. For any packet $\phi_1(l)$ supported on $|l-L|\le1$ in the frequency region and with derivative estimates
$|\phi_1^{(n)}|\le M C^{n+1}n!\log^{\lambda_0 n}(e+n)$, one has for $0<y'\le d_T$
$$
 \left|\int\phi_1(l)F_{\rm full}(k-i y',l)\,dl\right|
 \le C T M\,\exp\!\left[C\exp(C\min(1,y')^{-1/\lambda})\right]. \tag{O12}
$$


Indeed take the integral of (O10) against $2b_0\phi_1(l)$, setting $z=(D_0+i(k-iy'))/\sqrt2$ at the shifted frequency. The square root in (O10) is $b_0=(D_0-i(k-iy'))/\sqrt2$, with $\Re b_0\asymp T$, and $\Re z-\Re b_0=\sqrt2 y'$ on real $l$. On complex disks of radius $h\le h_0$ in $l$ the margin decreases by at most $C h$. Thus on $|x|\le t$ the multiplier excluding $e^{-ils}$ and the packet has derivatives of order $n$ in the real integration variable bounded by
$$
 C^{n+1} T(1+t)e^{-c y't}(1+n+t)^n,
$$
by Cauchy at radius $\min(h_0,n/(1+t))$ for $n\ge1$. Integration by parts gives the additional factor
$C[C'(1+t+n\log^{\lambda_0}(e+n))/|s|]^n$
over the undifferentiated bound with the packet constant. For $|s|\ge C''(1+t)$ take $n$ a sufficiently small constant times $|s|/\log^{\lambda_0}(e+|s|)$ rounded down. This yields the faster seam decay $\exp(-c|s|/\log^{\lambda_0}(e+|s|))$. For bounded $|s|/(1+t)$ the weight costs at most a polynomial times $\exp(\Psi(C'''(1+t)))$. Splitting the $t$ integral at $\exp(C\min(1,y')^{-1/\lambda})$ proves the bound in (O12) for the dual norm $\|h_G/v_*\|_2$ and its exceptional moments, since beyond this point $e^{-c y't}$ absorbs the weight and the polynomial. First spatial derivatives have rapid decay at fixed $y',T$. Formula (O3) and §2 now imply (O12).

For clarity use the following almost analytic extension for each cutoff $\psi(k/T)$ in the first frequency coordinate. In scale-one variables $u+i\tau=(k-i y')/T$ set
$$
 \widetilde\psi(u+i\tau)=\sum_{n\ge0}
 \frac{\psi^{(n)}(u)}{n!}(i\tau)^n
       \chi_1(C_2\tau\log^{\lambda_0}(e+n)).
$$
With sufficiently large $C_2$ the terms are bounded by $C2^{-n}$ on their supports. The extension is bounded, has unchanged real support, and its $\bar\partial_k$ is bounded by
$$
 C\exp[-\exp(c(T/y')^{1/\lambda_0})].
$$
Indeed the formal series derivatives cancel except at successive cutoff differences and derivatives, supported only for $n\ge\exp(c_0|\tau|^{-1/\lambda_0})$. Their size is at most a polynomial in $n$ times $2^{-n}$ by increasing $C_2$ once. The same estimates give $C^1$ matching at zero.


In Fourier inversion at $y+i\eta$, shift the first coordinate while keeping $l$ real. For the error integral split the $l$ variable into unit packets, for example by convolving a tiling by equal interval indicators with a fixed smooth unit kernel of the above derivative class. The packet constants including the second cutoff and inverse Fourier phases are bounded by
$$
 M\le C\exp(C(1+|y|)+d_T|y|+CT|\eta|).
$$
This follows by using a fixed small complex disk in $l$ for the exponential before multiplying by the smooth factors. The contour formula with the $\bar\partial_k$ error can be applied first for every fixed $l$ and then integrated. By (O12), $\lambda_0<\lambda$, and $T/d_T=T^{\beta-1}\to\infty$, the almost analytic error absorbs the double exponential in (O12), every polynomial cost and an extra $\exp(cT)$ uniformly on $0<y'\le d_T$. The shifted integral uses the pointwise bottom bound. Polynomial Fourier distributions vanish on these bands. Hence
$$
 |[(K_{2T}-K_T)*q](y+i\eta)|
 \le C\exp(C(1+|y|)+d_T|y|+CT|\eta|-cT).
$$
Taking $T\ge C_3(1+|y|)^{\alpha-1}$ makes the first two positive costs at most $cT/2$ for sufficiently large $C_3$, since $(\alpha-1)(\beta-1)=1$. For sufficiently small fixed $|\eta|$ the remaining dyadic bands have a summable exponential bound. Fourier inversion on the real plane followed by normal convergence near it gives
$$
 |q(y+i\eta)-(K_T*q)(y+i\eta)|\le C'e^{-c'T}.
$$
The finite pole parts are analytic on a common strip by the positive lower bound on their radii, and the low cutoff reproduces polynomials.

## 7. Local norm, physical interface and limits

For $T=C_3 T_y$ and $|\eta|\le c/T_y$, the low kernel is bounded by
$$
 C T^2\exp[-c T|y-y'|/\log^{\lambda_0}(e+T|y-y'|)]
$$
by scaling and integration by parts. The ratio of the two weights in either order at $y,y'$ is bounded by a polynomial in $1+T|y-y'|$ times $e^{\Phi(|y-y'|)}$. Indeed the scales have ratio bounded by a power of $1+|y-y'|$ and the seam factors are regularized at scale $T_y^{-1}$. Thus the kernel absorbs this cost. Weighted Cauchy–Schwarz proves (O2) initially with right side $\|v_*q\|_2$. On real points and for that norm normalized to one, Cauchy–Schwarz against the remaining integrable kernel bounds $|v_* q|^2$ by a constant times its convolution with this variable kernel plus $Ce^{-c'T}$. Integrate over $|y_1|\le h/T_y$, $0<h<1$. When $|y-y'|\le1$ the scales are comparable so the kernel integral in $y$ is $O(h)$ by dilation. For $|y-y'|>1$ use the uniform bound $C(1+|y-y'|)^{-4}$ and strip width $\le2h$. The remainder has the same integral bound. Choosing $h$ small and comparing weights outside this strip proves the norm equivalence, completing (O2).


Here are the changes needed for the nonlinear application of square.md §6. This application assumes the receiver, finite calibration, wall chart and true Green identity of that manuscript and its dependencies.

* In (K4) the interval $1/2\le t\le1$ uses dilation $\|v_*(y)q(ty)\|_2\le C\|v_*q\|_2$ and Minkowski. The pointwise factor $T_y$ should not be used there. Away from that interval the gap in $\Psi$ absorbs any fixed polynomial losses. The Taylor coefficient bounds hold on a fixed disk near the origin by (O2), with a fixed exponential cost in degree, as required by the small arguments in (K6). Near a real $\xi$ the analytic radius in inverted coordinates may be taken $c\min(R,(1+R)^{1-\alpha})$ with $R=|\xi|$. Thus in (K5) take $\delta_Y=c r/[R(1+R)^\alpha]$ and the pointwise multiplier $C(1+R)^C e^{\Psi(R)}$. The extra costs in the quadratic and Gaussian remainders are fixed polynomials at large $R$. The same exponential domination applies to all the fixed-order wall displacement estimates and leaves the small-$R$ orders unchanged.
* An additional low-order correction matters here. Take the finite low space to be all polynomial tests through degree two and both degree-three monomials even in $u$, namely $u^2s,s^3$. The latter are already allowed. In fact the corresponding odd-in-$a$ harmonic polynomials are even in $u$ and therefore orthogonal to every invariant polynomial odd in $a$ and $u$. By the harmonic pairing in kelvin.md §3 the exact low graph makes the real pressure equal to $Y_1$ through degree two. Its homogeneous cubic part is odd in $Y_1$. To verify the last assertion, the even-in-$u$ degree-four harmonics odd in $a$ are all generated by those two normal derivatives. They are orthogonal to the odd-in-$u$ harmonics. Lower regular terms only contribute the degree-two leading harmonic $au$ times a radial correction, still odd in $u$. The flat wall contributes no further Taylor terms. Thus for the true wall factor in (K13)
$$
 Q_p(Y)=Y_1+Y_1 A_{2,p}(Y)+O(|Y|^4),
$$
where $A_{2,p}$ is homogeneous quadratic with bounded coefficients. Its coefficient differences and the differences of the weighted fourth-order remainders are controlled by $Cr^{m_{\rm wall}-J_{\rm reg}}\|p-p'\|_{\mathcal H}$ as in square.md, taking the fixed regularity cost $J_{\rm reg}$ sufficiently large for $C^4$ pressure control before choosing the wall power $m_{\rm wall}$. The labels on these two exponents distinguish them from the direction labels here.


  With $Y=r\xi/R^2$, replacing $Q_p/r$ by $\xi_1/R^2$ in (K13) costs the multiplier
$$
 C (r^2|\xi_1|^4+r^3|\xi_1|^3) R^{B-5} e^{-2\Psi(R)}
 \le C' r^2 v_*(\xi)^2 .
$$
  Indeed at $R\ge1$ the quotient is bounded by $C R^{-2}(r^2+r^3T_\xi)$, and $\alpha<3$. At $R\le1$ use $B\ge8$. The difference bound has the same dominance with the small Lipschitz factor. If only the preceding quadratic pressure constraint were used, the crude cubic remainder would instead cost $r^2 T_\xi/R$ at infinity and this would not be uniform for $\alpha>2$. The use of both even-in-$u$ cubic rows avoids this loss without adding new exceptional moments to §2.
* The low equations away from the exact graph still involve only a fixed polynomial space of degree at most three, so the low-graph contraction retains the strict exponential surplus. The auxiliary parameter continuity uses the fourth-order remainder and the same multiplier bound. At the calibrated center the added two rows already belong to the finitely calibrated allowed rows, enlarging the fixed order if necessary. The low-degree subtraction for each new pole uses exactly lattice.md §5, since its source derivative is normal to the mirror. In particular every node equation is still $r\partial_x\Re U_A$ at the prescribed physical point, with no smoothing of a physical observation.

For a fixed finite family the individual exponent has thus been reached with the logarithm in (O1) at the level of the weighted estimates. The excluded exponent $p_m=1$ is material. On each fixed ray the selected reciprocal sum at the exact angular exponent converges. The argument gives no identity theorem for the actual field and no estimate uniform over an accumulating family of slopes.
