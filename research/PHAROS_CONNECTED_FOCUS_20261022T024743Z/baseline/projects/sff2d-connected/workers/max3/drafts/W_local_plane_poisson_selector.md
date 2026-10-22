# Actual unit-plane selection of the finite glancing Poisson hierarchy

Author research record, max3, 2026-10-21/22. **UNVERIFIED. No fact submission.**

This answers the bounded question in TASK.md and section 8 of
`literature/notes/full_action_residual_architecture.md`. It does not assert
the original uniqueness theorem. The exact-action inverse in GM
`de9202e8570e7519` is not used anywhere in the construction below.

## 1. Full local theorem candidate and evidence status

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

The new section 9 supplies a direct actual-layer comparison for
**every finite coefficient**, on a larger logarithmic buffer with a
smaller target patch. The actual scattered field has a polynomial
fixed-collar norm. A negative distance weight in the small-weight
Dirichlet inverse suppresses its remote cutoff errors. This identifies
the constructed tempered Poisson hierarchy with the actual scattered
coefficients, including their finite wall derivatives. No smooth
real-variable remainder is rotated into the complex normal.

Here is the precise candidate theorem. Let the family consist of a
finite list of real-analytic strictly convex planar bodies with positive
curvature, and all their similarities with scale in a fixed compact
positive interval, arbitrary rotation and bounded translation. Let
alpha be any unit incidence direction. For every fixed accuracy M>0
and finite derivative order r>=2 there are fixed D,H, finite
Poisson/transport orders, and K_0, uniform in this family and alpha,
with the following properties for K>=K_0. At each tangency construct
G_g=p_c+S_g and C_g from (32),(38),(39),(41), using the coefficient-one
plane and geometry only. They have exactly zero physical Dirichlet
trace. The exact bulk defects of G_g on |s|<=2DlogK/N and C_g on
DlogK/N<=s<=2DlogK/N are O(K^(-M)) in the e^(N Gamma) weighted
L2 norm, including all normal cutoffs and the boundary lift. On the
entire overlap normal interval 0<t<b_K, where
b_K=c_b A_0 logK/N with fixed positive c_b,A_0, their difference
obeys (48), including both first physical derivatives. Their
normalized wall current agrees to O(K^(-M)) with the actual ER/DGS
finite boundary sum in (54), including every derivative through r
with its physical K^(-a) normalization. For every fixed finite J,
the coefficients satisfy ID_J. The current and both launch phases
retain the original unit-plane multiplier.

The proof below includes all internal Poisson and transport steps;
none of the preceding author's unverified lemmas is cited as a fact.
This is one coherent **UNVERIFIED candidate**, not an accepted theorem.
It is local to logarithmic tangency patches. Later global shadow
transport, periodic assembly, lower bounds and the original uniqueness
target are not conclusions of this candidate.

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

In equations for a field with nonzero boundary data, H and H_0
denote the differential expressions. Their Dirichlet realizations
are used only after removing the boundary lift, or on the total
zero-boundary field, in resolvents and semigroups. In particular
the scattered S_j is not asserted to belong to the Dirichlet
operator domain.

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
 =E_g N^(-1)c W exp(-ix^3/3) Psi(-x).                          (27)
```

Since `x=delta sigma`, `x^3/3=kappa_0^2 sigma^3/6`.
Consequently (27), when written relative to the incident phase (23),
has precisely `b_00(0)=c W=-2i/(a_0 b_r)` and
`b_r=1/c=(r/2)^(1/3)`, `r=1/kappa_0`.
This agrees with native `4a6b18fc73ef4082` and retains the original
factor `exp(iK alpha.X(g))`. The minus sign in (27) corrects a
display error in the preserved predecessor manuscript: by definition
`Psi(-x)=exp(ix^3/3) integral exp(iqx)/A_F(q)dq`. The current is
therefore the original incident phase times `cW Psi(-x)`, as
required. Higher actual coefficients are identified in section 9.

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
For real `q`, the coercive argument in section 3 gives weighted
resolvent bounds with polynomial parameter losses. In particular,
parameter differentiation gives

```
d_q R(q)=omega^(-1)R(q)^2,
d_q^r F(q,.)=r! omega^(-r) R(q)^r F(q,.), r>=1.               (34)
```

In the second identity parameter derivatives have zero boundary
trace. With Q=(1+q^2)^(1/2), the same energy estimate gives
`||R(q)||_(2->2)<=C Q^(-1)` and hence
`||partial_q^a R(q)||_(2->2)<=C_a Q^(-a-1)`.
A boundary lift of width Q^(-1/2) has L2 size O(Q^(-1/4))
and residual O(Q^(3/4)); its Dirichlet correction gives
`||F(q,.)||_2<=C Q^(-1/4)`. Formula (34) gives the corresponding
q-derivative bounds, and the scalar ODE gives polynomial bounds
for any required fixed normal derivatives. These explicit bounds
make the real-frequency operations legitimate tempered-distribution
multipliers. To avoid leaving higher closure implicit,
here is a separate time-domain construction proving all estimates
actually used. Work in the unnormalized normal coordinate y, with
`H_0=-partial_y^2+2kappa_0 y`, Dirichlet at zero, and
`z=-i omega/2`. Put `rho(y)=Ai(cy)/Ai(0)`. As a differential
expression `H_0 rho=0`, but rho has boundary value one and is not
an element of the Dirichlet operator domain. For j>=1 set

```
F_j^S=(2i)^(-1) sum_(m=1)^j L_m S_(j-m),
R_j^S=F_j^S+f_j' rho,
S_j(sigma)=-f_j(sigma)rho
       +integral_0^infinity exp(-z tau H_0)R_j^S(sigma-tau)dtau. (34a)
```

For j=0 use the same formula with `F_0^S=0`. The ground-state
lower bound makes the integral converge in L2 whenever the input
has polynomial tangential growth. Its zero-boundary integral term
is in `Dom H_0`: differentiating the source in sigma and integrating
by parts in tau gives
`zH_0 V=R_j^S-partial_sigma V`. This also proves its boundary
trace and equation, without taking an unjustified trace under the
tau integral. Repetition handles every fixed sigma derivative.

To retain a normal exponential weight, take
`Phi_c(y)=c_*[(1+y)^(3/2)-1]` with c_*>0 small. On a smooth
zero-boundary test function the real part of the form of
`z e^(Phi_c)H_0 e^(-Phi_c)` is bounded below by

```
(Re z)[||v'||_2^2+2kappa_0||sqrt(y)v||_2^2-||Phi_c'v||_2^2]
       -2|Im z| ||v'||_2 ||Phi_c'v||_2.
```

Since `|Phi_c'|^2<=C c_*^2(1+y)`, the ground-state inequality
and Cauchy--Schwarz absorb the last two terms for small fixed c_*.
The bound is at least a positive multiple of the H_0 quadratic
form, hence at least `c_0||v||_2^2`, uniformly in the curvature
interval. The imaginary part is bounded by the same form. The
closed sectorial form therefore generates a semigroup bounded by
`C exp(-c_0 tau)` on this weighted L2 space. One may first use
truncated smooth weights, whose derivative bounds are the same,
and pass to the limit; uniqueness of the unweighted evolution
identifies it with the semigroup in (34a).

Each L_m has finite polynomial coefficients in sigma,y and
finite derivatives. Induction in j, reducing the positive c_*
when polynomial normal weights are inserted, makes R_j^S and
all its fixed derivatives polynomially bounded in sigma in a
weighted L2 space. Formula (34a) gives the same bound for S_j
and its sigma derivatives. The equation and the one-dimensional
weighted elliptic estimate give all ordinary normal derivatives.
Explicitly, for a zero-boundary v, `H_0v=g` controls both v''
and yv in L2. Apply this to y^m v, using
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v`, and then
differentiate the equation in y. Iteration controls every finite
normal moment and derivative; the terms from Phi_c are absorbed
after reducing c_* once more. The nonzero boundary term
`-f_j rho` is explicit and has the same estimates. Local
one-dimensional Sobolev bounds then give, for fixed J,a,b,

```
|d_sigma^a d_y^b S_j(sigma,y)| <= C(1+|sigma|)^P, 0<=y<=1,
|d_sigma^a d_y^b S_j(sigma,y)|
             <= C(1+|sigma|)^P exp(-c_J y^(3/2)), y>=1,
                                              0<=j<=J.     (35)
```

This slightly weaker normal estimate than the predecessor's displayed
(35) is sufficient for every logarithmic cutoff cost; it avoids
claiming uniformity in all sigma that the proof does not need.
It supplies tempered L2_y-valued functions on the entire real
sigma axis. Taking their Fourier transforms in (32), subtracting
the prescribed boundary lift and using the real-frequency Dirichlet
resolvent proves (33). Thus the time-domain construction and the
outgoing-resolvent definition are the same hierarchy. For uniqueness,
the difference at its first nonzero order has zero boundary data;
each H_0 eigenprojection solves v_n'+zE_n v_n=0. Its only
polynomially bounded entire-real solution is zero, because
Re(zE_n)>0. Completeness removes the difference. The j=0
formula therefore also agrees with the explicit field (24).
No actual-current remainder is extended by a normal Cauchy problem.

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

The stronger induction estimate used below is, for each fixed finite
triple of nonnegative integers v,b,a,

```
||(1+y)^v d_y^b d_sigma^a R_j(sigma,.)||_2
          <=C(1+sigma)^P exp(-d_2 sigma), sigma>=2.          (37a)
```

Constants and polynomial powers depend on that finite triple and j.
This is a normal moment bound, not a pointwise Airy-tail claim for
the complete higher-mode remainder.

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

The induction retains, in addition, every fixed polynomial normal
moment and every fixed ordinary normal derivative of R_j with the
same exponential rate and a finite polynomial loss in sigma. Here
are the regularity details needed for applying L_m to a remainder.
First differentiate its Duhamel and ground-tail formulas in sigma;
all fixed time derivatives have the asserted L2 rate, because
their forcing derivatives have it and the initial section is smooth.
For a zero-boundary v, integration by parts in ||H_0v||_2^2 gives
`||v''||_2+||yv||_2<=C||H_0v||_2`. Apply the equation
`H_0v=z^(-1)(F-v_sigma)` first to v, then to y^m v. The commutator
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v` allows induction
in m, simultaneously for the finite time derivatives needed at the
next step. Interpolation controls the intermediate first derivatives.
Differentiating this scalar equation in y gives higher ordinary
normal derivatives. Since F and its required moments/derivatives
have the same exponential rate, each estimate preserves that rate.
The one-dimensional trace inequality gives the wall derivatives.
This argument does not assert that an inhomogeneous solution lies
in every power of the Dirichlet operator domain; nonzero forcing
traces would generally prevent that assertion.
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

## 9. Actual-source selection by a localized fixed-collar comparison

This supplies a direct-layer alternative to conjugating the MT boundary
inverse. We prove an approximation to the **actual scattered field**
first. Finite coefficient identification is a consequence, not a
premise. Only a fixed-collar small-weight inverse is used.

### 9.1. Actual outgoing layer and its polynomial norm

Choose a fixed sufficiently small b>0 uniformly over the family.
On the periodic cylinder C_b={(s,t): 0<t<b} use the exact P_K of
section 2 and real measure ds dt. The actual scattered layer is

~~~
s_c(s,t)=- integral_boundary(B)
  (i/4)H_0^(1)(K sqrt((X(s)+omega t nu(s)-X(v))^2)) q(v)dv,
q=partial_nu U,  U=exp(iK alpha.x)+s_ext.                     (55)
~~~

The square root has positive imaginary part. Native
0cd40f0fda527b7d, proof section 3, attaches this layer to the
physical scattered solution and its one-sided traces. Native
51d952a7eaff5c6e, conclusion (2), gives ||q||_2<=CK. For clarity,
the parts of this attachment needed here are as follows. With
v=X(s)-X(v'), convexity gives v.nu(s)>=0, and

~~~
Im[(v+omega t nu(s))^2]=sqrt(3)(t v.nu(s)+t^2/2)>0.
~~~

On any fixed closed positive normal interval the square root has
uniformly positive imaginary part. The outgoing Hankel expansion
and its fixed derivatives, integrated against the complete source,
give C_r K^(m_r)exp(-cK) bounds there. The layer satisfies
P_K s_c=0, has bottom trace -p(s,0), and
omega^(-1)partial_t s_c|_0=partial_nu s_ext. The one-sided
trace assertion is the analytic-root factorization and Cauchy
integral argument in the cited native proof. It is used at fixed K,
not as a frequency-uniform Cauchy extension of boundary errors.
The actual layer is used only for comparison; it never defines
the proposed fields (41).

Let theta(t) equal one for t<=b/3 and zero for t>=2b/3, and put
W_K=theta s_c. Its bottom trace is -p, its top trace is zero, and
P_K W_K=[P_K,theta]s_c is exponentially small with each fixed
derivative. We shall use the loose bounds

~~~
||W_K||_(H^(r+2)(C_b)) <= C_r K^(3r+4),  r=0,1,... .        (56)
~~~

Here is the full mapping argument needed both for (56) and for
the comparison. For zero-Dirichlet periodic u, integration gives

~~~
B(u,u)= integral A(P_Ku) conjugate(u)
      = integral [omega^(-2)A|u_t|^2+A^(-1)|u_s|^2-K^2A|u|^2],
-Im B(u,u)=(sqrt(3)/2) integral [(1+kappa t)|u_t|^2
                  +kappa t|A|^(-2)|u_s|^2+K^2 kappa t|u|^2]. (57)
~~~

Splitting the normal interval at t=K^(-2/3), using u(0)=0
on the first part, gives
||u_t||_2^2+K^2 kappa_min ||sqrt(t)u||_2^2
>=cK^(4/3)||u||_2^2. Taking imaginary and then real parts of
(57) yields

~~~
||u||_2<=CK^(-4/3)||P_Ku||_2,
||u_t||_2<=CK^(-2/3)||P_Ku||_2,
||u_s||_2<=CK^(-1/3)||P_Ku||_2,
||u||_H2<=CK^(2/3)||P_Ku||_2.                               (58)
~~~

Existence is included: the form (i+cK^(-2/3))B is coercive
for small fixed c>0. Its negative mass and normal terms are
absorbed by (57) and the scale inequality; its remaining
tangential term is positive. Lax--Milgram gives the inverse.
For the H2 bound, multiplication of the principal divergence
form by exp(i*pi/3) makes both principal coefficients uniformly
accretive. Fixed-collar Dirichlet elliptic regularity gives
||u||_H2<=C(||P_Ku||_2+(1+K^2)||u||_2).

Let phi=phi_K(s) be real, smooth, periodic, and satisfy

~~~
|phi'|<=gamma N, |phi''|<=C gamma N^2,
|partial_s^l phi|<=C_l gamma N^l, l>=1.                     (59)
~~~

The exact conjugation formula is

~~~
e^phi P_K e^(-phi)=P_K+B_phi,
B_phi=2A^(-2)phi' partial_s
       +A^(-1)partial_s(A^(-1)phi')-A^(-2)(phi')^2.          (60)
~~~

By (58), ||B_phi P_K^(-1)||_(2->2)<=C gamma+o(1).
Choose gamma>0 small, then K large, to make this at most 1/2.
The sign and maximum size of phi do not enter this bound.
Neumann inversion and (58) give the conjugated H2 bound.
For every fixed integer r>=0 the following looser bound suffices:

~~~
||e^phi u||_(H^(r+2))
 <= C_r K^(2r+2)||e^phi P_Ku||_(H^r).                       (61)
~~~

To check derivatives, write the conjugated operator as
P^0-K^2+b_1 partial_s+b_0, with P^0 the fixed elliptic
principal operator. Its coefficients obey
||b_1||_(C^l)<=C_l N^(l+1) and
||b_0||_(C^l)<=C_l N^(l+2). Apply the usual H^(r+2)
Dirichlet estimate for P^0. For r>=1 all lower terms contain
at most H^(r+1) norms, bounded at the preceding induction step.
A term with l differentiated coefficients has a power at most
N^(l+2) and a norm of order at most r-l+1; K^(2r+2)
exceeds each resulting power. The base case is the H2 Neumann
bound. This proves (61). The tangential variable is periodic
and there are no corners. No uniform-in-r estimate is asserted.

To obtain (56), lift the bottom trace by
ell_K=-rho(Kt)p(s,0), with rho supported in [0,2] and rho(0)=1.
Then ||P_K ell_K||_H^r<=C_rK^(r+2). Apply (61) with phi=0
to W_K-ell_K. This derives the actual polynomial bound from
the complete outgoing source rather than assuming it from
the word "outgoing."

### 9.2. A larger logarithmic buffer identifies the actual field

Fix a wall derivative order r>=2 and final accuracy M>0.
Let D_0 be the constant D in sections 7--8, increased as needed
for their overlap estimates. The target patch is
I_0={|s|<=2D_0 logK/N}; set B_0=2d_max D_0+1, so
e^(N Gamma)<=K^B_0 there. Choose a second fixed D_1>2D_0.
Construct (41) on |s|<=2D_1 logK/N. No creeping matching is
demanded on this enlarged illuminated buffer.

Let zeta_K be one for |s|<=D_1 logK/N, zero for
|s|>=2D_1 logK/N, and a fixed rescaled smooth cutoff between.
Its l-th derivative is bounded by C_l(N/logK)^l. For large K
its support is inside one chart. Let S_app be (41)'s scattered
field with finite order J and normal-cutoff constant H. The
exact lift is retained:

~~~
S_app(s,0)=-p(s,0),
S_app(s,t)=0 for t>=2H N^(-2)(logK)^(2/3)+2/K.              (62)
~~~

On this larger interval, Taylor's formula for the exact
operator and (32)--(35) give, for each fixed r,

~~~
||P_K S_app||_H^r
 <= C K^(r+2)(logK)^P
       [K^(-(J+1)/3)+K^(-c_J H^(3/2))],
||S_app||_(H^(r+2)) <= C K^(r+3)(logK)^P.                  (63)
~~~

The norms are over this interval times (0,b). The first
bound includes the boundary lift and every normal-cutoff
commutator. Each physical derivative costs at most K, and
the second-order operator at most K^2. The finite coefficients
have polynomial tangential growth and normal exponential
decay. Thus the K exponent in the second bound is independent
of J,D_1; only constants, logarithmic powers and the threshold
depend on these fixed choices. The full incident plane is
never Taylor-expanded in the illuminated complex bulk. Only
its modulus-one boundary value is expanded in the lift.

Take the periodic distance from a 2/N enlargement of I_0 and
smooth it with a nonnegative kernel supported within 1/N.
Call the result d_K. It vanishes on I_0; its first derivative
is at most one and its l-th derivative is O(N^(l-1)).
Set phi=-gamma N d_K. It satisfies (59), is nonpositive,
and is zero on I_0. On the support of derivatives of zeta_K,

~~~
e^phi<=C K^(-gamma(D_1-2D_0)).                              (64)
~~~

This distance is a localization weight, not the physical
curvature action and not a choice between propagation phases.

Define E_K=zeta_K(W_K-S_app), extended periodically by zero.
Both its bottom and top traces vanish exactly. Its forcing is

~~~
P_K E_K=zeta_K([P_K,theta]s_c-P_K S_app)
             +[P_K,zeta_K](W_K-S_app).                    (65)
~~~

Use (56),(63),(64), the exact commutator (49), and their
derivatives through order r. Derivatives of the weight cost
fixed powers of N. Once all choices are fixed, each fixed
logarithmic power is bounded by K. A deliberately oversized
common exponent C_r=6r+10, independent of J,D_0,D_1,H, gives

~~~
||e^phi P_K E_K||_H^r <= C K^C_r [K^(-(J+1)/3)
       +K^(-c_J H^(3/2))+K^(-gamma(D_1-2D_0))+exp(-cK)].    (66)
~~~

For instance the actual cutoff term uses the H^(r+1) norm
bounded by (56), at most K^(r+2) for differentiated cutoffs,
and K^r for differentiated weight; the product is at most
K^(5r+6). The approximate-field term has a smaller power.
The last term is supported at fixed positive normal distance,
where the exact layer controls every derivative directly.

Set L=M+B_0+2r+2+C_r+6. Choose, in this order,

~~~
gamma(D_1-2D_0)>L,
(J+1)/3>L and all finite-order requirements of section 7,
c_J H^(3/2)>L and all normal-tail requirements of sections 7--8.
~~~

These choices are acyclic. The power C_r does not depend on
the later choices J,H. Then (61),(66), and phi=0 on I_0 give

~~~
||s_c-S_app||_(H^(r+2)(I_0 x (0,b/3)))
                                      <=C K^(-M-B_0-5).   (67)
~~~

This is the actual source comparison. It uses no ER/DGS
coefficient, unknown launch constant, time-frequency limit,
or rotation of a smooth parametrix remainder. The exact layer
has already put the actual solution on the required contour.

### 9.3. Wall derivatives and all finite coefficients

The fixed-cylinder trace inequality gives
||partial_s^a partial_t E_K|_0||_2<=C||E_K||_H^(r+2)
for a<=r. Apply it globally to e^phi E_K, which equals E_K
with all derivatives on I_0. Since the physical action is at
most K^B_0, (67) yields

~~~
sum_(a=0)^r K^(-a)
 ||e^(N Gamma)partial_s^a[
 omega^(-1)K^(-1)partial_t(p_c+S_app)|_0-w_actual]||_2
                                                    =O(K^(-M)), (68)
w_actual=K^(-1)partial_nu U.
~~~

All carrier derivatives are included, at cost K rather than N.

The bulk comparison also identifies the finite rescaled
scattered coefficients. On any fixed compact set of real sigma
and y>=0, remove E_g and set s=epsilon sigma, t=epsilon^2 y.
Use (67) with sufficiently high r,M, Sobolev embedding and the
chain rule. Every finite carrier/rescaling power is absorbed.
The normal cutoff is one there for large K. A lift at
truncation order J has size epsilon^(J+1) and its b-th scaled
normal derivative costs at most epsilon^(-b). Taking J larger
than the desired coefficient and derivative orders makes it
invisible at those orders. Thus

~~~
E_g^(-1)s_c(epsilon sigma,epsilon^2 y)
                    ~sum_(j>=0)epsilon^j S_j(sigma,y)      (69)
~~~

means every fixed finite expansion with every fixed finite
derivative on compact sets. These are precisely (32)--(33)'s
coefficients. They satisfy the same boundary loads and forced
equations, are tempered on the entire real tangential axis,
and select the decaying real-frequency normal solution.
This is a conclusion for scattered coefficients. The total
incident-plus-scattered field is not placed in L2 on the
illuminated normal half-line.

Here is uniqueness in that class. Subtract two hierarchies and
induct on j. The first difference V has zero boundary trace
and L_0V=0. It is tempered in sigma with values in L2_y; the
normal regularity in (35) allows the equation to be tested on
each eigenfunction. Each coefficient solves
v_n'+zE_n v_n=0, hence v_n=C_n exp(-zE_n sigma).
Its positive decay rate makes a nonzero such function
non-tempered at minus infinity. All C_n vanish, and completeness
gives V=0. In Fourier language q/omega misses the positive
Dirichlet spectrum, and the polynomial resolvent bounds of
section 5 permit multiplication of tempered distributions.
This supplies the growth-class part of real-frequency
uniqueness, not just a pointwise ODE argument.

Put G_j=p_j+S_j and Q_j^P=omega^(-1)partial_y G_j(sigma,0).
Expanding the exact plane at the wall, (69) implies

~~~
epsilon^(-1)E_g^(-1)w_actual ~sum_(j>=0)epsilon^j Q_j^P.
~~~

Separately expand the actual finite ER/DGS boundary sum at
s=epsilon sigma and call its coefficients Q_j^F. Its
arbitrary fixed-order real-wall remainder, with all fixed
derivatives, and the smooth coefficient Taylor expansions give
a second expansion of the same actual quantity on every compact
sigma interval. Power asymptotic expansions have unique
coefficients: subtract, divide by the first unremoved power,
and let epsilon tend to zero. Inductively,

~~~
Q_j^P=Q_j^F on R for every fixed j>=0,                       (ID_J)
~~~

including all finite derivatives. Arbitrary compact intervals
cover R. No uniform all-sigma expansion at finite K is being
asserted; the coefficient functions are globally defined and
are identified on each compact set.

Finally use the actual ER09/DGS remainder to a sufficiently
high fixed order. Relative to the incident factor it has
bounds C K^(-T+a/3) for arbitrarily large fixed T. Restore
the incident factor and multiply the a-th derivative by
K^(-a); the bound is then C K^(-T). Take T>M+B_0+2.
Combining with (68) proves exactly

~~~
sum_(a=0)^r K^(-a)
 ||e^(N Gamma)partial_s^a[
 omega^(-1)K^(-1)partial_t G_g|_0-w_Fock,L]||_2
                                                    =O(K^(-M)). (54)
~~~

No uncontrolled remainder is differentiated. Equations
(48)--(50) remain the complete overlap and commutator consumer.

### 9.4. The old free launch fails the new buffer bound

The earlier local ambiguity remains valid in its stated scope.
For an integer r_*>0 one can add to G_g and C_g a corrected
homogeneous field whose leading term is

~~~
a epsilon^(r_*)E_g exp(-zE_1 sigma)Ai(cy-a_1), a!=0.         (70)
~~~

It preserves the old local homogeneous boundary condition,
normal decay and overlap difference, while changing the
normalized wall current by
a omega^(-1)c Ai'(-a_1)epsilon^(r_*+1)E_g exp(-zE_1 sigma).
On a fixed sigma interval its wall L2 norm is a nonzero
constant times K^(-r_*/3-1/2).

The new proof additionally uses (63)'s polynomial bound on an
arbitrarily enlarged illuminated buffer, with a K exponent
independent of buffer width. At sigma=-D_1 logK, (70) is
K^(-r_*/3+d_1D_1). Choose the small inverse slope gamma below
the uniform positive minimum of d_1. Its backward exponential
then overcomes the distance attenuation in (64). Its cutoff
commutator cannot be made small by increasing D_1 as in (66).
Thus (70) fails the precise added hypothesis, where actual
polynomial source control and the tempered hierarchy enter.

### 9.5. Source and remainder ledger for this alternative

* The actual source is the complete layer (55) for the original
  coefficient-one plane. Its fixed positive normal cutoff has
  error O(K^m exp(-cK)), with every finite derivative.
* Metric and boundary Taylor errors have the factor
  K^(-(J+1)/3), with their physical derivative costs in (63).
  Finite J follows the target, derivative order and buffer.
* The normal cutoff has factor K^(-c_J H^(3/2)); its derivatives
  appear in (63),(66). The incident normal complement is still
  treated by (47), not removed.
* The tangential cutoff is paid by (64)--(66) against the actual
  polynomial norm. It is not declared smoothing.
* The ER/DGS remainder stays on the real wall in (54), after
  actual source attachment has already been proved.
* No MT smoothing kernel, almost-analytic extension in physical
  normal position, three-dimensional Kirchhoff theorem, or
  time-cutoff Fourier limit is used as a premise. The relevant
  positive MT mechanisms retain their narrower source scope.

Therefore (69) gives the finite-class identification, and
(54) together with (41),(46),(48) gives the full local section
8(a)--(c) candidate. This is an **unverified author proof**,
awaiting independent audit and the authorized gate.

## 10. Both tangencies, source covariance, and scope

At each tangency use its oriented coordinate X'(0)=alpha, its
curvature jets in that orientation, and exp(iK alpha.X(g)).
A similarity x=aRy+v sends frequency to aK and incidence to
R^(-1)alpha, and multiplies the normalized physical current
by exp(iK alpha.v). The construction and the comparison use
these exact transformations. Neither launch phase is adjusted.
All family constants depend on compact similarity bounds and
finitely many curvature derivatives.

This theorem candidate concerns the two local logarithmic
patches. It does not select one global shadow branch by minimum
action. Eventual global transport must retain both phases,
their sum, complete laps and the periodic seam. No interference
lower bound, real-phase Gram estimate or signed-pressure
conclusion is claimed here. The exact-action candidate
de9202e8570e7519 is not used.

The immediate consumer is the **whole local theorem** in section 1:
(41),(46),(48),(54), and the finite coefficient identity ID_J,
with all mapping bounds in section 9. Independent audit must
check this coherent candidate, including the strengthened
forced-Poisson argument in section 5. The manuscript itself
does not supply verifier acceptance.

## 11. Source, reading and modification ledger

Native premises used at their stated family and source scope:

* 51d952a7eaff5c6e, conclusion (2): the full actual current has
  ||q||_2<=CK uniformly for the finite analytic convex family.
* 0cd40f0fda527b7d, proof sections 1--3: the exact complex-normal
  operator, actual outgoing Hankel layer, physical traces and
  fixed-collar mapping mechanism. Section 9 rederives the
  needed small-weight inverse and adds every fixed Sobolev
  order and the negative-distance localization. No shrinking-
  width constants are imported.
* 4a6b18fc73ef4082, proof section 2: the exact leading physical
  normalization and actual ER/DGS boundary-symbol scope. Its
  special-body conclusions are not recast as a general bulk
  result. Higher identities are newly proved internally here.
* 16c7be934476f547 was recalled for context only. Its fixed eta
  action bound, and any eta depending on K, are not used.

The external boundary input used in section 9 has this complete
form, in the present conventions. For the coefficient-one plane
scattering by a smooth strictly convex planar body with positive
curvature, let V=K^(-1)exp(-iK alpha.X)partial_nu U. On fixed
tangency neighborhoods, with smooth incidence-dependent
coefficients and a smooth real Z positive in illumination,
negative in shadow, with simple tangency zeros,

~~~
V ~ sum_(l,m>=0) K^(-1/3-2l/3-m)
                     b_lm(alpha,s)Psi^(l)(K^(1/3)Z(alpha,s)).
~~~

For every fixed T and finitely many derivatives a, some finite
truncation has remainder |partial_s^a R|<=C K^(-T+a/3).
The canonical function is exactly the outgoing Airy contour
defined in section 3. The constants are uniform over the fixed
reference bodies and incidence; similarities are treated by
the exact covariance in section 10. This is a real-boundary
current theorem, with no normal remainder asserted.

Sources and actual reading this continuation:

1. Dominguez--Graham--Smyshlyaev, A hybrid numerical-asymptotic
   boundary integral method for high-frequency acoustic
   scattering, Numer. Math. 106 (2007), 471--510,
   DOI 10.1007/s00211-007-0071-4, Theorem 5.1, Remark 5.2,
   Corollary 5.3. The saved formal statement, Airy contour,
   derivative symbol meaning and corollary were reread. Its
   normalized exponent is -min(2(L+1)/3,M+1)+a/3.
2. Ecevit--Reitich, Analysis of multiple scattering iterations
   for high-frequency scattering problems. I: the two-dimensional
   case, Numer. Math. 114 (2009), 271--354,
   DOI 10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1,
   Remark 2.1. Those saved passages were reread. Its normalized
   exponent is -1-min(2P/3,Q)+a/3. This is not the stronger
   printed ER06 preprint exponent. The full incidence convention
   was also checked in the native proofs.
3. Melrose--Taylor, Boundary Problems for Wave Equations With
   Grazing and Gliding Rays, 241-page author manuscript,
   https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf .
   Read sections 7.0--7.1, the statement and identification
   argument of 7.3, and selected source and boundary-inverse
   formulas in 7.5. Proposition 7.1.9 constructs E=L J^-1
   with a Fourier--Airy bulk numerator, elliptic boundary FIO
   J, zero-boundary second Airy amplitude, and real-variable
   smoothing residual. Proposition 7.3.2 identifies it with
   the causal wave solution modulo smooth terms. These are
   positive mechanisms, but are not premises of section 9.
4. Michael Taylor, Diffraction Effects in the Scattering of
   Waves, revised 26-page author typescript,
   https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf .
   Fresh reading: section 1's bulk formula and boundary inverse,
   section 5's (5.7)--(5.10), Lemmas 5.1--5.2 and the transition
   to Theorem 5.3. Lemma 5.1 sends the plane phase under J^-1
   to a cubic phase with classical amplitude; the surrounding
   stationary example explicitly uses three dimensions.
   No three-dimensional stationary theorem or unproved
   time-cutoff-to-Helmholtz estimate is imported here.
5. NIST DLMF 9.2, 9.7, 9.9 supply Airy ODE, sectorial asymptotics
   and zero conventions; DLMF 10.17 supplies the outgoing
   Hankel sector asymptotics used in the native layer proof.
   The predecessor checked these public pages. This continuation
   uses the same formulas and rederives the spectral, coercive
   and semigroup arguments written above. No new numerical
   experiment is a premise.
6. Hewett, arXiv:1404.6370v2, and the helper's sign warning
   were read through the frozen-input audit only this round.
   Its full PDF was not newly read and no result from it is
   used as a black box.

The 404-line bulk-Poisson primary-input audit and frozen Airy
Poisson plan audit were read as advisory source/scope records.
The completed independent audit
literature/notes/local_poisson_complete_attempt_audit.md became
available during this continuation and was read in full, with
the initially truncated middle reread separately. Its SHA256 is
e60213f20e718ca4c2566b0d98c0a445456eb6d262f3fe80ffaaf361062f6201.
It independently finds the (27) sign error and the missing normal-
moment induction already repaired here, requests the nonzero-
boundary versus Dirichlet-domain distinction and explicit real-
frequency bounds, and leaves ID_J for this continuation. Those
points are incorporated above. It audits the old 1014-line file,
not this new actual-layer proof, and supplies no verifier acceptance.
The prior 1014-line manuscript was read in full and retained
unchanged. The 751-line architecture was fully read in the
preceding round; this continuation reread its complete section
8 consumer. R009/R017 and C093--C095 retain their full original
source/phase/feedback meaning; they are not re-proved or
transferred dimensionally here. No ZF Russian scan was newly
read or relied upon for a plane-wave limiting argument.

The Matlas query about outgoing glancing Poisson coefficients
returned unrelated theorems. A narrow web search checked MT
and the revised author lecture; it did not supply the full
Near peak primary proof. These outcomes do not establish
absence of a theorem from the literature.

Changes from the preserved predecessor:

* Added the actual-layer comparison, arbitrary fixed derivative
  mapping bounds, buffer order ledger, actual coefficient-class
  identity and full equation (54) proof in section 9.
* Replaced the implicit higher forced-symbol closure with (34a)
  and its weighted semigroup proof. The normal bound (35)
  now allows a polynomial tangential factor, which is sufficient
  for every displayed logarithmic-patch consumer.
* Expanded the full-normal weighted-moment and ordinary-derivative
  induction for (37), without a false all-powers domain claim.
* Corrected the sign in (27): exp(-ix^3/3)Psi(-x).
  The old leading normalization discussion intended this phase;
  the preserved displayed plus sign was wrong.
* Retained the exact metric, action, lifts, normal complement,
  derivative commutators and original phases. No requested
  wall or bulk norm was weakened.

No fact_submit, mathematical computation, extra actor, Goal,
model/account change, external publication or global shadow
construction was performed.

## 12. Decision

**Route worth continuing: yes**, at independent audit of this
whole local candidate. The specific ID_J source-selector gap
now has a written direct-layer proof, including the norm that
excludes the free-launch family. No mathematical gap is being
silently replaced by outgoingness or smoothing terminology.

The candidate is **unverified**. The next required step is
independent review of the entire proof and, only when allocated
by main, its native gate. The later global two-path transport,
periodic assembly and complete weighted forcing consumer remain
separate. The general smooth connected fixed-plane far-field
uniqueness theorem remains open.
