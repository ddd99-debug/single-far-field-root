# Independent adoption audit — worker max2

Status: COMPLETE INDEPENDENT ADOPTION AS ONE UNVERIFIED PROOF ATTEMPT.
No native verification is authorized or performed in this round. This
assessment does not create a fact, and none of the new internal estimates
is available as a verified predecessor. The complete frozen theorem and
proof are adopted without a mathematical edit.

## A. What has been adopted

The full statement in the embedded manuscript is retained. In particular,
epsilon=1/1000 and the already chosen 0<delta<=epsilon/40000 are fixed,
as are the original k,d, coefficient-one incident plane, and ONE entire
459d root sequence. Let N=K^(1/3), L=K/k, R=1+epsilon,
m_delta=1+96delta, r_b=1+2epsilon/3, and lambda be the stated Airy
constant. The same definitions
t_p=lambda R^(-2/3), T_g=lambda r_b^(-2/3),
T_delta=lambda m_delta^(-2/3), and T_hi=(T_g+T_delta)/2 are used.

The adopted assertion has ONE t_lo, c_*>0 and K_0 such that

    0<t_lo<t_p<T_g<T_hi<T_delta<lambda,
    P_+(tN/L,a)-P_-(tN/L,a)>=c_* k^2 L N^(-4) I_2

simultaneously for all selected K>=K_0, all t in [t_lo,T_hi],
and all unit directions a, including arbitrary a=a(K,t).
The lower endpoint is genuinely below the outer pole; the upper endpoint
is the prescribed midpoint, not a reduced interval. Neither a fixed-Z
restriction nor a sequence selected separately for different parameters
has been substituted.

The fixed PROBLEM remains the general smooth connected planar
single-plane-wave uniqueness problem. This auxiliary comparison concerns
independently solved actual fields. It does not assume or prove equality
of their complete far fields.

## B. Independent reconstruction of the carrying argument

### B1. Physical normalization and exact geometry

For u_j(y)=U_j(Ly), the rescaled wave number is K=kL and

    K^(-1)partial_nu u_j=(L/K)q_j=q_j/k=w_j.

Consequently the accepted current norms and the physical matrices use
the same actual source. Positive physical arclength is L ds_Y, and
Q(q_j)=k W_j, so the conversion of every pressure estimate is exactly
k^2 L. The material-to-exterior normal is n(theta), including in the
lower, oppositely oriented glancing coordinate.

The small-delta range is strictly inside 459d's allowed range.
The actual similarities eventually belong to the two-reference family,
with scale in [1/2,2], arbitrary rotations, and zero translation.
No uniformity over a changing general shape class is needed.

I checked the threshold order directly: 96delta<=96epsilon/40000
<2epsilon/3<epsilon implies 1<m_delta<r_b<R. Strict decrease of
x^(-2/3) gives the required chain. Thus both margins
Delta=T_delta-T_hi and lambda-T_hi are fixed strictly positive numbers.

Differentiating the actual inner support yields exactly

    rho_(K,-)(theta)
      =1+delta[5sin(2theta+2psi_K)
                 -28sin(4theta+4psi_K)-63sin(6theta+6psi_K)]
      <=1+96delta.

There is no inner scale factor. On each of the two shadow paths,
lambda integral rho^(-2/3)ds_Y is at least T_delta times that
path's length. Taking the minimum after applying this to BOTH paths
gives Gamma_->=T_delta ell_-. No equality between the path minimizing
action and the path minimizing length is assumed.

The inequalities h>=1 and |p|<=16/3 give the support gap epsilon/2
after the uniform O(E) perturbations are paid. For h>=1, write
h-1=C^4[89/24-(81/40)C^2]; the bracket is positive for |C|<=1.
The inner bound follows by summing the three coefficient moduli.
From the support point with normal a, integration of -rho sin v
over either shorter normal-angle path gives

    rho_*(1-a.n)<=H_K(a)-a.Y<=rho^*(1-a.n).

This controls the entire negative-normal wall, not only a local cap.
The reference number T_g is used only in the displayed threshold
definitions. No unaccepted global action geometry is a premise.

### B2. The entire inner matrix, with no surviving K loss

Fix J=[a_*,T_hi], a_*=t_p/2, and the stated kappa>0.
For c=a.d>=kappa set s=|a.e|, q=Ns,
d_N=N^(-4)(1+q), and M_- equal to the larger of the two ACTUAL
incident-tangency projections. The positive semidefinite absolute
inner matrix is bounded by its trace.

Near either illuminated tangency, the projection derivative into
illumination is rho(-c cos v +/- s sin v). On v<=kappa/4 it is
at most -rho_*kappa/2. The current bound is C(v+N^(-1));
the signed-factor modulus is at most s+v. With u=Nv the integral is

    <=C exp(2tN M_-) N^(-4)
       integral_0^infinity (q+u)(1+u)^2 exp(-a_*rho_*kappa u)du
    <=C exp(2tN M_-) d_N.

The remaining illuminated arc has no interior projection maximum:
the unique maximum n=a is in shadow, while n=-a is a minimum.
Its two truncated endpoints already lie a fixed distance below M_-.
The complete-wall norm therefore pays this whole remainder
exponentially, uniformly even when c=kappa.

For every shadow point follow the shorter arclength path. Since |a|=1,

    a.Y_-<=M_-+ell_-,
    Gamma_- -t(a.Y_--M_-)>=(T_delta-T_hi)ell_-.

This argument keeps the actual endpoint normalization and never
replaces it by a reference endpoint plus a growing angular loss.
On ell_->D log K/N, accepted209(A) gives, after division by the
desired exp(2tN M_-)d_N,

    <=C K^(P+4/3-2Delta D).

The fixed choice 2Delta D>P+4/3+2 makes this at most C K^(-2).
The entire actual current, including both propagation paths and their
interference, occurs in this estimate. The logarithmic improvement
in 209 is not needed.

On the complementary two charts u<=D'log K, D' is fixed first.
Only then is a sufficiently high finite expansion order chosen.
Accepted4a Section 2.4 supplies additive bounds on a compact initial
part and a relative bound on the nonzero first-pole part. Its radius
is r_-=1, so beta b_1=lambda. Consequently N|w_-|<=C on the initial
part and <=C exp(-lambda u) on the rest, including all higher terms
and the additive remainder.

For all forward directions the projection exponent relative to the
actual endpoint is t c u+O(Eu+u^2/N). The error tends uniformly to zero
on the fixed logarithmic width. The remaining trace is bounded by

    C exp(2tN M_-) d_N
        [1+integral_(u_0)^infinity
                   (1+u)exp(-2(lambda-T_hi)u)du].

The integral is finite. Thus equation (17) has a constant C_I independent
of a,t,K and of every later Z,U,t_lo. All wall pieces have been covered.
The polynomial cost in 209 has already been absorbed here; it is not
hidden in C_I.

### B3. The whole negative outer wall

For any direction, parameterize the complete half-wall a.n<0 by
v in (0,pi), starting where its tangent is -a. Then

    a.n=-sin v,     partial_v(a.Y_+)=-rho_(K,+)cos v.

Its only interior critical point is a minimum. Therefore B_+ is
the larger of its two endpoint projections. On each end quarter,
the drop is at least rho_*sin v>=(2rho_*/pi)v in the inward distance.
Every point in the middle half is below B_+-rho_*/sqrt(2).

At an endpoint, |d.n|=s. At distance v, |d.n|<=s+v.
The GLOBAL algebraic actual-source estimate, on illumination and shadow
alike, gives |w_+|<=C(s+v+N^(-1)). Since sin v<=v, the normalized
endpoint trace is bounded by

    C integral_0^(pi/4) exp(-c_0Nv)v(s+v+N^(-1))^2dv
    <=C N^(-4) integral_0^infinity
                       exp(-c_0u)u(q+u+1)^2du.

The last integral equals

    (q+1)^2/c_0^2+4(q+1)/c_0^3+6/c_0^4.

This is bounded by a fixed constant times (1+q)^2.
The full middle trace is exponentially small by the complete-wall norm.
Hence (23) bounds the entire negative matrix with exactly
exp(2tN B_+)N^(-4)(1+q)^2. This argument does not appeal to an infinite
outer Airy profile above its convergence threshold.

At a.n=0, cos^2(theta)=s^2 and |sin(theta)|=|c|.
The support contribution H(a.n) vanishes there. Direct differentiation
gives

    |epsilon h'|
      =epsilon s^3|c|[89/6-(243/20)s^2]
      <=(89/6)epsilon s^3|c|.

The bracket's minimum on [0,1] is positive. The actual support derivative
differs uniformly by O(E), giving (25). These computations justify both
the negative-wall power of N and its required height bound.

### B4. Favored signed patch, both actual endpoints, and all growing z

For a.e with sign h_f, use the fixed outer shadow strip 1<=u<=2.
There a.n=c sin(u/N)+s cos(u/N)>=(kappa/2)(s+N^(-1)).
The factor is positive BEFORE applying the unsigned accepted459d Gram.
Multiplying that N^(-3) bound yields precisely
g_F exp(2tN b_(+,f))d_N I_2.

I checked the endpoint comparison with the maximum of BOTH inner heights.
The favored outer-minus-inner vertical separation is epsilon+O(E),
and its longitudinal error is O(E^2). The unfavored inner height minus
the favored one is at most

    -s(2+O(E))+C E^2.

Therefore reversal is allowed, but costs only C E^2. This gives

    b_(+,f)-M_->=(epsilon-CE)s-CE^2,
    b_(+,f)>=Rs-CsE-CE^3.

When |z|=tNs>=1, s>=1/(T_hi N). Thus E^2/s<=T_hi N E^2
and E/s<=T_hi N E both vanish uniformly. Since
R-(89/6)epsilon>1/2, one threshold gives both height gaps (30).
Also exp(2tN b_(+,f))>=1/2 uniformly, even if s=0.

The valid matrix subtraction is retained positive outer pressure,
minus the ENTIRE negative outer matrix, minus the ENTIRE absolute
inner matrix. After division by exp(2tN b_(+,f))d_N the adverse terms are

    C_I exp(-epsilon|z|)
      +C_bad(1+|z|/a_*)exp(-|z|).

The extra (1+q) from the negative wall has been retained, with
q=|z|/t<=|z|/a_*. No K power remains. The same fixed Z can therefore
handle every |z|>=Z, including log log K or any slower divergent
sequence. It also handles fixed nonzero forward angles. A separate
logarithmic-angular transition estimate is not being assumed.

### B5. Bounded z, the original complex square, and the finite pole strip

Once that Z is fixed, (17) and (23) yield C_Z on the ENTIRE interval J.
Here 2tN M_-<=2Z+1, q<=Z/a_*, and 2tN B_+<=1 uniformly
for |z|<=Z. The last estimate follows from s<=Z/(a_*N):
the support term multiplied by N is O_Z(N^(-2)), and NE tends to zero.
No adverse constant depends on U or the later choice of t_lo.

The accepted pole coefficient is
c_R=1/[b_R^2 Ai'(-a_1)^2]>0, with t_p R=beta b_R.
Choose u_0 as stated so that both signed normal factors are positive
on the retained strips. For any fixed finite U, both strips satisfy

    N(a.n)->u +/- z/t,
    tN a.Y_+ ->tR u +/- Rz,
    ds_Y ->R du/N.

The plus and minus signs refer to the upper and lower tangency; both
arclength measures are positive. They are disjoint at sufficiently
large K, because U is fixed. All actual endpoint errors are included:
N E^3 tends to zero longitudinally and the transverse errors are O(E).

For each strip separately, the scaled complex-square amplitude is

    chi_U exp(2tN a.Y_+) [N(a.n)] [NV_+]^2 rho_(K,+).

Its amplitude and first u derivative are bounded on fixed supports.
The ORIGINAL phase is 2K d.Y_+, whose first u derivative has modulus
at least cN^2 and whose second derivative is O(N).
Integration by parts therefore gives O(N^(-2)) uniformly.
No derivative in K or in the selected roots is used. No phase relation
between the two strips or between the two obstacles is imposed.

Halving the sum of their trace limits gives exactly

    R integral chi_U exp(2tRu)
        [u cosh(2Rz)+(z/t)sinh(2Rz)]|A_R(u)|^2du.

This checks the factor R and the signed z/t term. The eigenvalue formula
(tr B-|chi(B)|)/2 proves the full matrix limit, not merely a trace limit.

Since cosh(2Rz)>=1 and z sinh(2Rz)>=0, the minimum is bounded below
by the z=0 integral. At t_p it is at least
(Rc_R/4)[U^2-(u_0+1)^2], which tends to infinity through FINITE
cutoffs. Choose U to dominate 2(C_Z+2), then set
h_Z=min(t_p/4,log(2)/(2R(U+1))) and t_lo=t_p-h_Z.
The attenuation on the whole cutoff is at most a factor two.
This proves the required lower bound uniformly from t_lo to T_hi.
The final finite matrix error costs at most one, leaving (39) after
both entire adverse matrices are subtracted.

The order is C_Z, then U, then t_lo, then K. Large finite constants,
including a potentially very large U, introduce no circular limit.
No infinite profile is evaluated at or above the pole.

### B6. Transverse directions and the backward endpoint a=-d

When |c|<=kappa, s>=sqrt(1-kappa^2).
Because R kappa^2<=2epsilon/256 and
(16/3)delta<=epsilon/7500, the favored actual outer tangency
exceeds the ENTIRE inner support by at least epsilon/2 for large K.
It exceeds the whole negative-outer height by at least 1/2.
The same fixed glancing cutoff has a.n>=1/2, even for c<0 in this
sector. Its accepted two-phase Gram has scale N^(-3). Both adverse
matrices are exponentially smaller by the complete-wall norm.
This proves (42) uniformly across c=0 and at both closed boundaries.

For c<=-kappa, the two fixed-offset normals R_(+beta_0)a and
R_(-beta_0)a have tangent projections differing by magnitude
2|c|sin(beta_0). At least one has |d.T|>=kappa sin(beta_0).
The fixed width w_0 retains this derivative with a fixed positive
margin, along with d.n<=-kappa/2, a.n>=1/2 and height loss <=r_0.
The better-offset selection can jump with a; no a derivative is
ever taken, and both translated cutoffs have the same spatial bounds.

On this unweighted patch, the actual GO modulus gives a positive
trace bound. Its original complex square has leading amplitude
-4(d.n)^2 times exp(2iK d.Y_+). The phase derivative is bounded
away from zero by a fixed multiple of K. The leading integral is
O(K^(-1)) by integration by parts; the actual GO error is integrated
in modulus as O(K^(-1)), without differentiating that error.
Thus the patch has a uniformly positive two-real-phase Gram.
Only afterwards is its pressure weight bounded below pointwise.

The complete inner support and the complete negative outer support
are separated from the retained patch by the fixed gaps g-r_0>0
and rho_*-r_0>0. The full norms pay both adverse matrices uniformly.
At a=-d the support point itself is stationary, but the chosen offset
is not. Consequently (46) genuinely includes that direction.

### B7. One uniform threshold and every angular overlap

The geometry, sequence and J are fixed first. The inner margin fixes
D,D' and the finite source order, and hence C_I. The negative-wall
calculation fixes C_bad. The fixed signed glancing patch fixes g_F.
These constants fix Z, which fixes C_Z,u_0,U,chi_U and then t_lo.
The transverse and backward constants are fixed independently of K.

Each estimate is already uniform on its closed parameter set before
the thresholds are combined. Taking their finite maximum discards
only a prefix of the SAME sequence. The forward decomposition
|z|<=Z and |z|>=Z overlaps at equality. The transverse sector overlaps
the forward and backward sectors at c=+/-kappa. Bounded forward z
is represented exactly by the positive square root in a(t,z).
Thus the whole unit circle and every direction sequence are covered.

Taking c_*=min(1,g_F/4,g_chi/4,b_B/4) and restoring k^2 L proves
precisely the complete asserted lower bound, conditional only on
acceptance of this one full candidate. No additional new lemma is
promoted separately.

## C. Exact predecessor and external-reference ledger

Direct proposed predecessors are EXACTLY:

| fact_id | Accepted content actually consumed | Scope check |
| --- | --- | --- |
| 459d8bd60c5aab79 | The fixed balanced roots and strict nesting; exact laboratory supports; O(E^3)/O(E^2) longitudinal endpoint heights; finite jets; actual local unsigned two-real-phase Gram. | Full statement and proof Sections F/G read. The Gram is used only on fixed cutoffs, for a fixed finite t interval, after the signed normal has been proved positive. |
| 4a6b18fc73ef4082 | Its accepted proof Sections 2.1–2.4 and 3: complete-current finite-order expansion, global envelope, illuminated GO, exact normalized compact Airy current and its derivatives, fixed logarithmic strip transfer. Sections 5 and 7 provide the first-pole coefficient. | Full statement and proof lines 1–344, 422–491 and 565–633 read. No conditional full-profile transfer is extrapolated to the pole or to growing angles. |
| 209e370a8eed8fc1 | Actual-current clause (A), with A_0=1, scales [1/2,2], both reference bodies, rotations and zero translation: integral exp(2N Gamma)|w|^2<=C K^P, P=5/3+2Gamma_*. | Full accepted statement read. Only this upper bound is used; its arbitrary-forcing inverse is not used and no lower bound is inferred. The fetched proof was not independently re-audited wholesale. |
| 51d952a7eaff5c6e | Uniform complete-wall L2 current upper bound; compatible actual illuminated GO and similarity normalization. | Full statement and proof lines 1–142 and 335–360 read. Its exponential cap lower bound and eventual physical tail are not used in this proof. |

These are accepted facts, not GM claims. Their immediate native edges are:
459d -> f6548348a72fbee7;
4a -> 459d and 0cd40f0fda527b7d;
209 -> 0cd40f0fda527b7d and 51d;
51d -> no graph predecessor.
This records their existing provenance without adding direct dependencies.

Direct newly imported external results: NONE.
The structured direct external_refs list is [].
All source inputs above are consumed through their accepted fact IDs,
including the explicitly identified internal estimates of those accepted
proofs. No new primary paper or arXiv theorem is being cited independently.

For exact provenance, the companion JSON ledger and the verbatim JSON
included in this adoption contain all native external_refs metadata of
these four facts. The ER06/ER09 actual-current statements and DGS07
normalization/expansion are inherited through 459d/4a/51d; DLMF Airy
and Hankel data are inherited at their accepted scope. Lin–Zhu local
regularity is part of 51d's upstream proof, and Toth–Zelditch is explicitly
scope comparison only there. Neither is newly applied here.
Native metadata describing an earlier author's/adopter's paper reading
is preserved as provenance; it does not claim that this round reread
those primary papers. No invented arXiv identifier or new Matlas claim
has been added.

Accepted842659e279146cc0 was read only to confirm a possible future
overlap; it is NOT a direct predecessor. The W16/W17 GM mechanisms are
attribution, rebuilt internally here. The author audit and the complete
independent advisory audit are advice, not correctness premises.
The geometry screen is not a premise and no global-source construction
is imported.

## D. Independent reading, version binding, and history

The complete 744-line author manuscript was read in contiguous pieces.
The full 208-line author audit and all 525 lines of
literature/notes/full_angle_critical_complete_audit.md were read.
The advisory audit's conclusion was checked against the proof itself,
rather than adopted as a verdict.

The author's 1089-line report is fully accounted for. Its unique
preamble/recommendation lines 1–134 and separator were read. Its lines
135–878 equal the completely read manuscript byte for byte; lines
882–1089 equal the completely read author audit byte for byte.
GM1dc84eca1fbc2b12 was fetched through gm_get. Its evidence is exactly
the same 30742-character manuscript, including terminal newline; its
status is unverified and fact_id is null.

Bindings of the untouched sources:

| Object | SHA256 |
| --- | --- |
| Current TASK.md | d359c5e528712665934ecf53a78683ca6cc82c9e8ab42263b6b8f5261cd237ee |
| Author manuscript | 826cad1a4f59bc5501d37bd6f2de779f339281257356035585ab3d9f2020af2a |
| Author audit | 99b31e21b64dd3a8d82d2834795e3fa49f695ff738737d4569edef572eaba807 |
| Author report 20261021T190130Z.md | 6729d89b3d06eb098b0250d716c981c1eb25a676441d137076e9056cd07ba765 |
| Independent advisory audit | a441c7b22a9f9c5fc5f0510ec0b77ab2efb7c1dfa634c374470b90a4d5927770 |

The fixed PROBLEM, current expert_guidance/GUIDANCE.md, assigned TASK,
own recent local notes/events, targeted GM searches including verifier
outcomes, and fact_search were consulted before the audit.
The history-preservation README and USER_CONTEXT were read, and the
planar_positive_history_coverage index was used at the R009/R017 and
full-source scopes. The complete C093_C095_MECHANISM_REUSE card was read
at literature/notes/C093_C095_MECHANISM_REUSE.md. Two initially guessed
locations for that card did not exist; no directory or private-memory
scan was used to resolve them.

The high-confidence historical mechanisms are retained at their proper
scope. R009/R017 require the original complete source, fixed roots,
two real phases and full adverse terms. C093–C095 supply the positive
methodological lesson of one actual configuration with the complete
response and joint strict margins before choosing an eventual threshold.
Here the 459d sequence is fixed first and each entire signed response
is paid. No three-dimensional torus/kernel formula is imported; no old
corpus is reproved or downgraded; no physical equal-data construction
is reopened.

## E. Exact change ledger against the frozen author

- Mathematical statement changes: NONE.
- Mathematical proof changes: NONE.
- Added or removed theorem clauses, weight intervals, directions,
  signed terms, source contributions, endpoint heights or phases: NONE.
- Added, removed or replaced direct predecessors: NONE.
- New direct external references: NONE.
- Root, geometry or incident-source reselection: NONE.
- Frozen author/source/report edits: NONE.

The full embedded 744-line body is byte-for-byte the frozen manuscript.
Its introductory and closing author-level status language is retained
as part of that historical body. The independent adoption status, audit,
scope/reading ledger and inherited-reference JSON are newly added
outside the frozen body. They do not alter it. The source's internal
equation numbers (1)–(46) remain unchanged.

No necessary same-unit repair was found. In particular the CE^2 endpoint
reversal term, (1+q)^2 negative-wall factor, whole two-path inner tail,
original complex-square estimates and all sector overlaps are retained.

## F. Recommendation and first unaccepted step

Route worth continuing: YES.

The bounded assignment is complete as an independently adopted whole
proof attempt. The first unaccepted mathematical statement is the full
W19 theorem itself. Main may allocate its next authorized whole-candidate
native gate, retaining the complete statement, proof, four direct
predecessors and source scopes. This round does not reserve, invoke or
implicitly authorize that gate.

Once the whole result has been accepted, choose a fixed T_mid strictly
between t_lo and t_p. The accepted compact-subcritical842 statement
would then give a finite overlap [t_lo,T_mid] on the same selected roots.
Combining finitely many thresholds would be legitimate. This is only
the conditional downstream use, not a new adopted premise or an
all-weight theorem for one finite member.

The larger-weight actual-source lower comparison remains a separate
obligation. Exact-action209 is an upper/error input and does not supply
that missing lower bound. The low-Airy bridge, the local-source gate,
global-source constructions and the main uniqueness routes retain their
separate status. The fixed original uniqueness theorem remains open.

No fact_submit, mathematical computation, new actor, Goal/model/account
change, external message or source-file modification occurred.
Stop for main after the required timestamped complete report and
explicit no-gate handoff; no autonomous successor is taken.
