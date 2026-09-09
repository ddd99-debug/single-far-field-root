# Worked rediscovery: the local axial complex-source zero fiber

Status: complete elementary author-side calculation, not a new physical
exclusion and not a fresh verification. The positive-real-root part below
rediscovers the retained
`continuation_005/complex_source_probe/SINGLE_AXIAL_COMPLEX_SOURCE_NO_SURFACE.md`.
The actual two-chart outgoing construction is already covered, for arbitrary
incident direction, by the retained complete M31 theorem. The separate
`M31_APPLICABILITY.md` gives that comparison and its exact boundary-domain
check. No claim about general scattered fields or the original unrestricted
obstacle-uniqueness problem is made here.

## 1. Exact local statement

Fix real k,a>0 and gamma in C\{0}. Write x=(x_1,x_2,z),
rho=sqrt(x_1^2+x_2^2), and

    q=rho^2+(z-ia)^2.

On any real open set carrying a nonzero analytic local square root R of q,
consider the exact total field

    U=exp(ikz)+gamma exp(ikR)/R.

At every point with rho>0, the zero set of U is locally either empty or
contained in a single azimuthal circle. In particular it contains no
nonempty embedded C^1 two-dimensional surface patch off the axis and the
zero ring. The statement holds for either determination of R, including
points where Re R=0 and points where the modulus-phase Jacobian vanishes.

More precisely, for fixed k,a,gamma the meridional pairs (u,v) with
R=u+iv, |v|<a that solve U=0 form a finite set. This last assertion concerns
the algebraic meridional parametrization, not the existence of one global
root on the whole physical complement of the ring.

## 2. Meridional coordinates and the exact zero equations

Equating real and imaginary parts of R^2=q gives

    z=-uv/a,
    rho^2=(a^2+u^2)(a^2-v^2)/a^2.                         (2.1)

Thus rho>0 is equivalent to |v|<a. Since R is nonzero, (u,v)!=(0,0).
Conversely these formulas define positive rho and real z whenever
|v|<a and (u,v)!=(0,0). Direct differentiation yields

    det d(rho,z)/d(u,v)=-(u^2+v^2)/(a rho) != 0.           (2.2)

Consequently (u,v) are legitimate local real meridional coordinates, even
at u=0. The equation U=0 is exactly

    gamma=G(u,v):=-(u+iv) exp(kv)
                    exp[-iku(1+v/a)].                   (2.3)

No asymptotic approximation has entered (2.1)--(2.3).

Let c=|gamma|>0, S=u^2+v^2, and introduce a local real analytic logarithmic
modulus and phase of G:

    L=(1/2)log S+kv,
    Theta=arg[-(u+iv)]-ku(1+v/a).                        (2.4)

A phase branch exists on a sufficiently small neighborhood of every
(u,v)!=(0,0). The fixed complex equation is then L=log c and one fixed
Theta value modulo 2pi; after shrinking the neighborhood only one lift
of that phase value occurs. Its derivatives are

    L_u=u/S,                     L_v=v/S+k,
    Theta_u=-v/S-k(1+v/a),      Theta_v=u/S-ku/a.          (2.5)

Put D=L_u Theta_v-L_v Theta_u. Multiplication by S gives the exact identity

    S D=1+2kv+(k/a)(v^2-u^2)+k^2(1+v/a)S.              (2.6)

On the modulus level S=c^2 exp(-2kv), this becomes

    S D=H_c(v),
    H_c(v)=1+2kv+2kv^2/a
       +[k^2(1+v/a)-k/a] c^2 exp(-2kv).                 (2.7)

The function H_c is real analytic on the whole real line and is not
identically zero. Indeed, if it vanished on an interval it would vanish
on all of R. As v tends to positive infinity its exponential term tends
to zero whereas its polynomial term tends to positive infinity. This is
an identity argument for the explicit function (2.7); it does not assume
physical coordinates with v outside (-a,a).

## 3. Nonzero u, including stationary Jacobian points

When u_0!=0, the modulus equation has the local analytic parametrization

    u(v)=sign(u_0) sqrt[c^2 exp(-2kv)-v^2],
    u'(v)=-(v+kS)/u.

By (2.5)--(2.7), the phase on this curve has exact derivative

    d Theta(u(v),v)/dv=H_c(v)/u(v).                      (3.1)

It cannot be constant on any interval: that would force H_c to vanish on
an interval. A nonconstant one-variable real analytic function has
isolated points at a prescribed value. This proves local discreteness
of the fixed-gamma fiber at every u_0!=0, including H_c(v_0)=0.

One can also bound the order of the stationary behavior without asserting
nonvanishing of D. Set P(v)=1+2kv+2kv^2/a and
Q(v)=c^2[k^2(1+v/a)-k/a]. Then

    exp(2kv)H_c(v)=exp(2kv)P(v)+Q(v).

Its second derivative is exp(2kv) times a nonzero polynomial of degree
two, with leading coefficient 8k^3/a. A zero of H_c therefore has
multiplicity at most four: a zero of multiplicity at least five would
give the second derivative a zero of multiplicity at least three.
Thus (3.1), even when stationary, has finite vanishing order at most four;
the corresponding phase-level contact has order at most five. No
exceptional phase plateau is hidden in a vanishing Jacobian.

## 4. The line u=0 and the critical modulus point

Let u_0=0 and v_0!=0. First assume v_0!=-1/k. Then

    L_v(0,v_0)=1/v_0+k != 0,

so the modulus level is an analytic curve v=v(u). If its fixed-phase
fiber accumulated at u=0, the one-variable identity theorem would make
Theta(u,v(u)) constant on an interval. But for u!=0 sufficiently near
zero,

    v'(u)=-u/[v+k(u^2+v^2)] != 0.

The interval can therefore be reparametrized by v away from u=0, and
(3.1) would force H_c to vanish on an interval, a contradiction. Hence
the fiber is isolated also at these u=0 points.

The only remaining point is

    u_0=0, v_0=-1/k.

This point belongs to the physical strip only when ka>1, but it is useful
to settle it on the full meridional plane. Its complex G value is

    gamma=i/(ek).

Although both derivatives of L vanish there, the phase derivative does
not:

    Theta_u(0,-1/k)=1/a != 0.                            (4.1)

For u=0 and v<0 the phase of G is exactly pi/2. The phase-level implicit
function theorem and (4.1) therefore show that its local phase level is
precisely u=0. On that line its modulus is

    |G(0,v)|=(-v)exp(kv).

This scalar function has a strict local maximum 1/(ek) at v=-1/k;
its second derivative at that point equals -k/e. Consequently the
simultaneous fixed modulus and phase fiber consists locally of that
single point. The critical modulus level supplies no exceptional curve.

Together, Sections 3--4 prove local discreteness of every fiber of G on
the entire real (u,v) plane minus the origin.

## 5. Finiteness in the strip and the physical dimension conclusion

Every solution of G=gamma in the closed strip |v|<=a obeys

    c exp(-ka) <= sqrt(u^2+v^2) <= c exp(ka).

Thus this closed-strip fiber is a closed subset of a compact annulus
intersected with the closed strip. It has no accumulation point there,
by Sections 3--4, which also applied at v=+/-a. It is consequently finite.
Its subset with |v|<a is finite as claimed.

In a small physical off-axis chart use the azimuthal coordinate phi
together with (rho,z). Since q is independent of phi, differentiating
R^2=q gives 2R partial_phi R=0, hence partial_phi R=0. The total field is
also independent of phi. The invertibility (2.2) and local discreteness
of the meridional fiber show that its physical zero set near a zero is
just the corresponding local circular arc. An embedded C^1 regular
two-dimensional patch cannot be contained in such an arc, since the
derivative of a local surface parametrization would have rank at most
one. This concludes the local statement.

The result does not assert that the field has no zeros. For any chosen
u>0 and v=0, set gamma=-u exp(-iku). Formula (2.1) gives the actual
zero circle z=0, rho=sqrt(a^2+u^2) on the positive branch. These
one-dimensional nodal circles are compatible with every conclusion
above and are not complete sound-soft boundaries.

## 6. Exact relation to the retained proof and the current task

The old single-axial proof writes R=xi-i eta with xi>0. Substituting
u=xi and v=-eta identifies its modulus curve and its phase derivative
with the calculation in Sections 2--3. The present proof treats the
negative determination and u=0 explicitly and records discreteness and
finiteness of the meridional fiber. These are local refinements of the
elementary calculation, not a new obstruction for the actual two-chart
construction. That construction meets the stronger retained M31
hypotheses on each whole cut-complement domain, including its entire
obstacle boundary; M31 already excludes a two-dimensional zero patch
for arbitrary real incident direction d and arbitrary complex gamma.

No numerical search, native verification, literature download, edit to
retained sources, or original-goal status change was used in this
calculation. Its mathematical basis is the exact elementary derivation
above and the separately documented comparison with complete retained
proofs, not an inherited PASS label.
