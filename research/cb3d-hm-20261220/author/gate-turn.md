# No exact affine correction at any cost on the finite gate

HM author proof. Fix a sufficiently small positive **finite** $a$ in (G5) of gate.md, without taking a limit of the physical bodies. Put $K=1$, $U=U_{A_a}[p]$, and $W=\lambda U+V$, where $\lambda$ is real and $V$ is smooth to the wall, outgoing and solves the homogeneous Helmholtz equation throughout the actual own fluid. If
$$
 W=W\circ M\ \text{in } E,\qquad [W\circ M,q_A]=0
                         \ \text{on the exposed collar},          \tag{GT1}
$$
then $W=0$, $\lambda=0$. In particular the kernel of the map
$$
  (\lambda,H)\longmapsto
      \Re\{\eta\partial_x(\lambda U+V_H)\}|_P,
  \qquad |\eta|=1,\quad H\in C^\infty(\partial A_a;\mathbb R)
$$
on any visible open plane patch is zero. Indeed the real Cauchy data for the reflected difference vanish there. Continuation on the **unbounded** common fluid, the two outgoing radial phases and Rellich give full evenness there. The material trace of $V_H$ is $-H q_A$, giving (GT1) by evenness because $MX$ is in the own fluid at an exposed $X$. Once $V_H=0$, density of nonzero pressure by Cauchy uniqueness gives $H=0$. For $\lambda=1$ the observation can therefore never be erased exactly, even with an unbounded choice of the budget. This supplements the quantitative bounds in gate.md. The independent pressure obstruction in tangent-disk.md does not imply this statement about an affine correction.

## 1. Transfer to prove

Use turn.md and turn-first.md including the signed coordinate $y=-x$, $t=r-a$ and characteristics $z=y-it,\ b=y+it$. Denote the outer sphere radius of gate.md by $B$ here. The hidden overhang is in $x>0$, and the whole generator $r=a$, $x<0$ is free, by throat-geometry.md. The real own side near the circle is $y>f_*(t,\phi)$ with $f_*=-t+O(t^2)$. The overlap with the corresponding mirrored side there is entirely in $E$ because the mirror plane connects radially to infinity. Thus (GT1) gives the single solution on the **local union** (J2) in mirror-turn-union.md, with no use of equality in $H$. In that reference use only §§1–2.

For the original field the sector and angular conclusions of turn-transfer.md §§1–2 hold. Indeed the positive graph has analytic coefficients in angle times an exponential flat with all fixed derivatives in a small sector of the positive $t$ ray, as seen below. The negative graph of throat-geometry.md need only be smooth through the tip and analytic by angle on a fixed strip with uniformly bounded fixed derivatives there, which follows from its flat exponential times an oscillation on the real radial interval. The pullback by localized angular translations can be confined to these charts. This gives the analytic angular Taylor coefficients and the genuine free characteristic $G(z)$ in the convex sector $D$ there. We keep $D$ of angle from $-3\pi/4-\delta$ to $\delta$ for some small fixed $\delta>0$. Equation (T7) on a continued inverse of the positive graph will supply the actual pressure. It remains to prove (TF1) of turn-first.md with $c_N=i\epsilon$, $\epsilon=a/(2\pi N)$ as $N\to\infty$. The parameter $a$ stays fixed in this limit.

## 2. Path through the critical angle

Near $t=0$ the (G5) exponent and the positive graph have the form
$$
 \begin{split}
 \Phi(t)&=-1/(e^{\sigma(t)}-1)=-a/t+\kappa+O_a(t),\\
 h(t)&=-B_*e^{\Phi(t)},\qquad B_*=B(1-v_e)+a>0,\\
 f_*(t,\phi)&=-t-t^2/(2a)+h(t)D_*(t,h(t),\phi),\\
 D_*(0,h,\phi)&=1+a^2\cos\phi/(100B).
 \end{split}                                                     \tag{GT2}
$$
Here $D_*$ is jointly holomorphic for small $t,h$ on a fixed angular strip. Indeed $\sigma(0)=0$, $\sigma'(0)=1/a$, and the factor $e^{-\sigma L}-1$ in (TD2) is divisible by $h$ there. Use the exact graph with $\cos\phi=0$ as the reference $f_0$ for the path $b=f_0(t)+it$.

For $h$ from $i\epsilon^4$ to a fixed small positive $l'$ along the path below, take the inverse
$$
 \Phi(t)=2\pi iN+\log(-h/B_*).
$$
Use one continuous logarithm with bounded imaginary part, also in small relative neighborhoods of those paths. Inversion near the simple pole gives
$$
 \begin{split}
 t&=i\epsilon-\frac{\epsilon^2}{a}\{\log(-h/B_*)-\kappa\}
                      +O_a(\epsilon^3\log^2\epsilon),\\
 h\,dt/dh&=-\frac{\epsilon^2}a(1+O_a(\epsilon|\log\epsilon|)).
 \end{split}                                                     \tag{GT3}
$$
In particular $\Im t=\epsilon+O_a(\epsilon^2)$, and for $\epsilon^4\le |h|\le4\epsilon$,
$\Re t\ge c_a\epsilon^2\log(1/\epsilon)$.

Start with the real ray out to the modulus of $t(i\epsilon^4)$, then rotate on a circular arc to this point. Up to there $|h|\le C_a\epsilon^4$ on the arc by the real part of $-a/t$. Follow (GT3) along
$$
 i\epsilon^4\longrightarrow i\epsilon
 \longrightarrow 3\epsilon+i\epsilon
 \longrightarrow 3\epsilon\longrightarrow l'.                  \tag{GT4}
$$
On the ray and arc the reference derivatives of $b$ and $z$ with respect to $t$ are $-1\pm i+o(1)$. On (GT4) their derivatives in $h$ are
$$
       1+(1\mp i)\epsilon^2/(a h)+o(1+\epsilon^2/(a|h|)).
$$
The leading moduli are bounded below by an absolute constant times $1+\epsilon^2/(a|h|)$, since on the ascent $h$ is positive imaginary, and subsequently $|h|\ge\epsilon$. All path lengths are $O(l')$ for $N$ sufficiently large.

We give details to keep the nonconstant angular amplitude of the *actual* inverse. At a fixed point of (GT4) put $d_0=\min(|h|,\epsilon^2/a)$. In $|\Delta t|\le c d_0$ we have
$$
 |h(t+\Delta t)|\le C|h|,\quad
 |h'|\le C|h|a/\epsilon^2,\quad |h''|\le C|h|a^2/\epsilon^4
$$
for fixed small absolute $c$, all sufficiently large $N$ depending on $a$. The derivative of the reference $b$ in $t$ is bounded below by $c_1(1+|h|a/\epsilon^2)$ and above by a constant times this quantity. The variation of that derivative on the disk is at most $C c(1+|h|a/\epsilon^2)$ plus an $o(1)$ relative term. This follows from (GT2)–(GT3), since all regular factors have bounded derivatives for fixed $a$ and terms without exponential derivatives vary by $o(1)$ or by $O_a(c|h|)$ in their factors. In the latter estimate the coefficient of $h'$ is $D_*+hD_{*,h}=1+O_a(t)$ on the reference path, uniformly for small $h$. We can take $c_1,C$ absolute after reducing $l'$ and increasing $N$ for each $a$. On the same disks the angular change from the reference graph has modulus at most $C(a^2/B)|h|$ on a small fixed strip by the explicit factor in (G5).

Choose $c$ small first, then $a$ small. Rouché on these disks gives the actual inverse $\widehat t$ of $b=f_*(\widehat t,\phi)+i\widehat t$ with
$$
          |\widehat t-t|\le C(a^2/B)d_0 .
$$
The derivative lower bound is retained by Cauchy on smaller disks and the explicit factor. The inverses follow as holomorphic germs on the strip and along the contour, with bounded $d\widehat t/db$, even at self-crossings where we keep the parameterized branch. On the arc use disks of radius $c\epsilon^2/a$ with the flat bound just given, and on the initial real ray use small disks of radius $c t^2/a$. There the actual shift is $O_a(|h|)$ and all derivative perturbations are small. The actual initial graph may be joined to this path in the initial analytic boxes of turn-transfer.md §1. Equivalently, at each fixed real angle use the zero identity on the real graph first and then on the reference $b$ ray by its holomorphic continuation.

Along this common $b$ path the endpoint $m(b,\phi)=b-2i\widehat t$ stays in $D$. On the first ray and arc its leading term is $(-1-i)t$. On (GT4) it equals
$$
              h+\epsilon-i\epsilon+O_a(\epsilon^2|\log\epsilon|+
                                                       \epsilon|h|).
$$
On the ascent and horizontal crossing its real part is at least $\epsilon/2$ with argument between $-\pi/4-o(1)$ and $o(1)$. The subsequent pieces also have argument in the sector, with positive real part of order $\epsilon+|h|$. Size and total variation on the angular strip are $O(l')$ by the derivative bounds. The ordered integral estimates of (T7) therefore apply, retaining the angular derivatives at fixed free coordinates. In particular the paths on the angular strip are for the pressure calculation alone.


## 3. The actual comparison field crosses

For each real angle use $y=b-i\widehat t$ and radial coordinate $\widehat t$. By the proof of (J3) in mirror-turn-union.md it is enough that
$$
 \min_{|s|\le1}\max\{\,\Re(\widehat t+y)+s\Im(\widehat t-y),\
                      \Re(\widehat t-y)-s\Im(\widehat t+y)\,\}
                         > C_a(|y|+|\widehat t|)^2,               \tag{GT5}
$$
for sufficiently large fixed $C_a$. Indeed only quadratic costs were incurred by the actual radial coordinate and curved walls. The inequality puts the entire real disk of possible singularities inside the local physical union. The Green square root avoids the nonpositive real axis. Thus the analytic values are compatible throughout such neighborhoods, including across a switch between the reflected and direct formula. The field on the union is used here at real angles only.

On the ray and arc the second entry suffices since $y+\widehat t=O_a(|t|^2)$ and $\Re t/|t|^2$ becomes arbitrarily large. On the pieces up to $3\epsilon$ set $\rho=\Re t$ and $h=H_0+iJ_0$. We have $y+\widehat t=h+O_a(\epsilon^2)$ by using the **reference** $b$ and the small inverse displacement. Up to errors $O_a(\epsilon^2)$ the entries are
$$
      H_0+(2\epsilon-J_0)s,\qquad 2\rho-H_0-J_0 s.
$$
On the ascent, $H_0=0$ and for $s\le0$ the second entry suffices. For $s>0$ either $\epsilon s\ge\rho$ and the first suffices, or the second is at least $\rho$. On the horizontal crossing $J_0=\epsilon$ and the sum is $2\rho$. On the descent the first is at least $\epsilon$. In all cases $\rho\gg_a\epsilon^2$ with ratio tending to infinity. The logarithmic real clearance in (GT3) pays for the curvature, the exact nonrotational perturbation and the cost of approaching the imaginary ray. From $3\epsilon$ onward the first entry is at least $h-2\epsilon-O_a(\epsilon^2+\epsilon h)$, so it alone suffices on reducing $l'$. This proves (GT5). On returning to a neighborhood of a fixed real $y>0$ the continued solution is the genuine direct field there, since the direct half of the union contains its whole singularity disk.

## 4. First displacement

Put $\eta_*=\epsilon^{3/4}$. Follow (GT4) to $h=\eta_*$, join by a short segment to $b=\eta_*$ and use real $b=v$ up to a fixed small $y>0$. Finally take $b_N=y+i t_N$ at which the actual wall coordinate is $y$ at the specified angle. These changes are allowed since for $h\ge\eta_*$ the inverse in $h$ exists on relative disks of some fixed radius, by (GT2)–(GT3) and the derivative bound near 1 for the reference $db/dh$. The last segment of length $O_a(\epsilon)$ also works for the inversion of the actual $y$ coordinate by the same estimates. Throughout these added paths (GT5) holds by the first entry. Uniformly for $\eta_*\le v\le y$ on the strip and at the final point,
$$
            m(v,\phi)=v-2ic_N+o(\epsilon),\qquad
            t_N=c_N+o(\epsilon),\qquad c_N=i\epsilon .
$$

Let $H^{(N)}$ be the actual (T7) solution along this contour. On the initial path to $\eta_*$ its value at the end, also for fixed free $z$ of order $l'$, is $H_0(z,\eta_*)+O_a(\eta_*^2)$. Indeed one application of the operator to bounded data costs $O_a(\eta_*)$ on a smaller strip, and in the resulting first iterate on $G$ the lower endpoint can be set to zero with total cost $O_a(\eta_*^2)$ since $|m|=O_a(\eta_*)$. The remaining integral is path independent in the $b$ variable. The same estimate on the real segment for $H_0$ gives the claim, and $\eta_*^2=o(\epsilon)$.

On $[\eta_*,y]$ subtraction and inversion in (T7) first give $H^{(N)}-H_0=O_a(\epsilon)$. On the short changed endpoint intervals replace the integrand by $A(v)$ using this estimate and the bounded $\partial_z H_0$, then take the angular derivatives with a fixed strip shrink. The difference equation has the inhomogeneous term
$$
             -\tfrac i2 c_N\int_0^b P((v-z)/(2i)) A(v)\,dv
                                      +o(\epsilon).
$$
Indeed the omitted interval costs $O_a(\epsilon\eta_*)$ and the sign comes from adding the integral from $v$ to $m(v,\phi)$. The action of the limiting integral on $c_N H_1$ on the omitted interval also costs $O_a(\epsilon\eta_*)$. The same bounded inverse gives $H^{(N)}=H_0+c_N H_1+o(\epsilon)$ at $b=y$. At free $z=y-it_N$ the final extension in $b$ costs $O_a(\epsilon^2)$ because its inner interval also has length $O_a(\epsilon)$. The free $z$ shift gives $-ic_N A'(y)$ since $\partial_b H_0(y,y)=0$. These are the pressure terms of (TF1).

The wall determinant in (GT1) was continued from the genuine exposure, using only there the nonzero scalar relating $w_z$ to the actual pressure. Its comparison argument is precisely $Y(y,t_N)$ by §3. This proves (TF1), so turn-first.md proves the theorem. The same real pair is used at both ends. This argument would fail for a field whose real projections include an identically zero one, as in the mixed construction. It does not replace the actual pressure by incoming data near one atom.
