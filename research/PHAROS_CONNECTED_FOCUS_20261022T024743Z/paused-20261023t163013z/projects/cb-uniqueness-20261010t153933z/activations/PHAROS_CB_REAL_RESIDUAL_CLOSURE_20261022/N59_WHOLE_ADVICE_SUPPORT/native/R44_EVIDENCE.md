# R44 complete bounded-probe evidence — AUTHOR_UNVERIFIED

No fact_submit authorized or performed. The spectral S/P is a candidate; the requested actual deep corridor is unproved. Accepted inputs and exact reading scope are stated below.

===== BEGIN S.md =====

# R44 candidate: the first shell resonance does not remove the torus wall screen

AUTHOR_RESEARCH / UNVERIFIED. This is a geometric and spectral screening
candidate. No fact_submit is authorized. It does not prove deeper continuation
of the original field, a physical corridor, H, or an exact CB pair.

Fix k>0 and d in S², choose orthonormal coordinates with e3=d, and keep the
coefficient-one incident plane p(x)=exp(ik x3). Put

 R0=32/k, a=8/k, rho=sqrt(x1²+x2²),
 S(x)=sqrt((rho-R0)²+x3²), B={S<a}, C_b={S<b}.

For 0<b<a put beta=kb and Omega_b=B\closure(C_b). Let lambda_1(b) be
the first eigenvalue of the FULL three-dimensional Dirichlet Laplacian on
Omega_b. Let lambda_2^ax(b) be its second eigenvalue, counting multiplicity,
on the closed subspace of functions invariant under rotations about e3.
This is the entire axisymmetric subspace, with every meridional mode retained.
Write U_D=p+s_D for the actual complete sound-soft outgoing field of a legal
CB material D. The FF4 convention is s_D(r omega)=exp(ikr)F_D(omega)/(4 pi r)
+O(r^-2). Material normals point into the own exterior.

The candidate assertions are:

1. The following estimates concern actual eigenvalues, not a truncated model:

 k²[pi²/(8-beta)²-1/(4 beta²)-1/2304] <= lambda_1(b)
 <= k²[pi²/(8-beta)²-1/256-1/6400],                         (1)

 lambda_2^ax(b) >=
 k²[pi²/(8-beta)²+1/64-1/(4 beta²)-1/2304].                 (2)

In particular, for beta_0=243/50,

 lambda_1(beta_0/k)<k²<lambda_2^ax(beta_0/k),
 lambda_1(5/k)>k²,
 lambda_2^ax(b)>k² for every beta_0<=kb<8.                 (3)

There is a unique beta_res in (243/50,5) with
lambda_1(beta_res/k)=k². Thus (3) crosses the TRUE first spectral threshold;
it does not merely stop satisfying a lower estimate.

2. For every 243/(50k)<=b<8/k, the two actual complete fields U_B and U_Cb
have different FF4 data for the original plane. This includes b=beta_res/k
and radii for which lambda_1(b)<k². The proof uses the at-most-one-dimensional
axisymmetric k² eigenspace, not full-shell nonresonance.

3. The scope of the corresponding retained-patch consequence is explicit.
Suppose, independently, that the ACTUAL U_B has a single-valued Helmholtz
continuation W through the whole shell and through a neighborhood of the
whole analytic torus Gamma_b=boundary C_b, with W=U_B on G_B. Then, for
the radii in part 2, g_b=W|Gamma_b is not identically zero and cannot vanish
on a nonempty open torus patch. Consequently equal FF4 is impossible for
any legal D with closure D subset closure C_b whose exposed complete wall
contains such a patch on the G_Cb side. This conditional clause does not
construct W. Without the stated continuation, exterior analyticity alone
does not justify analytic continuation of the trace along Gamma_b.

The original cavity is K0=Ball((32/k)e1,z1/k), where z1 is the first positive
zero of spherical j1. All radii above enclose closure K0 with positive margin.
The concrete deeper PROBE TARGET is b_deep=19/(4k), below beta_0/k. At that
radius lambda_1(b_deep)<k² by (1), and the cavity clearance exceeds 1/(28k).
No exclusion or admissibility conclusion at b_deep follows from that inequality.
No continuation to b_deep, source rank, route continuation, or full-wall escape
is claimed. Those are the unresolved parts of R44, recorded separately.

The only native inputs used are be009316fe50f7a8 for the original objects,
cavity and shallow continuation, and edce6d1507222d53 for complete exterior
solvability, original source identities, analyticity and zero-FF uniqueness.
All spectral calculations are internal below. Neither R41 nor N54 is a premise.

===== END S.md =====

===== BEGIN P.md =====

# R44 complete proof attempt for the screening candidate

AUTHOR_RESEARCH / UNVERIFIED. The proof does not establish the requested
deeper continuation. The conditional wall clause keeps that missing premise
visible; the spectral and complete-torus statements do not require it.

## 1. An exact form on the complete shell

Scale x to kx, so the major radius is 32, the outer minor radius is 8 and
the inner minor radius is beta. Set

 rho=32+s cos(theta), z=s sin(theta), beta<s<8,

with both theta and the azimuth phi periodic of period 2pi. For a smooth
Dirichlet test u, first put v=sqrt(rho)u in the meridian (rho,z), then
put w=sqrt(s)v in polar coordinates about (32,0). Integration by parts,
using the zero radial endpoint traces and periodic angular traces, gives

 ||u||²_L2(Omega)= integral |w|² ds dtheta dphi,

 integral_Omega |grad u|²
 = integral [ |w_s|²+s^-2|w_theta|²+rho^-2|w_phi|²
              -(1/(4s²)+1/(4rho²))|w|² ] ds dtheta dphi.     (P1)

For example the first conjugation is
integral rho|u_rho|²=integral(|v_rho|²-|v|²/(4rho²));
the second is integral s|v_s|²=integral(|w_s|²-|w|²/(4s²)).
The z derivative and both angular energies give the remaining terms.
There is no coordinate singularity: s>=beta>0 and rho>=24.
Density extends (P1) to H¹_0. Every azimuthal and meridional mode is present.

The potential V=1/(4s²)+1/(4rho²) satisfies

 1/256+1/6400 <= V <= 1/(4beta²)+1/2304.                  (P2)

The interval Dirichlet inequality in s has constant pi²/(8-beta)².
Dropping only nonnegative angular energies and using the upper bound in
(P2) gives the lower estimate in (1). For the upper estimate use the
admissible test w=sin(pi(s-beta)/(8-beta)), independent of BOTH angles,
and the lower bound in (P2). These are Rayleigh bounds for the actual full
operator. In particular an upper bound strictly below one proves that
the actual first eigenvalue is below one.

For completeness the variational eigenvalues used here are attained and
discrete. The positive derivative terms in (P1), plus an L² term, control
the ordinary H¹ norm on the fixed periodic rectangle, since s<=8 and
rho<=40. Expansion into radial sine and angular Fourier functions shows
that a bounded H¹ set has uniformly small L² tails, hence compact L²
embedding. The closed form with the bounded potential therefore has the
usual discrete variational spectrum; finite-dimensional minimization and
compactness give the Rayleigh/min-max characterizations used below.

## 2. The second axisymmetric eigenvalue retains the complete meridional tail

On the invariant subspace w_phi=0, let T0 be the positive form
integral(|w_s|²+s^-2|w_theta|²). Its lowest comparison function is the
radial first sine, constant in theta. In its L² orthogonal complement,
the theta Fourier mode n=0 has no first radial sine and has energy at
least 4pi²/(8-beta)². Each of the infinitely many modes |n|>=1 has energy
at least pi²/(8-beta)²+n²/64. Orthogonality and Parseval give

 lambda_2(T0)>=min(4pi²/(8-beta)²,
                    pi²/(8-beta)²+1/64)
              =pi²/(8-beta)²+1/64.                       (P3)

The last equality uses 8-beta<8 and 3pi²>1. The negative potential in
(P1) is bounded below by minus the upper bound in (P2). The min-max
principle now gives (2). This estimate is for the infinite-dimensional
axisymmetric operator. It is not an estimate for the second eigenvalue
of the unrestricted three-dimensional operator.

At beta_0=243/50 the thickness is 157/50. The elementary bounds
157/50<pi<22/7 give

 pi²/(157/50)²>1,
 pi²/(157/50)² < (1100/1099)²
                 =1+2199/1207801.

Also beta_0>24/5, so

 1/(4beta_0²)+1/2304 < 26/2304=13/1152 <1/64.

Thus the lower bound in (2) exceeds one. Its right side increases with
beta, so this holds throughout [beta_0,8). For the upper bound in (1),

 2199/1207801 <13/3200=1/256+1/6400,

as follows by the integer comparison 7,036,800<15,701,413. Hence the
first eigenvalue at beta_0 is strictly below one. At beta=5, the lower
bound in (1), with pi>31/10, is greater than
961/900-1/100-1/2304>1.
Multiplication by k² restores the physical eigenvalues.

The first eigenvalue is continuous in beta: the affine radial map from
one interval to a neighboring interval pulls the form and mass to one
rectangle with coefficients converging uniformly and common coercivity
after adding an L² term. The Rayleigh characterization then gives upper
and lower continuity bounds. It is strictly increasing as beta increases.
Indeed domain inclusion gives weak monotonicity. Equality for two nested
shells would make a first minimizing eigenfunction of the smaller shell,
extended by zero, a minimizing eigenfunction of the larger shell. Its weak
Euler equation and interior analyticity make it a Helmholtz eigenfunction
there which vanishes on a nonempty open region, hence vanishes everywhere.
This contradicts its normalization. Analyticity and continuation are the
same interior argument supplied in native edce6d1507222d53, proof section 0.
Continuity, strict monotonicity and the two endpoint signs prove the unique
beta_res asserted in S.

## 3. Actual original-plane complete tori remain separated through the crossing

The original B, C_b and p are invariant under rotations about e3. By the
complete outgoing uniqueness in edce6d1507222d53, their actual fields are
axisymmetric. Suppose their full FF4 data agree. Zero-FF uniqueness gives
U_Cb=U_B on G_B. Since Gamma_B lies strictly inside G_Cb, continuity makes
U_Cb zero on Gamma_B, and the physical boundary condition already makes
it zero on Gamma_b. The restriction to Omega_b is therefore in the full
axisymmetric Dirichlet k² eigenspace.

By (2)–(3) this real eigenspace has dimension at most one. The real and
imaginary parts of U_Cb are consequently real-linearly dependent in the
shell. This includes the zero-dimensional case. Some constant phase chi
therefore makes Im(exp(-i chi)U_Cb) vanish throughout the shell. This is
a real Helmholtz solution on the connected G_Cb, so it vanishes on all
G_Cb by interior continuation. On x=t e3, however,

 Im(exp(-i chi)U_Cb(t e3))=sin(kt-chi)+O(t^-1).

Taking kt-chi=pi/2+2pi n and n tending to infinity contradicts its
vanishing. This proves the nonconditional assertion in S2. No physical
cavity modes have been removed: the assertion here concerns the actual
sealed torus C_b, and the axisymmetry follows from its full problem.

## 4. Exactly where the retained-patch argument uses continuation

Under the independent continuation premise in S3, W is axisymmetric:
its rotated version agrees with it on G_B and hence on the connected
continuation domain. If g_b were identically zero, outgoing uniqueness
would identify W with U_Cb on G_Cb, contradicting the argument in section 3.
Its trace is real analytic on the WHOLE connected analytic Gamma_b because
W is assumed analytic through a neighborhood of that whole surface.
The identity theorem for real analytic functions then forbids vanishing
on any nonempty open patch.

If D is contained in closure C_b and has an exposed toroidal patch J,
G_Cb is a connected subset of G_D containing G_B. Equal FF4 first gives
U_D=W on G_B and then on G_Cb by interior continuation. Taking the trace
from that side at J gives g_b=0 there, a contradiction. This applies to
the entire retained-patch class, not just one selected point or path.

This argument cannot be made unconditional by dropping the W premise.
An outgoing Helmholtz solution with arbitrary smooth Dirichlet data on an
analytic surface is analytic in the OPEN exterior, but the data need not
be real analytic. For an explicit countertest on Gamma_b, let
h(t)=exp(-1/t) for t>0 and h(t)=0 for t<=0, and prescribe
f(theta,phi)=h(cos(theta)-1/2). This is smooth and nonzero near theta=0,
but zero on the open patch cos(theta)<1/2. Native edce supplies the unique
outgoing exterior Dirichlet solution P_b f, analytic in the open exterior
with trace exactly f. Its trace vanishes on that patch without vanishing
globally. It is not the original-plane U_B; it exposes the invalid inference
only, and is not a counterexample to actual deep continuation of U_B.

## 5. The deeper target fits geometrically but is not a continuation result

The accepted cavity bound is pi<z1<3pi/2. At beta_deep=19/4,

 beta_deep-z1 >19/4-33/7=1/28,
 8-beta_deep=13/4>pi,
 lambda_1(b_deep)<k² pi²/(13/4)²<k².

The ball about a point of the core circle of radius z1/k is inside the
distance-b_deep tube with clearance at least (beta_deep-z1)/k. The housing
remains smooth, connected, inside the 40/k ball and separated from B.
This establishes neither W on G_Cb_deep nor a trace zero, a source Gram
margin, existing-route transport, a physical correction or a larger H class.
It fixes a meaningful deep target and prevents calling loss of a lower
bound an escape. The precise unproved continuation step and literature
applicability are in CONTINUATION_CLASS_SCREEN.md.

===== END P.md =====

===== BEGIN CONTINUATION_CLASS_SCREEN.md =====

# R44 continuation and operational-class screen

Status: bounded probe, INCOMPLETE_AT_ACTUAL_DEEP_CONTINUATION.
No new continuation domain, physical family, H instance or accepted theorem.
S/P contains a separate AUTHOR spectral screen; it is not a new predecessor.

## 1. What the existing certificate actually says

Native be009316fe50f7a8, proof section 1, supplies a qualitative complete
inward analytic collar of the actual U_B of width epsilon_B>0. It fixes
delta=min(epsilon_B/4,1/(2k)) and b_initial=8/k-delta. The number epsilon_B
has no certified numerical lower bound. Its existence does not imply
epsilon_B>13/(4k), or even a specified moderately sized fraction of 1/k.
The source norm/complex collar in be009 is built only after this choice.

The current R41/N54 interval has b_z=b_initial-z, with
0<=z<=z_f=(delta+r_V)/2<delta. Here the original fixed closed ball V has
center on Gamma_b_initial, radius r_V<delta and |W|>=m_V>0 there.
Consequently

 w_z=8/k-b_z=delta+z<2delta<=epsilon_B/2,
 w_z<1/k, b_z>7/k.                                      (C1)

Three distinct mechanisms occur:

* Geometry: on b_z<s<8/k the toroidal Jacobian is s(32/k+s cos(theta)).
  Its minimum/maximum ratio is at least 21/40. The full Rayleigh bound is
  lambda_1>= (21/40)pi²/w_z²>k². This holds for ALL shell modes; it concerns
  B\closure C_bz, not the resonant cavity/channel fluid of the actual D.
* Continuation: (C1) lies within the already paid epsilon_B collar, with
  reserve. This is the actual original U_B, not an arbitrary Helmholtz germ
  and not physical fluid for B on its interior side.
* Retained wall: the finite construction leaves an open exposed analytic
  torus patch. Equal far fields would identify U_D with W on G_Cbz, force
  g_z=W|Gamma_bz to vanish on that patch, then on the entire analytic torus.
  The shell bound excludes that. N54 P9 reconstructs this at AUTHOR scope.
  It also treats a small full-wall tube only with BOTH a trace margin and
  access to the correct fluid branch. It proves no numerical master-X floor.

Accepted be009 pays the shallow field and shell ingredients. R41/N54's
whole new class screens remain author arguments; they were read as such.
R44 reproduces the logical use of the ingredients rather than promoting
those author records. The printed range b>7/k is a sufficient geometric
range used there, not a claimed maximal nonresonant range. The whole
epsilon_B collar may be wider, but its usable numerical depth is unknown.

## 2. A concrete deep target and what would count as leaving the screen

Take b_deep=19/(4k), and the proposed full interval
[b_deep,b_initial]. The original K0 fits with clearance greater than 1/(28k).
All housings remain inside |x|<40/k; the master X/Y_plus and the 44/k motion
restriction are unchanged. Their gap to B is at least delta.

This target crosses an ACTUAL spectral barrier: the Rayleigh test in S/P
gives lambda_1(b_deep)<k². In fact lambda_1 already crosses at a unique
beta_res/k between 243/(50k) and 5/k. Thus this choice is stronger than
merely losing the old sufficient lower bound. No root follows.

It also moves the WHOLE housing, and every material contained in it,
off the original V: since S is 1-Lipschitz, for x in V
S(x)>=b_initial-r_V>7/k. For y in closure C_b_deep, S(y)<=19/(4k).
Hence dist(V,closure C_b_deep)>9/(4k). This is a full-material clearance,
not motion of a marked point. It uses the original V, not a thinned witness.

Neither comparison establishes departure from every root-excluded class.
The AUTHOR S/P screen shows why the distinction matters: even AFTER the
true first spectral crossing, the complete sealed tori remain separated
for b>=243/(50k). With independently paid continuation, their retained
open torus patches remain excluded too. At b_deep, no vanishing trace or
usable full-wall class has been established.

The exact operational test has two parts. A new path must carry its whole
wall outside the specified old witness region, with the correct common
fluid access; and its independently declared permitted continuation class
must not be only a union of retained-torus families on which the same
nonzero analytic-trace proof applies. Continuing to smaller parallel tori
does not itself satisfy the second test. A meaningful wider class can
move every obstructing housing patch through ordinary whole-wall motion,
with its own continuation/source budget. No exact root or universally
invariant infinite iteration is demanded before a finite component or
first H; the issue is not to declare an already excluded operational class
to be the complete permitted class.

## 3. The actual field extension that is missing

A concrete sufficient DOMAIN INPUT for reconsideration would be a
single-valued solution W of (Delta+k²)W=0 on

 G_C_(b_deep-1/(100k)),                                  (C2)

equal to U_B on G_B, with finite fixed-order bounds on a common neighborhood
of every Gamma_b, b in [b_deep,b_initial]. The extra 1/(100k) is a specified
positive common wall reserve; it remains below the printed cavity margin.
Any equivalent connected common domain covering the whole corridor and
the necessary neighborhoods would work. This is an unproved requested
input, not a theorem obtained by assuming the desired conclusion.

The boundary jet must be the actual one:

 W|Gamma_B=0, partial_nu W|Gamma_B=q_B,
 q_B=partial_nu p-Lambda_B(p|Gamma_B).                    (C3)

Native edce6d1507222d53 gives the exact complete representation
U_B=p-S_B q_B in G_B and S_B q_B=p in B. Thus simply evaluating that SAME
real-surface layer inside B gives ZERO, with the conormal jump at Gamma_B;
it is not the analytic continuation. The missing cancellation/continuation
cannot be supplied by an arbitrary density, a finite truncation, or a
formal Taylor series at one wall point.

No actual interior singularity of this original U_B was located. The
negative assessment is failure to obtain (C2), not a claim it is false.

## 4. The exact representation and reflection attempts

Weston 1958/1960 supplies ring-radiating Helmholtz wave-function machinery.
The retrieved introduction and conclusion distinguish completeness from
the nonorthogonal boundary matching problem. The full Weston PDFs were
not accessible in this session, so no unread convergence result is being
ruled out or invoked. A proposed expansion still needs actual coefficients
linked to (C3), and convergence of the WHOLE matched series and derivatives
through (C2). Individual basis singularities do not locate the singularities
of that sum. The focal ring for B has radius 8sqrt(15)/k; constant toroidal
coordinate leaves keep major²-minus-minor² fixed. The C_b here keep major
radius 32/k fixed, so they are not that confocal coordinate family.

The KIT 2023 skeleton construction is an exterior representation. Its
branch condition is |x-center|>|source-center| for each surface source.
Placing centers on the core circle of this torus gives source distance
8/k, whereas a point on a deeper parallel housing can have distance b<8/k.
The construction therefore does not certify this interior corridor. It
does not claim the physical field's singularities all lie on the skeleton.

There is a more focused possible route, but it was not completed. Write
the actual axisymmetric field in dimensionless meridian variables as u.
With v=sqrt(rho)u, X=rho-32, Y=z, the exact reduced equation is

 v_XX+v_YY+[1+1/(4(32+X)²)]v=0, X²+Y²>64.              (C4)

This is NOT the two-dimensional constant-coefficient Helmholtz equation.
In characteristic variables zeta=X+iY, eta=X-iY its lower coefficient is
1/4+1/[4(64+zeta+eta)²], and the circle Schwarz map is 64/zeta.

Savina's arXiv:1009.1262v1, Theorem 3.1 and proof sections 4.2/4.4, provides
a nonlocal reflection formula using Riemann and reflected Cauchy–Goursat
kernels. Lemma 4.1 proves local convergence; the later proof discusses its
continuation in the large through those kernels. It must be applied on the
actual common complex coefficient/kernel domain, including their branches.
One cannot omit its integral term or replace (C4) with the planar equation.

For a very concrete next calculation, the inversion-invariant meridian
annulus 32/7<s<14 covers b_deep and an exterior annulus 8<s<14 already in
the physical domain. Its complex product |zeta|,|eta|<14 misses the pole
64+zeta+eta=0. This is useful geometry, NOT a global kernel estimate.
What has not been proved is solvability and finite bounds for the reflected
kernels on a common covering of the needed characteristic integration
domains, followed by single-valued gluing around the entire circle and
identification with the original q_B germ. Local Cauchy convergence does
not supply that step. The published planar circle/ellipse calculation of
Lin–Hu does not include the variable coefficient in (C4).

This focused global-kernel input, or a complete matched-series certificate
for (C2), is the ONE new analytic input that would justify reopening the
domain question. A larger formal Cauchy series alone would not.

## 5. What accepted428 would require AFTER that input

If (C2) were established, use the actual trace g_b=W|Gamma_b and the exact
identity W=U_Cb+P_b g_b on G_Cb. Keep the complete three profiles
f_b=(Re g_b,Im g_b,cos(phi)), columns H_b^0=P_b f_b, their ordinary far fields
F_b^0, original load ell_b=4pi F_b^0(-d), and full Gram G_b^0=(F_b^0)*F_b^0.
For c0=(1,i,0)^t, the shell flux gives

 Im(c0*ell_b)+k c0*G_b^0 c0=0.                           (C5)

This identity does not give a positive full Gram. In the shallow range the
first two profiles are independent by shell nonresonance. Across spectral
thresholds, nonzero g_b alone does not prove independence of Re g_b and
Im g_b; that actual-source issue must be checked. No third column is dropped.
For any finite real-row approximation H, retain F, ell=4pi F(-d), G=F*F,
the passive scalar rho_pass=-Im(c0*ell)/(k c0*G c0), the full real symmetric
A compatibility, and all three finite-h coefficients. Their smoothness and
positive common Gram must be supplied before invoking accepted428.

The compact smooth housing geometry alone would give finite sealed-exterior
kernel/conormal bounds in the fixed master observer. But actual real rows,
entry directions, every normal-ended route, a common protected control patch,
clearances, actual lengths/circular radii/rounding, same-start equality and
source/controller budgets over the WHOLE deep interval are not supplied
by the shallow N54 object or by (C2) alone. They remain separate inputs.

Only after these inputs and a fixed positive physical tolerance have been
fixed can fact428d11a65fe08077 supply E_plus(h)->0 and a joint INITIAL positive
h. Its one-path scope is sufficient for a single chosen smooth corridor;
no rectangle theorem is demanded. It does not certify an arbitrary old h,
an h-dependent shrinking allowance, the whole permitted class, first H or
an exact root. No copy of N54's row construction is claimed here.

## 6. Bounded decision

The task's requested NEW useful actual domain/geometry corridor has not
been certified. Existing paid explicit short intervals remain in the old
excluded retained-patch class. The deep target is geometrically feasible
and genuinely beyond the first spectral threshold, but actual continuation
and the wider operational class remain unpaid. The AUTHOR spectral screen
demonstrates that crossing that threshold alone would still not settle the
class issue. Stop this bounded probe; do not refine shallow Taylor constants,
repeat the accepted transfer theorem, or assert all fixed-B routes impossible.

===== END CONTINUATION_CLASS_SCREEN.md =====

===== BEGIN SOURCE_READ_LEDGER.md =====

# Exact reading and source ledger — R44

This records reading, not mathematical acceptance. No new external theorem
is a black-box premise of the candidate S/P, and no native gate is authorized.

## Steering and native sources

Read TASK.md first; current GUIDANCE lines 1–48 and the do-not-cite section
370–405; the pinned PHAROS_LONG_TERM_TASK, with task 3.2/3.3/4.1 explicitly
reopened; complete current master INTERFACE and MIGRATION_INTERFACE.
Snapshots are in sources/; the GUIDANCE snapshot is only the current first
48 lines, not a claim to have re-read every historical direction. The initial
large GUIDANCE display was truncated; the controlling sections were then read
in bounded calls. No historical pause was substituted for the current probe.

Fresh native fact_get(with_proof=true) fetched and saved:

* be009316fe50f7a8: full statement; proof section 1 through section 3's
  geometric setup. Read the actual epsilon_B construction, full thin-shell
  bound, independent source phases, real positive three-column Gram, original
  load/passivity, cavity fit. Historical AUTHOR text remains inside accepted
  payloads; native membership controls their status.
* affc6ad13adab66d: full statement, including literal tau=0 objects, actual
  original source/full Gram/passive scalar, full-field norms and restricted
  finite-endpoint floor. Its complete proof was fetched but not re-read in
  this probe. It supplies no deep continuation or enlarged class.
* 428d11a65fe08077: full statement; proof section 6 through equation (6.6),
  and section 8's joint initial selection/same-start conditions. The earlier
  R43 report was read. No repeat proof or new verification of this accepted
  one-parameter transfer was attempted.
* edce6d1507222d53: statement part 1 and relevant exterior definitions;
  proof sections 0–2 through the complete original source representation.
  Its regularity, interior analyticity, zero-FF uniqueness and actual
  q_B/source identities are the only scopes used here.

Native S/P snapshots were produced from the tool's actual returned strings,
with a documentary terminal newline. No truth-store file was written.

## Author awareness

Read own R41 S and proof P1/P5, plus current local notes/events. R41 remains
AUTHOR. Retrieved full GM29a7122d864d2c79, main's whole-review receipt; this
is advice, not a predecessor. No private helper file was accessed.

Retrieved entire current N54 GM54b099e08d71a8d4 into sources/. Read its P1,
P9, R42_MATCHING and RESULT in full, plus the source/class references found
by targeted section search. No claim of reading its entire P2–P8. N54 remains
AUTHOR_UNVERIFIED; its reference to R42 as unverified is historical within
its frozen payload. Current native428 is accepted. N54 supplies only the
short interval and one independently chosen smooth arc; no controller
rectangle extension was requested gratuitously.

Targeted fact_search covered thin toroidal shells, continuation, retained
housing, full source representations and the transformed radial potential.
No duplicate verified deep-corridor or spectral-crossing result was returned.
Targeted gm_search recalled the old N36 collar and N24 toroidal eigenspace
attempts, shared reflection-literature awareness, N54 and R41 class screens.
They were not used as accepted mathematical premises.

## Primary literature: exact scope read

1. V. H. Weston, *Toroidal wave functions*, Quarterly of Applied Mathematics
   16 (1958), 237–257, DOI https://doi.org/10.1090/qam/104001.
   AMS publisher abstract/bibliography read. It describes a complete family
   of ring-radiating solutions. Full PDF retrieval failed (403); no full
   proof/convergence reading is claimed. This is a representation lead,
   not a certificate for the actual boundary-matched field.

2. V. H. Weston, *On Toroidal Wave Functions*, Journal of Mathematics and
   Physics 39 (1960), 64–71, DOI https://doi.org/10.1002/sapm196039164.
   University repository record:
   https://deepblue.lib.umich.edu/handle/2027.42/113750 .
   Search retrieved exact PDF text from p.64 (introduction, coordinates)
   and p.71 (conclusion, matching limitation), which were read. Attempts
   to open/download the complete public PDF failed with 403/cache errors.
   No statement about all unread sections or absence of a stronger theorem
   is made. Individual ring-wave formulas and completeness do not by
   themselves give the matched infinite-series bounds needed here.

3. Tatiana Savina, *On non-local reflection for elliptic equations of the
   second order in R² (the Dirichlet condition)*, arXiv:1009.1262v1,
   https://arxiv.org/abs/1009.1262 . Current arXiv page shows only v1,
   submitted 7 September 2010. Publication is Trans. AMS 364 (2012),
   2443–2460; this probe reads the explicitly pinned arXiv version, not a
   separately checked journal revision.
   Shared exact PDF/text: ../../literature/papers/1009.1262v1.pdf/.txt.
   Read pp.1–14 (definitions, Theorem 3.1, reflected-kernel construction and
   Lemma 4.1 proof), and pp.18–21 (global-kernel discussion, equation (4.37),
   coefficient restrictions). Not the entire paper. The full nonlocal term
   is essential. Applicability to the torus requires the variable-coefficient
   reduction and global characteristic-domain/branch checks in the screen.
   A concurrently requested local PDF download duplicated the shared copy;
   SHA256 agrees exactly. No duplicate text extraction was run.

4. Wangxin Lin and Guanghui Hu, *Singularities of the analytical continuation
   of time-harmonic scattering by sound-soft ellipses*, undated 16-page
   author-hosted manuscript, retrieved 2026-10-23 from
   https://my.nankai.edu.cn/_upload/article/files/b7/86/e529188948769fd00179fc2a96be/5662b29d-9cee-4215-8db2-9460a16dcb16.pdf .
   Saved downloads/Helmholtz_Singularities_Nankai.pdf/.txt; text extracted
   once. Read introduction/definitions, pp.7–9 (Lemma 3.1, remarks and
   Theorem 4.1 statement), and conclusion/reference list. No full proof
   reading of the ellipse singularity theorem is claimed. Its equation is
   planar constant-coefficient Helmholtz and its incident field a point
   source. It does not apply directly to the axial torus equation or prove
   a singularity of this original unit-plane field.

5. A. G. Lamprianidis, C. Rockstuhl, I. Fernandez-Corbaton,
   *Transcending the Rayleigh Hypothesis with multipolar sources distributed
   across the topological skeleton of a scatterer*, JQSRT 296 (2023),
   108455, DOI https://doi.org/10.1016/j.jqsrt.2022.108455.
   Publisher version downloaded from the authors' institutional repository:
   https://publikationen.bibliothek.kit.edu/1000154194/149922694 .
   Saved downloads/Lamprianidis_Rockstuhl_FernandezCorbaton_2023.pdf/.txt;
   text extracted once. Read sections 2.2–2.3, pp.3–6, including equations
   (3)–(6) and their branch-of-kernel argument. This is an electromagnetic
   exterior representation; its support/branch argument was examined as a
   mechanism, not imported as a scalar deep-continuation theorem. Its
   exterior convergence condition fails to certify the inward target.

6. David Colton, *A reflection principle for solutions to the Helmholtz
   equation and an application to the inverse scattering problem*, Glasgow
   Math. J.18 (1977), 125–130, DOI
   https://doi.org/10.1017/S0017089500003165 .
   Shared exact text/PDF, Colton_1977_Helmholtz_reflection. Read pp.125–127
   through its spherical transmutation setup. The spherical boundary and
   starlike radial construction were checked; no torus transfer is asserted.

The Argatov–Sabina 2008 *Acoustic diffraction by a thin soft torus* publisher
abstract was a search-only lead: formal matched asymptotics, not a full exact
continuation certificate. No full reading or use is claimed. Other search
hits (Laplace harmonics, low-frequency rigid tori, unrelated toroidal waves)
were rejected at the scope screen and not relied on.

## Search discipline and limitations

Matlas was tried first, twice for toroidal continuation/complete expansions,
then for ring-wave and general reflection statements. It returned irrelevant
CR/geometry examples and unrelated PDE results, plus the already known
Morrey-style analytic-boundary theorem; no service outage was reported.
It did not ground Weston or Savina. Public primary web search was then used
for those exact sources, continuation singularities and reflection kernels.
No absence-of-literature claim follows from these results or access errors.
Only publicly stated mathematical queries were sent; no private draft was
uploaded. No external lemma is invoked in S/P, hence there is no structured
external_refs submission in this no-gate round.

SHA256 source bindings are in LITERATURE_SHA256SUMS. The cited reading
intervals above, rather than a downloaded filename alone, are the reading
claim. The R44 decision is based on the exact unproved actual-field step,
not on treating inaccessible primary text as negative evidence.

===== END SOURCE_READ_LEDGER.md =====

===== BEGIN RESULT.md =====

# R44 result

Status: PARTIAL_SCREEN_NO_CERTIFIED_DEEP_CORRIDOR.
No fact_submit, new accepted fact, H instance, physical deep migration,
actual singularity certificate, or exact CB pair.

The concrete deep target is C_b with b=19/(4k), keeping the original
32/k–8/k B, original unit plane, and original K0. The cavity clearance
is greater than 1/(28k); the whole target housing is more than 9/(4k)
from the original fixed nonzero ball V. A full-shell Rayleigh test puts
the ACTUAL lambda_1(B\closure C_b) below k². This is a genuine change
of the spectral sign, not mere failure of a sufficient estimate.

The deeper domain of the ACTUAL U_B has not been certified. The current
accepted continuation remains qualitative epsilon_B; it gives no lower
bound reaching depth 13/(4k). Evaluating the original q_B layer on the
inside gives the zero extension, not W. Neither a ring-wave basis nor
an exterior skeleton representation supplies the missing continuation.

The new S/P is an AUTHOR spectral screening candidate. It derives the
complete transformed toroidal quadratic form and proves a second
axisymmetric eigenvalue bound with the entire meridional tail. It places
the true first spectral crossing between b=243/(50k) and b=5/k, yet excludes
equal original-plane FF4 for the complete sealed tori for all b>=243/(50k).
With separately certified W, the retained analytic-patch exclusion also
continues through that crossing. This is not an unconditional deeper
retained-patch theorem: that would silently assume analytic whole-wall
traces beyond the known W domain. The proof and report keep this distinction.

The focused literature lead is Savina's general nonlocal reflection formula
applied to the exact meridian equation
Delta v+[1+1/(4rho²)]v=0, not planar constant-coefficient Helmholtz.
The inversion-stable annulus 32/7<s<14 avoids the coefficient pole in
the corresponding complex product and covers the target. Global reflected
kernel solvability, bounds, branches and whole-circle gluing remain unproved.
No actual singularity preventing that extension was found.

Current R41/N54 short intervals remain in the old retained-torus class.
Even a paid deep parallel segment must be compared with the full declared
operational class; whole escape from the old V and loss of shell coercivity
are each insufficient. This does not require an exact root or infinite
invariance before a first H step, and does not exclude all fixed-B strategies.

Accepted428d11a65fe08077 remains the complete given-path physical transfer.
After an actual deep domain, actual g_b/source/full Gram and passive load,
real rows/entries/routes, all three modes/six controls, geometry and fixed
positive source tolerances are supplied, it can consume one smooth path
at one joint INITIAL positive h. None of these deep data are inferred from
the current shallow N54 object. No rectangle extension is demanded.

Route worth continuing: UNCERTAIN.
Do not continue with another shallow parallel-housing example or Taylor
refinement. One sharply specified global reflection-kernel certificate for
the original U_B on G_C_(19/(4k)-1/(100k)), or an equivalent all-mode actual
series certificate, would justify reopening the domain question. A wider
full-wall class/handoff would then still have to be supplied. This bounded
probe returns now without an automatic successor or a gate.

Artifacts: S.md, P.md, CONTINUATION_CLASS_SCREEN.md, SOURCE_READ_LEDGER.md,
SELF_AUDIT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd, native GM receipts
and the required timestamped natural report. R42/R43 bytes were preserved.

===== END RESULT.md =====

===== BEGIN SELF_AUDIT.md =====

# R44 scope and proof audit

* Original k,d, coefficient-one p, B and K0 are fixed. No moving-B field,
  free source, extra cavity, extra mode or controller rectangle is used.
* The spectral form contains both complete angular variables. The full
  first eigenvalue bounds apply before any symmetry reduction. The second
  bound is explicitly axisymmetric; it is used only after actual axial
  field symmetry is justified. All meridional Fourier modes are included.
* The upper Rayleigh test, not loss of a lower bound, proves lambda_1<k².
  The spectral crossing is not interpreted as controllability or a root.
* The sealed-torus FF4 exclusion requires no deep continuation. The broader
  retained-patch implication DOES require W analytic through the whole
  torus. An attempted omission of that premise was rejected during the
  audit and is not in the final candidate.
* A smooth nonanalytic trace on an analytic surface is a countertest to
  that omitted-premise inference. It does not refute the actual U_B claim.
* Actual q_B is retained. The original real-surface layer is zero inside
  B by native edce; it is not used as W. A formal Cauchy series or numerical
  truncation never enters the claimed domain.
* R41 and N54 are awareness only. Current N54 is source/geometry AUTHOR;
  native428 is accepted but conditional on one supplied complete path.
* The SOURCE_READ_LEDGER separates fetched, excerpt-read and proof-read
  sources. Weston full-PDF access failures are recorded, not hidden.
  Savina's global discussion was read; its complex-domain application to
  the rational meridian coefficient remains a specific unproved step.
* No actual continuation/singularity conclusion has been promoted. No
  positive common deep Gram, source corridor, same-start route family,
  physical error budget, first H, infinite iteration or exact pair is claimed.
* All new candidate arguments remain in one S/P. No easy algebraic fragment
  was submitted as a fact. The no-gate instruction overrides usual promotion.
* No mathematical computation, bare Python, pharos compute, actor, Goal,
  model/account operation, protected edit, other-worker private-memory read,
  or outward messaging occurred. Public mathematical retrieval and shared
  GM publication were within scope. No automatic successor was begun.

===== END SELF_AUDIT.md =====

