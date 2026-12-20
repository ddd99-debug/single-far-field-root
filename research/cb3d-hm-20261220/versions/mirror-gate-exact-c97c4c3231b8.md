# No exact affine correction of any size on the actual gate

HM author theorem. This is a separate argument from the quantitative price in mirror-gate-log.md. It uses only **two** pressure rows. At the gate the square of the first displacement has the same size as the logarithmic displacement, so the previous three-row formula from turn.md cannot be used as stated.

## 1. Scope

Use a fixed sufficiently small member of (G5) in gate.md with the indicated $J$ symmetry and genuine smooth neck, lower annulus and reservoir. The triaxial chamber is allowed. More generally retain the actual collar of both sides of the outer rim, $JA=A$, the free generators and exposure specified below. No bound in any norm on the real smooth velocity is imposed. Take the actual unit plane $p=e^{iz_{\rm cart}}$, the physical total $U$, its pressure $q_A$, and
$$
          W=\lambda U+V,\qquad \lambda\in\mathbb R ,
$$
where $V$ is outgoing, solves Helmholtz in the whole own fluid and is smooth up to the true wall. Use $M$ for reflection of $x$. Assume
$$
          W=W\circ M\ \text{in }E,\qquad
          [W\circ M,q_A]=0
                \ \text{on the positive exposed collar}.         \tag{X1}
$$
Here $[\, ,\, ]$ is the two-by-two determinant of the real and imaginary components, continued bilinearly when used in complex arguments.

**Theorem.** Under these hypotheses $W=0$ and $\lambda=0$. In particular for $V=V_h$ with the actual trace $-h q_A$, real smooth $h$, either vanishing of the real observation on an open visible patch or vanishing of the full mirror far-field difference forces $\lambda=0$, $h=0$. This rules out exact affine cancellation at $\lambda=1$ for **each** such member, without a growth condition on the velocity as $a\downarrow0$.

Indeed a vanishing real observation gives zero projected Cauchy data of the mirror difference, so that real projection vanishes throughout $E$ by interior continuation. The difference is outgoing since the incident plane is mirror invariant. Taking radii $2\pi n$ and $2\pi n+\pi/2$ in its far asymptotic kills both components of the far field. Rellich and continuation then give the first part of (X1), also directly in the far-field test. Its trace gives the second part, since the positive collar is exposed and its reflected points are in the own fluid. If $\lambda=0$ and $W=0$, the trace $-h q_A$ vanishes. The actual pressure cannot vanish on an open wall patch by Cauchy uniqueness and nonvanishing of the plane at infinity. Thus $h=0$ by continuity.

Only on the visible part is such a reflection invoked. In the gate geometry the negative material is confined over $a/2<r<a$ by throat-geometry.md, and the full generators $x<0,r=a$ lie in the own fluid. Near the outer rim the own side is $y>f(t,\phi)$ in coordinates
$$
         y=-x,\quad t=r-a,\quad
         (y_{\rm cart},z_{\rm cart})=(a+t)(\sin\phi,\cos\phi).
$$
The collar on $t>0$ is given by $f<0$, with $f=-t+O(t^2)$, and on $t<0$ it has $f>0$ with the same leading term. The local overlap with its mirror is exactly the gap $f<y<-f$ for $t>0$, in $E$ by the visible radial path in the mirror. These are the only overlap and generator properties used here.

## 2. Characteristic data and pressure transport used

The following notation is that of turn.md and turn-transfer.md with wavenumber one. Use $\beta$ for the second characteristic coordinate, reserving $b$ for the outer sphere radius. Gauge the two real components of the physical fields by $\sqrt{a+t}$, writing $w$ for $U$ and $Y$ for $W$ after this operation. Then
$$
   z=y-it,\quad \beta=y+it,\quad
   4w_{z\beta}=-P(t)w,\qquad
   P(t)=1+(a+t)^{-2}(\partial_\phi^2+1/4).                       \tag{X2}
$$
The gauge multiplies both wall components by a common positive factor and removes the radial first derivative. All coefficients and estimates in the rest of this proof may depend on the fixed member.

We use the proved characteristic construction and moving-endpoint inverse of turn-transfer.md §§1–2. We recall the exact inputs to make the applicability clear. The actual physical Dirichlet field has a characteristic derivative $G(z)=w_z(z,0)$ holomorphic for
$$
  0<|z|<l,\qquad -3\pi/4-\delta_0<\arg z<\delta_0               \tag{X3}
$$
for some $l,\delta_0>0$, with all fixed Taylor orders on slightly smaller sectors and a fixed angular strip. Its Taylor coefficients are precisely the derivatives of the physical formal series restricted to $\beta=0$. The angular analyticity used for this conclusion requires the true wall on **both** sides to have uniform angular analytic dependence with the smooth transverse bounds there. For the lower annulus the only nonradial term near the rim is the flat oscillatory factor times $1+\frac14\cos\phi$ of throat-geometry.md. For the positive side the explicit formula below is analytic for $|\Delta t|<c t$ about positive real $t$, and its deviation from the radial parabolic wall is flat with every fixed derivative on such smaller disks and a fixed angular strip. Thus the angular pullback, the scaled positive-side Cauchy boxes and the harmonic-coordinate integrals in those sections apply to this member. The angular pullback is cut off in that collar, so no analytic condition is required in the reservoir. We use none of the particular winding estimates in §3 of that file.

More explicitly, for the true positive wall put $\beta=f+it$ and invert to get
$$
                 z=m(\beta,\phi)=\beta-2i\,t(\beta,\phi).
$$
The true $w_z$ on this wall is a common nonzero complex factor times the pressure pair. This follows from the two traces $w=0$ and the nonzero $y$ component of the wall normal. Its continuation along a contour in $\beta$ is given by $H(m(\beta,\phi),\beta)$ with
$$
 H(z,\beta)=G(z)-\tfrac14\int_0^\beta
       P((v-z)/(2i))\left(\int_{m(v,\phi)}^z H(s,v)\,ds\right)dv . \tag{X4}
$$
Angular differentiation acts on the whole inner integral at fixed free variables. The cited inverse requires $m$ holomorphic in a common angular strip with values in (X3), and the size and total variation of $m$ there and the contour length bounded by $C l'$ for $l'>0$ sufficiently small compared with $l$. The two ordered integrations in each iterate supply two factorials, which absorb the angular differentiations with equal strip losses. Thus one has a uniformly bounded inverse on bounded sources after a fixed angular strip shrink, also under the short continuations used below. In particular this construction is valid at self-crossings of the path with the lift followed continuously. The control field $W$ has no angular analyticity requirement.

On real $0\le z,\beta\le l'$ define
$$
 \begin{aligned}
 (\mathcal K H)(z,\beta)
    &=-\tfrac14\int_0^\beta P((v-z)/(2i))\int_v^z H(s,v)\,ds\,dv,\\
 H_0&=G+\mathcal K H_0,\qquad A(y)=H_0(y,y),\\
 H_1(z,\beta)&=-\tfrac i2\int_0^\beta P((v-z)/(2i))A(v)\,dv
                                                   +\mathcal K H_1(z,\beta).
 \end{aligned}                                                     \tag{X5}
$$
These also allow free $z$ in a small part of (X3). The functions have the fixed-order expansions at zero given by these integrals, and $\partial_\beta H_0(y,y)=0$, $\partial_z H_0(y,y)=A'(y)$. The prime denotes differentiation on the real diagonal.

## 3. A critical winding for the actual positive graph

In (G5) write the signed sphere parameter on this lower branch as $\tau(t)=-\sqrt{1-(a+t)^2/b^2}$, put $v_e=\sqrt{1-a^2/b^2}$, and set
$$
 \sigma(t)=b^2v_e(\tau(t)+v_e)/a^2,\quad
 S(t)=((a+t)^2-a^2)/(2a^2),\quad
 B=b(1-v_e)+a .
$$
Then $\sigma(0)=0$, $\sigma'(0)=1/a$. With $v=1/(e^{\sigma(t)}-1)$ and $h_*=-B e^{-v}$ the actual positive wall is
$$
       f(t,\phi)=-t-\frac{t^2}{2a}+h_* D(t,\phi,h_*),\qquad
             D(0,\phi,0)=1+\frac{a^2\cos\phi}{100 b}.           \tag{X6}
$$
Here $D$ is analytic in $t,h_*,\phi$ near their real collar values, including $t=h_*=0$. Indeed subtract $-a S$ from the negative of (G5), write $L=-h_*/B$ there, and divide the difference by $h_*$. The difference from the first term contains $1-e^{-\sigma L}$ and its division is regular. This also verifies the positive-side flatness used in §2. The variable $h_*$ here is a complex contour variable and is independent of any applied velocity $h$.

The local inverse $t=T(v)$ is analytic in $v^{-1}$ near zero, with $T(v)=a/v+O_a(v^{-2})$ and real coefficients. Let
$$
          n=(2N+1)\pi,\qquad \epsilon=a/n,\qquad
          c_N=i\epsilon,\qquad
          \Lambda=\frac{\epsilon^2}{a}\log(1/\epsilon).
$$
Use the lifted determination
$$
           v=\log(B/h_*)-in,\qquad t=T(v),                     \tag{X7}
$$
starting at $h_*=\epsilon^4$ real positive and using a continuous log on the right half-plane. This gives exactly $-B e^{-v}=h_*$. On the paths below from $\epsilon^4$ up to a fixed small length,
$$
 \begin{aligned}
  t&=i\epsilon+\frac{\epsilon^2}{a}\log(B/h_*)+O_a(\epsilon^2),\\
  h_*\,\frac{dt}{dh_*}
     &=-\frac{\epsilon^2}{a}(1+O_a(\epsilon\log(1/\epsilon))).
 \end{aligned}                                                     \tag{X8}
$$
The bounded remainder in the first line includes the second Taylor coefficient of $T$. These estimates follow by expansion since the logarithm is $O_a(1+\log(1/\epsilon))$ in modulus.

Choose the reference wall $f_0=-t-t^2/(2a)+h_*$ and $\beta_0=f_0+it$. The reference path uses the following pieces.
* Follow positive real $t$ from zero to $T(|v_*|)$, where $v_*=\log(B/\epsilon^4)-in$. Follow the circular arc $v=|v_*|e^{-i\psi}$ to $v_*$. On the arc $|h_*|\le\epsilon^4$, $|t|\asymp\epsilon$, and $\Re t\ge 3\Lambda$ for large $N$ by the real part of $a/v$.
* Starting at the lifted $h_*=\epsilon^4$, increase on the real axis up to $h_0=\Lambda/4$. Travel in straight segments
$$
       h_0\ \longrightarrow\ h_0+i\epsilon\
           \longrightarrow\ 4\epsilon+i\epsilon\
           \longrightarrow\ 4\epsilon .
$$
Then increase on the positive real axis to $\eta=\epsilon^{3/4}$. The path stays on the same logarithmic branch. On the real part up to $h_0$ and on the detour, $\Re t\ge .9\Lambda$ and $\Im t=\epsilon+O_a(\epsilon^2)$ for all large $N$.
* From the current $\beta_0(\eta)$ take a short segment to $\beta=\eta$ and then the real $\beta$ axis to a fixed small $y>0$. For $h_*\ge\eta$ real, disks $|\Delta h_*|\le h_*/4$ give $\beta_0=h_*+O_a(\epsilon)$ with derivative $1+O_a(\epsilon^2/h_*)$. They admit this continuation by inversion in overlapping disks. On this last piece the reference $h_*$ is within $O_a(\epsilon)$ of the real coordinate, with small relative error.

We next check the actual inverse on a fixed strip of angles, keeping the reference path in $\beta$ independent of angle. On the first real ray and arc, the reference derivative in $t$ is $-1+i+o(1)$ as $N$ grows, uniformly on the shrinking pieces, since $h_*'(t)=O_a(|h_*|/|t|^2)$. Implicit inversion for the actual wall changes $t$ by $O_a(|h_*|)$ and has bounded derivative with respect to $\beta$. For instance at each such point use a disk in $t$ of small radius proportional to $|t|^2$ on which the exponential changes by at most a fixed factor. The perturbation is much smaller than that radius and the linear term dominates. The first real wall germ and the reference path are connected by this same exponentially small change inside the initial continuation sector.

On the lifted pieces of (X7), solve the actual equation $f(t_\phi,\phi)+it_\phi=\beta_0$ by putting
$$
        t_\phi=T(v-\rho),\qquad h_{*,\phi}=h_* e^\rho.
$$
For small $\rho$ this equation is
$$
 (-1+i)(t_\phi-t)-(t_\phi^2-t^2)/(2a)
                 +h_*(e^\rho D(t_\phi,\phi,h_*e^\rho)-1)=0 .     \tag{X9}
$$
Its reference linear coefficient is
$$
                      (1-i)\epsilon^2/a+h_* .
$$
Its modulus is bounded below by $c(\epsilon^2/a+|h_*|)$, since the lifted $h_*$ is in the closed first quadrant or has arbitrarily small argument on the final continuation. The same observation gives a nonzero reference $\beta_0$ derivative in $h_*$ of size comparable to $1+\epsilon^2/(a|h_*|)$, by (X8). Choose a small fixed disk $|\rho|\le\rho_0$. On it $d t_\phi/d\rho=-(\epsilon^2/a)(1+O_a(\epsilon\log(1/\epsilon)))$. The derivative of the left side of (X9) differs from the reference linear coefficient by an arbitrarily small fixed fraction of $\epsilon^2/a+|h_*|$ by taking $\rho_0$ small, then the gate parameter $a$ sufficiently small for the displayed angular coefficient in (X6), then $l'$ sufficiently small depending on the member, and finally $N$ large. The same choices make the value at zero at most a small fraction of $\rho_0 |h_*|$. This uses analyticity of $D$ and bounded first derivatives at fixed $a$ on a small angular strip. Linear dominance gives a unique small root with nonzero derivative and $|\rho|\le C |h_*|/(\epsilon^2/a+|h_*|)$. These germs agree at joins including the end of the circular arc and continue in the angular strip. In particular
$$
                  t_\phi=t+O_a(\epsilon^2).
$$
The derivative in $h_*$ is $O_a(\epsilon^2/|h_*|)$ by the derivative ratio of the reference and actual $\beta$ maps. Indeed the actual derivative with respect to $t_\phi$ has modulus comparable to $1+a|h_*|/\epsilon^2$ by dividing the $\rho$ derivative by $d t_\phi/d\rho$. The variation over the lifted portion is $O_a(\epsilon^2\log(1/\epsilon))$, uniformly in the strip.

It follows that the contour in $\beta$ and the endpoints $m=\beta-2it_\phi$ have the required size and total variation in §2. For (X3), on the initial ray and arc $m=(-1-i)t+O_a(t^2)$ with argument between $-3\pi/4-o(1)$ and $-\pi/4+o(1)$. On the lifted part $m=h_*+(-1-i)t+O_a(\epsilon^2)$ has real part at least $c(\epsilon+|h_*|)$ and imaginary part from $-\epsilon+O_a(\Lambda)$ to at most $O_a(\Lambda)$ on the detour and real portions. On the final continuation use $m=\beta-2it_\phi=\beta+2\epsilon+O_a(\Lambda)$, with $\Re\beta\gtrsim\eta$. Thus the entire path stays in the stated sector, shrinking $l'$ first as needed. The pressure transport (X4) is justified.
## 4. Continuation of the actual comparison field at the critical angle

By (X1), the smooth own-side fields $W(y,t,\phi)$ and $W(-y,t,\phi)$ glue on the local union
$$
        \{y>f(t,\phi)\}\ \cup\ \{-y>f(t,\phi)\}
$$
as in mirror-turn-union.md §§1–2. Their values agree only where required, in the open overlap lying in $E$. At fixed real $\phi$ evaluate at complex $y,t$, writing $u_0=|y|+|t|$. The disk condition sufficient for a single Green continuation is
$$
 \min_{-1\le s\le1}\max\{\Re(t+y)+(\Im t-\Im y)s,\
                       \Re(t-y)-(\Im t+\Im y)s\}
                             > C_a u_0^2 .                       \tag{X10}
$$
Here $C_a$ is any sufficiently large fixed constant for the member. This version with a quadratic right side follows from the same argument as (J3), which we spell out because a fixed positive relative margin would fail on the present arc.

Write the Cartesian complex point as $Z_R+i Z_I$. If a real point $P$ gives a nonpositive real squared distance to it, then $P-Z_R$ is perpendicular to $Z_I$ and has length at most $|Z_I|$. Its signed $y$ and radial projections are $(\Im t,-\Im y)s$ for some $|s|\le1$. The true radial displacement from these projections differs by at most $O_a(u_0^2)$ since the base radius is $a>0$. The angular change is $O_a(u_0)$, and $f=-t+O_a(t^2)$ uniformly. Thus (X10) puts the entire disk of possible points strictly inside the local union, including its center. The artificial boundary of a fixed small real truncation stays away. Consequently the Green kernel of the union and its first boundary derivatives use the principal square root throughout, without crossing its cut. The real Green formula applies since the two smooth solutions have bounded derivatives up to the edge, whose deleted tube has vanishing area. The resulting holomorphic evaluation agrees with the real solution and with its continuation along the path. A common factor $\sqrt{a+t}$ is imposed afterwards.

Test (X10) at the actual $t_\phi$ and $y_\phi=\beta-it_\phi$. On the real starting ray $y_\phi=-t+O_a(t^2)$ to the required precision, and the second entry of the maximum is comparable to $2t$. On the arc $y_\phi=-t+O_a(\epsilon^2)$ and the same entry is $2\Re t+O_a(\epsilon^2)$. This dominates $C_a u_0^2$ since $\Lambda/\epsilon^2\to\infty$.

On the real lift before the detour and throughout the detour the two entries, in their displayed order, are
$$
 \Re h_*+(2\epsilon-\Im h_*)s+O_a(\epsilon^2),\qquad
 2\Re t-\Re h_*-\Im h_*s+O_a(\epsilon^2).
$$
Before the detour the second entry is at least $\Lambda$ for large $N$. On the ascent the first entry for $s\ge0$ is at least $\Lambda/4+O_a(\epsilon^2)$ and the second for $s\le0$ is at least $\Lambda$. On the horizontal part the sum equals $2\Re t+O_a(\epsilon^2)$ for every $s$. On the descent the first entry is at least $2\epsilon+O_a(\epsilon^2)$. Thus (X10) holds throughout. On the subsequent real lift with $h_*\ge4\epsilon$ the first entry is at least $h_*/2+O_a(\epsilon^2)$, sufficient on a small fixed neighborhood. On the last short segment and real $\beta$ continuation the same conclusion follows from $\Re\beta\gtrsim\eta\gg\epsilon$.

For fixed real $\phi$ the determinant in (X1) continues identically zero along this path, with first argument the gauged Green evaluation at $(y_\phi,t_\phi)$ and second argument $H(m(\beta,\phi),\beta)$. On the initial curve the first argument is precisely the reflected value, the second a nonzero multiple of the pressure. The original real curve can be carried to the reference germ by the small inverse displacement in §3, where (X10) still holds. The angular complex strip was used only for $w$ and its moving endpoints. At the terminal $\beta=y>0$ fixed, the Green evaluation is a genuine continuation from the **own** generator $(y,0)$, since it is an interior point and the complex displacement tends to zero.

## 5. Only two pressure rows

On the initial portion through $\beta=\eta$ the length and endpoint sizes are $O_a(\eta)$. Keeping $z$ free, including at fixed small nonzero values, the argument of turn-transfer.md §4 gives
$$
           H^{(N)}(z,\eta)=H_0(z,\eta)+O_a(\eta^2).
$$
Indeed the first iteration of (X4) may replace $H^{(N)}$ in the integrand by $G$ at cost $O(\eta^2)$ after strip shrink since $H^{(N)}-G=O(\eta)$ there. Replacing the lower endpoint $m$ by zero costs another $O(\eta^2)$. The remaining integral is path independent since its $\beta$ integrand is analytic through zero. The same formula holds on the real straight path for $H_0$. This estimate accounts for early integration with **fixed** free $z$.

On the late real segment $\eta\le v\le y$ we have $m(v)=v-2i c_N+O_a(\epsilon^2\log(1/\epsilon))$ uniformly on the strip. A first subtraction of (X4) and (X5) with the moving-endpoint inverse yields $H^{(N)}-H_0=O_a(\epsilon)$. In the short integral from $m(v)$ to $v$ one can therefore replace the integrand by $A(v)$ at cost $O_a(\epsilon^2)$ after one further strip shrink, since $\partial_zH_0$ is bounded. The resulting source is $-i c_N/2$ times the integral of $P A$ in (X5), up to $o_a(\epsilon)$. Extending the linearized source to $0<v<\eta$ costs $O_a(\epsilon\eta)$. Since $\eta^2=o(\epsilon)$, another inversion gives
$$
            H^{(N)}(z,y)=H_0(z,y)+c_N H_1(z,y)+o_a(\epsilon).
$$
At the terminal real $\beta=y$, the arguments of $Y$ are $(y-i c_N+o_a(\epsilon),c_N+o_a(\epsilon))$ and the free $z$ is $y-2i c_N+o_a(\epsilon)$. Taylor expansion on the fixed interior disks gives two successive rows with $Y_0=Y(y,0,\phi)$,
$$
   [Y_0,A]=0,\qquad
   [Y_t-iY_y,A]+[Y_0,-2i A'+H_1(y,y)]=0 .
$$
Adding $i$ times the derivative of the first row to the second gives
$$
              [Y_0,A]=0,\qquad
        [Y_t,A]+[Y_0,-i A'+H_1(y,y)]=0 .                         \tag{X11}
$$
No second-order separation of $c_N^2$ and a logarithmic displacement is asserted.

## 6. A forced discrepancy between the two Taylor denominators

If $Y_0$ vanishes identically on the generator patch, it vanishes on every generator $y>0,r=a$ by continuation. The plane is independent of $y$ and nowhere zero, so decay yields $\lambda=0$. The outgoing field vanishes identically as well. Indeed on the disk $r\le a$ for large $y$ it has a normally convergent expansion $e^{iy}y^{-1}\sum_{n\ge0} w_n(u)y^{-n}$ with derivatives, by the outgoing kernel expansion on a fixed enclosing sphere. The first nonzero coefficient would be harmonic in the transverse disk by the equation and zero on its boundary, impossible. Thus $W=0$ by continuation. We may assume instead that the real pair $Y_0$ is nonzero on a dense open set by interior analyticity.

Every nonzero real combination of the two components of $U$ has finite transverse vanishing order about the circle. Indeed a flat transverse jet along the entire circle would give a flat full jet at each point. Finite order follows by the smooth Dirichlet boundary argument of rim-moments.md §5. Nonvanishing of the scalar field follows from the unit plane at infinity, since no nonzero real projection vanishes identically there. The Taylor coefficients are real analytic in angle by §2.

Write $w_n$ now for the degree $n$ homogeneous transverse Taylor term of the gauged physical pair $w$. Let $j+1$ be the first nonzero degree, $j\ge0$. The first term is harmonic in the transverse plane by (X2), zero on the tangent line $y=-t$. Thus on the real slice
$$
    w_{j+1}=\Im\big((e^{3\pi i/4} z)^{j+1}\big)q(\phi),\qquad
    G(z)=\gamma_j z^j q+O(z^{j+1}),\qquad
    \gamma_j=\frac{(j+1)e^{3\pi i(j+1)/4}}{2i},
$$
where $q$ is a nonzero real analytic real pair, now denoting the leading jet coefficient only. The two components of $A$ need not be real, but (X11) implies $[A,\bar A]=0$ everywhere by continuity. Work in an interval where $q_1\ne0$ after a fixed real rotation. Write
$$
       r(y,\phi)=A_2/A_1,\qquad r_0=q_2/q_1,\qquad
       \mathfrak l(v)=v_2-r_0 v_1 .
$$
For small positive $y$, $r$ is real. All expansions below can be differentiated to the needed fixed orders by the smooth characteristic jets and (X5).

The next term $w_{j+2}$ is harmonic. Its projection by $\mathfrak l$ vanishes on the tangent line. To see this fix $\phi$ and expand the actual zero wall value to degree $j+2$. The displacement from that line in the leading term is parallel to $q$, so disappears after $\mathfrak l$. Thus the degree $j+1$ coefficient of $\mathfrak l G$ is $\gamma_{j+1}$ times a real scalar. The correction in $H_0$ starts at order $j+2$ on the diagonal. Since $\gamma_{j+1}/\gamma_j$ is nonreal and $r$ is real, that real scalar vanishes. It follows that $\mathfrak l w_{j+2}=0$ as a homogeneous polynomial.

At the following degree the equation has the explicit particular solution
$$
              -\frac{z\beta}{4(j+2)}P(0)w_{j+1}.
$$
Indeed $\partial_z\partial_\beta(z\beta w_{j+1})=(j+2)w_{j+1}$ by homogeneity and harmonicity. This particular solution vanishes on the tangent line since $w_{j+1}$ has a scalar angular factor there and the vanishing transverse factor is angle independent. Its derivative in $z$ at $\beta=0$ is zero. The rest of $w_{j+3}$ is harmonic, and its $\mathfrak l$ projection vanishes on the tangent line. Here both lower terms are annihilated as polynomials by $\mathfrak l$, so all effects of the actual graph displacement drop out in this projected value equation. In the PDE we have first applied $P(0)$ to the actual vector $w_{j+1}$, **before** projection. No angular derivative was commuted past $\mathfrak l$.

Consequently for a real scalar $q_*(\phi)$,
$$
             \mathfrak l G(z)=\gamma_{j+2} z^{j+2}q_*+O(z^{j+3}).
$$
But the first integral correction in (X5) at $(y,y)$ uses
$$
             \int_0^y\int_v^y s^j\,ds\,dv=\frac{y^{j+2}}{j+2}.
$$
All other contributions to that correction are of higher order, by replacing $G$ with its leading term and $P$ with $P(0)$ and using the two-power gain of $\mathcal K$ on a shrinking square. Hence
$$
       r-r_0=y^2\left(
          \frac{\gamma_{j+2}}{\gamma_j}\frac{q_*}{q_1}
             -\frac{\mathfrak l(P(0)q)}{4(j+2)q_1}\right)+O(y^3).
$$
The gamma ratio is purely imaginary and nonzero. The second term in parentheses is real. Thus $q_*=0$, and differentiating gives
$$
          r'=-\frac{y}{2(j+2)}\frac{\mathfrak l(P(0)q)}{q_1}
                                                     +O(y^2).     \tag{X12}
$$

The middle comparison row in (X11) gives a **different** denominator. Indeed $Y_0,Y_t$ are real and $Y_{02}=rY_{01}$. Divide by $A_1$ and take imaginary parts on the dense open set where $Y_{01}\ne0$, then use continuity. This gives
$$
 \begin{aligned}
    r'&=\Im\!\left(\frac{H_{1,2}(y,y)-rH_{1,1}(y,y)}{A_1}\right)\\
      &=-\frac{y}{2(j+1)}\frac{\mathfrak l(P(0)q)}{q_1}
                                                     +O(y^2).     \tag{X13}
 \end{aligned}
$$
In fact the leading term in $H_1$ is $-i\gamma_j y^{j+1}P(0)q/(2(j+1))$ by the single integral in (X5). Comparing (X12) and (X13) forces $[q,\partial_\phi^2 q]=0$ on the interval, hence everywhere. Therefore $[q,\partial_\phi q]$ is constant. Since the actual field is $J$ even by uniqueness, its leading jet is even and this constant is zero. The analytic pair $q$ is parallel to a fixed real direction on the entire circle.

After rotating to that direction the two scalar components have first derivative orders $j<n$ in $G$, both finite by the unit incident plane. On a smaller angular interval where their two leading coefficients are nonzero, $r$ tends to zero and $r/y^{n-j}$ tends to a nonzero limit. The first line of (X13) instead gives $r'=O(y^{n-j+1})$, since each component of $H_1$ gains a power relative to its own order. Integration from zero contradicts the nonzero limit. This proves the theorem.

The argument comparing (X12) and (X13) also removes the need for a third pressure row in the earlier $J$-even winding tests whenever the first two rows and the same physical Taylor properties hold. The critical detour in §§3–4 and the full own-side pressure transfer remain essential for the present nonoscillating positive graph. No assertion of exact comparison for arbitrary non-$J$-symmetric reservoirs is made here.

