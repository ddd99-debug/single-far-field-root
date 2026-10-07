# Exact two-image transplantation test, including a smooth bounded-overlap chamber

Terminal verdict: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. This is the one bounded support assignment for phase 061. The original fixed-incidence inverse-obstacle problem remains unresolved. These are author-side derivations and exact algebra checks; no independent verifier was called, and no verified blueprint is asserted.

## Scope, input, and actual exposure

The authoritative input is `data/c018_original/C018_NATIVE_LEAD_001.md`: arbitrary bounded open sound-soft obstacles in R3 with C-infinity boundary and connected exterior; fixed real k>0; the same coefficient-one plane p(x)=exp(ik x·d); equality of the full complex far-field function. No original hypothesis is weakened here. The construction below chooses its geometry relative to the already fixed d and works for every fixed k>0; it does not change incidence, amplitude, or frequency.

The support read that original input, initialized native memory, and saved `INITIAL_JUDGMENT.md` before its local mathematical investigation. That file is only a bounded support-route hypothesis, not the lead's original preliminary judgment. No staged B documents or prior-result files were read by this support. The parent's later messages disclosed that phase 056 already contained a related optical-sphere tangent/chord argument. Therefore the optical calculation below is a repair diagnostic, not a claim of a new main advance. The support is not described as pristine blind. Requested/inherited model: gpt-6-astra / ultra; effective backend identity UNVERIFIED.

## Outcome and first open arrow

The concrete attempted mechanism is a constant two-copy reflection transplant, first with real averaging and then with a complex unitary repair. Both an ordinary seam and an explicitly constructed smooth bounded-overlap seam were tested against the actual physical field.

The bounded-overlap construction is substantive: its common fluid domain has exactly two components, an interior ball and the far exterior. Thus a local reflection identity in the ball cannot be continued to infinity through that common domain. Nevertheless, the physical Dirichlet walls force any even or odd cavity field to vanish on the whole inner sphere. The exact ball-eigenspace argument below then rules out either parity. Both seam traces are consequently nontrivial, and the transplantation coefficients are forced to the identity.

`WALL_ACCOUNTING.md` separately treats the complete selected replacement D_2=rD, including every retained, filled, and opened wall piece. The pure reflected field is a valid physical field for that distinct target, but its far field cannot equal the source far field: equality would impose the full outer spherical wall, whose exact punctured-space continuation conflicts with the source aperture reaching the fluid center. This separate argument uses the classical sphere-continuation fact identified by the parent as an existing phase-049 antecedent. Proposition 5.2 alone is not used to exclude the pair D versus rD.

The first open arrow for escaping this obstruction is:

> Prescribed coefficient-one plane at infinity → a nonzero Dirichlet eigenfield in a smooth nonspherical bounded overlap chamber whose full Cauchy data at every aperture coincide with those of that same physical exterior solution.

This arrow has not been established or disproved. A chamber eigenfunction, a unitary mixing matrix, or a graph with the desired scattering matrix does not supply it. The report does not exclude arbitrary finite multi-image transplants, field-dependent coefficients, nonspherical chambers with non-entirely extendable eigenfields, or distinct obstacles sharing one already existing exterior field.

## 1. Exact conditions for a finite Euclidean transplant

Let U=p+w be the physical field of a source obstacle D. Write its far field in the convention

\[
w(r\omega)=r^{-1}e^{ikr}f(\omega)+O(r^{-2}).
\tag{1.1}
\]

This merely chooses a common normalization for the calculation. Equality of fields and far fields is unchanged by converting both obstacles to the problem's fixed common normalization.

Partition a proposed target exterior into finitely many fluid cells C_alpha, with ordinary smooth artificial interfaces. On each cell set

\[
V_\alpha(x)=\sum_j c_{\alpha j}U(Q_{\alpha j}x+a_{\alpha j}),
\quad Q_{\alpha j}\in O(3).
\tag{1.2}
\]

Every image used in (1.2) must lie in the source fluid where U is actually defined. Constants, rather than spatially varying coefficients, are used in this attempted mechanism. Isometries preserve the scalar Helmholtz equation, so each summand solves it on its valid cell.

For a same-oriented unit normal n on an interface Sigma between cells alpha and beta, the exact matching conditions are

\[
\sum_jc_{\alpha j}U(Q_{\alpha j}x+a_{\alpha j})
=\sum_jc_{\beta j}U(Q_{\beta j}x+a_{\beta j}),
\tag{1.3}
\]

\[
\sum_jc_{\alpha j}(Q_{\alpha j}n)\cdot\nabla U(Q_{\alpha j}x+a_{\alpha j})
=\sum_jc_{\beta j}(Q_{\beta j}n)\cdot\nabla U(Q_{\beta j}x+a_{\beta j}).
\tag{1.4}
\]

Trace equality alone leaves a surface distribution in the Laplacian unless (1.4) also holds. For a finite regular partition, local H1 compatibility plus (1.3)-(1.4), with no singular behavior at cell edges, gives a weak global Helmholtz solution; local elliptic regularity then removes the artificial seams. The whole physical boundary of the proposed obstacle must separately satisfy

\[
\sum_j c_{\alpha j}U(Q_{\alpha j}x+a_{\alpha j})=0.
\tag{1.5}
\]

An adjacency-matrix identity can ensure some relations only for the exact trace space for which it was proved. It does not replace (1.3)-(1.5) for this physical U.

For one constant exterior row, put q_j=Q_j^T d. Its incident part is

\[
\sum_j c_je^{ik a_j\cdot d}e^{ikq_j\cdot x}.
\tag{1.6}
\]

Preservation of the same coefficient-one plane at infinity is exactly

\[
\sum_{j:q_j=q}c_je^{ik a_j\cdot d}=\mathbf1_{q=d}
\quad\text{for every distinct direction }q.
\tag{1.7}
\]

For completeness, if a finite sum of distinct plane waves is O(1/|x|) outside a ball, average its squared modulus over expanding balls. The mean square tends to zero by that decay. The cross terms tend to zero because the Fourier transform of normalized ball volume tends to zero at every fixed nonzero frequency; the diagonal terms tend to the sum of squared coefficients. Hence every coefficient is zero. This proves necessity of (1.7), and its sufficiency for the incident part is immediate.

The corresponding far field is

\[
f_V(\omega)=\sum_j c_j e^{ik(Q_j\omega)\cdot a_j}f(Q_j\omega).
\tag{1.8}
\]

Indeed |Q_jr omega+a_j|=r+(Q_j omega)·a_j+O(r^-1). A finite sum of these transformed scattered fields remains outgoing. Full exterior equality requires the independent identity

\[
f_V(\omega)=f(\omega)\qquad(\omega\in S^2).
\tag{1.9}
\]

Together with the outgoing condition, (1.9) gives pointwise equality outside a sufficiently large ball by the outgoing uniqueness argument in Section 3.1. Matching (1.7) alone does not give (1.9).

For a tiled common-coordinate representation with source plane vector p_j(y)=exp(ik a_j·d)exp(ik Q_j^Td·y), a matrix equation T p_source=p_target similarly becomes one row-sum constraint for each frequency class. This equation need not hold on bounded interior tiles: physical plane preservation is an infinity condition. Imposing it on every interior tile would be an additional restriction on the construction.

### Hostile correction to an invalid group reduction

Let d=e_z, and use the four maps id, r_x, r_z, r_x r_z. The coefficients (1/2,1/2,1,-1) preserve p exactly, because the +d frequency coefficients sum to one and the -d coefficients sum to zero. The last two maps individually reverse d. Thus preservation by a linear combination does **not** imply that every tile isometry fixes d. A proposed reduction of all relevant finite groups to the plane stabilizer O(2) would be invalid without an extra componentwise hypothesis. That reduction is not used below.

## 2. Solving the selected two-copy seam equations

Let H={x·nu=c}, where |nu|=1, and let r be its affine reflection. Let P be an open patch of H where the source field is defined in a neighborhood on both sides. Put

\[
f_H=U|_P,\qquad g_H=\partial_\nu U|_P.
\]

Suppose a target cell carries V=aU+bU composed with r and is glued to unchanged U across P. Since r fixes H pointwise and sends nu to -nu, (1.3)-(1.4) reduce exactly to

\[
(a+b-1)f_H=0,\qquad(a-b-1)g_H=0.
\tag{2.1}
\]

If neither trace is identically zero on P, (2.1) forces a=1 and b=0. There is no assumption of genericity here: this is an exact selected-field statement.

The exceptional cases also have exact meanings. If g_H=0, then U composed with r=U locally. If f_H=0, then U composed with r=-U locally. Both traces cannot vanish on an open patch for a nonzero physical field. To see these facts directly, subtract the appropriate reflected field. Its value and first normal derivative vanish on P. In coordinates with H={x_1=0}, the Helmholtz equation gives

\[
\partial_1^{m+2}W=-(\partial_2^2+\partial_3^2+k^2)\partial_1^mW.
\tag{2.2}
\]

All normal derivatives vanish inductively on P, and the analytic Taylor series vanishes near P. Helmholtz solutions are locally real analytic: apply the interior Green representation on a small surrounding sphere; its kernel is analytic in the interior variable away from that sphere. Thus analytic continuation proves the claimed identities on the **connected component** of G_D intersect rG_D containing P. No other component is included.

If that component reaches the exterior of a large ball, U composed with r=epsilon U yields the same identity for the incident planes up to O(1/r). Plane-wave independence gives epsilon=+1 and d·nu=0. Odd reflection parity cannot reach infinity for this incidence. This observation is inapplicable to a bounded overlap component; Section 4 supplies such a component explicitly and uses a different argument.

## 3. Physical flux test and its complex repair

### 3.1 Basic outgoing uniqueness and the normalized optical identity

The following two standard facts are recalled with their precise scope and derivations, to fix normalization rather than import an unstated scattering convention.

First, an outgoing Helmholtz solution outside a ball with zero far field is zero there. Expand it in spherical harmonics. Each radial coefficient is a multiple of the outgoing spherical Hankel function h_l^(1)(kr); its leading coefficient at infinity is nonzero. Orthogonality of the far-field harmonic coefficients therefore forces all multiples to vanish. Analytic continuation gives zero on any connected source-free domain to which the field extends. An entire outgoing Helmholtz solution is also zero: Green's identity on balls gives zero imaginary outward flux, while the outgoing expansion gives k times the squared far-field norm. Apply the preceding zero-far-field argument and analyticity.

Second, for a bounded smooth sound-soft obstacle with real k>0, incident amplitude one, and convention (1.1),

\[
4\pi\operatorname{Im}f(d)=k\int_{S^2}|f(\omega)|^2\,d\omega.
\tag{3.1}
\]

Here is a direct proof. Let n point from the obstacle into its exterior. Exterior Green representation with Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|) and U=0 on the obstacle gives

\[
f(\omega)=-\frac1{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\partial_nU(y)\,dS_y.
\tag{3.2}
\]

Green's identity for the scattered field w on the truncated exterior gives

\[
k\|f\|_2^2=\operatorname{Im}\int_{\partial D}\overline w\,\partial_nw
=-\operatorname{Im}\int_{\partial D}\overline p\,\partial_nw.
\tag{3.3}
\]

The last equality uses w=-p on the physical wall. Also integral over boundary D of conjugate(p) partial_n p equals ik integral over boundary D of d·n, which is zero by the divergence theorem. Taking the imaginary part of (3.2) at omega=d proves (3.1). The derivation sums over all boundary components and does not require connected D.

These arguments apply to the smooth obstacles here. Their content is also checked against the author-hosted primary paper specified in Section 7, including the factor ik between its far-field convention and (1.1).

### 3.2 Real mixing fails the physical flux condition

For a translate D+a of any fixed nonempty admissible D, direct substitution and physical uniqueness give

\[
U_{D+a}(x)=e^{ikd\cdot a}U_D(x-a),\qquad
f_a(\omega)=e^{ik(d-\omega)\cdot a}f(\omega).
\tag{3.4}
\]

Thus f_a(d)=f(d) and ||f_a||_2=||f||_2. Distinct translations give distinct far fields: if f_a=f_b, then on an open set where f is nonzero the phase exp(ik(d-omega)·(a-b)) equals one; continuity forces the linear function omega·(a-b) to be constant on an open spherical patch, so a=b. The original f is nonzero because zero far field would give w=0, incompatible with nonvanishing p on a nonempty sound-soft wall.

For t real, a candidate affine mixture F=t f_a+(1-t)f_b has unchanged forward value but

\[
\|F\|_2^2=\|f\|_2^2-t(1-t)\|f_a-f_b\|_2^2.
\tag{3.5}
\]

Equation (3.1) therefore forces t=0 or t=1. This holds even for real t outside [0,1]. No arbitrary alternative smooth sound-soft boundary can repair this flux defect. For a finite convex mixture, the corresponding variance identity gives the same strict defect unless all positively weighted far fields agree. Signed combinations of three or more fields and complex coefficients are not excluded by this argument.

The same two-copy argument applies to reflection-related physical fields whenever r preserves p: the angular reflection operator R is a unitary involution, fixes the forward evaluation at d, and preserves the norm. If Rf differs from f, their nontrivial real affine mixture fails (3.1).

### 3.3 Complex unitary repair is real but does not repair the seam

Take H through the origin with nu perpendicular to d. Then p composed with r=p. Define on the common valid domain

\[
U_+=(U+U\circ r)/2,\quad U_-=(U-U\circ r)/2,
\qquad V_\zeta=U_++\zeta U_-.
\tag{3.6}
\]

The incident part of U_+ is p and that of U_- is zero. The scattered part remains outgoing. In far-field space Rf=f composed with r; R is self-adjoint and unitary, so f_+ and f_- are orthogonal and f_-(d)=0. Consequently

\[
f_{V_\zeta}(d)=f(d),\qquad
\|f_{V_\zeta}\|_2^2=\|f_+\|_2^2+|\zeta|^2\|f_-\|_2^2.
\tag{3.7}
\]

If f_- is nonzero, (3.1) allows exactly |zeta|=1. Thus the concrete choice zeta=i, with coefficients a=(1+i)/2 and b=(1-i)/2, repairs the optical defect exactly. It is not itself evidence of a physical obstacle.

On H, however,

\[
V_\zeta|_H=U|_H,\qquad\partial_\nu V_\zeta|_H=\zeta\partial_\nu U|_H.
\tag{3.8}
\]

Gluing it to unchanged U therefore requires (zeta-1)g_H=0. If g_H is nontrivial, zeta=1. If g_H vanishes, local evenness gives U_-=0 and V_zeta=U throughout the connected overlap component. An outer-end transformation also fails (1.9) unless (zeta-1)f_-=0. The nontrivial unitary repair must therefore obtain any geometric change through a bounded continuation region and new complete zero walls, not through the algebra or the optical identity alone.

## 4. An explicit smooth geometry with a bounded overlap component

This construction tests the actual bounded-overlap exception, rather than assuming every reflection identity reaches infinity.

Choose any unit nu perpendicular to the fixed d, any length L>0, and let r reflect through H={x·nu=0}. Define

\[
\eta(s)=\begin{cases}e^{-1/s},&s>0,\\0,&s\le0,\end{cases}
\qquad
\chi(s)=\frac{\eta(s)}{\eta(s)+\eta(1-s)},
\qquad h(t)=\tfrac12\chi(4t-2).
\tag{4.1}
\]

The denominator in chi is positive for every real s. Thus chi is C-infinity, equals zero for s≤0, equals one for s≥1, is strictly increasing on (0,1), and chi(1/2)=1/2. In particular, h(t)=0 for t≤1/2, h(t)=1/2 for t≥3/4, and h(t)=1/4 exactly at t=5/8.

For x not zero set rho=|x|/L and t=x·nu/|x|, and define the actual obstacle

\[
D=\{x\ne0:(\rho-1)(\rho-2)+h(t)<0\}.
\tag{4.2}
\]

No singularity at the origin belongs to its closure, since D is contained in L<|x|<2L. Formula (4.2) is a spherical shell with a smooth rounded aperture around +nu; it is not a polygonal or graph surrogate.

### 4.1 Admissibility and exact overlap calculation

Let F=(rho-1)(rho-2)+h(t). On F=0, if partial_rho F is nonzero the level surface is regular. The only alternative is rho=3/2, which forces h(t)=1/4 and hence t=5/8. At this t, h'(t)>0 and the tangential gradient of t on the sphere is nonzero because 1-t^2=39/64>0. Thus grad F is nonzero at every boundary point. The boundary is a compact C-infinity surface.

The exterior is connected. On every ray, F is an upward quadratic in rho. A fluid point in the annulus can be connected radially either to |x|<L or to |x|>2L: move away from rho=3/2 on its side, which increases F. Along the +nu axis h=1/2 and F is strictly positive for every rho, so the inner ball connects to the exterior through the aperture. All those paths avoid the closed obstacle. This proves connectedness of G_D.

Reflection replaces h(t) by h(-t). For every t, at least one of these two functions is zero, since their supports lie in disjoint caps t>1/2 and t<-1/2. Consequently

\[
D\cup rD=\{L<|x|<2L\},
\qquad
\overline D\cup r\overline D=\{L\le|x|\le2L\}.
\tag{4.3}
\]

Therefore

\[
G_D\cap rG_D=B_L\ \dot\cup\ \{x:|x|>2L\}.
\tag{4.4}
\]

In particular, the disk H intersect B_L lies in a bounded common-fluid component completely disconnected from infinity in the overlap domain. Each individual physical exterior remains connected. This is a concrete counterexample to any proposed topological step that conflates those two connectedness assertions.

## 5. Exact obstruction inside that bounded chamber

### Lemma 5.1: a zero ball eigenfield forces entire continuation

**Statement.** Let G be a connected open set containing the exterior of a ball, and let U=p+w solve the Helmholtz equation on G with w outgoing and p the coefficient-one plane of the input. If an open ball B_L(c) lies in G, U belongs to H1 on that ball with zero boundary trace, then this is impossible. The boundary of the ball may partly coincide with a physical boundary approached from inside; only the ball itself must lie in G and have the asserted trace.

**Proof.** Translate the ball center to zero for this auxiliary calculation; the physical incident function remains the same global p, including its actual translated phase if coordinates are used. Expand U in spherical harmonics on the ball. A radial coefficient a_lm(r) obeys

\[
(r^2a'_{lm})'+(k^2r^2-l(l+1))a_{lm}=0,
\qquad a_{lm}(L)=0,
\tag{5.1}
\]

and is regular at the center. Multiplying by its conjugate and integrating gives

\[
\int_0^L r^2|a'_{lm}|^2dr+l(l+1)\int_0^L|a_{lm}|^2dr
=k^2\int_0^Lr^2|a_{lm}|^2dr.
\tag{5.2}
\]

A nonzero coefficient consequently requires l(l+1)<k^2 L^2; equality also forces the derivative term to vanish and then the Dirichlet trace forces the coefficient to be zero. Only finitely many angular degrees occur. Regularity at the origin gives a_lm=C_lm j_l(kr). Each regular multipole extends to an entire Helmholtz solution: if H_lm is the degree-l solid harmonic with H_lm(r omega)=r^l Y_lm(omega), then

\[
j_l(k|x|)Y_{lm}(x/|x|)
=k^lH_{lm}(x)\sum_{n=0}^\infty
\frac{(-1)^n k^{2n}(x\cdot x)^n}{2^n n!(2l+2n+1)!!}.
\tag{5.3}
\]

The series converges everywhere. The resulting finite sum E is entire and agrees with U in the ball. Analytic continuation on connected G gives U=E throughout G. Then E-p is an entire outgoing Helmholtz solution, so Section 3.1 gives E=p. But p never vanishes on the sphere, a contradiction. This proof accommodates every ball eigenvalue multiplicity; it assumes neither a simple eigenvalue nor a finite-mode approximation. The finite angular expansion follows exactly from (5.2). QED.

### Proposition 5.2: both Cauchy traces are nontrivial in the explicit pocket

**Statement.** Let D be (4.2), and let U_D be its actual physical field for the fixed k,d. On every nonempty open patch P of H intersect B_L, neither U_D|P nor partial_nu U_D|P is identically zero. Hence the constant two-copy transplant aU_D+bU_D composed with r can match both Cauchy traces of unchanged U_D across P only for a=1,b=0. In particular the nontrivial complex unitary repair fails in this bounded pocket for every L>0 and every fixed k>0.

**Proof.** If either trace vanishes identically on P, Section 2 gives odd or even reflection parity throughout the bounded connected component B_L. Write that parity as U_D(r x)=epsilon U_D(x), epsilon=+1 or -1.

For each x on the whole sphere |x|=L, (4.3) puts x on the source wall or the reflected source wall (or both). On the source wall, the physical trace U_D(x) is zero. On the reflected source wall, U_D(r x)=0, and parity gives U_D(x)=0 as well. Continuity up to these smooth physical walls and within the aperture gives a zero trace on the entire sphere. The physical solution restricted to B_L is H1 and solves the homogeneous Helmholtz equation there. Lemma 5.1 is therefore applicable and gives a contradiction. This uses the physical connected exterior G_D for the final continuation, not the disconnected overlap domain. Consequently both traces are nontrivial; solve (2.1) to obtain a=1,b=0. QED.

### What this does and does not close

This exact geometry, including its smooth aperture, implements the bounded-overlap escape and then rules out the proposed two-copy repair by whole-wall information. It does not rule out every bounded overlap geometry. For a nonspherical chamber, a Dirichlet eigenfield need not have the entire extension used in Lemma 5.1. One must then match its complete complex normal trace to the field generated by the fixed incident plane through every aperture. Selecting an eigenfunction or tuning an eigenvalue does not enforce that trace match.

Nor does Proposition 5.2 cover transplantation across an actual physical wall where the original source field is not defined on both sides. Odd reflection can genuinely continue a field through a flat Dirichlet patch. Such a continuation still needs all later artificial interfaces and a complete new admissible zero wall. Those conditions were not constructed here.

## 6. Computation, rejected attempts, and reproducibility

`exact_transplant_checks.py` uses only Python's standard library and rational arithmetic. Its actual run completed successfully and produced `exact_transplant_checks.json` plus `exact_transplant_checks.log`. It verifies the two Cauchy equations' unique solution, the complex coefficients for the zeta=i repair, the exact frequency-class cancellation counterexample, and the rational critical-point coordinates in the rounded-shell regularity check. It performs no PDE discretization and supplies no numerical certificate for the original problem.

Reproduce from this generation workspace with:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_061/transplantation/exact_transplant_checks.py'
```

The failed paths are explicit:

1. Componentwise incidence-stabilizer inference from a mixed plane-preserving row: false by the four-reflection coefficient example.
2. Real averaging of two distinct translated/reflected physical fields: wrong flux; the complex phase repair was then executed algebraically.
3. Complex unitary reflection repair across a seam with nontrivial normal trace: exact normal-derivative mismatch, despite correct plane, PDE, outgoing behavior, and optical flux.
4. Continue any seam reflection identity to infinity: invalid in the explicit smooth shell, because (4.4) is disconnected.
5. Use that shell's bounded pocket to realize an exceptional even/odd seam: whole spherical wall forces an entirely extendable eigenfield, contradicting the fixed-plane outgoing solution.

The first false implication of the attempted complex repair is “unitary mixing plus value matching yields a source-free glued field”: equation (3.8) displays the missing normal derivative. When the bounded-pocket exception is attempted, the first impossible physical requirement is even or odd parity in B_L, by Proposition 5.2. For a general nonspherical chamber the first unproved implication is the open arrow stated at the start.

## 7. Source provenance and applicability

All useful primary PDFs were downloaded into this owned result directory, extracted with the existing Poppler `pdftotext`, and the relevant proofs were read. The native `search_arxiv_theorems` calls were real; most returned off-target items and none of those items is used as an obstacle theorem. Selected raw tool responses are in `raw_search_outputs.json`.

**Diagnostic transplantation source.** R. Band, A. Sawicki, U. Smilansky, *Scattering from isospectral quantum graphs*, J. Phys. A 43 (2010) 415201, DOI 10.1088/1751-8113/43/41/415201. `paper_id=Band_Sawicki_Smilansky_2010_JPhysA_43_415201`; `theorem_id=Section 3.1, equations (18)-(20)`; arXiv id not verified. Their derivation assumes a metric graph with one-dimensional edges and leads, compatible vertex conditions, and an encoding that acts identically on incoming and outgoing lead coefficients. It yields conjugacy of the associated scattering matrices through that encoding. It does not assert identical Euclidean exterior fields for one fixed plane. This is used only to locate the missing exterior-identification requirement, not as a proof premise for the obstacle propositions. Primary file: [author-hosted PDF](https://ramband.net.technion.ac.il/files/2016/10/Scattering-from-isospectral-quantum-graphs.pdf).

**Flux normalization source.** C. Athanasiadis, P. A. Martin, I. G. Stratis, *On spherical-wave scattering by a spherical scatterer and related near-field inverse problems*, IMA J. Appl. Math. 66 (2001), 539–549. `paper_id=Athanasiadis_Martin_Stratis_2001_IMAJAM_66_539_549`; `theorem_id=Section 3, equations (6)-(10) and following plane-wave limit`; no arXiv id identified. For a bounded smooth sound-soft scatterer, real k, and the paper's outgoing convention w~f_p exp(ikr)/(ikr), its plane-wave limit states integral |f_p|^2=-4pi Re f_p(d). Here f_p=ik f, yielding (3.1). The full Green-flux derivation and limit were read. Section 3.1 above supplies an independent direct proof in our convention. Primary file: [author-hosted PDF](https://people.mines.edu/pamartin/wp-content/uploads/sites/254/2024/06/R069_IMAJAM.pdf).

No paper result about graph isoscattering, altered incidence, point-source illumination, or a unitary change of scattering basis is promoted to the original target. Source artifacts and checksums accompany this report. No Git, control-state, Goal, account, service, model, installation, Device B, or historical WEB-task action was performed.
