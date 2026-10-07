# A addition after request 002 freeze: literal physical residual

Status: complete author candidate, not yet submitted or verified. Do not alter
request 002. This addition will require another complete-chain request.

## Exact proposed statement

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

## Full candidate proof

First use y=kx. Write the regular spherical expansion of an entire incident
field as sum c_l j_l(r) psi_l(mu). For a ball of dimensionless radius A its
physical total field has, in its exterior, the exact expansion

sum c_l [j_l(r)-j_l(A)h_l(r)/h_l(A)] psi_l(mu).

Each term has zero trace at A, the scattered terms are outgoing, and the
series converges smoothly for r>=A for the plane plus finite regular
incidence considered here. Outgoing uniqueness identifies it with the
physical sound-soft solution. In the plane expansion c_l=i^l sqrt(2l+1),
as already established in the complete frozen proof.

Only degrees 0 and 3 occur in q_0. Hence the literal outer residual is

r_l(t)=c_l(t)[j_l(b)-h_l(b)j_l(A(t))/h_l(A(t))],
c_l(t)=lambda(t)i^l sqrt(2l+1), for l outside {0,3}.

At lambda=0, A=a and the degree-0/3 seed vanishes on both spheres, so
r=0 exactly. For any A in a small real neighborhood of a, the bracket
cannot vanish if l(l+1)>b^2. Indeed the bracket vanishes exactly when the
degree-l radial equation has a nonzero Dirichlet solution on (A,b): multiply
by h_l(A), expand h=j+iy and use the nonzero Wronskian. Such a radial solution,
after multiplication by r, would satisfy

integral_A^b (|v'|^2 + l(l+1)r^(-2)|v|^2) dr
       = integral_A^b |v|^2 dr.

The left side is strictly larger than the right side when l(l+1)>b^2,
a contradiction. Since b<7, every l>=7 satisfies this inequality. Thus,
for every nonzero t, lambda(t)>0 makes all those residual coefficients nonzero.

The residual is holomorphic as a function of lambda near zero into every
entire-angular seminorm. Here is a uniform estimate to justify the assertion.
Extend A=a(1+lambda) to a small complex disk where it stays away from zero.
The normalized Hankel argument already proved gives a uniform exponential
bound |h_l(b)/h_l(A)|<=C C_1^l there; its denominator has no zero on one
common small disk, by z_l->1 for large l and positive-radius nonvanishing
for the finitely many smaller l. The regular spherical Bessel series gives

|j_l(z)| <= |z|^l exp(|z|^2/2)/(2l+1)!!

on each fixed complex disk. To check it directly, factor z^l/(2l+1)!!
out of its convergent regular power series; the absolute coefficient at
order z^(2m) is at most 1/(2^m m!), since all remaining odd-denominator
factors are at least one. Thus the bracket coefficients are bounded by
C C_2^l/(2l+1)!! uniformly in lambda, up to sqrt(2l+1). The finite q_0
coefficients do not affect the high-degree estimate. This is faster than
every exponential. On any fixed angular disk the Legendre polynomials
grow at most exponentially, so the series converges normally there and
on the lambda disk. Cauchy estimates give the same uniform convergence for
all fixed lambda derivatives. Hence r(lambda) is holomorphic into each
entire-angular seminorm and vanishes at zero.

Composition with the real smooth flat lambda(t) gives the claimed smooth
flatness in every seminorm and H^s_sigma. Geometries remain positive and
nested since A(t)->a and b>a. All their exteriors are connected.

For fixed nonzero t, define d_l(t)=h_l(a)/h_l(A(t)). The exact residual
recurrence is e_(m+1)=(I-P_t P_0^(-1))e_m, with e_0=r(t), so
e_(m,l)=(1-d_l(t))^m r_l(t). Since A(t)>a, the previously proved asymptotic
gives d_l(t)=(A(t)/a)^(l+1)(1+o(1)), and |1-d_l(t)|->infinity.
Choose one l>=7 with |1-d_l(t)|>1; its residual coefficient is nonzero
by the radial energy argument. The norm of e_m in any fixed H^s_sigma is
at least the positive norm weight of that coefficient times
|1-d_l(t)|^m |r_l(t)|, which tends to infinity. For any cutoff N containing
that l, the same exact coefficient recurrence holds and gives the same
conclusion, regardless of the untouched tail.

For the fixed-radius pure-plane assertion replace c_l(t) by
i^l sqrt(2l+1) in every degree. The same radial energy argument makes all
l>=7 residual coefficients nonzero, and the same multiplier has modulus
greater than one at all sufficiently large degrees when A>a. The identical
one-coefficient lower bound proves divergence. The seed pure-data gap is
fully consistent with this assertion; no smallness or flatness of the pure
residual was needed.

For every finite m, the coefficient multiplier introduced by the iteration
grows at most exponentially with l (with constants depending on m,t).
The original factorial decay therefore makes f_m and e_m entire-angular.
Their outgoing extensions are actual solutions, by the already proved
entire-trace extension estimates. Thus divergence is not inferred from an
undefined iterate or an illicit formal preimage.

Finally f_*(t)=-P_t^(-1)r(t) exists. Its inverse multiplier grows at most
exponentially uniformly on a common complex lambda disk, so the same
factorial estimates prove holomorphy into every entire-angular seminorm.
At lambda=0 it is zero; composing with lambda(t) proves smooth flatness.
Adding this outgoing correction makes the field zero on the outer sphere,
but generally changes its trace on the inner sphere to f_*. No equality
of physical far fields of the two fixed obstacles is deduced. This last
distinction preserves the scope of the tested correction failure.

Pullback by y=kx restores the prescribed k,d and the exact incidence
(1-lambda)q_0(kx)+lambda exp(ikx.d); no phase or plane amplitude is silently
changed. The ratio and recurrence are unchanged by this positive dilation.
