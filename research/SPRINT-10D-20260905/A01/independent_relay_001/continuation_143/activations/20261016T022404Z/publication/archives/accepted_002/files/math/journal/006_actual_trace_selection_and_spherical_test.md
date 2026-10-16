# Actual trace selection and a paid spherical continuation test

Author research after packet 002. No independent acceptance of this journal.
This is a test of the actual-density obstacle, not a new proof of T_Q1 and
not a claim that a ball has the quartic's far field.

## 1. The interior identity selects the actual source

For an actual sound-soft obstacle D and original plane p, the full Green
formula is s=-D_+p-S_+(gamma-partial_nu p) in its own exterior. Its real
interior evaluation is zero, while the bounded-plane identity is
D_+p-S_+partial_nu p=-p inside D. Consequently the ACTUAL density obeys

    S_+gamma=p THROUGHOUT D,                         (AS1)

not merely on its boundary. This identity does not identify the interior
integral with continuation of the exterior germ. It is an independent,
piecewise physical source identity retaining the whole-plane compensation.

Conversely, suppose a smooth source gamma on the entire actual wall satisfies
(AS1). Continuity of the single layer gives zero Dirichlet trace for
u=p-S_+gamma in the exterior, and its scattered part is outgoing. Positive
exterior uniqueness identifies it with the actual field. The single-layer
normal jump (exterior minus interior) is -gamma, so its exterior total
normal trace is exactly gamma. Thus (AS1), with the actual source geometry,
is an exact characterization; no interior nonresonance is needed.

The normal jump follows locally by flattening the surface and integrating
the Laplace leading kernel; exp(i kappa r)-1 is less singular and does not
change the jump. With K' denoting the principal-value average normal trace,
the equivalent TWO boundary rows are

    V gamma=p,
    (1/2+K')gamma=partial_nu p.                      (AS2)

The first row alone loses actual-trace information at interior Dirichlet
resonance. If w is a nonzero interior Dirichlet eigenfunction, Green identity
gives S_+partial_nu w=w inside D and zero outside. Adding partial_nu w to
gamma preserves V gamma=p and all exterior fields, but the added density
is NOT the normal trace of that unchanged exterior total field. It violates
(AS1) and the second row of (AS2). This is a precise example of why an
arbitrary solution of a source equation cannot replace the actual gamma.

For an arbitrary interior representation surface with actual traces f,g,
the complete source identity instead reads

    S_+g-D_+f=p in its interior,
    u=p+D_+f-S_+g in its exterior.                   (AS3)

Thus a nonzero f cannot be silently removed. The source-boundary hostile
test is respected: geometry alone does not distinguish (AS3) from a genuine
zero wall; the latter additionally has f=0 and the correlated actual gamma.

Combining (AS2) into an interior impedance equation would give a standard
second-kind boundary formulation, but this does not by itself pay a complex
cycle or its density bounds. No such reformulation is promoted as progress
on the remaining continuation problem.

## 2. The actual ball, including every resonant mode

Let D0=B_b(0), b>0, under the SAME coefficient-one p=exp(i kappa delta.y).
Write r=|y|, omega=y/r, and P_l for the Legendre polynomial with P_l(1)=1.
Let j_l,h_l be spherical regular and outgoing radial functions. The exact
outgoing h_l, its positive-real nonvanishing and its representation

    h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz)B_l(z),
    B_l(z)=exp(-iz)+O_M(1/l)

on fixed complex disks are proved in the complete C048 Appendix F already
read. No finite-mode approximation is being made.

Rodrigues' formula and l integrations by parts give

    j_l(z)=z^l/[2^(l+1)l!] integral_(-1)^1 exp(izt)(1-t^2)^l dt,
    |j_l(z)|<=exp(|Im z|)|z|^l/(2l+1)!!.

Orthogonal projection of the plane onto the spherical harmonics yields
p=sum_l a_l j_l(kappa r)P_l(delta.omega), a_l=(2l+1)i^l. The single-layer
addition formula can be derived without a new imported theorem: expand
the fundamental solution in spherical harmonics, use regular j_l at zero
and outgoing h_l at infinity, and impose the radial derivative jump -1.
The Wronskian gives coefficient i kappa. Hence a source
gamma(b eta)=sum_l gamma_l P_l(delta.eta) has, for r<b,

    S_+gamma=sum_l i kappa b^2 h_l(kappa b)gamma_l
                                  j_l(kappa r)P_l(delta.omega).

The interior identity (AS1) fixes EVERY coefficient:

    gamma_l=a_l/[i kappa b^2 h_l(kappa b)].          (AS4)

No division by j_l(kappa b) occurs. In particular modes with
j_l(kappa b)=0 are retained. The boundary-only equation would fail to select
exactly those modes. Equivalently (AS4) follows by differentiating the
actual exterior formula and using j_l'h_l-j_l h_l'=-i/z^2.

The actual scattered field is

    s_b(r,omega)=-sum_(l>=0) a_l [j_l(kappa b)/h_l(kappa b)]
                                      h_l(kappa r)P_l(delta.omega). (AS5)

It satisfies the actual boundary condition, all outgoing modes, and the
original plane normalization. C048 positive uniqueness therefore identifies
this field, not just a formal series, with the physical ball solution.

## 3. Full-variable convergence through the source incidences

For all sufficiently large l, |B_l(kappa b)|>=1/2, so

    |j_l(kappa b)/h_l(kappa b)|
       <=2(kappa b)^(2l+1)/[(2l+1)!!(2l-1)!!].

On a compact r set with 0<r_min<=|r|<=r_max, the C048 polynomial expression
gives

    |h_l(kappa r)|<=(2l-1)!! (kappa r_min)^(-l-1)
                                               exp(2kappa r_max).

If |delta.omega|<=T, the Legendre recurrence gives
|P_l(delta.omega)|<=(2T+1)^l. Therefore the l-th term of (AS5) is bounded by

    2 exp(2kappa r_max)(b/r_min)
       [kappa b^2(2T+1)/r_min]^l/(2l-1)!!.

Since (2l-1)!!>=l!, the series and its differentiated series converge
normally on every compact subset of (C\{0}) times Q, Q={omega.omega=1}.
Finite low modes are harmless because h_l(kappa b) never vanishes at this
positive real frequency. The same estimates applied to (AS4) pay the
ENTIRE two-variable angular continuation of the actual density on Q.

This is a spherical theorem proved from actual coefficients. It is NOT a
transfer to the quartic or a general competitor. In local y coordinates,
choose r=sqrt(y.y), omega=y/r wherever y.y!=0. Formula (AS5) then gives a
FULL three-variable holomorphic germ, not just a scalar path value.

For the explicit b=1/2 test in journal 005, the quartic path has y.y=z^2,
z>rho. On balls ||h||<z/10 around Y(z),

    |(Y+h).(Y+h)-z^2|< (41/100)z^2

because ||Y||<2z. Thus a principal radial root and the normally convergent
full series give an actual continuation tube through the transverse REAL
source incidences found at z=1. Those incidences are not singularities of
this physical field. We have not removed individual real-cycle intersections
inside arbitrarily small collars; (AS5) is an independently paid all-mode
representation of the same germ.

On changing r to -r and omega to -omega, the parity formulas
j_l(-r)=(-1)^l j_l(r), P_l(-t)=(-1)^l P_l(t), and
h_l^(1)(-r)=(-1)^l h_l^(2)(r) give the full incoming return. It agrees with
p+S_-gamma, including the denominator sign. This supplies a concrete
actual-field return check beyond the geometric incidence set.

## 4. What is and is not learned

The ball's actual interior plane identity forces factorial density decay
and the extra factorial ratio in (AS5). General free densities on the same
real sphere do not supply these estimates. The actual trace is therefore
a substantive input to the cancellation/continuation, not a label attached
to an arbitrary analytic function.

For a general smooth D there is no diagonal spherical boundary operator.
(AS1)-(AS2) remain exact, but they do NOT establish an all-Q product domain;
such a general assertion would already contradict the known reference
quartic obstruction. The next attempt must pay a local actual source
extension and a genuine transported period, rather than infer one from
smooth source geometry or a formal boundary inverse.

This journal is an actual-field toy and a hostile test. It is not a new
equal-data counterexample, a globally novel theorem, or a new terminal CB
contribution. All normalizations and every resonant mode have been retained.
