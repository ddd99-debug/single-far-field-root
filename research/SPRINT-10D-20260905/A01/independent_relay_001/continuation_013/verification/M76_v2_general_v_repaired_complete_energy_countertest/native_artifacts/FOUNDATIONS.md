# Independent foundations for the full v2 verification

Run: 20260909T081842Z_9d286852dec5
RH_MODE: AUDIT_RH
Visibility: the supplied v2 packet only; prior reports are history, not premises.

These derivations justify the exact background facts used in all eight proof
sections. They are verifier arguments, not claims of formal proof. None depends
on a prior report, a search snippet, numerical agreement, or a model consensus.

## F1. Compact angular distributions, entire dependence, and differentiation

A distribution on the compact smooth manifold S² is a continuous complex-linear
functional on C∞(S²). Choose a finite chart cover with subordinate smooth cutoffs
and increasing seminorms p_m controlling all coordinate derivatives up to order
m of the localized functions. Continuity at zero supplies m and epsilon>0 with
p_m(f)<epsilon implying |g(f)|<1. Scaling gives |g(f)|<=C p_m(f).
This proves finite order directly from the definition.

The support is the complement of the largest open set on which the functional
vanishes. A function zero near the support is annihilated, by a finite partition
of unity on its compact support. In particular empty support implies g=0.

For complex z in a fixed compact set, expand exp(ik z·omega) in its power series.
Its angular derivatives through order m are dominated by constants times
(1+n)^m A^n/n!. The series and each such differentiated series therefore converge
uniformly. Applying the continuous functional termwise proves entire dependence
on z in C³. The same argument for parameter difference quotients justifies every
spatial and time derivative. Uniform bounds on compact sets justify derivatives
of the bounded-volume energy integral.

A fixed spatial derivative merely inserts a fixed smooth angular polynomial.
Multiplication by such a function preserves the same finite-order bound, with
a changed constant.

For the moving cutoff in the submitted proof, set L=1+kt. The localization
region is s>=a-2/L and the region where the cutoff equals one contains
{s>=a}. The exponential costs at most e² exp(-kat). A derivative split between
cutoff order j and exponential order ell has j+ell<=m and costs L^(j+ell),
so the final polynomial is L^m. This also covers distributions concentrated at
the cap edge and a=|v|. The constants can depend on fixed k, v and the bounded
spatial set; neither the time exponent a nor the order m is weakened.

## F2. Injectivity with the actual spherical spectrum

Let T on R³ be T(phi)=g(phi(k omega)). It is compactly supported on kS².
Every f in C∞(S²) is the restriction of a compactly supported smooth function:
on an annulus about radius k take phi(x)=eta(|x|)f(x/|x|), where eta=1 near k
and eta vanishes before radius zero. Consequently T=0 implies g=0.

Here is an independent proof of the needed compact-distribution Fourier
injectivity, fixing the sign convention. Let F_T(x)=T(exp(i x·xi)).
For epsilon>0 put
rho_epsilon(z)=(4 pi epsilon)^(-3/2) exp(-|z|²/(4 epsilon)).
The elementary one-dimensional Gaussian integral, applied in each coordinate,
gives
rho_epsilon(z)=(2 pi)^(-3) integral exp(-epsilon|x|²) exp(i x·z) dx.
For completeness the scalar Fourier Gaussian integral follows by differentiating
I(z)=integral exp(-epsilon x²)exp(ixz)dx, integrating x exp(-epsilon x²)
by parts, and obtaining I'(z)=-z I(z)/(2epsilon), with I(0)=sqrt(pi/epsilon).
The latter is obtained by squaring the integral and using polar coordinates.

A compact distribution of order m applied to the integrand above has at most
polynomial growth in x. The Gaussian makes all these derivative bounds
integrable, so the integral and T may be interchanged:
(T*rho_epsilon)(z)
=(2 pi)^(-3) integral exp(-epsilon|x|²)exp(ix·z) F_T(-x) dx.
If F_T=0, this convolution is zero for every epsilon.

For any compactly supported smooth phi, rho_epsilon*phi converges to phi with
every derivative uniformly on a compact neighborhood of supp T. This follows
by writing each derivative of the convolution as a Gaussian average of the
corresponding derivative of phi, splitting at a small displacement, and using
uniform continuity and the Gaussian tail bound. Hence
T(rho_epsilon*phi) -> T(phi). Fubini identifies the left side with the pairing
of T*rho_epsilon and phi, which is zero. Thus T=0.

Apply this to F_T(x)=W(x). Apply it again to exp(-kt s)g to prove W_t nonzero,
since that multiplier has a smooth reciprocal for any finite real t.
Apply it to sg when partial_v W=0, remembering the nonzero factor ik.
If s>=a>0 on supp g, a smooth function equal to 1/s near that support recovers
g from sg. There is no assumption that g is a measure.

## F3. Analytic continuation and positivity

An entire function on C³ restricted to R³ is real analytic. If it vanishes on
a real open ball, every real derivative at the center vanishes; these are its
complex Taylor coefficients up to factorials. The entire Taylor expansion
therefore vanishes. Equivalently, continuation along overlapping real balls
gives the same conclusion on connected R³.

For any nonempty open Omega, a continuous nonnegative function |W_t|² with
zero integral vanishes at every point of Omega: a nonzero value would give
a positive lower bound on a smaller ball. The previous paragraph and F2
therefore prove H(t)>0. The identical argument applies to partial_v W.
This does not require Omega to be connected.

## F4. Energy and Green identities with arbitrary real v

For any smooth complex Helmholtz field U and constant real v, the product rules
give
div Im(conjugate(U) grad U)=0,
div((x·v) Im(conjugate(U) grad U))=v·Im(conjugate(U) grad U),
div(v conjugate(U) partial_v U)=|partial_v U|²+conjugate(U)partial_v²U.
Integration on a bounded smooth domain yields (4) and (5), including their
signs and the coefficient 4. Applying the second Green identity to U and
(x·v)U, both with zero trace, yields integral conjugate(U)partial_v U=0
as a complex equality. Every boundary term contains a zero trace.
None of these identities assumes eigenvalue simplicity or |v|=1.

More generally the same second Green identity applied to two fields in the
same Dirichlet eigenspace gives integral conjugate(U)partial_v W=0.
Thus the compression is zero even in a multiple eigenspace, but that identity
says nothing about whether actual translations stay in the eigenspace.

## F5. Local distributional Helmholtz solutions are analytic

We give the regularity and analyticity argument used in the submitted
zero-extension proof, rather than accepting an unspecified elliptic theorem.

First, a distribution T harmonic in an open set of R^n is a smooth harmonic
function locally. Choose smooth radial unit-mass mollifiers rho_epsilon
supported in balls of radius epsilon. The convolutions h_epsilon=T*rho_epsilon
are smooth and harmonic where the balls stay inside the open set.

For a smooth harmonic function, its spherical mean is constant with radius:
differentiating the mean and using the divergence theorem gives a multiple of
the ball integral of its Laplacian, which is zero; the limit at radius zero is
the value at the center. Integrating these spherical means against any radial
unit-mass mollifier shows h*rho_delta=h where the averaging ball is allowed.

On a fixed smaller open set and for sufficiently small epsilon,delta, convolution
associativity and this mean-value property give
h_epsilon=(T*rho_epsilon)*rho_delta
         =(T*rho_delta)*rho_epsilon=h_delta.
As epsilon tends to zero these distributions converge to T, by the ordinary
smooth-test-function approximate-identity argument. Hence T equals one fixed
smooth harmonic representative locally. This proves the needed Weyl lemma,
also for complex distributions by taking real and imaginary parts.

Smooth harmonic functions in R^4 are real analytic. To see this with an explicit
kernel, take a ball of radius r centered at zero compactly inside the domain.
Its Laplace fundamental solution is Gamma(z)=-1/(4 pi² |z|²):
its Laplacian is zero off zero and its outward flux through a sphere is one,
which proves Delta Gamma=delta distributionally. For 0<|p|<r the Dirichlet
Green function in the variable q is
G(p,q)=Gamma(q-p)-(r/|p|)² Gamma(q-r²p/|p|²).
On |q|=r the two terms cancel. Green's identity, with a small ball about p
removed and then its radius sent to zero, gives
h(p)=integral_{|q|=r} (r²-|p|²)/(2 pi² r |q-p|^4) h(q) dS(q).
Differentiating the displayed G in the outward q direction gives exactly
this kernel; the formula at p=0 follows by continuity.
For |p|<r/4, write
|q-p|^(-4)=r^(-4)(1-2p·q/r²+|p|²/r²)^(-2).
The quantity after the 1 has absolute value at most 9/16 on the sphere.
Its convergent binomial power series is uniform for p on a smaller ball,
and the same expression extends holomorphically for small complex p.
Termwise integration gives a convergent power series in p. Balls centered
at any point show local real analyticity.

Now let (Delta_x+k²)U=0 distributionally in R³ locally, with real fixed k.
The distribution V(x,s)=exp(ks)U(x) on a product neighborhood satisfies
Delta_(x,s)V=exp(ks)(Delta_x U+k²U)=0.
The preceding harmonic argument makes V a smooth analytic function. Also
partial_s V=kV distributionally and hence classically. It follows that
V(x,s)=exp(ks)V(x,0), so the original distribution U is represented by
the analytic function V(x,0). This justifies both local regularity and
analyticity without any boundary-analyticity assumption.

For the local zero extension of the submitted proof, integration by parts
against compactly supported test functions gives the boundary terms
W partial_n phi-phi partial_n W. Both vanish on the chosen patch.
Thus the extension solves Helmholtz distributionally there, is analytic by
the preceding argument, and vanishes on an exterior open subset. Its Taylor
continuation vanishes across the patch and into the interior. F3 then applies
to the original entire W.

## F6. A second direct verification of the smooth-patch Cauchy argument

This also checks the implication without relying on distributional regularity.
Rotate coordinates and write the smooth boundary patch as x3=f(x1,x2).
Put U(y1,y2,q)=W(y1,y2,q+f(y1,y2)). Vanishing Dirichlet and normal traces
give U(y,0)=partial_q U(y,0)=0, since the whole gradient of W is zero there.
The transformed equation is
(1+|grad f|²) U_qq -2 sum_i f_i U_iq
 + Delta_y U -(Delta_y f)U_q+k²U=0.
All coefficients depend on y only. Differentiating j times in q shows that
if the traces of partial_q^j U and partial_q^(j+1) U vanish identically,
the trace of partial_q^(j+2) U also vanishes: all their tangential derivatives
vanish and 1+|grad f|²>0. Induction starts with j=0.
Every mixed derivative of U at the patch is therefore zero. Smooth change of
coordinates gives every derivative of W zero at a patch point. W itself is
analytic, so its Taylor series is zero locally and F3 completes the argument.
The flattened U need not be analytic; this proof never assumes it is.

The supporting-point geometry used to obtain the patch is also independent of
normalization: at a maximum of x·v, tangential derivatives imply v is parallel
to n; points just inside the domain select the outward sign. Consequently
n=v/|v| and v·n=|v|>0. Continuity gives the required open patch.

## F7. Multiplicity, trace, and the radial eigenfunctions

The series sin(k|x|)/(k|x|)=sum_n (-1)^n k^(2n)(x·x)^n/(2n+1)!
proves entire extension without any choice of a complex square root. In R³,
Delta (x·x)^n=2n(2n+1)(x·x)^(n-1); termwise application proves Helmholtz
also at the origin. Differentiating gives leading terms -(k²/3)x_j.
At kR=r1 the common radial derivative vanishes, so the three derivatives
have whole zero trace on the ball and are independent.

Smooth functions on the closed ball with zero trace belong to H_0^1:
cut them off within a boundary layer of thickness epsilon. Their values
are O(distance to boundary); the new gradient contribution stays bounded
in that layer and its L² integral tends to zero with the layer volume.
They are also in H², so these are genuine Dirichlet eigenfunctions.

Finite dimensionality, mentioned for comparison, does not imply invariance.
It can be justified without affecting the countertest: an orthonormal family
of Dirichlet eigenfunctions at fixed k² would have uniformly bounded H_0^1
norm, by Green's identity. Extend by zero into a fixed containing box.
Piecewise averages on a grid of side d form a finite-rank approximation
with L² error bounded by C d times the gradient norm. The estimate follows
by applying the one-dimensional fundamental theorem of calculus and
Cauchy–Schwarz on each coordinate line of a cube, and summing the coordinate
averaging errors. Thus the bounded family is precompact in L² as d tends to
zero, contradicting the separation sqrt(2) of an infinite orthonormal family.

If the phrase 'necessary multiple eigenvalue' refers to a hypothetical
whole-boundary strict-cap field, that assertion is also consistent. A complex
solution with real and imaginary parts dependent would be a complex constant
times a real-valued solution on Omega, hence everywhere by F3.
For the angular distribution define
g_star(f)=conjugate(g(conjugate(f(-omega)))).
Its transform is conjugate(W(x)) for real x and its support is the reflection
of supp g. A phase-real W would make g_star proportional to g by F2.
Their supports lie respectively in {s<=-a} and {s>=a}; these are disjoint
when a>0, so g must be zero. Therefore the real and imaginary parts of a
hypothetical whole-boundary field are independent Dirichlet eigenfunctions.
This argument is not needed to make the explicit test ball multiple, and
does not assert zero trace for either constructed test field.

## F8. Scope, normalization, and reproducibility

For L=|v|>0 and u=v/L, W_v,t=W_u,Lt and partial_v=L partial_u.
The initial second derivative and both factors of the boundary integral
scale by L². The exact exponential is unchanged:
exp(-2k(a/L)(Lt))=exp(-2kat).
The polynomial (1+kLt)^(2m) is bounded by
max(1,L)^(2m)(1+kt)^(2m).
The two repaired general-v lines are correct in every use throughout the proof.

All root arguments in the candidate use continuity, strict derivative signs,
and exact rational or pi endpoint inequalities. The executable audit checks
only rational identities and polynomial algebra; it does not replace any
of the distributional, analytic or geometric arguments above.
Read statement_checks.json in index order and run audit_exact.py with the
already installed interpreter specified in RESULT.md.

First unsupported implication in the submitted scoped proof: none found.
The first open arrow outside its scope remains:
whole-boundary zero trace plus strict-hemisphere spectrum => a contradiction
beyond the finite initial scalar identities. No solution of that arrow,
the original physical entire-extension gap, or a Lean formalization is claimed.

