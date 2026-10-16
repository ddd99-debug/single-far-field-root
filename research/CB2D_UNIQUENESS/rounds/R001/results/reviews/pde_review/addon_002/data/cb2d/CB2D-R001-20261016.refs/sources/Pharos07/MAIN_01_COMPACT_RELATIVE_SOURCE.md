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

## 9. A source-jet test: finite-order escape is not exclusion of the fixed plane

19:16--19:17UTC, AUTHOR/UNVERIFIED. This is a conditional comparison with
A29's finite joint-space construction, not an accepted lemma or a claim
of novelty. Fact/GM overlap was searched: b94bf5a4f5a56f58 already uses
independence of plane-wave symmetry orbits in a full eigenspace. Here we
check what that independence gives WITHOUT a common obstacle symmetry
and WITHOUT a second measured incident wave.

Fix the enclosing sphere and the actual two original obstacles. Adopt
A29's proposed finite-dimensional joint source range

    W = (Ucal_1-Rcal) K_joint,     dim_C W = m < infinity.

All resonant recovery remains in K_joint. This argument is conditional
on that construction; it does not certify its proof. For any incident
entire Helmholtz field p use the same source map

    b_p = partial_R p - Lambda_out(p|S_R),
    f_p = 2i eta (Lambda_out+i eta)^(-1) b_p.              (23)

Use A29's fixed Sobolev realization of these operators. Only the bounded
projection onto finite-dimensional W is used, not an inverse of the
compact radiation defect. Actual matching means f_p in W.

Take a unit e perpendicular to the fixed d, and put
d(t)=d cos(t)+e sin(t), p_t=exp(ik d(t).x). This analytic family consists
of MATHEMATICAL source tests on the same enclosing sphere. It asserts
no measured equality at t other than zero; we may not differentiate
a two-obstacle matching identity in t.

The nth derivative at zero is P_n(x)exp(ik d.x), where P_n has degree n
and top homogeneous part (ik e.x)^n. Each derivative solves Helmholtz
at the same k. The finite list p_0,...,p_0^(N) is linearly independent:
the highest polynomial degree in a nontrivial relation cannot cancel.

The source map(23) is injective on each such span. If f_v=0 then b_v=0.
The outgoing Dirichlet solution outside S_R has the complete Cauchy
data of entire v. Local uniqueness and continuation identify them, so
v is an entire outgoing Helmholtz field and hence zero. For example,
its regular spherical channel cannot also be a pure outgoing Hankel
channel; the Wronskian is nonzero in each degree. This proves that
f_0,f_0',...,f_0^(N) are independent as well. The standard uniqueness
hypotheses are the same ones explicitly paid in B29. No incoming L2
claim is made for the plane or its differentiated distributions.

If the actual plane matches, f_0 lies in W and is nonzero. There is a
first integer r satisfying

    1 <= r <= m,       h=(I-P_W) f_0^(r) != 0.            (24)

Otherwise m+1 independent vectors would lie in an m-dimensional space.
Analyticity on the fixed sphere and boundedness of the fixed source map
give

    (I-P_W) f_t = t^r h/r! + O(|t|^(r+1)),
    dist(f_t,W)^2 >= ||h||^2 |t|^(2r)/(4(r!)^2)           (25)

for sufficiently small nonzero real t. The constant depends on this
original pair, sphere and tangent. It gives no uniform source estimate
and no small constant for L_j. Similarly at most m distinct plane
directions can have f_d in W: distinct plane waves are independent,
and the same source map is injective on their finite spans. This is
the familiar finite-incidence mechanism, not a fixed-direction theorem.

The actual lesson is precise. Derivative/rotation closure of the
zero-wall joint space cannot be silently inferred: a source-range
defect appears at a finite order(24). B29 gives the actual first
derivative wall sources, but(24) does not identify the first escaping
order for this pair. Closure through all orders would contradict
finiteness; that closure is an unpaid hypothesis.

Also(25) vanishes at t=0. It cannot prove Delta_p>0 at the prescribed
source or A2 at t=0, and cannot turn isolated possible matching
directions into an assertion that none exist. The calculation tests a
finite-space differentiation shortcut and leaves the hard source-
specific complete-load/current comparison open. No neighboring physical
measurement or matching assumption was used.

## 10. A finite joint-field pressure filtration and the full resonant cost

19:23UTC, AUTHOR/UNVERIFIED. Main read the entire A30 working manuscript
through Section9, including its complete forcing and opposite-interface
calculation. This section checks a sharper finite-space version of its
pressure estimate. It is conditional on the precisely stated finite
joint family and analytic local traces below; it does not inherit an
unproved A30 assertion as a fact. Targeted overlap search found the
accepted local pressure expansion in8648 and the new A30 full-rank map,
but no claimed novelty is made for the elementary finite-jet argument.

Let H_0 be a fixed finite-dimensional REAL space of joint zero-wall
Helmholtz pairs, with common E field, all actual own-fluid pieces and
injective restriction to the filled O_1 as in A30. Restrict to the
actual lower-jet subspace when the collar hypotheses require it. Assume
each own-wall normal trace is real analytic in the exact collar and
that no nonzero joint field has an identically zero normal trace there.
The latter follows from complete zero Dirichlet trace and Cauchy
uniqueness; analyticity for a chosen larger free-field space must be
proved with its boundary-regularity hypotheses, not borrowed from a
physical statement without checking. This is why it is explicit here.

Write r_Psi(theta,rho)=partial_nu2 Psi_2 on the second wall. The
descending subspaces defined by vanishing of its successive rho jets
have zero intersection: an infinitely flat analytic trace vanishes on
the collar, and Cauchy uniqueness kills the joint field. Since H_0 is
finite dimensional, that filtration reaches zero at a finite order.
Choose a real basis adapted to it. There are finite integers n_a and
nonzero real coefficient functions R_a(theta) with

    r_a(theta,rho)=rho^(n_a-1)R_a(theta)+O(rho^n_a).      (26)

The functions R_a within each equal-order group are linearly independent;
they represent a basis of the corresponding filtration quotient. A
linear dependence of leading coefficients would move that combination
to the next filtration step, contrary to the chosen quotient basis.
No bound for max n_a in terms of dim H_0 alone is asserted.

Use A30's SAME compact geometric test, with fixed smooth nonnegative
chi supported in(1/2,1), positive on some open subinterval. The actual
second-wall pressure weight and measure have uniform full-circle forms

    h_s(theta,rho)=chi(rho/s)[3|D_geo|rho^4+O(rho^5)],
    dS=R_c[1+O(rho)]dtheta drho.

For the COMPLETE pressure matrix
P_s,ab=integral_Gamma2 h_s r_a r_b, substitute rho=st. Every cross term
from different orders is retained. With D_s=diag(s^(n_a+3/2)),

    P_s=D_s [P_0+O(s)] D_s,                              (27)
    (P_0)_ab=3|D_geo|R_c
       integral_(1/2)^1 integral_Theta
          chi(t)t^(n_a+n_b+2) R_a(theta)R_b(theta)
                                      dtheta dt.

The remainder is in matrix operator norm: each basis expansion has a
uniform error on the compact angular circle and t interval, and only
finitely many entries occur. This is a proved scaling expansion, not
the definition of an unspecified inverse-Gram bound.

The leading matrix P_0 is positive definite. Its quadratic form is
3|D_geo|R_c integral chi(t)t^4
|sum_a c_a t^(n_a-1)R_a(theta)|^2. If zero, that finite polynomial in
t vanishes on an open interval for almost every theta. Each distinct
power has zero coefficient; within every equal-order group the R_a
are independent. Thus all c_a vanish. Denote its positive smallest
eigenvalue by lambda_0 and its largest by Lambda_0. Formula(27) proves,
for all sufficiently small s and ALL complex coefficient vectors,

 (lambda_0/2) sum_a s^(2n_a+3)|c_a|^2
       <= c^*P_s c
       <= 2 Lambda_0 sum_a s^(2n_a+3)|c_a|^2.            (28)

Unlike the one-actual-field pressure asymptotic, this estimate is
uniform on the fixed finite joint space. It neither bounds the trace
hull generated by moving a meridian nor asserts derivative closure.
It is consistent with24e75's different, unrestricted finite-sum hull.

To connect this estimate to the full forcing rather than only the
pressure, suppose the A30 compact field Z_s and forcing f_s(c) are
constructed on the actual O_1. Let T send c to the coefficients of
Psi_(1,c)|O_1 in the COMPLETE L2-orthonormal eigenspace basis, and let
B_s be its full projected source matrix, so that its directly proved
Green relation is

    Pi_fill f_s(c)=-B_s c,        T^* B_s=P_s.            (29)

Retain every eigenmode, not merely the image of T. Cauchy--Schwarz and
(28) give the explicit conditional same-state bound

 ||Pi_fill f_s(c)||
   >= [c^*P_s c]/||Tc||
   >= (lambda_0/(2||T||))
              [sum_a s^(2n_a+3)|c_a|^2]/||c||            (30)

for c nonzero. In particular, for0<s<=1 it is at least
(lambda_0/(2||T||))s^(2n_max+3)||c||. This carries the whole
filled-domain mass and is a lower cost for the ACTUAL forcing. It
does not replace hidden-fluid terms by collar terms. Its source is
the nonzero pressure pairing, not a removed resonant inverse.

At c=c_p, (30) is a usable quantified obstruction to a zero-Dirichlet
correction that pretends to annihilate this forcing. It is not the
needed upper bound for the negative part of L. In fact the companion
complete strain identity in A30 has a compensating -P_s in common E;
the local positive pressure cannot be counted once more as a global
gain. Shrinking s makes the right side of(30) tend to zero, and the
orders n_a and lambda_0 carry the original geometry. No coefficient
strictly smaller than Fwd, no upper estimate for the complete N_j of
A30(4.1), and no general-CB geometry follow from this finite-space
calculation. The first unpaid source comparison remains unchanged.

### 10a. Exact local analytic input for the free joint family

19:24UTC source check. The explicit analytic-trace hypothesis in this
finite-family calculation can be paid in the EXACT analytic collar,
without an outgoing condition on the free joint fields. The original
source is Costabel--Dauge--Nicaise, *Corner Singularities and Analytic
Regularity for Linear Elliptic Systems, Part I: Smooth domains*,
February2010, Theorem2.7.1(i), printed pp104--107, with the analytic
class and boundary Taylor interpretation in Section1.1.b pp26--27,
and admissibility/covering in Definitions2.2.20 and2.2.31.

For nested bounded own-fluid chart pieces Omega_1 compactly localized
inside Omega_2, an H2 solution of an analytic elliptic boundary system
with zero analytic Dirichlet data and zero forcing obeys

    |Psi|_(H^l(Omega_1)) <= l! A^(l+1)||Psi||_(H1(Omega_2)), l>=2.

Here use L=-Delta-k², whose principal symbol is |xi|², on each analytic
own-wall chart separately. The Dirichlet covering condition is the
bijective trace on the decaying normal principal mode C exp(-|xi'|t).
The exact cosine-wall parametrization is analytic of rank two, and
analytic flattening preserves these properties. Smooth local elliptic
regularity supplies H2 for each joint field from its homogeneous own
Dirichlet trace. The artificial outer chart faces impose no additional
boundary condition. A finite cover of the compact circle supplies the
local analytic traces needed in(26). No physical continuation into
material or equality in hidden fluid is asserted; the Taylor extension
is only a local analytic germ from each field's own domain.

This application uses the theorem's actual local hypotheses, which do
not mention a plane or radiation, so it applies to the chosen finite
free-field basis as well. It is not an extension of the scope of
accepted24e75 by assertion. Its carrying original PDF is
workers/max2/downloads/CDN2010_smooth.pdf, SHA256
768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c,
freshly matched19:24. Original source URL:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf .
Main's prior full reading of the theorem/proof and definitions is
documented in stage05 MAIN_04_BOUNDARY_ENTRANCE_AUDIT.md; this same
source identity is reused and its theorem statement was reopened here.
No fresh reading of the entire monograph or all preparatory lemmas is
claimed. The present finite-family derivation remains unverified.

## 11. First signed correction to the incident-orthogonal pressure cost

19:35UTC, AUTHOR/UNVERIFIED main calculation. The whole A30 working
Sections10--15 were read, including the complete mixed source pairing,
the radial cap-order term and the distinct incident-orthogonal test.
This section computes the first term hidden in its O(s) relative
remainder. It is not a new allocation or submission and does not assume
that the corresponding hypothetical physical pair exists.

Keep every exact-collar/actual-field hypothesis of8648. Put q for the
actual least transverse degree, beta_0=alpha+(1-tau)pi/2 and g(theta)=
epsilon cos(r theta). The accepted exact polar-wall expansion is

 beta=beta_0+tau D_geo rho^3+g(theta)rho^4+O(rho^6),
 beta_rho=3tau D_geo rho^2+4g(theta)rho^3+O(rho^5).        (31)

It is printed explicitly in8648's proof (original graph lines347--348
at this reading). In particular A30's h_0=chi(rho/s)(V.nu_2) has

 h_0=chi(rho/s)[-3D_geo rho^4-4tau g(theta)rho^5
                                              +O(rho^7)]. (32)

Here lambda=1+O(rho^3) and S_tau=1+O(rho^6); no order-rho relative
metric term enters h_0. All later exact geometry is retained in the
remainder. D_geo<0 fixes the positive leading pressure.

One more radial current order must be paid; A30's stated O(rho^(2q-1))
alone would be insufficient for the coefficient below. Use its exact
gauged PDE for f=H^(1/2)U. The order q+1 coefficient is zero. At order
q+2, the equation with zero values on the limiting rays is

 [partial_phi^2+(q+2)^2]f_(q+2)
   =-R_c^(1/2)[k^2+(1/4-mu(q)^2)/R_c^2]
                         A_0(theta)sin(q phi).

The leading equation A_0''+mu(q)^2 A_0=0 is the ACTUAL least-degree
compatibility: the older-state forcing in652aba28e912217b proof(18)
is zero at this degree, as in the canonical leading row of c3b12.
It is not imposed on any later amplitude. Since q is a multiple of3,
q+2 is not a Dirichlet angular resonance for either allowed opening.
Thus, with the REAL scalar

    c_q=k^2+(1/4-mu(q)^2)/R_c^2,

the unique coefficient is -c_q/[4(q+1)] times the leading angular
coefficient. The moving wall affects boundary values first at order
q+3, so it does not change this calculation. Expanding H^(-1/2) and
the exact normal gives

 q_2=Q(theta)rho^(q-1)[1+a_0 rho+a_2 rho^2]+O(rho^(q+2)),
 a_0=cos(beta_0)/(2R_c),
 a_2=3cos(beta_0)^2/(8R_c^2)-c_q/[4(q+1)],               (33)

where both a_0,a_2 are real. The remainder includes, rather than
deletes, the next resonant seed. No division by Q has been used.
Consequently

 Im(bar q_2 partial_rho q_2)=O(rho^(2q)),
 Im(bar q_2 partial_theta q_2)
   =j_0 rho^(2q-2)[1+2a_0 rho+O(rho^2)],
 j_0=Im(bar Q Q'), a real constant.                      (34)

Let z(theta)=d.e_r(theta), z'=d.e_theta(theta), d_a=d.a_axis,
n_d=sin(alpha)z+cos(alpha)d_a. The normal satisfies delta=-sigma n_d+
O(rho^3); the surface metric gives (d_T)^theta=z'/H+O(rho^5), while
dS=H lambda[1+O(rho^6)]d rho d theta. Combining these exact factors
with(34) yields, through the order needed,

 (J_q.d_T)dS = j_0 z' rho^(2q-2)[1+2a_0 rho]
                                      d rho d theta
                         +O(rho^(2q))d rho d theta.     (35)

Thus the first-order factor from q is constant in theta; the other
H factors cancel. Its full-circle integral with (1-2n_d^2)z' vanishes
just as the leading term does. Only the g term in(32) survives at
the first subsequent order.

For A30's EXACT complete source correction

 I_perp-kP_perp=-integral h_0(1-2delta^2)J_q.d_T
            +integral h_0^2 delta(1-delta^2)J_q.d_T,

put J_1(q)=integral_(1/2)^1 chi(t)t^(2q+3)dt. Equations(32)--(35) give

 I_perp-kP_perp
   =4tau epsilon j_0 J_1(q) B_r(d) s^(2q+4)
                                      +O(s^(2q+5)),     (36)
 B_r(d)=integral_0^(2pi) cos(r theta)
                       [1-2n_d(theta)^2]z'(theta)dtheta.

The quadratic h_0 term is O(s^(2q+7)) and is retained in the error,
not silently set to zero. Radial phase from later resonant seeds first
enters the O(s^(2q+5)) level; that is why(33) was necessary.

This angular coefficient can be evaluated without any computation.
Write z=b cos(theta-varphi), b=|d-(d.a_axis)a_axis|. For b=0 set the
following coefficient to zero without choosing varphi. Let s_a=sin alpha,
c_a=cos alpha and define

 f_1=b(1-2c_a^2 d_a^2)-(s_a^2/2)b^3,
 f_2=-s_a c_a d_a b^2,
 f_3=-(s_a^2/6)b^3.

An antiderivative in z of 1-2(s_a z+c_a d_a)^2 is
(1-2c_a^2d_a^2)z-2s_a c_a d_a z^2-(2/3)s_a^2 z^3.
Its nonconstant cosine coefficients are precisely f_1,f_2,f_3.
Integration by parts therefore gives

    B_r(d)=pi r f_r sin(r varphi),  r=1,2,3;
    B_r(d)=0,                     r>=4.                 (37)

The first signed correction is consequently explicit. It vanishes
for r>=4, for axial incidence, or for j_0=0 (and for the printed
additional directional zeros); in those cases this calculation improves
the residual to O(s^(2q+5)). Otherwise its sign is the sign of the
actual product tau epsilon j_0 B_r(d). No sign or realizability of that
product is inferred from free coefficients: j_0 belongs to the same
source-selected actual field. A geometric/source constraint on it is
still required. Even a favorable local correction would have to be
compared with the complete unmodified wall current and L outside this
patch. Formula(36) does not supply that global transfer or uniqueness.

## 12. Checking the weighted normal gain, including a uniform leading-jet bound

19:37UTC, AUTHOR/UNVERIFIED, following the full exposed operator note
OPS_MATH_1927_WEIGHTED_NORMAL_TEST.md. This independently checks its
substitution and derives an additional bound on the leading angular
ratio. It does not assert a new fact, replace the complete remainder,
or create another assignment. The lambda=1 correction in Section11
remains correct for that test; coefficient one is NOT a structural
barrier to all source-preserving local tests.

Write e for the auxiliary epsilon_test, 0<e<1/2, distinct from the
wall amplitude epsilon. Put lambda_delta=1+e(1-delta^2) and, with the
same actual smooth compact tubular extension as A30,

    Z=h_0[nu_2-lambda_delta delta d].

Direct normal/tangent/source projections give

 h=h_0(1-delta^2)(1-e delta^2),
 Z_T=-lambda_delta h_0 delta d_T,
 c_Z=Z.d=-e h_0 delta(1-delta^2).                         (38)

In particular c_Z is nonzero. In [L,D_Z]U both gauge derivatives,
all derivatives of lambda_delta, all angular/normal cutoffs and the
complete scattered field stay. D_Zp=0 is exact for this same p.

For the FULL pairing I=Im integral_G2 bar(v+D_ZU)[L,D_Z]U,
v=(d.grad-ik)U, subtracting the old and new complete wall phase forms
gives

 I=k integral (delta c_Z+h+h c_Z)|q_2|^2
        -integral [delta Z_T+h d_T+h Z_T].J_q.

Substitution of(38), with P_e=integral h|q_2|^2 and
G_e=integral h_0 delta^2(1-delta^2)|q_2|^2, yields exactly

 I-kP_e=-e k G_e
    -integral h_0(1-2lambda_delta delta^2)J_q.d_T
    +integral lambda_delta h_0^2 delta(1-lambda_delta delta^2)J_q.d_T
    +k integral h c_Z|q_2|^2.                           (39)

This verifies the operator's formula with its signs, including the
quadratic wall/source term. The last two integrals are O(s^(2q+7))
or smaller. In the first current integral, the leading coefficient is
the full-circle integral of a polynomial in n_d times d_r'. It
vanishes as the integral of an exact theta derivative. Equations
(33)--(35) independently pay the needed local current expansion.
Thus, with J_chi=integral chi(t)t^(2q+2)dt,

 p_0=integral (1-n_d^2)(1-e n_d^2)|Q|^2,
 g_0=integral n_d^2(1-n_d^2)|Q|^2,
 P_e=3|D_geo|R_c J_chi p_0 s^(2q+3)+O(s^(2q+4)),
 I/(kP_e) -> theta_loc=1-e g_0/p_0.                     (40)

The operator's positivity proof is valid. The actual leading ODE
allows a stronger, uniform leading-STATE estimate, proved next. This
does not make the remainder or admissible collar radius uniform.

Let m=mu(q) be its positive integral angular frequency. Then
Q=A exp(im theta)+B exp(-im theta), with the ACTUAL A,B. Put
t=d_axis^2 in[0,1]. Because sin²alpha=3/4 and cos²alpha=1/4, the
constant Fourier coefficient of w_g(theta)=n_d²(1-n_d²) is

    g_bar=(21-34t+37t²)/128 >= 61/592.                  (41)

To verify the minimum, complete the square or evaluate the convex
quadratic at t=17/37. The only even nonconstant coefficients that
can meet the cross frequency2m of |Q|² are those at2 and4. In angular
coordinates centered on the transverse direction of d they are

    (w_g)_2=3(1-t)(1-3t)/64,
    (w_g)_4=-9(1-t)^2/256,                              (42)

as COMPLEX Fourier coefficients (half the corresponding cosine
coefficients). Translation of the angular origin changes their phases,
not their magnitudes. They satisfy |(w_g)_2|<=3/64 and
|(w_g)_4|<=9/256; at2m>=6 the coefficient is zero.

Since 2|A B|<=|A|²+|B|², Parseval or direct integration gives

 g_0/||Q||² >= g_bar-|(w_g)_(2m)|
             >=61/592-3/64 =133/2368 >1/20.             (43)

The simple common bound uses3/64 for both exceptional frequencies;
no assumption about relative phase or balance of A,B is made. Also
0<p_0<=||Q||², while pointwise
e n_d²/(1-e n_d²)<=e/(1-e). Hence

    (1-2e)/(1-e) <= theta_loc <= 1-e/20 <1.             (44)

This uniform leading ratio is available for EVERY fixed unit d and
every nonzero leading solution of the printed actual ODE. No arbitrary
angular function or unsupported trace hull is inserted. For each fixed
actual field, the error in(40) eventually gives the concrete inequality

    I <= (1-e/40) k P_e                                (45)

for sufficiently small s depending on that full field and geometry.
We do not assert a common s threshold over all pairs or later seed
arrays. The inequality is a strictly improved LOCAL complete source
cost, with all mixed/gauge terms; it is no longer the coefficient-one
test. It remains AUTHOR/UNVERIFIED pending an appropriate whole check.

The full filled resonant projection is still nonzero, with norm at
least P_e/||U_1||_(O_1), and the opposite common-fluid pairing is still
present. The complete G_1 mixed increment is zero; in G_2 the changed
wall phase and I cancel exactly. Consequently(45) is not a decrease
of L_j, which is extension invariant, and it supplies no replacement
of Fwd by P_e. To close the source consumer one still needs an
independent comparison of the UNCHANGED complete negative budget or
another fully paid global identity. This is the precise next transfer
question for existing A/B research, not a new fact or a stop condition.

## 13. A smooth polynomial test with positive pressure and negative full local cost

19:46UTC, AUTHOR/UNVERIFIED main derivation, following the exposed weighted
normal test and the completed A30 body. This changes the mathematical
multiplier only, keeping the same actual p,U,d and every collar hypothesis.
It is not a global estimate or a new accepted fact. Searches before this
derivation returned the existing source/collar facts and A30's coefficient-one
calculation; no accepted negative-cost test was found.

There is no reason to stop at a positive ratio below one. The following
polynomial test avoids division by delta, including at its zeros. Write
eta=1/80, a=1-eta, t=delta^2, and prescribe on the same complete-circle
annulus

    Z=h_0[t nu_2-a delta d].                              (46)

Extend smoothly with exactly the compact tubular support inside actual G1
used by A30. The normal and scalar projections, everywhere on this wall, are

    h=eta h_0 delta^2 >=0,
    Z_T=-a h_0 delta d_T,
    c_Z=h_0 delta(delta^2-a).                            (47)

Thus D_Z=Z.grad-ik c_Z still annihilates the original plane exactly. The
complete forcing f=[Delta+k^2,D_Z]U includes derivatives of all factors
in(46), not merely the pressure or the un-gauged vector derivative.

For v=(d.grad-ik)U, let I=Im integral_G2 conjugate(v+D_ZU) f and put

    P_eta=eta integral h_0 delta^2 |q_2|^2,
    G=integral h_0 delta^2(1-delta^2)|q_2|^2.

Substitute(47) into the FULL identity preceding(39), before expanding.
The result is

 I=2kP_eta-kG
    +(1-2eta)integral h_0 delta^2 J_q.d_T
    +a eta integral h_0^2 delta^3 J_q.d_T
    +k eta integral h_0^2 delta^3(delta^2-a)|q_2|^2.     (48)

For example, the first pressure factor is
h+delta c_Z=h_0 delta^2[delta^2-1+2eta], and the linear
current factor is -(delta Z_T+h d_T)=(1-2eta)h_0 delta^2 d_T.
These checks fix the signs. All quadratic, gauge and mixed terms remain.

Let m_2=integral n_d^2|Q|^2 and use g_0 from(40). Both are positive for
this nonzero ACTUAL leading Q. At leading order the first current integral
in(48) is a constant times integral n_d^2 d_r' dtheta, which vanishes on
the complete circle. Its remainder is O(s^(2q+4)); the last two terms
are O(s^(2q+7)) or smaller. Hence with K=3|D_geo|R_c J_chi>0,

 P_eta=K eta m_2 s^(2q+3)+O(s^(2q+4)),
 I=K k(2eta m_2-g_0)s^(2q+3)+O(s^(2q+4)),
 I/(kP_eta) -> 2-g_0/(eta m_2).                         (49)

The independently checked Fourier calculation(41)--(43) gives
 g_0>||Q||^2/20 >=m_2/20,
while 0<g_0<=m_2 pointwise. With eta=1/80 the limiting ratio lies in
[-78,-2), uniformly over the actual leading two-character state and d.
For EACH fixed actual field, after taking s sufficiently small depending
on its retained higher coefficients and geometry,

    P_eta>0,             I<=-k P_eta<0.                (50)

Alternatively, without any uniform Fourier constant, choosing the
auxiliary eta=g_0/(4m_2) in(0,1/4] gives limiting ratio exactly -2.
Such a test depends on the actual leading state, not on a new physical
illumination or freely imposed density. Formula(50) is conditional on
the precise accepted collar entrance and the completely derived local
current expansion, never on arbitrary CB geometry.

The sign is not a contradiction: I is a mixed pairing with a forced
field, not outgoing energy of a homogeneous solution. On the filled
domain its pairing has the opposite sign, and on the full G1 the mixed
increment is zero. Its entire Dirichlet resonant projection still obeys
||Pi_fill f||>=P_eta/||U_1||_(O_1)>0. Complete stress L is unchanged.
Thus even NEGATIVE full local source cost with positive pressure is
compatible with the retained compensation. This is an executable sharper
input to the actual complete-resonant-block comparison, not permission
to discard that block, assert A1/A2, or replace Fwd by P_eta.

## 14. The full filled projection fixes the resonant term; the complement pays the gain

19:53UTC, AUTHOR/UNVERIFIED main synthesis of the complete local test with
A29/A30's actual filled-domain construction. The new operator calculation
below is elementary spectral commutation, not a novelty claim. Overlap
search returned2abf/ccec/edce/24e75; no accepted version of this complete
compensation estimate was found. This section is conditional on the exact
filled-domain and actual-collar interfaces of A29/A30, not a declaration
that they have been accepted.

Let O=G1 minus closure(E) be the entire bounded filled domain used by A29,
u=U1|O in H_0^1(O), (Delta+k^2)u=0. Keep every hidden-fluid component.
Let L_D be the self-adjoint Dirichlet realization of Delta+k^2 on L2(O),
Pi its ENTIRE zero eigenspace projection and Qperp=1-Pi. Boundedness of O
makes the Dirichlet resolvent compact; corners and multiplicity are not
removed. The following uses the variational operator domain, not smoothness
of the full filled boundary.

Multiplication by the bounded coordinate ell(x)=d.x preserves H_0^1(O).
The weak product identity gives

    L_D(ell u)=2 partial_d u in L2(O).

Thus ell u lies in Dom(L_D). Pair with EVERY vector in ker L_D and use
self-adjointness. The exact identity is

    Pi partial_d u=0,
    Pi v=-ik u,           v=(partial_d-ik)u.            (51)

This is NOT derivative closure of the joint space; the derivative projects
to zero precisely because coordinate multiplication has stayed in the
Dirichlet domain. It holds at the full possibly multiple eigenvalue, with
no spectral-gap hypothesis and no deletion of modes.

Use the compact tubular Z from(46), w=D_Zu and f=[L,D_Z]u on O. The wall
trace w=h q2 is supported on the exposed Gamma2 annulus. All other filled
boundary traces of w are zero. Weak Green against u and against each full
Dirichlet eigenfunction yields the A30 interface

    (u,Pi f)=(u,f)=-P_eta,
    Pi f_l=-integral_patch h q2 partial_nu(e_l).       (52)

Here (a,b)=integral conjugate(a)b and the normal on this exposed boundary
of O is nu2. The gauge has zero trace since u=0, so (52) includes its full
forcing without creating an extra boundary term. Formula(51) now gives

 Im(Pi(v+w),Pi f)=-kP_eta+E_res,
 E_res=Im(Pi w,Pi f).                                  (53)

The remaining resonant error has a PAID smallness estimate which does not
require Taylor expansions for arbitrary filled eigenfunctions. Choose the
normal tubular cutoff of thickness cs, contained in the original G1 and
away from Gamma1, with a fixed rescaled profile. The exact actual analytic
collar gives |D^ell u|<=C s^(q-ell), ell<=2, throughout this support.
Its volume is O(s^2), because it is a full-circle annulus of radial and
normal thickness O(s). The smooth test has |D^ell Z|<=C s^(4-ell), ell<=2.
Every cutoff derivative and every gauge term obeys these bounds. Hence

    ||w||_L2(O)<=C s^(q+4),
    ||f||_L2(O)<=C s^(q+2),
    |E_res|<=||w|| ||f||<=C s^(2q+6)=O(s^3 P_eta).     (54)

The last equality uses the nonzero fixed actual pressure coefficient in
(49). Constants depend on this field and geometry. No estimates of every
individual resonant normal trace, no uniform degree bound and no smooth
filled-corner assertion enter(54).

For clarity the entire complement cost has a weak full-boundary form.
The restriction of L_D to Qperp has a bounded inverse R on L2, with its
ACTUAL fixed spectral distance gamma_O>0 retained in constants. This is
only the complement of the complete retained zero eigenspace. Set
z=R Qperp f in Dom(L_D) intersect ran(Qperp), and eta_v=v+w. For any
H1 extension eta_v having the actual full boundary trace define

 B_O(eta_v,z)=(eta_v,L_D z)
       +integral_O grad(conjugate(eta_v)).grad z
       -k^2 integral_O conjugate(eta_v)z.              (55)

This is the generalized complete conormal pairing; no decomposition into
smooth boundary faces is required. As L eta_v=f and z has zero Dirichlet
trace, (55) equals (eta_v,Qperp f)-(f,z). The second term is REAL by
self-adjointness of R and Pi z=0. It follows EXACTLY that

 I_O=Im(eta_v,f)=-kP_eta+E_res+Im B_O(eta_v,z).         (56)

The boundary trace in(55) is the COMPLETE trace of v+w, not just hq on
the selected annulus. In particular the trace of v on all other original
and hidden interfaces cannot be deleted. This is where a patch-only
complement estimate would lose the actual source.

The full G1 pairing has zero imaginary increment, and its support splits
into this filled side and the specified common-fluid side of Gamma2.
Therefore I_O=-I_G2. Combining(49),(54),(56) gives

 Im B_O(eta_v,z)/(kP_eta)
       -> g_0/(eta m_2)-1 >3.                          (57)

Consequently, for the SAME fixed actual field and sufficiently small s,

    Im B_O(eta_v,z)>=2 kP_eta>0.                       (58)

For the earlier weighted-normal test of Section12, the same calculation
instead gives limiting complement cost e g_0/p_0>0 in units kP_e.
For the incident-orthogonal test with coefficient one the leading
complement cost vanishes. Thus the improved test has a quantified positive
cost on the COMPLETE spectral complement; it has not eliminated a source
load merely by making I_G2 negative.

One may also bound (55) by the actual H1 norm of eta_v and the complement
forcing norm. Explicitly ||z||<=gamma_O^(-1)||Qperp f|| and
||grad z||^2<= (k^2 gamma_O^(-2)+gamma_O^(-1))||Qperp f||^2,
so Cauchy--Schwarz in(55) gives a finite fully specified factor depending
on k and gamma_O. This is not a small factor, and (58) supplies a lower
cost, not the needed global upper estimate. No bound of N_j-E_s/2 by
E_D/k, no A1/A2, and no exclusion of the original pair follows here.
The calculation identifies and evaluates the previously unpaid transfer
rather than assuming that spectral projection has paid it.

## 15. A uniform full-eigenspace plane-phase compression bound, with its source defect

20:03UTC, AUTHOR/UNVERIFIED main calculation. This supplies an explicit
constant for the global plane-phase question allocated to B32. It does not
assert that phase multiplication preserves a Helmholtz solution or that
this compression is the physical two-wall source map. The original nested
incidence-conjugation note was reread in full and is a different operator.
That old note's smooth Herglotz correction is not deleted here.

Use the ENTIRE bounded filled-domain Dirichlet eigenspace and Pi from
Section14, at eigenvalue k^2 of -Delta. Let z be ANY complex vector in it,
not only the actual u. Identity(51) implies (z,partial_d z)=0. Moreover
||grad z||^2=k^2||z||^2. For a real nonzero a define

    M_a z=exp(i a k d.x)z.

Multiplication by this smooth phase preserves H_0^1 and the variational
operator domain. The full product rule is

    L_D M_a z=M_a(2iak partial_d z-a^2 k^2 z).          (59)

It gives, with NO discarded first-order term,

 (M_a z,L_D M_a z)=-a^2 k^2||z||^2,
 ||L_D M_a z||^2=a^4 k^4||z||^2
                      +4a^2 k^2||partial_d z||^2
                  <=a^2(a^2+4)k^4||z||^2.            (60)

The cross term vanishes by (z,partial_d z)=0, not by assuming z real.
Since Pi is the zero spectral projection of L_D, writing r=(1-Pi)M_a z
and pairing(60) yields

 a^2 k^2||z||^2=|(r,L_D r)|
          <=||r|| ||L_D M_a z||.

Consequently

 ||(1-Pi)M_a z|| >= |a|/sqrt(a^2+4) ||z||,
 ||Pi M_a z|| <= 2/sqrt(a^2+4) ||z||.                 (61)

This is a proved numerical compression coefficient, not a constant defined
from the unknown source Gram matrix. It is uniform over bounded filled
domains, all multiplicities, all k>0 and the fixed unit direction. It uses
the Dirichlet spectral subspace and the actual plane scale k; it says
nothing analogous on arbitrary Cauchy data or on the incidence space.
For a=1 the bound is2/sqrt5; for a=2 it is1/sqrt2. No compactness argument
or unproved bound on a response inverse is needed for(61).

Let now u be the ACTUAL filled field and v=(partial_d-ik)u, the restriction
of its true outgoing original-source derivative. Pointwise conjugation
preserves the FULL filled eigenspace. The anti-linear phase compression
T u=Pi[p^2 conjugate(u)] therefore satisfies

 ||Tu||<=||u||/sqrt2,
 ||u-Tu||>=(1-1/sqrt2)||u||.                           (62)

The complete source defect, however, is exactly

 L_D[p^2 conjugate(u)]=4ik p^2 conjugate(v),
 Pi[p^2 conjugate(v)]=0,
 (1-Pi)[p^2 conjugate(u)]=4ik R[p^2 conjugate(v)].     (63)

The middle identity follows from the operator domain and self-adjointness;
the last one uses the complement inverse with every zero eigenmode retained.
Combining(61),(63) gives the quantified nonzero response cost

 ||R[p^2 conjugate(v)]||>=||u||/(4sqrt2 k).             (64)

Also ||v||^2=||partial_d u||^2+k^2||u||^2, so this source is not zero.
Thus(62) is NOT the desired A2 contraction until an actual two-wall equation
relates u and Tu with a completely paid remainder. The nonzero forcing in
(63) is exactly that unpaid PDE transfer; the multiplier p²conjugate(U)
is not outgoing on either full original exterior. All its exterior and
incident cross terms must be computed before using radiation positivity.
The inequality cannot be inserted for L_j by replacing its operator with T.
B32's existing task is the complete physical-source comparison, which
remains separate from the proof of(61). No new submission or acceptance.

## 16. The original incident plane has a definite spectral defect and scattered-volume cost

20:09UTC, AUTHOR/UNVERIFIED main derivation. This is an actual unit-source
necessary estimate, not a fixed-point definition. It requires a bounded
filled domain with its proved actual zero-Dirichlet restriction; it does
NOT require the special cosine collar. The full component/resonance set
is retained. Overlap searches of facts and GM were performed; the returned
controls, cap/amplitude and abstract-coercivity results were not identified
as this projection estimate. No novelty assertion follows from that search.

Let O be ANY bounded open set, Pi the full L2 projection onto the Dirichlet
k² eigenspace, and p=exp(ikd.x) restricted to O. Put a=Pi p, b=(1-Pi)p.
The coordinate identity(51), applied to a, gives partial_d a orthogonal
to the entire eigenspace. Zero-Dirichlet integration by parts and the
ACTUAL derivative partial_d p=ikp yield

 (partial_d a,b)=(partial_d a,p)
                =-(a,partial_d p)=-ik||a||².

On the other hand ||partial_d a||<=||grad a||=k||a||. Thus
k||a||²<=k||a||||b||, including the trivial a=0 case. Since the plane
has coefficient one, ||p||²=|O|. Orthogonality therefore proves

    ||Pi p||²<=|O|/2,
    ||(1-Pi)p||²>=|O|/2,
    dist_L2(O)(p,ker L_D)>=sqrt(|O|/2).                (65)

This is an explicit source-dependent bound using the full eigenspace,
not an inverse-span constant or a lower bound on arbitrary incidence.
It holds even when the eigenvalue is multiple; if it is absent, Pi=0
and the stronger defect ||p||²=|O| is immediate. The integration by
parts is valid by H_0^1 approximation and does not require a smooth
filled boundary. The spectral projection's existence is supplied by
the standard bounded-open-set form theory audited in control/
MAIN_SPECTRAL_STANDARD_SOURCE_AUDIT.md.

For an ORIGINAL matching pair, choose a nonempty O_j=G_j minus closure(E)
and use its actual u=U_j|O_j in ker L_D. Its SAME original scattered
field s_j=u-p obeys

 (1-Pi)s_j=-(1-Pi)p,
 ||s_j||_L2(O_j)^2
     =||u-Pi p||²+||(1-Pi)p||² >= |O_j|/2.             (66)

The nonresonant part of the scattered response is therefore forced by
the original plane and cannot be canceled by adding any filled resonant
mode. Hidden-fluid components remain in both the domain and the norm.
Every nonempty component on which the restriction is considered has the
same estimate. Equality of U_1,U_2 on hidden common fluid is not used.

There is also a two-sided norm comparison useful when the source-selected
filled mass is used: |(p,u)|<=sqrt(|O|/2)||u||, and hence

 ||s_j||²>=||u||²+|O|-sqrt(2|O|)||u|| >=||u||²/2.       (67)

Equations(66)--(67) are separate lower bounds, not their sum. They supply
a global, resonance-safe cost on an ACTUAL complete original response.
They do not control that near-field L2 norm from above by a strict
fraction of Fwd. Such a near-to-far/source comparison remains an unpaid
step, and arbitrary outgoing Cauchy data cannot be assigned a bounded
inverse continuation map to manufacture it. Thus there is a new usable
necessary source estimate here, but no A1/A2 or N/X/CB/SC uniqueness.

Scope check: the constant in(65)--(67) is an INTERIOR spectral estimate;
it did not use outgoing radiation to obtain its numerical value. It also
holds for u-p formed from any Dirichlet eigenfunction u. Applying it to the
actual matching response is lawful but does not by itself supply an extra
independent exterior constraint. Its value to the uniqueness problem depends
on the still-unproved complete-exterior upper/source comparison. This
limitation prevents a necessary interior cost being relabeled separation.

## 17. A complete weighted gauge comparison and the surviving real forward source

20:43UTC, AUTHOR/UNVERIFIED main derivation. This tests a GLOBAL weighted
geometric implementation of the source budget, rather than another local
pressure coefficient. It applies first on either complete own exterior;
the comparison of the two walls then retains all filled and hidden pieces.
It is NOT in A32 or B33's frozen review unit. The fixed original p and U
are never changed. Overlap searches returned the existing source/current
facts and B32 cost analysis, not this weighted finite-part calculation;
no novelty claim follows.

Use L=Delta+k^2, t=d.x, g=U/p=a+ib with a,b real, and
v=(partial_d-ik)U=p partial_d g. The actual gauge equations are

    Delta a=2k partial_d b,   Delta b=-2k partial_d a.     (68)

Both a and b vanish on the COMPLETE own wall. Let psi be any real smooth
compactly supported spatial weight, not just a function of t. All following
integrals are on the full own exterior G; the physical U is smooth there
and up to its own smooth wall. There are no outer-sphere terms because the
weight is compact, and the inner-wall terms vanish because U=g=0 there.
Testing LU=0 with psi conjugate(U) gives

 int psi |grad U|² = k² int psi |U|² +(1/2)int Delta psi |U|². (69)

This integration by parts does not require positivity of psi. Testing the
complex gauge equation Delta g+2ik partial_d g=0 BILINEARLY with psi g
and integrating both derivative terms gives the separate exact identity

 int psi (grad g).(grad g)
       =(1/2)int Delta psi g² -ik int (partial_d psi)g².   (70)

The product in (70) is not an absolute square. Its real part is

 int psi (|grad a|²-|grad b|²)
  =(1/2)int Delta psi(a²-b²)+2k int (partial_d psi)ab.     (71)

Put J_d=Im(conjugate(U)partial_d U). Pointwise,
 |grad g|²=|grad U|²+k²|U|²-2kJ_d,
 |v|²=|partial_d U|²+k²|U|²-2kJ_d.
The TWO current terms cancel when (69),(71) are combined. Thus the exact
weighted full-domain relation is

 S_G[psi]:=int_G psi[2|grad b|²-|v|²]
  =int_G psi|grad_(d-perp)U|² + H_G[psi],                (72)
 H_G[psi]=(1/2)int_G Delta psi(b²-a²)
                         -2k int_G (partial_d psi)ab.   (73)

This retains ALL spatial derivatives of the weight and the actual source
phase; a weighted positivity assertion cannot drop H_G. For an arbitrary
bounded filled O with u in H0^1(O), the identical proof uses H0 test
functions and holds without a smooth full filled boundary. If psi=1
near closure(O), its derivative terms vanish on O, recovering the exact
positive filled offset from B32. No equality of the two own fields on
hidden common fluid is used.

As an explicit test of a weighted sign, on a bounded filled region take
psi=exp(2lambda t), with a smooth cutoff equal to one near its closure.
The correction there becomes

 H_O[psi]=int_O psi[2lambda²(b²-a²)-4k lambda ab],
 |H_O[psi]|<=2|lambda|sqrt(lambda²+k²) int_O psi|u|².     (74)

The displayed real two-by-two phase matrix has eigenvalues
+/-2|lambda|sqrt(lambda²+k²). The bound is a paid finite constant, not a
strict source absorption factor. Indefiniteness of this matrix on free
real pairs does NOT refute an estimate on the actual physical state.
It identifies precisely the phase correlation that such a weighted
argument must prove, rather than infer from psi>=0.

Now evaluate (73) on the actual original source at infinity. Choose one
smooth radial profile chi with chi=1 on [0,1], chi=0 on [2,infinity),
0<=chi<=1, and psi_R(x)=chi(|x|/R). Take R larger than an enclosing ball
of both original materials. Write h=s/p, so a=1+Re h, b=Im h. Then

 b²-a²=-1-2Re h-Re(h²),      ab=Im h+(1/2)Im(h²).       (75)

The constant in the first expression has zero total Delta psi_R
integral: all derivatives vanish on the materials, so its integral over
G equals its whole-space integral, which is zero. The actual compact
smooth-wall layer source in accepted edce gives a full smooth angular
far expansion of h and its next terms. The following estimates use that
actual expansion, not a uniform continuation bound for arbitrary data.

Set t_omega=d.omega. For every fixed smooth angular c,
 int_S² exp(ikr(1-t_omega))c(omega)domega=O(r^-1).
This follows by averaging about d and one integration by parts in
t_omega, retaining both endpoints. Applied also to the next smooth far
coefficient, it gives

 int_S² t_omega h(r omega)domega
   = i[ F(d)+exp(2ikr)F(-d)]/(2k r²)+O(r^-3).           (76)

Indeed h=exp(ikr(1-t_omega))F(omega)/(4pi r)+O(r^-2),
and the endpoint values of the averaged t_omega F are 2piF(d) and
-2piF(-d). The remainder needs the next smooth angular coefficient;
a mere pointwise O(r^-2) bound without it would not justify (76).
The same accepted layer source supplies this coefficient by Taylor
expansion of |r omega-y| for y on the fixed compact source wall.
For h², the analogous angular integral is O(r^-3), because its leading
amplitude is O(r^-2) with phase2kr(1-t_omega).

On the shell R<r<2R, Delta psi_R=O(R^-2) and
partial_d psi_R=chi'(r/R)t_omega/R. All h and h² contributions to the
Delta psi_R term are O(R^-1); the h² part of the last term in(73) is
O(R^-1). The linear imaginary h part, using(76), is

 -2k int_R^(2R) [chi'(r/R)/R]r²
                           Im int_S² t_omega h d omega dr
 =-int_R^(2R) [chi'(r/R)/R]
             [Re F(d)+Re(exp(2ikr)F(-d))]dr+O(R^-1)
 =Re F(d)+O(R^-1).                                     (77)

Here int_1^2 chi'=-1, and the oscillatory radial integral is O(R^-1)
by integration by parts. Thus the COMPLETE original-source limit is

    H_G[psi_R] -> Re F(d),
    S_G[psi_R]-int_G psi_R|grad_(d-perp)U|² -> Re F(d). (78)

It is the real forward value, with no assumed sign, not Im F(d) or a
positive outgoing energy. In particular the incident constant in (75)
and both angular endpoints in(76) cannot be silently discarded.

For the same matched pair G_j decomposes into E and O_j up to null
original walls. Since psi_R=1 on both filled sets and their complete
weighted correction is zero, their positive offsets cancel from the
DIFFERENCE in(78). Therefore

 S_E[psi_R]-int_E psi_R|grad_(d-perp)U|² -> Re F(d),      (79)

with all hidden-fluid offsets retained before cancellation. This step
uses equality of the actual fields only on E. If c_chi=int_0^infinity
chi(t)dt>0, the original smooth outgoing expansion and
partial_perp p=0 give

 lim_(R->infinity) R^-1 int_E psi_R|grad_(d-perp)U|²
   =c_chi k²/(16pi²) int_S²(1-t_omega²)|F|²
   =c_chi(Fwd-ED/k)>0.                                 (80)

The same limit holds for S_E[psi_R] by(79). This global comparison has
paid the derivative-of-weight/source terms explicitly, but produces a
positive transverse energy rate, not the opposite inequality needed for
A2. Bounded filled costs and the real forward finite part are O(1),
not negative terms of order R. Obtaining a different two-wall geometric
upper bound on this SAME transverse energy, or controlling the full
matrix negative budget directly, remains the hard step. No proof that
all alternative comparisons are impossible is asserted.
## 18. A different fixed cylindrical comparison after the remote-profile test

2026-10-12 21:03UTC. AUTHOR / UNVERIFIED main continuation. No submission
or novelty claim. The overlap search returned the accepted complete current
and source facts edce6d1507222d53 and 4cd51a75ed22d09d, whose interfaces
are retained. A33 Sections7--8a already contain the stronger compact-profile
budget calculation; the analogous argument considered by main is not
counted again. This section instead tests a different admissible comparison
which is not a compact three-dimensional scaled profile.

Use coordinates x=td+y, y in d-perp. Fix a real smooth compactly supported
two-dimensional stream function psi(y), and set

    V(x)=J_perp grad_y psi(y),       a(x)=0,

where J_perp is a fixed quarter-turn on the oriented plane d-perp. Then
V.d=0, partial_d V=0 and div V=0. V is compact in y but is independent
of t. It is therefore NOT a legal collar-to-translation extension by itself;
it is a separate whole-own-exterior stress test. It changes no physical
field or source and needs no alignment between d and a collar's axis.

The stress divergence on the unchanged original field is exactly

    div[T(U_j)V]=2 sym(D_y V):Re(grad_y s_j tensor grad_y bar(s_j)). (18.1)

Here grad_y p=0. Both the original plane's self term and every mixed
incident term have vanished from this BULK form by the stated algebra,
not by dropping them. The scalar potential term is identically zero.
The d row and column of 2sym DV vanish.

All limiting integrals can be justified on the actual compact source.
From s_j=-S_j q_j and its full smooth far expansion, uniformly for y in
any fixed compact set,

    s_j(td+y)=O(|t|^-1),   grad_y s_j(td+y)=O(|t|^-2),
    partial_d U_j=ik p+O(|t|^-1)       as t tends to either infinity.

Indeed the leading radial derivative has transverse factor y/|x|, and
the angular derivative is O(|x|^-2); the differentiated layer remainder
has the same bound. The constants refer to this fixed original source.
Thus the bulk in (18.1) is absolutely integrable on the infinite cylinder
over supp(D_y V). Truncate by t=+/-T and a transverse circle outside
supp V. The lateral current is zero. On the two end disks,

    (T(U_j)V).d=2Re(partial_d U_j conjugate(V.grad_y s_j))=O(T^-2),

so their integrals tend to zero. The material-outward normal is nu_j;
the inner outward normal of the fluid is -nu_j. At the complete own wall
T(U_j)V.nu_j=(V.nu_j)|q_j|^2. Consequently the exact complete relation is

    integral_Gamma_j (V.nu_j)|q_j|^2
       +2 integral_Gj sym(D_y V):Re(grad_y s_j tensor grad_y bar(s_j))=0.
                                                                    (18.2)

Every original wall is included, with its actual q_j. A zero weight on a
wall portion is part of this test, not a claim that the physical source
there vanishes. All hidden fluid keeps the corresponding own U_j.

Unlike A33's compact scaled profiles, the negative budget of THIS test is
finite and contains no incident-plane volume growth:

    N_V,j=integral_Gj grad_y bar(s_j).(2sym D_y V)_- grad_y s_j
          +integral_Gamma_j (-V.nu_j)_+ |q_j|^2 < infinity.          (18.3)

The matrix has only the transverse block. Smoothness up to each own wall
and the O(|t|^-2) transverse derivative prove finiteness; no bounded
propagation for arbitrary Cauchy data is assumed. Inserting
grad_y s_j=-grad_y S_j q_j expresses the first term as the complete
positive source quadratic

    integral_Gj |(2sym D_y V)_-^(1/2) grad_y S_j q_j|^2.

This is an actual finite source cost, not an independently small one.
In particular (18.2)--(18.3) prove no N_j<=E_s/2+E_D/k for a legal
collar-to-translation extension. They also do not make the whole-wall
torque small. A connection between this finite quadratic and the local
collar remains to be proved; merely naming it is not that connection.

There is a precise two-wall version. Put O_j=G_j minus closure(E), as in
the accepted complete filled-interface proof. Common E contributions
cancel, leaving the finite identity

    integral_Gamma_1 (V.nu_1)|q_1|^2
      -integral_Gamma_2 (V.nu_2)|q_2|^2
     =-2 integral_O1 sym(D_y V):Re(grad_y u_1 tensor grad_y bar(u_1))
       +2 integral_O2 sym(D_y V):Re(grad_y u_2 tensor grad_y bar(u_2)). (18.4)

No equality of the respective fields on hidden common fluid was used.
Equation (18.4) constrains all compact transverse stream functions, but
its right side has no established favorable sign. Connectedness of CB
alone has not supplied one. This is a concrete surviving implementation
outside the tested compact remote family, and an accurately unfinished
comparison, not a reason to announce global method impossibility or
automatic work after the stage deadline.
## 19. Exact finite cost of the fixed transverse solenoidal test

2026-10-12 21:09UTC. AUTHOR / UNVERIFIED. This continues the actual
fixed-interaction comparison in Section18; it does not introduce another
remote cutoff. The mathematical input is the same original q_j and the
complete source U_j=p-S_jq_j. No new accepted fact or review is asserted.

Let S(y)=sym D_y V(y) for the compact transverse divergence-free V of
Section18. Its two-dimensional trace is zero. Write

    S=[[alpha,beta],[beta,-alpha]],
    r_V(y)=sqrt(alpha(y)^2+beta(y)^2).

The eigenvalues of S are +/-r_V, so the FULL matrix negative part on the
transverse plane is exactly

    (2S)_-=r_V Id-S.                                (19.1)

The longitudinal row/column vanish. This formula is continuous at r_V=0;
there is no division by a strain eigenvalue or discarded degeneracy.
Set W_V,j=integral_Gamma_j (V.nu_j)|q_j|^2. Using the already derived
complete signed identity W_V,j+2 integral_Gj S:Q_j=0, where
Q_j=Re(grad_y s_j tensor grad_y bar(s_j)), the complete negative budget
(18.3) therefore has the exact positive representation

    N_V,j=integral_Gj r_V(y)|grad_y s_j|^2
             +(1/2)integral_Gamma_j |V.nu_j| |q_j|^2. (19.2)

Indeed its bulk part is integral r_V|grad_y s_j|^2+W_V,j/2, and adding
the entire negative wall part turns W/2+W_- into the displayed absolute
wall moment. All integrals are finite by Section18. Thus a sign-changing
bulk/wall cancellation does not erase this actual finite cost.

Both nonnegative terms have precise original-source realizations:

    N_V,j=integral_Gj r_V(y)|grad_y S_j q_j|^2
             +(1/2)integral_Gamma_j |V.nu_j||q_j|^2. (19.3)

In particular if this V captures any chosen original wall patch with
positive weight h=V.nu_j there, its negative budget is at least
(1/2)integral_patch h|q_j|^2. This is a lower cost bound; it is not the
unproved upper absorption against E_s/2+E_D/k. It does not assert that
an arbitrary desired collar vector field is represented by a transverse
stream function, or that V is a legal full collar-to-translation extension.

The bulk is also strictly positive for every nonzero such V on the
actual nonzero scattered field. Here is a check of that statement rather
than an assumed coercivity constant. If S were identically zero, the
two-dimensional Killing equations give all second derivatives of V zero:
2 partial_i partial_j V_l = partial_i(2S_jl)
 +partial_j(2S_il)-partial_l(2S_ij). Thus V is affine, and compact
support forces V=0. A nonzero V has r_V>0 on an open transverse disk.
For sufficiently large |t| the entire cylinder over a smaller disk is
in the own exterior. If its weighted bulk energy were zero, both
transverse derivatives of s_j would vanish on an open fluid set. Interior
analyticity of Helmholtz solutions and connectedness of G_j propagate
that vanishing throughout G_j. Outside a containing ball, s_j would then
be a function of t alone; Helmholtz gives f''+k^2 f=0 there. Taking
|y| to infinity at fixed t and using the outgoing O(|x|^-1) expansion
forces f(t)=0, hence s_j=0 throughout G_j by unique continuation. Its
complete Dirichlet boundary would say p=0, impossible for the original
plane. These are the regularity/continuation and source hypotheses used
in accepted edce6d1507222d53, not a quantitative new propagation theorem.

Consequently N_V,j>0 for each nonzero V. This supplies no geometry-uniform
lower bound and no strictly small upper coefficient. Finiteness and
strictness of this actual source norm are different from A2.

The hidden-fluid accounting can be made explicit. Define

    E_V=integral_E r_V(y)|grad_y s|^2,
    Y_V,j=integral_Oj r_V(y)|grad_y u_j|^2,
    A_V,j=integral_Gamma_j |V.nu_j||q_j|^2.

Since grad_y p=0, each full budget is

    N_V,j=E_V+Y_V,j+A_V,j/2.                         (19.4)

The common exterior term E_V is the SAME nonnegative finite term on
both sides. The filled integrals contain their own fields on every
hidden common-fluid component. Thus

    N_V,1-N_V,2=Y_V,1-Y_V,2+(A_V,1-A_V,2)/2,         (19.5)

but subtracting the two budgets removes, rather than estimates, E_V.
There is no established inequality ordering the two Y_V or A_V terms.
The first unpaid step in this concrete implementation is now an
independent upper comparison for the source quadratic E_V+Y_V,j and
the complete absolute wall moment, together with a proved transfer to
the accepted collar multiplier. Formula (19.4) retains rather than
solves that positive source load. Neither a finite source norm nor
compact connected walls provide the missing numerical coefficient.
## 20. Compressible fixed transverse tests and their complete original-wall fee

2026-10-12 21:12UTC. AUTHOR / UNVERIFIED main derivation. To pursue rather
than merely rename Section19's missing isotropic/source control, allow a
general smooth compactly supported transverse vector V(y) and real scalar
a(y). Both are independent of t=d.x and V.d=0. This is still a fixed
cylindrical comparison, not a far scaled cutoff. Apply its stress to the
ACTUAL scattered field s_j=U_j-p=-S_jq_j. This is not a new illumination
or a freely specified outgoing field. The complete p-dependent wall terms
are evaluated below; changing from U to s is not free.

Set M=2sym DV+(a-div V)Id and
W=k^2(div V-a)-(1/2)Delta_y a. Direct Helmholtz stress differentiation gives

    div J_s=grad bar(s_j).M grad s_j+W|s_j|^2,
    J_s=T(s_j)V+a Re(bar(s_j)grad s_j)
                          -(1/2)|s_j|^2 grad_y a.                 (20.1)

All coefficients have compact transverse support. On that cylinder
s_j and partial_d s_j are O(|t|^-1), grad_y s_j=O(|t|^-2), so the
complete bulk is absolutely integrable. The end fluxes tend to zero:
T(s)V.d is O(|t|^-3), the real scalar flux is at most O(|t|^-2),
and grad_y a.d=0. These estimates follow from the SAME compact original
wall source, with no arbitrary-input propagation estimate.

The original wall values are s_j=-p and
grad s_j=q_j nu_j-ik d p. Keeping the cross term explicitly gives, for
any real vector V before its transverse specialization,

    T(s_j)V.nu_j=(V.nu_j)|q_j|^2
       -2k(V.d) Im(bar(p)q_j)+2k^2(d.nu_j)(V.d).                  (20.2)

This follows by expanding both the quadratic tensor and the scalar
|grad s_j|²-k²|s_j|²; the terms containing
(d.nu_j)(V.nu_j) Im(bar(p)q_j) cancel between them. Thus V.d=0 removes
exactly the last two displayed terms, not any of the scalar wall fees.
The latter are

    a Re(bar(s_j)partial_nu_j s_j)=-a Re(bar(p)q_j),
    -(1/2)|s_j|² partial_nu_j a=-(1/2)partial_nu_j a.

The full original-own-exterior identity is therefore

    integral_Gj [grad bar(s_j).M grad s_j+W|s_j|²]
     + integral_Gamma_j [(V.nu_j)|q_j|²-a Re(bar(p)q_j)
                                      -(1/2)partial_nu_j a]=0.  (20.3)

Every own-wall portion, with actual q_j and p of coefficient one, remains.
The last term can also be written -(1/2)integral_Dj Delta_y a by ordinary
divergence on the smooth bounded material. It need not have either sign.

In particular choosing a=div_y V permits a nonzero transverse trace in
the strain and gives a finite comparison involving the isotropic energy:

    integral_Gj [2sym(D_y V):Re(grad_y s_j tensor grad_y bar(s_j))
                          -(1/2)Delta_y div_y V |s_j|²]
     + integral_Gamma_j [(V.nu_j)|q_j|²
              -(div_y V)Re(bar(p)q_j)
              -(1/2)partial_nu_j div_y V]=0.                     (20.4)

Relative to the solenoidal test, the exact new payments are a zeroth-order
actual scattered-source quadratic, a COMPLETE linear original-q pairing,
and a known geometric scalar flux. None was implicitly set to zero. They
are finite; no favorable sign or strict source-loss coefficient has been
proved for their sum. This explicitly tests the compressible repair of
the trace-free comparison, rather than assuming the missing isotropic
component is now controlled.

For the two-wall difference the new linear source term is also an exact
compact-relative-field pairing, not additional data. Let W_j be U_j on
G_j and zero on D_j, H0=W_1-W_2. Equal far fields imply H0 is compactly
supported and H1; its distributional Helmholtz source is

    (Delta+k²)H0=q_1 delta_Gamma1-q_2 delta_Gamma2.

The positive sign follows from the material-outward normal and the zero
Dirichlet value. Test with a(y)bar(p), first multiplied by a cutoff equal
to one on the compact support of H0 and both walls. Since partial_d a=0,
the exact original-q comparison is

    integral_Gamma1 a bar(p)q_1-integral_Gamma2 a bar(p)q_2
                    =integral_R3 H0 bar(p)Delta_y a.              (20.5)

Taking real parts gives precisely the source difference in (20.3)--(20.4).
There is no boundary term at infinity and no new incident wave. On hidden
common fluid H0=U_1-U_2, not zero by definition. On the two material/fluid
differences it is the respective signed own field. Thus (20.5) retains
all actual hidden and filled contributions.

The fixed-interaction problem after this additional attempt is concrete:
bound the full signed combination in (20.4), including (20.5), in a way
that transfers to the collar and defeats Fwd-E_D/k. Replacing the new
linear source pairing by zero because the far fields agree is invalid:
the test a(y)bar(p) is not homogeneous Helmholtz unless Delta_y a=0.
Compact support would then force a=0. The paid compressible comparison
is an unfinished source estimate, not A2 or a refutation of all fixed-
interaction methods. It is outside the frozen whole A33 review.
### 20a. Carrying the compressible source term through the entire pair

The linear source in (20.5) can be combined with the filled material terms
exactly. This further calculation checks whether it supplies an additional
signed input after joint elimination. It recovers the inherited relative-
stress structure, rather than claiming that structure as a new bridge.

Let s_ext,j=W_j-p globally; it equals the physical scattered field in G_j
and -p in D_j. It is the continuous original single-layer field -S_jq_j.
This last assertion uses the full source, not uniqueness of an interior
Dirichlet problem at k: zero extension gives (Delta+k²)W_j=q_j delta_Gamma_j;
both W_j-p and -S_jq_j are globally outgoing distributional solutions
with this source. Their difference is an entire homogeneous outgoing
Helmholtz solution and is zero. No interior resonance is inverted.
Since grad_y p=0, the material contribution to the scattered bulk in
(20.4) is exactly -(1/2)integral_Dj Delta_y a for a=div_y V. Thus its
known scalar wall flux incorporates that material contribution, giving

    integral_R3 [2S:Re(grad_y s_ext,j tensor grad_y bar(s_ext,j))
                               -(1/2)Delta_y a |s_ext,j|²]
      +integral_Gamma_j [(V.nu_j)|q_j|²-a Re(bar(p)q_j)]=0.       (20.6)

Here S=sym D_y V. The whole-space integrals are finite on the fixed
transverse support; there is no distributional squared jump, because
s_ext,j is continuous and locally H1.

Subtract j=2 from j=1. We have

    |s_ext,1|²-|s_ext,2|²
        =|W_1|²-|W_2|²-2Re(bar(p)H0),
    grad_y s_ext,j=grad_y W_j.

The added bulk term +integral Delta_y a Re(bar(p)H0) cancels the
negative complete linear wall-source difference by (20.5). Hence

    integral_Gamma1 (V.nu_1)|q_1|²
      -integral_Gamma2 (V.nu_2)|q_2|²
     =-integral_R3 [2S:Re(grad_y W_1 tensor grad_y bar(W_1)
                                -grad_y W_2 tensor grad_y bar(W_2))
                   -(1/2)Delta_y a (|W_1|²-|W_2|²)].              (20.7)

The integrand vanishes in the common unbounded region E. Equivalently,
the right side is minus the corresponding integral on O_1 plus the
corresponding integral on O_2, each with its actual u_j. Every hidden
common-fluid part keeps the two different own fields. The common collar's
positive energy also cancels and cannot be counted again on this side.

Choosing V=y near the bounded materials and filled regions recovers
W_perp,1+2Y_1=W_perp,2+2Y_2 from the whole geometric manuscript; it adds
no new original-source sign. More general fixed V retains the complete
Hessian and scalar filled terms in (20.7), which have no proved favorable
ordering. This explicit cancellation prevents the paid linear source
from being counted a second time as an independent coercive contribution.
The fixed-interaction attempt remains unfinished precisely at a new
source-selected sign/upper estimate and a valid noncanceling collar
transfer, not at the writing of its full source equation.
