# NFL34-4. A positive exchange form must retain the remote end of **both** parabolic variables

This strengthens NFL34-3 in the zero-negative-index case. It rules out positive localization even with bulk terms supported throughout the actual bodies and shell. The sign is required before specializing to a particular solution, as in the universal positive combinations of the imaginary separation factors. No global regularity of a wall continuation is assumed.

Use the whole closed quadrant with
\[
       L=\partial_x x\partial_x+\partial_v v\partial_v
                                           +k^2(x+v)/4.
\]
Let $\mathscr D$ be smooth compactly supported functions up through the axes, with the ordinary regular radial interpretation in both variables. In particular no logarithmic singularity at either endpoint is allowed. Use conjugate-linear first slot and
\[
                   D_B(f,g)=\frac{B(f,Lg)-B(Lf,g)}{ik}.
\]
Suppose $B$ is Hermitian and $D_B$ is nonnegative on $L^m\mathscr D$ for any fixed integer $m\ge0$. Thus one can omit arbitrary free corrections killed by a fixed power of $L$, as in NFL34-3. The following two conclusions hold.

* If $B$ has distribution kernel of compact support in the closed quadrant squared, then $B=0$. This includes arbitrary distributional terms supported on the two real walls, axes and bulk of the comparison shell.
* If $B$ is a bounded operator form on $L^2(dx\,dv)$, let $Q_R$ multiply by the indicator of $\{x>R,\ v>R\}$. Then for every finite $R$,
\[
                        \|Q_R B Q_R\|=\|B\|.                     \tag{1}
\]
In particular none of the operator norm can be removed by cutting off just to the end where **both** coordinates are arbitrarily large. A bounded form with zero exterior-exterior block there, or a compact operator, is zero.

Neither conclusion involves a comparison eigenvalue, a channel count, an axis topology, or a change of the physical incidence.

## The actual free propagation

On $\mathbb R^4$ with $X=(a,b)$, $a,b\in\mathbb R^2$, put $x=|a|^2,\ v=|b|^2$. The regular radial lifting identifies $L$ with $(\Delta_4+k^2|X|^2)/4$ and $dX$ with $\pi^2 dx\,dv$ on the invariant subspace. The unitary evolution $U_t$ with derivative $iL U_t$ has for $t\ne0$ the kernel
\[
 \left(\frac{k}{2\pi i\sinh(kt/2)}\right)^2
 \exp\left\{\frac{ik}2\coth(kt/2)(|X|^2+|Y|^2)
                          -\frac{ik X\cdot Y}{\sinh(kt/2)}\right\}. \tag{2}
\]
For clarity, write $s=2\sinh(kt/2)/k$ and $b_t=k(\cosh(kt/2)-1)/(2\sinh(kt/2))$. Then (2) is multiplication by $e^{ib_t|X|^2}$, free propagation $e^{is\Delta_4/4}$, and the same multiplication. This proves unitarity, Schwartz continuity and the identity limit at zero by the Fourier transform. Direct differentiation of (2) gives $\partial_t U_t=i L U_t$ and by symmetry $U_t L=L U_t$ on Schwartz tests. The derivative extends through zero by these identities. Equivalently the group law follows by uniqueness on Schwartz trajectories, since the real symmetric generator preserves the squared norm of their difference. The factorization respects both rotations separately.

For each lifted compact smooth $f$,
\[
                    U_t f\longrightarrow 0
              \quad\text{in }C^\infty_{\rm loc}
                          \quad(t\to\pm\infty).                   \tag{3}
\]
In the Cartesian lift this follows immediately from (2): its prefactor decays exponentially and finite derivatives on fixed compact $X,Y$ do not undo that decay. It holds also in closed quadrant derivatives. A smooth even radial function of the first radial coordinate $r$ satisfies $r^{-1} \partial_r f(r)=\int_0^1 f''(sr)\,ds$. Iterating this formula on each even differentiated function, with the corresponding factors of $s$, controls all derivatives in $x=r^2$ by finitely many Cartesian derivatives on the compact set. The second variable is identical. In particular $U_t f\rightharpoonup0$ in $L^2$ by (3) and unitarity, first on dense tests then on the whole Hilbert space.

A separate consequence of the tensor product in (2) is
\[
                 \|(1-Q_R) U_t f\|_2\longrightarrow0
                      \quad(t\to\pm\infty)                       \tag{4}
\]
for each fixed $R$ and every $L^2$ input. Indeed the two-dimensional kernel in $a$ has the same local decay with first power of the prefactor. For a product of compact smooth radial tests the norm on $x\le R$ tends to zero by that estimate in $a$ and unitarity in $b$. Do the same on $v\le R$ and use density and unitarity.

## Exchange and escape

For either class of forms in the statement the sign on $L^m\mathscr D$ extends to $L^m$ of radial Schwartz tests, by smooth radial cutoffs. For a compactly supported distributional kernel convergence on its support suffices. For bounded operators the cutoffs converge in every required graph norm. If $f\in L^m\mathscr D$, then
\[
              \frac{d}{dt}B(U_t f,U_t f)
                     =-kD_B(U_t f,U_t f)\le0.                    \tag{5}
\]
The factor $-k$ follows from the specified first-slot convention. Here $U_t f=L^m U_t g$ with $g\in\mathscr D$, so no sign outside the permitted space has been used.

For a compactly supported distributional kernel, (3) shows that the diagonal in (5) tends to zero in both time directions. Thus $B=0$ on $L^m\mathscr D$ by monotonicity and polarization. To remove the power restriction fix $h\in L^m\mathscr D$ and put $\ell(f)=B(f,h)$. This compactly supported functional annihilates $L^m\mathscr D$, hence also $L^m$ of the radial Schwartz class. For $g\in\mathscr D$ the function $t\mapsto\ell(U_t g)$ has zero derivative of order $m$ and tends to zero at both ends by (3). It is identically zero, also trivially for $m=0$. Thus $B(\mathscr D,L^m\mathscr D)=0$. Apply the same argument in the second slot to get $B=0$ on all compact tests.

For a bounded operator, $L^m\mathscr D$ is dense in the Hilbert space. Indeed a continuous linear functional annihilating it gives the same polynomial in $t$, now tending to zero by weak convergence. Thus by continuity monotonicity in (5) holds on all inputs. For each unit vector $f$, (4) yields
\[
           |B(U_t f,U_t f)|\le \|Q_R B Q_R\|+o(1)
                         \quad(t\to\pm\infty).
\]
Both limits bracket $B(f,f)$ by (5). The supremum over $f$ proves (1). If $B$ is compact, strong convergence $Q_R\to0$ as $R\to\infty$ gives $\|Q_R B Q_R\|\to0$, so $B=0$.

## Application to limiting kernels

If positive exchange combinations converge on every pair of compact regular tests to a form of either class, the limiting sign follows by convergence on $f,Lf$, so the conclusions apply even without convergence in any operator norm. In particular adding an arbitrary **compactly supported** bulk correction to a wall form cannot restore the sign in NFL34-3. For bounded forms even allowing coupling of a wall neighborhood to the remote end while dropping the remote-remote block cannot suffice. A form depending on the actual solution alone, an unbounded remote form or a sign obtained only after solution-dependent cancellation is not excluded. One cannot discard the free incoming field by regarding it as an $L^2$ test in (5). The argument expressly concerns attempts at a sign on compact test probes before insertion of the physical solution.
