# Mechanism P: exact real adjoint conditions and retained-shell obstruction

Terminal verdict: **CHECKPOINT**. No nonzero physical annihilator has been constructed, and no general exclusion has been proved. The report completes the assigned bounded support analysis, with exact conditional identities and a fully physical test family. The original inverse-obstacle problem remains unresolved.

RH_MODE=RETHLAS_ONLY. Same single reused bounded support, gpt-6-astra / ultra requested; effective backend identity UNVERIFIED. No new agents, model sessions, verifier calls, numerical campaign, or control-state edits. Outputs are confined to this `adjoint_support/` directory and append-only native memory.

## 1. Exact physical input and scope

Fix the original k>0 and d in S2, with incident field p(x)=exp(ik x dot d), coefficient exactly one. Let B,C be nonempty bounded smooth physical obstacles with disjoint closures, and assume their union has connected exterior

\[
G_*=\mathbb R^3\setminus(\overline B\cup\overline C).
\]

All normals nu_B,nu_C point out of their obstacles into the fluid. Write

\[
U_*=U_{B\cup C}=p+u_*^s,\qquad g=\partial_{\nu_C}U_*.
\]

For a smooth REAL normal velocity rho on Gamma_C=boundary(C), define w by the exact stipulated response problem

\[
(\Delta+k^2)w=0\text{ in }G_*,\qquad
w|_{\Gamma_B}=0,\qquad w|_{\Gamma_C}=-\rho g,
\qquad w\text{ outgoing},
\tag{1.1}
\]

and T rho=partial_nu_B w. This report takes (1.1) as the task's definition of the response map. It does not claim a new shape-differentiability theorem for multiple components.

For a smooth complex dual trace z on Gamma_B let v be the unique outgoing solution with

\[
v|_{\Gamma_B}=\overline z,\qquad v|_{\Gamma_C}=0,
\qquad q=\partial_{\nu_C}v.
\tag{1.2}
\]

Classical smooth traces suffice for every proof below. The identities extend to compatible Sobolev trace/dual spaces by continuity, but no particular rough-space kernel classification is asserted.

Whenever the shell projection is used, an ADDITIONAL original-admissible A with closure(A) contained in B is retained. Put

\[
\Omega=B\setminus\overline A,
\qquad
\mathcal E_k(\Omega)=\{\phi\in H^1_0(\Omega):(\Delta+k^2)\phi=0\},
\]

\[
N_\Omega=\{\partial_{\nu_B}\phi|_{\Gamma_B}:\phi\in\mathcal E_k(\Omega)\}.
\tag{1.3}
\]

The eigenspace and N_Omega are complexified real spaces. This is the shell normal space in the parent's mechanism, NOT the interior eigenspace of the filled obstacle B. The inner wall Gamma_A is never erased. Assume G_{A union C} is connected as required for its physical field.

## 2. The bilinear adjoint identity, including its sign

For w,v in (1.1)-(1.2), Green's second identity gives

\[
\int_{\Gamma_B\cup\Gamma_C}
\big(v\partial_\nu w-w\partial_\nu v\big)\,dS=0.
\tag{2.1}
\]

To check the exterior step, apply the identity on G_* cut off by a large sphere. Its inner domain normal is -nu. The large-sphere bilinear Wronskian tends to zero: both fields have outgoing expansions e^{ikr}f(omega)/r+O(r^{-2}), and the leading ik and -1/r radial terms cancel in v partial_r w-w partial_r v. The remaining integrated term is O(r^{-1}). No conjugated outgoing field is used in this cancellation.

On Gamma_B, v=conjugate(z) and w=0. On Gamma_C, v=0 and w=-rho g. Therefore

\[
\boxed{\quad
\operatorname{Re}\int_{\Gamma_B}\overline z\,T\rho\,dS
=-\int_{\Gamma_C}\rho\,\operatorname{Re}(gq)\,dS.
\quad}
\tag{2.2}
\]

This confirms the proposed sign and the absence of an additional conjugation on g or q.

## 3. Exact annihilator criterion; what it does and does not imply

By the fundamental lemma for arbitrary smooth real rho, z annihilates T exactly when

\[
\boxed{\operatorname{Re}(gq)=0\quad\text{on all of }\Gamma_C.}
\tag{3.1}
\]

This undivided equation remains the criterion at every zero of g. Writing g=a+ib and q=c+ie, it is the single real equation ac-be=0. It is not q=0 and is not a full complex Cauchy condition.

The zero set of g has no relatively open patch. Otherwise U_* has zero Dirichlet and Neumann data on that patch. Extending by zero through a local obstacle chart gives a distributional Helmholtz solution across the patch, and interior analytic unique continuation forces U_*=0 in connected G_*. This contradicts U_*=p+O(1/|x|) at infinity. The same argument shows that a nonzero v cannot have q=0 on a relatively open C patch.

On the open set {g!=0}, (3.1) can be expressed as

\[
q=i a_0\overline g,\qquad a_0\text{ real}.
\tag{3.2}
\]

This is only a local re-expression. Smoothness or boundedness of a_0 at zeros of g is NOT asserted. A globally valid algebraic version uses the smooth real h=Im(gq):

\[
gq=ih,\qquad |g|^2q=ih\overline g.
\tag{3.3}
\]

Those identities do not manufacture an outgoing solution from prescribed h. The global Cauchy compatibility is part of (1.2), not a consequence of (3.1).

For clarity, the complex map z -> q is injective: q=0 on C, together with v=0 there, gives v=0 in G_* and hence z=0. This complex injectivity does not imply that the REAL composition z -> Re(gq) is injective.

### Constant multiplier exclusion, recorded only as an entry check

Suppose q=i a_0 conjugate(g) on one nonempty open C patch with a_0 a real constant. The fields v and i a_0 conjugate(U_*) have matching zero Dirichlet data and matching normal data there, and both satisfy Helmholtz. Boundary Cauchy continuation and connectedness give

\[
v=i a_0\overline{U_*}\quad\text{throughout }G_*.
\]

If a_0!=0, the right side has order-one plane-wave behavior at infinity, whereas v=O(1/|x|). This is impossible. If a_0=0, Cauchy uniqueness gives v=0. Thus no nonzero annihilator is supplied by a constant anti-conjugate multiplier, even on an open patch. The parent independently obtained this entry-level exclusion; it is not presented as the main advance.

## 4. A fully physical response family that automatically respects the shell projection

Retain A and Omega from Section 1, and let

\[
U_0=U_{A\cup C},\quad
V=U_0-U_*,\quad
F=U_0|_{\Gamma_B},\quad
\delta g=\partial_{\nu_C}U_0-g.
\tag{4.1}
\]

These are two ACTUAL fields for exactly the same fixed coefficient-one plane. In G_*, their difference V is outgoing and satisfies

\[
V|_{\Gamma_B}=F,\qquad V|_{\Gamma_C}=0.
\tag{4.2}
\]

For any complex constant lambda define

\[
v_\lambda=\lambda V,\qquad
z_\lambda=\overline{\lambda F}.
\tag{4.3}
\]

Every boundary and radiation condition in (1.2) is now exact, with no fitted source or arbitrary replacement incidence.

Moreover,

\[
z_\lambda\perp N_\Omega.
\tag{4.4}
\]

Indeed U_0 solves Helmholtz in Omega and is zero on Gamma_A. For phi in E_k(Omega), Green's identity on Omega gives, with the domain normal -nu_A on the inner wall,

\[
0=\int_{\Gamma_B}U_0\partial_{\nu_B}\phi\,dS
-\int_{\Gamma_A}U_0\partial_{\nu_A}\phi\,dS
=\int_{\Gamma_B}F\partial_{\nu_B}\phi\,dS.
\tag{4.5}
\]

Since conjugate(z_lambda)=lambda F, (4.5) proves complex Hilbert orthogonality and hence the real orthogonality as well. No simplicity of the shell eigenvalue is used.

### The remaining whole-wall test is exact and parameter-independent

Define the actual complex function

\[
Q(x)=g(x)\,\delta g(x),\qquad x\in\Gamma_C.
\tag{4.6}
\]

Then z_lambda is an annihilator exactly when

\[
\boxed{\operatorname{Re}(\lambda Q)=0\quad\text{everywhere on }\Gamma_C.}
\tag{4.7}
\]

If V is not identically zero, Q is not identically zero. For if Q=0, the density of {g!=0} gives delta g=0 everywhere by continuity; (4.2) and Cauchy uniqueness on C then give V=0 in G_*.

For nonzero Q, there exists a nonzero constant lambda satisfying (4.7) if and only if

\[
\boxed{\operatorname{Im}\big(Q(x)\overline{Q(y)}\big)=0
\quad\text{for every }x,y\in\Gamma_C.}
\tag{4.8}
\]

The necessity is that all Q-values lie in the real line i lambda^{-1} R. Conversely choose one x_0 with Q(x_0)!=0. Equation (4.8) makes every Q(x) a real multiple of Q(x_0); taking lambda=i conjugate(Q(x_0)) proves (4.7). No division by a function at its zeros occurs. The admissible constants, if they exist, form a one-dimensional real line. This is a whole-wall condition on the complete actual fields, not a finite determinant or angular truncation.

If V=0, then F=0 and every z_lambda in this family is zero; the family does not turn an already equal-field pair into a nonzero dual witness.

The test (4.8) has not been established or excluded for an actual nontrivial A,B,C. It is a precise reduction for this physical family, not a successful annihilator construction.

### Why the simpler removed-B candidate need not be projected

The earlier candidate lambda(U_C-U_*) is also a legitimate outgoing field with zero C trace. However U_C is generally nonzero on Gamma_A. In place of (4.5) one gets

\[
\int_{\Gamma_B}U_C\partial_{\nu_B}\phi\,dS
=\int_{\Gamma_A}U_C\partial_{\nu_A}\phi\,dS,
\tag{4.9}
\]

whose right side need not vanish. Discarding that term would silently replace the shell normal space by the filled-B one. The retained-A family (4.3) repairs this issue exactly.

## 5. The projected PRIMAL kernel: the exact removable-outer-wall criterion

This is a different question from the annihilator in Sections 2-4. Let P_Nperp denote orthogonal projection off N_Omega. For a smooth real rho,

\[
P_{N_\Omega^\perp}T\rho=0
\quad\Longleftrightarrow\quad T\rho\in N_\Omega.
\]

The following is the correct gluing equivalence.

**Claim.** T rho belongs to N_Omega if and only if the field w from (1.1) has an outgoing Helmholtz continuation W to G_{A union C} such that

\[
W|_{\Gamma_A}=0,\quad
W|_{\Gamma_B}=0,\quad
W|_{\Gamma_C}=-\rho g,
\quad W|_\Omega\in\mathcal E_k(\Omega).
\tag{5.1}
\]

Here Gamma_B is an interior zero surface of the continued fluid domain. It is not a remaining physical boundary of G_{A union C}.

**Proof.** If T rho=partial_nu_B phi for phi in E_k(Omega), define W=phi in Omega and W=w in G_*. The value traces on Gamma_B both equal zero. Their derivatives in the SAME geometric direction nu_B agree by the definition of T rho. In a distributional integration by parts the two interface contributions therefore cancel. Elliptic regularity gives a smooth Helmholtz solution across Gamma_B. Its outgoingness is unchanged at infinity, its trace on Gamma_A remains zero, and its C trace is the one in (1.1). Conversely, a field W as in (5.1) restricts in G_* to the unique outgoing solution w of (1.1); the matched normal derivative on Gamma_B is the normal trace of its interior shell eigenfield, so T rho lies in N_Omega. This proves both directions.

There is no analytic-continuation assumption on an arbitrary shell eigenfunction in this proof: the extension is supplied by the actual w only if its complete Cauchy data match. The construction fills Omega alone. If W is extended by zero across Gamma_A, its local distributional equation retains the normal layer

\[
(\Delta+k^2)(1_{G_{A\cup C}}W)
=(\partial_{\nu_A}\phi)\,\delta_{\Gamma_A}
\quad\text{near }\Gamma_A.
\tag{5.2}
\]

Thus W is not an entire outgoing Helmholtz field merely because the B interface was removed. Erasing the A layer is the first false line in that tempting Rellich argument.

For comparison, T itself is injective on smooth REAL rho. If T rho=0, w has zero Cauchy data on B and therefore is zero in G_*. Hence rho g=0 on C. A nonzero smooth rho would be nonzero on an open C patch, forcing g to vanish on that patch, which Section 3 excludes. This unprojected injectivity does not prove projected injectivity.

The simple-shell-eigenspace constant-phase obstruction remains a known compatibility diagnostic, not a new physical advance. If a continued W in (5.1) is a fixed complex multiple of a real eigenfunction on one open shell component, real unique continuation makes W constant-phase throughout connected G_{A union C}. A constant-phase outgoing Helmholtz field is zero: after rotating it to be real, the Sommerfeld condition forces its far field to vanish, and Rellich uniqueness applies. Multiplicity at least two can avoid that elementary constant-phase step; no further exclusion is supplied here. This report does not infer an entire extension of a general smooth shell eigenfunction.

## 6. Hostile transfer checks and the exact unresolved compatibility

The explicit polynomial annihilators in phase056 used a spherical Cauchy field between an inner obstacle sphere and an enclosing target sphere. That field was joined to an outgoing exterior field on the target, retaining a layer on the ENTIRE enclosing sphere and generally a nonzero target trace. This is why that old construction was valid in its own source model.

It does not directly produce (1.2) for a disjoint physical B and C. Turning the enclosing source sphere into the complete boundary of the filled physical B would place C inside B. Turning it into a physical shell produces the wrong connected-exterior geometry. Replacing the whole enclosing source layer by a remote disjoint B is an additional exact exterior-continuation problem; density or approximation of fields from B does not give that exact replacement. These are physical domain and source-support failures, not merely missing matrix ranks.

Nor does choosing q=i a_0 conjugate(g) locally solve that problem. Equation (3.1) supplies only one real relation between two real normal components. Constant a_0 is excluded by Section 3; variable a_0 cannot be differentiated as a constant or removed by Cauchy uniqueness. At g=0 the undivided condition has still less pointwise content. An arbitrary choice of real a_0 is not asserted to have even a smooth local Cauchy continuation, much less the one global outgoing continuation with sources confined to the B boundary.

The actual family (4.3) avoids all those radiation/source-support defects, but leaves the strong and unproved actual whole-wall condition (4.8). The shell kernel criterion (5.1) likewise avoids a false eigenfield extension, but leaves a nonzero outgoing field that must simultaneously satisfy the real boundary relation W=-rho g on all C and the full shell eigenfield compatibility at B. Neither condition has been solved here.

## 7. Actual exposure, sources, and rejected work

Read inside this workspace: the original problem; the local immediate-conclusions and counterexample skills; the relevant adjoint/source portions of phase055/DERIVATION.md and phase056/DERIVATION.md; the corrected wording and normal-layer discussion exposed from phase056/P2.md; phase056/ATTACK.md's retained common-component calculation. These are historical author material, not premises accepted from a verifier verdict. The current identities are proved above.

An actual native `search_arxiv_theorems` query returned unrelated or insufficient results, including generic Green identities, but no applicable real-annihilator classification. None was imported. A targeted primary-source web check located A. Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9 (1993), 81-96, DOI 10.1088/0266-5611/9/1/005; the paper is already present inside phase055/KIR93.pdf and its text. This is provenance for the response context only; the report does not import a theorem from it or extend its hypotheses. [Primary paper](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

The initial proposed differential-symmetry route did not provide a nonzero outgoing annihilator. A small-sphere phase expansion was considered but stopped at the parent's instruction before any numerical or geometric campaign or claimed asymptotic theorem. It is not used as evidence. An initially discussed filled-B projection was corrected before the final argument: the intended space is the shell (1.3), and the complete A boundary term is retained in (4.9) and (5.2). The parent's warning that the multiplicity diagnostic is old compatibility is preserved explicitly.

Reproduction consists of checking the three Green/gluing calculations (2.2), (4.5), and (5.1), then the all-point phase-line equivalence (4.8). There is no finite residual, truncation, or floating-point computation to reproduce. Raw retrieval output, input hashes, state delta, dependency graph, and checksums accompany this report.

## 8. First unsupported physical arrow

The precise first open arrow is:

> The actual undivided variable-phase condition Re(g partial_nu v)=0 on every C wall, with v=0 there, can be realized by a nonzero globally outgoing v whose only free boundary data are on the disjoint physical B; or these exact global compatibility conditions force v=0.

The constant multiplier fails, and the physical residual family reduces the question to (4.8), but neither resolves this arrow. No kernel/cokernel classification, real surjectivity, bounded inverse, nonlinear correction, or original equal-data obstacle pair is claimed.
