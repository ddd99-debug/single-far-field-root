# The remaining ground-state regime of the two-sign test

HM author continuation and cross-check of throat-sign.md. Use its
notation and geometry at unit frequency throughout. In particular
$C$ is the true positive chamber, the scaled window is inside the
unit ball, and **$M C$ is contained in the bounded joint fluid**,
where $M$ in this phrase is reflection. Below write $M_*$ for the
macroscopic amplitude called $M$ in throat-sign.md.

**Theorem.** Along any matching sequence in this geometry with
$\epsilon\to0$,
$$
                  \lambda_1(C)\le1+o(\epsilon^3).
$$
If $\lambda_2(C)\ge1+c\epsilon^3$ for a fixed $c>0$ on a
subsequence, then necessarily
$$
                  \lambda_1(C)=1+o(\epsilon^3).
$$
Thus the upper bound for $\lambda_2$ improves to $1+o(\epsilon^3)$
if $1-\lambda_1(C)\gtrsim\epsilon^3$. In the remaining regime
one sign of the real component chosen in throat-sign.md §3 must
dominate the other in chamber norm by a factor tending to infinity.
It has negligible local amplitude on the scale $\epsilon$ times
its own chamber norm. Its normalized chamber cutoff approaches
the ground state in $H^1$. The other sign has the opposite
local behavior. These conclusions apply to the even space
under $J$ symmetry. We do not assume any convergence of the
domains or any lower bound on contact areas.

In particular a local blind pocket in the negative half cannot
support the order-three cost with comparable sign amplitudes.
The real positive chamber reflected into the negative fluid
provides a second test in this assertion. Spectral projection
of the signed field, not a sign truncation, is used to constrain
unequal amplitudes.

## 1. One of the signs is small on the local scale

Use the real component $w$ there and write $w_\pm$ for its two
nonnegative parts, $N_\pm=\|w_\pm\|_{L^2(C)}$. Both $N_\pm$
dominate $M_*$ by more than every inverse power of $\epsilon$
by (N2)–(N3) of throat-sign.md.
For each sign set
$$
 V_\pm(X)=\frac{w_\pm(\epsilon X)}{\epsilon N_\pm}
$$
on the scaled domain, extending by zero separately across
the missing parts of the two open half-spaces.
Write $B_R$ for scaled balls in the remainder of §§1–2.
For each fixed $R$ these functions are bounded on $B_R$
by constants depending on $R$ only. For $2<r<R$ they satisfy
$$
 V_\pm\le
 \begin{cases}
 C/r+o(1)&x<0,\\
 C x+C/r&x>0 ,
 \end{cases}                                                   \tag{T1}
$$
with absolute $C$, by the two comparison functions preceding
(N3). Their separate half-ball energies are locally bounded,
by the sign Caccioppoli identity with a radial cutoff $\eta$:
$$
 \int |\nabla(\eta V_\pm)|^2
   =\int(\epsilon^2\eta^2+|\nabla\eta|^2)V_\pm^2 .
$$
Here the integrals use the true mixed domain; zero extension
on the open halves gives the same separate integrals. This
follows by testing the signed equation on the corresponding
sign with $\eta^2 V_\pm$. Take a subsequence of strong local
$L^2$ and weak $H^1$ convergence on both closed half-balls.
On the positive half away from the unit ball their limits
$v_\pm$ are subharmonic, have zero boundary values on the
plane, obey (T1), and have disjoint nonzero sets a.e. This
uses the subsolution property with zero extension across real
walls in throat-sign.md and the fact that the positive part
of the mixed domain meets the plane only within the window
or at genuine Dirichlet contacts. Outside the unit ball these
positive-side zero extensions through the plane are subharmonic
as well.

We claim that both signs cannot have a nonvanishing local
scaled supremum. Suppose otherwise. After restriction each
has supremum at least $\eta_0>0$ in some common fixed $B_{R_0}$.
For every sufficiently large fixed $L>R_0$ the maximum comparison
by a multiple of $j_0(\epsilon r)$ on the whole domain in
$B_L$ forces a value $\ge\eta_0/2$ on its outer sphere for
small $\epsilon$.
By (T1) this value must be on the positive side. Applying the
mean-value inequality to the subharmonic lift with factor
$e^{\epsilon t}$ on a ball of radius $L/4$ there, using the
zero extension near the plane, and passing to the strong
$L^2$ limit gives
$$
 \int_{\{L/2<r<2L,\ x>0\}}v_\pm \ge c(\eta_0)L^3.
                                                               \tag{T2}
$$
It suffices to use integer $L$. The constant is uniform for
large fixed $L$ since the limit is taken first in $\epsilon$.

For either limiting nonnegative function $v$, put
$$
 f(r)=\int_{\omega_x>0}\omega_x v(r\omega)\,d\omega.
$$
Then $f''+2f'/r-2f/r^2\ge0$ distributionally for $r>2$.
This follows by testing with a nonnegative radial function
times the first Dirichlet spherical harmonic $\omega_x$
on the hemisphere. It may be approximated with compactly
supported nonnegative tests by a thin cutoff at the equator
in the energy norm. The zero trace on the equator permits
the angular integration by parts. Hence $f(r)/r$ is a convex
function of $r^{-3}$. Indeed writing $f=r g(r^{-3})$ gives
the left hand side $9r^{-7}g''(r^{-3})$, also by change of
variables in distributions. It is bounded and nonnegative
by (T1), so has a finite limit at infinity in $r$.
If this limit were zero, convexity would give $f(r)=O(r^{-2})$.
But (T1) bounds $v$ by $C x+C/r$. On the portion $x\le c_0$
of the annulus in (T2) this is arbitrarily small for small
fixed $c_0$ and large $L$, so a fixed fraction of the mass
lies at $x\ge c_0$. Integrating $f$ against $r^2 dr$ over
the annulus now gives a lower bound $c L^2$, contradicting
$f(r)=O(r^{-2})$. Thus each limit is positive.

Rescale $v_\pm(LX)/L$ along $L\to\infty$ and use local
compactness on positive half-annuli again. The uniform bound
(T1) and the subsolution energy estimate give the required
compactness, including near the plane by zero extension.
The limits have disjoint nonzero sets a.e. and each has
hemispherical first moment equal to a strictly positive
multiple of $r$. The distributional angular test just used
therefore gives equality. A nonnegative distributional
Laplacian with zero pairing against all these positive
angular tests vanishes inside the open half-space. Equivalently
apply the preceding nonnegative cutoffs, use the zero limit of
the pairings and dominate any fixed compact interior test.
Each limit is now a nonzero nonnegative harmonic function
on the positive half-space, hence strictly positive, a
contradiction.

It follows that after subsequence extraction there is a sign
$s$ with $V_s=o(1)$ on each fixed ball in sup norm. For example
use the diagonal extraction of the suprema on integer balls.
Call the remaining sign $b$. The sign Caccioppoli estimate
also gives $V_s=o(1)$ locally in the separate $H^1$ norms.
Consequently the cutoff test of throat-sign.md §4 for sign $s$
has Rayleigh quotient at most $1+o(\epsilon^3)$, proving the
first assertion.

## 2. Reflection if $N_s/N_b$ stays bounded

Assume along a subsequence $N_s/N_b\le C$. Reverse $w$ if needed
to take sign $b$ positive. Write $W=w(\epsilon X)/(\epsilon N_b)$,
so $W_-=o(1)$ locally in sup and energy norms and $W$ is
bounded in these norms on fixed scaled balls. Write $D_-$
for the true scaled negative half and $C'$ for the scaled
positive chamber. The even continuation of $W$ on $r>1$
tends to zero smoothly on compact annuli. Indeed the continuation
is bounded there by the two sign bounds and solves the scaled
Helmholtz equation. Every fixed spherical coefficient tends
to zero. The incident term is negligible and the outgoing
coefficient at each fixed physical order $j$ is bounded by
$C(j)M_*$ before multiplication by the outgoing Hankel function,
by evaluation at a fixed macroscopic radius.
Its scaled value at fixed radius is thus
$O_j(M_* \epsilon^{-j-2}/N_b)$ by the pole order $j+1$.
Completeness on spheres and interior compactness give the
claim. This convergence alone makes no assertion about the
field in a pocket inside $B_1$.

Put $V=W|_{C'}$ and $Z(X)=W(MX)$ on $C'$. The latter restriction
is legal because $M C'\subset D_-$. Choose a smooth radial
$\chi$ equal to one on $B_2$, zero off $B_3$, and
$0\le\chi\le1$. Write
$$
   E_D(f,g)=\int_D(\nabla f\cdot\nabla g-\epsilon^2 fg),
           \qquad A_-=E_{D_-}(W,\chi W).
$$
Testing the true equation with $(\chi W,\chi V)$ on the two
sides gives $A_-+E_{C'}(V,\chi V)=0$. Next use the reflected
$\chi V$ on $M C'$ extended by zero into the rest of $D_-$,
and the same $\chi V$ on $C'$. This is an admissible test by
zero trace on the true positive walls and equality of the
two traces on the window. The two identities give
$$
                       A_-=E_{C'}(Z,\chi V).
$$
On the other hand the subsolution $W_+$ can be tested by the
nonnegative pair $(\chi W_+,\chi Z_+)$. Its traces on the
window agree and it need not vanish on other faces. To
justify this, use a smooth convex approximation to the
positive part whose derivative vanishes at and below zero.
Multiply the nonnegative bounded $H^1$ test by that derivative
evaluated at $W$. This is a true zero-trace test on the
Dirichlet faces; its extra gradient term is nonnegative.
Pass to the positive part by dominated convergence. We get
$$
       E_{D_-}(W_+,\chi W_+)+E_{C'}(V_+,\chi Z_+)\le0.
$$
All negative parts are locally negligible in $H^1$ by the
assumed norm ratio, including $Z_-$ by reflection. Thus
$A_-+E_{C'}(V,\chi Z)\le o(1)$.
The difference of the two orders in the last chamber form
is supported where $\nabla\chi$ is nonzero and is $o(1)$
by smooth exterior convergence of $Z$ on that annulus.
It follows that $2A_-\le o(1)$. Since the terms involving
$\nabla\chi$ in $A_-$ are also negligible and the mass term
is $O(\epsilon^2)$ locally, $\|\nabla W\|_{L^2(D_-\cap B_2)}=o(1)$.
Its negative-side zero extension has $o(1)$ norm in $H^1$
on the entire negative half of $B_3$, by Poincaré with an
observation on the annulus where $W\to0$. This proves in
particular $\|\chi Z_+\|_{H^1(C')}=o(1)$.

Now use $f=(V_+-\chi Z_+)_+$ as a chamber Dirichlet test.
Its value is zero on the entire window and on the true walls.
Its positivity set is contained in that of $V_+$. The true
energy of the latter satisfies
$E_{C'}(V_+,V_+)=-E_{D_-}(W_+,\chi W_+)=o(1)$ by testing
on that sign with these two cutoffs. Also
$$
            E_{C'}(f,f)\le E_{C'}(V_+,V_+)+o(1).
$$
Indeed the change is only inside $B_3$, where $V_+$ is
bounded in $H^1$, the subtractand is $o(1)$ in $H^1$ and
the positive part only decreases the gradient norm. The
local mass loss is bounded and multiplied by $\epsilon^2$.
Returning to original units with factor $\epsilon N_b$ yields
an energy excess at most $o(\epsilon^3) N_b^2$ and a mass
of at least $(1-O(\epsilon^5))N_b^2$. This test has disjoint
positivity set from the cutoff of sign $s$, hence zero mutual
energy, so the asserted improved second Rayleigh bound holds
whenever $N_s/N_b$ is bounded.

## 3. What the spectral projection implies without comparable amplitudes

Return to the original variables and put $\eta=0$ on $B_{2\epsilon}$,
$\eta=1$ off $B_{4\epsilon}$, with the radial cutoff bounds in
throat-sign.md §4. Let $f_i=\eta w_i/N_i$ for $i=s,b$ and
let $Q_D(f)=\int_C(|\nabla f|^2-f^2)$. We have
$$
 \|f_i\|_2^2=1-O(\epsilon^5),\qquad
 Q_D(f_s)=o(\epsilon^3),\quad Q_D(f_b)=O(\epsilon^3).
$$
Suppose $\lambda_2(C)\ge1+c\epsilon^3$ for fixed $c>0$.
Both signs cannot be small locally, since the original
cutoffs would then already contradict this gap. Thus $b$
must have a nonvanishing local amplitude along a subsequence.
Let $\varphi_1$ be a nonnegative normalized first eigenfunction,
$t_i=(f_i,\varphi_1)$ and $\Delta=1-\lambda_1(C)$.
The upper bound in §1 gives $\Delta\ge-o(\epsilon^3)$, and
the second-level gap makes the first eigenspace simple.
By the spectral theorem
$$
      (\Delta+c\epsilon^3)t_s^2
                 \ge c\epsilon^3\|f_s\|_2^2-Q_D(f_s)
                 \ge c\epsilon^3/2 .
$$
Moreover $t_b\le C t_s$: apply the gap off $\varphi_1$ to
$t_b f_s-t_s f_b$ using the diagonal energy and mass matrices.

We use the true **signed** equation to obtain
$$
          |\Delta|\,|N_s t_s-N_b t_b|
                  \le C\epsilon^3(N_b+o(1)N_s).             \tag{T3}
$$
Indeed on the chamber
$$
 \int_C(\nabla(\eta w)\cdot\nabla\varphi_1-\eta w\varphi_1)
      =\int_C(w\nabla\varphi_1-\varphi_1\nabla w)\cdot\nabla\eta .
$$
The left side is the desired projection up to sign. The
right side is on $2\epsilon<r<4\epsilon$. There the physical
amplitude of $w$ is $O(\epsilon)(N_b+o(1)N_s)$ and its gradient
norm in $L^2$ is $O(\epsilon^{3/2})(N_b+o(1)N_s)$ by the scaled
energy estimates on each sign. Also $\varphi_1\le C x$ near
the aperture, uniformly. To see this, extend by zero on the
entire positive half and through the plane as a nonnegative
subsolution at the bounded eigenvalue. The mean-value bound
for the subharmonic lift and the odd half-ball comparison
in throat-sign.md §3 apply here even at the window, since the
whole plane trace is zero. Hence the local $L^2$ norm is
$O(\epsilon^{5/2})$ and by Caccioppoli the gradient norm is
$O(\epsilon^{3/2})$. With $|\nabla\eta|\le C/\epsilon$ this
proves (T3). Using only one sign in that equation would
introduce an uncontrolled nodal-set measure.

If $\Delta\ge c'\epsilon^3$ along a further subsequence for
some fixed $c'>0$, the spectral lower bound gives
$\Delta t_s\ge c''\epsilon^3$, since $0\le t_s\le1$.
Divide (T3) by $\Delta t_s$ and use $t_b/t_s\le C$.
The resulting $o(1)N_s$ term can be absorbed and gives
$N_s\le C N_b$. This contradicts §2. Hence
$\lambda_1=1+o(\epsilon^3)$ and $N_s/N_b\to\infty$ on the
subsequence under consideration. With this $\Delta$, the first
spectral bound improves to $t_s\to1$ using its middle expression.
Therefore $f_s-\varphi_1\to0$ in $L^2$ and also in $H^1$
by the energy bound and the exact eigenfunction pairing.

All arguments restrict to the $J$-even subspace when present.
The full ground infimum equals the even ground infimum, by
taking the absolute value of a minimizing eigenfunction and
averaging its nonnegative representative with its reflection.
The resulting nonzero even ground state solves the full weak
eigenvalue problem, permitting the local bounds above.

## 4. Scope

The proof does not divide by a potentially zero $\Delta$ in
the remaining regime. If $\lambda_1=1+o(\epsilon^3)$,
$t_s\to1$ and $N_s/N_b\to\infty$, the smaller *normalized*
local sign may be very large in the units of $N_b$. The
signed reflection in §2 then loses its small error from the
opposite sign. A second projection of the genuine complex
field cannot simply be assumed to retain the large inner
sphere norm (N2). These are limitations of the argument.
