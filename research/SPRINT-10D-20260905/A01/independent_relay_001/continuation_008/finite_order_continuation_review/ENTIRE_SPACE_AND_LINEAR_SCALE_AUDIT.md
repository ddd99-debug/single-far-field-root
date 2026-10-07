# Independent complete audit of the entire-space countertests and linear scale

Reviewer: final_scope_audit, GPT-6 Astra/ultra, A-only continuation 008.
The complete frozen main proof, statement, source/scope note, source
binding, and separate linear diagnostic were read. Verdict: no
load-bearing mathematical gap found in these exact scoped statements.
This review does not assert a native verdict or a result about existence
of an exact solution manifold or the original fixed-plane obstacle Goal.
The exact final author bytes are in final_snapshots and FINAL_BINDING.json.

The principal proof is bound to f805692049984d3d3d4635e533c81d138aad5be5c4a0b205256d45ca397a2733;
the separate diagnostic is bound to 00511cea839e0ac03d6e4741a1580cf2fb4afb77b106d022ff043ad7e1e03530.
The carrying canonical first-order proof was previously read completely,
and its original two-boundary system was checked again for the nonzero-K
argument. The complete curved-incident proof was read first in this task.
The full Bessel-symbol proof supplying the normalized limits had already
been read independently. No earlier verification verdict replaces them.

## 1. All azimuthal orders and nonzero canonical velocities

On the complex bilinear quadric Q, the solid-harmonic addition polynomial
gives

    sum_m |Y_lm(theta)|^2=(2l+1)P_l(||theta||^2)/(4pi).

The conjugated argument is bar(theta), which still has bilinear square
one. Thus this is the usual addition identity with the correct complex
argument; it is not the false substitution P_l(1) at a complex point.
Also ||theta||^2>=|theta.theta|=1. The stated integral for P_l(u),
u>=1, gives P_l(u)<=(2u)^l. Its generating-function derivation is valid
first for small generating parameter, and coefficient comparison proves
the polynomial identity. Cauchy--Schwarz and the all-m A1 bound yield
a summable degree bound C(2l+1)(sqrt(2)A||theta||)^l/l!.
This proves normal convergence on Q and finite exponential type,
with every local holomorphic derivative by Cauchy's estimate. The
argument genuinely covers the entire degree space, not just fixed m.

If K_R vanished identically, smooth orthogonality of the complete m=2
expansion would force T_R,l Y_l=0 at every l>=2. The Hankel factors at
positive real radii are nonzero, hence all Y_l vanish. Substitution in
the exact original boundary system gives

    d_l(b)-bar(tau_l)d_l(a)=0,
    d_l(R)=(2l+1)(-i)^l j_l(R).

The common nonzero phase/normalization factor cancels, giving the
author's equation (2.1). The beta integral lower bound at b, upper
bound at a, and complete Hankel-ratio bound imply

    |bar(tau_l)j_l(a)|/j_l(b)
      <=2(a/b)^(2l+1) exp(b^2/(l+1)) ->0.

The denominator is positive for every sufficiently large l, so this is
a contradiction. This works for either R=a or R=b and uses the actual
infinite first-order solution, not a finite numerical nonzero entry.
The bounded-row estimate converts to A1 with enlarged geometric
constants. The fixed derivatives of P_l introduce only polynomial and
geometric factors, so both K_R and the displayed canonical f_R have
the stated finite exponential type. In particular the input direction
used below is genuinely the canonical one and is nonzero.

## 2. Additive radius: the complex pole belongs to the relevant continuation

Choose real t0 with K_R(t0)!=0. Such a point exists by the identity
theorem, and rational t0 can be selected if desired. On the curve

    theta(z)=((z+s0^2/z)/2,(z-s0^2/z)/(2i),t0), z in C*,

direct multiplication gives theta.theta=1, Psi=z and
Psi_minus=s0^2/z. Its circle |z|=s0 is the actual real latitude.
The canonical radius restricts to the Laurent polynomial

    rho(z)=R-epsilon(Kz+s0^2 bar(K)/z)/kappa_R.

Its zero equation has nonzero leading and constant coefficients, so
all its roots, including a possible repeated root, are finite points
of C*. For small real epsilon the radius on the whole real sphere is
strictly positive; consequently none of these zeros is on the real
latitude circle. This positivity leaves the pole argument intact.

At a zero of multiplicity m, the exact outgoing monopole
h0(w)=-i exp(iw)/w has a nonzero principal part of order m after
composition with rho. The vector rho(z)theta(z) is holomorphic there
and equals zero, so the entire incident composition is holomorphic
and cannot cancel it. The singular point is not at an omitted end of
the curve, and it does not rely on a choice of square-root branch.

If another holomorphic angular extension existed, its pullback to C*
would equal the displayed expression on the real latitude. Both
functions are holomorphic near that circle, which has accumulation
points in the domain. The one-variable identity theorem then gives
equality on C* minus the finite zero set, a connected domain. The
genuine pole contradicts holomorphy at the omitted zero. This proves
nonexistence of any global extension of the real trace, not merely a
pole in one arbitrarily selected continuation.

The h0 perturbation is outgoing and smooth on every real r>0 collar;
it has finite angular support and can be scaled arbitrarily small.
The resulting failure concerns an open product neighborhood that
contains both specified continuous directions independently. No
correlated exact-solution set is excluded. In particular the argument
does not prove that all possible fields satisfying a nonlinear zero
condition would retain an uncancelled pole.

## 3. Exponential radius: no finite growth order, with the correct input scope

For log radius, exp(epsilon f_R/R) is nowhere zero and holomorphic
on Q, so the monopole composition is holomorphic. On the same curve
write f_R=A z+B/z with A,B nonzero. For fixed epsilon!=0 choose the
large root of

    A z_x+B/z_x=(R/epsilon)(x-i pi/2).

The exact quadratic formula gives z_x=c_x/A+O(1/x). In particular
||theta(z_x)||=O(x), whereas the radius is exactly -iR exp(x).
Thus

    |h0(rho(theta(z_x)))|=R^(-1)exp(R exp(x)-x).

This exceeds C exp(A0(1+||theta||)^p) for every fixed finite positive
p and finite type A0. The conclusion follows from explicit points of
the complete composition; no coefficient asymptotic is substituted.

The canonical input is shown to have order at most one with some
sufficiently large finite type. It is not shown to belong to every
fixed smaller type or to a class of order below one. The final proof
and statement preserve this distinction. Finite-order entire classes
are closed under addition and subtraction after taking the larger
order/type. Therefore, at fixed shape, the traces of U0 and U0+lambda
h0 cannot both belong to their union. This justifies failure of a
finite-order target on an open product domain containing the specified
input direction; it makes no claim that each possible individual
entire incident has an uncancelled growth component. The all-growth
space O(Q) is explicitly not excluded in these coordinates.

## 4. The Banach zero-radius claim is an exact coefficient calculation

Multiplying exp(i epsilon t) by the geometric series of
(R+epsilon t)^(-1) gives exactly

    a_n=-i exp(iR)(-1)^n R^(-n-1)
                       sum_(j=0)^n (-iR)^j/j!.

The finite exponential sum converges to exp(-iR), of modulus one.
Its magnitude is eventually at least 1/2. Direct optimization in the
complex modulus gives

    ||t^n||_(A,p)=(n/(A p e))^(n/p).

Consequently the nth root of the coefficient norm tends to infinity,
for every fixed A>0 and every finite p>0. Multiplying the outgoing
field by epsilon merely shifts the coefficient index and leaves zero
radius. Every coefficient is still a polynomial. This is precisely
a failure of Banach-valued analyticity with those Taylor coefficients;
point evaluation is continuous in this norm, so it cannot be evaded
by assigning a different Banach-valued germ with the same real trace.
The direction here is explicitly f=t and is not passed off as the
canonical f_R used in the first two conclusions.

## 5. Independent derivation of all four linear interpolation scales

Write xi=a/b, D_l=(2l-1)!! and E_l=(2l+1)!!. The fixed-radius complete
normalized asymptotics give

    Delta_l=(b/a)^l/[a(2l+1)] (1+O(1/l)).

Substitution in the exact alpha,beta formulas, keeping D_l/E_l=
1/(2l+1), yields the four scales:

    |alpha|/E_l <= C[b^(-l)|F_b|+(a/b^2)^l|F_a|],
    |beta|D_l <= C[a^l|F_a|+(a^2/b)^l|F_b|].

For example the leading F_b term in alpha/E_l is b^(-l)F_b;
the F_a term carries the fixed prefactor a/b times (a/b^2)^l.
The two beta terms carry fixed prefactor a times a^l and
(a^2/b)^l, respectively. These prefactors are properly absorbed
into C. Multiplication by T^l gives exactly the author's four
seminorm rescalings. The finitely many nonzero low determinants and
the compatible l=1 choice contribute bounded finite-dimensional
terms, with constants allowed to depend on T.

If F_a,F_b decrease faster than every geometric sequence uniformly
in m, both alpha/E_l and beta D_l do so. Also beta/E_l=(beta D_l)/
(D_l E_l) has this property. This is sufficient for the regular
incident expansion to be holomorphic on all of C^3; unnormalized
alpha need not be merely geometric in this more general assertion.

Here is an explicit all-m justification for this last assertion.
On the real unit sphere each normalized solid harmonic has supremum
at most sqrt((2l+1)/(4pi)) by the addition formula. The real
polarization identity for its homogeneous polynomial bounds its
associated l-linear form by (l^l/l!) times that supremum on unit
vectors. Expanding H_lm(x+i y) and using l^l/l!<=exp(l) bounds it
on a complex ball by a polynomial in l times (C M)^l, uniformly
over every |m|<=l. The exact regular radial series has remaining
factor at most E_l^(-1) exp(M^2/[2(2l+3)]). The normalized
supergeometric estimate absorbs this geometric factor and the
2l+1 multiplicity. It proves normal convergence with all complex
derivatives, including at the complex null cone x.x=0, since the
regular formula is polynomial in x with no radial branch division.

## 6. The outgoing complex-radius estimate controls the complete finite sum

The finite h_l polynomial is exact by the initial h0,h1 and their
three-term recurrence. Dividing the term of degree m=l-p by the
absolute highest-degree term gives

    (2|rho|)^p/p! product_(j=0)^(p-1) (l-j)/(2l-j)
      <= |rho|^p/p!.

Every factor is at most 1/2. Summing all p=0,...,l, and using
|exp(i rho)|<=exp(|rho|), proves

    |h_l(rho)|<=exp(2M)D_l r0^(-l-1)
               for r0<=|rho|<=M.

This bound is for complex rho and the whole finite sum. It does not
reuse the positive-real Hankel-square identity outside its domain.
Multiplication by beta, the complex angular addition bound, and all-m
multiplicity costs only a geometric factor and a polynomial. The
normalized supergeometric estimate therefore proves normal convergence
on each compact subset of C* times Q. Cauchy estimates in local
product charts give all derivatives. This verifies the diagnostic's
linear continuity assertion with its actual domain.

## 7. Explicit analytic shell data that cannot come from an entire incident

For 0<eta<1, the generating function

    F_b(t)=(1-2eta t+eta^2)^(-1/2)-eta t

is real analytic near [-1,1]; its first real branch point is strictly
larger than one. Its P_l coefficient is eta^l except that the l=1
coefficient is zero. With F_a=0 every l=1 compatibility is therefore
satisfied. The exact interpolated shell field exists smoothly: for
r in [a,b], its regular term is bounded by a polynomial times
eta^l(r/b)^l, and its irregular term by a polynomial times
eta^l(a^2/(br))^l. Both are uniformly geometrically summable, with
the same property on a slightly enlarged shell and after every
fixed derivative. Thus no unproved solvability assertion hides in
this analytic example.

For large l in the P_l basis, alpha_l/E_l=(eta/b)^l(1+O(1/l))
is positive, and beta_l is real. If this field were entire incident
plus outgoing, each harmonic's independent j_l,y_l radial solutions
would force the incident coefficient to be alpha_l+i beta_l:
the outgoing coefficient is -i beta_l. This identity follows on
the shell by the nonzero radial Wronskian, and no choice of the
free finite l=1 coefficient changes the high-degree conclusion.

Choose any fixed real r>b/eta. The complete positive large-degree
lower bound j_l(r)>=r^l/(2E_l) implies

    |(alpha_l+i beta_l)j_l(r)|>=c(eta r/b)^l.

Passing to normalized Y_l0 changes only a polynomial factor. These
coefficients cannot even tend to zero, contradicting the L2 harmonic
coefficients of a continuous incident field on that fixed sphere.
The example therefore really excludes a global entire incident plus
outgoing decomposition, despite analytic and resonantly compatible
shell traces. It does not describe sound-soft zero boundaries of
an original same-data pair.

## 8. Scope and evidence

No additional numerical calculation was required for this appendix.
All arguments above are exact; no finite sampling establishes their
tails. The new 3366 Fraction checks elsewhere in this review concern
the finite-order proof's transcription and are not labeled as a
certificate for these function-space conclusions. The five source
hashes in this author packet were checked against the actual files.
The author reports no new numerical replay, consistently with the
bound artifacts. The main result, the separate linear diagnostic,
and the finite-order physical realizations are distinct statements.
None proves a nonlinear inverse in a Frechet scale, a convergent
solution family, or exact original fixed-plane equal far fields.
