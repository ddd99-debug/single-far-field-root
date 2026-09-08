# Hostile audit of the exact two-real-monopole no-surface theorem

Contract `A_INDEPENDENT_RELAY_V1_20260908`; device A; configured Astra/ultra.
Date: 2026-09-09 local. This is a separate mathematical author-side review,
not a native verifier response and not an original-Goal completion finding.

**Finding:** no mathematical error or unproved bearing implication was
found in the precise two-distinct-real-monopole theorem. No mandatory
mathematical correction is requested. The review below includes the
degenerate geometry, algebraicity extraction, and the final dimension
arguments, rather than just a replay of the author's certificate.

Audited source:
`../multi_center_attack/TWO_MONOPOLE_NO_SURFACE.md`, SHA-256
`46e00282faf0df7c5ab9d07bb3a20deb5f3cb65accc35b2e8a2aa937506c5a74`.
All original source bytes were left unchanged. The proof, source record,
certificate program and recorded output were read. The main new theorem
does not rely on the previous M1 theorem; its historical one-center and
infinite-expansion remarks are not independently recertified here.

## 1. Exact scope under review

The field is

    U(x) = exp(ik d.x)
           + c1 exp(ik |x-a1|)/|x-a1|
           + c2 exp(ik |x-a2|)/|x-a2|,

where `k>0`, `d` is a real unit vector, `a1,a2` are distinct real points,
and `c1,c2` are nonzero complex constants. The asserted exclusion concerns
every embedded C1 two-dimensional zero-surface patch away from the centers.
No surface symmetry, analyticity, orientation, topology or compactness is
assumed. It therefore excludes a smooth physical Dirichlet obstacle
containing both centers and realizing this exact total field.

This is not a result for three or more active centers, higher multipoles
at several centers, complex centers, or an infinite outgoing expansion.
It is neither full obstacle uniqueness nor an admissible equal-data pair.

## 2. The rank condition really follows at every surface point

For a local C1 immersion `f:V subset R2 -> R3` parametrizing the patch,
`U o f=0` gives

    D(Re U, Im U)(f(y)) Df(y) = 0.

The image of `Df` has dimension two. The ambient real differential
therefore has rank at most one, including at points where both gradients
vanish. This uses only C1 regularity of the proposed surface.

In the nonparallel case, the later `U_z=ikp` is nonzero, so division by
that derivative is legitimate. In the parallel case, the argument only
uses the determinant `Im(U_r conjugate(U_s))=0`; it never divides by
either derivative or assumes a regular zero of the complex field.

## 3. The extraction of a Nash subpatch is valid

The constraint zero sets used later are semialgebraic subsets of the
connected open set `X0=R3 minus {a1,a2}`. A nontrivial real analytic
constraint has no three-dimensional stratum: such a stratum is open in
R3, and the analytic identity principle on connected X0 would make the
constraint identically zero.

Finite analytic semialgebraic stratification and the semialgebraic-image
property are indeed the statements at Proposition 3.2 and Theorem 3.4
of [Zaitsev, printed page 3](https://arxiv.org/pdf/0912.1869).

For clarity, the Baire step survives nonclosed strata and a non-Nash
initial surface. Each stratum is a second-countable locally compact
manifold, hence a countable union of compact subsets. Intersect these
ambient compact subsets with a fixed small closed C1 coordinate disk.
The resulting sets are closed in that complete disk and cover it.
Baire supplies a set with nonempty relative interior. Every such
nonempty relatively open set meets the interior of the coordinate disk,
so shrinking away from its boundary is justified.

The resulting two-dimensional C1 patch lies in one stratum. Its tangent
space is contained in the stratum tangent space, excluding strata of
dimension zero or one. In dimension two, the inclusion has invertible
derivative; the inverse function theorem makes its image locally open
in the analytic stratum. Thus an open part of the original surface is
itself an open part of that stratum. This does not assert algebraicity
of all of the original surface.

Projection of a sufficiently small stratum neighborhood to its tangent
plane gives an analytic graph. The neighborhood may be chosen by
intersecting with a small Euclidean ball inside the projection chart,
so it is semialgebraic. Its projected image and inverse graph are
semialgebraic. Restrict to a small coordinate ball whose image lies in
the original patch. The analytic graph criterion is exactly Lemma 2.2
of [Ishikawa–Yamashita, printed pages 4–5](https://arxiv.org/pdf/1509.08261).
It produces Nash coordinate functions as required.

Distances to the excluded centers remain positive on the chart. They
are analytic algebraic functions of its Nash coordinates, and hence
are Nash by algebraicity of finite field extensions. Affine `z=d.x`
and all specified rational combinations of `r,s` are Nash as well.

## 4. The algebraic-exponential lemma has the required local strength

The source's use is the single-factor, exponent-one case of Lemma 2.2
in [Huang–Yuan, printed page 5](https://arxiv.org/pdf/1410.3556): a
holomorphic algebraic function cannot have a nonconstant holomorphic
algebraic logarithm. The special case in the candidate also has a
valid direct proof.

Here is its continuation step with the needed details. If a germ H is
nonconstant, choose a generic complex line on which H remains
nonconstant and the polynomial relations defining H and G do not
specialize to the zero polynomial. The finitely generated algebraic
extension `C(t)(H,G)` is the function field of a compact normalized
algebraic curve. The chosen germs lift to meromorphic functions there.
Since `exp(H)=G` locally and G is locally nonzero, `dG/G=dH` locally;
both sides are global meromorphic differentials, so their equality
continues over the connected curve. At a zero or pole of G, `dG/G`
has at most a simple pole. A nonconstant meromorphic H on a compact
curve has a pole, and `dH` has order at least two there. Contradiction.

Real analytic Nash functions complexify locally with their algebraic
identities. An identity on the real coordinate ball extends
holomorphically, for example by successive one-variable identity
principles. Multiplication of a real Nash phase by the nonzero constant
`ik` preserves algebraicity. Therefore each exponential identity in
the candidate really forces the corresponding real phase to be locally
constant. No logarithm branch or integer-valued phase jump is assumed.

The rational right sides in all uses have nonzero denominators at the
selected point. They stay nonzero in a sufficiently small complex
neighborhood as needed; the exponential itself also excludes a zero
right side. Arbitrary complex constants in these formulas are allowed
as coefficients of the polynomial relations.

## 5. Nonparallel center axis: every exceptional case is handled

Let `v=a2-a1`, with `v` not parallel to `d`, and let
`Q=a1+span(v,d)`. If the entire putative local surface were contained in
Q, equal dimensions make it locally open in Q. The restriction of U
is real analytic on the connected punctured plane
`Q minus {a1,a2}`. Vanishing on that planar open set would force it to
vanish along a ray tending to infinity in Q, contradicting
`|exp(ik d.x)|=1` and the `O(1/|x|)` sum of the two scattered terms.

Otherwise the surface has a relatively open nonempty subpatch off Q,
since Q is closed. There

    det(grad z, grad r, grad s)
      = d.((x-a1) cross (x-a2))/(rs)

is nonzero: its numerator vanishes exactly on Q. Thus `(z,r,s)` are
genuine real local coordinates, not formally independent symbols.

With `v1=u1/p=X+iY` and `v2=-1-X-iY`, the two real-ratio conditions
are

    Y+X/(kr)=0,
    -Y-(1+X)/(ks)=0.

For `r=s` these imply `X=1+X`, impossible. Otherwise direct elimination
gives

    X=r/(s-r),  Y=-1/[k(s-r)],
    v1=(r-i/k)/(s-r),  v2=-(s-i/k)/(s-r).

The first modulus equation becomes exactly

    |c1|^2 (s-r)^2 - r^2(r^2+k^-2) = 0.

It is nontrivial for every fixed nonzero c1 because `|s-r|<=|v|`,
whereas the negative term is unbounded as `r -> infinity`. This is the
necessary nontrivial analytic semialgebraic constraint before extraction
of a Nash patch; the original transcendental zero equation is not
mistaken for an algebraic one.

The two ratio identities on that Nash patch give the exponentials of
`ik(r-z)` and `ik(s-z)` as the stated rational functions. The preceding
lemma therefore makes `r-z` and `s-z` constant. Their differentials in
the actual local `(z,r,s)` coordinates are `(-1,1,0)` and `(-1,0,1)`,
which are independent. Their common kernel is one-dimensional and
cannot contain the tangent space of the extracted surface. This step
does not depend on the size or phase of either coefficient.

## 6. Parallel center axis: independent expansion and denominators

Relabeling the centers and their coefficients makes `a2-a1=Ld`, `L>0`;
this leaves the physical field and coefficient-one incident plane
unchanged. With `m=(a1+a2)/2`, squared-distance subtraction gives

    z=d.m+(r^2-s^2)/(2L).

The field is independent of azimuth about the line through the centers.
This is a property of U, not a symmetry assumption on the zero surface.
No embedded two-dimensional patch lies in that line; off the line
`dr,ds` are independent, `(r,s,phi)` are local coordinates, and
`|r-s|<L` by the equality case of the triangle inequality.

The partial derivatives after substituting `p=-u1-u2` are correct.
Write them as `Ur=a u1+b u2`, `Us=c u1+e u2`, where

    a=-1/r+ik(1-r/L), b=-ikr/L,
    c=iks/L,         e=-1/s+ik(1+s/L).

An independent manual expansion, separate from the certificate program,
gives

    Im(a conjugate(c)) = ks/(Lr),
    Im(b conjugate(e)) = kr/(Ls),
    Im(a conjugate(e)) = k M/(Lrs),
    Re(a conjugate(e))-Re(b conjugate(c))
        = 1/(rs)+k^2(1+(s-r)/L) = k N/(Lrs),

where `M=r^2+s^2+L(s-r)` and `N=L/k+krs(L+s-r)`.
Since `b conjugate(c)` is real, these are precisely the four
coefficients of `|u1|^2`, `|u2|^2`, `Re w`, `Im w`, for
`w=u1 conjugate(u2)`. Multiplying by `Lrs/k` and inserting
`|u1|^2=A/r^2`, `|u2|^2=B/s^2` reproduces equation (5.7).
In particular, the sign of the imaginary cross-term is correct.

The crucial denominator never vanishes on X0:

    s-r >= -L  implies  N >= L/k > 0.

This holds even on the axis where equality in the distance inequality
can occur; the proof uses an off-axis patch only for the final coordinate
and strict-inequality arguments. Neither rank zero nor coefficient phase
alignment invalidates this division.

The exact zero equation determines `Re w=(1-A/r^2-B/s^2)/2`; the rank
equation then determines its imaginary part with this positive N.
The ensuing modulus constraint is real analytic and semialgebraic on
all of connected X0, since its only denominators are positive distances
and N. For `r=s=t`, feasible on the perpendicular bisector plane for
arbitrarily large t, its limit is

    1/4 + 1/(k^2 L^2) > 0.

Thus no choice of A,B, including equal amplitudes or arbitrary phases,
makes this constraint identically zero. This verifies the other
essential hypothesis of the Nash extraction lemma.

## 7. Parallel phase constancy really causes a dimension contradiction

On the extracted Nash subpatch, the identity for `w` first gives a
Nash expression for `exp(ik(r-s))`, so `r-s=v0` is constant. Dividing
the original zero equation by `exp(ikr)` then gives

    exp(ik(z-r)) = -c1/r - c2 exp(-ikv0)/s,

a Nash function, hence `z-r=b0` is constant as well. The first step
alone would leave a two-dimensional distance-difference hyperboloid;
the source correctly uses the second step before invoking dimension.

Substitution into the squared-distance identity gives

    z-r = d.m + (v0/L-1)r - v0^2/(2L).

Off the axis, `|v0|<L`, so `v0/L-1` cannot vanish. Thus r and s are
both constant. Their independent differentials have a common kernel
of dimension one, corresponding locally to an azimuthal circle. Such
a set cannot contain the two-dimensional patch. The potentially
dangerous `v0=L` case occurs only on the center axis and was already
excluded; `v0=0`, opposite coefficient phases and vanishing field
gradient produce no remaining exceptional case.

## 8. Physical consequence and limits

The elementary spherical-wave asymptotic has leading coefficient
`exp(-ik xhat.a)` and the radial Sommerfeld remainder is of order
`|x|^-2`, uniformly in direction for fixed real a. The two terms solve
the Helmholtz equation away from their centers. If both centers are
interior to an obstacle, the formula is smooth near its boundary and
in its exterior. A bounded nonempty smooth obstacle has a smooth
boundary patch. Whole-boundary zero data would contradict the just
proved local theorem. This does not add boundary connectedness or
convexity to the original admissible class; in fact the local argument
does not require exterior connectedness.

The implication does require this exact two-monopole total field. It
does not survive approximation automatically and is not an obstruction
to arbitrary physical scattered fields with infinite expansions.

## 9. Reproducible computation and review independence

The author's exact Laurent-polynomial implementation was inspected:
monomials use integer exponent tuples, coefficients use Fraction,
addition removes zero coefficients, multiplication adds exponents,
and negative powers are restricted to monomials. Its checked identity
uses unconstrained formal real and imaginary components of u1,u2;
it does not sample the physical zero set.

A byte-identical copy was executed only in this audit directory with

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
    -B certificate_copy.py

Python 3.12.14 exited zero. All nine polynomial residual checks had
zero nonzero coefficients, and the output matched the frozen author
output after normalizing line endings and outer whitespace.
`CERTIFICATE_BINDING.json` binds the equal script hashes and runtime;
`CERTIFICATE_REPLAY.txt` contains the actual output. This replay
certifies those algebraic identities, not the entire geometric theorem;
Sections 2–8 supply the independent mathematical audit.

This reviewer was not the author of the two-monopole candidate, but is
part of the same A research team and has authored earlier scoped work.
No native verifier, recursive subagent, B action, installation, paid
API, publishing action or frozen-source modification was performed.
