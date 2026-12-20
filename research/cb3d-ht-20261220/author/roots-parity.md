# CB with one prescribed unit plane: the inversion-odd column cannot be finite and zonal at an equatorially asymmetric radial wall

Author-side proof and stress test for the physical entrance in B-paired-parity. No verification submission. The proof uses only the actual total field, its values at opposite points, and the outgoing part specified by its complex FF4. The algebraic step below uses one differentiation. No functional transcendence theorem is needed.

## 1. Statement

Take any $k>0$ and any real unit direction $d$. Let $A$ be an admissible sound-soft obstacle with a smooth positive radial graph $a(u)$ about the chosen origin. In these coordinates the incident wave is exactly $p(x)=e^{ikd\cdot x}$. Suppose for at least one equatorial direction $u_0\cdot d=0$,
\[
                       a(u_0)\ne a(-u_0).
\]
Write $F$ for the full complex far field at this one incidence. Then
\[
                  F_{\rm odd}(\omega)=\frac{F(\omega)-F(-\omega)}2
\]
cannot be a finite sum of spherical harmonics zonal about $d$, including the zero sum. No restriction is placed on the inversion-even part. Equivalently there must be a nonzonal odd-degree coefficient or infinitely many nonzero odd-degree zonal coefficients. Here inversion is $\omega\mapsto-\omega$, distinct from the axial half-turn.

Rotation to $d=e_3$ and dilation of the spatial variable by $k$ preserve the hypotheses. Indeed for an orthogonal rotation $P$ with $Pe_3=d$ the new total $U(k^{-1}PX)$ has incident $e^{iX_3}$, radius $k a(Pu)$, and FF4 $k F(P\omega)$. We work below at unit frequency in these coordinates.

## 2. The actual exterior and the antipodal contacts

Let $U=p+v$ be the true total and set $r=|x|$, $z=x_3$, $t=z/r$. Suppose $F_{\rm odd}$ is a finite zonal sum. On the common region
\[
   E=\{ru:r>\max(a(u),a(-u))\}
\]
the function
\[
   \frac{U(x)-U(-x)}2=i\sin z+\frac{v(x)-v(-x)}2
\]
is defined using only the original solution. The second summand is outgoing with FF4 $F_{\rm odd}$. The set $E$ is connected by radial paths to an enclosing sphere, and it excludes the origin.

For explicit normalization write $F_{\rm odd}(\omega)=\sum_{\ell=0}^N c_\ell L_\ell(\omega_3)$, with $L_\ell$ the Legendre polynomial of degree $\ell$ and coefficients zero in even degrees. Define
\[
   P_\ell(s)=\sum_{j=0}^{\ell}
        \frac{(\ell+j)!}{j!(\ell-j)!}\left(\frac{is}{2}\right)^j,
   \qquad
   K(r,z)=\frac1{4\pi r}\sum_{\ell=0}^N
                          c_\ell P_\ell(1/r)L_\ell(z/r).
\]
The field $e^{ir}K(r,z)$ solves Helmholtz at positive radii. Indeed $e^{ir}P_\ell(1/r)$ solves $w''+(1-\ell(\ell+1)/r^2)w=0$. Substitution gives the coefficient recurrence $b_{j+1}=i(\ell-j)(\ell+j+1)b_j/(2(j+1))$ with $b_0=1$. Separation of variables gives the claimed equation, and $P_\ell(0)=1$ gives precisely the prescribed outgoing FF4. It follows that on all of $E$,
\[
          \frac{U(x)-U(-x)}2=G(r,z):=i\sin z+e^{ir}K(r,z).          \tag{P1}
\]
For this uniqueness step, on each sphere beyond the housing expand the outgoing difference with zero far field into spherical harmonics. Each projection has only the outgoing radial factor by the radiation condition. Its far-field coefficient is zero, so every projected amplitude vanishes. Completeness and analytic continuation in $E$ give (P1). No series continuation of the unknown even part is involved.

For every sufficiently small $t>0$, on the latitude $\{u:u_3=t\}$ the continuous difference $a(u)-a(-u)$ takes opposite signs. Use the two directions $\pm\sqrt{1-t^2}\,u_0+t e_3$, which converge to $u_0,-u_0$. There is therefore a direction $u$ with $a(u)=a(-u)=r$. On approaching $ru$ along its outer ray both actual total-field values tend to zero by the two boundary conditions on $A$ at opposite points. Consequently for every sufficiently small $t>0$ there is a real $r>0$ with
\[
                         G(r,rt)=0.                                  \tag{P2}
\]
The radius lies between the minimum and maximum of $a$. Shrink the latitude interval to ensure $0<rt<\pi$ at every such point. If $K=0$ identically this already contradicts (P2).

## 3. A real analytic arc without a root-selection hypothesis

The following argument also covers multiple or coalescing radial roots. Let $H(r,t)=\Im G(r,rt)$ on the real variables $r>0$, $0<t<1$. This is real analytic. For each fixed positive $t$,
\[
                     H(r,t)=\sin(rt)+O(1/r)\quad (r\to+\infty).
\]
In particular it is not identically zero as a function of $r$. Every zero has a finite positive radial order $m$.

Partition the real common zeros in $0<rt<\pi$ by this order. Each point of the order-$m$ stratum has a neighborhood in which the equation $\partial_r^{m-1}H=0$ defines a real analytic graph $r=\psi(t)$, by the nonzero $\partial_r^m H$ there. Every point of the same stratum in that neighborhood lies on this graph. For each $m$ take a countable subcover of its stratum, possible by the countable base of the real plane. Thus all the common zeros in question are contained in countably many such local graphs. The graphs can be taken over open intervals and inside the strip.

Since (P2) holds for an interval of latitudes, at least one graph contains common zeros for uncountably many values of $t$. These values have an accumulation point interior to the interval of that graph, for instance by exhausting it by compact subintervals. Both parts of the analytic function $G(\psi(t),t\psi(t))$ then vanish identically on a subinterval. We have a real analytic arc $r=r(t)>0$, $z=z(t)=tr(t)\in(0,\pi)$ of common zeros. This argument neither selects a continuous boundary direction at each latitude nor assumes a simple physical zero.

Neither coordinate can be constant on the arc. For fixed $r>0$ the correction is a polynomial in $z$ and cannot equal $-i\sin z$ on any interval. For fixed $z\in(0,\pi)$ the correction tends to zero as $r\to+\infty$, while $-i\sin z\ne0$; analyticity would continue the identity to every positive $r$. In either constant case the other coordinate varies since $t=z/r$ varies.

## 4. One differentiation gives a contradictory rational identity

Regard $r,z$ as two formal variables when writing rational functions. Denote by $K^\sharp$ the polynomial coefficient conjugation of $K$, leaving both variables fixed. On the real arc, $K$ and $K^\sharp$ are nonzero because $\sin z\ne0$. The zero equation and its conjugate give
\[
          y:=-K^\sharp/K=e^{2ir},\qquad
          V:=KK^\sharp=\sin^2 z.                                  \tag{P3}
\]
The expressions $y,V$ on the left are rational functions of $r,z$.

The analytic coordinate functions on this arc are algebraically independent over $\mathbb C$. Indeed if a nonzero polynomial relation held, the nonconstant $r$ would be transcendental over the constants and $z$ would be algebraic over $\mathbb C(r)$ in the field of meromorphic germs on the parameter interval. Then $y$ would also be algebraic over $\mathbb C(r)$, since adjoining one algebraic element gives a finite-dimensional extension in which the powers of $y$ are linearly dependent. This would give an identity
\[
                  \sum_{j=0}^M p_j(r)e^{2ijr}=0
\]
with polynomial coefficients and $p_M\ne0$ over a real interval of $r$ values. The entire identity extends to the complex plane. At $r=-is$, $s\to+\infty$, division by $e^{2Ms}$ makes $p_M(-is)$ tend to zero, impossible. In particular any rational identity on a subarc where its denominators are defined is a rational identity in the two independent variables. The argument uses local analytic germs only to allow quotients. The same reasoning works after restriction to a smaller nonempty subinterval by real analyticity.

Set
\[
    A_1=\frac{\partial_r y}{y}-2i,\qquad B_1=\frac{\partial_z y}{y}.
\]
Differentiating (P3) along the real arc yields
\[
  A_1 r'+B_1 z'=0,\qquad
  V_r r'+V_z z'=\sin(2z)\,z'.
\]
Eliminate $r'$ by multiplying the second equation by $A_1$ and subtracting $V_r$ times the first. Since $z$ is nonconstant we may cancel $z'$ on an open subinterval. Squaring and using $\sin^2(2z)=4V(1-V)$ gives
\[
             (A_1 V_z-B_1 V_r)^2=4 A_1^2 V(1-V).                  \tag{P4}
\]
There is no division by $A_1$ or $B_1$. By algebraic independence this identity must hold as a rational identity, so it can now be evaluated away from the actual arc.

Write $K=\sum_{j=n}^{M'} r^{-j} k_j(z/r)$ with $n\ge1$ and polynomial $k_n\not\equiv0$. Choose any real $\tau\in(-1,1)$ with $k_n(\tau)\ne0$. Evaluate the rational identity on $r=s,\ z=\tau s$ for real $s\to+\infty$. We have
\[
 \begin{split}
   K&=s^{-n}k_n(\tau)+O(s^{-n-1}),\\
   V&=s^{-2n}|k_n(\tau)|^2+O(s^{-2n-1}),\\
   V_r,V_z&=O(s^{-2n-1}),\qquad A_1=-2i+O(s^{-1}),\quad B_1=O(s^{-1}).
 \end{split}
\]
Here the derivatives are **partial derivatives before restriction to the ray**. In fact the $r$ and $z$ partials of each term of $K$ are $s^{-j-1}(-j k_j(\tau)-\tau k_j'(\tau))$ and $s^{-j-1}k_j'(\tau)$ on this ray. The same bounds hold for $K^\sharp$, and both leading coefficients are nonzero. Thus all the denominators used in (P4) are nonzero for large $s$.

The left side of (P4) is $O(s^{-4n-2})$, whereas the right side is
\[
                     -16\,|k_n(\tau)|^2s^{-2n}+O(s^{-2n-1}).
\]
This contradiction proves the statement. The ray estimate tests a rational identity and does not require continuing a real wall or a real root to infinity.

## 5. Consequence and limits for a half-turn construction

For the radial template $a=m-h$ with $m\circ R=m$, $h\circ R=-h$, and the only zero set of $h$ a regular circle, the equatorial asymmetry in §1 holds. Indeed $R$ agrees with inversion on the equator, so equality at every equatorial pair would put the whole equator in that zero circle. This would make the circle equal to the equator, since an embedded circle contained in a connected regular one-dimensional circle is open and closed in it. But the fixed poles of $R$ both belong to the zero set of $h$. Thus (P2) is forced in the template.

If the desired equality of far fields under $R$ also holds, only even azimuthal orders remain. Within the inversion-odd part, i.e. odd spherical degrees, one then needs a nonzero coefficient of **even azimuthal order of absolute value at least two** or an infinite zonal sequence. The argument does not exclude either alternative. The even-degree sector was wholly arbitrary throughout, even with an infinite outgoing tail. This is distinct from assuming a finite total field or restricting every scattered coefficient.

The reduction relies on the prescribed $i\sin z$ from the one unit plane, genuine radial access from the exterior, and a zonal rational outgoing remainder in the odd sector. A mixed incident wave can change the nondecaying term in (P1). Nonzonal terms introduce an extra angular variable in (P3), while infinite zonal tails need not be rational or extend to positive radii outside their region of convergence. No additional illumination or replacement of an approximate zero by an exact one is used.
