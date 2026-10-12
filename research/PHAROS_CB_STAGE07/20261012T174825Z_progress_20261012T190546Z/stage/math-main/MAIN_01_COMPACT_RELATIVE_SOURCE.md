# Main01 — compact relative field and the actual hidden-fluid energy load

AUTHOR / UNVERIFIED stage07 synthesis, not an accepted predecessor.
The fixed original k,d,p and both complete own-exterior fields are retained.
This is the geometric counterpart of A's boundary elimination. The
distribution and energy identities below are interfaces to the hard sign
problem, not a claim that rewriting it proves A1/A2. Fact/memory search
preceded this note; ccec/2ab/e1a and the old source/stress notes remain
overlap guards. No mathematical computation or physical counterpair.

## 1. Zero extension keeps every original wall and actual source

Let G_j=R^3\closure(D_j), U_j=p+s_j, and q_j=partial_nu_j U_j, with nu_j
material-outward. Define w_j=U_j on G_j and zero on closure(D_j).
The complete zero Dirichlet trace and smooth one-sided regularity make
w_j locally H1 and continuous, with piecewise bounded gradient on each
compact set. No analytic continuation through material is asserted.
For a compact smooth test phi, integration by parts on the actual G_j
uses its inner integration normal -nu_j and gives

    <(Delta+k^2)w_j,phi> = integral_Gamma_j q_j phi.           (1)

Indeed U_j partial_n phi vanishes on the wall while
-phi partial_n U_j=phi q_j. Put mu_j=q_j delta_Gamma_j.
For the outgoing fundamental solution Phi_k with L Phi_k=-delta,
S mu=Phi_k*mu, the difference w_j-p is outgoing and satisfies
L(w_j-p)=mu_j. Hence

    w_j=p-S mu_j.                                           (2)

The homogeneous outgoing difference between the two sides is zero by
the usual exterior uniqueness/entire continuation already used in the
physical entrance. This is a reconstructed distributional use, not a
scope enlargement of the nested statement ccec by citation.

Now h=w_1-w_2 is compactly supported: the actual fields agree in the
unbounded common component E and outside a sufficiently large sphere.
It satisfies

    Lh=mu_1-mu_2,  h=S mu_2-S mu_1.                         (3)

In particular, for any smooth entire Helmholtz solution z,
<mu_1-mu_2,z>=<h,Lz>=0, with a cutoff identically one on the compact
support. This is the full nonradiating relative-source condition, not
mu_1=mu_2. Neither mu_j nor its real/imaginary part is positive.
No inverse on an interior eigenkernel has been taken.

## 2. The actual relative energy is a hidden-fluid cross pairing

Testing (3) with conjugate(h), justified by the compact H1 field and
the continuous surface traces, gives the real identity

    Q(h):=integral_R3 (|grad h|^2-k^2|h|^2)
       = Re integral_Gamma_1 q_1 conjugate(w_2)
         + Re integral_Gamma_2 q_2 conjugate(w_1).            (4)

The own traces w_j|Gamma_j are exactly zero; the opposite traces have
NOT been set to zero. A direct smooth truncation gives the same result
without treating a surface density as an L2 volume source. The imaginary
part of the full pairing is zero, but that does not determine its real
sign. Formula (4) retains the complete relative-source nullspace.

The nonzero cross traces in (4) can only occur on boundary portions
adjacent to bounded components H of G_1 intersect G_2. To check this,
take x on Gamma_1 away from wall intersections. If x lies in D_2, w_2=0.
If x lies in G_2 and the nearby G_1 side belongs to E, then U_2=U_1
on that side and its trace at x is zero. If the side belongs instead
to a bounded common-fluid component, this argument is unavailable and
w_2 must remain. The coincident/intersection points have zero opposite
trace whenever they lie on the other wall; they introduce no omitted
surface term. Interchange indices for Gamma_2. Thus hidden-fluid
coupling is an explicit source in the relative quadratic form, not
something supplied by same far fields.

If there is NO bounded common-fluid component, the right side of (4)
vanishes and Q(h)=0. This additional condition is not imposed in the
main problem. Even in that case it gives a real-frequency null energy,
not coercivity: h is carried by the two difference regions. On each
region it is the signed actual U_j satisfying Helmholtz, with zero
trace on both bounding original walls. A Poincare estimate strong enough
to force h=0 would need the corresponding strict spectral inequality;
no such spectral gap is an original hypothesis. The equality Q(h)=0
must therefore be kept when A eliminates a boundary block. It cannot
be replaced by positivity of an inverse.

## 3. What subtraction pays and what it cancels

Let T_j=2 Re(grad U_j tensor conjugate(grad U_j))
-(|grad U_j|^2-k^2|U_j|^2)Id. The compact relative stress is

    T_rel=1_G1 T_1-1_G2 T_2,
    div T_rel=nu_1 |q_1|^2 delta_Gamma1
                         -nu_2 |q_2|^2 delta_Gamma2.         (5)

The sign follows from grad(1_Gj)=nu_j delta_Gammaj and
T_j nu_j=nu_j|q_j|^2 on the zero wall. For any smooth V,

    integral_Gamma1(V.nu_1)|q_1|^2
       -integral_Gamma2(V.nu_2)|q_2|^2
       =-integral_R3 T_rel:DV.                              (6)

T_rel vanishes on ALL E, including the complete positive local collar.
It is T_1 in G_1 intersect D_2, -T_2 in G_2 intersect D_1, and the
difference T_1-T_2 in each hidden common-fluid component. Every one
of these pieces is retained in (6); no positive local collar term
survives this subtraction.

More explicitly put m=w_1+w_2. Algebra gives

 T_rel = Re(grad h tensor conjugate(grad m)
                  +grad m tensor conjugate(grad h))
         -Re(grad h.conjugate(grad m)-k^2 h conjugate(m))Id.  (7)

This is bilinear in the compact difference and the full sum, not the
positive energy tensor of h. On the common collar h=0 but m=2U.
A constant linear combination alpha T_1+beta T_2 which cancels the
common full far-field stress has alpha+beta=0 and therefore cancels
the same local collar stress. Variable coefficients leave their full
gradient load. This identifies a specific failed cancellation step;
it does NOT prove all global geometric estimates impossible.

## 4. The next hard comparison, not an early-stop conclusion

Equations (4) and (7) specify what A's actual boundary quadratic must
retain when it tries to compare the finite L to Fwd. They rule out
only silently dropping hidden cross traces or declaring the actual
nonradiating block positive. The next step is to compare the mixed
cross pairing in (4), together with the complete source vector, on
the ACTUAL two-wall compatible kernel; its real part is the potential
negative contribution. A norm bound on arbitrary densities would
miss precisely the original-source correlation.

Main's next geometric attempt will test a weighted real/imaginary
polarization of (4) against the source-matched translation derivative,
retaining the boundary derivatives and any interface contribution.
The goal is an independent signed term that could be compared with
Fwd, not another copy of the zero-force difference (6). If it gives
only that difference, change the polarization or boundary test rather
than end the stage. The actual global sign remains unproved. The
21:48:25.925401UTC absolute stop and19:08 method-adjustment gate remain.

## 5. A complete source-dependent phase-current tensor on each original wall

The next calculation supplies a signed original-source quantity beyond
merely naming L. It is AUTHOR/UNVERIFIED, not asserted novel. It follows
from the full outgoing translation derivatives; the general Green/control
facts were searched before this derivation, and no new gate is requested.
Keep a REAL constant b, h_b=b.nu, b_T=b-h_b nu on one complete original
wall, and H=div_Gamma nu. Set

    v_b=ik(d.b)U-b.grad U.

Its plane part cancels exactly. Its outgoing far field in FF4 is
F_b(omega)=ik[(d-omega).b]F(omega), and its complete Dirichlet trace is
f_b=-h_b q. On the original smooth wall,

    partial_nu v_b = ik(d.b)q - b_T.grad_Gamma q + H h_b q.   (8)

Here Hess(U)(nu,tau)=partial_tau q, while the Helmholtz equation and
zero trace give partial_nu^2 U=-Hq. These are genuine one-sided derivatives
on the own exterior, not arbitrary Cauchy data.

For an outgoing homogeneous v with complete wall trace f, the full
Green pairing with the actual U gives

    integral_Gamma f conjugate(q)
       = F_v(d) - ik/(8pi^2) integral_S2 F_v conjugate(F).    (9)

A direct check of the source term: on a large sphere the plane part of
integral[conjugate(U)partial_R v-v partial_R conjugate(U)] is -F_v(d),
by the outgoing Green representation against the entire conjugate plane.
Its conjugate-scattered part is ik/(8pi^2) integral F_v conjugate(F).
The inner fluid normal is -nu, so the wall pairing is the negative of
that outer Wronskian. No incident term is omitted. This reconstructs the
single-own-exterior argument at X scope rather than assuming the nested
ccec statement changed its quantifiers.

Since F_b(d)=0, (9) implies the full vector-force identity

    integral_Gamma (b.nu)|q|^2
       = -k^2/(8pi^2) integral_S2 [(d-omega).b]|F|^2.        (10)

The outgoing energy identity for v_b also gives

    Im integral_Gamma conjugate(f_b) partial_nu v_b
       = k/(16pi^2) integral_S2 |F_b|^2.                    (11)

To see the sign, integrate |grad v_b|^2-k^2|v_b|^2 on its own truncated
exterior: the imaginary outer sphere flux equals the imaginary inner
wall expression with material-outward nu. The outgoing leading radial
derivative is ik v_b, giving the printed FF4 coefficient. Combining
(8)--(11), with all real curvature terms retained before taking Im,
produces

 integral_Gamma (b.nu) Im[conjugate(q) b_T.grad_Gamma q]
   = k^3/(16pi^2) integral_S2
                   [(omega.b)^2-(d.b)^2]|F(omega)|^2.       (12)

Indeed the wall expression in (11) is
-k(d.b) integral h_b|q|^2 + integral h_b Im(conjugate(q)b_T.grad q),
and [(d-omega).b]^2-2(d.b)[(d-omega).b]
=(omega.b)^2-(d.b)^2. This cancellation uses the COMPLETE source-matched
force formula, not a discarded cross term.

Put J_q=Im(conjugate(q)grad_Gamma q), which is a globally smooth tangent
vector even at zeros of q, with no phase division. Polarizing (12) for
all real b gives a real symmetric matrix identity

    M_j := integral_Gamma_j sym(nu_j tensor J_qj)
      = k^3/(16pi^2) integral_S2
                          (omega tensor omega-d tensor d)|F|^2. (13)

Sym means (A+A^T)/2. In particular trace M_j=0, as required by nu.J_q=0.
The two complete original walls have exactly the SAME matrix. For a
nonempty sound-soft obstacle F is nonzero: otherwise its outgoing part
vanishes and the nonvanishing unit plane cannot have zero wall trace.
Smoothness then prevents |F|^2 being supported on a great circle or on
only two directions. Therefore

    d^T M_j d < 0,
    b^T M_j b > 0 for every nonzero b perpendicular to d.    (14)

Thus the complete matrix has two positive and one negative eigenvalue.
This is a precise SOURCE-imposed sign structure of the wall phase-current
moment, with every q zero retained. It is not positivity of L, a conclusion
about pointwise phase, or an implication from local small cap data.

## 6. How this becomes the next joint-wall comparison

An independent geometric restriction that M_j is nonnegative in the
incident direction would contradict (14) and would be an allowed weaker
source separator under formalTASK, without proving A1 verbatim. It is
NOT assumed or proved here. The usable source target is now explicitly

    integral_Gamma_j (d.nu_j) J_qj.d_T < 0,

with a strict quantitative far-field value, rather than an unspecified
negative L. A can test this quadratic on its actual joint boundary kernel;
B can polarize its rotation derivative with these v_b and retain the
full mixed outgoing Gram form. Neither operation may delete the complete
wall outside the collar or substitute arbitrary densities.

Main will compare the difference of (13) through the actual compact
relative field and its interface terms. If that merely repeats equality
of M_1 and M_2, the next task is a new weighted test on the actual joint
kernel, not a claim of separation. No factor theta<1 has been obtained.
This is continued hard-source work within the same stage, not a new
illumination, a standalone submission or an early-stop trigger.

## 7. Executed spatially weighted derivative test: its exact source cost

18:38UTC continuation, AUTHOR/UNVERIFIED. The constant-coefficient
radiation radical in A29 does not apply automatically to a spatially
weighted test. Here is the actual calculation for that next attempt,
including the forcing which must enter the proposed opposite estimate.
The overlap search returned the old complete localization/gauge and
support-plane calculations (including e1a550f65eb9c368, a47c11bc04d476f2
and max19's exposed current cancellation). This is their specific
derivative-current interface, not a novelty or acceptance claim.

Let Y be a smooth real vector field equal to d outside a fixed ball,
let c=Y.d, and put

    D_Y=Y.grad-ik c,   v_Y=D_Y U=D_Y s.

The equality follows pointwise from D_Y p=0, including variable Y.
Thus v_Y is outgoing near infinity, with far field
ik[(omega-d).d]F=-F_d. In the own exterior it has the FULL forcing

 f_Y^vol = L v_Y = [L,D_Y]U
   =2 (partial_i Y_l) partial_i partial_l U
      +(Delta Y_l)partial_l U
      -2ik partial_i c partial_i U-ik(Delta c)U.           (15)

Repeated Euclidean indices are summed. This forcing is compactly
supported. Its contribution from p is exactly zero: the two Hessian/
gradient terms cancel, as do the two Laplacian terms. Neither that
cancellation nor the outgoing far field says that the forcing on s
is zero. Formula (15) includes every finite deformation region.

On the complete ORIGINAL wall, set h_Y=Y.nu and Y_T=Y-h_Y nu.
The original zero trace gives

    f_Y=h_Y q,
    g_Y=Y_T.grad_Gamma q
          +[nu.DY.nu-H h_Y-ik c]q.                       (16)

In particular nu.DY.nu is retained for a non-Killing Y. Applying Green
to the inhomogeneous v_Y on the actual own exterior gives

 E_D = integral_Gamma h_Y[J_q.Y_T-k c|q|^2]
                      + Im integral_G conjugate(v_Y) f_Y^vol. (17)

Here E_D=k/(16pi^2) integral k^2(1-d.omega)^2|F|^2 is fixed
by the unchanged far field. To check the sign, the imaginary part of
integral conjugate(v_Y)Lv_Y is the outer outgoing flux minus
Im integral_Gamma conjugate(f_Y)g_Y. The real curvature and normal-DY
terms in (16) vanish only AFTER taking this imaginary part. All whole
walls and all own-fluid pieces remain in (17).

This puts a spatially weighted attempt beyond A's constant-coefficient
radical into an explicit, source-correct form. The term needing an
independent estimate is the last integral of (17), not an unspecified
change of the far-field norm. It cannot be removed by calling D_Y a
mathematical test rather than a new illumination.

One possible simplification can now be tested completely. Take
Y=chi d, with real smooth chi=1 near infinity, and set
v=(d.grad-ik)U. Then v_Y=chi v and

    f_Y^vol=2 grad chi.grad v+(Delta chi)v,
    Im integral conjugate(v_Y)f_Y^vol
       = integral_G grad(chi^2).Im(conjugate(v)grad v).    (18)

Since div Im(conjugate(v)grad v)=0, the complete flux theorem gives

    Im integral conjugate(v_Y)f_Y^vol
       =E_D-integral_Gamma chi^2
                                  Im(conjugate(f_v)g_v). (19)

Thus the attempted scalar localization of the derivative current
returns exactly (17), not a positive correction. Its direct estimate

 |Im integral conjugate(v_Y)f_Y^vol|
   <=2 ||chi v||_(L2(supp grad chi))
           ||grad chi.grad v||_(L2(supp grad chi))         (20)

is legitimate for the ACTUAL source, but supplies no small coefficient
relative to E_D or Fwd. Shrinking the collar increases grad chi and
does not replace this complete norm by the accepted pressure. For
two own exteriors, the common-field parts of (18) cancel on E;
the symmetric-difference and hidden-fluid parts retain their actual
fields. No sign is gained by subtracting the two copies.

This specifically settles the scalar-cutoff version of the proposed
weighted test. It does not settle anisotropic Y, a geometry-dependent
adjoint construction, or the real joint DtN comparison. The continuing
hard question is an independent bound for the combined full load in
(17), using those original-pair constraints; a choice of chi alone
does not provide it.

## 8. Actual finite-space comparison: the complete skew current is common, not killed

19:03UTC, AUTHOR/UNVERIFIED synthesis following the full A29 natural report.
This section checks a specific proposed annihilation of A29's real
phase-current matrix. Its finite joint-space construction is still an
author result; the calculation below applies to any finite family of
REAL joint fields with the stated complete zero walls and common outer
Cauchy data, so no unverified existence assertion is used as a premise.

Let Psi_(j,a) be such real fields in the two own truncations, with
r_(j,a)=partial_nu_j Psi_(j,a). On the fixed enclosing sphere the fields
and all spatial derivatives agree by continuation through its free
annulus. Put v_(j,a)=d.grad Psi_(j,a). It solves homogeneous Helmholtz,
but its ORIGINAL wall trace is delta_j r_(j,a), not zero. Its normal
trace is d_(T,j).grad r_(j,a)-H_j delta_j r_(j,a). Therefore complete
bilinear Green on each own truncation gives

 2 A_(j,ab)
  := integral_Gamma_j delta_j
         [r_(j,a)d_(T,j).grad r_(j,b)
                      -r_(j,b)d_(T,j).grad r_(j,a)]
   = integral_S_R [v_a partial_R v_b-v_b partial_R v_a].   (21)

The curvature terms cancel antisymmetrically; the normal sign follows
from outer flux minus the material-outward inner flux equals zero.
This is a whole-wall identity, not a trace restriction on an artificial
nodal boundary. It proves A_1=A_2. It does NOT prove either matrix is
zero: the right side is a Wronskian of directional derivatives, whose
own-wall traces are the nonzero quantities just displayed. Applying
Green on the filled difference region gives the matching relation
between its original-wall contributions, not separate annihilation.

For U_j=sum c_a Psi_(j,a), direct polarization gives

 integral_Gamma_j delta_j Im(conjugate(q_j)d_(T,j).grad q_j)
       =c^*(-i A_j)c.                                    (22)

In particular, taking the two real fields Re U and Im U and c=(1,i)
in the actual source case yields twice their skew matrix entry. Formula
(12) gives its strictly negative value. Complex conjugation of the
FIELD coefficients changes the sign of (22). It does not preserve the
same prescribed incoming plane and outgoing condition. Consequently an
inequality on ALL complex coefficient vectors would force A_j=0;
an inequality on the actual c_p must use the source selection essentially.
This explains precisely where the complete source must enter the next
finite-form estimate, rather than treating c as freely optimizable.

There is a second interface check. Finite dimensionality of the joint
zero-wall space does not imply finite dimensionality of all angular
traces obtained by moving a meridian point. Directional derivatives of
its fields have the nonzero wall traces in(21). Likewise a rotation
gives (X.nu_j)r_(j,a), and for the physical outgoing scattered derivative
the FULL trace is (X.nu_j)q_j-Kp. Thus neither derivative operation has
been shown to preserve the joint space. No finite-dimensional short-arc
estimate or constant-coefficient annihilator follows from A29's finite
embedding alone. This is consistent with accepted24e75 and the earlier
actual response-commutator audit, not a way around them.

The completed check rules out that particular Green-annihilation step.
It leaves the source-selected anisotropic/full-load comparison assigned
to A30, and B29's precise new physical source theorem under its sole
native check. Nothing here is a uniqueness conclusion or a new fact.
