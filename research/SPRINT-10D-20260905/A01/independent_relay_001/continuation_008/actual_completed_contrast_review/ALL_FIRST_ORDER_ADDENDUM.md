# Independent audit of the all-first-order physical corollary

Reviewer: final_scope_audit, GPT-6 Astra/ultra.
The complete six-section corollary was read independently, together
with the complete M33 first-order proof, all-mode homogeneous-kernel
and robustness companion, full second-order range proof, and full
physical two-jet differentiability proof. No native verdict is a
mathematical premise. The exact final bytes are bound separately in
COROLLARY_BINDING.json; this addendum makes no mutation to its author.

Verdict: no load-bearing gap found in the stated local corollary.
It concerns the fixed interpolation (1-epsilon)U_0+epsilon exp(ix_z)
at the first two j1-zero balls, with arbitrary real first velocities
and C2 paths in every spatial Cm norm. It does not concern coefficient-
one plane incidence for small epsilon, arbitrary bases, or arbitrary
nondifferentiable continuations.

## 1. Real physical derivatives for arbitrary radial velocities

For rho_R C2 into every Cm, the radial collar transformation is C2
in each required coefficient norm and is a diffeomorphism for small
epsilon. Positivity, strict nesting, and connected exteriors follow
from the fixed a,b gap and the uniform C1 bound. The fixed exact outer
DtN operator has bounded H1/2-to-H-1/2 norm, nonpositive real form,
and strictly positive imaginary form on every nonzero trace. Adding
two mass units makes the base form coercive; compact mass subtraction
gives Fredholm index zero. Its imaginary part kills the outer trace
in the kernel, and zero Cauchy data plus connected-annulus continuation
kill the field. Thus its inverse exists without an extra cavity
nonresonance hypothesis.

The operator Neumann argument genuinely proves C2 material dependence
in H1. Smoothness and the stronger remainder topology follow by
subtracting the smooth Taylor coefficients in the variable-coefficient
equation: the remainder has zero material inner trace and forcing
o(epsilon^2) in each fixed Sobolev norm. Uniform local Dirichlet estimates
apply there. Near the unchanged outer sphere the remainder glues to
its outgoing solution, so ordinary interior estimates apply. The
argument does not try to evaluate a merely smooth outgoing formal
series inside a changing obstacle.

The Eulerian boundary equations have the correct half-second-derivative
convention g_R and the term -f_R^2/R, since j1''(R)=-2kappa_R/R.
They hold on the whole boundary, including both zeros of Psi. The
fixed radiation operator also proves that the second Eulerian
coefficient is purely outgoing; its incident part is zero because
the incident path is linear.

## 2. Far-field agreement really gives common first and second fields

The fixed-sphere Green formula is bounded from the scattered H1/2
trace to every observation-angle Cm norm: smooth compact kernels and
the bounded exact DtN map justify all derivatives. Therefore the
actual H1 expansion induces the required far-field expansion. Dividing
the assumed o(epsilon^2) difference successively by epsilon and
epsilon^2 forces both coefficient differences to vanish.

The outgoing spherical expansion, equivalently Rellich uniqueness,
gives equality of V_a,V_b and of Z_a,Z_b on r>b. Taking the inner
fields supplies common V,Z smooth on r>=a. Their values and radial
derivatives at b equal the outer fields by smooth limiting values
from r>b. This only uses a connected ordinary base exterior, not a
false assertion about connectedness of a general pair's common exterior.

The additive canonical normalization is recovered by W^+=W+U_0.
Substitution into the exact second boundary equation gives

    h_R=g_R-f_R-f_R^2/R.

The minus f_R is necessary for the interpolating incident derivative
p-U_0; its sign in the corollary is correct. No incident field has
been changed while claiming the same second-order equation.

## 3. All azimuthal modes and the unique homogeneous parameter

The full M33 tridiagonal inverse is an actual ell-infinity inverse:
its two finite 64-by-64 certified blocks have inverse norm below 1000,
and the analytic infinite difference has norm below 10^-200. These
give the Neumann inverse on the full sequence space. A rapidly
decreasing homogeneous Y has bounded parity tail sums S, and the
exact row differences give HS=0, so the paired m=0/2 kernel is zero.
This uses the complete mathematical certificate and tail proof,
not a prior local PASS.

The independently proved signs Im tau_0<0, Im tau_1=0, and Im tau_l>0
for every l>=2 eliminate all remaining higher modes by the real-phase
boundary pairing sum. Smooth traces justify its absolutely convergent
Parseval sum. The only potentially negative term l=0 is absent after
the m=0/2 pair is removed. At l=1 the m=-1 mode would need a phase
partner m=3 and is therefore absent. The remaining real multiple of
Psi is exactly c i h1(r)Psi for one common real c.

Applying this to W^+-W_p is legitimate: the incident plane cancels,
and both whole boundary quotients are real smooth functions. The
resulting velocity difference c y1(R)/kappa_R is first identified off
the poles and then at them by continuity. The proof does not divide
by Psi at its zeros. A single common outgoing field gives the same c
at the two radii, not two independently tunable parameters.

## 4. Exact high-degree invariance and direct necessity

The quadratic variation is precisely (4.6). Its terms linear in c
have azimuthal sectors 0,2; its quadratic term is a constant multiple
of Psi and belongs entirely to l=1,m=1. Hence every m=1 imaginary
coefficient with l>=2 is exactly unchanged. This is stronger than an
asymptotic invariance and applies to the entire function N. The
interpolation correction has real m=1 coefficients and does not
alter this conclusion.

The central necessary phase equations follow directly from the
common outgoing Z. Its inner coefficients z_l are rapidly decreasing
by smoothness. At the outer sphere they are tau_l z_l, and elimination
of Im z_l gives

    n_l=Im(tau_l) Re z_l.

The exact all-order Hankel bound on Im tau_l gives factorial power two
for n_l. Bounding |P_l'(t)| by l 3^l(1+|t|)^l and summing the absolute
series proves the global E2 bound. There is no inversion of the
resonant l=1 channel and no reliance on paired-block sufficiency.

By the exact invariance this N is the canonical N in the fully audited
actual contrast packet. Its proved nonzero sector asymptotic has
positive linear growth, incompatible with E2. Thus the contradiction
does apply to every first velocity in the stated physical class.
It does not follow from simply replacing canonical velocities in the
older equivalence theorem; the corollary explicitly supplies the
missing classification and invariance steps.

## 5. Independent simplification of one angular-symbol dependency

There is a direct exact alternative to differentiating the U_l(R)
localized density in R. The spherical recurrence gives, in the
nonzero large-l tail,

    y_l'(R)=y_(l-1)(R)-(l+1)y_l(R)/R,
    M_l:=mu_l+(l+1)/R
        =y_(l-1)(R)/y_l(R)
        =R/(2l-1) U_(l-1)(R)/U_l(R).

The complete M-symbol closure under a fixed shift, product, and
nonzero-limit inverse therefore proves M_l in M directly. It has
atom zero and first density R/2; fixed shifts preserve that first
density, so their difference has first density zero. All exceptional
finite modes are harmless finite polynomials. This independently
supplies the exact property used by both D double-tail arguments,
without adding any joint-R regularity assumption. It is a supplementary
proof of an existing dependency, not a required change to frozen bytes.
