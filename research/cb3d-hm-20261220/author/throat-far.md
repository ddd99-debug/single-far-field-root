# A bounded physical scattering cross section removes the order-three constant

HM author result. Use throat-sign.md, throat-reflect.md and
throat-phase.md with their actual single-plane illumination,
true three-dimensional outgoing solution, real symmetric mirror
geometry, and arbitrary allowed degenerations of the connection
and reservoir. No convergence or uniform cone of the material
is imposed. The conclusion concerns the full Dirichlet chamber
spectrum, also valid in the even space under $J$ symmetry.

**Theorem.** For every matching sequence with $\epsilon\to0$
and bounded $L^2(S^2)$ norm of the true FF4 column,
$$
                         \lambda_2(C)\le 1+o(\epsilon^3).
                                                               \tag{F1}
$$
Equivalently, if along a matching sequence
$\lambda_2(C)\ge1+c\epsilon^3$ for a fixed $c>0$, then
$\|F\|_2\to\infty$. By the optical identity the same holds for
$\Im F(e_3)$. More specifically, in this latter regime the real
phase from throat-phase.md has regular ball filling $H$ satisfying
$$
 \frac{\|H\|_{C^j(\bar B_\rho)}}{M_0}\to0
                   \quad(0<\rho<1/2,\ j\text{ fixed}),       \tag{F2}
$$
where $M_0$ is the sup on the sphere of radius $1/2$ of that
real projection alone. In particular the vanishing of *all*
fixed angular frequencies in a normalized inner ball is necessary.
This condition imposes a restriction on the actual exterior
observable. Boundedness of that observable is not assumed in
the general CB problem.

## 1. Propagation of the surviving sign

Assume the second-level gap $c\epsilon^3$. Use the sign $b$
of the selected true real component in throat-reflect.md.
Its local amplitudes normalized by $\epsilon N_b$ cannot tend
to zero on all fixed scaled balls, since otherwise the two
sign cutoffs would contradict the gap. On the positive half
put
$$
          v_j(X)=w_b(\epsilon_j X)/(\epsilon_j N_b)
$$
with zero extension across the positive walls. After restricting
to a subsequence there is a limit $v$ as in §1 there.
The argument for (T2) there applies to this sign alone and gives
$$
 \frac{f(r)}r\to a>0\quad(r\to\infty),
 \qquad f(r)=\int_{\omega_x>0}\omega_x v(r\omega)\,d\omega .
$$
No comparison of $N_b$ with the norm of the opposite sign is
used.

We will need this positive amount on intermediate scales.
Set $g_j(r)=r^{-1}\int_{\omega_x>0}\omega_x v_j(r\omega)\,d\omega$.
For $2<r<1/(2\epsilon_j)$ the annular upper estimate in
throat-sign.md gives $0\le g_j(r)\le C$ with an absolute
constant. The subsolution test against the first hemisphere
harmonic gives in distributions
$$
            (r^4 g_j')'\ge -\epsilon_j^2 r^4 g_j .
$$
In particular $r^4 g_j'+C\epsilon_j^2 r^5$ has a nondecreasing
representative. The functions $g_j$ are absolutely continuous
on compact radial intervals by the local energy bounds.
Since $0\le g_j\le C$ on $[3,4]$, some Lebesgue point there
has $g_j'\ge -C-1$. It follows that for $4\le R\le r$ in the
specified annulus,
$$
       g_j(r)\ge g_j(R)-C'R^{-3}-C'\epsilon_j^2 r^2 .        \tag{F3}
$$
Choose $R$ fixed and large, with $g_j(R)\to f(R)/R$ and
$C'R^{-3}<a/8$, using local convergence and a further
subsequence if needed. Then on every fixed compact range
of $s>0$, for any sequence $\epsilon_j\ll r_j\to0$,
$$
                   g_j(r_j s/\epsilon_j)\ge a/2
$$
for all sufficiently large $j$.

Now scale the sign to $r_j$:
$$
                 V_j(X)=w_b(r_j X)/(r_j N_b)
$$
in the positive half, extended by zero outside $C/r_j$.
The previous annular bounds give
$0\le V_j(X)\le C(x+\epsilon_j^2/(r_j^2|X|))$
on fixed half-annuli. The sign energy inequality gives strong
local $L^2$ compactness and weak $H^1$ compactness there,
including at the plane by zero extension since the rescaled
window shrinks to zero. Every limit $V$ is nonnegative
subharmonic on the positive half with zero trace on the plane
away from zero and $V\le Cx$. Its first moment divided by
the radius is bounded below by $a/2$, by (F3). It is again
convex as a function of the inverse cube of the radius, so
has a finite strictly positive limit as the radius decreases
to zero. Rescale $V(\ell X)/\ell$ along $\ell\downarrow0$.
By exactly the compactness and first harmonic test above,
any such local $L^2$ limit is nonzero, nonnegative and harmonic
on the entire open half-space: its first moment is linear on
all radii. In particular it is strictly positive there.

We have proved that no fixed open cone in the negative half-space
truncated at radius one can, after rescaling to $r_j$, be
eventually excluded from $MC/r_j$ on every compact subannulus.
Otherwise the limit $V$ would vanish on the reflected sector
and its tangent rescalings would still vanish on that open cone,
contradicting strict positivity. In this assertion "eventually"
is allowed to depend on the compact subannulus. The proof does
not assume that the positive chambers eventually contain compact
subsets of a half-space.

## 2. All fixed angular orders of the weak projection

Take the normalized ground-orthogonal projection
$\mathcal W=\Re(\alpha\mathcal U)$, $|\alpha|=1$,
of throat-phase.md with its own $M_0$ and ball filling $H$.
We have $M_0>0$ for small matching members by (P1), since
a nonzero real plane component cannot vanish on the chamber.
The functions $H/M_0$ are bounded in the ball by comparison
and compact in every fixed derivative on inner balls by interior
estimates. They are even under $M$.

If (F2) failed, a subsequence would converge to a nonzero real
analytic Helmholtz solution $H_*$ on $B_{1/2}$. Its first
homogeneous Taylor polynomial $P_m$ is nonzero, harmonic and
even under $M$.
It cannot vanish identically on the equator: otherwise both
value and normal derivative on the plane are zero and the
harmonic Cauchy recurrence forces all coefficients to vanish.
Choose $r_j\to0$ sufficiently slowly so $\epsilon_j\ll r_j$,
$\epsilon_j^3/r_j^{m+1}\to0$, and the sup difference of
$H/M_0$ from $H_*$ on $\bar B_{1/4}$ is $o(r_j^m)$.
By the last part of (P1),
$$
           \frac{\mathcal W(r_j X)}{M_0 r_j^m}
                         \longrightarrow P_m(X)
$$
uniformly on every compact annulus away from zero.
Choose a small spherical cap about an equatorial point where
$P_m$ is nonzero, with closure lying in its nonzero set.
On each compact radial interval inside $(0,1]$ the cap has
no zeros of the scaled true projection for all large $j$.
Every point of its negative half reaches the equator at
fixed radius inside that half-cap. By the true exposed-wall
test of throat-phase.md §1 it cannot belong to $MC/r_j$.
This contradicts §1 here and proves (F2). The two real phases
used in §§1–2 need not coincide or be orthogonal to each other.

## 3. Returning to the pure plane and full far field

Suppose now $\|F\|_2$ were bounded on a subsequence. Use a real
orthonormal spherical harmonic basis $Y_{lm}$. In the free
even exterior write the outgoing field in that basis as
$\sum c_{lm} h_l^{(1)}(r)Y_{lm}$, with
$h_l^{(1)}=j_l+i y_l$ the spherical Hankel function.
Then
$$
              \sum_{l,m}|c_{lm}|^2=\|F\|_2^2/(16\pi^2)
$$
by the FF4 convention at infinity. Write
$\alpha c_{lm}=a_{lm}+i b_{lm}$ and
$\Re(\alpha e^{iz})=\sum d_{lm} j_l(r)Y_{lm}$ with real
$d_{lm}$. Thus the true real projection has coefficients
$(d_{lm}+a_{lm})j_l-b_{lm}y_l$.

The regular field with coefficients $(d_{lm}+a_{lm})j_l$
has sup bounded by $C(1+\|F\|_2)$ in the whole ball. Indeed
the $d$ part is the real plane component, and for the $a$
part use Cauchy–Schwarz and
$\sum_{l\ge0}(2l+1) j_l(r)^2=1$, by Parseval for the unit
plane wave, together with the addition theorem. At $S=2\epsilon$
we therefore have
$$
     \Big(\sum_{l,m}|b_{lm}y_l(S)|^2\Big)^{1/2}
                        \le C(1+\|F\|_2+\epsilon^2 M_0)
$$
by (P1). Uniformly in $l$ at small $S$,
$$
         |y_l(1/2)/y_l(S)|\le C S(2S)^l .
$$
For clarity use the finite outgoing polynomial of throat.md
§4. Its last term including the prefactor at radius $r$ is
$-i e^{ir}(2l-1)!!\,r^{-l-1}$, with $(-1)!!=1$.
The other terms at $S$ have summed modulus at most
$e^{2S}-1$ times this magnitude. The last term's imaginary
part has magnitude $\cos S$ times the magnitude, so supplies
a uniform lower bound there. At $1/2$ use the absolute
upper bound from the same polynomial. This proves the ratio.
The addition theorem and Cauchy–Schwarz now bound the sup of
the entire singular real part at $1/2$ by
$C S(1+\|F\|_2+\epsilon^2 M_0)$. In particular
$$
                         M_0\le C'(1+\|F\|_2).
$$
Every fixed $b_{lm}$ tends to zero when $\|F\|_2$ is bounded.
No passage to a fixed angular cutoff was used to bound $M_0$.

Thus (F2) gives $H\to0$ locally in the ball, and (P1) gives
$\mathcal W\to0$ on each fixed inner sphere. For every fixed
$l,m$ we get $d_{lm}+a_{lm}\to0$ by choosing a radius where
$j_l$ is nonzero.
Pass to $\alpha\to\alpha_*$, $|\alpha_*|=1$. The coefficients
of the limiting real plane would be square summable by the
uniform bound on the $a_{lm}$ in $\ell^2$, taking first finite
sets and then their increasing union. This is impossible because
the ordinary plane expansion gives
$$
 d_{lm}=4\pi\Re(\alpha i^l)Y_{lm}(e_3),\qquad
       \sum_m |d_{lm}|^2=4\pi(2l+1)|\Re(\alpha i^l)|^2.
$$
At least one parity has nonzero limiting real coefficient.
This proves (F1).

The same proof actually implies that, in the gap regime,
all fixed orders are negligible relative to $\|F\|_2$.
Indeed $M_0\le C(1+\|F\|_2)$ holds without the boundedness
assumption, so after division by $\|F\|_2\to\infty$ the fixed
singular real coefficients vanish and then so do the regular
ones by (F2). Since these two sets are the imaginary and real
parts of the rotated outgoing coefficients up to the fixed
plane, every fixed outgoing block divided by $\|F\|_2$ tends
to zero. The optical identity would therefore have to be
carried by unbounded angular orders.

The final contradiction for bounded $\|F\|_2$ uses the
coefficient-one incident atom through the nonsquare-summability
of its real projection. A finite regular incident combination
or a square-integrable incident angular density does not give
that contradiction. Neither the optical identity alone nor
the chamber volume bound establishes a uniform upper bound on
the physical far norm in these arbitrarily degenerate domains.
