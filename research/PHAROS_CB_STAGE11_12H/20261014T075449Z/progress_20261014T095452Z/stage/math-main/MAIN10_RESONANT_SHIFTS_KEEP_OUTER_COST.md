# MAIN10 — all resonant representatives retain the complete outer cost

2026-10-14. Main AUTHOR_UNVERIFIED, continuation of MAIN08--09 within
the SAME physical N question. No new assignment, call or fact. The
purpose is to check whether freely choosing shell resonant coefficients,
even depending on the regulator, can remove the original outer trace
cost. It does not prescribe such a change of the actual outgoing field.

Keep the original nested pair, entire shell eigenspace E, canonical
source f with F(E)=0, and actual inner-zero H¹ response v from N01.
Write t=Tr_+v. All rho,mu,r_e,V_e,E_e,P_e,Q and sigma are exactly those
in MAIN08--09. Those derivations remain unverified and are proved inputs
of this draft, not accepted predecessors. The intended necessary bound is

 liminf_(e->0) e inf_(z in E) E_e(v+z)
                         >= (pi/4)int_Gamma+ |r||t|².          (1)

No bound on the chosen coefficients z is imposed. They may depend on e.
The whole outer wall appears, with its actual source r. The right side
is not asserted positive for the canonical response, since t=0 remains
unproved and unrefuted. If it is nonzero, no resonant convention can
turn these energies into o(1/e).

## 1. Uniform coercivity on the ENTIRE shell space

For z in E, Q(z)=0 because both complete wall traces vanish. Hence

 E_e(z)=P_e(z)>=int mu|z|²/(rho²+1), 0<e<=1.          (2)

The fixed form on the right is positive definite on E. To see this
without a nonresonance hypothesis, mu cannot vanish on a nonempty open
set where U!=0: there J=0 would make the phase of U constant, so a
nonzero real phase of U would vanish on an open subset of its connected
own exterior. Interior unique continuation and its coefficient-one
oscillatory incident plane contradict that. This is the same actual
phase-independence argument supplied by the accepted inputs. Thus
{mu>0} meets every nonempty open subset where a nonzero shell mode is
nonzero. Any nonzero z in E is a smooth Helmholtz solution and is
nonzero on such an open subset; the integral in(2) is strictly positive.

By finite dimensionality of the FULL E, including all multiplicities,

                   E_e(z)>=c||z||_H¹(Omega)²         (3)

for a fixed c>0 and all e<=1. If E={0}, the later argument is immediate.
This does not assert a coercive Helmholtz form on the entire shell:
Q itself has zero eigenmodes, and has not been altered.

## 2. Any relevant regulator-dependent shift has controlled size

MAIN09 proves e E_e(v)=O(1). Consider any sequence e_l->0 and z_l in E
whose scaled energies e_l E_(e_l)(v+z_l) stay bounded. Sequences with
unbounded liminf already satisfy(1). By the gradient seminorm triangle,

 E_e(z)<=2E_e(v+z)+2E_e(v),

so(3) gives ||z_l||_H¹<=C e_l^(-1/2). Finite-dimensional smoothness
then gives ||z_l||_C¹(closed Omega)<=C2 e_l^(-1/2).
Every z_l still vanishes exactly on both walls. No bound independent
of e_l has been smuggled in, and no mode has been discarded.

Also, the complete canonical compatibility makes Q(v,z)=F(z)=0:
test Lv=-f against the entire zero-wall mode z. Thus Q(v+z)=Q(v)
for every z in E, and the exact source-return finite difference remains
unchanged. The energy bounds above did not require a favorable sign
for this constant Q(v).

## 3. A thin regular outer collar defeats cancellation by those shifts

Choose a smooth boundary cutoff gamma supported where |r|>0, with
0<=gamma<=1. In a sufficiently thin actual inward collar of this
compact support, use inward distance n. Uniformly there,

 c0 n<=rho<=C0 n, |grad rho|<=C0,
 |z(y,n)|<=C_E||z||_H¹ n, |grad z|<=C_E||z||_H¹.

The constants depend on the fixed patch and original finite E, never
on the regulator or selected z. Since

 r_e grad(z/r_e)=grad z-z grad log r_e,
 |grad log r_e|<=C n/(n²+e²),

the weighted quotient gradient of z has magnitude at most C||z||_H¹
throughout this collar. For a cutoff chi_delta with boundary value
gamma, support in 0<=n<delta and 0<=chi_delta<=1, this gives

 e int chi_delta² r_e²|grad(z_l/r_e)|²<=C3 delta.      (4)

No derivative of chi_delta is present in(4). It is just a weighted
integral of the original quotient gradient, so shrinking the collar
does not create a hidden cutoff-gradient charge in that estimate.

For the FIXED H¹ v, MAIN09 applied to chi_delta v and the product
rule imply

 lim e int chi_delta² r_e²|grad(v/r_e)|²
                   =(pi/4)int_Gamma+ gamma²|r||t|²=:M_gamma.  (5)

Indeed the additional squared product term is O(e)||v grad chi_delta||²,
and its cross term tends to0 by Cauchy--Schwarz and the fixed-v bound
e E_e(v)=O(1). Delta is held fixed during that limit. There are no
interior nodal sheets in this thin regular patch, since rho>=c0 n.

The triangle inequality for these local weighted gradient seminorms
now yields

 liminf sqrt(e_l E_(e_l)(v+z_l))
                         >=sqrt(M_gamma)-sqrt(C3 delta).

Let delta decrease to0 after taking liminf. Then increase gamma to1 on
{r!=0}; the missing set has zero |r| density, and the trace is L².
This proves(1). Equivalently choose approximate minimizers of the
nonnegative finite-dimensional quadratic form; the competitor z=0
supplies the bounded scaled energy required in step2. No compactness
of the unbounded coefficients themselves is claimed or needed.

## 4. Exact consequence and limit

If some choice of ALL resonant shell representatives had
E_e(v+z_e)=o(1/e), then int|r||t|²=0. Accepted2c98210dc59fde04 makes r
nonzero almost everywhere, so the original actual outer trace t=0.
Exterior Dirichlet uniqueness then yields nonradiation of the unchanged
actual outgoing response. This conclusion does not come from choosing
z_e: every such shell mode already has zero outer trace and has left
the ORIGINAL t fixed. Its associated global compact extension would
carry boundary sources and is not silently substituted for the outgoing
response.

No hypothesis in the original physical problem has yet supplied the
small-o estimate or evaluated t. The bound proves that the leading
whole-wall cost survives the full resonant freedom, including unbounded
regulator-dependent coefficients. It is a precise original-source
consumer/method limitation, not a new N producer, an opposite real
return estimate, or a general uniqueness proof. Interior nodal costs,
slower divergences and the entire finite source return remain.
