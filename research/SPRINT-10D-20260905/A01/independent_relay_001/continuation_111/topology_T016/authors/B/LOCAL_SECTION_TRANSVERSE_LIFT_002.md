# Actual section-generated residuals: conditional local transverse repair

AUTHOR_CANDIDATE / C111 author B / HISTORY_AWARE / RETHLAS_ONLY.
Requested gpt-6-astra/ultra; backend UNKNOWN. This is a derivation by an
author, not an independent review or acceptance. It is conditional on the
new exact full determinant-derivative certificate being correct. No new
solve, scan, cutoff, root approximation or verifier request was made here.

## 1. Statement and exact prerequisites

Retain the complete C105 analytic section, corrected physical recovery,
fixed v=1/10 and the original source family

    g(t,lambda)=(1-t)q_z(lambda)+t p, p=exp(i x3), lambda=(u,chi).

At every section parameter the same real geometry G(t,lambda), with its
actual source center z(t,lambda), solves the full augmented problem with
incident g+sum_j c_j(t,lambda) Q_j,z(lambda). Write c=c_sec=t d. No factor
1-t multiplies c in this convention. All complete angular degrees, inner
and outer material boundaries, actual areas, normals and outgoing fields
are those of this section. Both materials are strictly nested ball-like
domains in the old small neighborhood; both full exteriors are connected.

The NEW conditional premise is

    F'(u)<=-m_F<0 on I, F(u)=det C_seed(u),                    (H)

with a proved positive m_F for the same complete T,L,V,R and source. The
lead's current author-only candidate reports an upper endpoint less than
-4,876,522.396. Its exact proof/arithmetic has NOT been independently
accepted here; a program output is not substituted for (H). The old exact
endpoint determinant signs then give one interior seed root u*. A's new
N>108 certificate can supply an explicit phase bound, but (H) itself
already rules out C(u*)=0: every derivative of a 2x2 determinant at the
zero matrix is zero.

Conditional conclusion: each of the two compatible seed phases has a
fixed old-local parameter neighborhood and a positive t neighborhood in
which every section-generated original-family residual can be repaired
by a REAL change of (u,chi) at that SAME t. The corrected geometry is the
same section at the corrected parameters, and c=0 exactly. In fixed paid
analytic norms,

    |delta lambda| <= K_lambda ||R_phys||/t,
    ||delta G|| <= K_G ||R_phys||,
    ||delta g||_input+||delta w||_physical <= K_source ||R_phys||/t.

All constants are actual finite suprema or positive margins on explicitly
chosen compact subsets of the old analytic domain. They are not numerical
t radii. The class is precisely the section-generated residual class
defined below, not arbitrary PDE or wall residuals. This is a candidate
local M2 statement in that declared class, conditional on (H); it creates
no M3 range and no original-p endpoint.

## 2. Fixed spaces and actual physical residual class

Choose once a closed strong meridian width strictly below C105's retained
width, with a further positive margin for composition, radial chart
conversion, normals and exterior traces. Let X_G be a fixed Banach norm
controlling both complete wall embeddings, their required derivatives,
the modulus and true source center. C105's common-parameter-domain proof
and its physical recovery give the ACTUAL analytic factorization

    G(t,lambda)=G_seed+t W_G(t,lambda)                       (2.1)

in X_G, uniformly on a smaller compact parameter box. The centered seed
geometry is independent of lambda. This statement includes z=t W_z.

Use one fixed outer trace space Y, with positive analytic angular width
rho, in the original P_l convention; for definiteness

    ||f||_Y²=sum_l exp(2rho l)(l+1)^(-1/2)|f_l|².

Pull traces back by the actual outer section embedding to the fixed
sphere. Shrink rho within the previous spare width so C105's complete
forward construction and source compositions land analytically in Y.
Physical surface norms are uniformly equivalent at the real slice by
the positive actual area density. No density is replaced by its seed
value in a physical identity.

For the actual inner material A of the section define, for an entire
incident J,

    U_A[J]=J+P_A[-J|partial A],
    Gamma_j(t,lambda)=Tr_(partial B) U_A[Q_j,z(lambda)],
    Gamma(t,lambda)c=sum_j c_j Gamma_j(t,lambda).

All traces are in A's TRUE exterior, and each Gamma_j is a whole field
response with all angular modes. P_A is the actual outgoing Dirichlet
solver; only its scattered part is outgoing. The fixed-state dependence
on J is complex-linear. This does not introduce two freely chosen physical
incidences: Q_j are the already defined diagnostic profiles of the section.

The original-family field at this same geometry is U_A[g]. Its complete
outer trace is

    R_phys(t,lambda)=Tr_(partial B) U_A[g]
                   =-Gamma(t,lambda)c(t,lambda).            (2.2)

Proof: the section solves U_A[g+sum c_jQ_j,z]=0 on BOTH complete walls;
linearity gives (2.2) pointwise and in Y. The inner trace of U_A[g] is
zero by its definition. This identity retains every high mode of the
response columns, including those created by the actual deformed geometry.

The admissible residual class is EXACTLY (2.2), for nearby section
parameters and their own section geometries. The augmented high equations
have already been solved by the old section. This does not say that the
raw physical residual has vanishing spherical high coefficients, or that
its columns are fixed P1,P2 away from the seed. It is not a theorem about
an arbitrary perturbation of the geometry or an arbitrary Y-valued trace.

The synchronized translation acts on this identity as a whole: Q_j,z,
g, both walls and all their fields are translated with the same exp(-iz)
factor. The coefficients c are unchanged. Thus (2.2) is equally exact
in the current centered frame.

## 3. Full-trace norm equivalence, including all tails

At t=0, for each lambda in the compact source cylinder, the exact seed
calculation gives

    Gamma_j(0,lambda)=exp(i chi) gamma zeta/(alpha v) P_j,
    zeta=u+iv, j=1,2.                                      (3.1)

Let w_j=exp(rho j)(j+1)^(-1/4), and define

    a0=min_lambda |gamma zeta/(alpha v)| min(w1,w2)>0,
    b0=max_lambda |gamma zeta/(alpha v)| max(w1,w2)<infinity.

The finite minimum is positive since v>0 and gamma,alpha are nonzero.
For real c the orthogonality of P1,P2 in the defined coefficient norm
therefore gives a0|c|<=||Gamma(0,lambda)c||_Y<=b0|c|.

This seed identity is transported by the ACTUAL forward continuity, not
by freezing the columns. C105's holomorphic exterior inverse, complete
normalized propagation and analytic embeddings imply that Gamma is
analytic into L(R²,Y) on the smaller common parameter box. Let

    M_Gamma=max ||partial_t Gamma(t,lambda)||_(R²->Y)

on a slightly larger compact box. Then
||Gamma(t,lambda)-Gamma(0,lambda)||<=M_Gamma |t|. Choose tau small
enough that tau M_Gamma<=a0/2, with no restriction if M_Gamma=0. For
0<=t<=tau,

    a_Gamma |c| <= ||R_phys||_Y <= b_Gamma |c|,
    a_Gamma=a0/2, b_Gamma=b0+a0/2.                          (3.2)

This is a full Banach-norm estimate with every response tail present.
It proves R_phys=0 iff c=0 within this class. It does NOT say an arbitrary
small physical residual controls an arbitrary off-section state.

Analytic dependence of Gamma follows also directly by applying the actual
pulled-back forward inverse to each explicit Q_j,z, then taking its trace
in the uniformly separated outer fluid collar. The source coefficients,
including their u,chi,z derivatives, are bounded on the fixed larger
entire-input compact. The complete radial/propagation proof is what
permits the positive analytic trace width; ordinary real L2 continuity
alone is not being upgraded to that norm.

## 4. The actual simple-root parameter inverse and its neighborhood

At u* let e=(cos chi*,sin chi*) be either unit kernel vector of C(u*).
The two choices define the two real phase charts. The actual derivative
of d(0,u,chi)=C(u)e(chi) in lambda is

    B_*=[C'(u*)e, C(u*)J e],
    det B_*=F'(u*) !=0.                                    (4.1)

Indeed det(Ce,CJe)=det C; differentiate in u at Ce=0. No root simplicity
or invertibility is inferred from the raw source matrix R. Set
M=max_over_two_charts ||B_*^-1||. It is finite under (H); a certified
upper bound for ||B_*|| and m_F would also give an explicit bound for M.

Select a radius r>0 for each local real phase chart and a preliminary tau
whose closed boxes lie strictly inside the ACTUAL C105 analytic domain
and inside u in (2/25,9/100). All line segments below lie in these boxes.
Shrink them using the actual finite derivative suprema until

    ||D_lambda d(t,lambda)-B_*||<=1/(2M)                   (4.2)

on |lambda-lambda*|<=2r, 0<=t<=tau. For example if L_d bounds the
sum of the t derivative and lambda derivative of D_lambda d on the larger
box, L_d(tau+2r)<=1/(2M) suffices. Let B_t bound |partial_t d| there,
and also require M B_t tau<=r/2.

For fixed t the map lambda -> lambda-B_*^-1 d(t,lambda) has derivative
norm at most1/2 by (4.2), and moves the center by at most M B_t t.
It is a contraction of the closed radius-r ball. It has a UNIQUE fixed
point lambda_*(t), with

    d(t,lambda_*(t))=0, |lambda_*(t)-lambda*|<=2M B_t t.     (4.3)

Reduce tau once so this last quantity is <=r/2. The analytic derivative
inverse, or differentiating this uniform contraction on a smaller complex
box, gives the actual analytic branch. This is an existence proof on the
actual d, not a Newton iteration on a fabricated matrix.

For ANY other lambda in the radius-r ball, integrate D_lambda d along
the segment from lambda_*(t) to lambda. By (4.2),

    |d(t,lambda)| >= |lambda-lambda_*(t)|/(2M).

Consequently the exact correction Delta=lambda_*(t)-lambda satisfies

    |Delta|<=2M |d(t,lambda)|=2M |c(t,lambda)|/t
            <=(2M/a_Gamma)||R_phys(t,lambda)||_Y/t.         (4.4)

This is valid only for t>0. No inversion of the raw c map at t=0 is
asserted. The estimate applies throughout this declared fixed local
parameter class; if one additionally imposes |c|<=epsilon t² then it
gives |Delta|<=2M epsilon t, as in the conservative small-residual regime
specified by the task.

## 5. Actual nonlinear remainders, not just a linear tangent

On the same convex compact boxes let H_d bound ||D_lambda² d||. For every
allowed Delta,

    |c(t,lambda+Delta)-c(t,lambda)
                       -t D_lambda d(t,lambda)Delta|
                       <=(t H_d/2)|Delta|².               (5.1)

All derivatives here exist in the old common parameter domain and are
actual derivatives of its limit, as proved by C105; this does not infer
them from separate analytic iterates.

The corresponding WHOLE physical trace is -t Gamma d. Write G0,G1,G2
for suprema of ||Gamma||, ||D_lambda Gamma||, ||D_lambda² Gamma||;
write D0,D1 for suprema of |d|, ||D_lambda d||. Define

    H_R=G0 H_d+2G1 D1+G2 D0.

The product rule and Taylor's integral remainder give

    ||R_phys(t,lambda+Delta)-R_phys(t,lambda)
                        -D_lambda R_phys(t,lambda)Delta||_Y
                             <=(t H_R/2)|Delta|².          (5.2)

In particular D_lambda R_phys=-t[Gamma D_lambda d+(D_lambda Gamma)d].
The second term cannot be omitted off the zero set. On the zero branch
it vanishes, but the changed columns remain in the nonlinear remainder.
Equations (5.1)–(5.2) are explicit uniform remainder bounds by actual
finite suprema, with a positive common domain. No beta_* estimate is
needed once (H) is established.

## 6. Complete geometry, source and outgoing-field costs

Let B_G=max ||D_lambda W_G|| in the strong fixed X_G norm on these boxes.
By (2.1) and (4.4),

    ||G(t,lambda+Delta)-G(t,lambda)||_XG
                      <=t B_G |Delta|
                      <=2M B_G |c|
                      <=(2M B_G/a_Gamma)||R_phys||_Y.       (6.1)

This includes the modulus and both entire wall embeddings. Analytic
composition on the fixed spare width gives the same form of bound for
their normals, actual area densities, radial charts and fixed finite
spatial derivatives. It controls the full wall functions, not finitely
many harmonics. The center obeys |delta z|<=t B_z|Delta| with B_z the
corresponding derivative bound for W_z.

The source cost is separate. In the current centered frame

    I(t,lambda;x)=(1-t)exp(-iz)q0(u,chi;x+z e3)+t p(x).

For a lambda increment at fixed t,

    D_lambda I[Delta]=(1-t)[q_z,u Delta_u+i q_z Delta_chi
                              +(D_lambda z[Delta])Dq_z],
    D=partial3-i.                                        (6.2)

The first two terms have NO t factor. Bounds of these explicit entire
sources on the fixed larger input compact give a finite B_I such that

    ||delta I||_input<=B_I |Delta|
                  <=(2M B_I/a_Gamma)||R_phys||_Y/t.        (6.3)

The full original-family scattered field is w=P_A[-I|A]. Its actual
forward inverse and pullbacks are analytic on this same compact parameter
box, even where the outer trace is not zero. Let B_w bound its parameter
derivative into a fixed pulled-back truncated-exterior H1 space, together
with the complete Cauchy/far-field data on a fixed enclosing sphere.
Then

    ||delta w||_physical<=B_w |Delta|
                  <=(2M B_w/a_Gamma)||R_phys||_Y/t.        (6.4)

For common separated fluid compacts the corresponding fixed C^m costs
follow from the same nested interior estimates. This comparison never
evaluates a field in a moving solid. The fixed enclosing-sphere solver
retains the whole outgoing DtN and all radiation modes. As in C105,
w has a lambda-dependent seed term, so the geometry's t factor cannot
be transferred to (6.3) or (6.4).

At the corrected parameter c=0, the augmented and original-family fields
are the SAME field; (2.2) sets the entire outer trace to zero. The complete
inner trace was already zero. Both walls, not just two low coefficients,
are therefore exactly repaired. Exterior uniqueness identifies the same
outgoing scattered field in the complete exterior of B for the two
auxiliary-incident materials.

## 7. Weighted constant, center, poles and topology

There is no missing constant equation: (2.2) is an equality of complete
physical traces, and its corrected value is the zero FUNCTION. Actual
shell Green identities, normal factors and surface measure hold for
these actual fields. No spherical row-zero identity is transplanted to
a deformed physical state. Similarly the complete outgoing PDE solution,
not an assigned normal derivative, supplies both Cauchy datasets.

The true center at every parameter is recovered from the actual material
volume. In current centered coordinates repair007 gives

    ell_c(h)=Vol(A)^-1 integral_(partial A) x3 h dS,
    s=ell_c(h), X_A=h-s tau_A, X_B=k-s tau_B,
    z_dot=s, f_true=f0+s D I.

On uncentered Ahat the distinct formula uses y3-z. Integrating the actual
parameter path in the section automatically retains the full second
moment, graph acceleration, both Laurent means, Qdot and all mixed source
terms of repair007 C4–C8. Centering is not a third source control. The
entire finite correction is constructed by evaluating the SAME analytic
section, not by integrating an unproved formal wall acceleration.

Choose the above compact parameter boxes so their whole section images
lie in the old positive-margin geometry neighborhood. Both pole divided
differences remain regular, meridian embeddings remain injective, material
volumes remain positive, the two whole walls stay positively separated,
and the actual source compact/expansion center stays in the admitted
domain. The old ambient radial diffeomorphisms make both materials
ball-like, with connected boundaries and connected complete exteriors.
These conclusions hold all along the straight parameter segment used in
the estimates; this segment is not claimed to have zero outer residual
until its corrected endpoint.

If explicit state-relative protection is desired, let m_geom be the
minimum of its positive radius, gap, chart, source-domain and forward
operator margins, each measured in its relevant controlled norm. Bound
their changes by K_m||R_phys|| using (6.1), and by the separately paid
source/parameter bounds when a margin involves those quantities. Requiring
each corresponding bound to be below half its starting margin is a
concrete sufficient protection condition. Smallness of a trace alone is
not declared to provide protection outside the stated section class and
parameter boxes.

## 8. Branch binding and exact scope

The construction gives one unique local graph lambda_+(t) near one seed
phase and one lambda_-(t) near the opposite phase. An existing C105 zero
arc that tends to one of these seed points coincides with that graph for
sufficiently small positive t by the uniqueness just proved. Nothing here
establishes that the previously fixed S_base lies within the new quantitative
boxes; that requires an actual comparison of their domains.

Only section-generated nonlinear residuals are repaired. Arbitrary physical
wall/PDE residuals would require a separate solution theorem beyond this
two-parameter section and are NOT covered. No old protected t interval is
enlarged, no auxiliary source is removed at t<1, and no original fixed-plane
CB/SC pair or full-class exclusion is obtained. Full mathematical novelty
is not claimed for the standard finite-dimensional inverse argument; its
project-specific use depends on the new actual signed F' evidence and the
exact physical residual identity (2.2).

## 9. First unsupported arrow and reproducibility

For this conditional local lift the first unsupported arrow is currently
(H): an independently checked, byte-bound proof that the actual complete
seed determinant has the reported strictly negative derivative. The lead's
candidate computation is a specific possible input, not assumed accepted.
Once (H) is established, no additional nonzero quadratic coefficient is
needed in this proof. All other statements use the old complete C105
analytic/forward section at its original local scope and repair007.

Reproduce the derivation by (i) exact linearity of the true exterior
Dirichlet solver at the SAME geometry, (ii) the exact seed responses (3.1),
(iii) the actual common-domain Banach derivative bounds, (iv) (4.1) and
the explicit contraction (4.2)–(4.4), and (v) product/Taylor estimates in
the specified fixed spaces. No model consensus, floating residual or
verdict label enters the proof.

Proof service: NOT_SUBMITTED. Independent verification: not performed by
this AUTHOR. Formalization: NOT_FORMALIZED. Terminal verdict: CHECKPOINT.
