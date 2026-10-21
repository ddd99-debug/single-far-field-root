Run_id: 20261021T103704Z_99a561aecdbb. Statement: # Theorem A158: six-axis far-field separation for the original quartic body

Let
\[
K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\qquad D_\rho=\rho K.
\]
For a bounded obstacle B equal to K or D_rho, let U_B be the unique
exterior sound-soft total field satisfying
\[
(\Delta+k^2)U_B=0\quad\hbox{in }\mathbb R^3\setminus\overline B,
\qquad U_B|_{\partial B}=0,
\qquad U_B(x)=e^{ikd\cdot x}+u_B^s(x),
\]
where u_B^s satisfies the Sommerfeld outgoing radiation condition. Define
the complete complex far field by the normalization
\[
u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta;k,d)+O(r^{-2}),
\qquad\theta\in\mathbb S^2.
\]
Under the explicit arithmetic premises below, the supplied certificates
and analytic proof establish
\[
\boxed{\forall d\in\{\pm e_1,\pm e_2,\pm e_3\},\quad
\forall\,0<\rho<1,\quad\forall\,0<k\le20:\qquad
F_{D_\rho}(\cdot;k,d)\ne F_K(\cdot;k,d).}
\]
The inequality compares the complete complex functions on the entire
observation sphere, for coefficient-one incident plane waves. The endpoint
k=20 is included. No shell resonance, eigenvalue multiplicity or direction
among these six signed axes is removed.

There is also the following pointwise physical consequence. Put
Sigma=boundary K, Omega=K\closure(D_rho), f=U_(D_rho)|Sigma,
g=partial_nu U_K|Sigma, where nu points from K into its exterior, and
DeltaF=F_(D_rho)-F_K. If E is the complete Dirichlet eigenspace
ker(-Delta_Omega^D-k^2) and N(E)={partial_nu e|Sigma:e in E}, then
\[
\operatorname{Im}\int_\Sigma\overline f\,g
=-k\|\Delta F\|_{L^2(\mathbb S^2)}^2<0,
\qquad
\operatorname{dist}_{L^2(\Sigma)}(g,N(E))
\ge\frac{k\|\Delta F\|_{L^2(\mathbb S^2)}^2}{\|f\|_{L^2(\Sigma)}}>0.
\]
These inequalities are asserted for each original parameter and each of
the six experiments; they do not assert a common positive lower bound over
the whole open all-scale domain.

## Arithmetic premises and evidence boundary

The numerical part assumes binary64 round-to-nearest basic arithmetic,
correctly rounded square root, gradual underflow, no overflow, and classical
real dot products permitting arbitrary association or FMA. Integer and
Fraction computations are exact. The explicit polynomial trigonometry,
constant conversion, every changed operation, continuous tails and physical
error are bounded in the supplied proof and certificate objects. No library
sin/cos accuracy premise is used. The carried C157 box retains its stated
arithmetic premises.

The theorem is the mathematical implication from those premises and the
frozen exact certificate data. Sampled least-squares fitting is only how
candidate dyadic coefficients were found; no fitted inverse, condition
number or sampled residual is an additional proof premise. The packet
does not prove conformance of the installed compiler, numerical library or
hardware to the arithmetic premises, and contains no Lean proof. It is a
complete author candidate awaiting root-managed independent review.
. Proof:
# Independent verification scope and exact local material

Verify the complete A158 statement and the complete proof below. No C158 acceptance is inherited from an author or coordinator audit. The C155 and C157 source bodies are supplied to check their actual statements, proofs, assumptions and applied scope; their old verdicts do not establish the new estimates or parameter coverage.

The exact frozen generation tree is `data/c158_submission_001/generation/` relative to the native verification working directory. Every relative `results/c158/...` or `data/c158.refs/...` in the proof resolves inside that tree. The outside-Generation packet manifest fixes each file's original bytes. The original requested task and every revision remain available as source records. Do not confuse old pending paragraphs with the new final completion proof or discard a genuine missing hypothesis.

Read the complete supplied carrying proofs, including the continuous analytic and arithmetic appendices, all six exact physical certificates, the complete final closed coverage ledger and proof, and the C155/C157 dependency bodies actually used. Inspect the actual operation graph and exact coefficient/source input, not only certificate summary fields or hashes. The primary Spence paper is supplied locally with its actual definitions and proof. No new A158 nonzero physical margin, coverage, source inclusion or tail bound is an assumption.

Explicitly distinguish:
- exact exterior PDE/source identity and original unit incident field;
- whole-surface continuous H1 residual, spatial/frequency tails and actual rounding graph;
- observation-rectangle enclosure, full two-term Green transfer, and strictly positive actual margin;
- all original rho/k endpoints, band seams, k=20 and six signed-axis covariance;
- all shell resonances and multiplicities, pairing and trace-image distance;
- explicit IEEE/basic-sqrt/classical-dot premises versus unproved compiler/hardware or Lean attestation.

If computation is reproduced, use a new verifier-owned scratch copy preserving the generation layout. Do not overwrite frozen inputs or earlier outputs. Read-only reconstruction scripts can be inspected first; numerical producer scripts may otherwise write next to themselves. Windows extended-length paths may be required. Report exactly what is replayed; a sampled replay is not an all-node replay. No parallel or recursive model helper is authorized; this is the sole native verifier request. Any mathematical gap is a gap, even if it is costly to repair; tool failure is not evidence of a false theorem.

Below is the author's full frozen proof, unchanged after LF decoding. Additional files above are part of the submitted carrying evidence and must be read where used.

---

# C158 complete author proof candidate

CHECKPOINT: author mathematical/numerical package complete; independent native review pending. The original K, unit waves, all0<rho<1, all0<k<=20 and exactly six signed axes are retained. Numerical implementation premises are explicit; no Goal/publication or independent-acceptance action is taken. The proof first fixes the carried dependency boundary, then proves quartic geometry, exact fields and tails, actual node/operation errors, continuous observation and surface norms, the full-Green transfer, executed margins, physical closure and exact coverage. The mathematical main theorem and its proof are last. The verbatim operational task is supplied separately.


# C158 dependency boundary and exact scope

This is an author-side dependency record. It does not promote any C158
statement to independent acceptance. Exact source identities are recorded
in INPUT_BINDINGS_001.json, the immutable task/SOURCE_BINDINGS.json and
ADDITIONAL_DEPENDENCIES_003.json, and the new certificate bindings. Hashes
identify the bodies; the mathematical implications below depend on the
actual carrying proofs, which were read, not on their labels or hashes.

## Carried C155 theorem and proof

Files: data/c158.refs/dependencies/C155/{statement.md,proof.md,
acceptance.json,native.json}. The complete103081-byte proof, including its
C154/C152 foundations, was read. The actual native run
20261020T210505Z_7bec539f6614 returned correct within its four declared
claims. Its complete proof SHA256 is
7f930ebacd8ae1555d2e0fe6fce2313c08c7a8d25cdd73d22c38e1ae2ca409e8.

The exact applied physical theorem fixes the SAME smooth quartic K, its
homothetic D_rho, coefficient-one incident exp(ik d.x), all observation
directions, k>0 and d in S2. Let s_* be the unique root greater than3 of
2s^3-15s^2+24s+1=0, so5<s_*<129/25. Set

    r_c^2=2/[sqrt(s_*)(s_*-3)],
    rho_new=(147/125)r_c,
    R^2=(sqrt(21)-3)/2,
    k_new^2=[pi^2/(1-rho_new)^2+6]/R^2.

Then F_(rho K)!=F_K for every k,d if0<rho<=rho_new, and for every
0<rho<1,d if0<k<=k_new. Both endpoints are included. Under a collision,
the unchanged carried angular/radial argument forces the STRICT necessary
inequality k^2 R^2>pi^2/(1-rho)^2+6. It concerns the nonzero symmetry
component obtained under collision, not all arbitrary shell functions.

The proof's all-order actual-density estimate, full outgoing tail, both
Green terms and same-branch quartic escape establish its ratio claim. Its
angular projection excludes harmonic degrees0 and1 from the relevant
nonzero component, giving angular energy at least6; the radial Dirichlet
inequality gives the displayed shell condition. No C153 high-frequency
threshold, missing mode, simple eigenvalue or broader unaccepted statement
is imported. The exact new rational comparisons are in
REDUCTION_AND_TRANSFER_001.md and the executed reduction checks.

## Carried C157 certificate, original box only

Files: data/c158.refs/dependencies/C157/fetched/math/PROOF.md and its
SURFACE_CERTIFICATE_PROOF.md, FREQUENCY_CERTIFICATE_PROOF_001.md,
WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md; the complete submitted proof in
fetched/coordinator/review_packet_001/SUBMITTED_PROOF.md; actual native.json
and fetched/coordinator/accepted_math_001/ACCEPTANCE.json. The full author
and submitted bodies, continuous/rounding appendices, sequential review,
actual certificate and relevant executable source were read.

Its applied statement is precisely

    Re U_(rho K)(r_*e2;k,e1)>701/1000,
    rho in[19/25,77/100], k in[16,65/4],
    r_*^2=(sqrt5-1)/2.

Its native run20261021T061334Z_982b7f567516 returned correct with the explicit
numerical arithmetic premises. Only the six ledger leaves wholly inside
this ORIGINAL CLOSED box inherit that physical theorem. No changed source,
frequency, coefficient, arithmetic operation or larger parameter set inherits
that acceptance.

The old code is source material for new C158-local copies only. All actual
C158 entry points write new C158 paths. The unchanged chart, sincos and
rational Ball methods are justified by their inspected proofs and identity
checks. Every new coefficient budget, source inclusion, frequency tail,
spatial remainder, arithmetic graph, point rectangle and physical margin is
separately paid. The10 restored additional files, including the two missing
imports, were read as needed and checked against their exact manifest bytes;
their original outputs are not rerun or overwritten.

## Applied primary-paper identity

Spence, Chandler-Wilde, Graham and Smyshlyaev, A New Frequency-uniform
Coercive Boundary Integral Equation for Acoustic Scattering, CPAM64(2011),
1384--1415. paper_id=DOI:10.1002/cpa.20378; theorem_id=Lemma2.5 with
Lemmas2.2/2.4 and the outgoing calculation in2.1; arXiv_id=none identified.
The supplied external/scom.pdf and its extracted scom.txt are the primary
source. Its definitions, full local proof and boundary-normal conventions
were read. The exact applied identity is stated in
REDUCTION_AND_TRANSFER_001.md and expanded in the full proof package.

It applies to a C2 Helmholtz solution on a smooth bounded truncation in
dimension3, with Mv=v_r-i*kappa*v+v/r. The nonnegative integral
|v_r-i*kappa*v|^2+|grad v|^2-|v_r|^2 equals the boundary integral
2Re(conjugate(rMv)*partial_n v)+(kappa^2|v|^2-|grad v|^2)y.n.
For an outgoing exterior solution the outer sphere term tends to zero.
Our truncations avoid the origin, the exact quartic is smooth and strictly
star-shaped, and the exterior inner normal is minus the obstacle normal.
The full Green representation uses BOTH Dg and Sq. No coercive inverse
norm from a fitted matrix is substituted for this PDE identity.

## New C158 analytic and numerical bodies

- REDUCTION_AND_TRANSFER_001.md: all-scale reduction and the new uniform
  transfer29G+8T/5 for rho[3/4,5/6], kappa<=50/3.
- CONTINUOUS_CERTIFICATE_PROOF_006.md: full geometric, frequency-tail,
  weighted surface, interpolation and arithmetic derivations; its separately
  completed physical certificate008 applies only to[65/4,50/3].
- CONTINUOUS_CERTIFICATE_PROOF_017.md: six new J9/Q14 source families,
  two source geometries, newly paid orbit-summed graph and full-rho point
  rectangles. NODE_INPUT_PROOF_021.md explicitly pays the unchanged input
  nodes and DCT entries for their actual graph.
- certificate_013: exact dyadic INPUT_c.json, ANALYTIC_c.json, IEEE_c.json,
  POINT_IEEE_c.json, POINT_RUN_c.jsonl, POINT_CERTIFICATE_c.json,
  SURFACE_RUN_c.jsonl, SURFACE_NODES_c.json and completed
  PHYSICAL_CERTIFICATE_018_c.json for c=11,...,16.
- PHYSICAL_CLOSURE_019.md: true trace/full far-field equivalence, exact
  negative correlated pairing, complete shell trace-image distance and
  signed-axis covariance.
- COVERAGE_LEDGER revisions and coverage_union_029.py: exact Cartesian
  coverage, old theorem scopes, complete rational product intervals and
  closed certified-band intersections. Partial coverage stays unpaid.

Coordinator files PHYSICAL_CLOSURE_006.md, COVERAGE_LOGIC_AUDIT_005.json,
SPATIAL_INTERPOLATION_007.md, NODE_ERROR_SHARPENING_008.md and
FREQUENCY_UNION_012.md were read and checked as author research. They
supply neither independent acceptance nor new physical cells by themselves.

The elementary analytic tools are Green/divergence identities, smooth
exterior uniqueness and Rellich, unique continuation, Cauchy--Schwarz,
Rouche and the holomorphic implicit-function theorem, Cauchy/Laurent
coefficient estimates, finite cosine orthogonality, Minkowski and exact
positive/alternating series bounds. Their applications and domains are
expanded in the proof bodies. No uninspected external result is used as
an inverse/conditioning theorem for the source fits.

## Arithmetic and execution premises

The numerical certificates assume IEEE binary64 nearest basic arithmetic
and correctly rounded sqrt, gradual underflow, no overflow, and classical
real dot products permitting arbitrary association/FMA. Every operation is
paid with relative u=2^-53 and absolute eta=2^-1074, with exact Fraction
error radii rounded upward to100 bits. Trigonometry is the inspected
explicit polynomial graph; no library sin/cos accuracy promise is needed.
Integer and Fraction operations are exact. The numerical implication is
conditional on these explicit implementation premises; there is no claimed
formal compiler, installed-binary or hardware proof and no Lean artifact.

The runtime, actual commands, parent/PID creation-time identities, outputs
and exit status are in OWNED_COMPUTATIONS.json and raw logs. At most two
long numerical processes run, each with2 BLAS threads. Short exact assembly
and bookkeeping commands are separately registered. Candidate finding may
use floating least squares; only the frozen dyadic function and paid
continuous/rounding certificate carry the physical result.


All six current physical certificates and the full ledger are complete as recorded in COMPLETION_070.md. The exact source identities are in SOURCE_HASHES_070.json. Current additional carrying bodies are GEOMETRY_026.md, OBSERVATION_GEOMETRY_031.md, FREQUENCY_POLYNOMIAL_034.md, ROUNDING_INVARIANTS_035.md and PRIMITIVE_CHECKS_036.json. The first remaining arrow is the root-managed independent native review.

The actual per-family budget table is supplied in BUDGETS_052.md; all displayed bounds round outward from exact rationals. GRAPH_CONSISTENCY_048.json records the42 current graph identities with their declared parameter substitutions. RUNTIME_OBSERVATION_051.json records runtime metadata only, not arithmetic conformance.

DIRECT_RECTANGLE_COVER_059.md supplies a second whole-target coverage proof using C155 and the six new positive bands. The original1122-leaf provenance proof and all six original C157 responsibilities remain unchanged. The alternative implication does not require the C157 physical-box theorem; the supplied C157 methods/proof bodies and their exact scopes are still documented. The coordinator RECTANGLE_COVER_SIMPLIFICATION_030.md was read and checked as author research.


# Complete shared quartic geometry used by the new certificates

These are analytic statements about the original K, not a surrogate body.
All source-specific inclusions and coefficient budgets are still checked on
the actual frozen inputs. This expands the unchanged geometric arguments
read in C157 and used in C158 revisions006/017.

## Real geometry and physical norms

Put r_*^2=(sqrt5-1)/2 and R^2=(sqrt21-3)/2. The inequalities
sum x_j^4<=|x|^4 and sum x_j^4>=|x|^4/3 prove B_(r_*) contained in K
contained in B_R. The defining Hessian is diagonal with entries12x_j^2+2,
so K is strictly convex. Its gradient is nonzero on level1; Sigma is smooth.
Every supporting tangent plane therefore has y.nu>=r_*.
By the divergence theorem,

    area(Sigma)<=3 volume(K)/r_*<=4pi R^3/r_*<(17/5)^2.

Direct squared comparisons give .785<r_*<.787, .786<r_*, R<.89 and R^2>.79.
Convexity implies alpha K+(1-alpha)B_(r_*) contained in K. Thus a source
strictly in alpha K is separated from Sigma by more than(1-alpha)r_*,
and its distance to any real surface point is less than(1+alpha)R.
The two source classes in017 satisfy the stated D,L bounds by exact tests.

The six charts are coordinate permutations of y=s(epsilon,u,v),
epsilon=+/-1, -1<=u,v<=1, where

    a=1+u^4+v^4, b=1+u^2+v^2,
    a s^4+b s^2=1, s^2=2/(b+sqrt(b^2+4a)).

Choose a coordinate of maximal modulus at each surface point to obtain
such a chart. Chart overlaps occur only on face seams, which have area
zero for integration and are covered by continuity for pointwise claims.
Since1<=a,b<=3, monotonicity of the positive root gives
R/sqrt3<=s<=r_*. For a tangent parameter vector q=(q1,q2), orthogonal
projection perpendicular to(epsilon,u,v) eliminates the s-derivative term
and yields

    |Jq|>=s |q|/sqrt(b)>=R|q|/3.

Hence |grad_Sigma f|< (17/5)sqrt(|f_u|^2+|f_v|^2), since3/R<17/5.

Write c=(2u^2s^2+1)/(2as^2+b)>0. Implicit differentiation gives
s_u=-suc and

    |y_u|^2=s^2[1+u^2 c(bc-2)]<=s^2<(.787)^2.

Indeed bu^2<=2a for |u|,|v|<=1, which implies bc<=2. The same holds for
v. Thus the physical Jacobian |y_u cross y_v|<j0=(787/1000)^2. This is
an estimate for the actual quartic surface measure, not spherical area.

## One-coordinate complex continuation, uniformly at edges

At each real base point keep one chart parameter real and move the other
by a complex delta with |delta|<tau=1/20. Let s0 be the positive real root,
A0=a0 s0^4, B0=b0 s0^2=1-A0. Since1/3<=a0/b0^2<=1,

    (5-sqrt21)/2 <= A0 <= (3-sqrt5)/2,
    1/5<A0<191/500=:Amax.

The scaled coefficient perturbations satisfy

    |(a-a0)s0^4|<=da=tau+(3/2)tau^2+(4/3)tau^3+tau^4,
    |(b-b0)s0^2|<=db=tau+tau^2.

For example s0^2<=1/(1+u0^2), so
4|u0|^3s0^4<=1, 6u0^2s0^4<=3/2,
4|u0|s0^4<=4/3 and s0^4<=1; these bound the four binomial terms.
The corresponding quadratic terms follow from2|u0|/(1+u0^2)<=1.

On s=s0(1+w), |w|=t=7/100, the unperturbed polynomial is

    (2+2A0)w+(1+5A0)w^2+4A0 w^3+A0 w^4.

Its modulus is at least12t/5-(1+5Amax)t^2-4Amax t^3-Amax t^4,
which strictly exceeds da(1+t)^4+db(1+t)^2. The exact positive gap is
saved by every ANALYTIC_c checker. The other three unperturbed roots are
outside this circle; they are the negative real root and the imaginary
pair. Rouche therefore gives exactly one root counted with multiplicity.
It is simple and holomorphic. Neighbouring discs give the same branch on
their overlap because their real-positive branches agree on a real interval;
the identity theorem then patches them. This covers panels touching the
real chart endpoints as well.

Consequently |s/s0-1|<.07 and

    |y-y0|<.07*.89+1.07*.787*.05<.105=:eps,
    |s|<.843.

The perturbation of as^4 from A0 is bounded by
Amax[(1+t)^4-1]+da(1+t)^4. Its subtraction from1+1/5 leaves more than1.
At a root, F_s=(2/s)(1+as^4); hence |F_s|>2/.843. The explicit numerator
F_u=4u^3s^4+2us^2 gives |s_u|,|s_v|<1.63, since a complex parameter has
modulus<=1.05 and the other remains real. Also
|(epsilon,u,v)|<1.77, so |y_u|,|y_v|<1.63*1.77+.843<4.

## Complex source distances

For a real source z and real base displacement d=y0-z, let r0=|d|>=D,
e=y-y0 with |e|<eps, and write e=a+ib. Then

    Re[(d+e).(d+e)]=|d+a|^2-|b|^2
       >=r0^2/2-|a|^2-|b|^2>r0^2/2-eps^2.

For both current source classes this is strictly greater than Dc^2.
The positive-real square root r of that complex squared distance is
holomorphic. It obeys |r|>Dc and |r|<=|d+e|<L+eps=1.665.
Writing d+e=A+iB, the identity

    (Im r)^2=[sqrt((|A|^2-|B|^2)^2+4(A.B)^2)
                     -(|A|^2-|B|^2)]/2 <= |B|^2

proves |Im r|<eps. Finally

    |partial_u r|<=|d+e| |y_u|/|r|
       <4(r0+eps)/sqrt(r0^2/2-eps^2)
       <=4(D+eps)/Dc,

and likewise for v. The scalar majorant decreases for r0>=D, as direct
differentiation shows. These are one-coordinate slice statements, not a
simultaneous complex-polydisc assertion. They justify both the spatial
analytic suprema and the separately differentiated frequency tails in017.

## Ellipse and integration bridge

For a real interval of halfwidth h=1/16, the Bernstein ellipse parameter2
has semiaxes5h/4,3h/4. Above its interior the distance to the interval is
at most3h/4. In an end cap, putting t=cos(theta)>=4/5 gives distance to
the nearest endpoint h(5/4-t)<=9h/20. Thus the entire ellipse is within
3/64<tau of the real interval, including end caps; the complex continuation
above applies. This replaces the inapplicable condition h<tau.

For a function bounded by M in the ellipse, Laurent/Cauchy estimates give
|a_m|<=2M*2^-m. At n Gauss-Chebyshev roots every T_m aliases to a signed
T_r with r<n, or zero. Thus the1D interpolation error is at most
2 sum_(m>=n)|a_m|<=8M*2^-n. The cardinal functions satisfy exactly

    sum_j l_j(t)^2=[1+2sum_(m=1)^(n-1)T_m(t)^2]/n.

Cauchy--Schwarz yields Lambda_n<=sqrt(2n-1), in particular Lambda40<9.
Tensor telescoping with one parameter complex at a time yields the error
80M*2^-40 used for both value and each separately interpolated derivative.

The squared modulus of the tensor interpolant has degree<=78 in each
variable. Product Gauss quadrature with40 nodes integrates its weighted
square exactly; the Chebyshev weight is at least1. After the affine change
of coordinates, its ordinary patch squared norm is at most h^2 pi^2 m^2,
where m is the exact nodal bound. Multiplying by j0 and summing the proved
symmetry multiplicities gives S0,S1 in017. Minkowski, the area and metric
bounds above then give the complete physical G,T formulas, including both
the spatial interpolation remainder and the full frequency tail. Neither
empirical quadrature nor the derivative of an interpolant-error estimate
is used in place of a continuous physical derivative bound.



# Exact PDE fields and residual polynomials for the six bands

Fix one c in{11,...,16}, h=1/2, J=9, Q=14, zeta=(kappa-c)/h, and the
actual source/coefficients of INPUT_c.json. Write p_s(zeta)=sum_j a_js zeta^j.
All sources are strictly inside the ORIGINAL K. Therefore

    u_c(y;kappa)=exp(i kappa y1)+sum_s p_s(zeta) Phi_kappa(y-z_s),
    Phi_kappa(z)=exp(i kappa |z|)/(4pi |z|)

is an exact exterior Helmholtz field, with the original incident coefficient1
and an outgoing scattered part. A frequency-dependent coefficient is constant
under spatial differentiation, so it introduces no PDE residual. No property
of the fitting matrix is required for this assertion.

At a spatial point put r_s=|y-z_s| and define

    B_(s,q)=Phi_c(y-z_s)*(i h r_s)^q/q!,
    I_q=exp(i c y1)*(i h y1)^q/q!,
    H_l=1_(0<=l<=Q)I_l+sum_(j+q=l,0<=j<=J,0<=q<=Q)sum_s a_js B_(s,q).

The polynomial H(zeta)=sum_(l=0)^23 H_l zeta^l approximates only the
boundary trace used for certification. The PDE field u_c is untruncated.
On a real chart,

    partial_u B_(s,q)=B_(s,q)[i c+(q-1)/r_s]
                         *[(y-z_s).y_u]/r_s,
    partial_u I_q=i c y1_u I_q+i h y1_u I_(q-1),  I_(-1)=0.

These follow by differentiating the exponential, amplitude1/r_s and the
power r_s^q. The v formulas are identical. They are precisely the real/
imaginary derivative graphs implemented by ev_c.py. In particular the
q=0 amplitude derivative and the incident I_(q-1) term are retained.

For t>=0,

    sum_(q>=Q+1)t^q/q! <= exp(t)t^(Q+1)/(Q+1)! = L_Q(t),

because (Q+1+m)!>=(Q+1)!m!. On real parameters |zeta|<=1, the source
coefficient modulus sum is at most A=sum_(j,s)|a_js|. Using r_s>D,
r_s<L, |y1|<R, |y_u|,|y_v|<.787 and4pi>12 gives

    |u_c-H| <= V=L_Q(hR)+A/(12D)L_Q(hL),
    |partial_u(u_c-H)|,|partial_v(u_c-H)| <=
      W=.787[c L_Q(hR)+h L_(Q-1)(hR)
            +A/(12D){(c+1/D)L_Q(hL)+h L_(Q-1)(hL)}].

The q factor produced by differentiating a power changes its omitted sum
to h L_(Q-1); the differentiated kernel amplitude contributes1/D. Thus W
bounds the derivative tail itself. No derivative of a value-error bound
or of a piecewise interpolant is substituted.

The positive series used for every exponential majorant is

    exp(t) <= sum_(j=0)^39 t^j/j! + [t^40/40!]/(1-t/41), 0<=t<2.

Every later term ratio is at most t/41. The strict rational domain check
and this exact Fraction value are in each analytic producer. All source
coefficient moduli are bounded by exact dyadic upper square roots, not
floating hypot or an empirical coefficient norm.

For the frequency variable the exact power-to-Chebyshev identity is

    zeta^l=sum_(m=0)^l C_lm T_m(zeta),
    C_lm=2^(1-l) binom(l,(l-m)/2) for m>0 of matching parity,
    C_l0=2^(-l) binom(l,l/2) for even l,

and all other entries are zero. It follows by expanding
((exp(i theta)+exp(-i theta))/2)^l and pairing conjugate powers. The entries
are nonnegative, sum to1 in each row, and are exactly representable dyadics
for l<=23. The evaluator checks these facts using Fractions. Thus the sum
of real/imaginary absolute transformed coefficients bounds |H(zeta)| at
every real |zeta|<=1; the same holds for either derivative polynomial.
Its evaluated nodal bound becomes rigorous after the separately paid
operation error from IEEE_c.json is added.

On a one-coordinate complex spatial slice, the geometric bounds in026 give
|y1|<.995, |r_s|<1.665, |Im r_s|<.105, |r_s|>Dc,
|y_u|,|y_v|<4 and |r_(s,u)|,|r_(s,v)|<B=4(D+.105)/Dc.
Because exp(c*.105)<6, summing all absolute finite power majorants gives

    M0 >=6 exp(h*.995)+A*6/(12Dc) exp(h*1.665),
    M1 >=24(c+h) exp(h*.995)
              +A*6/(12Dc)*B*(c+1/Dc+h) exp(h*1.665).

The q sum is bounded by the full exponential; q/|r_s| contributes h.
These suprema bound the residual polynomial and its separately
differentiated polynomials for EVERY real frequency parameter. The exact
ceilings, geometry and coefficient budget are recomputed per family.
Together with the completed spatial nodes and the interpolation proof,
these establish the continuous G,T used by the full physical transfer.


# Input-node and DCT-entry error, unchanged computations

This author-side refinement supplies explicit rational derivations for the
input allowances already used by all six surface and point audits. No node,
coefficient, family or stored DCT result is changed or reevaluated. The
executed `node_input_audit_021.py` and `NODE_INPUT_AUDIT_021.json` bind each
actual producer/audit and the unchanged sincos/face_chart helper ASTs.

Let u=2^-53, eta=2^-1074. Machin's alternating arctangent brackets give
|PI-pi|<2^-51. All18 factorial reciprocal conversions in the explicit
trigonometric polynomial are checked as exact dyadics against their rational
targets, with error at most u times their modulus. For |t|<=64, the existing
range-reduction/Horner proof bounds the sincos error by2^-40; the executed
Fraction comparison includes42 errors of the PI/2 constant, reduction
roundoff, gamma40, coefficient roundoff, the degree18 Taylor remainder, and
1000eta. The integer reduction may choose either neighbour near a tie: the
argument requires only |m|<=42 and the actual checked |reduced argument|<.787.

For both n=40 and n=16, the actual graph is
theta=(2*j+1)*PI/(2*n). Its absolute input error is at most

    e_theta=2^-51+u(22/7+2^-51)(2+u)+10eta <2^-49.

The computed cosine node therefore has error at most
e_node=e_theta+2^-40. Surface panel centres and the1/16 scale are exact
dyadics. Paying its scale operation and final addition gives

    e_surface <= e_node/16+u(1+2^-40)/16
      +u[1+e_node/16+u(1+2^-40)/16]+10eta
      <2^-44+2^-51.

For the point grid, the rho centre and halfwidth h=1/192 are converted from
Fractions. Every actual converted constant is checked against its exact
rational, with e_c<=u and e_h<=u*h. The product and final affine errors obey

    e_product=h*e_node+e_h(1+e_node)+u(h+e_h)(1+e_node)+eta,
    e_rho=e_c+e_product+u(1+e_c+e_product)+eta <2^-42.

Every one of the192 kappa centres and the halfwidth h=1/64 is an exactly
representable dyadic. The entire new grid lies below17 in modulus, so

    e_product_k=h*e_node+u*h*(1+e_node)+eta,
    e_kappa=e_product_k+u(17+e_product_k)+eta <2^-42.

These errors are approximately4.9662e-15 and1.6118e-14, respectively;
the point audits conservatively retain2^-42 for each input.

For DCT entries, j<=15 and the phase is j*theta. Its additional absolute
error is bounded by

    e_phase=15e_theta+15u(22/7+e_theta)+eta.

The final transform scale is exactly1/16 or1/8, so each entry error is at
most

    e_entry=(e_phase+2^-40)/8
              +u(1+e_phase+2^-40)/8+eta <2^-41.

The phase remains below64, as checked exactly. This proves the delta used
in the two-stage DCT arithmetic audit. Its diagnostic bound is1.1650e-13;
the existing conservative2^-41 allowance remains unchanged. It is an entry
error relative to the exact cosine matrix, not a claim of exact computed
orthogonality. Exact Gauss/DCT orthogonality is used only for the underlying
ideal interpolation; these explicit errors bridge the actual graph to it.



# Arithmetic invariants for the actual new certificate graphs

All statements here have explicit hypotheses: binary64 round-to-nearest
basic operations and correctly rounded sqrt, gradual underflow, no overflow,
and classical real dot products allowing arbitrary association or FMA.
Let u=2^-53 and eta=2^-1074. Each operation satisfies
|fl(t)-t|<=u|t|+eta. Integer/Fraction operations used by the audit are exact.
The statements concern the frozen graph and inputs; they are not a formal
compiler or hardware proof.

## Rational Ball invariant

A Ball(l,h,e) means the intended exact expression x belongs to[l,h] and its
computed value differs by at most e. Error radii are rounded UP to a multiple
of2^-100. Negation is exact. Addition has pre-rounding error e_a+e_b;
multiplication has error |a|e_b+|b|e_a+e_a e_b, bounded using the interval
moduli. Each then adds u times the exact-result modulus plus that error,
and eta. For a positive denominator with b_min>e_b, division has

    e_pre <= [e_a+|a|e_b/b_min]/(b_min-e_b).

For sqrt with l>e, the difference-of-squares identity gives

    e_pre <= e/[sqrt(l)+sqrt(l-e)].

Exact integer-square-root brackets give rational lower bounds in this
denominator and an upper bound for the result modulus before its rounding
allowance is added. The clip operation narrows only the proven exact range;
it leaves the error radius unchanged and performs no clipping of actual
floating outputs. Every clip in the actual audit is justified by the real
quartic/source geometry. All division and sqrt positivity checks execute.
These rules prove the invariant by induction over the scalar graph in
audit_c.py and point_audit_c.py.

## Elementary trigonometry and input constants

The copied helper computes its own range reduction and degree17 sine /
degree16 cosine Taylor polynomials. It does not call library sin or cos.
The frozen PI/2 dyadic is bracketed by Machin's identity with alternating
rational arctangent series; its error is below2^-52. The actual integer
quadrant reduction has |m|<=42 and the completed computations check
|reduced argument|<.787. This is enough even at a rounding tie for m.
The reduction's multiplication/subtraction error is below2^-44; replacing
m*PI/2 by m*pi/2 adds at most42*2^-52.

Every factorial reciprocal used by the Taylor polynomials is checked
against its exact rational with relative error at most u. On |r|<.787,
the sum of the absolute polynomial terms is below4. Counting the Horner
paths, the rounded square and final sine multiplication is dominated by
gamma40*4+20u, gamma40=40u/(1-40u). The Taylor remainder is bounded by
.787^18/18!, which also dominates the sine's next term. The exact check

    42*2^-52+2^-44+4gamma40+20u+.787^18/18!+1000eta <2^-40

pays the complete sincos graph. Sign and integer quadrant selection are
exact. NODE_INPUT_PROOF_021.md and its executed audit then pay the actual
surface nodes, point rho/kappa inputs, and DCT entries; all relevant phase
arguments stay inside |t|<=64. The node graph was not rerun or changed.

## Surface graph and orbit sums

For a real kernel of exact modulus<=M and error<=e, the eight-source sum
has exact modulus<=8M and error

    e8=8e+gamma8*8(M+e)+8eta/(1-8u).

For each exactly identical per-source group coefficient row let
S=sum_g |a_(j,8g)|. The562-term real dot product then has error

    e8*S+gamma1124*(8M*S+e8*S)+1124eta/(1-1124u).

These path bounds include arbitrarily associated products/additions and
FMA; no cancellation is assumed. The exact source-orbit coefficient
identity makes this grouped graph equal to the4496-source exact field.
The audit next follows every real/imaginary combination, q convolution,
incident term and chart derivative. Conversion to degree23 Chebyshev form
uses24-term real products with exact dyadic coefficients, gamma48, and its
own absolute allowances. The last real/imaginary absolute additions and
24-term l1 sum are paid separately. Max selection requires no arithmetic
allowance beyond those for each finite entry. These are precisely the
stored value and derivative errors added to every actual patch maximum.

## Point evaluation, Horner and full weighted reduction

The point evaluator uses the FULL kernel at the current kappa and the
degree9 source coefficient polynomial. Its r_* uses two correctly rounded
square roots, both included in the Ball graph. The input rho/kappa errors
are each conservatively2^-42. The zeta normalization, source distances and
real/imaginary kernel parts are paid before the source polynomial reduction.

For either real coefficient component put S_j=sum_s|a_js|. If the summed
Horner modulus bound is M and summed error is E, an additional zeta
multiplication with |zeta|<=1 and error e_z has pre-rounding error
E+(M+E)e_z. Add u times M plus that updated error and N eta, N=4496.
Then increase M by the next S_j, and pay the addition by u(M+E)+N eta.
Starting with exact row9 and zero error gives the implemented summed
polynomial errors E_R,E_I and moduli M_R,M_I.

For real kernel components v_R,v_I, their errors combine with those Horner
errors by the Ball product formula. The complete real field reduction
v_R p_R-v_I p_I and its source sum are bounded by gamma_(2N+3), with
(4N+10)eta/(1-(2N+3)u) for the total absolute operations. This dominates
each multiplication/subtraction/sum path under arbitrary association. The
final incident1 addition is paid separately. The resulting newly evaluated
node error is recorded for every source family; it is never inherited from
the old C157 coefficients.

## Actual two-stage DCT

Let C be the exact16-point cosine transform with row weights1/16 and1/8,
and Chat its computed matrix. The executed input audit proves every entry
error<=delta=2^-41. Every computed field node is separately checked to have
modulus<2. Thus its exact first transform has entry modulus<=4. With
gamma32=32u/(1-32u), the actual first transform error is bounded by

    e_first=16*2delta+gamma32*16*(1/8+delta)*2
                           +32eta/(1-32u),

and the second by

    e_second=16[(1/8+delta)e_first+4delta]
        +gamma32*16*(1/8+delta)*(4+e_first)+32eta/(1-32u).

The stored total DCT coefficient allowance exceeds256e_second and includes
the further conservative final summation allowances in the audit. These
bounds compare the actual floating DCT with the exact DCT of the computed
node values; no exact orthogonality of Chat is assumed. The field-node
errors enter separately: summing the exact transform row l1 bounds gives
node-to-coefficient l1 amplification at most(1+2*15)^2=961. Hence the
actual saved dyadic coefficients certify the continuous lower bound

    c00-sum_(m,n)!=(0,0)|c_mn|-961*node_error-DCT_error-EP.

The assembly reconstructs this expression using Fractions on EVERY patch,
checks the full patch index set and source/code/log hashes, and takes its
exact minimum. All later G,T roots and physical margin comparisons are
also rational with upward square-root brackets. A positive rounded decimal
alone is never a sign certificate.


# Exact geometry of the common observation witness

For x0=r_*e2 on the original outer boundary, the fixed-K observation is
y=x0/rho. Every source z in alpha K satisfies |z_2|<alpha*r_*, because
the quartic inequality implies z_2^4/alpha^4+z_2^2/alpha^2<1. Thus for
rho in[3/4,5/6],

    |y-z| >= y_2-z_2 > r_*(1/rho-alpha)
             >= r_*(6/5-alpha) > .353.

This uses the actual coordinate support plane at the axis point, not the
weaker estimate |y|-|z|. For all six dictionaries alpha<=.750001. The same
source inclusion and norm bound R<.89 give

    |y-z| < .787/(3/4)+.750001*.89 <1.717.

If rho is moved by a complex delta of modulus at most.03 around any real
rho0 in the interval, its displacement is bounded by

    r_*|1/(rho0+delta)-1/rho0|
       <=.787*.03/[.75*(.75-.03)] < .044.

The denominator never vanishes. With r0=|x0/rho0-z|>.353, the complex
source-distance argument from GEOMETRY_026.md gives
Re r^2> .353^2/2-.044^2>.245^2 and |Im r|<.044. Hence the same holomorphic
positive-real square-root branch exists on each such disc and patches
consistently. For every c<=16, exp((c+.5)*.044)<3; this bounds both cos
and sin in the real-trace analytic continuation. In a complex kappa disc
of radius.03, rho remains real, so r is real and<1.717 and the factor is
exp(.03*1.717). The source coefficient factor is (1+.03/.5)^j.

These exact geometric statements justify Mr and Mk in017 for every rho,
including the endpoints. Their Fraction inequalities are already executed
in each actual point producer and the common node audit. They explain why
the observation certificates cover genuine full rectangles, not only nodes
on the physical slanted image. No new source, point or grid is introduced.


## Continuous spatial interpolation on the actual grid

The actual grid has P=16 panels per full chart coordinate, halfwidth hp=1/16,
and n=40 Gauss-Chebyshev roots per panel. A centre-disc formula requiring
hp<tau is NOT used. The Bernstein ellipse of parameter 2 has semiaxes
5hp/4 and 3hp/4 and lies within distance 3hp/4=3/64<tau of the real panel.
For an end cap, with t=cos(theta)>=4/5, its distance to the nearest endpoint
is hp(5/4-t), at most 9hp/20<3hp/4; the interior portion is bounded by its
imaginary part. Thus the preceding union of discs covers the entire ellipse.
This also works for panels touching +/-1. This derivation agrees with the
read coordinator SPATIAL_INTERPOLATION_007.md; that note is author research.

The Laurent formula gives Chebyshev coefficient bound 2M*2^-m.
At n roots, every T_m aliases to a signed T_r of degree <n or to zero.
Thus ||f-I_n f||<=2 sum_(m>=n)|a_m|<=8M*2^-n. Orthogonality gives
sum_j l_j(t)^2=(1+2sum_(m=1)^(n-1)T_m(t)^2)/n; Cauchy-Schwarz gives
Lambda_n<=sqrt(2n-1), hence Lambda_40<9. Tensor telescoping
f-I_u I_v f=(f-I_u f)+I_u(f-I_v f) uses only one complex coordinate at a
time. The uniform tensor errors are E0=80M0*2^-40 and E1=80M1*2^-40.
The present six-family constants are given separately below.

## Exact symmetry reduction and physical L2 assembly

The executed domains are axis0/sign- and axis0/sign+, each with
(u,v) in [0,1]^2, multiplicity 4; and axis1/sign+ with
u in [0,1], v in [-1,1], multiplicity 8. In axis1 the actual cyclic chart
is y=s(v,1,u). The sign/swap group fixes coordinate1, so it preserves the
incident wave and exact source field. The domains map onto all six faces
with disjoint interiors. For axis0 only transverse sign changes are used,
since the full quarter square already includes both swap orderings. The
axis1 domain generates the two transverse maximal-coordinate face pairs.
Under some images the two chart derivatives are interchanged; their squared
pair norm is preserved. No symmetry reversing incidence coordinate1 is used.

There are exactly 256 patches in these three domains and 409600 actual
nodes. Let m_(p,0),m_(p,u),m_(p,v) be each stored exact binary-rational
nodal maximum PLUS the corresponding rational arithmetic allowance.
For each interpolant the square modulus has separate degrees at most78,
so the 40-node product Gauss-Chebyshev rule integrates its weighted square
exactly. Since the weight is >=1, its ordinary patch integral is at most
hp^2*pi^2*m_p^2. With multiplicities d_p define

    S0=j0*(22/7)^2*hp^2 sum_p d_p m_(p,0)^2,
    S1=j0*(22/7)^2*hp^2 sum_p d_p (m_(p,u)^2+m_(p,v)^2).

Every patch index, multiplicity and hash must be checked, not just maxima.
Minkowski and the paid physical area/metric bounds give

    G=||u_h||_L2(Sigma) <=sqrt(S0)+(17/5)(E0+V),
    T=||grad_Sigma u_h||_L2(Sigma)
       <=(17/5)[sqrt(S1)+(17/5)sqrt(2)(E1+W)].

These use separately interpolated derivatives. No differentiation of a
piecewise interpolant or empirical quadrature of the physical error occurs.
The norms are uniform over the whole real frequency interval. They include
every surface point and every frequency tail, with no missing mode.



## Statement, exact fields, and source classes

For each integer c=11,...,16 let J_c=[c-1/2,c+1/2], zeta=2(kappa-c),
and let the exact dyadic sources and coefficient components be those of
`certificate_013/INPUT_c.json`. Define

    u_c(y;kappa)=exp(i kappa y1)
       +sum_s (sum_(j=0)^9 a_js zeta^j) exp(i kappa |y-z_s|)/(4pi |y-z_s|).

Each field solves the exact exterior Helmholtz equation and has an outgoing
scattered part at every real frequency in its entire closed band. There are
4496 sources in 562 orbits of eight. The coefficient identity within each
orbit, its exact sign/swap geometry, and each strict source inclusion are
checked by `analytic_013_c.py` using Fractions on the actual input bytes.
The original physical K and unit incident wave are unchanged.

Centres11,12,13,14,16 use alpha=750001/1000000, D=196/1000,
Dc=9/100. Centre15 uses a separately frozen source dictionary with
alpha=700001/1000000, D=235/1000, Dc=128/1000. This is the successful
source-shift family011, not the failed family008 at centre15. Its candidate
construction multiplied the old auxiliary dictionary by14/15 and rounded;
the proof uses only the resulting frozen dyadics, whose inclusion is checked
anew. A singular-subspace fit, its regularization, or its condition number
is not a premise of any physical estimate.

## Analytic bounds on the complete bands

The real/complex quartic charts, area and metric estimates, symmetry
fundamental domains, and one-coordinate holomorphic continuations are as
proved in revision006. The same tau=1/20 and displacement eps=105/1000
apply because these concern the physical surface only. For either source
class, convexity gives real distance>D and distance<L=156/100. The exact
checks are (1-alpha)*.785>D and (1+alpha)*.89<L. On a complex slice,

    Re r_s^2 >= r0^2/2-eps^2 > Dc^2,
    |r_s|<1.665, |Im r_s|<eps,
    |partial_u r_s|, |partial_v r_s| < B=4(D+eps)/Dc.

For the last estimate use |y_u|,|y_v|<4 and the decreasing function
(r0+eps)/sqrt(r0^2/2-eps^2), r0>=D. This newly pays the improved distance
for centre15. It is not an inherited coefficient or source bound.

Let A_j be the sum of the strict 48-bit dyadic square-root upper brackets
of |a_js| and A=sum_j A_j, all saved as exact rationals. Take h=1/2,
Q=14, R=.89, L=1.56. Truncate only the frequency expansion of the residual
and its chart derivatives at q=Q; the PDE field above is never truncated.
Its degree is J+Q=23. With L_q(t)=exp(t)t^(q+1)/(q+1)!, use

    V=L_Q(hR)+A/(12D)L_Q(hL),
    W=.787[c L_Q(hR)+h L_(Q-1)(hR)
       +A/(12D){(c+1/D)L_Q(hL)+h L_(Q-1)(hL)}].

Every exponential is replaced by the exact 40-term positive-series upper
bracket, including its geometric remainder. The same derivative calculation
as revision006 pays W directly. On spatial complex slices exp(c eps)<6;
take the following integer ceilings, computed separately for every family:

    M0=ceil(6 exp(h*.995)+A*6/(12Dc) exp(h*1.665)),
    M1=ceil(24(c+h)exp(h*.995)
             +A*6/(12Dc)*B*(c+1/Dc+h)exp(h*1.665)).

The actual P16/n40 grid is unchanged. The parameter2 Bernstein ellipse is
within distance3/64<tau of its real panel, including both end caps. Gauss
aliasing and Lambda40<9 give E0=80M0/2^40 and E1=80M1/2^40. This uses
one complex coordinate at a time and does not require h_panel<tau.
All constants are in `ANALYTIC_c.json`; no sampled residual substitutes for
these continuous bounds. The complete weighted L2 assembly uses

    factor=(787/1000)^2*(22/7)^2*(1/16)^2,
    S0=factor sum_p d_p m_(p,0)^2,
    S1=factor sum_p d_p (m_(p,u)^2+m_(p,v)^2),
    G=sqrt(S0)+(17/5)(E0+V),
    T=(17/5)[sqrt(S1)+(17/5)sqrt(2)(E1+W)].

All square roots in final assembly are strict rational upper brackets.
Each of256 symmetry patches contains1600 actually evaluated nodes. The
domains and their multiplicities are checked in exact index order, and the
raw log must equal the complete node object. The weighted quadrature and
Minkowski proof in revision006 applies without changing any geometric
constant. The new nodal errors and tails are used for each family.

## Newly paid orbit-summed arithmetic

The actual evaluator computes each real q-kernel for all4496 sources,
reshapes it into562 consecutive groups of eight, sums each group, then
multiplies the resulting matrix by the562 by20 matrix of identical
per-source real/imaginary coefficients. It does NOT replace the coefficients
by the group totals. Thus algebraically

    sum_s k_s a_js = sum_g (sum_(s in g) k_s) a_(j,8g).

Equality follows from the exact orbit coefficient identity already checked.
No cancellation inside the orbit sum is assumed. Let u=2^-53,
eta=2^-1074 and gamma_m=mu/(1-mu). If each exact real kernel is bounded in
modulus by M with evaluated error e, the evaluated orbit sum has error at
most

    e8=8e+gamma_8*8(M+e)+8eta/(1-8u),

and exact modulus at most8M. This allows arbitrary association of the
eight-term sum, with an extra operation allowance. For
S=sum_g |a_(j,8g)| the following 562-term real dot product has error at most

    e8*S+gamma_1124*(8M*S+e8*S)+1124eta/(1-1124u).

The actual real/imaginary combinations, q-to-power accumulation, incident
terms and chart derivatives are then enclosed by Ball operations. The
power-to-Chebyshev matrix now has24 rows and columns. Its entries are exact
nonnegative dyadics, each row sums to one, and its 24-term real dot products
are paid with gamma48. The final component additions and24-term absolute
sums are paid separately. `audit_c.py` carries out these rational recurrences
and binds the evaluator, input, chart/trigonometric helper and Ball helper
hashes. Some inherited docstrings still name the old J/Q; the executed
constants, loop bounds, dimensions and this proof are J9/Q14/degree23.

The source and chart error ranges are valid for the actual graph: each
source coordinate has modulus<.67, each real derivative has norm<.787,
and the distance clip uses that family's D. The sharper chart node input
error2^-44+2^-51 proved for the same P16/n40 graph is retained, with its
two exact Fraction comparisons and helper identity in prepare_audit007.
The explicit Taylor sincos routine, PI bracketing, underflow allowances and
phase domain |t|<=64 are unchanged and apply here too. No library sin/cos
accuracy assumption is used.

The declared arithmetic hypotheses are binary64 nearest basic operations
and correctly rounded sqrt, gradual underflow, no overflow, and classical
real dot products with arbitrary association/FMA. The exact audit proves
the error implication under these hypotheses; it is not machine formal
verification. Installed Python/NumPy versions and commands are recorded in
the raw runs and ownership ledger. The C157 machine audit is not inherited
as acceptance of these changed arithmetic graphs.

## Continuous observation rectangles, all six completed

For each family the original outer-wall witness is x0=r_*e2 and the fixed-K
point is x0/rho, for every rho in[3/4,5/6] and kappa in J_c. The same
conservative alpha=.750001 gives real distance bounds .353<r_s<1.717 for
all six dictionaries, including the deeper centre15 sources. On complex
rho slices of radius.03, displacement<.044 and |r_s|>.245. On complex
kappa slices of radius.03, |zeta|<=1+.03/.5. The holomorphic continuation
of the real trace is the explicit real-coefficient expression

    f=1+sum_s [p_(s,R)(zeta) cos(kappa r_s)
                     -p_(s,I)(zeta) sin(kappa r_s)]/(4pi r_s).

Set S_j=sum_s(|Re a_js|+|Im a_js|), C=sum_j S_j and
Cc=sum_j S_j(1+.03/.5)^j. Separately paid slice bounds are

    Mr=ceil(1+3C/(12*.245)),
    Mk=ceil(1+exp(.03*1.717)Cc/(12*.353)).

The factor3 is justified by exp((c+.5)*.044)<3, even for c=16.
The actual grid has8 rho intervals of width1/96 and32 kappa intervals of
width1/32; each uses16 Gauss nodes in both coordinates. The rho ellipse
parameter6 and kappa ellipse parameter3 have semimajor axes less than.03.
Their one-dimensional interpolation errors are respectively
4Mr*6^-15/5 and4Mk*3^-15/2. Writing

    f-I_k I_r f=(f-I_k f)+I_k(f-I_r f)

and using Lambda16<6 gives the paid total

    EP=4Mk*3^-15/2+6*4Mr*6^-15/5.

This order uses only a real value of the other parameter in each slice.
Every endpoint, seam and interior rho value is included. The point
evaluator uses the full kernel and degree9 Horner polynomial, with its own
new audit at the actual c,h and input coefficients; it is not the grouped
surface graph. Each raw run records all256 DCT coefficients in every one
of256 rectangles and checks computed node modulus<2. Exact assembly
reconstructs

    b_patch=c00-sum_(m,n)!=(0,0)|c_mn|
                -961*node_error-DCT_error-EP.

The factor961=(1+2*15)^2 and DCT errors are paid as in revision006, with
the newly computed node errors. The six actual completed minima are,
as rounded diagnostics only, .4866945370, .5191805462, .5519181710,
.5847324968, .6155925605, .6507478986 for centres11 through16. The exact
rationals and full logs are in POINT_CERTIFICATE_c.json and POINT_RUN_c.jsonl.



# Actual analytic and arithmetic budgets for all six families

Every displayed decimal is an exact terminating rational rounded upward
from its stored Fraction bound. M0 and M1 are the exact integer ceilings.
The full rational values and bindings remain in the individual certificate
objects; this table is a readable consequence of those objects. It makes
no claim from sampled fitting. These budgets alone are not physical margins.

| Centre | Sum of coefficient moduli A, upper | M0 | M1 | Spatial E0, upper | Spatial E1, upper |
|---|---|---|---|---|---|
| 11 | 2737.064 | 34970 | 10575163 | 0.000002544403 | 0.000769444378 |
| 12 | 3577.002 | 45698 | 14431518 | 0.000003324968 | 0.001050031133 |
| 13 | 4864.281 | 62140 | 20456098 | 0.000004521281 | 0.001488377020 |
| 14 | 6615.898 | 84512 | 28952588 | 0.000006149058 | 0.002106578032 |
| 15 | 48080.244 | 431805 | 106954023 | 0.000031417949 | 0.007781929381 |
| 16 | 10871.093 | 138862 | 51288997 | 0.000010103541 | 0.003731765683 |

| Centre | Full frequency value tail V | Full derivative tail W | Surface value roundoff | Surface derivative roundoff | Point interpolation | Point node roundoff |
|---|---|---|---|---|---|---|
| 11 | 0.000000000047 | 0.000000000946 | 0.000000536154 | 0.000104202759 | 0.000120462604 | 0.000000018889 |
| 12 | 0.000000000062 | 0.000000001284 | 0.000000769656 | 0.000155800219 | 0.000163265845 | 0.000000027202 |
| 13 | 0.000000000084 | 0.000000001812 | 0.000001077856 | 0.000226880013 | 0.000216665301 | 0.000000038214 |
| 14 | 0.000000000113 | 0.000000002553 | 0.000001573623 | 0.000343907358 | 0.000299483555 | 0.000000055884 |
| 15 | 0.000000000685 | 0.000000015554 | 0.000007923402 | 0.001464312571 | 0.002144208112 | 0.000000421726 |
| 16 | 0.000000000186 | 0.000000004487 | 0.000002810985 | 0.000659526636 | 0.000487008999 | 0.000000100311 |

Centres11,12,13,14,16 use alpha=.750001,D=.196,Dc=.09;
centre15 alone has alpha=.700001,D=.235,Dc=.128. Its larger coefficient
budget is charged with that separately validated geometry. Every family
uses its own bound in the physical G,T formula, with both continuous tails
and both arithmetic allowances retained. No cancelled term or sampled
maximum is used to reduce any entry.

GRAPH_CONSISTENCY_048.json checks all42 actual source graphs against the
declared parameter substitutions. It does not import bounds across changed
coefficients. RUNTIME_OBSERVATION_051.json records reported runtime metadata
only; it is explicitly not compiler, library or hardware conformance proof.


# C158 exact reduction and transfer derivation, revision 001

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. Author research; independent C158 acceptance has not occurred.

## Statement and hypotheses

For the original smooth sound-soft quartic body K, the unchanged coefficient-one incident plane, and all six coordinate axes, it suffices to exclude collisions on the surviving part of the closed rectangle [3/4,5/6] x [29/2,20]. For an outgoing homogeneous exterior error w at 0<kappa<=50/3, define G=||w||_(L2 boundary) and T=||grad_Sigma w||_(L2 boundary). Then |w(x/rho)|<=29G+(8/5)T for every original outer-wall point x and every rho in [3/4,5/6]. This does not assert G,T are small for any new candidate.

## Dependencies and complete reduction

The full C155 proof, its embedded C154/C152 foundations, and its actual accepted statement were read. Its accepted Claim 2 excludes 0<rho<=rho_new for every positive k and incidence, and all ratios for 0<k<=k_new. Here P(s)=2s^3-15s^2+24s+1, s_* is its root >5, r_c^2=2/[sqrt(s_*)(s_*-3)], rho_new=(147/125)r_c, R^2=(sqrt(21)-3)/2 and k_new^2=[pi^2/(1-rho_new)^2+6]/R^2. The embedded C154 symmetry projection under collision forces a nonzero shell eigenfunction without harmonic degrees 0 and 1. Radial Dirichlet energy plus that component's angular energy gives k^2 R^2>pi^2/(1-rho)^2+6. This bound is not asserted for every shell function.

P'(s)=6(s-1)(s-4)>0 for s>5, P(5)<0 and P(644/125)=3093/1953125>0. Since (227/100)^2>644/125, rho_new^2>(147/125)^2*2/[(227/100)(269/125)]>(1881/2500)^2. Thus rho_new>1881/2500>3/4. Machin's identity with the alternating arctangent series gives pi>157/50, and (3+2*99/125)^2>21 gives R^2<99/125. Substitution shows k_new^2>(29/2)^2. Finally rho>=5/6 and k<=20 imply k^2R^2<320<330<pi^2/(1-rho)^2+6, contradicting the necessary collision inequality. Both lower sides overlap the old closed exclusions strictly; the upper rho side is excluded; k=20 is retained.

Scaling follows directly from exterior uniqueness: U_(rho K)(x;k,e1)=U_K(x/rho;rho*k,e1). The incident term on the right is exactly exp(ik*x1). The rectangle maps into [87/8,50/3] in kappa, but its actual image is the slanted band (29/2)rho<=kappa<=20rho. No collision is inferred outside or excluded merely by this outer envelope.

## Full-Green transfer

The supplied source is Spence, Chandler-Wilde, Graham and Smyshlyaev, *A New Frequency-uniform Coercive Boundary Integral Equation for Acoustic Scattering*, DOI:10.1002/cpa.20378, Lemmas 2.2, 2.4, 2.5, arXiv id not identified. The exact used statement is: for a C2 Helmholtz solution on a bounded smooth domain V in dimension three, putting Mw=w_r-i*kappa*w+w/r, the integral of |w_r-i*kappa*w|^2+|grad w|^2-|w_r|^2 equals the boundary integral of 2 Re(conjugate(rMw)*partial_n w)+(kappa^2|w|^2-|grad w|^2)y.n. For an outgoing solution on the exterior of a ball the outer-sphere term tends to zero. Its full derivation and differentiated radiation expansion were read in the supplied scom.txt, Lemmas 2.1--2.5. Smooth truncated exteriors of K avoid r=0 and meet the hypotheses.

Let h=y.nu>=r_* by convexity and inner-ball inclusion, R>=|y|, t=grad_Sigma g, q=partial_nu w. The inner boundary normal for the exterior domain is -nu. Expanding the identity therefore yields integral Q<=0 with Q=h|q|^2+2Re[(y_T.t+(1-i*kappa*|y|)g)conjugate(q)]+h(kappa^2|g|^2-|t|^2). Cauchy--Schwarz and removal of the nonnegative kappa^2 term give r_*X^2<=2BX+RT^2, B=RT+sqrt(1+(kappa R)^2)G. Solving the quadratic and using sqrt(a+b)<=sqrt(a)+sqrt(b) gives X<=2B/r_*+sqrt(R/r_*)T<=39G+(17/5)T. All inequalities are weak at zero error.

The exact radial area density is J=r(theta)^3/(y.nu)<9/10, using r_*>393/500 and R<89/100. For z=x/rho, Z=|z|>943/1000>R. Set mu=(z/Z).theta, a=(53/1000)^2 and b=37/25. Then |z-y|^2>a+b(1-mu). Integrating the true radial density gives I2=int_Sigma|z-y|^-2<2*pi*(9/10)/b*log((a+2b)/a)<28 and I4=int_Sigma|z-y|^-4<4*pi*(9/10)/[a(a+2b)]<1400. The logarithm is <7 by the positive partial series for exp(7), not a floating logarithm.

Consequently ||Phi||_2<9/20, and the full normal derivative, with both kappa/r and 1/r^2 terms, has norm <11. Exterior Green is w=Dg-Sq, so |w(z)|<=11G+(9/20)X<=(571/20)G+(153/100)T<=29G+(8/5)T. The zero case follows from X=0 and Green. This uses the actual quartic surface measure; the radius bounds never replace K by a ball.

## Computation, reproduction and scope

The inspected arithmetic scripts were copied byte-for-byte into results/c158/checks_001 before execution. initialize_002.py executed all 11 reduction and 22 transfer comparisons with Fraction arithmetic. The logs and owned-process identity are saved. These executions check the constants, not the PDE proof. initialize_001 failed because an input path was 267 characters; extended Windows path syntax in revision 002 resolved that path API limitation without changing files or permissions.



# Executed physical certificates and whole-leaf closure

All six source families have completed their256 surface patches (409600
nodes per family) and256 point rectangles (65536 nodes per family). The
exact assembler reconstructed every patch index, source inclusion, symmetry,
analytic budget, arithmetic binding and point coefficient. Its six strict
physical margins are positive. The table below uses exact terminating
rationals: G,T and the full error are rounded outward upward, the finite
real lower bound downward, and the last column is their exact difference.
The larger exact rational bounds remain authoritative in each
certificate_013/PHYSICAL_CERTIFICATE_018_c.json.

| Centre | Closed kappa band | G upper | T upper | Finite real lower | Full error upper | Strict physical margin lower |
|---|---|---|---|---|---|---|
| 11 | [21/2,23/2] | 0.0000283770 | 0.0171069500 | 0.4866945370 | 0.0281940530 | 0.4585004840 |
| 12 | [23/2,25/2] | 0.0000415710 | 0.0239794370 | 0.5191805460 | 0.0395726582 | 0.4796078878 |
| 13 | [25/2,27/2] | 0.0000554890 | 0.0339925300 | 0.5519181710 | 0.0559972290 | 0.4959209420 |
| 14 | [27/2,29/2] | 0.0000797390 | 0.0487649340 | 0.5847324960 | 0.0803363254 | 0.5043961706 |
| 15 | [29/2,31/2] | 0.0003744520 | 0.1881109290 | 0.6155925600 | 0.3118365944 | 0.3037559656 |
| 16 | [31/2,33/2] | 0.0001862840 | 0.0889997830 | 0.6507478980 | 0.1478018888 | 0.5029460092 |

Every band covers rho in[3/4,5/6] continuously. Their complete closed union
covers the original unpaid kappa envelope[54549/5000,247/15], and every
actual use respects kappa<=50/3 and original k<=20. The completed ledger
COVERAGE_LEDGER_068.json, SHA256 fe4143b39f3da463d02884569a1b08957c43124396b9ca7705f36e0383639de8, retains all1122 original leaves:
44 carried ratio,531 carried energy,6 original C157 and541 new whole-leaf
band unions. There are no unpaid leaves or positive gaps. Each new leaf
records its exact intersections, source/certificate hashes and actual
positive physical margin. The analytic labels carry explicitly distinguished
positive exclusion gaps, not invented finite-source residuals.

The earlier006/008 partial certificate and every failed candidate, path
failure and intermediate ledger are retained as research history. They are
not needed to enlarge any of these six closed bands. This is a complete
AUTHOR candidate under the stated computation premises, not independent
acceptance. The remaining acceptance arrow is root-managed native review.


# Original physical field, full pairing, and six axes

Author derivation for the entire stated parameter domain whose nonzero
trace is established by the carried theorems and completed new
certificates. This checks and strengthens the supplied author-side
PHYSICAL_CLOSURE_006.md. It adds no numerical cell by itself.

## Precise definitions and dependencies

K={sum_(j=1)^3(x_j^4+x_j^2)<1}, D=rho K, 0<rho<1, k>0.
The total fields are U_D=p+u_D^s and U_K=p+u_K^s for the SAME
p=exp(ik d.x), with zero obstacle Dirichlet values and outgoing scattered
parts. Normals on both material boundaries point into the fluid. Far fields
are normalized by u_B^s(r theta)=exp(ikr)F_B(theta)/r+O(r^-2).
Let Sigma=boundary K, Omega=K\closure(D), f=U_D|Sigma,
g=partial_nu U_K|Sigma, and DeltaF=F_D-F_K.

The applied classical uniqueness statement is: on the connected exterior
of a bounded smooth obstacle in three dimensions, an outgoing Helmholtz
solution with zero Dirichlet trace is zero, for every real k>0. The applied
Rellich statement is: an outgoing Helmholtz solution in the exterior of a
ball with zero far field is zero there; unique continuation extends the
identity across any connected smooth obstacle exterior. These are the
complete uniqueness/trace foundations carried in the fully read C155 and
C157 proofs. They make no exclusion of interior or shell eigenfrequencies.
The surfaces here are smooth: the gradient of sum(x_j^4+x_j^2) cannot vanish
on level1; their strictly convex defining function makes their exteriors
connected. Standard smooth-boundary elliptic regularity supplies the
classical traces used below. The exact finite source approximants have all
sources strictly inside K, so their exterior fields satisfy the same
regularity and radiation hypotheses.

## Trace equivalence and scaling

w=U_D-U_K is outgoing outside K because the incident terms cancel. If
DeltaF=0, Rellich and unique continuation give w=0 there. Since U_K=0 on
Sigma, f=0. Conversely f=0 makes U_D an exterior sound-soft solution for K
with precisely the incident p; uniqueness gives w=0 and DeltaF=0. Thus

    f != 0 if and only if F_D != F_K.

Any proved nonzero value of f at an actual point of Sigma is sufficient.
For the new certificates x0=r_*e2 is such a point because r_*^4+r_*^2=1.
This is a proof witness for the full field, not a change to the observed
data or to the target far-field comparison.

For d=e1, the function V(x)=U_K(x/rho;rho*k,e1) solves the equation outside
D, vanishes on its entire boundary, has incident exp(ik x1), and has an
outgoing scattered part. Therefore uniqueness gives V=U_D. There is no
total-field amplitude prefactor. Consequently a rectangle certificate
Re U_K(x0/rho;kappa)>=epsilon>0 at kappa=rho*k proves the required original
outer trace. The restriction k<=20 is maintained when these rectangles are
pulled back; the fitted bands do not change the physical target.

## Full correlated pairing, including all shell resonances

Green's first identity for U_D on the bounded shell gives

    Im int_Sigma conjugate(f) partial_nu U_D =0.

The inner boundary term has its zero Dirichlet factor and vanishes at every
k, irrespective of any shell eigenspace. Apply the same identity to w on
the exterior of K truncated at a large sphere. The inner normal of this
domain is -nu. Its outgoing expansion and its differentiated form give

    Im int_Sigma conjugate(f) partial_nu w
         = k int_(S2) |DeltaF|^2.

Since partial_nu w=partial_nu U_D-g, subtraction yields exactly

    Im int_Sigma conjugate(f) g = -k ||DeltaF||_2^2.

In particular a nonzero trace makes this strictly negative. The sign,
coefficient k, absence of a4pi factor, and use of the full far-field norm
follow from the fixed exp(ikr)/r normalization. No conjugation of a spatial
reflection or alteration of the incident wave has been used.

Let E=ker(-Delta_Omega^D-k^2) be the COMPLETE shell eigenspace, possibly
zero, and let N(E)={partial_nu e|Sigma:e in E}. Each e vanishes on both
walls. Green's second identity between U_D and conjugate(e) gives

    int_Sigma f conjugate(partial_nu e)=0,

because all other boundary Dirichlet factors vanish. Conjugating proves
int_Sigma conjugate(f)v=0 for every v in N(E), simultaneously and without
any simplicity or dimension assumption on a selected eigenmode. Therefore

    ||g-v||_(L2(Sigma)) >= k ||DeltaF||_2^2 / ||f||_(L2(Sigma)) >0
        for every v in N(E),
    dist_(L2(Sigma))(g,N(E)) >= k ||DeltaF||_2^2 / ||f||_2 >0.

The denominator is positive whenever the trace is nonzero; smoothness and
continuity of f ensure that a nonzero point value has positive L2 norm.
This supplies the full trace-image exclusion and an explicit actual
pointwise distance bound. It is not uniform on the open parameter domain.
Alternatively, matching zero outer values and normal derivatives would
glue e to U_K outside K and contradict exterior uniqueness for D, so the
trace-image claim also follows without a quantitative distance calculation.

## Signed coordinate covariance

For any real orthogonal signed coordinate permutation S, S K=K and S D=D.
The function x -> U_B(S^-1 x;k,d), B=K or D, has the original zero
Dirichlet values, equation, outgoing condition and incident exp(ik(Sd).x).
Uniqueness proves

    U_B(Sx;k,Sd)=U_B(x;k,d),
    F_B(Stheta;k,Sd)=F_B(theta;k,d).

For each d in{+e1,-e1,+e2,-e2,+e3,-e3}, choose S with S e1=d.
Equality of the two far fields for that d would give equality for e1 after
the change of observation direction. Thus the fully covered e1 result
proves exactly the six-axis target. These real spatial transformations
preserve exp(ikr); complex conjugation is never needed. The pairing and
distance conclusions apply to each of the six original experiments.


The far fields are smooth functions of the observation direction: the full Green far-field representation integrates smooth factors exp(-i*k*theta.y) and their normal derivatives against smooth boundary traces on the compact surface. Differentiation under those finite integrals is valid. Thus inequality of the complete far-field functions implies a strictly positive L2 norm of their difference, as used in the pairing and distance formulas.


# Complete exact coverage proof

The premises below have been discharged by the six completed actual physical certificates. No independent acceptance is asserted.

## Carried exclusions and the closed Cartesian partition

The applied C155 theorem and its collision energy condition are stated in
DEPENDENCIES_022.md. The exact comparisons in REDUCTION_AND_TRANSFER_001.md
prove rho_new>1881/2500>3/4 and k_new>29/2. For rho>=5/6,k<=20 the
necessary collision inequality has left side<320 and right side>330.
Consequently every possible remaining parameter belongs to the CLOSED
rectangle [3/4,5/6] x [29/2,20]. Its use does not discard either boundary,
any corner or k=20. Outside it, at least one of the stated carried exclusions
applies. The target remains all0<rho<1 and all0<k<=20.

Let the rho breakpoints be the sorted distinct union of
{i/600:450<=i<=500} and{1881/2500,19/25,77/100}; let the k breakpoints be
{j/4:58<=j<=80}. Take every product of consecutive CLOSED intervals exactly
once. There are1122 leaves. The index-set comparison in the exact ledger
checker proves their union is the whole rectangle. Shared edges and corners
belong to at least one leaf; overlapping endpoints cause no gap. The area
sum11/24 is an additional consistency check, not a substitute for the index
comparison.

For a leaf [a,b] x[c,d], positive coordinates imply its product image in
kappa=rho*k is exactly[ac,bd]. Monotonicity proves both extrema; continuity
on the connected rectangle proves that every intermediate product occurs.
Covering that whole interval at all rho in[a,b] is a sufficient rectangle
certificate for the true slanted image; no parameter is dropped by the
conservative enlargement.

The fixed original carried labels are checked leaf by leaf:

-44 C155_RATIO leaves have b<=1881/2500<rho_new.
-531 C155_ENERGY leaves satisfy exactly
  E=(157/50)^2/(1-a)^2+6-(99/125)d^2>=0. Since pi>157/50 and R^2<99/125,
  the true collision gap is strictly greater than E throughout that closed
  leaf; collision is impossible even when the rational E equals zero.
-6 C157_ORIGINAL_BOX leaves lie wholly in[19/25,77/100] x[16,65/4]. Only
  there is its accepted bound Re U_(rho K)(r_*e2)>701/1000 reused.

The other541 original leaves are not excluded by failure of these tests.
Their exact minimal and maximal products are54549/5000 and247/15, respectively.
Those equalities are checked from all541 actual leaf endpoints. These
responsibilities remain in every later ledger, either unpaid/partial or
paid by a whole-leaf certificate union; no leaf disappears.

## The sufficient six-band atlas

For c=11,...,16 define J_c=[c-1/2,c+1/2]. Their consecutive shared endpoints
are23/2,25/2,27/2,29/2,31/2, and their closed union is[21/2,33/2]. Exact
comparison gives

    21/2 <54549/5000 <=247/15 <33/2 <50/3.

For each c the completed certificate establishes its own constants G_c,T_c,b_c
and epsilon_c=b_c-29G_c-(8/5)T_c>0. Its source inclusion, exact-PDE field,
continuous entire-surface H1 bound, complete frequency/spatial tails,
actual operation error and full-rho observation are required, as stated in
the continuous proof bodies. The proved rho scope is the entire closed
[3/4,5/6], not sampled slanted points. The last strict frequency comparison
ensures the full-Green transfer is valid for every band used.

Under these paid premises, for every rho in[3/4,5/6] and kappa in J_c,
the same unique actual field obeys

    Re U_K(r_*e2/rho;kappa)>=epsilon_c>0.

Only original k=kappa/rho<=20 parameters enter the A158 conclusion. The
candidate coefficients of adjacent bands need not agree at their common
endpoint: each field is compared separately with that same unique actual
solution. No piecewise candidate is glued into a new PDE solution.

For every originally unpaid leaf [a,b]x[c,d], intersect[ac,bd] with each
available certified J_j, keeping a closed interval exactly when its lower
endpoint does not exceed its upper endpoint. The ledger records each
max/min intersection as rational endpoints, the certificate path and SHA256,
the exact source-input SHA256, and the leaf's entire rho interval. Sort the
intersections by their left endpoints. Starting at ac, a next interval
extends the covered right edge only if it starts at or before that edge.
The check must reach bd with no positive gap, including both endpoints.
With all six complete bands, their explicitly proved union guarantees this
for every original unpaid leaf; the script also verifies it separately.

The physical margin attached to a completely covered leaf is the exact
minimum of its cited positive certificate margins. It is strictly positive
because the list is finite and each member is positive. At a point covered
by several bands, any one of their estimates suffices.

All541 original new leaves have complete coverage in this revision; none is partial. Earlier partial ledgers and certificate006/008 remain historical records.

## Original far field, complete resonances and all six axes

Scaling gives U_(rho K)(r_*e2;k,e1)=U_K(r_*e2/rho;rho*k,e1). A positive
whole-leaf margin is therefore a true original outer-wall nonzero witness.
PHYSICAL_CLOSURE_019.md proves its equivalence to inequality of the COMPLETE
complex far fields, the negative actual correlated pairing and positive
distance from the COMPLETE shell normal-trace image. No resonance or
multiplicity is excluded. Signed real coordinate permutations then carry
the fully covered e1 theorem to precisely{+/-e1,+/-e2,+/-e3}, with no
complex conjugation or altered incident coefficient.


## Executed closure

The exact checker coverage_union029 produced COVERAGE_LEDGER_068.json with all541 original new responsibilities fully covered and zero unpaid leaves. Its SHA256 is fe4143b39f3da463d02884569a1b08957c43124396b9ca7705f36e0383639de8. Complete physical values and strict margins are listed in COMPLETION_070.md. The root-managed independent review is the first remaining acceptance arrow.


The following supplemental implication has all six numerical premises discharged by the completed physical certificates listed above. It preserves the original ledger and supplies a direct global cross-check.

# Direct whole-target rectangular coverage cross-check

This is an author-checked analytic implication. It checks the supplied
coordinator/RECTANGLE_COVER_SIMPLIFICATION_030.md without treating that note
or its arithmetic checks as an independently accepted physical certificate.
The original1122-leaf ledger and all its carried evidence scopes are retained.

## Statement and exact hypotheses

Use the original K, D_rho, unit incident wave in direction e1 and complete
complex far fields. Import exactly the C155 small-ratio exclusion through
rho_new>3/4, the all-ratio low-frequency exclusion through k_new>29/2, and
its collision necessary condition

    k^2 R^2 > pi^2/(1-rho)^2+6,  R^2=(sqrt21-3)/2.

Assume, for each c=11,...,16, a completed certificate supplies epsilon_c>0
such that

    Re U_K(r_*e2/rho;kappa)>=epsilon_c
    for all rho in[3/4,5/6] and kappa in[c-1/2,c+1/2].

Then the original A158 inequality holds for e1 at every0<rho<1,
0<k<=20. Signed coordinate covariance gives exactly the other five axes.
The hypothesis about completed positive certificates cannot be replaced by
candidate fits, partial surface data or positive finite-field observations.

## Proof

Since (23/5)^2>21, R^2<4/5. Thus k<=20 implies k^2R^2<320.
If33/40<=rho<1, then0<1-rho<=7/40. The already proved pi>157/50 gives

    pi^2/(1-rho)^2+6
      >(157/50)^2*(40/7)^2+6
      =401734/1225
      =320+9734/1225 >320.

This contradicts the carried necessary collision inequality. In particular
rho=33/40 and k=20 are included in this exclusion, with strict slack.
No new assertion about arbitrary shell eigenfunctions is used: the energy
condition is applied only under the assumed far-field collision.

The other two C155 exclusions imply that every possible remaining original
parameter lies in the closed rectangle

    [3/4,33/40] x [29/2,20].

This is a conservative enlargement: the actual surviving inequalities on
the first three sides are strict. On this rectangle, positivity and
monotonicity of multiplication give

    87/8=(3/4)(29/2)<=kappa=rho*k<=(33/40)20=33/2.

The six closed bands have successive common endpoints23/2,25/2,27/2,29/2,
31/2 and union[21/2,33/2]. Since87/8-21/2=3/8>0, that union contains the
entire needed product interval including its upper endpoint. Moreover
5/6-33/40=1/120>0, so every such rho is in every certificate's rho range.
The transfer theorem's frequency limit is respected because
50/3-33/2=1/6>0.

At each remaining original parameter, choose any band containing its
kappa. Its assumed positive physical observation and the exact scaling
identity give

    Re U_(rho K)(r_*e2;k,e1)
       =Re U_K(r_*e2/rho;rho*k,e1)>=epsilon_c>0.

The true outer trace is nonzero, so exterior uniqueness and Rellich exclude
equality of the full complex far fields. A shared band endpoint belongs to
both adjacent closed certificates; no gluing of their coefficients is
needed because both compare with the same unique physical solution.
Signed real coordinate permutations preserve K, the unit incident wave,
the outgoing condition and all observation directions, proving the six-axis
claim. The full pairing and complete shell trace-image consequences then
follow from PHYSICAL_CLOSURE_019.md.

## Scope and reproduction

This gives a direct global coverage proof in addition to the detailed
ledger. It does not promote an unpaid band or alter any original leaf.
The C157 physical-box theorem is unnecessary for this alternative implication;
its six original ledger responsibilities and full carrying proof remain
documented in their exact original scopes. The new proof still requires the
actual six complete physical certificates and the applied C155 proof.

scripts/direct_cover_059.py checks the rational comparisons, complete closed
band union and source binding. Its output is an arithmetic check of this
analytic argument, not a new numerical surface/observation certificate or
independent acceptance.


# Reproducing the frozen author evidence

The supplied scripts use Windows path conventions and extended-length paths.
The observed producer runtime is Python3.12.14 and NumPy2.3.5, with two BLAS
threads per numerical process. At most two long surface processes were run
concurrently; each processed three families serially. These observations
are recorded in RUNTIME_OBSERVATION_051.json and the actual run headers.
They are not proofs of compiler, library or hardware conformance.

The proof assumes the specified finite operation graphs execute with the
stated binary64 arithmetic, classical real dot-product and exact integer/
Fraction semantics. No extra accuracy is inferred from the package name,
the observed version, a fitting residual, or an agreement between programs.
All trigonometry used in certificate evaluations is the supplied explicit
polynomial graph. Candidate fitting is not rerun or required by the proof.

## Read-only exact reconstruction

The packet's payload directory preserves the generation workspace's relative
paths. From that directory, on Windows, the standard-library Python command

    python results/c158/scripts/recheck_band_037.py 11

and the same commands with12,13,14,15,16 reconstruct every saved physical
certificate and compare the complete resulting JSON object with the saved
one. This checks exact inputs, source geometry and coefficient budgets,
analytic constants, complete node-index sets, raw log consistency, point
coefficients, code/proof bindings and the exact final G,T,b,margin. It does
not recompute the floating surface or point evaluations and needs no NumPy
for the exact reconstruction itself. No frozen output is written.

The final ledger is independently reconstructible from the displayed
closed-interval formulas in COVERAGE_PROOF.md and the original1122 cells.
The actual producer coverage_union_029.py writes a new numbered ledger;
run it only in a writable research copy with a fresh output revision.

## Reproducing numerical production

All actual numerical commands, executable paths, output destinations,
parent/PID creation-time identities, log paths and terminal statuses are
recorded in OWNED_COMPUTATIONS_FINAL.json. The completed raw logs accompany
the packet. Input and code hashes bind the actual current source/evaluator/
audit graphs; PAYLOAD_BINDINGS.json and the final manifest identify the
supplied bytes.

For a new numerical run, inspect the producer and create a new authorized
workspace/output revision before execution. The actual stages were the six
analytic and operation audits, all six continuous observation grids, the
two serial surface lanes, exact per-band assembly, and exact closed-band
union coverage. Source fit construction is optional because the exact
dyadic candidate functions are supplied directly. Never execute an old
C157 output entry point or overwrite an immutable C158 result.

The full carrying proof bodies are supplied byte-for-byte. Their dated
pending-work statements are historical; the final canonical proof uses
the completed objects and actual margins. Hash equality identifies a proof
body; it does not replace reading its assumptions and mathematical argument.
Independent native review, publication and Goal status belong to the root.


# Main theorem: A158

## statement

# Theorem A158: six-axis far-field separation for the original quartic body

Let
\[
K=\{x\in\mathbb R^3:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\qquad D_\rho=\rho K.
\]
For a bounded obstacle B equal to K or D_rho, let U_B be the unique
exterior sound-soft total field satisfying
\[
(\Delta+k^2)U_B=0\quad\hbox{in }\mathbb R^3\setminus\overline B,
\qquad U_B|_{\partial B}=0,
\qquad U_B(x)=e^{ikd\cdot x}+u_B^s(x),
\]
where u_B^s satisfies the Sommerfeld outgoing radiation condition. Define
the complete complex far field by the normalization
\[
u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta;k,d)+O(r^{-2}),
\qquad\theta\in\mathbb S^2.
\]
Under the explicit arithmetic premises below, the supplied certificates
and analytic proof establish
\[
\boxed{\forall d\in\{\pm e_1,\pm e_2,\pm e_3\},\quad
\forall\,0<\rho<1,\quad\forall\,0<k\le20:\qquad
F_{D_\rho}(\cdot;k,d)\ne F_K(\cdot;k,d).}
\]
The inequality compares the complete complex functions on the entire
observation sphere, for coefficient-one incident plane waves. The endpoint
k=20 is included. No shell resonance, eigenvalue multiplicity or direction
among these six signed axes is removed.

There is also the following pointwise physical consequence. Put
Sigma=boundary K, Omega=K\closure(D_rho), f=U_(D_rho)|Sigma,
g=partial_nu U_K|Sigma, where nu points from K into its exterior, and
DeltaF=F_(D_rho)-F_K. If E is the complete Dirichlet eigenspace
ker(-Delta_Omega^D-k^2) and N(E)={partial_nu e|Sigma:e in E}, then
\[
\operatorname{Im}\int_\Sigma\overline f\,g
=-k\|\Delta F\|_{L^2(\mathbb S^2)}^2<0,
\qquad
\operatorname{dist}_{L^2(\Sigma)}(g,N(E))
\ge\frac{k\|\Delta F\|_{L^2(\mathbb S^2)}^2}{\|f\|_{L^2(\Sigma)}}>0.
\]
These inequalities are asserted for each original parameter and each of
the six experiments; they do not assert a common positive lower bound over
the whole open all-scale domain.

## Arithmetic premises and evidence boundary

The numerical part assumes binary64 round-to-nearest basic arithmetic,
correctly rounded square root, gradual underflow, no overflow, and classical
real dot products permitting arbitrary association or FMA. Integer and
Fraction computations are exact. The explicit polynomial trigonometry,
constant conversion, every changed operation, continuous tails and physical
error are bounded in the supplied proof and certificate objects. No library
sin/cos accuracy premise is used. The carried C157 box retains its stated
arithmetic premises.

The theorem is the mathematical implication from those premises and the
frozen exact certificate data. Sampled least-squares fitting is only how
candidate dyadic coefficients were found; no fitted inverse, condition
number or sampled residual is an additional proof premise. The packet
does not prove conformance of the installed compiler, numerical library or
hardware to the arithmetic premises, and contains no Lean proof. It is a
complete author candidate awaiting root-managed independent review.


## proof

For d=e1, the accepted C155 ratio and low-frequency theorems and its strict necessary collision-energy inequality exclude every parameter outside the stated closed rectangle. Inside it, the exact Cartesian ledger covers every point, including all seams, corners and k=20. The575 analytic carried leaves and6 original C157 leaves have their stated proper exclusions. Each of the other541 leaves has a complete closed-band union; at every parameter in that leaf one of its certified families gives a strictly positive true outer-wall real trace after the complete29G+8T/5 physical error is subtracted. Scaling identifies this trace with the original U_(rho K). As a separate global coverage check, the C155 energy inequality excludes rho>=33/40, and the remaining rectangle maps into[87/8,33/2], contained in the same six closed bands at all its rho values. Thus the new bands together with C155 also give the full e1 implication directly, without requiring the C157 physical-box premise. The original ledger and old theorem scopes remain intact. The full Rellich/uniqueness argument therefore excludes equality of the complete complex far fields everywhere in the original domain for e1. Signed coordinate covariance gives the other five axes with the same coefficient-one incident waves. The full shell Green identities give the negative actual pairing and positive distance for the complete normal-trace image, without excluding any resonance or multiplicity. Thus the entire mathematical A158 target follows under the explicit numerical implementation premises. Independent native acceptance and operational publication/Goal conditions remain root-managed; they are not asserted by this author.


Use AGENTS.md to verify the above proof for the statement.