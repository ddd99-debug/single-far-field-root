Run_id: 20261219T045952Z_264383e1bdc0. Statement: At $k=1$ and radius $3/2$ the exact unit-plane Dirichlet sphere satisfies the four strict inequalities of Lemma 2, in the order negative, positive, negative, positive. For every sufficiently small fixed $s>0$ one can choose a radius $R\in(1.7712304808,1.7712304809)$ for which the continuous argument of the nonvanishing pressure $q_R$ increases from south to north through a span strictly less than $2\pi$, but for some $-1<\mu_1<\mu_2<\mu_3<1$ and unit complex $\zeta$, the imaginary parts after multiplication by $\zeta$ of
\[
       q_R(\mu_1),\quad q_R(\mu_2),\quad q_R(\mu_3),\quad U_R(0,R+s)
\]
have signs $-,+,-,+$ respectively. For both choices of sphere (B2) holds. This is a statement about reference solutions, requiring no realization of a prescribed shell spectrum.. Proof:
# Lemma 1. Reference solutions and tail bounds

## statement
Use $k=1$, center zero, incident wave $p=e^{iz}$ with coefficient one, and the outgoing Dirichlet total for the ball of radius $R$. Let $q_R(\mu)$ be its exterior radial derivative at the sphere, $\mu$ the cosine relative to the north axis. Let $U_R(0,z)$ denote its value on the north axis, $z>R$. Write $h_l=j_l+i y_l$ for the spherical Hankel function of the first kind. Then
\[
 q_R(\mu)=-i\sum_{l\ge0}\frac{(2l+1)i^l P_l(\mu)}{R^2 h_l(R)},
 \qquad U_R(0,z)=e^{iz}-\sum_{l\ge0}(2l+1)i^l j_l(R)\frac{h_l(z)}{h_l(R)}.   \tag{B1}
\]
For $3/2\le R\le2$, truncation to $l=0,\ldots,21$ makes errors below $10^{-15}$ in $Q=R e^{iR}q_R$, $Q'$ (derivative in $\mu$) on $[-1,1]$ and $U_R(0,z)$ for $z\ge R$. Define $t=R/z$ and
\[
 \mathcal P(t)=(\Re+\Im)(e^{-iz}U_R(0,z)).
\]
The same error bound applies to the derivative of $\mathcal P$ in t for $0\le t\le1$, with the value at zero defined by continuation.

## proof
Use the Rayleigh plane expansion whose degree l radial coefficient is $(2l+1)i^l j_l$. This follows by Legendre orthogonality and Rodrigues' formula. Subtract the outgoing Hankel mode matching its trace at $R$. The Wronskian $j_l y_l'-j_l' y_l=1/R^2$ gives the pressure in (B1). Equivalently these radial coefficients are forced by the separated exterior ODE, the radiation condition and the trace. Smoothness up to the sphere identifies the actual radial derivatives with these coefficients.

Set $H_l(x)=x e^{-ix}h_l(x)$. Then $H_0=-i$, $H_1=-1-i/x$ and $H_{l+1}=(2l+1)H_l/x-H_{l-1}$. In particular $H_l$ is a polynomial of degree l in $1/x$. For $x>0$, $|H_l(x)|^2$ is nonincreasing and
\[
 |H_l(x)|\ge (2l-1)!!/x^l
\]
with $(-1)!!=1$. Indeed $x h_l(x)$ solves $y''+b y=0$, $b=1-l(l+1)/x^2$, so $M=|H_l(x)|^2$ solves $M'''+4bM'+2b'M=0$. In its polynomial expansion in $1/x$ the constant coefficient is one and the linear coefficient zero (the latter follows at $x^{-2}$ in the ODE). Odd coefficients then vanish, and the coefficients of $x^{-2j}$ obey
\[
 c_{j+1}=\frac{(2j+1)(l(l+1)-j(j+1))}{2(j+1)}c_j.
\]
They are nonnegative, and the highest coefficient is $((2l-1)!!)^2$ also by the leading term recurrence for $H_l$.

Put $u_l=2^l/(2l-1)!!$. Since $|P_l|\le1$ on the real interval, the l-th term of $Q$ has modulus at most $(2l+1)u_l$. Markov's polynomial inequality bounds its derivative by $l^2$ times this bound. The elementary estimate $|j_l(R)|\le R^l/(2l+1)!!$ follows by integrating the Rodrigues formula by parts in the plane expansion and taking absolute values. The ratio of the Hankel functions in (B1) has modulus at most $R/z$. Hence the l-th scattered term is bounded by $u_l$. After dephasing it is a polynomial in t of degree at most $l+1$, since
\[
 e^{-iz}\frac{h_l(z)}{h_l(R)}
    =e^{-iR}\,t\,H_l(R/t)/H_l(R).
\]
Thus for $\mathcal P$ the scattered derivative term is bounded by $2\sqrt{2}(l+1)^2u_l$ by Markov on $[0,1]$. For $l\ge22$ all these estimates are bounded by $(2l+1)l^2u_l$. This majorant has successive ratio below $1/2$ there and twice its value at 22 is less than $10^{-15}$. This proves the bounds, including uniform convergence at both endpoints of the dephased interval.

# Lemma 2. Rational enclosures for the projected signs and the interval of radii

## statement
Use the preceding definitions and set
\[
 R_-=1.7712304808,\qquad R_+=1.7712304809,\qquad I=[R_-,R_+].
\]
At $R=3/2$, with $B(Z)=\Im(e^{2.13i} Z)$, the tuple
\[
 \left(B(q_R(-0.9)),B(q_R(0)),B(q_R(0.9)), B(U_R(0,4))\right)
\]
differs componentwise by less than $10^{-8}$ from
$(-0.75445578,1.20767639,-0.47172829,0.17462163)$.

Throughout $I$, $q_R$ is nonzero at all latitudes and the phase derivative $v=\Im(q_R'/q_R)$ satisfies $0<v<3$ on $[-1,0]$, $0<v<8$ on $[0,1]$, and $5.7933<v(1)<5.7934$. For $Z_R=\overline{Q(-1)}Q(1)$ one has $3<\Re Z_R<4$, $|\Im Z_R|<10^{-5}$, and $\Im Z_{R_-}<0<\Im Z_{R_+}$.

For each $R\in I\cup\{3/2\}$, on the entire exterior north axis,
\[
 (\Re+\Im)(e^{-iz}U_R(0,z))>\tfrac7{10}(1-R/z),\qquad z>R.          \tag{B2}
\]

## proof
Here is a finite interval certificate, with reproduction instructions. All decimals in the bounds are rational numbers. Use complex rectangles with outward real intervals. Standard interval operations take endpoint sums or the extrema of the four products and reverse endpoints on reciprocation (no denominator interval contains zero). One can round outwards to the grid $10^{-60}\mathbb Z$ after each real operation. For a complex reciprocal use $(x-iy)/(x^2+y^2)$, applying interval multiplication also for squares. Use the degree 56 Taylor polynomials for sine and cosine with $\pm4^{57}/57!$ added as an error in each coordinate, all arguments being of modulus at most 4. For an interval argument evaluate even and odd series by Horner in the squared variable. Use the error $\eta=10^{-15}$ from Lemma 1 whenever passing from the finite polynomials to the infinite sums.

Use the recurrence of Lemma 1 for $H_l$ to order 21. Let
\[
 A(\mu)=\sum_{l=0}^{21}(2l+1)i^{l-1}P_l(\mu)/H_l(R).
\]
Use exact rational monomial coefficients of the Legendre polynomials from $P_0=1,P_1=\mu$ and $(l+1)P_{l+1}=(2l+1)\mu P_l-lP_{l-1}$. For the first three signs compute $\Im(e^{i(2.13-R)}A(\mu))/R$. For the fourth use (B1) truncated at 21 with $j_l(R)=\Re(e^{iR}H_l(R))/R$ and $h_l(4)/h_l(R)=(R/4)e^{i(4-R)}H_l(4)/H_l(R)$. The respective enclosing intervals, after adding $\pm\eta$ to the projections, are
\[
 (-.754455785,-.754455784),\quad(1.207676385,1.207676386),
 \quad(-.471728289,-.471728288),\quad(.174621630,.174621631).
\]

For the tests over $I$ input the entire closed interval at once. Enlarge the real and imaginary coordinates in $A(\pm1),A'(1)$ by $\pm\eta$ before computing $Z_R$ and the north derivative ratio. The output has $3<\Re Z_R<4,\ |\Im Z_R|<10^{-5}$ and $5.793315<v(1)<5.793317$. Repeating the product for the individual rational endpoint radii gives
\[
 -2\cdot10^{-10}<\Im Z_{R_-}<-10^{-11},
 \qquad 10^{-10}<\Im Z_{R_+}<10^{-9}.
\]

To check all latitudes, form two real polynomials
$D=\Im(\bar A A')$ and $M=\Re(\bar A A)$ by coefficient convolution on the real line. For a polynomial $d(u)=\sum_{j=0}^n d_j u^j$, use the following loop to bound $d(\xi u)$ from below on $[0,1]$ for $\xi=\pm1$:
\[
 \min_{0\le i\le n}\operatorname{lower}
 \left(\sum_{j=0}^i d_j\xi^j \binom{i}{j}/\binom{n}{j}\right).
\]
Indeed these are lower bounds for the Bernstein coefficients, by binomial expansion of each monomial. The basis functions are nonnegative and sum to one. Apply this with $n=41$ for $D$ and $n=42$ for $bM-D$ padding D by zero. The following strict lower bounds suffice:
\[
 \begin{array}{c|c|cc}
 \xi & b & D & bM-D\\ \hline
 -1&3&9&1\\
  1&8&2&0.3
 \end{array}
\]
The sum of absolute values of all interval endpoints for real and imaginary parts of the coefficients of A and $A'$ together is below 1000. Thus the errors in these two polynomial expressions on $[-1,1]$ after restoring the tails are below $10^{-9}$ by the product rule for differences. Strict positivity of the true determinant implies nonvanishing, and division by the squared modulus gives the stated derivative bounds.

Finally use the polynomial
\[
 P(t)=(\Re+\Im)\left(1-e^{-iR}\sum_{l=0}^{21}
          (2l+1)i^l j_l(R)t\,H_l(R/t)/H_l(R)\right)=\sum_{j=0}^{22}p_jt^j.
\]
For reproducibility, compute $H_l(R/t)$ by the same recurrence in the polynomial variable t with $1/x=t/R$. For both $R=3/2$ and $R=I$ here use the following interval evaluation of $j_l$ to avoid cancellation:
\[
 T_0=R^l/(2l+1)!!,\qquad
 T_j=-T_{j-1}R^2/(2j(2l+2j+1)),\quad
 j_l(R)\in\sum_{j=0}^{24} T_j+[-2m,2m],\quad m=\sup|T_{24}|.
\]
This is the spherical Bessel power series, whose absolute ratios beyond index 24 are less than $1/2$. The Bernstein loop with $\xi=1,n=21$ and $d_i=-\sum_{j=i+1}^{22}p_j$ gives a lower bound greater than $.75$ in both evaluations. Here $d(t)=(P(t)-P(1))/(1-t)$. The true $\mathcal P(1)=0$, and subtracting the endpoint before dividing costs at most $\eta$ for the neglected tail by the derivative estimate of Lemma 1. This proves (B2). All finite inequalities above can be checked using integer endpoint arithmetic, with no sampling of an unknown angular remainder.

# Lemma 3. Departure from the north pole

## statement
Let $R\in I$ and measure the argument of $U_R(0,R+s)$ relative to $q_R(1)$ using the continuous determination tending to zero as $s\downarrow0$. Uniformly for $R\in I$,
\[
 \arg(U_R(0,R+s)/q_R(1))
    =\frac{\Im(q_R'(1)/q_R(1))}{3R^2}s^2+O(s^3).
\]

## proof
In spherical coordinates write the total as $u(r,\mu)$, with $u(R,\cdot)=0,\ u_r(R,\cdot)=q_R$. The operator on angles is $\Delta_S=\partial_\mu((1-\mu^2)\partial_\mu)$. By the Helmholtz equation and its radial derivative at the sphere,
\[
 u_{rr}(R)=-2q_R/R,\qquad
 u_{rrr}(R)=(6/R^2-1)q_R-R^{-2}\Delta_S q_R.
\]
At the north pole $\Delta_S q_R=-2q_R'(1)$. Divide the Taylor expansion by $s q_R(1)$. Its constant term is one and its linear term is real, $-s/R$. Taking the imaginary part of the logarithm proves the assertion. The remainder is uniform: (B1) on the axis after dephasing is a polynomial series with terms bounded by $u_l$ from Lemma 1 and with t-derivatives up to order four bounded by repeated Markov inequalities, summable uniformly. The finite-radius coordinate change and plane phase have bounded derivatives locally, and $|q_R(1)|$ is bounded below by continuity and Lemma 2.

# Theorem. Four strict reference signs including arbitrarily short axial increments

## statement
At $k=1$ and radius $3/2$ the exact unit-plane Dirichlet sphere satisfies the four strict inequalities of Lemma 2, in the order negative, positive, negative, positive. For every sufficiently small fixed $s>0$ one can choose a radius $R\in(1.7712304808,1.7712304809)$ for which the continuous argument of the nonvanishing pressure $q_R$ increases from south to north through a span strictly less than $2\pi$, but for some $-1<\mu_1<\mu_2<\mu_3<1$ and unit complex $\zeta$, the imaginary parts after multiplication by $\zeta$ of
\[
       q_R(\mu_1),\quad q_R(\mu_2),\quad q_R(\mu_3),\quad U_R(0,R+s)
\]
have signs $-,+,-,+$ respectively. For both choices of sphere (B2) holds. This is a statement about reference solutions, requiring no realization of a prescribed shell spectrum.

## proof
For the second assertion let $\Phi(R)$ be the phase span, the integral of $v$ in Lemma 2 from $-1$ to 1. It is continuous by the uniformly convergent series and nonvanishing of the pressure, and $0<\Phi(R)<11<4\pi$. At $R_+$ the positive imaginary and real parts of $Z_R$ would also allow a tiny positive phase span a priori. But the bounds in the proof of Lemma 2 give $D_{\rm true}>1$ and $|Q|<1001$ on the whole interval, hence $\Phi(R)>2/1001^2$. At $R_+$, the positive principal argument is smaller than $10^{-9}/3$, so $\Phi(R_+)>2\pi$. At $R_-$ its negative principal argument has modulus below $10^{-9}/3$, so the positive span below 11 lies strictly below $2\pi$. The closeness to zero here uses the individual endpoint enclosures, and the exclusion of $4\pi$ minus a small quantity uses $4\pi-11>1$.

Let $\delta(R,s)$ be the phase increment of Lemma 3. For all sufficiently small $s>0$, uniformly in R, $s^2/4<\delta(R,s)<s^2$ by the north derivative bound. Fix such s, reducing its upper threshold so that $\Phi(R_-)<2\pi-s^2/8$. Choose R by continuity with $\Phi(R)=2\pi-s^2/8$. Rotate by $\zeta$ so the initial pressure phase is $-s^2/16$. The final axis phase measured on this lift is
$2\pi-3s^2/16+\delta(R,s)$, lying strictly between $2\pi$ and $3\pi$ for small s. Use interior latitudes at which the rotated pressure phases are $-s^2/32,\pi/2,3\pi/2$, in this order. Existence follows from strict monotonicity. These signs have strict margins for each chosen s, without any assertion of a uniform margin as $s\downarrow0$. The first assertion and (B2) follow directly from Lemma 2.


Use AGENTS.md to verify the above proof for the statement.