# R005 B M007: exact physical incoming range and the full two-wall Cauchy relation

Status: AUTHOR_RESEARCH. This is a new operator reconstruction, not an exclusion theorem. It preserves all resonant kernels and the original single delta input. Test angular distributions define linear maps only; no auxiliary scattering experiment or free-density search is performed.

## 1. Objects, normals and spaces

Fix the original k>0 and two candidate legal smooth Jordan materials with `cl(D_-) subset D_+`. Put `A=D_+\cl(D_-)`, `G_-=R2\cl(D_-)`, and `Gamma_±=boundary D_±`. The normals nu_± point from their own material into fluid. Thus the annular outward normal is `-nu_-` on Gamma_- and `nu_+` on Gamma_+.

Let `L=Delta+k^2`, `Phi=(i/4)H_0^(1)(k|x-y|)`, so `L Phi=-delta`, and let S_± be the original single-layer potentials. Their normal jump in the material-to-fluid direction is

`partial_nu S q|ext-partial_nu S q|int=-q`.

Let E be the FULL complex weak Dirichlet eigenspace `ker(L:H1_0(A)->H^-1(A))`. Every phi in E is smooth up to both walls by the regularity argument in the fully read R002 I/INTERFACE_CHECK. The space is finite dimensional: an infinite L2-orthonormal sequence in E would have uniformly bounded H1 norms because its Dirichlet energy equals k^2 times its L2 norm; compactness of H1_0(A) into L2(A) would give an L2-convergent subsequence, contradicting orthonormality. This compactness argument deletes no eigendirection. No nonresonance assumption is made. Define

`T_-phi=partial_nu- phi`, `T_+phi=partial_nu+ phi`.

Both maps take E into smooth wall densities; T_- and T_+ are injective by the read smooth-wall Cauchy uniqueness argument. We never invert an annular Dirichlet problem at k.

For `g in D'(S1)` define the mathematical Herglotz map

`P_g(x)=<g(omega),exp(ik omega dot x)>`,

with complex-linear distribution pairing. Its restriction to any compact x-set is smooth, and it is an entire real-analytic Helmholtz solution. The ORIGINAL input is exactly `g=delta_d`, hence `P_g=p=exp(ik d dot x)` with coefficient one.

For the definition of the linear source map only, solve the exterior Dirichlet problem for `U_g=P_g+s_g`, with U_g=0 on Gamma_- and only s_g outgoing. Smooth trace data give the usual unique radiating solution. Put

`Q_- g=partial_nu- U_g`.

Equivalently `Q_-g=partial_nu- P_g-Lambda_-^out(gamma_- P_g)`, where the outgoing exterior DtN uses the SAME material-to-fluid normal. This exterior map exists at every real k>0; no interior Dirichlet DtN inverse is used.

## 2. The exact full annular single-layer identity

For phi in E write `q_-=T_-phi`, `q_+=T_+phi`. Zero extension gives, distributionally,

`L(phi 1_A)=q_- delta_Gamma- -q_+ delta_Gamma+`.

The sign follows from `L(phi 1_A)=-partial_nA phi delta_boundaryA`. Hence Green representation, or subtraction of outgoing fundamental solutions, gives

`S_+q_+-S_-q_-=phi 1_A` on the whole plane.               (2.1)

For the latter argument, the difference of the two sides is a global homogeneous Helmholtz distribution, becomes a smooth entire solution by interior regularity, and is outgoing outside a compact set. Its regular Fourier-Bessel expansion and the nonzero J/Hankel Wronskian force it to vanish. Thus (2.1) includes all resonant phi.

In particular the two outgoing layers agree in G_+ and in D_-. Define the actual annular-to-incident map

`Acal:E -> Sol_k(D_+),  Acal phi=(S_+T_+phi)|D_+`.        (2.2)

Here Sol_k denotes smooth Helmholtz solutions in the displayed open set. On D_- it also equals `S_-T_-phi`. This is the ORIGINAL interior branch of the layer, not the continuation of its exterior branch through Gamma_+.

Acal is injective. If its interior value is zero, the outer layer has zero wall value. Exterior Dirichlet uniqueness makes the outer layer zero outside D_+, too. Its normal jump then gives T_+phi=0, and Cauchy uniqueness in A gives phi=0. Interior resonance does not obstruct this argument because both the interior layer and the radiating exterior layer have been controlled.

## 3. Exact allowed incoming kernel as a physical range intersection

Let K be the distributions g whose two actual scatterers have the same full complex far field. Equivalently, by Rellich applied only to the outgoing difference, `U_g|Gamma_+=0`. The full annular equivalence in I/INTERFACE_CHECK gives

`K={g in D'(S1): Q_-g in T_-(E)}`.                       (3.1)

The equivalent interior-layer formulation is

`K={g in D'(S1): P_g|D_+ in Acal(E)}`.                   (3.2)

To prove the reverse implication in (3.2), suppose `P_g=Acal phi` on D_+. Set `U=P_g-S_-T_-phi` in G_-. Its scattered part is outgoing, its inner wall trace is zero by (2.1), and on A equation (2.1) gives U=phi. Thus its outer wall trace is zero. The normal jump also gives `partial_nu- U=T_-phi`, so no free density has been substituted for the actual source. Exterior uniqueness identifies U with the original solution for this input. The forward implication follows from the physical zero-extension identity on the outer material and (2.1).

Equality in (3.2) can equivalently be tested on the open inner material D_- and propagated inside connected D_+ by analyticity. It cannot be tested using only one Dirichlet trace when an interior kernel is present.

The map Q_- is injective on D'. If Q_-g=0, U_g has zero Cauchy data on the inner wall and hence vanishes in G_-. Then P_g=-s_g is outgoing outside a circle. In its every-index regular Fourier-Bessel expansion, a multiple of J_m would have to be a multiple of H_m^(1) on an interval for each m. Their nonzero Wronskian makes every coefficient zero, hence g=0. Therefore K is isomorphic to the subspace

`E_H={phi in E: Acal phi is the restriction of P_g for some g in D'}`.

Its finite dimension is a consequence, not an angular regularity statement.

## 4. Full Cauchy/Calderon relation and the resonance trap

For a pair of candidate wall densities put `W=S_+q_+-S_-q_-`. The two Dirichlet equations alone,

`gamma_- W=0`, `gamma_+ W=0`,                            (4.1)

are NOT equivalent to the annular density pair `(T_-phi,T_+phi)`. They only make W|A an annular eigenfunction. W may also be a nonzero interior Dirichlet eigenfunction in D_-. Its inner normal jump then gives

`q_-=partial_nu- W|A-partial_nu- W|D_-`,

so q_- need not equal the annular trace.

An exact relation retains the inner Cauchy condition

`gamma_- W=0`, `partial_nu- W|D_-=0`, `gamma_+ W=0`.      (4.2)

The first two imply W=0 in D_- by Cauchy uniqueness. The last implies W=0 in G_+ by exterior radiating uniqueness. The jumps now give q_-=T_-(W|A), q_+=T_+(W|A), and W|A belongs to the full E. Conversely every phi in E satisfies (4.2) by (2.1). This is the complete wall-realization constraint missing from an arbitrary analytic angular kernel. It uses neither invertibility of a single-layer boundary operator nor deletion of any interior eigenmode.

## 5. Every signed circular incoming source mode

Let C_R(o) enclose D_+. For g define `g_o=exp(ik omega dot o)g` and

`c_m^o=<g_o,exp(-im beta)>`, `a_m^o=i^m c_m^o`, for ALL m in Z.

Then `P_g(o+r e_theta)=sum_m a_m^o J_m(kr) exp(im theta)`. Distributional coefficients have polynomial growth, and the Bessel series converges on every compact set with derivatives. Conversely polynomial growth of these coefficients reconstructs a unique periodic distribution. Rapid decay is equivalent to a smooth angular density. Uniqueness uses all radii; no division by J_m at one resonant radius is allowed.

Let `B_Rg=(partial_r-Lambda_R^out)P_g` on C_R. The exact Wronskian calculation in the fully read interface gives

`(B_Rg)_m=-2i a_m^o/[pi R H_m^(1)(kR)]`, ALL m in Z.     (5.1)

Since H_m^(1)(kR) is nonzero for positive kR, the distributional range is exactly the sequences b for which `H_m^(1)(kR)b_m` has polynomial growth. Smooth incident densities require rapid decay of that multiplied sequence, not merely smoothness of b. Formula (5.1) retains the zero and negative modes.

For the actual single unit atom,

`H_m b_m=-2i exp(ik d dot o)i^m exp(-im alpha)/(pi R)`.   (5.2)

Thus the full recurrence and scalar normalization are

`H_(m+1)b_(m+1)=i exp(-i alpha)H_m b_m` for every m,

`H_0 b_0=-2i exp(ik d dot o)/(pi R)`.

These conditions use the prescribed direction and coefficient one. A recurrence alone leaves an arbitrary complex amplitude and is insufficient.

## 6. A genuine finite-radius Cauchy range, without assuming continuation

Put `Omega_R=B_R(o)\cl(D_-)`. Let E_R be the subspace of E consisting of phi admitting a Helmholtz extension u_phi in H1(Omega_R), with zero trace on Gamma_- and `u_phi|A=phi`. Such an extension, when it exists, is unique by interior continuation. Its existence is NOT assumed for arbitrary annular eigenfunctions. Define

`C_R phi=(partial_r-Lambda_R^out)u_phi|C_R`, in H^-1/2(C_R).

Then

`K=B_R^(-1)(C_R(E_R))`.                                (6.1)

Indeed actual fields give the forward inclusion. Conversely, if `C_R phi=B_Rg`, then `u_phi-P_g` has outgoing DtN data on C_R. Glue it to the unique radiating exterior Dirichlet solution there. The matching conormal traces give a global Helmholtz scattered field outside D_-; the total has the original inner zero trace and equals phi on A. Therefore g is in K. No inverse annular DN map is needed.

C_R is injective: zero b gives a radiating zero-Dirichlet exterior solution after the same gluing, hence zero everywhere. Thus (6.1) is an exact physical finite-dimensional range intersected with the precisely specified factorially smoothed angular source range. The inverse multipliers in (5.1) grow factorially in |m|. Neither Sobolev regularity of C_R phi nor finite dimensionality of C_R(E_R) implies rapid decay after this inversion.

## 7. Exact remaining arrow

The original exclusion would require that no phi in the actual E_R satisfy the COMPLETE sequence (5.2), or equivalently

`exp(ik d dot x)|D_+ notin Acal(E)`.

Equations (4.2) and (6.1) exhibit additional real two-wall PDE structure beyond an abstract smoothing kernel. They do not yet prove the required single-atom disjointness. Blanket claims `K subset C-infinity` or `K subset L2` are false even for actual two-wall geometry: the fixed R002 A/PHYSICAL_REGULARITY_BOUNDARY_002.md was subsequently acquired and read in full. Its complete physical kernel is the span of a finite equally weighted collection of at least four atoms, with a one-dimensional full annular eigenspace, and it excludes every individual atom. The fixed I/ATOMIC_SOURCE_EXTENSION_001.md and N2b/ANGULAR_REGULARITY_FAILED_STEP_005.md were also acquired and read in full. Their precise scopes are preserved; no new physical construction is made here.

Next tests concern the actual conjugation/radiation relation and the first-order annihilators of the single prescribed plane. Their purpose is to identify an added coercive or range constraint, not to repackage finite dimension as regularity. This draft is therefore a complete operator entrance with one explicit unproved single-atom range arrow, not a new uniqueness proof.

## Reading and reproduction

Bearing supplied bodies fully read: R002 `lanes/I/INTERFACE_CHECK.md` and R001 `math/ROOT_FULL_SOURCE_RADIATION_001.md`; the present layer sign and range implications are derived above. Native search 003 returned no applicable theorem and none was imported. Reproduce the zero-extension signs, both source branches, the inner Cauchy condition omitted by (4.1), every-index Wronskian, and the exterior DtN gluing. No numerical truncation, altered physical illumination, free density optimization, hidden-fluid identification or resonance exclusion is used.
