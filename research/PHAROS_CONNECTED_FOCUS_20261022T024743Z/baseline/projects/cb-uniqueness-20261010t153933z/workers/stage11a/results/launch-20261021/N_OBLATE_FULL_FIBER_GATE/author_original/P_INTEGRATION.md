# Final integration: supplying F1–F5 and proving the unconditional theorem

F and C below mean the complete internal statement/proof blocks above.
Neither name is a citation to an unverified external lemma. Their proofs
are part of this manuscript. We now check their common physical object,
all quantifiers, the complex-domain restriction and the final conclusion.

## A. One fixed experiment and one whole material

Fix the k,d,c,a,s of the final theorem. Both blocks use
p(x)=exp(ik d·x), with coefficient one, the same physical map X,
the same closed radius-a disk K in the plane perpendicular to d,
and the same whole graph material D_g. Their real inverse formulas
are identical: C's dimensionless discriminant is a^(-4) times
F's discriminant, and both select the unique positive xi off K.
In particular the set denoted E in F equals A0 in C, including
the open neighborhood of the disk within its material. No boundary-only
identification is being used.

F writes U_D=p+u_D with u_D outgoing. C writes U_D=p+s_D and reserves
u_D for the material-zero extension of U_D. These are notation changes
only; physical U_D and FF4 in the two blocks are exactly the same.
Every comparison in the integration concerns U_D. Every filling or
budget norm concerns C's ambient u_D. The plane is never normalized
by a continued-field norm, a flux, a source or a modal coefficient.

The two constructions of the reference also coincide. F §§3–8
construct its field from the full original-plane load and identify
it with the actual reference field on all G_A0. C's reference H0 is
the exact C142 physical continuation on all R³\K. Both solve the
real Helmholtz equation on that entire domain. It is connected,
as shown independently by the real coordinate diffeomorphism.
Their equality on G_A0 therefore gives equality everywhere on R³\K.
This identifies the reference value without any angular basis choice.
In particular F's reference face limits on a fixed interior annulus
are C's physical face limits. F's area-orthonormal sphere basis and
O's L²(-1,1)-orthonormal basis need not be identified coefficientwise;
O explicitly accounts for the factor sqrt(2pi) in its own proof.

## B. Fixed budget, reference height and then the thinner core

Follow C's order, without a perturbation or a competitor present.
Put ell=s+2+1/a, r=|c|+a sqrt(1+ell²)+2 and L=r+3.
The disk K has zero three-dimensional volume and connected complement.
The complete internal Z proof gives epsilon_0>0 and a finite M_res
for every individually smooth admissible B confined in
N_epsilon_0(K), including its entire anti-dual inverse. With its
fixed total-field load ell_p, put C_B=M_res||ell_p||_(H¹(B_L)').
This is an independently established bound for the actual whole
material-zero total field whenever that confinement is later proved.
No matching assumption occurs in selecting epsilon_0 or C_B.

Use the complete internal O proof to fix its annulus P and j_*>0.
We use these same P and j_* at every subsequent consumer step.
O gives uniform physical reference limits on closure(P), on both
sides of the disk. Select one delta>0 with

    delta<min(1, |P|j_*²/[16(1+C_B²)]),
    sup_(y in closure(P)) |H0(y±delta d)-H0^±(y)|<=j_*/8

for both signs. These conditions are simultaneous because the
reference limits are uniform and the first upper bound is positive.
In particular |P|j_*²/(8delta)>C_B². Select next

    0<b_c<min(1,s/4,epsilon_0/(4a),delta/(4a)).

Set Acal=X([b_c/4,ell]×S²),
Sigma_±=closure(P)±delta d, Q_ext=X((s+1,s+3/2)×S²), and
Omega_c=X((b_c,ell)×S²), exactly as in C. No later step changes
delta, b_c or these sets. C I proves all inclusions, including
K_b_c subset N_epsilon_0(K), both observation sheets strictly
inside Omega_c, the whole normal cylinder inside B_r, and fixed
radial/sphere paths in Omega_c joining both sheet neighborhoods
to the actual seed. All this geometry precedes any B.

The full C III reference construction gives tau_geom>0 and its
single holomorphic realization of H0 on T_(2tau_geom)(Acal).
Its real inverse coordinates are nonsingular, including at both
axes. This is the reference tube used in the remaining argument.

## C. The global forward field supplies the entire tube interface

Apply the complete construction F at this fixed reference. It gives
a finite angular width S, a positive forward radius epsilon_fwd,
a finite C_F and a connected conjugation-invariant open physical
domain mathcal D in C³ containing ALL R³\K. For every allowed
g with ||g||_S<epsilon_fwd, its actual field has one holomorphic
Helmholtz continuation H_g on mathcal D, with

    sup_mathcalD |H_g-H_0^F|<=C_F||g||_S.             (J.1)

The choices in F depend only on k,d,c,a,s. We may either perform
them now or keep the same choices made earlier from that reference.
They do not depend on the height/core or create a reverse dependency.
The full all-m inverse, original load and negative-weight test-slot
estimates are supplied in F §§1–6. Normal convergence in F §7 and
the entire-overlap outgoing Green gluing in F §8 pay this particular
global physical domain and (J.1).

The distinction between those last two steps is necessary here.
F's finite separated rectangle only has upper edge b+2=s+4.
C's ell=s+2+1/a can exceed that edge. We do not place Acal in
the rectangle or enlarge it by assertion. Acal is a compact subset
of R³\K, so it lies in the GLOBAL mathcal D already constructed
by F §8. The exterior part of that domain is obtained from the
actual full Cauchy data on a fixed physical sphere. Thus it covers
the entire Acal for every allowed a, including the stated large ell.

Let d_A be the smaller of 1 and the distance from Acal to the
closed complement of mathcal D; if that complement is empty set
d_A=1. Compactness and openness give d_A>0. Choose, for example,

    tau=(1/8)min(1,tau_geom,d_A)>0.                    (J.2)

Then the closure of T_(4tau)(Acal) is compactly inside both
mathcal D and T_(2tau_geom)(Acal). This is a sufficiently small
tube chosen AFTER the entire shell is fixed, not an assertion
about an arbitrarily prescribed tube width. All its choices
are independent of g and B. Both domains and the tube are
invariant under physical conjugation.

The C142 reference on this tube and H_0^F agree on its real
shell interior by A. The tube is connected: Acal is connected,
and its union of complex balls of any fixed positive radius
is connected. Local identity in real boxes followed by the
holomorphic identity theorem consequently gives equality on
ALL T_tau(Acal), indeed on the larger common buffer tube.
Thus the baseline in (J.1) restricted here is exactly C's H0.

Take epsilon_F=min(epsilon_fwd,1) and m(e)=C_F e on
[0,epsilon_F). This is finite, nondecreasing, m(0)=0 and
m(e) tends to zero with e. The five consumer conditions hold:

1. F1: S,tau,epsilon_F,m are fixed before every g and B; real
   holomorphy and ||g||_S are exactly the same input class.
2. F2: use the restriction of the ONE global H_g to the entire
   tube T_tau(Acal). There is no separate choice of local germs.
3. F3: the complex Helmholtz equation is retained on that whole
   tube under restriction, with the same fixed k.
4. F4: when e<1/4, every point of Q_ext has xi>s+g(omega),
   and is in the actual G_D_g. F already identifies H_g with
   the actual U_D_g at every real exterior point, so gives
   the entire fixed seed identity with coefficient one.
5. F5: restriction of (J.1), with the baseline just identified,
   gives exactly sup_T_tau(Acal)|H_g-H0|<=m(e).

Sharp conjugation in C is therefore defined on the same physical
domain, and both its equations inherit the same error bound.
C's smaller biholomorphic products Omega_2,Omega_3,Omega_4
are chosen inside this tube by its explicit III.1 estimates.
Every Cauchy derivative and division constant may depend on
this fixed tau. No uniformity as tau tends to zero is needed.

The stronger physical-face estimates of F §§9–10 remain fully
proved in the retained text, but the consumer uses only the
fixed positive-height values just supplied. It never identifies
the two physical faces or assumes one ambient H_g through K.
The reference jump and height were selected from C's complete O
proof before the core, not from an unknown perturbed field.

## D. One final positive threshold and all original competitors

With S and tau fixed, run the remaining constant choices in C
III–VII. These fix h,tau_ang, the entire reference common-zero
products and joint margin eta_*, M2, chi,C_map and delta_amb.
C II proves the exact C142 C0–C4 inputs and applies accepted
fact_id f0504a2b98a31670 part 4 to obtain (W). C VII constructs
the full smooth ambient map, its whole-material identity and
ambient C1 norm, and uses accepted part 2 at its exact radii
r<r+1<L. All of this precedes selection of g or B.

Use C X's strictly positive epsilon_geom, epsilon_pair and
epsilon_map and put

    theta_H=min(j_*/8,h eta_*/8),
    epsilon_error=theta_H/[2(1+C_F)].

Choose any

    0<epsilon<min(epsilon_F,epsilon_geom,epsilon_pair,
                                  epsilon_map,epsilon_error). (J.3)

For e<epsilon, m(e)=C_Fe<theta_H. Hence all geometric,
quotient, ambient-map and observation errors in the complete C
proof hold simultaneously. All quantities in (J.3) depend only
on the original fixed reference parameters and our fixed choices.
If epsilon_fwd was originally larger than the optional reference
jump threshold in F, that optional threshold may also be included
in this finite minimum; it does not change any consumer parameter.

Fix any such g. F or C VI/VII gives legality of the whole D_g.
Let B be ANY original legal CB body with its full complex FF4 data.
If B differs from D_g, C VII first gives the complete hidden-fluid
conclusion and strict closure(B) compactly inside D_g, via the
native fact just cited. This is the only native reduction; no
unknown response or confinement has been presumed.

C IV–VI proves the full three-complex-variable quotient dimension
bound, with both axial lines, singular zeros, both reflections,
generic known-wall division and fixed proper projection margins
retained. C VIII then takes the maximum of xi over the ENTIRE
closure(B). If that maximum exceeded b_c, its actual upper shell
and increasing radial path give a true exterior wall half-box.
The actual nonzero conormal yields a two-parameter analytic wall
and a common complex hypersurface, contradicting that dimension
bound. This is the complete internal argument C VIII, not an
extra confinement premise. Consequently closure(B) subset K_b_c.

Only now does the independently fixed Z budget apply to B.
C I/IX gives one connected actual-fluid region Omega_c joining
the outer equality seed to both observation-sheet neighborhoods.
Unique continuation of the same actual U_B identifies its two
values with H_g. The four separately controlled errors from the
reference jump leave modulus at least j_*/2 between them.
The material-zero u_B lies in H1 on the whole observation cylinder,
including every material and fluid piece. C IX's slice estimate
therefore gives the impossible chain

    C_B² >= ||u_B||_H1(B_L)²
          >= integral_(P+(-delta,delta)d)|partial_d u_B|²
          >= |P|j_*²/(8delta) > C_B².

The complete Z proof, O proof and C localization/slicing proof
above justify every part of this chain. No source is deleted,
no homogeneous equation is imposed through B, and no screen
limit or capacity-small hypothesis is inserted. Thus B=D_g.
The body D_g is itself a member of its fiber, so that fiber is
exactly {D_g}. This proves the final theorem of S.md as one
unconditional author proof for every fixed axial oblate reference.

There remains no independent F1–F5 premise in this final theorem.
This is the author's completeness conclusion, not a native
correctness verdict. No gate or new fact is claimed in this round.
