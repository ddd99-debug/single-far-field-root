# Full transpose test at the original critical set

AUTHOR DERIVATION v2 — UNVERIFIED, max controlled round9.
This is separate from the accepted round8 proposition and is NOT submitted.
The exact round8 payload was accepted as fact 9777c4cd61c4e2fd; complete
receipt/readback is in ../round9_verify/. This v2 adds the actual-source
nonvanishing test in Section 5a. It changes no accepted payload.
It changes no physical source, wall, frequency, direction or measurement.

## 1. Exact question and domain

Fix the same original strictly nested matching CB pair, arbitrary k>0,
d in S² and coefficient-one plane p(x)=exp(ik d·x) as in fact
ccec61f8b1a236b2. Put U=U_-, q=∂nu_- U, r=∂nu_+ U,
Omega=D_+ minus closure(D_-), and L=Delta+k². Both normals point out
of their materials. The full outgoing inner Dirichlet Green kernel G
satisfies L_z G(z,x)=-delta_x; P(x,y)=∂nu_y G(x,y).

Let S be a proper closed subset of the original Gamma_+, contained in
{r=0} when speaking of the critical-set case. Let lambda be a complex
intrinsic surface distribution supported in S. The real functional is
ell_lambda(w)=Re<bar(lambda),w>. Its potential and inner derivative are

 Z_lambda(z)=<bar(lambda(x)),G(z,x)>,
 s_lambda(y)=∂nu_- Z_lambda(y).

They are smooth near the complete inner wall, which is a positive
distance from S. The field is outgoing off S and has zero inner trace.
Define the REAL objects

 K_lambda=Re(q s_lambda) on Gamma_-,
 C_lambda=Re(r bar(lambda)) as a distribution on Gamma_+.

The complete transpose equations are K_lambda=0 and C_lambda=0.
Support on {r=0} alone does not imply the second equation for derivatives
of delta functions. We retain it throughout.

For real smooth h,g on the ORIGINAL inner/outer walls, the exact accepted
formula is

 ell_lambda(Vh+rg)=-integral_Gamma_- h K_lambda + <C_lambda,g>.       (T1)

Here v_h is the actual outgoing shape derivative with inner value -hq,
and Vh=v_h|Gamma_+. In particular the first equation means zero pairing
against EVERY real physical speed h, with its prescribed source -hq.
It is not the complex equation s_lambda=0. Complexifying h in (T1) would
change the authorized physical control space.

This is also stronger than the separate smooth-lifting criterion:
there each divisor kernel need only annihilate
H0=closure_L2(ker A intersect C-infinity_R), not every inner speed.
No conclusion about one of these quantifiers is silently transferred
to the other.

## 2. What the point sector already requires

At a critical point x0 take lambda=c delta_x0 with c complex. Then
C_lambda=0, and

 K_lambda(y)=Re(bar(c) q(y)P(x0,y)).

Consequently a nonzero such lambda belongs to the full transpose kernel
if and only if the actual real map h -> v_h(x0) fails to have rank two.
Accepted fact ccec61f8b1a236b2 proves its rank is at least one. Thus:

 * rank two at x0 excludes every nonzero point multiplier there;
 * rank one supplies its one-real-dimensional annihilator.

This is an exact CONDITIONAL reduction, not an assertion that rank one
occurs at an actual matching pair. The accepted generic-fluid rank-two
statement does not settle the rank on a prescribed critical wall set.

It also shows that support and the outer equation do not automatically
give the inner equation. Since rank is at least one, choose a real
control h0 with w=v_h0(x0) nonzero and choose c=w. Then
ell_lambda(Vh0)=|w|²>0, hence K_lambda is not identically zero.
This conditional construction uses the actual Green source and does not
construct a physical obstacle pair. It distinguishes the new inner test
from the automatic support and shell identities.

Higher point jets and distributions spread over S impose collective
relations. Rank two at every individual point would not by itself prove
injectivity on all such distributions.

## 3. Direct attempt A: the complete mixed commutator identity

Let X be any real compactly supported smooth ambient vector field, and
write h=X·nu_- and g=X·nu_+. Put T=X·grad U. Since U is homogeneous
and smooth in the original fluid,

 L T=[L,X·grad]U
    =2 sum_ij (∂i Xj)(∂ij U)+sum_j(Delta Xj)(∂j U).

The bilinear Green identity, with the singular surface source retained,
gives

 <Z_lambda,[L,X·grad]U>
       =integral_Gamma_- h q s_lambda - <bar(lambda),r g>.          (T2)

The first pairing is the distributional volume pairing; its smooth
test factor is compactly supported in the closure of the fluid and Z
is smooth at the inner boundary. There is no singular self-product.

To check the signs, integrate Z L T - T L Z on a large inner exterior
truncation. The surface source LZ=-bar(lambda)delta_Gamma_+ contributes
+<bar(lambda),T|Gamma_+> to the left. On Gamma_-, the fluid normal is
-nu_-, Z=0, and the boundary Wronskian is T s_lambda=h q s_lambda.
There is no outer-sphere term because X is compactly supported. Rearrange.

Taking real parts,

 Re<Z_lambda,[L,X·grad]U>
       =integral h K_lambda - <C_lambda,g>.                       (T3)

Both full transpose equations therefore force this mixed volume pairing
to be zero for every X. This is a genuine equivalent representation of
the two wall equations, not a positive radiation identity.

For an undifferentiated description define the bilinear stress tensor

 S_ij(U,Z)=∂i U ∂j Z + ∂j U ∂i Z
           -delta_ij(grad U·grad Z-k² U Z).

Products with U are distributionally defined since U is smooth across
the outer source wall. Direct differentiation gives

 div S=(LZ)grad U=-bar(lambda) r nu_+ delta_Gamma_+.

The real part vanishes when C_lambda=0. At the inner wall its material
normal traction is Re(S nu_-)=K_lambda nu_-. Thus, under BOTH equations,
the real tensor extended by zero through the inner material is
distributionally divergence-free on all of R³. This tensor is mixed in
the two different fields U and Z. It is not the Hermitian stress or
positive flux of Z paired with itself. Neither its trace nor its
contraction against a general strain has a fixed sign.

The tempting additional step, “this mixed conservation law makes the
outgoing energy of Z vanish,” has no justification in (T2)-(T3).
The prescribed U remains in the volume integrand.

## 4. The actual inner-source phase does not continue for free

The accepted collar formula of ccec61f8b1a236b2, applied with its scalar
c=i, is applicable because Z_lambda is a smooth homogeneous Dirichlet
field in a whole inner collar. From K_lambda=0 it gives, in Fermi
coordinates y+t nu_-(y),

 Re(U Z_lambda)
       =(t^4/3) Re(grad_Gamma q · grad_Gamma s_lambda)+O(t^5).       (T4)

On a patch q!=0, write s_lambda=i mu bar(q), with mu real smooth.
This follows from q s_lambda being purely imaginary. Then

 Re(U Z_lambda)
       =-(t^4/3) j_q·grad_Gamma mu+O(t^5),
 j_q=Im(bar(q)grad_Gamma q).                                      (T5)

If mu extends smoothly across the whole closed inner wall, the integrated
leading coefficient is +(1/3)integral mu div_Gamma j_q. Neither that
extension nor zero surface divergence is assumed. The accepted physical
current identity retains the surface divergence through the normal
current, so it does not remove this term.

This is a calculation for the ACTUAL q. It does not replace it by freely
specified complex Cauchy data. The local flat-wall countertest already
contained in ccec's proof shows only that a general boundary phase relation
does not propagate to the collar. It does not refute the original-pair
implication, and no new physical counterpair is attempted here.

## 5. Direct attempt B: keep the complete conjugation/radiation term

First a mixed Green identity exhibits the mismatch without any local
division by q. For a real smooth physical speed h let F_vh be the FF4
far field of v_h and F_lambda that of Z_lambda. Green's identity between
Z_lambda and bar(v_h), on a large truncated inner exterior and with
the outer source retained, gives

 <bar(lambda),bar(Vh)> + integral_Gamma_- h bar(q) s_lambda
       =-(ik/(8 pi²)) integral_S² F_lambda bar(F_vh).               (T6)

Indeed the inner boundary Wronskian is -h bar(q)s_lambda.
The outgoing/incoming outer Wronskian is
-2ik/(16 pi²) times the displayed far-field integral.
The volume source pairing is <bar(lambda),bar(Vh)>.
This fixes every sign and the FF4 normalization.

Contrast the two conjugations in (T1) and (T6). The inner transpose kills
Re(q s_lambda), whereas (T6) contains bar(q)s_lambda. Likewise the outer
transpose kills Re<bar(lambda),r g>, whereas for a matching trace
Vh=-rg the conjugated term uses bar(r)g. These are different quantities
for the actual source. No constant phase for q or r is allowed; ccec
proves that neither has a constant complex phase on a nonzero open patch.

Put c_k=k/(16 pi²) and I_h=integral F_lambda bar(F_vh). Then the real
and imaginary parts of the COMPLETE surviving identity are

  2 c_k Im I_h
     =Re[<bar(lambda),bar(Vh)>+integral h bar(q)s_lambda],
 -2 c_k Re I_h
     =Im[<bar(lambda),bar(Vh)>+integral h bar(q)s_lambda].           (T7)

The mixed radiation I_h has no fixed sign. Neither full transpose equation
sets the right-hand sides to zero. This is the precise conjugation term
that cannot be discarded in an attempted energy cancellation. It is not
the old automatic unweighted shell pairing.

A useful exact form of the remaining SELF-radiation uses only smooth
kernels. Let H(x,z)=Im G(x,z), which is real symmetric and smooth through
the diagonal, and define the smooth physical Green test field

 R_lambda(z)=<lambda(x),H(z,x)>.

The Green identity for two point sources, extended by distributional
pairing, gives

 H(x,z)=c_k integral_S² Psi(theta,x) bar(Psi(theta,z)) dtheta,
 Q_rad(lambda)=<bar(lambda(x)) tensor lambda(z),H(x,z)>
             =c_k ||F_lambda||².                                (T8)

Here Psi is the FF4 far field of G(.,x). The proof is the full
outgoing/incoming Wronskian computation, with two point delta sources;
Im(exp(ik|x-z|)/(4pi|x-z|)) is smooth at the diagonal and the inner
Dirichlet correction is jointly smooth on separated compact fluid sets.
Thus no undefined trace of a singular Z against its own density is used.
This is the same carrying identity audited in the frozen candidate.

By symmetry of H,

 ell_lambda(R_lambda|Gamma_+)=Q_rad(lambda).                       (T9)

Combining with the COMPLETE transpose formula rather than discarding it
gives, for EVERY real physical h,g,

 ell_lambda(R_lambda|Gamma_+ + Vh + rg)
    =Q_rad(lambda)-integral h K_lambda+<C_lambda,g>.                (T10)

Consequently under BOTH equations the right side is exactly
Q_rad(lambda), not zero. Strictness for a nonzero proper-support lambda
is supplied by accepted fact 9777c4cd61c4e2fd, part 5. Its exact full proof,
source metadata and native readback have been checked. Thus this term is
strictly positive for every nonzero lambda in the stated support class.

Why is R_lambda not an allowed outgoing control for free? Conjugations
give the exact identity

 R_lambda=(Z_bar(lambda)-bar(Z_lambda))/(2i).                      (T11)

It solves homogeneous Helmholtz through the outer wall and is zero on
Gamma_-, but it contains an incoming wave. In FF4 form its asymptotic is

 R_lambda(R theta)
   =[exp(ikR) F_bar(lambda)(theta)
        -exp(-ikR) bar(F_lambda(theta))]/(8 pi i R)+O(R^-2).       (T12)

The incoming amplitude is i bar(F_lambda)/2. If F_lambda is nonzero,
R_lambda is not outgoing, even though its inner trace is zero.
Outgoing uniqueness therefore cannot identify it with the h=0 physical
shape field. Nor has its OUTER TRACE been shown to belong to the real
range, or range closure, of B.

In fact, conditionally on a nonzero proper-support full annihilator and
strict radiation, (T10) proves that this explicit trace lies OUTSIDE
closure Ran B in C-infinity. If |ell_lambda(w)|<=C||w||_C^N for a fixed
finite order N and C>0, then

 inf_(h,g real smooth)
 ||R_lambda|Gamma_+-(Vh+rg)||_C^N >= Q_rad(lambda)/C > 0.           (T13)

This is a precise conditional range obstruction, not a contradiction to
any proved source theorem. It identifies the extra range assertion that
would actually consume strict radiation.

The original plane supplies only Psi(-d,x)=U(x), so
F_lambda(-d)=<bar(lambda),U|Gamma_+>=0 for EVERY lambda on Gamma_+.
That angular zero says nothing about the norm in (T8), or about (T12)'s
nonzero incoming amplitude. No additional incident data have been used.

## 5a. The remaining mixed radiation is nonzero on actual source controls

There is a sharper actual-source test. Fix ANY nonempty open patch Sigma
of the original inner wall. For a nonzero lambda with proper outer
support, the complex functional

 h in C_c-infinity(Sigma;R) -> I_h=integral_S² F_lambda bar(F_vh)

is NOT identically zero. This assertion is within this unverified author
derivation; its carrying prior facts are ccec61f8b1a236b2 and
9777c4cd61c4e2fd.

Proof. The smooth-kernel factorization (T8), conjugated using the reality
of H and differentiated at the inner wall, gives

 c_k I_h=-integral_Gamma_- h bar(q) ∂nu_- bar(R_lambda).            (T14)

One can also check (T14) directly by substituting
F_vh(theta)=-integral h q ∂nu_- Psi(theta,.) into I_h and using
bar(R_lambda)(y)=c_k integral F_lambda(theta) bar(Psi(theta,y)).
All pairings are on positively separated compact source sets; smooth
angular bounds permit the exchanges and the boundary derivative.
The actual q remains inside the source integral.

If I_h=0 for every real h supported in Sigma, its smooth complex kernel
bar(q)∂nu_-bar(R_lambda) is zero there: test its real and imaginary
parts separately with REAL smooth bumps. Fact ccec ensures that q is
nonzero on some smaller open patch. On that patch R_lambda has both
zero Dirichlet trace and zero normal derivative. Its global homogeneous
Helmholtz equation in G_- follows because H is smooth with zero imaginary
source. The zero-Cauchy extension and connected continuation supplied by
ccec therefore imply R_lambda=0 on all of G_-.

Equation (T9) would then give Q_rad(lambda)=0, contradicting strict
proper-support radiation in fact 9777c4cd61c4e2fd. This proves (T14)'s
nonvanishing assertion.

In particular at least one of the two real functionals Re I_h and
Im I_h is nonzero on every patch. That nonzero functional takes both
signs because h and -h are both allowed real speeds. This conclusion
does NOT say both components are nonzero, does NOT infer a positive
lower bound on any specified h, and does NOT use a complex speed ih.

Consequently a hypothetical nonzero full-transpose lambda does not
merely leave an unspecified possibly-zero cross term in (T6): some
ACTUAL inner speed, supported in any chosen open patch, has I_h!=0.
Under that hypothetical full-transpose multiplier, the unbarred real
transpose vanishes while the conjugated pairing detects a radiating direction. An argument claiming that the complete
transpose cancels (T6) for ALL real physical h would need an additional
input and would then force lambda=0 by this test. That additional
cancellation is exactly what has not been proved.

## 6. Honest endpoint

The proper-support self-radiation theorem does not, by itself, discharge
the full fixed-source transpose. The actual-source calculation leaves:

 * the unsignable mixed radiation and phase-conjugation terms (T6)-(T7),
   with nonzero response on actual controls in every inner patch by (T14);
 * the positive self-radiation pairing (T9)-(T10), whose test field has the
   explicitly nonzero incoming component (T12) and no earned membership
   in the real outgoing control range.

The sought assertion K_lambda=C_lambda=0 with proper critical support
implies lambda=0 remains UNPROVED here. It is not declared false. Even its
point-mass sector requires actual rank two at critical targets, beyond
the accepted generic-fluid statement. No nonzero full-transpose multiplier
at an original matching pair has been constructed.

The two failed method steps are now explicit: replacing a mixed bilinear
stress by a positive self-energy, and treating a zero-inner-trace standing
Green field as an outgoing shape field. Both omit a displayed term or
condition. A proof of the actual range inclusion for R_lambda (or another
source-specific way to cancel (T7)) would be a new input. It cannot be
assumed from support positivity, complete-shell nonradiation or the fixed
backward angular zero.

There remains a separate original-pair/global consumer even if this
transpose injectivity were proved. It would be a control-range statement,
not exclusion of an isolated equal-data pair. The prescribed-source zero
mode of fact2abf707933a28273 is unchanged. General N/X/CB/SC remain OPEN.
