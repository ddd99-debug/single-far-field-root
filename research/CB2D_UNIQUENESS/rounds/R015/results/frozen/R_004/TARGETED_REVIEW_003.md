# R_003: targeted reconstruction of the complete radial-band exclusion

Verdict: CHECKPOINT. The frozen coordinator claim passes this nonauthor review without mathematical repair. Its exact scope is a restricted class of original materials; no general original branch or terminal U/B claim is established. R015 continues under its unchanged hard end, 2026-10-21T01:14:23Z.

RH_MODE=AUDIT_RH. The review uses the supplied local packet and the exact new author proof. The original main's separate stronger estimate is not supplied or used as an acceptance premise. R001 spectral/remainder additions remain author-only and noncarrying. No numerical endpoint was improved or newly certified in this stage.

## 1. Frozen claim, hypotheses and accepted scope

The reviewed file is input/inbox/RADIAL_BARRIER_004/COORDINATOR_RADIAL_LOBE_BARRIER_004.md, 4927 bytes, SHA256 09b8cd70001ff1770566e7d25511c7d080ebbafb7a9f1a32fafd6a73711e1f26. Its supplied INPUT_MANIFEST.json agrees. Its entire proof and scope were read before FIRST_REPORT_003.md was frozen.

Fix the original k>0,d in S1 and p(x)=exp(ik d.x), with coefficient exactly one. Choose O with Oe1=d and write y=kO^Tx. Suppose two original materials, in these normalized coordinates, are

\[
D_j=\{r e(t):0\le r<\rho_j(t)\},\qquad
\rho_j\in C^\infty(S^1;\mathbb R),\quad
a\le\rho_j\le b,
\quad a=49/20,\quad b=91/20.
\]

Here the radial description includes the origin as an interior point. Both walls are complete smooth embedded Jordan curves, and each exterior is connected. The radial center is the same prescribed origin. The assertion is

\[
F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\quad\hbox{for every }\theta
\quad\Longrightarrow\quad D_1=D_2.
\tag{R3.1}
\]

The accepted class permits arbitrary smooth radial functions, infinitely many intersections, nontransverse contacts, coincident arcs, nested pairs and multiple comparison lobes. Reflection symmetry, analyticity of the walls, finite-dimensional coefficients, simple spectra and nonvanishing actual normal sources are not hypotheses. The original target over arbitrary smooth Jordan materials is not reduced to this class.

The one sufficient spectral condition used, in normalized coordinates, is

\[
\lambda_*={a\over b}{\pi^2\over(b-a)^2}>1.
\tag{R3.2}
\]

This is a standard spectral-smallness application, not a new general N2/X2 theorem. No improvement of its constant is attempted here.

## 2. Actual fields and common-fluid equality

Let U_j=p+s_j be the actual original total fields. Only s_j is outgoing. Their common fluid is exactly

\[
E=G_{D_1}\cap G_{D_2}
=\{r e(t):r>\max(\rho_1(t),\rho_2(t))\}.
\]

Every point connects radially to a common large exterior circle; paths along that circle connect the radial paths. Hence E is connected and unbounded. There are no hidden bounded common-fluid components for these selected radial geometries. This does not make such components disappear in the general original problem.

If their complete complex far fields agree, w=U_1-U_2=s_1-s_2 is homogeneous and outgoing in E with zero far field. The standard Rellich implication can be seen without discarding any mode: outside a circle containing both materials, each exact angular Fourier coefficient of w solves the radial Bessel equation and its outgoing part is a constant multiple of H_|n|^(1)(r). The two-dimensional far-field expansion with zero leading coefficient implies each such constant is zero. Fourier completeness gives w=0 outside that circle, and unique continuation gives w=0 throughout E.

The unique-continuation principle used here is for solutions of the constant-coefficient Helmholtz equation on a connected open fluid domain. Such solutions are real analytic in the interior; one direct reduction is that e^z w(y) is harmonic in (y,z) when (Delta_y+1)w=0. Interior harmonic analyticity and the identity theorem then give the stated continuation. It is never applied through an original material or across an unknown wall.

The original far-field normalization remains the two-dimensional r^(-1/2) normalization throughout. The argument uses the vanishing of its entire complex coefficient, not a modulus, one phase, a sampled angular set or finitely many modes. No physical incidence is added.

## 3. The actual comparison field and both complete lobe walls

If rho_1 and rho_2 differ, their continuous difference has a strictly signed open interval. Exchange the two labels if necessary so that

\[
A=\{r e(t):\rho_1(t)<r<\rho_2(t)\}
=D_2\setminus\overline{D_1}
\]

is a nonempty bounded open set. It need not be connected or Lipschitz. It is not declared a new admissible material and no exterior scattering problem is posed for A.

Define u=U_1|_A. This is an actual field on a subset of its own original fluid G_D1. It solves (Delta+1)u=0 there. No part of U_2 is evaluated inside D_2.

Every boundary point of A belongs to Gamma_1 or Gamma_2. Indeed, a point in closure A with both radial inequalities strict is interior to A, and the radii stay away from zero. On Gamma_1, u has the original zero Dirichlet value. At a point of Gamma_2 with rho_2>rho_1, U_1 is smooth in its own fluid neighborhood. Approaching radially from r>rho_2 stays in E, where U_1=U_2. The original zero trace of U_2 and continuity give u=0 on that outer wall. At a contact rho_1=rho_2, U_1's own wall trace is zero. Thus the complete boundary value of u is zero, including every contact limit.

The boundary regularity used is local and precise: a weak Helmholtz solution with smooth Dirichlet data on a smooth boundary is smooth up to that boundary on compact portions of the closed fluid. Flattening the smooth wall, local Dirichlet elliptic estimates bootstrap Sobolev regularity to every order; Sobolev embedding gives a bounded first derivative. It requires neither an interior Dirichlet inverse nor nonresonance. Applied to the actual original field, this gives a finite constant M with |grad u|<=M on A and a continuous extension to closure A. The bound is for this one fixed pair, not uniform over all smooth radial shapes.

## 4. H1_0 membership without regularity of the lobe boundary

Let d_A(x)=dist(x,boundary A). For x in A, choose a nearest boundary point y. The open segment from x to y lies inside the ball B(x,d_A(x)), hence in A. Integrating the bounded gradient along this segment and using u(y)=0 gives

\[
|u(x)|\le M d_A(x).
\tag{R3.3}
\]

This step does not need A to be convex or its boundary to have a normal at y.

Choose a smooth real cutoff chi on [0,infinity), with chi=0 on [0,1], chi=1 on [2,infinity), and bounded derivative. Define

\[
u_\epsilon(x)=\chi(d_A(x)/\epsilon)u(x).
\]

The distance function is 1-Lipschitz. Therefore the product is an H1 function supported in a compact subset of A. On the transition layer d_A<2epsilon, (R3.3) gives

\[
|u\nabla\chi(d_A/\epsilon)|\le2M\|\chi'\|_\infty.
\]

The sets B_epsilon={x in A:d_A(x)<2epsilon} decrease to the empty set as epsilon decreases to zero. Their measures tend to zero since A is bounded. This is an interior-layer argument; it does not assume that boundary A has zero measure or invoke a trace theorem for a nonsmooth lobe.

The L2 norm of u_epsilon-u tends to zero by boundedness and shrinking layer measure. Its gradient differs from grad u only on this layer, with a uniform bound supplied by |grad u|<=M and the preceding display. Consequently

\[
u_\epsilon\longrightarrow u\quad\hbox{in }H^1(A).
\]

Each u_epsilon vanishes on a neighborhood of the boundary and can be extended by zero locally and mollified with radius less than half its support distance to the boundary. The resulting functions lie in C_c^infinity(A) and approximate u_epsilon in H1. A diagonal choice proves

\[
u\in H^1_0(A;\mathbb C).
\tag{R3.4}
\]

This works simultaneously for all lobe components, even infinitely many of them. There is no assumption of finite contact count, transversality or a positive minimum lobe width. Using Lipschitz distance cutoffs followed by mollification is an explicit implementation of the frozen proof's cutoff step, not a repair or an added hypothesis.

## 5. Energy equality and the indispensable nonzero condition

The actual PDE gives, for every compact smooth test function phi on A,

\[
\int_A\nabla u\cdot\nabla\bar\phi-\int_Au\bar\phi=0.
\]

By (R3.4) this identity extends continuously to phi=u, giving the full complex energy equality

\[
\int_A|\nabla u|^2=\int_A|u|^2.
\tag{R3.5}
\]

This is not an integration by parts across an assumed smooth material intersection. No corner or contact boundary term is thrown away: the test functions are compactly supported before passage to the H1 limit. Both real and imaginary components occur in the equality.

The mass in (R3.5) is strictly positive. If u were identically zero in A, it would vanish on a nonempty open subset of the connected original fluid G_D1. Unique continuation entirely within G_D1 would imply U_1=0 there. But the original incidence has |p|=1, while the original outgoing scattered field is O(r^(-1/2)) at infinity. Thus |U_1|>=1-|s_1|>0 sufficiently far away, a contradiction. No nodal nonvanishing assumption on q_D1 is required.

## 6. Zero extension and complete annular spectral bound

Put Omega={a<r<b}. Since rho_1>=a and rho_2<=b, A is contained in this open annulus even if either original wall attains a or b. Extend the C_c^infinity(A) approximants by zero into Omega. They are C_c^infinity(Omega), and their H1 convergence shows that the zero extension v of u satisfies

\[
v\in H^1_0(\Omega),\qquad
\int_\Omega|v|^2=\int_A|u|^2,\quad
\int_\Omega|\nabla v|^2=\int_A|\nabla u|^2.
\tag{R3.6}
\]

No claim is made that (Delta+1)v=0 on Omega. The distributional second derivatives of a zero extension can retain wall-source terms. They are not needed or set to zero: only (R3.6) and the already obtained energy identity are used. This distinction protects the original source physics.

For clarity, the one-dimensional inequality used here is: for every complex f in H1_0(a,b),

\[
\int_a^b|f'|^2\,dr\ge{\pi^2\over(b-a)^2}\int_a^b|f|^2\,dr.
\]

For f compactly supported in (a,b), it follows directly by setting s(r)=sin(pi(r-a)/(b-a)) and integrating the identity

\[
\int_a^b|f'|^2-{\pi^2\over(b-a)^2}\int_a^b|f|^2
=\int_a^b s^2\left|(f/s)'\right|^2\ge0.
\]

Density extends it to H1_0. The real part in the cross term makes this identity valid for complex f, so neither phase is discarded.

Apply it to each angular slice of a compact smooth annular approximant. The polar Jacobian and angular gradient give

\[
\begin{aligned}
\int_\Omega|\nabla v|^2
&=\int_0^{2\pi}\int_a^b\bigl(|v_r|^2+r^{-2}|v_t|^2\bigr)r\,dr\,dt\\
&\ge a\int_0^{2\pi}\int_a^b|v_r|^2\,dr\,dt\\
&\ge {a\pi^2\over(b-a)^2}\int_0^{2\pi}\int_a^b|v|^2\,dr\,dt\\
&\ge {a\over b}{\pi^2\over(b-a)^2}\int_\Omega|v|^2.
\end{aligned}
\tag{R3.7}
\]

Passing to v in H1 proves the same inequality for the exact zero extension. All weights are controlled because a>0; no pointwise slice trace is assumed without justification.

Exact rational simplification gives

\[
{a\over b}{\pi^2\over(b-a)^2}
={49\over91}{100\pi^2\over441}
={100\pi^2\over819}
>{900\over819}={100\over91}>1.
\tag{R3.8}
\]

Only pi>3 is used. Combining (R3.5)--(R3.8), and dividing by the positive mass, gives 1>=100 pi^2/819>1, impossible. This proves the stated band exclusion. It proves that eigenvalue 1 is impossible for this actual comparison field; it does not assume away any annular or lobe resonance kernel.

## 7. Restoration of original physical units

For physical coordinates x=k^(-1)Oy, the normalized incident wave exp(iy1) is exactly the original exp(ik d.x), without a new amplitude or incidence. Physical radii are between a/k and b/k. In two dimensions the gradient energy is unchanged by this scaling, while the L2 mass is multiplied by k^(-2). Consequently

\[
\int|\nabla_x u|^2=k^2\int|u|^2,
\qquad
\int|\nabla_x u|^2\ge k^2{100\pi^2\over819}\int|u|^2,
\]

which is the same contradiction. This applies only when the materials satisfy the specified bounds after normalization by the already fixed k. It does not permit independently shrinking arbitrary original objects while keeping their physical problem unchanged.

## 8. Application, decision update and limits

C_001 uses base 3.5, the fixed coefficient 0.35 sin(3t), and nine other real trigonometric coefficients with sum of absolute values at most 0.7. Hence every member satisfies

\[
3.5-0.35-0.7=2.45\le\rho\le3.5+0.35+0.7=4.55.
\]

Reflection preserves these bounds. The reflected radial difference has the nonzero third sine coefficient 0.7, because the variable basis omits that sine mode. Thus D and SD are distinct for every coefficient vector in the retained budget, and (R3.1) rules out exact equal data for every one of those pairs.

The theorem is wider than that finite-dimensional application: any smooth radial continuation retaining both bounds for both materials is excluded, regardless of its mode count, finite-fit norm or Newton equation. It is narrower than the original target: arbitrary original geometries and radial candidates outside this annular band are not decided. Failure of the sufficient smallness inequality in a different family supplies no existence mechanism by itself.

Changing the residual map or its representation alone cannot evade this geometric exclusion if the actual two materials still satisfy its hypotheses.

The R002 finite physical descent remains supported exactly as recorded. A nonzero continuous function can decrease between two points while having no zero on the class. There is no contradiction and no retroactive change to the R002 first report or calculations.

The recommendation changes prospectively because of the new theorem: NO-GO for further exact-root pursuit confined to this radial band. In particular the earlier suggestion to sharpen endpoint errors as part of continuing toward a root there is superseded. This stage does not spend work on another endpoint, a stronger constant or a better certificate for the excluded route.

The user reports that C002 was interrupted with its unfinished calculation preserved and that C now studies a different two-actual-response map. Those operational facts are not mathematical premises, and that new map is not reviewed or accepted here. P's general research is not redirected.

No compactness-positive-residual corollary is claimed. In the finite coefficient budget, coefficient compactness alone would not be a complete proof of a positive minimum: the actual far-field map's continuity in the chosen geometry topology and preservation of admissibility would also have to be established. The present proof gives pointwise nonvanishing, with no numerical or quantitative residual floor. For unrestricted smooth radial functions, the radius bounds alone do not provide compactness in a smooth geometry topology.

## 9. Review status, first open obligation and reproducibility

Accepted: the entire frozen radial-band exclusion, including arbitrary contacts/components, actual-field nonzero condition, H1_0 zero extension, complex energy, radial Poincare and original-k rescaling. No false or unproved line remains in that scoped chain. No repair or reviewer-authored extension is needed. The extra explicit cutoff and one-dimensional computations above reconstruct arguments already used in the supplied proof; they do not add a new theorem to its scope or improve its constants.

Not established: U, B, certified near-root N, or complete general N2, X2, X0, M. No conclusion about a newly enlarged or materially different candidate is licensed by this exclusion alone.

First remaining construction obligation: a genuinely different admissible actual-response mechanism outside the excluded class must satisfy the complete original complex compatibility and yield an exact non-diagonal pair. For the uniqueness direction, the arbitrary original geometries outside this class remain to be handled. The impossible in-band continuation is closed, rather than retained as an open arrow.

FIRST_REPORT_003.md was frozen at 2026-10-20T20:10:09.8921459Z, SHA256 44a70e6d03219431988682b8e814dbe2881ae1aa149d67ff035d85bd9cf2b713. No later feedback or stronger main estimate was consulted. The source proof, original problem and C chart are sufficient to reproduce the mathematical reconstruction; no numerical program is needed. All prior outputs are preserved and checked against their manifests. The stage-003 read ledger, dependency graph and checksums record this exact scope. This is one targeted nonauthor review, not whole-target verification or a canonical-state promotion.
