Run_id: 20260909T040544Z_23dff32adc85. Statement: # Exact countertests of the stated spherical single-image reflection lemma

This is a bounded author-side mathematical check of Lemmas 2.1--2.2 in
Hu--Liu, WIAS preprint 1952 (2014), in the exact downloaded version bound
by the manifest. It is not a fresh native verification, a full paper
review, or a result about the original fixed-plane inverse problem.

1. Let k,R>0, y in R^3 with Y=|y|>R, and y*=R^2 y/Y^2. There exists
   an outgoing exterior Dirichlet Green field u with

       (Delta+k^2)u=-delta_y in {|x|>R},   u=0 on {|x|=R}.

   No analytic continuation of this actual field across the sphere
   can satisfy, on the entire ball as a distribution,

       (Delta+k^2)u=C delta_(y*)

   for any complex constant C. Thus the complete conclusion (including
   Equation 2.2) of the source's Lemma 2.1 fails already in dimension 3.
   Correcting its image coefficient alone does not repair this conclusion.

2. For the negative Kelvin extension

       v_tilde(x)=-(R/|x|)^(N-2) v(R^2 x/|x|^2)

   of a harmonic field with Delta v=-delta_y, the image Dirac coefficient
   is (|y*|/R)^(N-2), not (R/|y*|)^(N+2). This follows from the full
   inversion Jacobian and supplies an independent exact normalization
   countertest of the source's Equation 2.6.

3. In dimension 3, let v be the actual harmonic exterior ball Green
   function. If a continuous kernel K is smooth near s=Y and satisfies
   the source's diagonal identity

       K(Y,Y)=-k^2(Y^2-R^2)/(4Y),

   then for some fixed r>Y near Y the Volterra expression

       v(r,theta)+integral_R^r K(r,s)v(s,theta) ds

   has the nonzero logarithmic angular singularity

       K(r,Y)/(2pi) log(1/angle(theta,y/Y))+O(1).

   Consequently point-source singularities cannot be transported by
   this Volterra formula while silently discarding the radial ray.

The full source proof and Remark 2.1 were read and the relevant original
pages visually checked. For finite y, the printed lemma excludes only
y*. Its annular construction also leaves the origin untreated when the
outer radius tends to infinity. The countertests do not identify the
minimal singular set of the actual Helmholtz Green continuation, do not
disprove every weaker reflection theorem, and do not assess the paper's
other uniqueness conclusions.
. Proof:
# Complete mathematical check: spherical point-source reflection

## 1. Source scope and the exact claim under test

The primary source is Guanghui Hu and Xiaodong Liu, *Unique determination
of balls and polyhedral scatterers with a single point source wave*,
WIAS preprint 1952, submitted May 13, 2014. The entire proofs of
Lemmas 2.1 and 2.2 and all of Remark 2.1, printed pp. 4--6, were read;
the following ball application, pp. 7--8, was also read. Original
printed pp. 4--6 were rendered and visually checked. [Primary PDF](https://www.wias-berlin.de/preprint/1952/wias_preprints_1952.pdf).

Lemma 2.1 prescribes the exterior source -delta_y and zero spherical
Dirichlet data; it does not assume radiation. It asserts an analytic
extension throughout the ball except at y*=R^2 y/|y|^2, with interior
source (R/|y*|)^(N+2) delta_(y*). No finite-y exclusion of the origin
or a radial segment is included. Remark 2.1(ii) mentions an excluded
center only in the plane-wave limit |y| to infinity. The following
tests address precisely this combined extension and distribution claim.

The PDF and extracted text remain in this private runtime directory.
No other cited paper is imported as a reflection premise. This is an
independent derivation from the stated equations, not a claim about
author intent or a survey of later versions or corrections.

## 2. An actual outgoing exterior Dirichlet point-source field exists

Work in R^3 and fix arbitrary k,R>0, Y=|y|>R. Put

    Phi_k(x-z)=exp(ik|x-z|)/(4pi|x-z|),
    (Delta+k^2)Phi_k(.-z)=-delta_z.                       (2.1)

The distribution normalization follows by integrating the outward
normal derivative on a small sphere: Phi_k=1/(4pi r)+O(1), so its
Laplacian has mass -1; away from its center the radial equation is
homogeneous. Phi_k is outgoing.

For clarity, an exact full-series construction avoids any reliance on
the reflection lemma for existence. Write h_l=h_l^(1), let j_l and
y_l be the real spherical Bessel and Neumann functions, and put
t=(x/|x|) dot (y/Y). Define

    s(r,t)=-ik/(4pi) sum_(l>=0) (2l+1)
             j_l(kR) h_l(kY) h_l(kr)/h_l(kR) P_l(t),
    u(x)=Phi_k(x-y)+s(x).                                (2.2)

There is no real-positive denominator zero. The Wronskian
j_l(z)y_l'(z)-j_l'(z)y_l(z)=1/z^2 prohibits simultaneous real zeros
of j_l and y_l, whereas h_l=j_l+i y_l. The spherical normalizations
and Wronskian are given in [DLMF 10.47](https://dlmf.nist.gov/10.47)
and [DLMF 10.50](https://dlmf.nist.gov/10.50).

For fixed positive arguments, the large-degree estimates are

    j_l(z)=z^l/(2l+1)!! (1+O(1/l)),
    h_l(z)=-i (2l-1)!!/z^(l+1) (1+O(1/l)).              (2.3)

They follow from the half-integer definitions and the large-order
Bessel formulas [DLMF 10.19.1--2](https://dlmf.nist.gov/10.19#i).
The estimates and finite derivatives are locally uniform for positive
z in a compact interval; this also follows directly from the Bessel
power series and recurrence formulas. In (2.2) they imply that, for
any compact radial interval with lower endpoint r_min>R^2/Y, the
l-th summand and each fixed finite radial or angular derivative are
bounded by

    C_m (1+l)^(C_m) [R^2/(Y r_min)]^l.                 (2.4)

For angular derivatives one may use the finite-degree polynomial
derivative bounds for P_l on [-1,1], or rotation derivatives of
spherical harmonics. Thus all these series converge uniformly. The
sum s is a smooth Helmholtz solution on r>R^2/Y, including an open
collar across r=R; analytic elliptic regularity makes it real analytic.
Its behavior at the exterior source y is regular.

Combining the cosine and sine addition formulas
[DLMF 10.60.1--2](https://dlmf.nist.gov/10.60#i) gives, for r<Y,

    Phi_k(x-y)=ik/(4pi) sum_(l>=0)(2l+1)
                         j_l(kr)h_l(kY)P_l(t).          (2.5)

At r=R, (2.2) and (2.5) cancel term by term with the uniform
convergence (2.4). Consequently u=0 on the entire sphere, and its
only exterior source is the prescribed -delta_y.

Here is also a convergence-safe radiation check. Each finite partial
sum for s is outgoing. Fix a sphere r=L>R. Both Dirichlet and normal
traces of these sums converge in every C^m norm on that sphere by
(2.4). Each sum equals its Green layer representation outside this
sphere, using Phi_k. Passing to the trace limit in that compact
surface integral agrees with (2.2) on every compact exterior set.
The limiting integral is outgoing and satisfies
s=O(1/r) and (partial_r-ik)s=O(1/r^2), uniformly in angle, from the
explicit kernel and its source-normal derivative. This proves that
u is a genuine outgoing exterior Dirichlet Green field. The standard
exterior uniqueness theorem would also identify it as the physical
point-source scattering solution; uniqueness is not needed to
construct the countertest.

## 3. A whole-ball single-Dirac extension is impossible for every C

Let lambda=R/Y in (0,1), and y*=lambda^2 y. Suppose the actual field
u from Section 2 had an analytic continuation across the sphere into
the ball away from y*, and that this continuation, as a distribution
on the entire ball, satisfied

    (Delta+k^2)u=C delta_(y*)                            (3.1)

for some constant C in C. The assertion includes no additional
distribution supported at the origin, on a line, or on the sphere.
This is exactly the whole-ball domain and Dirac right-hand side of
the printed Equation 2.2, interpreted in their usual distributional
meaning. It is not a removability or growth assumption added to that
equation. An alleged extension not defining a distribution at y*
would not satisfy that equation in the first place. After subtraction
in (3.3), any distributional singularity at y* or the origin is removed
by the homogeneous elliptic equation itself. No bound on the extension
near those points is being inferred just from radiation at infinity.

An analytic continuation has matching values and normal derivatives
on the sphere. Patching the interior distribution with the original
exterior field therefore gives a distribution u_tilde on all of R^3
with

    (Delta+k^2)u_tilde=-delta_y+C delta_(y*).             (3.2)

There is no interface delta or derivative of delta, since its two
Cauchy traces match. Subtract the explicit outgoing solution of the
same source equation:

    w=u_tilde-[Phi_k(.-y)-C Phi_k(.-y*)].                (3.3)

Then (Delta+k^2)w=0 on all of R^3 in distributions. Elliptic
regularity makes w smooth and analytic, and outside a large ball it
is outgoing with (partial_r-ik)w=O(1/r^2).

For completeness, the vanishing of such a whole-space w can be
proved without assuming a reflection principle or an interior
nonresonance condition. Its coefficient against a spherical harmonic
of degree l is a regular radial solution, hence A_lm j_l(kr).
The singular Neumann radial solution is excluded by regularity at
the origin. The fixed-degree large-r formula is

    j_l(kr)=sin(kr-l pi/2)/(kr)+O(r^-2).

It follows that

    (partial_r-ik)[A_lm j_l(kr)]
       =A_lm exp[-i(kr-l pi/2)]/r+O(r^-2).

Projecting the radiation estimate onto this harmonic forces A_lm=0.
All harmonic coefficients vanish and w=0. This is the elementary
whole-space outgoing uniqueness argument; the fixed-degree
asymptotics are [DLMF 10.52(ii)](https://dlmf.nist.gov/10.52#ii).

Thus (3.3) implies the exact identity

    u_tilde=Phi_k(.-y)-C Phi_k(.-y*).                    (3.4)

For |x|=R, let d_x=|x-y|. Elementary expansion of squares gives

    |x-y*|=lambda d_x.                                  (3.5)

The zero boundary condition in (3.4) would therefore require

    C=lambda exp[ik(1-lambda)d_x]                       (3.6)

for every point of the sphere. As x varies, d_x takes every value
in the nondegenerate interval [Y-R,Y+R]. The right side of (3.6)
has nonzero derivative with respect to d_x because k>0 and
lambda<1. It cannot be constant. This contradiction excludes (3.1)
for every complex C, not just the coefficient printed in the source.

The printed N=3 coefficient is C=(R/|y*|)^5=lambda^-5.
Even its modulus is inconsistent with (3.6), which forces |C|=lambda.
For a fully concrete choice k=R=1 and y=(0,0,2), the printed
coefficient is 32, while the necessary modulus is 1/2. Correcting
that coefficient to 1/2 still leaves the varying phase contradiction.

Notice why a hypothesis distinction cannot evade this test: Lemma 2.1
does not impose radiation, so an actual outgoing member of its stated
class is a legitimate test. We do not infer (3.4) for arbitrary
nonoutgoing exterior solutions; we use the constructed outgoing
solution precisely where whole-space uniqueness is required.

The result disproves the combined assertion including (3.1). By
itself it does not classify extensions that permit arbitrary
non-Dirac isolated singularities, additional sources, branch sets,
or an excluded center. Such extensions have different hypotheses.

## 4. The exact Kelvin Dirac coefficient in every dimension N>=2

Let I(x)=R^2 x/|x|^2 and v solve Delta v=-delta_y near its
exterior source, with a homogeneous Dirichlet sphere. Its negative
Kelvin extension on the reflected annulus is

    v_tilde(x)=-(R/|x|)^(N-2) v(I(x)).                   (4.1)

Away from the source the familiar differential identity is

    Delta v_tilde(x)=-(R/|x|)^(N+2)(Delta v)(I(x)).      (4.2)

It extends distributionally by pullback under the smooth inversion
on any annulus excluding the origin. But the Dirac pullback must be
included. Write r*=|y*| and n=y*/r*. Then

    DI(y*)=(R^2/r*^2)(Id-2 n n^T),
    |det DI(y*)|=(R/r*)^(2N),
    delta_y(I(x))=(r*/R)^(2N) delta_(y*)(x).             (4.3)

The last equality follows directly by applying both sides to a
compactly supported test function and using x=I(z). Substituting
(4.3) into (4.2) gives the correct source

    Delta v_tilde=(r*/R)^(N-2) delta_(y*).               (4.4)

The factor (r*/R)^(2N) is missing in the source's Equation 2.6.
This is a distribution-normalization defect independent of k and
independent of the Helmholtz obstruction in Section 3. In three
dimensions (4.4) is the familiar R/Y coefficient; in dimension two
it is exactly 1.

An explicit N=3 check also confirms the sign. With
Phi_0(x)=1/(4pi|x|), set

    v(x)=Phi_0(x-y)-lambda Phi_0(x-y*),  |x|>R.

This is harmonic in the exterior away from y, has exterior source
-delta_y, and is
zero on the sphere by (3.5) with k=0. Its continuation given by
the same displayed expression has interior Laplacian
+lambda delta_(y*), exactly (4.4). In the example R=1,Y=2 the
correct coefficient is 1/2, while the printed Equation 2.6 gives 32.

## 5. A precise radial-ray singularity in the Volterra argument

There is also a direct local test of the transformation used in the
complete proof, beyond its Dirac normalization. Stay in N=3 and use
the explicit harmonic v just constructed. Fix an outer radius r_2>Y.
Let K(r,s) be any continuous kernel, smooth near (Y,Y), with the
diagonal value appearing in the source's Equation 2.14:

    K(Y,Y)=-k^2(Y^2-R^2)/(4Y) != 0.                     (5.1)

Continuity lets us choose a fixed r in (Y,r_2), sufficiently close
to Y, with K(r,Y)!=0. For a real angular distance tau from the
direction y/Y, consider

    T v(r,tau)=v(r,tau)+integral_R^r K(r,s)v(s,tau) ds.   (5.2)

We prove, as tau decreases to zero,

    T v(r,tau)=K(r,Y)/(2pi) log(1/tau)+O(1).             (5.3)

Choose eta>0 with [Y-eta,Y+eta] contained in (R,r).
The reflected harmonic source y* is strictly inside the ball, so
its contribution to (5.2) is bounded uniformly as tau tends to zero.
The target value v(r,tau) is also bounded because r>Y is fixed.
The remaining integral outside [Y-eta,Y+eta] is bounded. On that
interval its singular part is exactly

    (1/(4pi)) integral_(Y-eta)^(Y+eta)
       K(r,s) ds / sqrt[(s-Y)^2+2sY(1-cos tau)].         (5.4)

Replacing K(r,s) by K(r,Y) changes (5.4) by O(1): the numerator
error is O(|s-Y|), and the denominator dominates |s-Y|. Put
t=s-Y and h=2 sin(tau/2). The remaining denominator satisfies

    t^2+Y(Y+t)h^2
       =(t+Yh^2/2)^2+Y^2 h^2(1-h^2/4).

The elementary antiderivative of (z^2+epsilon^2)^(-1/2), or the
inverse hyperbolic sine, therefore gives

    integral_(-eta)^eta dt/sqrt[t^2+Y(Y+t)h^2]
         =2 log(1/tau)+O(1).

Substitution proves (5.3), with a nonzero logarithmic coefficient.

Thus a harmonic field having only the exterior point-source
singularity cannot be passed through this radial Volterra transform
and remain regular on the ray beyond the source. The equation
T v=u may be invertible on the slit domain, but that fact cannot
imply that its inverse v has only the same isolated singularity
as an actual u that is regular on the removed ray. If that inverse
extended across the ray as a harmonic -delta_y field, its local
singularity would be Phi_0(.-y) plus a smooth harmonic function;
the same calculation would force the nonzero logarithm (5.3) in u,
contradicting u's regularity there. A compensating ray singularity
or another missing premise has to be retained. This identifies the
specific singularity-transfer step that cannot be used as written.

## 6. What the excluded-center limit does and does not give

For finite r_2, the reflected annulus has inner radius R^2/r_2.
Even if all the annular assertions were correct, their union as
r_2 tends to infinity is

    {0<|x|<R} minus {y*},

not the entire ball minus {y*}. Removability at x=0 needs a separate
argument; none is supplied by taking this union. An extra singularity
there would invalidate the global single-Dirac equation (3.2), which
is exactly why the test insists on the full printed scope. The
finite-y lemma does not state such an extra exclusion, and its
subsequent use on printed p. 7 treats a whole-space continuation
with only the image point removed.

No step above establishes the minimal actual singularity set of the
Helmholtz Green continuation. In particular (5.3) is a test of the
stated Volterra passage, not a formula for the full singular set of
the actual continued Green field. The decisive conclusion is narrower
and exact: its whole-ball continuation cannot have just the stated
single-Dirac right-hand side, and an arbitrary change of that one
coefficient does not repair it.

## 7. Outcome and research boundary

The proposed external dependency, in the exact downloaded formulation
of Lemma 2.1 including Equation 2.2, is not available for the original
plane-wave route. The countertest uses a genuine outgoing Dirichlet
ball Green field and all of the relevant printed hypotheses. It
does not rely on numerical evidence, a truncated harmonic model,
or a guessed generic codimension argument.

Nothing here is a counterexample to fixed-plane obstacle uniqueness,
to a properly scoped weaker spherical continuation theorem, or to
the paper's other inverse-scattering conclusions. No assertion about
author intent, later literature, or a corrected journal version is
made. Those questions were outside this bounded source check.


# Fresh complete verification boundary

Verify the full three-part normalized mathematical countertest and all carrying arguments, including exact infinite-series existence/radiation and boundary cancellation, whole-space distributional patching and outgoing uniqueness, any-constant image-source boundary phase contradiction, full inversion Dirac Jacobian in N>=2, and the stated Volterra logarithmic asymptotic. Audit the ORIGINAL complete Lemma2.1, Lemma2.2 and all relevant remarks in the exact WIAS preprint1952 (2014), printed pp4-6, before accepting the criticism: https://www.wias-berlin.de/preprint/1952/wias_preprints_1952.pdf . The private exact PDF is G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\c011_spherical_reflection_check\wias_preprints_1952.pdf ; SHA256 c17c05cc119633dbba454921cb580264d9fded861fe2b28b80861bdbac86584c. Determine whether the entire-ball distribution equation, without an additional origin/ray source, is actually the printed statement. Do not replace that claim with a weaker analytic punctured-domain claim. The Volterra assertion is a countertest to a specific singularity transfer, not a characterization of the actual Green minimal singularity set. Return any proof or source-scope gap in the entire submitted chain. This request concerns that exact primary preprint version; formal published-version comparison is pending separately. No conclusion about the papers other uniqueness results or original fixed-plane obstacle uniqueness is asserted. The displayed point-source field is not an original plane-wave counterpair. No numerical or formalization premise is used.


Use AGENTS.md to verify the above proof for the statement.