# A physical obstruction at a narrow circular opening, independent of all graph heights

HM author proof. The horizontal direction is fixed. Only one real projection of one **derived** field will be used for the sign contradiction, but the exterior operator retains the exact three-dimensional complex radiation law.

## 1. Scope and scale

Write $x$ for the mirror normal and $u=(y,z)$ for horizontal coordinates chosen below. Let $r=|u|$. Consider a smooth inner graph $f$ over $r\le R$, zero at $r=R$, in the sense of [oblique.md](oblique.md). More precisely take
\[
 L_f=\{x<h(u)\},\qquad h=f\quad (r<R),\qquad h=0\quad (r\ge R).
\]
Suppose $L_f$ is in the own exterior, the graph is part of the real Dirichlet boundary smooth through its rim, and the plane $x=0,r>R$ is in the unbounded common fluid. The graph includes **the entire closing wall inside the hidden disk**. The plane outside the disk is required to be a symmetry plane of the actual field only as a consequence of a match.

Assume the inner graph has one horizontal reflection symmetry $z\mapsto-z$ with $d_z\ne0$ for the given unit horizontal direction $d=(0,d_y,d_z)$. This requires a direction nonparallel to the reflecting line, not a lower bound on $|d_z|$. The rest of either wall need not have that symmetry. In particular this is an extra symmetry of the inner graph compared to the $J$ that fixes the incident direction in the prompt. That $J$ alone is insufficient for the following theorem.

**Theorem.** There exists an absolute $c_0>0$ such that a physical mirror match is impossible whenever
\[
                              0<kR<c_0.                              \tag{N1}
\]
The height above the disk, depth of the negative annulus, all slopes and curvatures, sizes of the outer faces, and the rest of the body have no uniform bounds in this statement. Thus (N1) is a condition on the opening only. No spectral condition on either chamber is used.

Scale $R$ to one and let $c=kR$. We take $c$ sufficiently small throughout. Use $t=-x$, $z=r\cos\phi$, $y=r\sin\phi$. At a match the field in $L_f$ has zero $t$ derivative at the plane $r>1$ by the equality with its mirror on the unbounded common fluid. On the graph it vanishes. The full gradient vanishes at the rim, since the $t$ derivative vanishes by continuity while all derivatives along the graph vanish. This uses actual smoothness of the own field, stronger than energy regularity of the mixed problem.


Take the difference of the total field at $(t,y,z)$ and $(t,y,-z)$ in this **same** $L_f$, divided by $2ic d_z$. Denote it by $U$. The new incident part is exactly
\[
               p=e^{icd_y y}\frac{\sin(cd_z z)}{c d_z}.
\]
The operation is legal on the whole graph because of the assumed reflection there. It does not introduce an independent choice of illumination. In $r>1$ reflect $U$ evenly in $t$ across zero. Its scattered part there is outgoing at the three-dimensional end. Indeed the original evenness on the unbounded common fluid gives the same evenness outside a sufficiently large ball, also after taking the difference. Denote the trace and radial derivative on the side $r=1$, evenly reflected, by $a(t,\phi)$ and $b(t,\phi)$. They satisfy
\[
                       a(0,\phi)=b(0,\phi)=0.                         \tag{N2}
\]
Both are continuous, odd under $z\mapsto-z$. The trace $a$ is locally $C^{1,1}$ at $t=0$, since the one-sided trace is smooth and its $t$ derivative is zero there. On the half-circle $z>0$ use $e(\phi)=\cos\phi$. Extend it oddly, and for such odd functions put
\[
                  \|a\|_*=\sup_{t\in\mathbb R,\ z>0}|a(t,\phi)|/e(\phi).
\]
This norm is finite for each true trace by smoothness and regularity at infinity. In particular the scattered part and its fixed angular derivatives at $r=1$ are $O(1/|t|)$ as $|t|\to\infty$, by differentiating the outgoing potential from a large sphere. They have the corresponding local derivative regularity on the compact central part of the side.

## 2. The two side maps

For modes odd in $z$ use $\sin(m(\phi+\pi/2))$, $m\ge1$. At $m=1$ this is $e$. Fourier transform in $t$ with phase $e^{-i\xi t}$. Let $N_+$ be the exterior side operator giving **minus** the $r$ derivative at $r=1$ of an outgoing field in $r>1$, and $N_-$ its counterpart for the decaying modified equation $\Delta-c^2=0$. The multipliers on each angular order are
\[
       M_m(\xi^2-c^2-i0),\qquad M_m(\xi^2+c^2),\qquad
       M_m(s)=-\sqrt{s}\,K_m'(\sqrt{s})/K_m(\sqrt{s}).             \tag{N3}
\]
Here $K_m$ is the decaying modified Bessel function and the branch has positive real part off the negative axis. The first multiplier therefore uses the **outgoing** cylindrical solution on the propagating interval. On $t$-independent terms use $\xi=0$.


To justify (N3) for the true scattered end, first work at radius $1+\epsilon$. Cut off the smooth scattered field to zero in the inside region, preserving it in $r\ge1+\epsilon$ and outside a large ball. This is possible since it is specified in $r>1$ and at the full end. The resulting global source is smooth compactly supported strictly inside that cylinder, and the cut field is its outgoing potential by uniqueness. Keep this source and use $c+i\delta$, $\delta>0$, in the kernel. Fourier transformation in $t$ gives the decaying radial ordinary differential equation outside the cylinder, hence (N3) there with multiplier $(1+\epsilon)^{-1}M_m((1+\epsilon)^2(\xi^2-(c+i\delta)^2))$. The fields and radial derivatives converge on the side in $L^2$ as $\delta\downarrow0$, by the compact support and a uniform $O(1/|t|)$ bound at infinity. Thus the multiplier identity passes to the limit on compact frequency intervals avoiding $\pm c$. The same argument with $\epsilon\downarrow0$ uses the actual smooth one-sided traces at the rim and the actual outgoing estimates. This proves the identity almost everywhere, which suffices for the $L^2$ parts. In particular no axial plane or guided mode supported at $\xi=\pm c$ has been silently added.

For $N_-$ solve with the given trace $a$ in the exterior cylinder, and call the solution $W$. Use a $t$-independent decaying transverse solution for the constant part $p|_{r=1}$, and the unique finite-energy solution for the remainder. These exist by coercivity and lifting the boundary values, respectively in the exterior of a disk and in the exterior of a cylinder. Here $a-p|_{r=1}$ is in $H^1$ on the side. The formula follows by Fourier transformation in the energy problem. The modified field is even in $t$, odd in $z$, and $C^1$ up to the side locally by the $C^{1,1}$ boundary values and local elliptic boundary regularity. In particular $\partial_r W(1,0,\phi)$ exists.

With $D=N_- - N_+$ we now have
\[
       j:= b-\partial_r W|_{r=1}
          = g+D a,\qquad
       g=\partial_r p|_{r=1}+N_+(p|_{r=1}).                       \tag{N4}
\]
Here $j$ is the jump when the genuine **interior cylinder field** $U$ is glued continuously to $W$. The following bound, proved in §§4–6, is the role of the nonzero angular orders:
\[
       \|D a\|_*\le C c^2(1+|\log c|)\|a\|_*,
                 \qquad \|g-2e\|_*\le C c.                        \tag{N5}
\]
It includes the whole continuous spectrum in $t$, uniformly over arbitrarily long graph regions.


## 3. The sign contradiction

Assume (N5) for now. Work on $z>0$. Use the comparison function
\[
      P=
       \begin{cases}
        J_1(cr)e(\phi)/J_1(c), &r\le1,\\
        K_1(cr)e(\phi)/K_1(c), &r\ge1 ,
       \end{cases}
\]
which is positive on this half-domain for small $c$. The derivative jump in the convention of (N4) is $L e$ with
\[
           L=cJ_1'(c)/J_1(c)+M_1(c^2)=2+O(c^2(1+|\log c|)).
\]
Use the glued field $U,W$ on $t>-h(u), z>0$. Inside the cylinder the equation is $(-\Delta-c^2)U=0$, outside it is $(-\Delta+c^2)W=0$. At the top of the outside this function has zero $t$ derivative. On the graph it is zero. The interface in this domain is $r=1,t>0$, and the sum of the two outward normal derivatives is $j$.

Use the following elementary comparison. For a real piecewise solution $w$ with continuous traces across the side, nonnegative graph values, zero values on $z=0$, zero exterior Neumann data and nonnegative side jump, one has $w\ge0$, provided its squared $L^2$ norm in $|t|\le T$ is $O(1+T)$. Indeed test by the negative part with a squared cut-off supported in $|t|<2T$, equal to one in $|t|\le T$, derivative bounded by $C/T$. For the interior-cylinder portion of the cut negative part, extend by zero through the graph and use the angular inequality
\[
      \int_{r<1,\ z>0} |v|^2\le
          \int_{r<1,\ z>0} |\nabla v|^2
\]
on each $t$ slice. This follows from the Dirichlet interval of length $\pi$ and $r^{-2}\ge1$. It applies without any geometric bound on the graph. Thus the form with negative mass $-c^2$ there and positive mass $c^2$ outside is positive and controls the $L^2$ norm for fixed $0<c<1$. More explicitly the form on the cut negative part is at most the integral of the squared cut-off derivative times the squared negative part, which is $O(1/T)$. The sign of the jump gives the stated inequality. Standard approximation makes these tests valid, or one may first truncate at large $r$ and pass to the limit by the exterior energy bounds.


Apply this to $\|j\|_*P/L$ minus any real projection of the glued complex field. The growth assumption holds for $U$ by smoothness and the incident plus radiating end, and for $W$ and $P$ by their definitions. Taking all projections gives
\[
              \|a\|_*\le\|j\|_*/L
           \le (2+Cc+C c^2(1+|\log c|)\|a\|_*)/L .
\]
For sufficiently small absolute $c$ the bound on $\|a\|_*$ is absolute. Inserting it in (N4)–(N5) gives $\Re j\ge e$ on $z>0$, including $t=0$ by continuity. Apply the comparison again to the real part of the glued field itself. It follows that $\Re W\ge0$ in $r>1,t>0,z>0$, hence also on $t=0$ by continuity. At $t=0,r=1$ its value is zero by (N2). Consequently $\partial_r\Re W\ge0$ there. But $b(0,\phi)=0$, so $\Re j(0,\phi)\le0$, a contradiction. Notice that this last step uses the genuine smooth wall. A formal mixed solution with corner singularity cannot be substituted.

## 4. A radial integral representation and integer-order estimates

We give details to specify both the branch and the uniformity in the mode. For $m\ge1$ one has
\[
        M_m(s)=m+\int_0^\infty \frac{s\,w_m(q)}{q(q+s)}\,dq,\qquad
        w_m(q)=-\frac1\pi\Im M_m(-q-i0)>0.                       \tag{N6}
\]
Here $q$ is a squared radial frequency. To verify this, solve
$(r v')'=(m^2/r+s r)v$, $v(1)=1$ with decay at infinity for $s$ off the negative real axis. The decaying solution has no zero at $r=1$ by the energy identity. Moreover $\Im M_m(s)=(\Im s)\int_1^\infty r|v|^2\,dr$ in the upper half-plane. Its lower boundary value at $s=-q-i0$ uses the outgoing Hankel solution, and the upper one its complex conjugate. The Wronskian gives nonvanishing for every $q>0$ and the strict stated sign. These facts also follow by solving for the radial wave multiplied by $\sqrt r$, with integrable potential $(m^2-1/4)/r^2$ at infinity. For example the integral equation from infinity after extracting the outgoing exponential has kernel bounded by $C r^{-2}$ in the integration variable locally uniformly for frequencies away from zero in the closed upper half-plane. Successive iteration gives the continuous limiting solutions and derivatives on each such frequency interval.


For clarity, the representation of a holomorphic function $M$ with nonnegative imaginary part on the upper half-plane used here is
\[
        M(s)=a+bs+\int_{\mathbb R}
          \left(\frac{1}{v-s}-\frac{v}{1+v^2}\right)d\mu(v),
           \qquad a\in\mathbb R,\quad b\ge0,\quad
                          \int (1+v^2)^{-1}d\mu<\infty.
\]
Indeed under $z=(s-i)/(s+i)$ use the disk Poisson formula for the imaginary part on circles of radius tending to one. Their positive angular measures have fixed total mass by the mean value formula. A weak limit represents the imaginary part by the disk Poisson kernel. Its mass at the image of infinity gives $b\,\Im s$, and the remaining kernel is $(1+v^2)\Im s/|v-s|^2$ in real coordinates. Absorb $1+v^2$ into the measure and take the harmonic conjugate to obtain the displayed formula. On real intervals with continuous boundary values the measure has density $\Im M(v+i0)/\pi$ by the same Poisson formula or approximate identities.

Apply this to $M_m$. The measure away from zero is supported on the negative ray with the density in (N6). At positive $s$, $M_m$ is the minimum radial energy with boundary value one. Testing by $v=e^{-\sqrt s(r-1)}$ for $s\ge1$ gives $M_m(s)=O_m(1+\sqrt s)$. At $s\downarrow0$ the limit is $m$ by the zero-mass energy minimizer $r^{-m}$ and its compactly supported cut-offs. The lower bound follows also by completing the square in $v'+mv/r$. In the difference $M_m(s)-M_m(s_0)$ with $s>s_0>0$ all integral contributions and the linear term are nonnegative. Thus $b=0$ by the large-$s$ bound and there is no atom at zero by the finite limit. Letting $s_0\downarrow0$ proves (N6), first for $s>0$, then by analytic continuation.


We use two consequences. First, for $m\ge2$ and $m\ge3$ respectively,
\[
 \int_0^\infty \frac{w_m(q)}{q^2}\,dq=\frac1{2(m-1)},\qquad
 \int_0^\infty \frac{w_m(q)}{q^3}\,dq=\frac1{8(m-1)^2(m-2)}.       \tag{N7}
\]
The radial recurrence is
\[
             M_{m+1}(s)=m+1+\frac{s}{M_m(s)+m}.
\]
Indeed $m v/r-v'$ raises the order by one, as substitution in the radial equation verifies, and its value at one is $m+M_m$. The first moment follows by taking the difference quotient at zero in (N6) and using the recurrence. For the second subtract that quotient from its limiting value, divide by $s$ and let $s\downarrow0$ again. Both integral limits are monotone. In particular for every fixed $m\ge1$ the integral of $w_m(q)/q^2$ away from zero is finite by (N6).

Second, there exist absolute $q_0,C>0$ such that for $0<q<q_0$,
\[
\begin{split}
  |1-M_1(-q-i0)|+|1-M_1(q)|&\le C q(1+|\log q|),\\
  |m-M_m(-q-i0)|&\le Cq/(m-1)\qquad (m\ge2),\\
  0<w_m(q)&\le C q^m,\qquad |q w'_m(q)|\le C m w_m(q),\\
          |q^2w_m''(q)|&\le C m^2 w_m(q),\qquad
              |w_1''(q)|\le C(1+|\log q|).                        \tag{N8}
\end{split}
\]
For the positive and outgoing order-one bounds start from order zero. The radial solution at argument $\rho\downarrow0$ has the form $A\log\rho+B+O(\rho^2(1+|\log\rho|))$ with $A\ne0$, also with the differentiated error $O(\rho(1+|\log\rho|))$. This follows from the power series solution regular at zero, $1+O(\rho^2)$, and reduction of order with integrand $1/(\rho v_{\rm reg}^2)$. The regular solution alone cannot be the decaying or outgoing one by energy or flux. Thus $1/M_0$ at $\rho=\sqrt q$ is $-\log\rho-B/A+O(\rho^2(1+|\log\rho|)^2)$, with bounded imaginary part on the outgoing side. The recurrence gives both estimates for $M_1$ and $w_1\le Cq$.


Put $T_m=m-M_m(-q-i0)$. Then
\[
      T_{m+1}=\frac{q}{2m-T_m},\qquad
      w_{m+1}=\frac{q w_m}{|2m-T_m|^2}.
\]
Choosing $q_0$ small proves the nondifferentiated bounds by induction. The radial equation gives
\[
       2q T_m'=2m T_m-T_m^2-q,\qquad
                    q w_m'=(m-\Re T_m)w_m.
\]
Differentiating the latter once proves the remaining bounds, retaining the factor $1-\Re T_1-1=-\Re T_1$ in
$q^2 w_1''=((1-\Re T_1)(-\Re T_1)-q\Re T'_1)w_1$.

These estimates already prove the assertion about $g$ in (N5). Indeed $p=z+O(c)$ on the unit disk with the error in every fixed $C^l$ norm uniformly for $0<|d_z|\le1$, by its convergent series. The trace of the error has sine coefficients bounded by $C c m^{-4}$ by integration by parts on the full circle. The radial derivative error has the same estimate. Since $|\sin(m(\phi+\pi/2))|\le m e$ on the half-circle and $|M_m(-c^2-i0)|\le C m$, the errors sum to $O(c)e$ and the first mode gives $(1+M_1(-c^2-i0))e$.

## 5. A positive derivative term on all angles together

Subtract the first mass derivative from $D$. In each multiplier put $s=\xi^2+c^2$, so
\[
                  D_m=2c^2 M_m'(s)+\mathcal R_m .                 \tag{N9}
\]
For the full angular operator $B$ with multiplier $M_m'(s)$ there is the physical estimate
\[
             \|B a\|_*\le M_1'(c^2)\|a\|_*
                              \le C(1+|\log c|)\|a\|_* .          \tag{N10}
\]
To see it solve $(-\Delta+c^2)V=W$ in the exterior cylinder with zero side trace, with the same decomposition into transverse and finite-energy solutions. Then $B a=\partial_r V|_{r=1}$. Indeed $V$ is minus the derivative in the squared mass of the Dirichlet solution with side values held fixed. Differentiation is valid by coercivity and the resolvent identity in both energy problems. The Fourier formula follows either by differentiating the radial solution or applying the same resolvent identity mode by mode.


On $z>0$ compare each real projection of $W$ with $\|a\|_* K_1(cr)e/K_1(c)$, then each corresponding projection of $V$ with the solution driven by that upper bound and having zero side values. The modified maximum principle follows from the same cut-off test as in §3 with positive mass everywhere. The comparison functions are transverse finite-energy functions, with squared integral $O(T)$ in $|t|\le T$. The zero side values in the second comparison imply the derivative bound by taking the right radial derivative, giving the first inequality of (N10). The second follows by integrating $w_1(q)/(q+c^2)^2$ with (N8) and (N6). Treating this term by a separate crude absolute sum in $m$ would lose angular summability.

## 6. The exact outgoing remainder

We prove
\[
        \sum_{m\ge1} m\,
            \|\mathcal F^{-1}_\xi\mathcal R_m\|_{L^1(\mathbb R)}
                                 \le C c^2 .                       \tag{N11}
\]
The inverse convention includes $1/(2\pi)$. By (N6) the remainder is the integral against $w_m(q)dq$ of
\[
       \frac{1}{q+\xi^2-c^2-i0}
          -\frac{1}{q+\xi^2+c^2}
          -\frac{2c^2}{(q+\xi^2+c^2)^2}.                          \tag{N12}
\]
For $q\ge2c^2$ the expression is
$4c^4/((q+\xi^2-c^2)(q+\xi^2+c^2)^2)$.
Its inverse is a nonnegative multiple of a convolution of three kernels $G_\alpha(t)=e^{-\alpha|t|}/(2\alpha)$, $\alpha>0$. The $L^1$ norm is thus at most $8c^4/q^3$. For $m\ge3$ summability with the factor $m$ follows from (N7). For $m=2$ the contribution is $O(c^4(1+|\log c|))$ and for $m=1$ it is $O(c^2)$ by (N8) near zero and (N6) away from zero.


For $0\le q\le 2c^2$ set $B_m(s)=w_m(c^2 s)$ on $[0,2]$. The bounds (N8) give
\[
 B_m(0)=0,\qquad
   \|B_m\|_\infty+\|B'_m\|_\infty+\|B_m''\|_{L^1}
                            \le C m^2 (2c^2)^m .                  \tag{N13}
\]
For $m=1$ use the improved last bound of (N8), in particular integrability of the second derivative at zero. The last two terms of (N12) give inverse $L^1$ norm at most $C\|B_m\|_\infty$ on integration, by the kernels $G_{\sqrt{q+c^2}}$ and their squares under convolution.

For the first term the inverse after integration is exactly
\[
        c\int_0^1 B_m(1+v^2)e^{-c|t|v}\,dv
       +ic\int_0^1 B_m(1-v^2)e^{ic|t|v}\,dv .                     \tag{N14}
\]
Indeed take the limit from $\sqrt{q-c^2-i\epsilon}$ with positive real part in the inverse kernel and change variables $q=c^2(1\pm v^2)$. Distributional convergence in $t$ is justified by domination by $C|q-c^2|^{-1/2}$ against integrable tests. In frequency this gives (N12) away from $\pm c$ by the continuous Bessel boundary values and the other regular terms. This is all that is needed for the $L^2$ parts and for the constant input at zero.

The combination in (N14) is important. Put $l=c|t|$. For $l\le1$ bound directly. For $l\ge1$ integrate by parts in $v$. The terms at $v=0$ are $c B_m(1)/l$ and $-c B_m(1)/l$ and cancel exactly. The oscillatory endpoint at $v=1$ is zero because $B_m(0)=0$. The exponentially damped endpoint is $O(c\|B_m\|_\infty e^{-l}/l)$. A second integration by parts bounds the other terms by $C c l^{-2}$ times the norm sum in (N13), since the first derivatives and the integrals of absolute second derivatives of $B_m(1\pm v^2)$ obey the same bound. This proves an $L^1(dt)$ bound $C m^2(2c^2)^m$. Summing proves (N11).


Each sine coefficient of $a$ is bounded uniformly by $C\|a\|_*$. Returning to the actual half-circle costs at most $m e$ per coefficient. Thus convolution with the remainder has weighted norm at most $C c^2\|a\|_*$. The resulting operator agrees with the multiplier on both the $L^2$ and constant parts by the preceding derivation. With (N9)–(N10) this proves (N5) and completes the theorem.

## 7. Application and limitations

Here is an example with the original $d=e_z$ and $J$ symmetry of the body, with no continuous rotational symmetry of the inner graph. In original lengths choose $R$ as in (N1) and take on $r<R$
\[
    f=a_0(r)+P(r)z^2,\qquad
    P(r)=\frac{\epsilon}{R^2} a_0(r)
                      \exp[-R^4/(R^2-r^2)^2],
\]
with $a_0$ smooth radial, positive on $r<R/2$, zero simply at $R/2$, negative on $R/2<r<R$, and $(r^2-R^2)/(2R)$ near $R$. Choose $\epsilon>0$. The perturbation is flat at the rim. One can choose $a_0$ as $(r^2-R^2/4)(r^2-R^2)$ times a positive smooth radial factor, constant through most of the disk and equal to $1/(2R(r^2-R^2/4))$ near the rim, gluing on an intermediate annulus by a smooth cut-off analytic on the open transition and flat at its ends. The constant can be arbitrarily large. Choose the ends to avoid zeros of $P'$ for the corresponding endpoint formulas. Then $P P'$ is nonzero on a dense open set by analyticity on the separate pieces.

There is no infinitesimal rotation tangent on an open patch of this graph. In the tangency equation for $l+\Omega\times(x,y,z)$ at fixed radius the fifth angular harmonic of $P P' z^4(\Omega_y z-\Omega_z y)/r$ first forces $\Omega_y=\Omega_z=0$. The third harmonic of $P' z^2(l_y y+l_z z)/r$ then forces $l_y=l_z=0$. The term from rotation in the horizontal plane is proportional to $2\Omega_x P y z$, forcing $\Omega_x=0$ and then $l_x=0$. A trigonometric polynomial identity on an arc suffices for the calculation.


For one family of legal completions choose $b_*>3R$ as large as desired. Continue the parabolic formula and its flat perturbation to $R<r\le2R$, and use the upper graph $H_*+(y^2+2z^2)/b_*$ there and on the inner disk. Interpolate the pair on $3R/2<r<2R$ to
\[
              H_*+\delta z\ \pm\sqrt{b_*^2-r^2}
\]
by a common convex cut-off, with these latter formulas near the fold and $0<\delta<1/4$. Choose $H_*$ larger than $3b_*$ plus the supremum of the absolute values of the continued lower graph up to $2R$. Both pairs are strictly ordered with positive upper graph, positive sum and positive lower graph outside $R$. The fold is a smooth sheared sphere. Taking the material between the graphs gives a compact connected smooth embedded boundary, one-sided open material connected via the midpoint graph, and an exterior connected over the edges of the projection at large $|x|$. There is a central hidden common component $|x|<f$ over $r<R/2$, separated by the annular overlap, and the outer plane $r>R$ is visible. The inner disk of positive graph gives $|A\triangle MA|>0$. The reflection $y\mapsto-y$ is preserved. The theorem applies also if these outer choices are replaced in full while preserving the geometric assumptions of §1.

No smallness of the whole difference chamber follows from (N1). For example it may contain arbitrarily large balls in the region below $x=0$ covered by $MA$ and disjoint from $A$ far beyond the fixed disk, by increasing $b_*$ and $H_*$. This proof uses neither an absence of chamber eigenvalues nor a prescribed high-frequency pressure model. Its unproved extension is removal of the extra inner reflection. The zeroth angular order is absent in (N5), and its threshold has a different behavior. The argument also leaves general finite apertures open.

