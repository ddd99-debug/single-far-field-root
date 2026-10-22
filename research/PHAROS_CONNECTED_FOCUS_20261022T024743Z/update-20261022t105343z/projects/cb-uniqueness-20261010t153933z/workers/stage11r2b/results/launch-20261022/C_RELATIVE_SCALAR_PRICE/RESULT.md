# R2B33 result: a relative scalar price from a supplied strong collar

execution_backend: PHAROS. **AUTHOR_UNVERIFIED; no gate, no new fact.**

The bounded question has an affirmative complete author proof. For a
fixed analytic legal reference B with a fixed actual continuation
collar, the norm needed is the H¹ norm of U_D-U_B throughout that
entire two-sided collar. No D-resolvent bound is used once this norm
e is supplied.

The constant outward normal direction works. Put

    q=∂_N U_B,
    β=Im(conjugate(q)Λ_B^-q),
    p_q=k||F_(E_B^+q)||²/(16π²)>0.

The full moving-wall derivative at the reference is β, and its
complete physical-area integral is -p_q. Normal, pullback, incoming
DtN and area derivatives are all retained. For the actual nearby
field the uniform expansions are

    hat(δ_t)=tβ+O(e+t²),
    P_t=t²p_q+O(te+e²+t³).

For explicitly defined fixed c_*,t_0>0 and

    0<t≤t_0,          0≤e≤c_*t,

the squared scalar denominator is at least p_q²t²/(8 area(Σ)).
The exact A36 minimum-L² scalar solution therefore satisfies

    ||hat(σ_t)||_(fixed analytic radius)
           ≤C(e+t)^3/t²≤Ct.

The proof independently pays analytic regularity using the Helmholtz
equation on the full input collar and a primary local analytic-boundary
estimate with uniform moving-chart constants. It does not infer a
width from a finite smooth norm or from native 9c's finite shape scope.

The corrected target is the actual complete outgoing field

    Z_t=U_(B_t)-U_D-E_(B_t)^+(Q_tσ_t),

with exact scalar compatibility, a fixed positive inward real collar,
a fixed smaller complex tube, and its whole complex FF4. Its norm is
at most C[(e+t)+(e+t)^3/t²]. Taking t=e/c_* gives both scalar price
and target O(e). The contribution U_(B_t)-U_B is explicitly paid.

The limitation is quantified, not just stated. With
s=p_qβ/∫β², one has

    σ_t=t s+O(e+t²),
    Z_t=-t E_B^+[q(1+s)]+O(e+t²).

The leading target vanishes exactly when β is constant. In the
nonconstant case an actual e=o(t) sequence would have an order-t
corrected target, potentially larger than e. A second exact scalar
choice, the constant σ_t^c=P_t/∫δ_t, satisfies

    σ_t^c=-t+O(e+t²),
    ||E_(B_t)^+[-T_t-Q_tσ_t^c]||≤C(e+t²).

Its net actual parallel-wall displacement is t+σ_t^c=O(e+t²):
it largely undoes the preparatory move. Neither solution proves a
contraction of the physical residual.

The supplied strong input, inner inverse, actual physical realization,
high control norms, nonlinear remainder, next-step domain/width and
geometric safety budget remain independent obligations. The toroidal
seed's Q_m+E_m(h) still has no h² rate, and h=0 remains illegal.
The sphere countertest c9b870abbc056ca4 remains fully consistent.

This object merits an independent whole reading at its exact bounded
scope if main chooses. No successor, helper, gate, or coupled iteration
has been started.
