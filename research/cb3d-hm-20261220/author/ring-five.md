# Five support circles and the complexified bending of one rim

HM author argument. This uses the true prescribed plane and (S1) of rings.md, arbitrary finite-order angular distributions, the real quadrature argument (E1)–(E3) of ring-projection.md, and the final compact-cut implication of rings.md §4. A local wave calculation rules out a seemingly admissible square-root singularity. A growth argument then recovers the factorial bound, without imposing any growth condition in the meromorphic hypothesis.

## 1. Claim

Take five distinct supports $a<c_1<\cdots<c_5<b$ and impose the trial geometry of rings.md §1. Assume the densities are $J$-even, so both real projections are even in the azimuth $\phi$ measured from the positive $z$-axis. At either rim $R$ having slope of absolute value one write $s=(r-R)/R$, $X=\pm x/R$, with sign chosen so the local zero graph has the form
$$
                     X=s+\beta(\phi)s^2+O(s^3).
$$
If $\beta$ at that **one** rim is meromorphic in the entire finite complex $\phi$-plane, there is no legal physical completion of the distinct mirror pair. This includes arbitrary rational functions of $e^{i\phi}$ regular on the real circle and arbitrary periodic entire bending functions. Higher angular jets need not be specified.

Indeed (E1) implies that if one rim has least transverse degree at least three for both real phases, then the other has degree exactly two for every nonzero real projection. Thus at least one right-angle rim is necessary for a five-support completion. At any right-angle rim, (E1) and the harmonic degree test of ring-projection.md §2 force the two real second coefficients to be independent functions over $\mathbb R$. Otherwise one projection has degree at least six there, and at least two at the other rim. The evenness argument of (E3) now forces $\gamma=2\beta-1$ at any such rim, using the cubic coefficient there. We work at the specified right-angle rim $R$.

For $V_1=\Re U,V_2=\Im U$ write $Y_i=\sqrt{1+s}\,V_i$ and $u_i,v_i,w_i$ for the second, third and fourth $s$ derivatives on $s=X=0$. We often suppress $i$, which denotes a single quadrature. In the angular variable $t=i\phi$ use primes for $\partial_t$ and denote the analytically continued function $\beta(-it)$ by $\beta$ also. Put $K=(kR)^2$. From (E2),
$$
             v=-3\beta u,\qquad
             w-u''+(K+1/4)u=(15\beta^2-12\beta+6)u.                 \tag{B1}
$$
These identities persist in any analytic continuation where the indicated functions exist. The meromorphic extension of $\beta$ is single-valued and $2\pi i$ periodic in $t$ by the identity theorem.

## 2. Radial transfer with an analytic integral remainder

The next details give control up to a potential finite singularity in $t$. A bare large-mode expansion with a power remainder would not suffice.

Use positive Fourier order $n$, corresponding to $e^{nt}$. A scalar coefficient sequence will be called of integral form if for large $n$ it equals
$$
               A+\int_0^\delta e^{-n v}B(v)\,dv+O(e^{-\delta n})   \tag{B2}
$$
for some $\delta>0$, where $B$ is analytic on a complex disk of radius larger than $\delta$. We may decrease $\delta$ finitely often. Analytic auxiliary variables can be included uniformly on smaller neighborhoods. Sums and products retain (B2), using convolution on $[0,\delta]$ and bounding the remaining double integral exponentially. A matrix of this form with invertible constant matrix has an inverse of the same form. In fact after extracting the invertible constant, the successive convolution powers of the analytic kernel $B$ on each complex radius have norm at most
$C^j|v|^{j-1}/(j-1)!$ at power $j\ge1$. Their alternating sum gives the inverse kernel on a smaller disk. The resulting matrix product differs from the identity by an exponentially small term. The actual matrices have uniformly bounded inverses for high $n$, giving (B2) for those inverses as well. Multiplying a sequence of zero constant term by $n$ gives (B2) by integration by parts with a new constant term, decreasing $\delta$ for polynomial factors on the error.

For a fixed separated observation radius $r$ and source radius $c$, set $q=\min(r,c)/\max(r,c)$ and let $L_n^0$ be the angular coefficient of the **cosine** kernel in §2 of rings.md. Then
$$
                 \sqrt{\pi n}\ q^{-n} L_n^0(r,c)
$$
has integral form, locally uniformly and analytically in the radial coordinate. Here $q$ is continued using the fixed ordering. To see this, repeat (S4) with $\zeta=q e^{i\phi}$. The coefficient after extracting $q^n$ is the Laurent coefficient of $(1-\zeta)^{-1/2}B_0(\zeta)$ where $B_0$ is holomorphic on a full annulus about the unit circle. Deform the contour from inside to $|\zeta|=e^\eta$ with the short slit $[1,e^\eta]$, choosing $\eta>0$ small. The endpoint at one has an integrable square-root singularity. The two slit sides and the outer circle give
$$
          \int_0^\eta e^{-nv} v^{-1/2} b(v)\,dv +O(e^{-\eta n}),
 \qquad b(v)=\pi^{-1}\left(\frac{v}{e^v-1}\right)^{1/2} B_0(e^v).
$$
The sign follows from the positive binomial coefficients when $B_0=1$, or directly from the two boundary values of the inverse square root. Multiply by
$\sqrt{\pi n}=n\int_0^\infty e^{-nw}w^{-1/2}dw$. The convolution kernel near zero is analytic since it equals
$$
                 \int_0^1 \frac{b(vu)}{\sqrt{u(1-u)}}\,du
$$
at argument $v$. Integration by parts gives (B2) with constant $B_0(1)=|r^2-c^2|^{-1/2}$ on the real radial neighborhood. All discarded tails are exponentially small after decreasing $\delta$. This holds for every fixed number of radial derivatives of the extracted coefficients by Cauchy's estimates. The sine kernel contributions in either real quadrature are bounded by $C D^n/(2n)!$ locally with derivatives, as shown in ring-projection.md §1. The incident contributions obey $C D^n/n!$.

### Inverting the five rows

Use the four common zero rows $Y=Y_s=0$ at both circles and the additional row $u=Y_{ss}$ at $R$. For each respective radius define $\sigma=1$ on the inner circle, $\sigma=-1$ on the outer circle. Multiply the radial modal function by $(1+s)^{-\sigma n}$ before differentiating. This does not change the zero conditions or the prescribed second derivative because the two lower rows vanish. This multiplication extracts the entire radial power from each singular cosine column.

To spell out the exponential scalings, let $h=3$ if $R=a$ and $h=2$ if $R=b$. There are $h$ rows at $a$. Choose
$$
                  ab/c_{h+1}^2<\Lambda<ab/c_h^2 .
$$
Scale all $a$ rows by $\Lambda^{-n}$ first. In source column $j$ use the unknown cosine density coefficient multiplied by
$$
 \frac{1}{\sqrt{\pi n}}
   \begin{cases}
      (a/c_j)^n\Lambda^{-n},&j\le h,\\
      (c_j/b)^n,&j>h.
   \end{cases}
$$
The matrix has form (B2) with exponentially small off-diagonal blocks. The constant diagonal blocks are invertible Vandermonde matrices up to invertible row and column changes, by the derivative argument after (W3) in ring-jet.md, now including the analytic multiplier $\sqrt{1+s}$. Thus all five rescaled unknowns are determined by the row at $R$ and terms bounded by $C D^n/n!$. The row at $R$ is scaled by $\Lambda^{-n}$ if $R=a$.

Multiplying back into the extracted radial function at $R$ gives a sequence $A_n(s)$ of integral form, uniform analytic in $s$ on a fixed small disk, with
$$
  (1+s)^{-\sigma n}Y_n(s,0)= A_n(s)u_n+e_n(s),\qquad
                          |e_n(s)|\le C D^n/n! .                    \tag{B3}
$$
Here $Y_n(s,0)$ is the plane coefficient at $X=0$ and $u_n$ is the coefficient of $u$. The two factors $\Lambda^{-n}$ in the row and its inverse cancel in the map from that row to the observation at $R$. All fixed exponential factors on the other data are absorbed in $D$. Both real projections use the same $A_n$ since the cosine matrices are identical. The response to a unit prescribed row satisfies $A_n(0)=A_n'(0)=0$ and $A_n''(0)=1$, with derivatives here taken in $s$. The error has zero jets through degree two. These facts follow directly from the five equations. The constant term $A(s)$ of (B2) for $A_n(s)$ has the same three jets. One may divide (B3) by $s^2$ while keeping integral form and the stated error bound on smaller disks. For instance apply the analytic map $f\mapsto(f-f(0)-sf'(0))/s^2$ on a smaller disk to every term.

In the following, $\sigma$ denotes only the sign for the chosen $R$. The next two plane coefficients give
$$
 \begin{split}
     v_n&=3\sigma n\,u_n+T_n u_n+e_n^{(3)},\\
     w_n&=6n^2u_n+c n u_n+S_n u_n+e_n^{(4)}.                      \tag{B4}
 \end{split}
$$
Both $T_n,S_n$ have integral form, $c$ is a fixed scalar and the errors are factorially bounded as above. In fact $T_n=\partial_s^3 A_n(0)$ and before extracting $c n$ the coefficient beyond $6n^2$ is
$-6\sigma n+4\sigma n T_n+\partial_s^4 A_n(0)$. The rule for multiplying by $n$ after removal of a constant gives the second formula.

### Local meaning of the integral form

Initially all the angular traces are analytic in a strip about $\Re t=0$. Consider a potential finite right boundary of the common right half-strip of holomorphy of $u_1,u_2$, say $\Re t=T>0$, with full imaginary period. Along any point $t_*$ of this boundary, an operator (B2) acting on the high positive modes of $u$ takes the local form
$$
            A u(t)+B_*(t)+\int_{t_0}^t B(t-\xi)u(\xi)\,d\xi,       \tag{B5}
$$
where $B_*$ is holomorphic through $t_*$ and $t_0$ is a nearby point to the left. Indeed high positive modes are a convergent series for $\Re t<T$ by periodicity and contour shifting. The exponential remainder reaches across the line. Low and negative modes are holomorphic there. After decreasing $\delta$ to keep the short integration segment within the existing strip, the integral of the full series from $t-\delta$ to $t$ is split at a fixed $t_0$ toward the left. The part ending at $t_0$ is holomorphic near $t_*$. For example take $t_0=t_*-\delta/2$ and restrict first to a small neighborhood of the point. These statements use the straight complex segment in a simply connected small chart and the holomorphic kernel. All factorial terms extend through each finite point. They also explain the same operations with a radial parameter in (B3), where the series variable for the extracted plane data is $t+\sigma\log(1+s)$.

## 3. The only possible local singularity

Combining (B1), (B4) and (B5) gives, locally near any such $t_*$,
$$
 \begin{split}
   u'&=L u+B_1+b*u,\\
   u''&=(3L^2+c_1L+c_2)u+B_2+d*u ,                               \tag{B6}
 \end{split}
$$
where $L=-\sigma\beta+c_0$ is meromorphic by hypothesis, the $c_i$ are constants, $B_i$ are holomorphic through $t_*$ and $b,d$ are analytic kernels. The notation $b*u$ means the integral in (B5). Here the coefficients except for the forcing $B_1,B_2$ are common to both quadratures. In the second equation $6n^2-n^2=5n^2$ on the left of (B1) gives the factor three on division. Use the first equation to absorb the constant multiple of $u'$ from (B4). Formula (B6) holds as a meromorphic identity inside the original strip, so an isolated pole may be approached avoiding its center.

If $L$ is regular at $t_*$, the first equation extends $u$ holomorphically. For the use of analytic integral equations here and below, on a small disk containing the initial point and the point to extend through, integrate the differential equation once from the initial point. Successive substitution of bounded holomorphic coefficients and kernels gives a uniformly convergent series, by choosing the diameter small or by the ordered integral factorial. The same applies to equations of the second kind with a holomorphic forcing term and bounded kernel depending on both arguments. The lower limit of an existing integral can be moved closer to $t_*$ by including the integral over the preceding fixed segment in the holomorphic forcing.

If $L$ has a pole, differentiate the first equation and compare with the second. One obtains
$$
 [L'-2L^2-c_1 L-c_2+b(0)]u
   =B_2-B_1'-L B_1 + d*u - b'*u - L(b*u).                         \tag{B7}
$$
For a pole of order at least two the left multiplier has twice the pole order. For a simple pole with residue $\ell$ its double-pole coefficient is $-\ell-2\ell^2$. Except at $\ell=-1/2$ the reciprocal multiplier and the product of that reciprocal with $L$ are holomorphic. Division gives a regular integral equation of the second kind extending $u$. This reasoning does not assume boundedness of $u$ at the prospective pole.

In the remaining case set $t=t_*-q^2$, $f(q)=q u(t)$, initially near small positive real $q$. The first equation of (B6) becomes
$$
 f'(q)=-2q L_0(t_*-q^2)f(q)-2q^2\left(
    B_1(t_*-q^2)-2\int_{q_0}^q b(v^2-q^2) f(v)\,dv \right),        \tag{B8}
$$
where $L_0$ is the regular part and $t_0=t_*-q_0^2$. This equation is regular in $q$ through zero, so $f$ extends holomorphically. If $f(0)=0$, it is odd. In fact change the lower integration limit to zero, absorbing the fixed integral into an even holomorphic forcing term. Then $-f(-q)$ solves the same equation with the same initial value, and uniqueness proves oddness. Thus every nonremovable singularity has the leading form
$$
          u(t)=c_*(t_*-t)^{-1/2}+O(1),\qquad c_*\ne0               \tag{B9}
$$
in the branch meeting the strip, with a convergent expansion in $q$. A constant complex linear combination of the two quadratures always cancels the coefficient $c_*$, if a singularity occurs. Such a combination then has analytic second row by (B8). It is a nonzero field germ, because the second rows of the two real projections are linearly independent over the reals, hence also over $\mathbb C$ as a pair of analytic functions real on the original circle.

## 4. The wave polynomial at a proposed pole

Suppose now that (B9) occurs for one of the two quadratures. Call it the singular field. Denote by the regular field a nontrivial combination with analytic second row as just obtained. Formula (B3) and (B5), with the analytic factor $s^2$ removed as above, imply that the regular field has holomorphic plane data near $(s,t)=(0,t_*)$. Both fields are even in $X$. The regular field therefore extends holomorphically to a full three-variable neighborhood by the equation and analytic Cauchy data at $X=0$.

For the singular field use $T=t_*-t$ and scale
$$
                    (s,X,T)=\eta (S,Z,P),\qquad\eta\downarrow0 .
$$
On $X=0$, divide the field by $\eta^{3/2}$. On a fixed small complex neighborhood of $(S,P)=(0,1)$ the limit is
$$
                    \frac{c_*}{2} S^2 (P-\sigma S)^{-1/2}.        \tag{B10}
$$
Indeed the argument in (B3) is $t+\sigma\log(1+s)$, so the square-root argument divided by $\eta$ tends to $P-\sigma S$. The coefficient of the leading term in (B5) after division by $s^2$ tends to $1/2$ by the second-row normalization. The integral in (B5) is bounded there, since the singularity has order $-1/2$. This follows by integrating along a real segment ending at distance comparable to $\eta$ from the pole and then a segment of length $O(\eta)$ on the analytic side. All other terms are bounded after division by $s^2$ on the plane.

In scaled variables the equation converges to
$$
                    (\partial_S^2+\partial_Z^2-\partial_P^2)Y=0 .
$$
Explicitly the coefficient of $-\partial_P^2$ is $(1+\eta S)^{-2}$ and the zero-order terms tend to zero. The analytic Cauchy solution converges on a smaller complex neighborhood of $(0,0,1)$ to the even solution with data (B10). For detail, write the normal Taylor series using the $j$th power of the analytic tangential operator on the plane data, times $Z^{2j}/(2j)!$. On nested complex disks with a fixed radius loss divided into $j$ parts, Cauchy estimates bound that operator power by $[C j^2]^j$ times the uniform data norm. Hence the series converges normally for $Z$ small uniformly in $\eta$, and each fixed term converges. This also proves the local analytic Cauchy assertion for the regular field.

Replace $S,Z$ simultaneously by $-\sigma S,-\sigma Z$, reusing the names so the slope is still one and $P-\sigma S$ becomes $P+S$. Put $D=P+S$. The limiting singular field, up to the nonzero factor $c_*/2$, is
$$
              D^{-1/2}\left[\left(S+\frac{Z^2}{2D}\right)^2-Z^2\right].
                                                                    \tag{B11}
$$
This follows by applying the normal Taylor formula to $S^2D^{-1/2}$. The operator $\partial_S^2-\partial_P^2$ lowers the polynomial degree in $S$ at fixed $D$, so the series ends at $Z^4$. The regular field has some finite leading total degree $m$ at the point, and its homogeneous polynomial $Q(S,Z,P)$ is nonzero and satisfies the same constant wave equation. The scaled regular field divided by $\eta^m$ tends to $Q$.

**Why these limiting fields share the slope-one sheet.** Wherever the singular field has $u\ne0$ at a regular angular point, divide its local even Cauchy solution $Y(s,s H,t)$ by $s^2$ and solve for $H$ near one. The value at $s=0$ is $u(t)(1-H^2)/2$, so the derivative in $H$ is nonzero at one. The coefficients of this unique graph are meromorphic expressions in the plane Taylor rows and their $t$ derivatives, using only divisions by $u$ and constants in the recursion. Near the original real angles with $u\ne0$ it is the physical sheet by the trace, the given slope and the local implicit function theorem. All coefficients of the regular field restricted to that graph vanish there. They vanish by the identity theorem throughout the connected angular strip as meromorphic identities, using (B3)–(B5) for each of its plane rows. In particular they vanish at nearby interior points approaching $t_*$ where $u\ne0$.

In the scaled chart, (B10)–(B11) give that same simple slope-one implicit problem on fixed smaller neighborhoods of $S=0,P=1$. Division by $S^2$ there is analytic and retains local uniform convergence by Cauchy's formula, since all fields have zero value and first transverse rows. Thus the scaled implicit graphs converge to the corresponding branch of (B11), and the scaled regular fields vanish on them by the preceding identities and analytic uniqueness in $S$. It follows that $Q$ vanishes on the germ
$$
                            S+Z^2/(2D)=Z .                         \tag{B12}
$$
No assumption of a globally continued physical wall has been used.

There is no such nonzero wave polynomial. Write $E=P-S$, $z=Z/D$, $w=E/D-z^2$, and $Q=D^m F(z,w)$. Homogeneity makes $F$ a polynomial. The operator $\partial_Z^2-4\partial_D\partial_E$ gives
$$
                F_{zz}+4wF_{ww}-(4m-2)F_w=0.
$$
In fact $\partial_E Q=D^{m-1}F_w$, $\partial_D z=-z/D$ and $\partial_D w=(z^2-w)/D$ at fixed $E,Z$. Equation (B12) gives $w=1-2z$ on an open germ, so the polynomial vanishes on that whole line. For the highest ordinary homogeneous part of $F$, the degree-lowering term $4wF_{ww}-(4m-2)F_w$ must vanish separately. On a monomial $z^i w^j$ with $j\ge1$ its scalar multiplier is $j(4j-4m-2)$, always nonzero. Thus the top part is a single nonzero multiple of $z^{\deg F}$. It cannot vanish upon restriction to $w=1-2z$. This contradiction excludes (B9).

Therefore both $u_i$ extend at every point of any prospective finite right boundary of their common strip. Compactness of one period and uniqueness on the interior overlaps enlarge that strip. Starting from the maximal common strip toward the right proves that the right extent is infinite. Evenness in $\phi$ gives the other half, so the two $u_i$ are entire periodic functions of $t$.

## 5. Entire dependence forces the required factorial type

For either nonzero $u$ put $M(x)=\max_y |u(x+iy)|$ on each angular period. Equations (B4) imply for $x\ge1$
$$
 \begin{split}
       \|v-3\sigma u'\|_{\infty,x}&\le C M(x)+C\exp(C e^x),\\
       \|w-6u''-c u'\|_{\infty,x}&\le C M(x)+C\exp(C e^x).
                                                                    \tag{B13}
 \end{split}
$$
All expressions in these equations now have entire periodic continuations. Indeed both high positive multiplier sequences in (B4) are bounded and their differences from constants are $O(1/n)$, which is square summable. The negative and fixed low coefficients contribute bounded terms on this half-strip if the finitely many discarded positive modes are included in the exponential error. For the multipliers, subtract the constant times $u$, then apply Cauchy–Schwarz and Parseval on the period to the positive coefficients weighted by $e^{nx}$. The factorial error gives the displayed exponential. Evenness supplies the negative continuation. From (B1) one has everywhere
$$
      u\,\big[w-u''+(K+1/4)u\big]=\tfrac53 v^2+4uv+6u^2 .          \tag{B14}
$$
This identity has no apparent poles.

We show $\log M(x)=O(e^x)$ toward $+\infty$. Otherwise write $L_*(x)=\log M(x)$, a convex function by the three-circles inequality in $\zeta=e^t$. It has nondecreasing right derivative $a(x)$. For every sufficiently large integer $j$ choose $x_0$ as large as needed with $L_*(x_0)\ge j e^{x_0+3}$ and $a(x_0)\ge j^4$. This is possible by the assumed failure and convexity. In $[x_0,x_0+1]$ split the right derivative into levels
$$
        [a_i,a_{i+1}),\qquad a_i=a(x_0)(1+1/j)^i,\quad i\ge0 .
$$
The preimage of each level is an interval up to endpoint conventions. Some such interval has length greater than $2j/a_i$, since the sum of those lengths as upper bounds would be at most $2j(j+1)/a(x_0)<1$. Take a midpoint $x_j$ there and write $A_j=a_i$ for that level. Thus for $|v|\le j$,
$$
       L_*(x_j+v/A_j)-L_*(x_j)=v+O(|v|/j).
$$
Here the level inequalities apply almost everywhere and convex functions are locally absolutely continuous. Choose $y_j$ attaining the maximum and put
$$
    g_j(z)=u(x_j+i y_j+z/A_j)/u(x_j+i y_j).
$$
Every locally uniform subsequential limit has $g(0)=1$ and $|g(z)|\le e^{\Re z}$. The family is locally bounded by the level estimate. The maximum principle applied to $g e^{-z}$ forces $g=e^z$, hence all the derivatives at zero converge to those of $e^z$ by normal compactness. In particular at the maximizing points
$$
              u'=(1+o(1)) A_j u,\qquad u''=(1+o(1))A_j^2 u .
$$
The exponential errors of (B13) are $o(M(x_j))$ by the choice of $x_0$. Divide (B14) at these points by $A_j^2 u^2$. Its left side tends to $5$, its right side to $15$. This contradiction proves the growth bound.

Contour shifting now gives $|u_n|\le C D^n/n!$ for $n>0$. For example take $e^x=n/C_1$ in $\exp(C_1e^x-nx)$ for high $n$, and increase the exponential constant. The inverse in §2 gives the same type of bound for all five original cosine-density coefficients for that projection. The known sine terms had that bound independently of the other density's polynomial growth. Using both real projections and then evenness gives the full complex factorial bounds in all angular orders.

The exterior germ argument of rings.md §4 and R191 now excludes a complete physical wall of this distinct mirror pair. The proof concerns exactly five supports. For more supports (B3) need not hold with one free scalar row. Even at five supports the proof does not show that an arbitrary analytic bending coefficient has a meromorphic continuation to the whole angular plane. The first uncontrolled possibility in this argument is a finite nonmeromorphic singularity of the continuation of the real bending function.
