# Two crossing radial walls, their actual mixed illumination and the loss of a second even phase

Author-side calculations at unit frequency. Use $X=(x,y,z)$, $r=|X|$, $\chi=x/r$, $\theta=\operatorname{atan2}(z,y)$ around the $x$-axis and $R(x,y,z)=(-x,-y,z)$. All incident fields in the construction are specified explicitly below. None is the prescribed single plane.

**Results.** The proposed construction works with a check on the inward zero. A fixed additive margin of ten beyond the larger turning radius alone does not ensure this zero for unbounded degree. Under the corrected condition it gives one exact pair of distinct smooth transverse walls common to two linearly independent mixed illuminations, even for the odd illumination under the half-turn. Only one real phase in their span is even. Sections 5–7 analyze extra angular orders on these same walls. Sections 8–10 show that arbitrary angular coefficients and arbitrary radial phases at two spherical degrees cannot produce two independent real even phases on any smooth exchanged radial pair with one transverse seam. The general two-degree statement does not assume axisymmetry.

## 1. The adjacent radial zeros

Fix $\ell\ge1$. Write $N=\ell+2$, $L_j=j(j+1)$, $C=2\ell+3$, $L_N-L_\ell=2C$, $T_j=\sqrt{L_j}$. Take $R_0>T_N+10$. For $j=\ell,N$ let $f_j$ be the real solution
\[
       f_j''+2f_j'/r+(1-L_j/r^2)f_j=0,\qquad
       f_j(R_0)=1,\quad f_j'(R_0)=0 .
\]
Here and below the two real spherical Bessel solutions are $j_j,y_j$, with outgoing combination $h_j^{(1)}=j_j+i y_j$.

The exact extra assumption is that $f_N$ has a positive zero to the left of $R_0$. A convenient sufficient condition is
\[
 (R_0-T_N)\sqrt{1-L_N/R_0^2}\ \ge 2.                         \tag{A}
\]
For instance $R_0\ge 2T_N+11$ always works. Write $r_-,r_+$ for the nearest denominator zeros on the left and right when both exist. Then $T=f_\ell/f_N$ increases strictly from $-\infty$ to $1$ on $(r_-,R_0]$ and decreases strictly to $-\infty$ on $[R_0,r_+)$. No oscillatory approximation is involved.

Here are the details. In either direction use distance $s\ge0$ from $R_0$, set $r=R_0\pm s$ and write
\[
 u(s)=r f_N(r)/R_0,\qquad v(s)=r f_\ell(r)/R_0,\qquad
 q_j(r)=1-L_j/r^2 .
\]
Both start at one with common slope $\pm1/R_0$ and satisfy $w''+q_j w=0$. The ratio $q_\ell(R_0)/q_N(R_0)<6/5$ because $2C/(R_0^2-L_N)<1/5$. The ratio decreases to the right. On either interval of length $t$ where $u$ stays positive up to the endpoint, allowing a zero at that endpoint,
\[
  \int_0^t q_N(r)\cos^2(\pi s/(2t))\,ds
             \le {\pi^2\over8t}\ \pm {1\over R_0}.                 \tag{B}
\]
This is the one-dimensional ground-state identity with comparison function $w=\cos(\pi s/(2t))$. Complete the square in $w'-(u'/u)w$, retaining the initial logarithmic derivative. The endpoint term is zero even at a first simple zero of $u$.

On the right let $t$ be the first denominator zero in distance. It exists and $t\le\pi/\sqrt{q_N(R_0)}$ by comparison with the positive constant initial potential and the common initial slope. Thus $t/R_0<\pi/10$. Concavity gives $q_N(r)\ge(s/t)q_N(R_0+t)$ there, so
\[
       t^2 q_\ell(R_0+t)
       \le {6\over5}{\pi^2/8+\pi/10\over 1/4-1/\pi^2}
       < (3\pi/2)^2 .
\]
The constant upper potential $q_\ell(R_0+t)$ with positive initial slope needs phase more than $3\pi/2$ to reach a second zero. Hence $v$ has at most one zero before or at $t$.

On the left let $d=R_0-T_N$ and use $t$ equal to the first zero distance or $d$, whichever comes first, using $d$ if no zero exists. The potential is concave and $q_N(r)\ge(1-s/t)q_N(R_0)$. Thus
\[
     t^2 q_N(R_0)\le {\pi^2/8\over1/4+1/\pi^2}<4,
     \qquad t\sqrt{q_\ell(R_0)}<2.1 .
\]
This proves (A) suffices. If $t=d$, then up to the turning point of the smaller degree the length times $\sqrt{q_\ell(R_0)}$ is below $2.1(1+2.1/10)$, since $T_N-T_\ell<2.1$ for $\ell\ge1$. On the range of nonnegative smaller potential use $v=\rho\cos\phi,\ v'=-c\rho\sin\phi$, $c=\sqrt{q_\ell(R_0)}$. Then $\phi(0)=\arctan(1/(R_0c))<0.1$ and $\phi'=c\sin^2\phi+(q_\ell/c)\cos^2\phi$ lies between zero and $c$. Thus before the left denominator zero, or at entry into the forbidden region if earlier, the phase is below $\pi$. If $v$ has crossed zero by such entry it is negative with negative derivative, and remains so by convexity of $-v$. Otherwise every first zero in the forbidden region is followed by the same strict negativity. This excludes a second numerator zero on the left as well.

In each direction $q_\ell>q_N$ forces a numerator zero strictly before the first denominator zero. Indeed $W=v'u-vu'$ starts at zero, has derivative $-(q_\ell-q_N)uv$, and could not be negative at the denominator zero if $v$ stayed nonnegative. Thereafter $W$ increases only up to its still negative value $-vu'$ at the endpoint, because $v$ has no second zero. Hence $(v/u)'<0$ throughout each open side, proving the assertion.

**An explicit failure of the additive condition alone.** Set $\ell=10^6$ and $R_0=T_N+11$. On the inward path put $d_j=R_0-T_j\in[11,14]$, $w=(R_0-s)f_j(R_0-s)/R_0$. Until $s=d_j$ the coefficient lies in $[0,2d_j/R_0]$ and $w(0)=1,\ w'(0)=-1/R_0$. While positive, $w\le1$, $w'\ge-393/R_0$ and $w\ge1-393d_j/R_0>0.99$. These inequalities preclude a zero before the turning point. On $[d_j,d_j+21]$ convexity while positive gives $w>0.98$ from the same slope bound, and
\[
        w''=(T_j^2/(R_0-s)^2-1)w
                       \ge 0.98\,2(s-d_j)/R_0 .
\]
Consequently $w'(d_j+21)\ge(-393+0.98\cdot441)/R_0>0$, and $w$ stays positive all the way to $s<R_0$. Neither degree has an inward zero. Even the equation $T=1-C<0$ for the axial tip fails on the inward side.

## 2. The two physical walls

On the interval between the adjacent denominator zeros introduce the signed function
\[
       \sigma(r)=\operatorname{sgn}(r-R_0)
                               \sqrt{(1-T(r))/C}.
\]
It is a real analytic increasing diffeomorphism onto the whole real line. Away from the center this follows from the strict derivative above. At the center $T'=0$, $T''=-2C/R_0^2$ and the analytic signed square root has derivative $1/R_0$. Let $g$ be its inverse. Use the material interiors
\[
       A=\{r<g(-\chi)\},\qquad B=\{r<g(\chi)\}
\]
with the origin included. Their radii are positive and finite on $[-1,1]$, and $B=RA$. Each is a star-shaped ball with connected smooth analytic embedded boundary and connected own exterior. The common exterior is the exterior of the Lipschitz larger radial envelope. The intersection circle is $\chi=0,\ r=R_0$. The two defining functions $r-g(\pm\chi)$ have gradients $e_r\mp e_x$ on the circle, giving a transverse right angle. The difference $Q=B\setminus\bar A$ is exactly the connected region $\chi>0$, $g(-\chi)<r<g(\chi)$, and the other difference is its half-turn. In particular the symmetric difference satisfies
\[
 |A\triangle B|={4\pi\over3}\int_0^1
           \big(g(t)^3-g(-t)^3\big)\,dt
 \ \ge {2\pi\over3}\big(g(1/2)^3-g(-1/2)^3\big)>0 .
\]
The right side is a fixed positive number for the chosen parameters. No shrinking discrepancy is used.

A concrete choice is $\ell=1,\ N=3,\ R_0=20$. Both (A) and the additive margin hold. For $0\le s\le1$ in either direction the normalized solutions of §1 are bounded below by $\cos s-\sin s/20>0$ by comparison with potential one. For example, variation of constants for $w''+w=(L_j/r^2)w$ gives this bound until the first zero, thereby precluding that zero in the interval. Since $1-C/4=-1/4<0$ while the ratio stays positive there, $g(1/2)>21$ and $g(-1/2)<19$. Thus
\[
              |A\triangle B|>\frac{2\pi}{3}(21^3-19^3)
                                   =\frac{4804\pi}{3}.
\]
For this choice the even angular state is the sine and the odd one is the cosine. The coefficients of the incident and scattered fields in §3 are explicit from the Wronskian, $\alpha_j=R_0^2 y_j'(R_0)$ and $\beta_j=-R_0^2 j_j'(R_0)$.

## 3. What actually illuminates these two obstacles?

Put $h_\ell(\theta)=a\cos(\ell\theta)+b\sin(\ell\theta)$ with any complex $a,b$. Define
\[
 Y=(1-\chi^2)^{\ell/2}h_\ell,\qquad Z=(1-C\chi^2)Y,
 \qquad U=f_\ell(r)Y-f_N(r)Z .
\]
The angular functions are spherical harmonics of degrees $\ell,N$. Indeed $r^\ell Y$ is a linear combination of $(y\pm iz)^\ell$ and is harmonic. The homogeneous polynomial $(r^2-Cx^2)r^\ell Y$ is harmonic because its Laplacian is $(4\ell+6-2C)r^\ell Y$. Hence $U$ is regular away from zero, including the two tips of the rotation axis. Both walls have full zero trace. In $Q$ the factor $f_\ell-(1-C\chi^2)f_N$ is strictly positive, as follows directly from the signed inverse formula and positivity of $f_N$.

For each $j=\ell,N$ write the real radial solution $f_j=\alpha_j j_j+\beta_j y_j$. Since $y_j=i j_j-i h_j^{(1)}$, the physical decomposition is
\[
 \begin{split}
 p_{\rm mix}&=(\alpha_\ell+i\beta_\ell)j_\ell Y
                    -(\alpha_N+i\beta_N)j_N Z,\\
 v&=-i\beta_\ell h_\ell^{(1)}Y+i\beta_N h_N^{(1)}Z .
 \end{split}
\]
In these lines the subscripted Bessel or Hankel symbols are evaluated at $r$, and superscript $(1)$ denotes the outgoing Hankel function, not the angular factor. The incident field is an entire finite spherical superposition, a Herglotz wave with smooth density. For example a harmonic $Y_j$ gives $j_j(r)Y_j(\omega)=(4\pi i^j)^{-1}\int_{S^2} e^{i\omega'\cdot X}Y_j(\omega')\,d\omega'$, by spherical harmonic expansion. The outgoing correction has the exact FF4 pattern
\[
        4\pi\left[-i\beta_\ell(-i)^{\ell+1}Y+
                         i\beta_N(-i)^{N+1} Z\right].
\]
By exterior Dirichlet uniqueness these are the actual solutions for **each** obstacle and the same $p_{\rm mix}$. Both own exteriors and the whole common exterior use the same expression on their domains. The point singularity permitted by the radial combinations lies inside both materials. In fact the two $\beta_j$ cannot both vanish. Otherwise the regular $j_\ell,j_N$ would both have derivative zero at $R_0$. Using $j_{\ell+1}=\ell j_\ell/r-j_\ell'$ and $j_{\ell+2}=(2\ell+3)j_{\ell+1}/r-j_\ell$ gives
\[
  {R_0 j_{\ell+2}'(R_0)\over j_\ell(R_0)}
        =(2\ell+3)\left(1-{\ell(\ell+3)\over R_0^2}\right)>0 ,
\]
as $j_{\ell+2}'=j_{\ell+1}-(\ell+3)j_{\ell+2}/r$. The scattered pattern is nonzero for every nontrivial angular factor. Nevertheless the incident field decays at infinity like $O(1/r)$ and is different from a plane.

Under $R$ the angle becomes $\pi-\theta$. The cosine and sine have respective signs $(-1)^\ell$ and $(-1)^{\ell+1}$. Thus **both** real basis states individually give a same-illumination match between $A,B$, including the odd one. For the odd illumination rotational covariance reads $F_B[p_{\rm mix}](\omega)=-F_A[p_{\rm mix}](R\omega)$, and the pattern is odd, so this still gives equality with $F_A[p_{\rm mix}](\omega)$. It does not give an additional even state for an even incident field. The complex choice $h_\ell=e^{i\ell\theta}$ has two genuinely independent real quadratures on $Q$ but is not $R$-even. Restricting to the even line leaves a fixed complex multiple of one real total. This is exactly where the two-phase test for the single plane differs.

## 4. A hard upper cutoff on the azimuthal spectrum

Let a common total be any genuine exterior match with the same incident field, not necessarily a finite spherical superposition. In the chamber $Q$ its restriction is a Dirichlet mode. Rotation around $x$ preserves the room, so each azimuthal projection separately is a Dirichlet mode. Put $\rho=\sqrt{y^2+z^2}$ and on the meridian of $Q$ with $\rho>0$ use the positive function
\[
       \Phi=(1-\chi^2)^{\ell/2}\,[f_\ell-(1-C\chi^2)f_N].
\]
It solves
\[
      -\partial_x^2\Phi-\rho^{-1}\partial_\rho(\rho\partial_\rho\Phi)
                    +\ell^2\rho^{-2}\Phi=\Phi.
\]
For compactly supported tests $w$ in this open meridian, integration by parts gives
\[
 \int\left(|\nabla w|^2+(\ell^2/\rho^2-1)|w|^2\right)\rho\,dx\,d\rho
      =\int\Phi^2|\nabla(w/\Phi)|^2\rho\,dx\,d\rho .
\]
For a Dirichlet coefficient of order $|n|\ge\ell$ such compact tests are dense in its energy norm. One may first approximate by projected smooth compactly supported chamber tests and then cut away $\rho<\epsilon$ with derivative at most $C/\rho$ supported on $\epsilon<\rho<2\epsilon$. The error tends to zero by the finite integral of $|w|^2/\rho^2$ with weight $\rho$. Passing to the identity on compact subsets proves that no $|n|>\ell$ is possible at eigenvalue one. At $|n|=\ell$ the quotient is constant on the connected meridian. No regularity of arbitrary singular-axis branches is presumed.

For an actual match these conclusions propagate by unique continuation of each projected Helmholtz field in the rotation-invariant own exterior of $A$, and then in the other exterior. A whole-space incident wave with an identically absent total order must itself lack that order. Indeed it equals minus the outgoing correction in the exterior in that order, so is an entire outgoing solution and is zero. In particular the pure $e^{iz}$ fails this cutoff. At any fixed $\rho>0$ the function $\exp(i\rho\sin\theta)$ is not a finite Laurent polynomial in $e^{i\theta}$, as follows from the essential singularity of $\exp(\rho(w-w^{-1})/2)$ at $w=0$. This is also consistent with the previously known rotation restrictions. The sharp number $\ell$ here comes from the exact positive profile.

## 5. The extra low orders at the seam

For actual matches there is a separate local test on each $|n|<\ell$. Use [edge.md](edge.md), (22)–(24), scaling the circle radius $R_0$ to one. The two jets must coincide because the exterior fields agree in the common wedge. A nonzero azimuthal order component has finite vanishing degree there by the frequency argument in that file, or by analyticity up to these analytic Dirichlet walls. Write $m$ for the first transverse degree, even and at least two. Put $Q_0=R_0^2$ and use transverse Cartesian coordinates $X=\rho/R_0-1,\ Y=x/R_0$. The upper-case $X,Y$ here are local scalar coordinates.

To compute the jet, let $s=r/R_0-1$. The radial recurrence for $f_j=\sum_{h\ge0}a_h s^h$ starts at $a_0=1,a_1=0$, and for $h\ge2$ it is
\[
 h(h-1)a_h+2(h-1)^2a_{h-1}+
 [(h-2)(h-1)+Q_0-L_j]a_{h-2}+2Q_0a_{h-3}+Q_0a_{h-4}=0
\]
with negative indices zero. Dividing the series yields on the walls
\[
  Y^2=(1+s)^2(1-T)/C
        =s^2+\tfrac23s^3+D s^4+O(s^5),\quad
  D=(Q_0-\ell^2-6\ell-8)/3.
\]
On the branch with $s=Y+O(Y^2)$ this gives
\[
 X=\sqrt{(1+s)^2-Y^2}-1=Y+A Y^2+B Y^3+O(Y^4),\qquad
 A=-5/6,\quad B=(-3Q_0+3\ell^2+18\ell+38)/18.
\]
The other branch uses $Y\mapsto-Y$. In the angle convention of (22), put $X=u\cos(t-\pi/4),Y=u\sin(t-\pi/4)$. Near $t=0$, $X=-Y+AY^2-BY^3+\cdots$ gives
\[
 b=A/\sqrt8,\qquad c=-A b/\sqrt2+B/4,\qquad b_1=-b,\ c_1=-c .
\]
Thus the constant coefficients of (24) satisfy
\[
 H=-8b^2-4\sqrt2\,b+4c-1
      =(-3Q_0+3\ell^2+18\ell+25)/18<0,\qquad
 K=-2b^2+c,\qquad 4K=H-2/3 .
\]
There is no need to calculate the fifth-order invariant $J$. The known solution of order $\ell$ has transverse degree two because the angular-radial bracket has a nonzero quadratic saddle. Its equation (24) gives
\[
 H(1/4-\ell^2)+4Q_0 K+60J=0 .
\]
For any other nonzero order $n$, the leading coefficient is proportional to $e^{in\theta}$, and subtraction at the same wall jets gives
\[
 n^2=\ell^2+\frac{(m+1)(m+3)-15}{15}
            \left(\ell^2-\tfrac14-Q_0+\frac{2Q_0}{3H}\right).       \tag{C}
\]
This applies to order zero as well. The parenthesis is strictly negative. Thus for a lower absolute order we need $m\ge4$. At $Q_0\ge7\ell^2/4$ the right side is then strictly negative. Even over all $R_0>T_N+10$ there are only finitely many possible exceptional radii for fixed $\ell$. In fact the negative parenthesis is bounded away from zero, so $m$ is bounded by (C), and for each integer pair the resulting rational equation in $Q_0$ is nonconstant. An exceptional value is only a necessary test. At all other allowed radii every actual matched total is exactly in the complex span of §3, without any finite incoming or outgoing expansion assumption.

## 6. An exact algebraic restriction for arbitrary finite multipole totals on the same two walls

Even at the possible exceptional radii of (C), no other **finite spherical expansion of the total** is possible. This condition on the total is stronger than an assumption of a finite incident expansion. The proof uses both radial waves in the algebraic identity.

For degree $j$ use the following two radial coefficient polynomials, with $t=1/r$,
\[
 P_j^+(t)=(-i)^{j+1}\sum_{k=0}^j
          {i^k(j+k)!\over k!(j-k)!2^k}t^k,\qquad
 P_j^-(t)=\overline{P_j^+(\bar t)} .
\]
The radial row for $g_j=\alpha h_j^{(1)}+\beta h_j^{(2)}$ is
\[
       [g_j]=(\alpha P_j^+,\beta P_j^-),\qquad
       g_j(r)=r^{-1}(e^{ir},e^{-ir})\cdot[g_j].
\]
Here $\alpha,\beta$ are constants, possibly complex. Both entries of the rows of our real $f_j$ are nonzero polynomials. The ratios $P_j^+/P_j^-$ for different degrees are not constant multiples of one another, as the logarithmic derivative at $t=0$ is $iL_j$.

Separate each azimuthal order with absolute value $n$ and each parity $h=0,1$ in $\chi$. The two full graphs together are invariant under $\chi\mapsto-\chi$ and under all rotations about $x$, so the separated field still vanishes there. Removing $(1-\chi^2)^{n/2}\chi^h$ and the azimuthal factor leaves a polynomial in $W=\chi^2$ with row-valued coefficients
\[
       F(W,t)=\sum_{j=0}^M [g_{n+h+2j}](t)\,D_j(W),
\]
where $D_j(W)$ is the degree-$j$ polynomial obtained from the $n$th derivative of the Legendre polynomial of degree $n+h+2j$, after removing $\chi^h$. All leading coefficients are nonzero. Use the nonzero highest radial row as the definition of $M$. The base row is
\[
       E(W,t)=[f_\ell]-(1-CW)[f_N] .
\]
Both rows vanish against $(e^{ir},e^{-ir})$ when $W=(1-T(r))/C$ on an open range of radii. At fixed $t$ write $Z=e^{2ir}$ formally. Substituting
\[
       W=\frac{(Z,1)\cdot([f_N]-[f_\ell])}
                    {C(Z,1)\cdot[f_N]}
\]
in $(Z,1)\cdot F$ gives an identity of rational functions in $t,Z$. Indeed after clearing denominators an identity along an interval of real $r$ would otherwise give a nontrivial polynomial relation between $1/r$ and $e^{2ir}$. Analytic continuation to $r=-i s$, $s\to+\infty$, disproves such a relation by dominance of the highest exponential. The displayed substitution is a nonconstant Möbius transformation of $Z$ over $\mathbb C(t)$ by the distinct logarithmic derivatives above. Its inverse therefore gives $\det(F,E)=0$ identically. The two polynomial entries of $E$ are independent linear polynomials in $W$, thus coprime over $\mathbb C(t)$. It follows that
\[
                F(W,t)=H_*(W,t)E(W,t),\qquad H_*\in\mathbb C(t)[W].
                                                                  \tag{D}
\]
In particular $M\ge1$ and the highest row must be proportional over $\mathbb C(t)$ to $[f_N]$. Distinct logarithmic derivatives force $n+h+2M=N$, and the proportionality factor is a nonzero constant. The leading coefficient of $H_*$ is therefore constant.

## 7. Descent through every lower degree in (D)

To avoid assumptions on relative radial phases, first note the determinant degrees. The polynomial rows without multipliers, $p_j=(P_j^+,P_j^-)$, satisfy
\[
     p_{j+1}=(2j+1)t\,p_j-p_{j-1}.
\]
In particular $\det(p_j,p_{j+1})$ is a fixed nonzero constant by evaluating at $j=0$. For $d<N$, $\det(p_d,p_N)$ has exact degree $N-d-1$ by induction on $N-d$. For two nonzero multiplied rows $[g_d],[f_N]$, their coefficient pairs $(\alpha,\beta)$ are either proportional, giving the same degree $N-d-1$, or independent, giving degree $N+d$. In the latter case the top term survives because the leading coefficients of $P_j^\pm$ are $\mp i (2j-1)!!$.

In particular for $d\le\ell-2$, $\det([g_d],[f_N])$ cannot be a nonzero constant multiple of $\det([f_\ell],[f_N])$. The latter has degree $1$ or $N+\ell$. The former has degree at least three and at most $N+\ell-2$. On the other hand, at $d=\ell$ a difference of two rows of that degree whose determinant with $[f_N]$ vanishes must vanish identically.

Compare coefficients of $W^{M-1}$ in (D). All contributions of the top row are constant multiples of $[f_N]$, and the coefficient of $[f_\ell]$ on the right is the constant leading coefficient of $H_*$. Taking determinant against $[f_N]$ forces the degree-$\ell$ row to be a constant multiple of $[f_\ell]$. The residual comparison forces the next coefficient of $H_*$ to be constant if it exists. Inductively the comparison at $W^j$ involves the row of degree $d=n+h+2j\le\ell-2$ with nonzero constant multiplier, constants times the two known rows, and one unknown coefficient of $H_*$ multiplying $[f_N]$. The determinant against $[f_N]$ and the strict degree discrepancy force the degree-$d$ row to vanish. The remaining new coefficient of $H_*$ is constant whenever present. This proves the descent all the way to $W^0$.

The angular factors at degrees $\ell$ and $N$ must now be related exactly by multiplication by $1-C\chi^2$, up to a nonzero constant. For a fixed order $n\le\ell$ write the associated Legendre factors as $P_j^n(\chi)$. The elementary relation
\[
 \chi P_j^n=\frac{j-n+1}{2j+1}P_{j+1}^n+
                           \frac{j+n}{2j+1}P_{j-1}^n
\]
uses $P_{j-1}^n=0$ at $j=n$. For $n\le\ell-2$ the degree $\ell-2$ term in $\chi^2P_\ell^n$ is nonzero. For $n=\ell-1$ one has $P_\ell^n$ proportional to $\chi(1-\chi^2)^{n/2}$ and $P_{\ell+2}^n$ proportional to $\chi(1-\chi^2)^{n/2}(3-(2\ell+3)\chi^2)$, which gives the wrong coefficient ratio. Only $n=\ell$ remains. Thus the two real angular basis states of §3 exhaust the complex span of finite multipole totals for these exact walls, with no radius exception.

## 8. Same-degree rigidity of four harmonics

The following independent observation is useful when both radial standing-wave phases at a degree are initially free. Let $P,Q,S,T$ be four spherical harmonics of the same degree $j$, real or complex. Assume $P,Q$ are linearly independent and
\[
                       PT=QS .
\]
Then $S=cP,\ T=cQ$ for a constant $c$.

Use homogeneous harmonic extensions to three complex variables. The product identity extends because it is homogeneous and true on the real sphere. Where $P\ne0$, put $h=Q/P$ and $a=S/P$. Harmonicity of $P,Ph,Pa,Pha$ gives $2P\,\nabla h\cdot\nabla a=0$ by the product rule, with the complex **bilinear** dot product. Thus
\[
 W_1=P\nabla Q-Q\nabla P,\qquad W_2=P\nabla S-S\nabla P,\qquad
             W_1\cdot W_2=0
\]
as a polynomial identity. By Euler homogeneity both are orthogonal to the position vector $x$. At any nonzero point of the complex null cone $\mathcal N=\{x\cdot x=0\}$, the quotient $x^\perp/\mathbb C x$ is one-dimensional and its induced bilinear form is nondegenerate. At least one of $W_1,W_2$ must therefore be a multiple of $x$. The cone is irreducible since its defining rank-three quadratic cannot be a product of two linear forms. Each alternative $x\wedge W_i=0$ is closed algebraic, so one alternative holds on the entire cone.

A nonzero homogeneous harmonic polynomial $P$ cannot vanish identically on the cone. Indeed such vanishing implies divisibility by $x\cdot x$. This follows also by polynomial division in the third variable and testing both roots for generic first two coordinates. If $P=(x\cdot x)^pD$ with $p>0$ maximal and $D$ homogeneous of degree $d$, then
\[
 \Delta P=(x\cdot x)^{p-1}
    [2p(2d+2p+1)D+(x\cdot x)\Delta D],
\]
contradicting harmonicity after restriction to the cone. Now if $W_1$ is radial there, the derivative of $Q/P$ along every tangent to the cone vanishes where $P\ne0$. Hence $Q/P$ is constant on a nonempty smooth patch, and $Q-cP$ vanishes on the entire cone. For an elementary continuation use the parametrization $(1-t^2,i(1+t^2),2t)$ up to nonzero scaling, covering a dense open part of the cone. The nondivisibility just proved forces $Q=cP$ everywhere, impossible. Therefore $W_2$ is radial on the cone, and the identical reasoning gives $S=cP$, whence $T=cQ$. No assumption of a nonvanishing real ratio on the whole sphere enters.

## 9. Two arbitrary spherical degrees force common real radial rows

Consider now **any** two independent real Helmholtz fields $U_1,U_2$ given by finite angular expansions on $r>0$ supported in the same two degrees $L<N$. At each degree allow arbitrary real combinations of both spherical Bessel solutions, with independent angular harmonic coefficients in each of the two fields. Suppose both fields vanish on a common nonconstant smooth radial graph $r=\rho(\omega)>0$. They then necessarily have the form
\[
        U_i=f_L Y_i-f_N Z_i,\qquad i=1,2,                         \tag{E}
\]
where each radial row is common to both states, and $Y_1,Y_2$ and $Z_1,Z_2$ are independent real pairs in their respective degrees. Here the two indices and radial functions need not be those in §§1–7.

To prove this, write their vector as
\[
 \binom{U_1}{U_2}=r^{-1}\left(e^{ir}A^+(t,\omega)+e^{-ir}A^-(t,\omega)\right),
 \qquad A^\pm=P_L^\pm(t)Y_L^\pm(\omega)+P_N^\pm(t)Y_N^\pm(\omega),
\]
where $Y_j^\pm$ are two-component angular columns and $Y_j^-=\overline{Y_j^+}$ on the real sphere. A first key fact is the polynomial identity
\[
                      \det(A^+,A^-)\equiv0.                      \tag{F}
\]
For details, no open patch of the graph can be constant. If $\rho=r_*$ on a patch, $U_1(r_*,\cdot)$ vanishes identically by analyticity, and $G=U_1/(r-r_*)$ extends analytically. At a boundary point of the interior of $\{\rho=r_*\}$, the difference $\rho-r_*$ is flat and the smooth function $G(\rho(\omega),\omega)$ is flat, the latter because it vanishes on the open set where $\rho\ne r_*$ accumulating there. Thus $G(r_*,\omega)$ is flat at that point, hence identically zero on the sphere. Cauchy uniqueness would give $U_1=0$. The graph is nonconstant by hypothesis, so such a boundary point would exist.

The outgoing part of $U_1$ cannot vanish on the **whole** graph by outgoing exterior uniqueness, since the incoming part is its conjugate. If the determinant polynomial were nonzero, we could therefore choose a patch where that outgoing part is nonzero, some coefficient of the determinant is nonzero, and $d\rho\ne0$. The latter two open conditions are dense by angular analyticity and the absence of constant patches. Use rational stereographic coordinates and restrict to a straight line in that chart with a nonzero derivative of $\rho$. With line parameter $s$, equation $\det(A^+,A^-)=0$ on the graph would give a nonzero polynomial relation between $s$ and the nonconstant $r=\rho(s)$. The graph locally has $s$ algebraic over $\mathbb C(r)$, while the outgoing component being nonzero gives
\[
      e^{2ir}=-A_1^-(1/r,\omega(s))/A_1^+(1/r,\omega(s)).
\]
This would make $e^{2ir}$ algebraic over $\mathbb C(r)$ on an interval, impossible as in §6. One can equivalently eliminate $s$ from the two identities by first retaining a factor of the polynomial relation valid on an open subinterval, then taking the norm over its finite algebraic extension. Smoothness and the nonzero derivative suffice, since repeated factors can be removed and the finitely many branch values avoided. This proves (F).

Now separate the four products $P_i^+P_j^-$ for $i,j\in\{L,N\}$ with their angular coefficients. If $N-L$ is odd, the two mixed terms are odd in $\omega$ and the two diagonal terms even. The diagonal products have different degrees, and the mixed products are not proportional by their distinct logarithmic derivatives at $t=0$. If $N-L$ is even, the $N,N$ term has strictly highest degree. The two mixed products have the same leading coefficient and degree $N+L>2L$, so only a multiple of their difference could remain with the $L,L$ term. This difference is odd in $t$ because $P_j^+(-t)=(-1)^{j+1}P_j^-(t)$, and it is nonzero by §7. The $L,L$ product is even. This separation avoids a false universal claim of linear independence of the four radial products alone, which would already fail for $L=0,N=1$.

In all cases the four angular determinants $\det(Y_i^+,Y_j^-)$ vanish identically. Since along the real sphere the minus columns are conjugate to the plus columns, all the real angular columns of the two radial standing-wave phases in each degree are pointwise collinear. Indeed at any point with a nonzero column its conjugate is nonzero and all columns lie on their common conjugation-invariant complex line. Each nonzero real column must have independent components as functions, since a column in a fixed real line on an open set would force both fields into that line globally by analyticity. In particular a nonzero constant degree-zero column is impossible. By §8, at a given degree all its real angular columns are constant multiples of any nonzero one there. This proves the common-row form (E) whenever both degrees occur. If only one degree occurs, the same reasoning gives a single common radial row whose zeros are isolated, incompatible with a nonconstant common graph. This also finishes the $L=0$ case.

## 10. A single exchanged seam forces loss of the second even phase

Suppose $A,B=RA$ have smooth radial graphs $r_A,r_B$ with precisely one transverse intersection circle. The angular curve $\Gamma=\{r_A=r_B\}$ is a connected embedded circle, and $R$ exchanges its two sides. Neither graph is constant. Suppose two independent real **even** fields $U_i(RX)=U_i(X)$ as in §9 vanish on both full graphs. Then (E) holds, and each angular harmonic in it is even under $R$ by uniqueness of angular decomposition. We prove this impossible.

The radial ratio $f_L/f_N$ may have poles or removable singularities. Regard it projectively near any given point of the seam, dividing out a common simple zero of the radial pair if present. Such a zero is simple for each by the ordinary differential equation. On choosing a chart call the resulting analytic ratio $T$, interchanging numerator and denominator and the corresponding angular pairs if needed. The wall equations imply
\[
                T(r_A)=T(r_B)=h,\qquad Z_i=hY_i
\]
near the point, with the angular pairs named according to that chart. These identities hold first on a dense open set by the absence of constant patches proved in §9 and angular analyticity, then everywhere locally by continuity. The radial ratio is nonconstant because the degrees are distinct. Differentiating the first equality on $\Gamma$ and using transversality shows $T'(r_A)=0$ there. The critical radii are locally isolated; thus the common radius is a single constant $r_*$ along the connected curve. We may use one chart all the way around it.

The critical point of $T$ is simple. When the denominator does not vanish, the numerator cannot vanish at a critical zero by ODE uniqueness, and the radial equations give $T''=(L_{\rm num}-L_{\rm den})T/r_*^2\ne0$ at the critical radius. If both original rows vanish there, a row of degree $j$ has expansion with $s=r-r_*$
\[
 f_j=f_j'(r_*)s
     \left[1-\frac{s}{r_*}+
              \left(\frac{1}{r_*^2}-\frac16+\frac{L_j}{6r_*^2}\right)s^2+
                         O(s^3)\right].
\]
Dividing gives the same nondegeneracy, with a factor $1/3$ in the second derivative formula. The remaining possibility of just one vanishing row cannot be critical in the finite chart.

Expand $T(r_A)=T(r_B)$ to second order across the curve. Since the angular differentials of $r_A$ and $r_B$ there point in the normal direction, have different values and have equal squared norms, they are nonzero and negatives of one another. Thus $h-h_*$, $h_*=T(r_*)$, vanishes quadratically with nonzero normal second derivative. Also $h\circ R=h$. On a collar of $\Gamma$ put
\[
          \sigma=\operatorname{sgn}(r_A-r_B)\sqrt{|h-h_*|}.
\]
It is a smooth signed defining function with nonvanishing differential there. Indeed division by $(r_A-r_B)^2$ leaves a smooth, nonvanishing factor. Shrink the collar so every small signed level is a connected circle. Then $\sigma\circ R=-\sigma$.

Define the angular current $J=Y_1\nabla Y_2-Y_2\nabla Y_1$. Harmonicity in one common degree gives $\operatorname{div}J=0$. Applying the angular Laplacian to $Z_i=hY_i$ and subtracting the two identities after cross multiplication gives $J\cdot\nabla h=0$, hence $J\cdot\nabla\sigma=0$ on the collar. For the oriented area form $dS$ the one-form $\alpha=\iota_J dS$ is closed and is a multiple of $d\sigma$. Closedness in the collar coordinates and connectedness of the levels give
\[
                    \alpha=F(\sigma)\,d\sigma .
\]
Since $R$ preserves orientation and both $Y_i$ are even, $R^*\alpha=\alpha$. Hence $F$ is odd. In particular $J=0$ along the seam. If some $Y_i$ does not vanish identically there, on a nonzero subarc the ratio of the other to it has zero full gradient. Its value is constant along the arc and its normal derivative is zero. The difference of the two spherical harmonics after this constant rescaling has zero Cauchy data on an open arc and is identically zero. This follows for a smooth arc by zero extension of one side across the arc, weak uniqueness of continuation and analyticity.

If instead both vanish on the entire seam, write $Y_i=\sigma y_i$ smoothly. Then $J=\sigma^2(y_1\nabla y_2-y_2\nabla y_1)$, so $F=O(\sigma^2)$. Oddness improves this to $O(\sigma^3)$, giving $y_1\nabla y_2-y_2\nabla y_1=0$ on the seam. The function $y_1$ cannot vanish there identically because that would give zero Cauchy data for $Y_1$. On a nonzero subarc $y_2/y_1$ is therefore constant, making $Y_2-cY_1$ have both zero trace and zero normal derivative there. The same Cauchy argument contradicts independence.

This obstruction uses the fixed two-degree support of the **total** and the full exchanged seam. It permits arbitrary non-axisymmetric angular harmonics, arbitrary initial radial standing-wave coefficients, and the possible common zero of the two radial rows. The conclusion does not pass to a finite incident field with unrestricted outgoing response by truncating its scattered expansion. It leaves open general infinite spectra and general half-turn pairs. The matched mixed construction in §§1–3 evades the even-phase hypothesis exactly because its second state is odd, while still satisfying exterior uniqueness for its own prescribed illumination.
