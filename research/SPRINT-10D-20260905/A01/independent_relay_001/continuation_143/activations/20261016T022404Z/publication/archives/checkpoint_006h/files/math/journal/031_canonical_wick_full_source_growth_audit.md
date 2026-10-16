# Canonical Wick growth: all real-source incidences and planar patches

AUTHOR_RESEARCH. Same C143 activation. This is a completed method calibration,
not a new excluded competitor class, continuation theorem, or review packet.
Packet006 has its own actual scoped correct response; it does not accept this
entry. The calculation resumes the interrupted work recorded in the two
preceding author turns. All densities below are the actual physical densities.

## 1. A timelike curve on the SAME quartic

Put q_* = sqrt(3)-1 and choose

    a=(2,-1,-1)/sqrt(6), b=(0,1,-1)/sqrt(2), n=(1,1,1)/sqrt(3),
    r(T)=sqrt(T^2+q_*), Z(T)=r(T)a+i T b, T>=0.                 (W1)

These are orthonormal real vectors. The polynomial identity

  2 sum y_j^4-(sum y_j^2)^2
   =(y1+y2+y3)(y1+y2-y3)(y1-y2+y3)(y1-y2-y3)

shows that P(Z)=q_*+q_*^2/2-1=0, while Z.Z=q_*. Its real Wick
representative has speed r'(T)=T/r(T)<1. This is a different curve on the
same epsilon-one quartic, not a change of reference geometry or incident wave.

For completeness, on the plane sum y_j=0, y_j^3=(q/2)y_j+e3,
where q=sum y_j^2 and e3=y1y2y3. Consequently

    grad P(Z)=2(1+q_*)Z+4 sqrt(3)e3 n,
    e3=sqrt(2/3) r(T)(q_*+4T^2)/6,
    chi(Z)=4q_*(1+q_*)^2+48e3^2>0.                           (W2)

Noncharacteristicity here is only a checked geometric fact; it is not a
continuation argument. Signed coordinate permutations preserve P. They allow
the choice of b with delta.b<=-1/sqrt(2), for the ORIGINAL real unit delta:
if A>=B>=C are its absolute coordinates, (A+B)^2>=A^2+B^2+C^2=1.
Choose the two signs so their contribution is negative. Transform a,n with
the same symmetry. Thus the original plane, including its real phase, is

    p(Z(T))=exp(i kappa (delta.a)r(T)-kappa(delta.b)T),
    |p(Z(T))|>=exp(kappa T/sqrt(2)).                         (W3)

No scattering experiment at a new incident direction has been introduced.

## 2. A uniform source estimate, with no incidence exclusion

Let E be any fixed task-admissible smooth obstacle, Gamma its entire real
boundary, and gamma its ACTUAL normal derivative. C048 Appendix F gives the
actual smooth exterior solution and hence gamma in C-infinity(Gamma). The
real norm ||gamma||_infinity used below is this physical trace norm; no
unknown complex continuation norm is substituted. Let

    M=max(1,sup_Gamma |v|),
    C_E=q_*+M^2+2(sqrt(1+q_*)+1)M.

For T>=1 the exact target-source square is

    q_T(v)=q_*+|v|^2-2r(T)a.v-2iT b.v,
    |q_T(v)|<=C_E T.                                      (W4)

Set Q_T=q_T/T. On the compact real source wall it converges in C1 to
Q_infinity=-2a.v-2i b.v. For every real unit normal nu,

 |grad_Gamma Q_infinity|^2
    =4(2-(nu.a)^2-(nu.b)^2)>=4.                            (W5)

Thus at every source point one REAL source coordinate derivative is nonzero
after multiplication by a suitable complex unit beta. Cover Gamma by finitely
many relatively compact real coordinate rectangles (s,t). Shrink them so
that, on rectangle j and for every T>=T_E,

    |partial_s Re(beta_j Q_T)|>=c_j>0.                     (W6)

All constants are furnished by the actual compact real surface charts:
the C1 convergence in (W4), the coordinate Jacobians, and the positive lower
bounds obtained from (W5). For example the ambient gradient error is bounded
by 2M/T+q_*/T^2. No regularity of an unknown complex source surface is used.
Use absolute Jacobian bounds J_j and t-interval lengths ell_j. Monotonicity
in s, |Q_T|>=|Re(beta_j Q_T)|, and |Q_T|<=C_E give, for 1<p<2,

 integral_Gamma |Q_T|^(-p/2)dS
 <= A_p := sum_j (J_j ell_j/c_j)
                  2 C_E^(1-p/2)/(1-p/2).                 (W7)

Overlaps only enlarge this upper bound. In particular

 integral_Gamma |q_T|^(-1/2)dS
 <= |Gamma|^(1-1/p) A_p^(1/p) T^(-1/2).                  (W8)

This includes every multiple, tangential, glancing and nonisolated contact.
It does not assume that the incidence set is finite or removable from a
collar. The zero set has surface measure zero by (W6) and Fubini. Both real
coordinates and the complete surface Jacobian have been retained.

For either square-root sheet and either kernel phase,

 |exp(+-i kappa sqrt(q_T))/(4pi sqrt(q_T))|
 <= exp(kappa sqrt(C_E T))/(4pi sqrt(|q_T|)).              (W9)

Combining (W8)-(W9) bounds the actual canonical layer by

 |S_E^W(T,r(T)a)| <= B_E T^(-1/2) exp(kappa sqrt(C_E T)),
 B_E=||gamma||_infinity |Gamma|^(1-1/p) A_p^(1/p)/(4pi).    (W10)

The incoming kernel with the actual conjugate density obeys the same bound.
This is an estimate using actual smooth real-source data and actual real
geometry, not a claimed analytic norm or a numerical certificate.

## 3. Planar components and identification of the canonical value

Here S_E^W means exactly the symmetric real Wick prescription of journal024,
defined before restriction to the curve. Write v=v_h+h b, h=b.v, and take
horizontal Fourier transform in b-perpendicular space. With
omega=sqrt(kappa^2-|xi|^2), Im omega>=0, its kernel for h!=0 is

    Khat_h(T,xi)=i exp(i omega|h|)exp(sign(h)omega T)/(2omega).

The actual h=0 surface-measure component uses the average of its two h
boundary values; it is not discarded. For h=0 and q>0 this is the ordinary
outgoing value exp(i kappa sqrt(q))/(4pi sqrt(q)). For q=-tau^2<0 the two
values and their average are

    K_0+ = i exp(kappa tau)/(4pi tau),
    K_0- =-i exp(-kappa tau)/(4pi tau),
    K_average=i sinh(kappa tau)/(4pi tau).                (W11)

All obey (W9). Hence (W10) also includes an open planar source patch, a
positive-measure flat set, or any mixture of them with the rest of Gamma.
The actual gamma on those sets is unchanged.

To check that this absolutely convergent pointwise integral represents the
Fourier-defined distribution, first split the finite source measure into
h>0, h<0, h=0. On a compact target region with T bounded away from zero,
the target kernel is uniformly locally integrable as h tends to zero:
near its possible lightcircle the radial target derivative of q is nonzero,
so the elementary one-variable |q|^(-1/2) bound is integrable. Away from
that circle there is a uniform gap. The exponential factor is bounded on
each such compact target/source set. Fubini therefore applies to the two
open half-source measures. For the h=0 component, translate that component
by +-epsilon b and average. The same local integrability bound and the
known distributional kernel boundary values give (W11) in the limit.

For the actual point values near the large-T curve, (W6)-(W7) remain uniform
on a sufficiently small full REAL Wick target neighborhood and under those
small source translations: their limiting complex tangential derivative
is unchanged up to a small error. Thus the source integrands are uniformly
L^p for some p>1. They converge almost everywhere off the measure-zero
incidence set. Uniform integrability proves convergence of the pointwise
integrals and their continuity in that target neighborhood. They are the
continuous representative of the above distribution. This argument keeps
the entire planar source component and never assumes transverse source
sections are regular. It claims no factorial or all-derivative estimate.

In particular one must NOT apply the incoming integration-by-parts jet
argument across a negative-q source cut without its jump terms. The present
proof only uses absolute integrability, the exact two boundary values and
the complete actual source measure.

## 4. Consequence and exact novelty boundary

Define the full sharp first by u^sharp(y)=conjugate(u(conjugate(y))). Its
canonical prescription uses p^-=exp(-i kappa delta.y) and the incoming
kernel with conjugate gamma. The outgoing phase chosen in (W3) suffices:

 |U_E^W(Z(T))|
 >= exp(kappa |delta.b|T)-B_E T^(-1/2)exp(kappa sqrt(C_E T))
 >= (1/2)exp(kappa |delta.b|T)                             (W12)

for all sufficiently large T. This holds for the actual K as well as every
fixed E. No equal-data premise was needed for the source bound.

If an equal-data D has a legitimately visible reference patch at Z(0),
with that point and a neighborhood in G_D and the exterior-K collar in
the common infinity component, its actual full germ vanishes on P=0 there.
This visible-start premise is paid in the strictly nested diagnostic but
not for an arbitrary hidden patch. For sufficiently small T all original
source squares near Z(0) have positive real part, so the canonical field
agrees with that actual full germ and is zero on this curve initially.
It cannot remain the holomorphic zero-wall continuation for the entire
curve, by (W12). The canonical trace must cease to propagate that analytic
zero identity somewhere. This is not an actual solution singularity theorem.

More generally (W10) is uniform over arbitrary measurable assignments of
the two root sheets on the ORIGINAL real source wall with total absolute
coefficient bounded by N(T), after multiplying its right side by N(T).
Thus a zero-wall representation of that restricted form along this curve
would require

 N(T)>= B_E^(-1) T^(1/2)
          exp(kappa |delta.b|T-kappa sqrt(C_E T)).        (W13)

This does not show that an actual transported full Green cycle has that
restricted form. In particular moved-source double layers and their
nonzero value traces are not a bounded sheet relabelling of gamma dS.
No missing double-layer term has been estimated by (W10).

The new calculation pays the integrated bound through ALL original real
source incidences, including planar patches. Its global zero-failure
conclusion is METHOD CALIBRATION: C142 already forbids the old full-product
extension, and another curve proving canonical zero failure is not a new
original-D exclusion. Equations (W12)-(W13) do not supply a new necessary
condition on D without a theorem identifying its continued full cycle.
No packet007 is proposed and no novelty or terminal uniqueness claim is made.

## 5. First open arrow and next concrete test

The first open arrow remains the SAME full zero-wall germ after005 -> a paid
later full-source cycle/branch law with its own original-plane far estimate.
The actual canonical formula cannot substitute for that law. The next test
is the actual full-Green difference between the canonical trace and the
continued zero germ at the later glancing configuration of028: determine
whether the moved value trace contributes an independent term not fixed by
AS1, rather than repeat a single-layer cut normalization. Until that term
is computed, (W13) only constrains a hypothetical representation class.

Dependencies actually used: elementary quartic identities and finite real
charts; actual C048 smooth trace existence; complete kernel and canonical
Fourier calculations in journals023-024, read again in full. Coordinator037
was read as a separate resonance warning, not as a premise of this proof.
No new external theorem, numerical scan, model role, review, or timer was used.
