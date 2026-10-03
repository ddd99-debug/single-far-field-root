# C105 Author A: complete complex inverse and common-disk selected iteration

AUTHOR_RESEARCH proof candidate. This is a separate strengthening of
PARAMETER_REGULARITY_PROOF_001 plus CROSSCHECK_AND_REFINEMENT_002, which remain
preserved as a finite-C2 fallback. It uses the same exact C095 section and
the same complete dependency statements recorded there. Requested
gpt-6-astra/ultra, backend UNKNOWN. No author-side service or review call.

This document supplies the uniform COMPLEX operator estimate asked for in
the lead's PAIRED_COMPLEX_FLUX_TEST_002. It does not infer it from a spherical
diagonal or from a favorable old verdict. It uses the corrected finite
twelve-derivative proof at angular orders r=0,4, then accounts for every
term of the actual augmented projected operator. The limit analyticity
conclusion is proved only after the complete common-disk induction.

## 1. Coordinates, sources and exact claim to be proved

Use all definitions from A's PARAMETER_REGULARITY_PROOF_001: a,b,qbar,
gamma,alpha,beta, v=1/10, the entire q0 and Q_j, normalized angular spaces
A_tau^p with p=1/4, E_H with twelve logarithmic map derivatives, and the
actual sequence H_n,delta_n. Write D(Q)=Re log(1/Q). Fix compact width
intervals such that H>=H_infty and

    sigma=H-D(Q)>=sigma_min>0,

for every Q in a sufficiently small FIXED complex disk about qbar. Log Q
has one branch there and |Q|<q_max<1. The real interval u in [.08,.09]
has a sufficiently small fixed complex neighborhood. The phase chi has a
fixed strip modulo 2pi. These are external parameter neighborhoods, not
moving angular spaces in a holomorphy assertion. The moving number sigma
will only be used for norm estimates.

Complexify the REAL coefficient coordinates (Phi,Q,c,t,u,chi). At real
coordinates the incident and its conjugate are q^+,q^-; continue their
coefficients holomorphically. Thus q^+=(1-t)q0^++t p^++sum c_j Q_j^+,
q^-=(1-t)q0^-+t p^-+sum c_j Q_j^- with p^+-=exp(+-i x3),
zeta^+-=u+-i v, exp(i chi)^-=exp(-i chi). The fixed source coefficients
in q0^- and Q_j^- are conjugated; the variable coordinates are NOT.
Both families have exactly the SAME Phi,Q,c. The minus exterior solver
is incoming, with H_l^-=j_l-i y_l. The plus exterior solver is outgoing,
with H_l^+=j_l+i y_l. Only the plus field on the real slice is physical.

Let eps denote

    ||Phi-bw||_(12,H)+|Q-qbar|
        +||q^+-q0^+(u,chi)||_L+||q^--q0^-(u,chi)||_L.

Shrink the fixed neighborhood so eps<eps0. The old source compact is
chosen before eps0, uniformly over the small complex u/chi neighborhoods.
All embedding arguments stay inside that compact with its strict margin.

The carrying estimate is

    ||Ltilde_(Phi,Q,q,u,chi)-Ltilde_seed(u)||_(sigma) <= C eps,       (U1)

where Ltilde is the FULL complexified augmented operator on
A_sigma^p x C^2, normalizing physical row n+3 by
D_n(Q,u)=(Q/qbar)^(n+1)D_n(u) and retaining rows 1,2. C is uniform in H,
sigma and all the stated small complex coordinates; it has NO delta
factor. In particular inverse norm <=2M is available for eps0 small,
where M is a uniform bound for the complex seed inverse. The same proof
retains the shape-only full high operator, when that operator is used.

## 2. Uniform complex forward estimates at the current modulus

The required complete propagation facts follow from the exact old kernels,
not from differentiating Q^N in one unshifted space. Put

    s(x)=(1-x)log Q, r(x)=Q^(1-x), w(x)=sigma+x D(Q), 0<=x<=1.

On the angular ellipse of width w(x), the two meridian arguments have
moduli between exp(-H) and exp(H). Their minimum is
|Q|exp(-sigma)=exp(-H); their maximum at x is
exp(sigma)|Q|^(1-2x)<=exp(sigma)/|Q|=exp(H).
The phase of Q rotates these arguments and does not change either bound.
Both pole centers +-r(x) have uniformly positive distance from the
annular boundary since sigma>=sigma_min. Their removed divided-difference
and potential expressions therefore have uniformly bounded derivatives
on fixed pole disks, exactly as in corrected an:leibniz. Away from those
disks the denominators are uniformly separated. This is the domain needed
for the finite-map-derivative estimates even at the terminal width H.

For each sign the gauge potential is

    V_Phi=e^(2s)(J-b^2)+(J/M^2-1)/(4(1-mu^2)).

At Phi=bw it vanishes. Its required multiplier norms at orders p and p+4
are O(||Phi-bw||_(12,H)). To see the linear factor without a parameter
Cauchy loss, differentiate the finite coefficient expressions between bw
and Phi: the numerators vanish at bw, all denominators and branches stay
in their fixed algebra balls, and the pole-disk formulas use fixed disks.
The finite derivative bookkeeping is precisely r=0,4, not arbitrary r.

For the outer conormal, use the pulled variational matrix
A_X=det(DPsi)DPsi^-1DPsi^-T and mass det(DPsi), with the fixed plus or
minus outer spherical DtN. Their differences from the real spherical
coefficients, and their first four rotation derivatives, are O(eps_Phi).
The identity

    T_X^-1-T_b^-1=-T_X^-1(T_X-T_b)T_b^-1

proves the same linear factor for the inverse. Differentiating the
coefficients and inverse gives finite sums of bounded inverses and these
coefficient derivatives, with at least one small factor in each difference.
The FULL Leibniz rule retains all differentiated inputs. The exact rotation
moments therefore give

    ||(Lambda_X^+- -Lambda_b^+-)f||_(H,r-3/4)
       <=C eps_Phi ||f||_(H,r+1/4), r=0,4.                     (U2)

This argument is valid for small COMPLEX coefficients: the reference
inverse is the fixed spherical one; perturbative bounded inversion does
not require real coercivity of the perturbed form. Incoming reference
invertibility follows from the same uniqueness proof with reversed flux
sign. All products and transposes in the continued coefficients are
bilinear. The Hermitian norm is only used for the estimates.

The old spherical Green kernels, for each sign, have complex radial
denominators H_l^+-(bQ). Finitely many low-degree denominators stay nonzero
on the fixed Q disk; for all remaining l the uniform large-order series
on a compact complex radial set gives the same bounds. After conjugating
the intermediate trace by Q^(-x N), the forward factors cancel and the
reverse factor is exp[-2l Re(s(x')-s(x))]<=1 in its ordered region.
The second, radially reflected, Green product is no larger. The segment
length is bounded by |log Q|. These observations reproduce the original
Green integral bounds on C([0,1],A_sigma^p) with uniform constants. At
order p+4 use (U2) at r=4. The perturbation is O(eps_Phi), hence <1/2
for a fixed eps0; its Neumann inverse is uniform. Consequently

    ||K^+- -K_sph^+-(Q)||_(A_sigma^p -> A_sigma^p)
          <=C eps_Phi,                                             (U3)

and the analogous p+4 bound holds. Here

    K^+-=Q^-N M_1^1/2 E^+- Q^-1/2 M_Q^-1/2,
    K_sph,l^+-(Q)=Q^(-l-1/2)H_l^+-(b)/H_l^+-(bQ).

Every degree is included. This proof compares with the sphere at the SAME
complex Q before comparing with qbar. No Q-versus-conjugate-Q exponential
or unnormalized different-radius comparison is made.

## 3. Uniform complex normals, projection and source/control bounds

The plus and minus actual incident traces have bounded order p+4 norms
by the X_L derivative estimate on the fixed central compact. The trace
difference after a geometry/source change is O(eps_Phi+eps_source), by
the ordinary derivative of those explicit analytic compositions and the
same finite rotated derivatives. Apply the p+4 Green construction in
section 2 and its resolvent identity. One radial derivative costs one
polynomial order in the full kernels. Including the exact factors
(Q sqrt J_Q)^-1 and J_1^-1/2 gives the normal differences at order p+3.

For comparison use the ROUND problem at inner radius bQ with the SAME
q0^+-. It has only degrees 0 and 3, so its normal factors differ from the
original qbar seed ones by O(|Q-qbar|) in every fixed width in our compact
range. Their finite radial coefficients are holomorphic with nonzero
Hankel denominators. This supplies, with NO shrinking-width loss,

    ||a^+- -gamma(1+zeta^+- P3)||_(sigma,p+3)
      +||b^+- -(alpha+beta zeta^+- P3)||_(H,p+3) <= C eps.       (U4)

The phases exp(+-i chi) have already been removed in a,b. This is the
complete actual normal estimate, including source change and Q change;
it is not continuity restricted to real Q.

For the field slots define

    R f=(zeta^+ f^--zeta^- f^+)/(2iv),
    S f=(f^+-f^-)/(2iv), b_R=R b, b_S=S b, m=b_S/b_R,
    J_b f=[(1+m zeta^-)f^+-(1+m zeta^+)f^-]/(2iv).

The exact seed identities b_R=alpha and b_S=beta P3 hold for complex u
as algebraic identities. Equation (U4) makes b_R-alpha a small multiplier
in the full width-H algebra. The uniformly convergent reciprocal series
therefore gives

    ||m-(beta/alpha)P3||_Mult(A_H^p) <= C eps,              (U5)

and a uniform reciprocal b_R^-1. The high p+3 multiplier control is enough
for all products used here; no division by either b^+ or b^- occurs.

Similarly, for the actual finite-source mismatches F_j^+-, the complete
projected columns G_j=c0 J_b(F_j^+,F_j^-) satisfy

    ||G_j-P_j||_(H,p)<=C eps.                              (U6)

At the original seed G_j=P_j exactly even for complex u, by the formal
reflection identity zeta^+ zeta^-=u^2+v^2. For changed Q at a sphere the
source responses have finite degrees j; their radial coefficients change
O(|Q-qbar|). The geometry/source/normal differences are controlled by
(U3)-(U5). Actual G_j away from the seed is never replaced by P_j.

The two-slot actual residual F obeys the full normalized forcing bound

    ||N_(Q,u)P>=1 c0 J_b F||_(sigma) <=C (||F^+||_(H,p)+||F^-||_(H,p)).
                                                                    (U7)

Indeed Q^-N identifies width H with sigma in absolute norm, and all J_b
coefficients are bounded width-H multipliers. This is the whole incident
forcing, including all tail components, not an independently selected load.

## 4. The COMPLETE uniform small-perturbation inverse estimate

For f=(f^+,f^-), the augmented map is

    L_*(h,d)=P>=1{c0 J_b(E^+(a^+h),E^-(a^-h))-sum_j d_j G_j}.

In each of its two h-terms write the exact factorization

    Q^-N M_out E^+- M_in
      =(Q^-N M_out M_1^-1/2 Q^N)
                   K^+- Q^1/2 M_Q^1/2 M_in.                    (U8)

M_in is the actual inner normal a^+-; M_out contains precisely the
coefficient (1+m zeta^-)/(2iv) or -(1+m zeta^+)/(2iv). All geometric
multipliers are in their written order. For ANY output multiplier B,

    ||Q^-N B Q^N||_(A_sigma^p)=||B||_(A_H^p),                 (U9)

because Q^N is an isometric identification up to diagonal unitary phases
between those two weighted coefficient norms. Thus the deformed remainder
in M_out M_1^-1/2, which is O(eps) by (U5) and the geometry bounds, stays
O(eps) after the COMPLETE matrix conjugation. This is valid for an infinite
multiplier, not just a banded or diagonal one.

Its SEED part is a fixed polynomial of degree at most 3, with uniformly
bounded complex-u coefficients. Conjugating that part at Q and at qbar
changes each of its finitely many diagonals by a bounded power
Q^(j-l)-qbar^(j-l), |j-l|<=3. The corresponding operator difference is
O(|Q-qbar|), uniformly in sigma. This finite-band comparison is used ONLY
for the seed polynomial; the actual deformed remainder used (U9).

For the spherical transfer put

    m_l^+-(Q)=Q^-l H_l^+-(b)/H_l^+-(bQ).

All degrees satisfy a uniform bound and a uniform Q-derivative bound on
the chosen complex disk. The finitely many low degrees follow from their
nonzero denominators. For the entire high tail,

    partial_Q log m_l^+-(Q)
       =-l/Q-b (H_l^+-)'(bQ)/H_l^+-(bQ)=1/Q+O(1/l),          (U10)

by the uniform differentiated complex radial series. The normalized
diagonal tends to Q, up to its fixed radius convention, and is uniformly
bounded away from zero. Formula (U10) consequently compares it to the
qbar diagonal in operator norm with O(|Q-qbar|). This is ONE ingredient
in (U8); it is not the proof of the full inverse on its own. The scalar
Q^1/2 factors and seed gauge factors also vary by O(|Q-qbar|).

The inner normal difference in (U4) is an O(eps) multiplier at sigma.
Inserting these decompositions and (U3) into the full product (U8), and
telescoping the product, bounds its difference from the normalized seed
term by C eps. The same argument applies separately to the incoming
term; it does not presume any cancellation of their remainders. All
tail-to-head and head-to-tail entries are controlled in the resulting
operator-norm inequality.

For the exact high normalizer write d_n(u)=D_n(u)/qbar^(n+1). Then

    [N_(Q,u)f]_n=Q^2 d_n(u)^-1 (Q^-N f)_(n+3).

The diagonal d_n(u) and its inverse are bounded uniformly, and analytic
in u in a fixed complex strip. In the finite head this follows from the
nonzero fixed denominator; in the tail it follows from the explicit
linear-in-u denominator and its uniform relative coefficient bound in
an:denominator. The shift by three is bounded uniformly on the compact
sigma interval. Q^2 changes by O(|Q-qbar|). Physical rows 1 and 2 are
bounded finite coefficient functionals of the full expressions and are
retained unchanged. This proves the h-block contribution to (U1).

For the two control columns, (U6) and (U9) bound the entire high normalized
remainder by C eps. The seed P1,P2 have no high coefficients; their two
unchanged low coordinates are exactly the seed control columns. Thus
(U1) holds for the FULL augmented operator including both controls.

The seed inverse is uniformly bounded on all real u and sigma in their
compact ranges by the exact certificate and full Hilbert completion.
Its normalized coefficients have bounded u derivatives in operator norm:
the matrix has the specified finite bandwidth, tail coefficients are
uniformly controlled by the full radial-ratio bounds, and denominator
derivatives have the just stated relative bound. Conjugation by the
compact range of sigma weights and row/column bounds gives a uniform
derivative bound. A FIXED small complex-u strip therefore has a uniformly
bounded seed inverse by Neumann perturbation. Let its norm be <=M.
Choose eps0 with MC eps0<1/2 in (U1). It follows that

    ||Ltilde^-1||<=2M                                      (U11)

on the WHOLE stated complex state neighborhood, uniformly in H and the
current sigma=H-D(Q), without any delta factor. The correction satisfies

    ||h_A||_(sigma,p)+||h_B||_(H,p)+|d|<=C e,
    e=||F^+||_(H,p)+||F^-||_(H,p).                          (U12)

Here h_B is the exact continued R-recovery and (U7) supplies its forcing.

This establishes the previously open full uniform inverse estimate. Its
proof used actual normals, true source/control responses, both companion
transfers, all multiplier remainders, the exact variable normalizer,
and both low rows. No eigenvalue simplicity, finite-mode solve, or freely
chosen two-phase physical field was assumed.

## 5. Holomorphy on smaller widths is local, while the estimates are uniform

At ANY complex state in a smaller version of the neighborhood of sections
1-4, fix a state ball of radius c delta and a constant input width just
as in A's finite-C2 proof. The outer required widths stay below the given
geometry width by a portion of delta. Finite harmonic matrix entries of
the outgoing and incoming kernels and the multiplier formulas are
holomorphic; the bounds in sections 2-4 and operator Cauchy formulas give
norm holomorphy on these fixed local spaces. The inverse exists by (U11),
not by a real-center-only assertion. It is holomorphic locally by the
resolvent identity or its local Neumann series.

Uniqueness makes these local constructions agree on overlaps and on the
real slice with the original full correction. Restricting a higher-width
solution to a smaller width solves the identical complete equations;
the inverse there is unique. Consequently local choices of sigma or
margin do not change the selected correction. Norm estimates at the
current sigma involve Re log Q, but this number is never substituted into
a formula for a parameter-holomorphic map; it is only the proof's choice
of norm. No holomorphy of Re log Q is asserted or needed.

The complete Laurent reconstruction with the SAME Q has denominators
1-Q^(2n), uniformly nonzero. Its two directions have the exact norm
matching |Q|^n exp[-(sigma-delta)n]=exp[-(H-delta)n]. Thus the ORIGINAL
loss estimate extends to the full pair:

    ||Xi||_(12,H-3delta)<=C delta^-15 e, |dQ|+|d|<=C e.      (U13)

Even complex Fourier coefficients replace real even coefficients. The
formal normal part is (f(w)+f(1/w))/2, and the tangential scalar on the
outer circle is (f(w)-f(1/w))/(2i). These formulas involve no conjugation
of the complex state. The tangential contribution to each residual is
that scalar times partial_theta F^+-, and has norm <=C delta^-10 e^2
on H-4delta, including its removable pole factors. The inner tangential
contribution vanishes because BOTH exact inner value traces are zero.

## 6. Paired bilinear flux and the actual complex quadratic step

Let the exact projected correction be applied along
Phi_eta=Phi+eta Xi, Q_eta=Q+eta dQ, q_eta^+-=q^+-+eta sum d_j Q_j^+-.
Set B*=||Xi||_(12,H-3delta)+|dQ|+|d|<=C delta^-15 e. The residual map
is bounded holomorphic into A_(H-4delta)^p when |eta|<c delta/B*.
This is the local complex-Q construction of section 5 centered at the
CURRENT complex state. The bound is uniform throughout the fixed small
state neighborhood. Require e<=c' delta^16 so that this disk has radius
at least two and the updated geometry remains in the neighborhood.
If B*=0 the step is immediate. Otherwise Cauchy's coefficient formula
gives the true second-and-higher remainder <=C delta^-32 e^2.
Adding the retained tangential term and enlarging to the original safe
power 40 yields the two complete updated residuals

    F_new^+=zeta^+ c_*+R^+,
    F_new^-=zeta^- c_*+R^-,
    ||R^+||_(H-4delta,p)+||R^-||_(H-4delta,p)<=C delta^-40 e^2. (U14)

The SAME complex scalar c_* occurs in both slots. Indeed the linear
equations give R V=0 and every nonconstant coefficient of S V=0, so
V^+-=zeta^+- c_* by the exact paired algebra. No realness assumption was
used to obtain this identity on complex states.

To eliminate c_* use Green's BILINEAR identity, not the real imaginary
part inequality. Both continued total fields solve the same pulled-back
Helmholtz equation on the same shell. The coefficient matrix of that
equation is symmetric under transpose, so integration by parts gives

    0=int_B (U^- partial_nu U^+ - U^+ partial_nu U^-) dS.

Both inner value traces vanish, eliminating its entire contribution.
All normal and surface factors are the analytic pullbacks of the same
complex geometry. Equivalently the identity is the holomorphic extension
of the real bilinear Green identity; its coefficients are the explicit
bilinear determinant/inverse factors, with no conjugated moving variable.
The phase factors cancel. Substituting (U14) gives

    c_* int_B(zeta^- b_new^+ -zeta^+ b_new^-)dS
         =-int_B(R^- b_new^+ -R^+ b_new^-)dS.                 (U15)

At the seed the coefficient on the left is

    (-2iv alpha)(4pi b^2)=-8pi i b^2 v alpha !=0.

The normal estimates (U4) and the exact area factor ensure its difference
from this number is O(eps0) in the fixed complex neighborhood. Reduce
eps0 so its modulus is bounded below by half the seed modulus. The right
side is bounded by C(||R^+||+||R^-||). Therefore c_* obeys the same
quadratic bound. On the smaller next width, the FULL paired residual
satisfies

    e_new<=C delta^-40 e^2.                                (U16)

This proves the complex quadratic constant-mode control, including the
weighted surface Jacobian. Real positivity is not used; the nonzero
complex scalar and a modulus estimate are sufficient. Both full traces
remain present, and the total field is not called outgoing.

## 7. One common external complex parameter domain

Fix the small complex-u neighborhood of [.08,.09] from (U11) and a small
complex phase strip. Take a FIXED disk |t|<tau. At round initial geometry
Q=qbar, c=0 the two seed q0^+- fields vanish on BOTH spheres for every
complex u,chi by their exact radial formulas. Consequently

    F_0^+=t exp(-i chi) f^+,
    F_0^-=t exp(+i chi) f^-,
    sup e0<=C tau.                                         (U17)

All initial source differences from their paired seeds are O(tau) in
X_L, uniformly on this common parameter domain. Choose tau so that
A e0<=eta<1/2 uniformly, with A=C delta0^-40 2^80 enlarged for all the
fixed constants. Equations (U13),(U16), applied at the current complex
Q_n and sigma_n=H_n-D(Q_n), give the SAME explicit bound

    e_n<=A^-1 2^-40n eta^(2^n),
    ||Delta Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
    |Delta Q_n|+|Delta c_n|<=C e_n.                         (U18)

The sums are <=C e0 uniformly on the fixed external domain. Reduce tau
once more so those sums and the initial source difference lie strictly
inside half the eps0 neighborhood. They keep Q_n inside the FIXED complex
Q disk, all source compacts intact, and H_n-D(Q_n)>=sigma_min. They also
ensure e_n<=c delta_n^16 for every n by the same explicit double-exponential
majorant as the original iteration. This closes the complex induction
for EVERY external parameter in this ONE domain. It does not successively
shrink the external t,u,chi disks.

At each finite step local holomorphy from section 5, together with
uniqueness on overlapping state neighborhoods, makes the selected finite
iterate holomorphic on the common external domain. Its local state
Cauchy neighborhoods may shrink like delta_n; this does not shrink the
external set on which the actual operator is defined and the induction
has just supplied uniform bounds. The uniformly summable (U18) gives
uniform convergence in E_Hinfty x C^3, hence also every fixed smaller
physical norm. Banach Cauchy integrals on compact polydisks in the common
external domain may be passed through the uniformly convergent series.
They prove that the limit is holomorphic and that all finite parameter
derivatives are its actual derivatives. This is the justified common-disk
argument that was unavailable from real continuity alone.

On the real slice every step agrees with the original selected section,
by the same complete inverse and Laurent gauge uniqueness. Therefore
the ORIGINAL c_sec and selected geometry are real analytic locally on
the stated real parameter cylinder. This is not a newly selected solution
with merely the same zero set. The actual outgoing-field, normal, area,
radial-chart and barycenter recovery from A's Lemma 5 is analytic into
fixed pulled-back Sobolev spaces and every fixed smaller permitted norm,
by the same holomorphic forward inverse. In particular the requested
C2 coefficient and C1 physical regularity hold with all real source and
center derivatives retained.

## Main author conclusion and its exact limit

Under the UNCHANGED complete C095 local-section premises, its SAME
selected affine-input section is real analytic in finite (t,u,chi) near
{0} x [.08,.09] x S1, with values in a fixed positive-width geometry
space, and with the full actual outgoing-field recovery. In particular
c_sec(0,u,chi)=0 identically. Division by the common t factor has a
holomorphic removable extension

    d(t,u,chi)=int_0^1 partial_t c_sec(s t,u,chi) ds,
    d(0,u,chi)=C_seed(u)(cos chi,sin chi)^T.

It is this ACTUAL normalized core, not the C104 response core. The complete
zero set at positive t is unchanged. No actual simple seed root is proved
here. A finite-dimensional analytic-arc argument now has a proved author
regularity premise, but its own source theorem, applicability, branch
selection and physical budget remain separate obligations. This author
does not assert G1/G2/CB/SC or a t=1 endpoint from regularity alone.

## Hostile checks and reproducibility

1. Using conjugate(Q) in the minus transfer would not be the holomorphic
   complexification. At equal moduli it produces degreewise phase factors
   whose norm difference need not tend to zero with arg Q; more general
   unmatched moduli introduce exponential mismatch. The proof uses the
   SAME complex Q and fixed coefficient reflection throughout.
2. Freezing D_n at qbar destroys the exact weight identification in (U9).
3. Treating the ENTIRE deformed multiplier as finite band is invalid.
   Only its seed polynomial is finite band; the full remainder uses (U9).
4. The finite12 estimates are used only at r=0,4 with higher input order.
   No false smoothing estimate or extra angular derivative is imported.
5. The real flux estimate alone says nothing about complex residuals.
   The two-slot bilinear identity (U15) is essential for the stronger route.
6. Merely entire finite iterates do not prove an analytic limit. The ONE
   common domain and uniform bounds were established by (U1)-(U18) first.

Reproduce by the displayed exact factorization and norm estimates using
the same hash-bound central, infinite_inverse, analytic_foundations,
certificate, corrected erratum and editorial_scope sources as the finite
C2 proof. No numerical computation, certificate replay, imported external
paper theorem or change of physical incident is used. All constants are
existential uniform constants on explicitly fixed old neighborhoods;
no numerical size for tau, a root, or a continuation endpoint is claimed.
