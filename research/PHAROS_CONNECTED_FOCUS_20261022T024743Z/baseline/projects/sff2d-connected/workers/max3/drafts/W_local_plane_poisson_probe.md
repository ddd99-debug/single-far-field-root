# Direct plane glancing Poisson probe: a bulk mechanism and its remaining source selector

Author research record, max3, 2026-10-21/22. **UNVERIFIED. No fact submission.**

This answers the bounded question in TASK.md and section 8 of
`literature/notes/full_action_residual_architecture.md`. It does not assert
the original uniqueness theorem. The exact-action inverse in GM
`de9202e8570e7519` is not used anywhere in the construction below.

## 1. Result and precise stopping point

There is a direct original-plane construction of the *frozen* outgoing
glancing field whose first-mode extraction is controlled on the **whole
normal half-line**, with derivatives. Its ground-state coefficient is
exactly `1/Ai'(-a_1)^2`, in the normalization specified below. It is
obtained from the plane's cubic boundary phase and a Dirichlet Poisson
operator, not from a point-source limit or a prescribed Neumann current.

The useful mechanism is dissipative evolution in scaled tangential
distance after rotating the normal by `omega=exp(i*pi/3)`. It provides
a way to pay the entire higher-mode remainder, including the normal
complement of the active Airy layer. The same mechanism gives a finite
forced-Poisson hierarchy and a finite first-mode transport hierarchy.
Sections 5–8 give the construction and the quantitative error ledger
for the exact metric. These are author arguments, not accepted facts.

The remaining obstruction to claiming **all of section 8(a)–(c)** is
specific: the higher wall coefficients selected by this *tempered
outgoing Poisson hierarchy* must be identified with the higher
coefficients of the **actual** ER/DGS boundary-current expansion.
The leading coefficient does agree exactly with native
`4a6b18fc73ef4082`. Agreement of all higher coefficients is not a
consequence of that leading agreement or of local Dirichlet and normal
outgoing conditions. Section 9 exhibits the homogeneous ambiguity and
states a precise sufficient repair. I have not silently used the
real microlocal smoothing remainder of Melrose–Taylor as a complex-normal
remainder or as this coefficient-identification theorem.

Thus this is a substantial construction/proof attempt with an exact
remaining interface, **not a completed theorem asserting (19)**.
The proposed norm (18) itself is consistent and needs no weakening.

## 2. Geometry, scaling, exact operator, and phase conventions

Let the family consist of finitely many analytic strictly convex planar
bodies of positive curvature and their similarities with scale in a
fixed compact positive interval, rotation arbitrary, and translation
bounded. Let `alpha` be any unit incidence direction. At each tangency
`g`, orient arclength `s` into its adjacent shadow arc, and set `s=0`
at `g`. This orientation has `X'(0)=alpha`. Write the exterior normal
as `nu`, so `X''=-kappa nu` and `nu'=kappa X'`. All occurrences of
`kappa'` below are derivatives in this oriented coordinate. At the
other tangency the orientation reverses relative to a fixed periodic
coordinate; it is not a new choice of incident phase.

Put

```
N=K^(1/3), epsilon=N^(-1), omega=exp(i*pi/3),
sigma=s/epsilon, y=t/epsilon^2,
A=1+omega*kappa(s)*t,
P_K=-omega^(-2) A^(-1) d_t(A d_t)
    -A^(-1) d_s(A^(-1)d_s)-K^2.
```

This is the exact operator attached to physical outgoing scattering in
native `0cd40f0fda527b7d`. A physical normalized current is
`omega^(-1) K^(-1) d_t G|_0`. No source convention is changed.

Factor out only the specified carrier

```
E_g(s)=exp(iK(alpha.X(g)+s)).
```

If `G=E_g v(sigma,y)`, write `P_K G=E_g N^4 L_epsilon v`.
With `kappa_epsilon=kappa(epsilon sigma)` and
`A_epsilon=1+omega epsilon^2 kappa_epsilon y`, direct differentiation gives

```
L_epsilon = -omega^(-2) A_epsilon^(-1) d_y(A_epsilon d_y)
 -2i A_epsilon^(-2) d_sigma
 +epsilon^(-2)(A_epsilon^(-2)-1)
 -epsilon^2 A_epsilon^(-2) d_sigma^2
 +i omega epsilon^3 A_epsilon^(-3) kappa'(epsilon sigma)y
 +omega epsilon^5 A_epsilon^(-3) kappa'(epsilon sigma)y d_sigma.       (20)
```

In particular, writing `kappa_0=kappa(0)`,

```
H_0=-d_y^2+2 kappa_0 y,
L_0=-2i d_sigma-omega H_0,
z=-i omega/2,                 Re z=sqrt(3)/4>0,
L_0=-2i(d_sigma+z H_0).                                          (21)
```

The sign in (21) is essential. It gives decay into shadow, rather than
a backward heat evolution. It follows from `omega^(-2)=-omega`.

For checking the first perturbations, the expansion
`L_epsilon=L_0+epsilon L_1+epsilon^2 L_2+...` has

```
L_1=-2 omega kappa'_0 sigma y,
L_2=-omega kappa''_0 sigma^2 y
    +3 omega^2 kappa_0^2 y^2+omega^2 kappa_0 d_y
    +4i omega kappa_0 y d_sigma-d_sigma^2.                        (22)
```

All later `L_j` are defined by Taylor expansion of the exact expression
(20). They are finite polynomial differential operators in `sigma,y`.
This definition includes the `A_s` terms; they have not been discarded.

The exact incident envelope is

```
p_epsilon(sigma,y)
 = exp(i epsilon^(-3)[alpha.X(epsilon sigma)-alpha.X(0)-epsilon sigma])
   exp(i omega epsilon^(-1) alpha.nu(epsilon sigma)y).
```

Its leading term is

```
p_0(sigma,y)=exp(-i kappa_0^2 sigma^3/6+i omega kappa_0 sigma y).   (23)
```

The first exponent in (23) follows from `alpha.X'''(0)=-kappa_0^2`.
The full plane, rather than its Taylor expansion, will be retained in
the final field. Taylor expansion of the plane in the *illuminated bulk*
is specifically not used for a uniform remainder estimate.

## 3. A directly plane-excited frozen Poisson field

Set

```
c=(2 kappa_0)^(1/3), delta=c^2/2,
x=delta sigma, eta=c y,
H=-d_eta^2+eta, A_F(q)=Ai(omega^2 q).
```

`H` has the Dirichlet condition at zero on the half-line. Its eigenvalues
are `a_n>0`, where `Ai(-a_n)=0`, ordered increasingly. Its eigenfunctions
are `phi_n(eta)=Ai(eta-a_n)`, with

```
integral_0^infinity phi_n^2 d_eta=Ai'(-a_n)^2.
```

The latter identity follows by integrating
`(Ai'(r)^2-r Ai(r)^2)'=-Ai(r)^2` from `-a_n` to infinity.
The confining potential gives compact resolvent: bounded form balls
are compact on finite intervals by the one-dimensional Rellich theorem,
and their mass beyond `R` is at most `R^(-1) integral eta |v|^2`.
Solving the decaying eigenfunction ODE then identifies all eigenvalues
and eigenfunctions as above. In particular the spectral gap is positive.

Use the Fourier convention

```
f(x)=integral_R exp(i q x) fhat(q) dq.
```

The Airy Fourier identity in this convention is
`exp(-ix^3/3)=integral_R exp(i q x) Ai(q)dq`, interpreted as an
oscillatory integral. Define

```
S_0(x,eta)=-integral_R exp(i q x) Ai(q)
              Ai(eta+omega^2 q)/Ai(omega^2 q) dq,
p_0(x,eta)=exp(i omega x eta-ix^3/3),
G_0=p_0+S_0.                                                     (24)
```

For positive `eta` the scattered integral is convergent; at zero use
its oscillatory trace. The denominator has no real zero. A Fourier
component solves `(H-q/omega)u=0`, and `Ai(eta+omega^2 q)` is its
decaying normal solution. Thus (24) is the outgoing normal Dirichlet
Poisson field of the boundary data `-exp(-ix^3/3)`. It satisfies

```
(d_x-i omega H)S_0=0, S_0(x,0)=-exp(-ix^3/3),
(d_x-i omega H)G_0=0, G_0(x,0)=0.                               (25)
```

This construction starts from the coefficient-one plane. No exact
unknown current occurs in it.

### Normal decay and regularity of the scattered field

For every fixed derivative order there are finite constants `C,P,c_*>0`
such that the derivatives of `S_0` are bounded by `C(1+|x|)^P` on
`0<=eta<=1`, and by `C exp(-c_* eta^(3/2))` on `eta>=1`.
Here and below constants can depend on the finite derivative order.

One can see both assertions directly from (24). On the negative real
`q` axis, `Ai(q)` is a sum of two oscillatory symbols with phases
`+/-2|q|^(3/2)/3`; on the positive axis it decays exponentially.
The quotient of Airy functions in (24) decays in `eta` at least as
`exp[-c(eta sqrt(1+|q|)+eta^(3/2))]`, with polynomial factors for
derivatives. For `eta>=1` this gives an absolutely integrable majorant
after any fixed number of derivatives. For `0<=eta<=1`, split the
negative axis at `|q|=C(1+|x|)^2`. Bound the finite part by its length
and polynomial amplitude. On its complement, the phase derivative is
bounded below by a positive multiple of `sqrt(|q|)`; repeated
integration by parts makes the tail integrable with a polynomial
bound in `x`. This also gives the smooth oscillatory trace at zero.

A useful non-WKB derivation of the quotient bound, used again below,
is a rotated coercive estimate for `H-q/omega`. For `q>0`, multiply
the quadratic form by `exp(-i*pi/3)`; its real part is

```
(1/2) integral (|u'|^2+(eta+q)|u|^2)d_eta.
```

For `q<0`, the unrotated real part already dominates
`integral (|u'|^2+(eta+|q|/2)|u|^2)`.
Insert the real weight
`Phi=c_*(eta sqrt(1+|q|)+eta^(3/2))` and choose `c_*` small.
The terms containing `Phi'` are absorbed because
`|Phi'|^2<=C c_*^2(1+|q|+eta)`. The Dirichlet ground-state inequality
also absorbs the constant for bounded `q`. Truncated weights give
the estimate first without an integrability assumption at infinity,
then monotone convergence removes the truncation.

For boundary value one, use a smooth lift supported in
`eta<=2/sqrt(1+|q|)` and correct its residual by the zero-Dirichlet
resolvent. This proves the same weighted estimate for the outgoing
quotient and its normal derivatives. It fixes the decaying solution
without an unverified normal Cauchy extension.

### Exact complex normalization

Let `W=Ai A_F'-Ai' A_F`. The Airy equation makes it constant, and

```
W=exp(-i*pi/6)/(2pi)=-2i/a_0,     a_0=4pi exp(-i*pi/3).
```

Differentiating (24) at zero and using `omega^(-2)=-omega` gives

```
d_eta G_0(x,0)=omega W integral_R exp(i q x)/A_F(q)dq.           (26)
```

Define `Psi(u)=exp(-iu^3/3) integral exp(-iqu)/A_F(q)dq` with
the outgoing DGS contour, or its real-line distributional value.
The current of `E_g G_0` is therefore

```
omega^(-1) K^(-1)d_t(E_g G_0)|_0
 =E_g N^(-1)c W exp(ix^3/3) Psi(-x).                           (27)
```

Since `x=delta sigma`, `x^3/3=kappa_0^2 sigma^3/6`.
Consequently (27), when written relative to the incident phase (23),
has precisely `b_00(0)=c W=-2i/(a_0 b_r)` and
`b_r=1/c=(r/2)^(1/3)`, `r=1/kappa_0`.
This agrees with native `4a6b18fc73ef4082` and retains the original
factor `exp(iK alpha.X(g))`. The agreement here is the *leading*
actual normalization, not an assertion about all higher coefficients.

## 4. Full-half-line first-mode extraction, not boundary matching

For `x>0`, both `p_0(x,.)` and `S_0(x,.)` are in `L^2(0,infinity)`.
The first decays as `exp[-(sqrt(3)/2)x eta]`, and the second has the
normal estimate just proved. On every interval `x>=x_0>0`, (25) and
the Dirichlet condition give

```
G_0(x)=exp(i omega (x-x_0)H)G_0(x_0).                           (28)
```

This follows either by the eigenfunction expansion or the energy
uniqueness estimate. The real part of `i omega` is `-sqrt(3)/2`.
Thus, after removing the first spectral projection, the entire
normal `L^2` remainder decays at rate `beta_2=(sqrt(3)/2)a_2`.
Applying `H^m exp(i omega H)` for a fixed positive time also bounds
any fixed time derivative and the normal derivatives or traces
needed here. The associated physical Sobolev bounds can equivalently
be obtained from `-u''+eta u=Hu` and the energy identity.

For completeness the first projection is fixed, not left as a
nonzero unspecified constant. Shift the contour in (26) to a fixed
line between the first and second poles `q_n=omega a_n`.
The reciprocal Airy asymptotics on the ends permit this shift for
`x>=x_0>0`. The first residue is

```
2pi i exp(i omega a_1 x)/(omega^2 Ai'(-a_1)).
```

Multiplication by `omega W` makes its coefficient `1/Ai'(-a_1)`.
The derivative at zero of `phi_1` is `Ai'(-a_1)`, so (28) gives

```
G_0(x,eta)
 = exp(i omega a_1 x) Ai(eta-a_1)/Ai'(-a_1)^2 + R_0(x,eta).    (29)
```

For every fixed set of the derivatives under discussion and `x>=2`,

```
||d_x^a R_0||_2+||d_eta d_x^a R_0||_2
 +|d_eta d_x^a R_0(x,0)| <= C_a exp(-beta_2 x).                (30)
```

Constants in (30) absorb a fixed initial interval. To justify the
trace estimate without an unjustified termwise boundary limit, first
insert a fixed positive semigroup time. The resulting series is in
`Dom H^m` for all `m`; the one-dimensional trace estimate then applies.

In the original scaled coordinate, put

```
d_n=(sqrt(3)/4)c^2 a_n,
gap=d_2-d_1>0.
```

Then (30) has exponential `exp(-d_2 sigma)` and the first mode has
modulus `exp(-d_1 sigma)`. The whole higher-mode remainder, including
arbitrarily large transverse indices, is controlled by the spectral
projection. A separate assertion that each fixed pole is small would
not have been sufficient.

On `sigma in [D logK,2D logK]`, multiplication by the frozen action
weight leaves the bound `C K^(-gap D)` times fixed logarithmic powers.
This is a full normal field estimate. The measure is
`ds dt=N^(-3) d_sigma dy=K^(-1)d_sigma dy`, and

```
K^(-1)d_s(E_g v)=E_g(i v+N^(-2)d_sigma v),
K^(-1)d_t(E_g v)=E_g N^(-1)d_y v.                              (31)
```

These formulas explicitly pay the physical gradients in (18).

## 5. Finite forced Poisson corrections: explicit definition and estimates

Expand the **boundary** incident envelope, where it has modulus one,
as

```
p_epsilon(sigma,0)=sum_(j=0)^J epsilon^j f_j(sigma)
                   +epsilon^(J+1) remainder,
f_0=exp(-i kappa_0^2 sigma^3/6).
```

Each `f_j` is a polynomial in `sigma` times `f_0`; its coefficients
are finite curvature jets. On a logarithmic interval the remainder
and any fixed derivatives are bounded by a fixed power of `logK`.
This follows by Taylor's formula for `X` and then for the exponential;
`epsilon (logK)^4` tends to zero. Uniform finite-jet bounds suffice.

For `j>=1` define successively

```
L_0 S_j=-sum_(m=1)^j L_m S_(j-m),
S_j(sigma,0)=-f_j(sigma).                                    (32)
```

The selector is part of the definition: `S_j` is polynomially bounded
as a distribution in the *entire real* `sigma` axis and is the decaying
normal solution on the real Fourier axis. This is stronger than
normal decay on a finite logarithmic chart.

Here is a concrete way to solve (32), rather than a formal invocation
of transport. Fourier transform in `x=delta sigma`. Let

```
R(q)=(H-q/omega)^(-1)_Dirichlet,
F(q,eta)=Ai(eta+omega^2 q)/Ai(omega^2 q).
```

If `B_j` denotes the right hand side of (32) after the change to
`x,eta`, then

```
Shat_j(q,eta)=-fhat_j(q) F(q,eta)
             - (omega c^2)^(-1) R(q) Bhat_j(q,eta).           (33)
```

The sign follows from `L_0=-omega c^2(H-q/omega)` after Fourier
transformation. Formula (33) is recursive and uses only the geometry
and the plane. A polynomial in `sigma` becomes a finite number of
`q` derivatives. Normal powers and derivatives in `L_m` act on the
already constructed functions. `fhat_j` is a finite linear combination
of derivatives of `Ai(q)`. No unknown exact solution is an input.

The following estimates explain why the recursion is meaningful.
For real `q`, the coercive argument in section 3 proves a weighted
resolvent bound with a polynomial parameter loss and an exponentially
decaying normal weight. Normal differentiation and the ODE give any
fixed weighted normal Sobolev order, allowing a smaller positive
coefficient in the weight. Parameter differentiation gives

```
d_q R(q)=omega^(-1)R(q)^2,
d_q^r F(q,.)=r! omega^(-r) R(q)^r F(q,.), r>=1.               (34)
```

In the second identity all parameter derivatives have zero boundary
trace, which is why the Dirichlet resolvent applies. Polynomial
normal factors can be absorbed by reducing the weight coefficient.
These observations prove closure under every finite operation in
(33). They also give symbol bounds in `q` on each half-axis; each
resolvent or parameter derivative gains an inverse parameter power,
up to the displayed fixed normal derivative costs.

More explicitly, write every transformed expression as
`Ai(q) a(q,eta)+Ai'(q) b(q,eta)`, using the Airy ODE for higher
derivatives of `Ai`. The coefficients have polynomial symbol bounds
with the normal weight above. This form is preserved by (33),
parameter differentiation, and all `L_m`. The negative-axis Airy
phases are still just the two cubic phases used in section 3.
The same finite-part/nonstationary-tail argument therefore gives,
for each fixed `J,a,b`,

```
|d_sigma^a d_y^b S_j(sigma,y)| <= C(1+|sigma|)^P, 0<=y<=1,
|d_sigma^a d_y^b S_j(sigma,y)| <= C exp(-c_J y^(3/2)), y>=1,
                                              0<=j<=J.     (35)
```

These estimates concern the constructed coefficient fields. They do
not assert that an unweighted actual-current remainder has a stable
normal Cauchy extension.

The family constants in (33)–(35) are uniform: `kappa_0` lies in a
compact positive interval, and every fixed construction uses only
finitely many uniformly bounded curvature jets. The two tangencies
depend smoothly on incidence because the Gauss map is nonsingular.

## 6. Higher launch coefficients from this same field

For the purpose of matching on the **shadow** side, expand the full
incident envelope formally as `sum epsilon^j p_j(sigma,y)`.
Here `p_j` is a polynomial in `sigma,y` times (23), and
`p_j(sigma,0)=f_j(sigma)`. On `sigma>=1` each `p_j` and every
fixed derivative is square integrable in the normal variable.
Set

```
G_j=p_j+S_j.
```

The exact plane equation and (32) give

```
G_j|_(y=0)=0,
(d_sigma+z H_0)G_j
   =(2i)^(-1) sum_(m=1)^j L_m G_(j-m).                        (36)
```

For each finite `j` there is a polynomial in `sigma` with
normal profiles, denoted `W_j(sigma,y)`, such that

```
T_j=exp(-z E_1 sigma) W_j(sigma,y), E_1=c^2 a_1,
G_j=T_j+R_j,
||R_j||_2+||d_y R_j||_2+||d_sigma R_j||_2
       <= C(1+sigma)^P exp(-d_2 sigma), sigma>=2.             (37)
```

The same assertion holds after any fixed additional tangential
derivatives actually used, and with the wall normal trace. Every
profile in `W_j` has zero Dirichlet trace and a normal tail bounded
by a polynomial times `exp(-c_J y^(3/2))`.

Here is the complete recursive mechanism behind (37). Let `Pi` be
the orthogonal ground-state projection of `H_0`, and `Q=1-Pi`.
For `j=0`, section 4 proves it with
`W_0=Ai(cy-a_1)/Ai'(-a_1)^2`.
Suppose it holds below `j`. The right side of (36) is a sum of
`exp(-zE_1 sigma)` times a polynomial in `sigma` with decaying
normal profiles, plus a remainder `r_j` bounded by
`C(1+sigma)^P exp(-d_2 sigma)`, including its required derivatives.
Write its polynomial part as `F_j(sigma)`.

On the complementary subspace put `B=z(H_0-E_1)|_Q`. It is
invertible. A polynomial particular solution is the finite sum

```
Q W_j=sum_(r=0)^degree(F_j) (-1)^r B^(-r-1) Q F_j^(r).        (38)
```

On the ground state choose initially
`Pi W_j^part=integral_0^sigma Pi F_j(u)du`.
The remaining ground constant is fixed by the **constructed field**:

```
A_j=exp(zE_1 sigma_0) Pi(G_j-T_j^part)(sigma_0)
       +integral_(sigma_0)^infinity exp(zE_1 u) Pi r_j(u)du,
sigma_0=2.                                                  (39)
```

Add `A_j` to `Pi W_j`. The integral converges because `d_2>d_1`.
The remaining ground component is the tail of that integral; the
complementary component is estimated by Duhamel's formula and the
second spectral decay rate. A polynomial loss in `sigma` absorbs
the possible resonance at the second eigenvalue.

There is no assumption that inhomogeneous solutions belong to every
power of the Dirichlet operator domain. For the derivative and trace
claims in (37), differentiate (36) in `sigma`, use Duhamel on a
fixed positive time interval, and then use
`-v_yy+2kappa_0 y v=z^(-1)(F-v_sigma)` with its Dirichlet boundary
condition. Repeating this for finitely many time derivatives supplies
the required ordinary normal Sobolev estimates and wall traces.
The normal decay of the profiles in (38) follows by the weighted
ODE estimate outside a fixed compact interval and the spectral-gap
inverse on the compact part. Orthogonality removes the ground-state
obstruction at the resonant spectral parameter.

Thus (38)–(39) are finite transport equations and a specified launch
selection from the same Poisson field. They do not choose a new
phase, use the actual `U`, or read a current coefficient as an entire
normal profile.

## 7. Exact-metric construction on the logarithmic patch

Fix a requested error order `M>0` and a finite number of derivatives.
Let `kappa_min,kappa_max` be the uniform positive curvature bounds and
define

```
d_max=lambda kappa_max^(2/3),
gap_min=(sqrt(3)/4)(2 kappa_min)^(2/3)(a_2-a_1)>0,
lambda=(sqrt(3)/2)a_1/2^(1/3).
```

Choose a fixed `D` with

```
gap_min D>M+8,
B_D=2 d_max D+1,
(J+1)/3>M+B_D+8.                                             (40)
```

After the finite order `J` is fixed and its positive normal-decay
constant in (35), (37), (38) is known, choose fixed `H` sufficiently
large that every retained normal-cutoff cost is paid; for example,
after reducing that constant to a common `c_J>0`, require

```
c_J H^(3/2)>M+B_D+12.
```

All constants and orders precede the large-`K` limit. Any fixed power
of `logK` appearing subsequently is bounded by `K` once `K` exceeds
a threshold depending on that power. There is no frequency-dependent
number of equations or modes.

Set `Y_K=H(logK)^(2/3)`, `h_K=Y_K/N^2`. Take smooth real cutoffs
`chi=1` on `[0,1]`, `chi=0` on `[2,infinity)`, and `rho=1` near
zero, `rho=0` on `[2,infinity)`. The cutoff `rho` is constant near
zero, so its first derivative there is zero. Define the computed
boundary mismatch

```
g_J(s)=p_c(s,0)-E_g(s) sum_(j=0)^J epsilon^j f_j(s/epsilon),
B_J(s,t)=rho(Kt) g_J(s),
S_g=E_g chi(y/Y_K) sum_(j=0)^J epsilon^j S_j(sigma,y)-B_J(s,t),
G_g=p_c+S_g,
C_g=E_g chi(y/Y_K) sum_(j=0)^J epsilon^j T_j(sigma,y).          (41)
```

These functions are defined on `|s|<=2D logK/N`, with `C_g` used
on the positive overlap. They depend only on the original plane,
the local curvature jets, the finite Poisson equations (32), and
the transport/launch equations (38)–(39).

Both total fields in (41) have **exactly zero** physical Dirichlet
trace. `B_J` has zero wall normal derivative. This does not pretend
that the mismatch was zero before the lift.

The normal support of the constructed scattered part and the lift
is below `2h_K+2/K`. For any fixed positive `c_b,A_0`, this is
smaller than `b_K/2`, where `b_K=c_b A_0 logK/N`, for large `K`.
Thus the scattered top-cutoff commutator at the top of this collar
is identically zero. Its replacement near `h_K` has a quantified
cost, estimated below. This is an outgoing coefficient field with
a paid normal truncation, not the exact outgoing physical scattered
solution in the full exterior.

### Use of the exact action

Let `Gamma` be the minimum of both actual curvature actions, zero on
illumination, exactly as in TASK.md. On the local shadow patch, the
short action is the one issuing from `g` for all sufficiently large
`K`, uniformly in the compact family. The other path has a uniformly
positive action at `g`; positive curvature and the fixed compact
family give this separation. Consequently

```
N Gamma(s)=d_1 sigma+O(epsilon sigma^2), 0<=sigma<=2DlogK,
exp(N Gamma)<=K^B_D on the whole local patch.                 (42)
```

No weight is differentiated and no minimum is substituted for a
complex phase. In particular the frozen-action cancellation in (37)
remains valid up to a bounded factor in the **exact** weighted norm.

The local first-mode field can be written with the exact carrier

```
exp{iK(alpha.X(g)+s)+i omega a_1 2^(-1/3) N
                         integral_0^s kappa(u)^(2/3)du}.     (43)
```

Factoring (43) from (41) multiplies its profiles by the known ratio
of the frozen and exact carriers, which is `1+O(epsilon sigma^2)`
on this patch. It does not change the field, the source phase, or
any estimate. This is a *local jet transport construction*.
Extending it as a uniform finite transport expansion on a fixed
shadow arc is still a later task. That extension has not been
smuggled in by writing (43).

### Exact bulk residual and the lift

On `y<=2Y_K`, Taylor's formula applied to (20), (32), and (36)
leaves `epsilon^(J+1)` times finitely many polynomial factors in
`sigma,y`, and the fixed derivatives of the constructed coefficients.
The exact metric stays uniformly nonsingular there. Multiplication
by `N^4`, by the weight at most `K^B_D`, and by the square root of
the measure `K^(-1)d_sigma dy` gives, with a harmless logarithmic
factor, at most

```
C K^(4/3-1/2+B_D-(J+1)/3) (logK)^P.                          (44)
```

The same estimate works for `C_g`, using (36) for its polynomial
transport part. It is stronger than `O(K^(-M))` by (40).

Normal cutoff commutators have at most two physical normal
derivatives. Their coefficients cost powers no larger than `N^4`
times fixed powers of `Y_K` and its inverse, while their fields
have the factor `exp(-c_J Y_K^(3/2))=K^(-c_J H^(3/2))`.
For the scattered field include `K^B_D`; for the creeping field
the leading tangential action cancels in the weight. This pays
the entire normal cutoff defect by the choice of `H`.

For the boundary lift, direct differentiation and integration in
`0<t<2/K` give the sufficient bound

```
||exp(NGamma)P_K B_J||_2
 <= C [K^(3/2)||exp(NGamma)g_J||_(L2_s)
       +K^(-1/2)(||exp(NGamma)d_s g_J||_(L2_s)
                         +||exp(NGamma)d_s^2 g_J||_(L2_s))]. (45)
```

The derivatives of `g_J` include its original `K`-carrier, so they
are not counted as merely slow derivatives. The boundary Taylor
remainder gives

```
K^(-a)|d_s^a g_J|<=C epsilon^(J+1)(logK)^P, a=0,1,2,
```

and the interval length is `O(logK/N)`. Formula (45), (40), and
(42) pay the lift with reserve. It follows, for the constructed
fields, that

```
||exp(NGamma)P_K G_g||_(local collar)
 +||exp(NGamma)P_K C_g||_(overlap)=O(K^(-M)).                 (46)
```

This estimate uses the exact fact `P_K p_c=0`; no estimate of the
possibly large incident field in the illuminated complex collar
was substituted for that identity.

## 8. Full overlap mismatch and its exact commutator consumer

On `DlogK<=sigma<=2DlogK` the difference in (41) is exactly

```
G_g-C_g
 =chi E_g sum_(j=0)^J epsilon^j R_j
  +(1-chi)p_c
  +chi[p_c-E_g sum_(j=0)^J epsilon^j p_j]-B_J.                (47)
```

Each term has a separate quantitative estimate.

1. The first term is controlled on the *whole* normal half-line by
   (37), (42), and (31). After weighting its exponential factor is
   at most `K^(-gap_min D)`. The cutoff's normal derivative is
   polynomial and is paid with the reserve in (40).
2. In the second term `y>=Y_K`, while
   `alpha.nu(epsilon sigma)>=c epsilon sigma` on the overlap.
   Thus its modulus is at most `exp(-c sigma y)`. Its full weighted
   normal integral, including either physical first derivative,
   is smaller than every fixed inverse power of `K`, since
   `sigma Y_K>=c D H(logK)^(5/3)`. This treats the normal region
   from the active layer all the way to `b_K`.
3. The third term is a Taylor remainder only on the shadow side,
   where the incident field decays normally. Its derivatives are
   bounded by `epsilon^(J+1)(logK)^P exp(-c sigma y)` on the active
   range. Here `epsilon sigma^2 y` tends to zero, so Taylor's
   remainder for the exponent is uniform. The weight is paid by
   (40).
4. The lift term is already estimated in (45), and its value and
   first derivatives have smaller costs.

Together these estimates give the actual sufficient norm requested
by the architecture,

```
||exp(NGamma)(G_g-C_g)||_2
 +K^(-1)||exp(NGamma)grad_(s,t)(G_g-C_g)||_2
                               =O(K^(-M-2)).               (48)
```

This is a claim about the explicitly constructed coefficient fields
in (41), still at author/proof-attempt status. It is not a claim
that either field is the actual physical solution.

For a tangential gluing cutoff `h`, with
`|h_s|<=CN/logK` and `|h_ss|<=CN^2/(logK)^2`, the exact identity is

```
[P_K,h]v=-2A^(-2)h_s v_s-A^(-2)h_ss v+A^(-3)A_s h_s v.       (49)
```

For a general cutoff there are additionally

```
-omega^(-2)[2h_t v_t+(h_tt+A^(-1)A_t h_t)v].                 (50)
```

Equations (48)–(50) give the entire tangential commutator as
`O(K^(-M))`; for example its largest displayed first-derivative
cost is `K N K^(-M-2)/logK=K^(-M-2/3)/logK`.
The normal cutoff terms have already been included in (46).
Thus no weakening of (18) or omission of a gradient is required.

## 9. The unresolved actual higher-symbol identification and an exact ambiguity

The wall derivative of the constructed field, after a finite
boundary Taylor expansion of the exact plane derivative, is

```
omega^(-1)K^(-1)d_t G_g|_0
 =E_g N^(-1) sum_(j=0)^J epsilon^j Q_j^P(sigma)
   +O(N^(-1)epsilon^(J+1)(logK)^P),
Q_j^P(sigma)=omega^(-1)d_y G_j(sigma,0).                     (51)
```

The lift contributes zero to this trace. The formula and remainder
hold with each fixed tangential derivative, normalized by its
physical `K` power, and with the local action weight after increasing
`J` as in (40).

Separately expand the actual ER/DGS finite boundary-current sum at
`s=epsilon sigma`, keeping its original incident factor, and express
it relative to `E_g N^(-1)`. Denote its coefficients by
`Q_j^F(sigma)`. They are finite combinations of polynomial factors
and derivatives of the canonical Fock integral. The actual boundary
symbol theorem pays its remainder on this logarithmic patch once
the fixed truncation is sufficiently high. It does **not** by its
statement identify these coefficients with (51).

The exact missing finite-coefficient condition is

```
Q_j^P(sigma)=Q_j^F(sigma), 0<=j<=J,
including the finitely many sigma derivatives used.         (ID_J)
```

The principal instance `ID_0` is
verified by (26)–(27) and native `4a6b18fc73ef4082` at principal
glancing order. I do not assert `ID_J` for all `J` on the basis of
that check.

### Why the missing condition is real: an explicit family of free local launches

Fix an integer `r>=1` and a nonzero complex constant `a`. Start with

```
V_0(sigma,y)=exp(-zE_1 sigma) Ai(cy-a_1).
```

It has zero Dirichlet trace, decays normally, and solves `L_0V_0=0`.
Using the polynomial inverse formula (38) and integrating the
ground-state equation constructs, to any fixed order `Q`, functions
`V_j=exp(-zE_1 sigma)` times polynomial-in-`sigma` decaying profiles,
with zero Dirichlet trace, satisfying

```
L_0 V_j=-sum_(m=1)^j L_m V_(j-m).
```

Add

```
a epsilon^r E_g chi(y/Y_K) sum_(j=0)^Q epsilon^j V_j           (52)
```

to both the local total glancing field and the local creeping field;
equivalently add it to the scattered field while leaving the
incident plane unchanged. Choose `Q` high and the fixed normal
cutoff constant large. The same ledger (44)–(46) makes its exact
bulk defect `O(K^(-M))` for any prescribed `M`. On the illuminated
part of the logarithmic patch its backward growth is only a fixed
power `K^(2d_1D)`, which the finite order can pay. The normal
completion is still decaying before its paid cutoff. The difference
of the two fields is unchanged on the overlap, so (48) is unchanged.
Their physical Dirichlet data are unchanged, and their principal
glancing coefficient is unchanged because `r>=1`.

But the normalized wall current changes at its first affected order by

```
a omega^(-1)c Ai'(-a_1) N^(-r-1)
                 E_g exp(-zE_1 sigma).                      (53)
```

On a fixed nonempty bounded `sigma` interval this has wall `L^2_s`
norm a nonzero constant times `N^(-r-3/2)=K^(-r/3-1/2)`.
Hence it is not `O(K^(-M))` for `M>r/3+1/2`. The higher coefficient
in (19) has changed, while the local PDE/boundary/normal-outgoing
conditions, leading normalization, and the full commutator norm
remain satisfied to the prescribed accuracy.

This is an obstruction to **inferring (c) from (a), (b), normal
outgoingness, and the leading coefficient**. It is not a
counterexample to existence of the desired correctly selected fields,
nor to uniqueness of physical outgoing scattering. The added field
does not satisfy the required incoming selection in the full
illuminated direction. It is not claimed to be a second physical
solution for the same plane.

### A precise sufficient repair, preserving the same consumer

The formal selector in (32) rules out (52): the latter grows
exponentially as `sigma` tends to minus infinity and is not tempered
there. A precise route to `ID_J` is the following finite-coefficient
identification lemma:

> When the outgoing actual glancing parametrix underlying the ER/DGS
> boundary expansion is expressed in the coordinates (20) and
> expanded to any fixed order in `epsilon`, its scattered coefficient
> fields are tempered on the entire real `sigma` axis, select the
> decaying half-line Airy solution on the real Fourier axis, satisfy
> the recursive equations (32), and have the boundary data `-f_j`.
> Their wall normal derivatives are exactly the Taylor coefficients
> `Q_j^F` of that actual boundary expansion.

These are conditions on **finite coefficient fields**, not a
complex-normal remainder theorem for the actual physical field.
They have an exact uniqueness consequence. At order zero and then
successively, the difference from (33) has zero boundary value and
solves `(H-q/omega)u=0` on the real Fourier axis. This parameter
does not meet the positive real Dirichlet spectrum, so the decaying
solution is zero. Induction gives equality of all coefficient fields
and proves `ID_J`.

If this identification lemma is established, combine (51), the
actual ER/DGS remainder with sufficiently high fixed order, (40),
and `ID_J`. One obtains exactly

```
sum_(a=0)^2 K^(-a)
 ||exp(NGamma)d_s^a[omega^(-1)K^(-1)d_tG_g|_0-w_Fock,L]||_2
                                                    =O(K^(-M)), (54)
```

and the same assertion for further finitely many required derivatives.
Nothing about (48), (49), (50), the cutoff/lift costs, or the later
exact forcing consumer changes. Thus this is a quantified repair
with the **same complete error consumer**, not an unquantified
weakening of the proposed norm.

### Why I have not declared this identification already paid

The read Melrose–Taylor manuscript constructs a real-variable
Fourier–Airy Dirichlet operator. Its boundary input is `J^(-1)f`,
where `J` is an elliptic Fourier integral operator; its second Airy
amplitude has zero boundary trace. Proposition 7.1.9 and its proof
give smoothing errors in real variables. Section 7.3 identifies the
hyperbolic outgoing solution modulo smooth terms by energy estimates.
These are relevant positive mechanisms for proving the coefficient
identification, and not merely unrelated upper bounds.

But a correct transfer must track `J^(-1)`, the outgoing sign,
the time-frequency reduction to the Helmholtz plane, and the
rescaled finite jets. It must show that the resulting coefficient
fields satisfy the particular tempered/normal class in the boxed
lemma. The source's statement that a real-variable residual is
smooth is not itself that calculation. I have not carried out that
complete conjugation, and no cited native fact supplies it.
Treating it as automatic would recreate the unpaid source choice
exhibited by (52)–(53).

The alternative global truncated-density single-layer route does
select an outgoing normal extension, and on a logarithmic patch
its weight is only polynomial. It still needs explicit layer/trace
mapping bounds and this higher formal comparison, or a separate
local evolution comparison. It does not resolve (54) merely by
using the word 'outgoing', and it does not fix the known weighted
Dirichlet mismatch on a fixed deep-shadow arc. I did not promote
that alternative to a theorem.

## 10. Both tangencies, source covariance, and downstream scope

At each tangency use its own oriented coordinate with `X'(0)=alpha`,
its curvature jets in that orientation, and the original factor
`exp(iK alpha.X(g))`. A similarity `x=aRy+v` sends the frequency
to `aK`, incidence to `R^(-1)alpha`, and multiplies the physical
normalized current by `exp(iK alpha.v)`. The construction uses
these same transformations. There is no independent adjustment
of either launch phase. All family constants use compact bounds
on these parameters and finitely many curvature jets.

This local result does not choose one global shadow branch by the
minimum action. Both eventual branches must still be transported,
summed, and assembled periodically. Their common norm may use the
minimum action; their phases may not. No seam, complete-lap,
interference lower bound, real-phase Gram estimate, or signed
pressure theorem is claimed here.

The immediate recommended consumer is the finite-symbol
identification lemma in section 9, together with an independent
check of the forced-Poisson symbol closure in section 5. If those
author steps are accepted, (41), (46), (48), and (54) give the whole
local section 8 interface. Only then does the later global
transport/assembly problem begin. The polynomial inverse in
`de9202e8570e7519`, if eventually accepted, consumes a globally
assembled weighted residual; it is not a premise of this local
construction.

## 11. Sources, evidence levels, and work actually done

Verified native inputs consulted:

* `0cd40f0fda527b7d`: exact complex-normal operator, full outgoing
  layer and physical trace attachment. No shrinking-width constant
  is taken from its fixed-width estimates here.
* `4a6b18fc73ef4082`: exact leading physical Fock normalization,
  outgoing contour, actual boundary-symbol scope and logarithmic
  matching. Its special-body final statement is not recast as an
  all-family bulk theorem.
* `16c7be934476f547` and `51d952a7eaff5c6e` were recalled for context;
  neither their bounds nor a frequency-dependent margin are used
  to prove the local coefficient-field estimates.

External source scope:

* Melrose–Taylor, *Boundary Problems for Wave Equations With Grazing
  and Gliding Rays*, author manuscript, sections 1.5, 7.0–7.1 and
  7.3, especially Proposition 7.1.9. Fresh reading included its
  eikonal/transport and boundary-inverse formulas and the complete
  displayed proof of Proposition 7.1.9; section 7.3's justification
  was also read. This is not the separate published *Near peak
  scattering* Theorem 9.27. Public author source:
  https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf
  Saved once to `downloads/melrose-taylor-glide.pdf` and `.txt`.
* Dominguez–Graham–Smyshlyaev, *A hybrid numerical-asymptotic
  boundary integral method for high-frequency acoustic scattering*,
  Numer. Math. 106 (2007), 471–510, DOI 10.1007/s00211-007-0071-4.
  Fresh reading: section 5, Theorem 5.1, Remark 5.2, Corollary 5.3
  and its matching argument. It controls the actual boundary
  current, not the proposed complex-normal field remainder.
* Ecevit–Reitich, *Analysis of multiple scattering iterations for
  high-frequency scattering problems. I: the two-dimensional case*,
  Numer. Math. 114 (2009), 271–354, DOI 10.1007/s00211-009-0249-z.
  Fresh reading: Theorem 2.1, Corollary 2.1, Remark 2.1 and the
  normalization/symbol definitions cited in the accepted proof.
  Its normalized remainder exponent is
  `-1-min(2P/3,Q)+a/3`; it is not conflated with DGS's exponent or
  the 2006 preprint's stronger printed expression.
* NIST DLMF sections 9.2, 9.7, 9.9, current public pages, checked
  for the Airy equation, sectorial asymptotics, and zero convention.
  Here `a_n>0`, whereas DLMF's real zeros are denoted negatively.
  The resolvent/evolution arguments and error ledgers above are
  written arguments, not a numerical experiment.

The complete assigned 751-line architecture was read, as was the
two-path primary-source audit. Zayaev–Filippov's positive mechanisms
remain preserved at their original boundary-source scope. No
point-source-to-plane limit, derivative of an uncontrolled remainder,
or disputed printed curvature weight is imported. The Russian scans
were not newly reread in full this round, and this record does not
claim otherwise.

Retrieval included indexed GM/fact searches and one Matlas query for
an outgoing complex-normal glancing Poisson theorem. The Matlas
results were unrelated; no absence theorem is inferred. A narrow
public search for the separate *Near peak scattering* primary text
did not supply an additional primary proof used here. No broad
historical re-audit, mathematical computation, extra actor, native
verification, or external publication was performed.

## 12. Decision

**Route worth continuing: yes**, specifically at the finite outgoing
symbol-identification step, not at another derivation of the leading
Airy coefficient. The first-mode normal extraction now has an
explicit full-half-line mechanism and a finite exact-operator
residual construction. The exact free-launch family (52) explains
why the remaining actual-source selector must be proved rather
than inferred from local matching.

**Not established this round:** the full section 8(a)–(c) theorem,
an accepted new fact, a global shadow approximation, or the original
fixed-plane far-field uniqueness target. The source-identification
condition and the author-level status of the construction remain
visible for the main agent's next decision.
