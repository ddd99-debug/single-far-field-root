# B2-SHELL/v2: actual two-phase feedback incompatibility

This closes the tested v2 attempt negatively at its exact source and geometry. It does not close C122, does not exclude a further substantially changed device, and is not claimed as a new general theorem. The underlying actual two-phase/eigenspace-capacity mechanism is old; nearest-prior classification belongs to M/E. The finite profile and bound below are actually reconstructed here, rather than inferred from an old verdict.

## Hypotheses and exact claim

Take precisely the two complete smooth solid tori in DERIVATION_004_FINITE_REPROFILE.md and their original coefficient-one p=exp(i z). Include all own walls, caps, lips, transitions, chamber relations, two actual exterior loads and outgoing scattered parts from DERIVATION_005. Claim: these two fixed v2 materials cannot have equal complete complex far fields. This concerns an actual substantial finite reprofile, not a neighborhood argument at v1 or a prescribed port illumination.

## 1. The real outer discrepancy pocket and its whole zero trace

The geometry proof in 004 gives connected common fluid E. Let Q=D2\closure(D1), the outer discrepancy pocket, and let Q' be its meridional cross-section. For each |z|<11/2 its radial interval is

    max(c(|z|), b(|z|)+4) <rho<c(|z|)+4.             (S1)

This pocket is connected. At the two intersection rings its boundary consists of transverse smooth sheets meeting at a right angle; elsewhere it is a smooth piece of one of the actual walls. It is thus a bounded Lipschitz domain, with no unexamined cusp. It lies wholly in G1; only U1 is used inside it.

Assume equal full far fields. Outgoing spherical expansion and connected continuation give U1=U2 on E. On the part of partial Q belonging to Gamma1 the own trace U1=0. On the part belonging to Gamma2, equality from actual accessible E and U2=0 give U1=0. The two rings are trace-null sets; the full Lipschitz trace therefore vanishes. U1 is H1(Q), including its edges, and the trace-kernel theorem yields U1 in H01(Q). Its weak equation is

    int_Q grad U1.grad bar(v) = int_Q U1 bar(v),
    for every v in H01(Q).                          (S2)

This is the usual actual-pocket step proved here for this Lipschitz finite geometry. No hidden common fluid, source through solid, comparison Cauchy data chosen independently, or simple eigenvalue assumption is used.

## 2. The actual unit plane needs two independent real eigenfunctions

Rotations about z preserve D1 and p, so exterior uniqueness proves U1 is exactly axisymmetric. Both Re U1 and Im U1 are therefore real axisymmetric eigenfunctions in (S2).

They are linearly independent over R on Q. Otherwise a nontrivial real combination a Re U1+b Im U1 would vanish on the open Q. Interior unique continuation through the connected own exterior G1 would make it vanish everywhere. On the axial sequence z_n=z_*+2pi n tending to infinity choose z_* with a cos(z_*)+b sin(z_*)!=0. The unchanged physical asymptotic U1=exp(i z)+O(1/r) then contradicts that vanishing. This uses the actual coefficient-one plane, not two freely supplied chamber phases.

Hence eigenvalue 1 must have REAL multiplicity at least two in the AXISYMMETRIC Dirichlet problem on Q. Nonzero azimuthal modes cannot supply those missing eigenvectors: their physical coefficients are zero by the exact symmetry argument. All modes remain in the full solver; this is a source selection rule.

## 3. A full spectral capacity bound, not a finite-mode approximation

For every point of Q,

    37/8<rho<71/8,   -11/2<z<11/2.                 (S3)

Indeed, while h>=2 the lower endpoint in (S1) is c=m+h>=21/8+2=37/8. When h<2 it is b+4=m-h+4>37/8. The upper endpoint is c+4<=21/8+1/8+17/8+4=71/8. Thus Q' is contained in the rectangle I=(37/8,71/8)x(-11/2,11/2), of radial width W=17/4 and axial length 11.

For an axisymmetric u in H01(Q), the unitary gauge v=sqrt(rho)u identifies its form (apart from the constant 2pi) with

    int_Q' [|grad v|^2 - |v|^2/(4rho^2)].

Zero extension into I and rho>=37/8 give the form lower bound by the rectangular Dirichlet operator

    -Delta_I -16/1369.                              (S4)

Its COMPLETE spectrum, counting multiplicity, is

    mu_(n,l)=pi^2[16 n^2/289+l^2/121]-16/1369,
    n,l=1,2,... .                                   (S5)

Every pair except possibly (1,1),(1,2) has mu>1. For n=1,l>=3, using pi>3 gives

    mu >=9(16/289+9/121)-16/1369>1.

An elementary rational verification is 144/289>49/100, 81/121>66/100 and 16/1369<2/100, giving a lower bound >113/100. For n>=2 and any l>=1, already 9(64/289)-16/1369>1. Therefore the rectangle has AT MOST TWO eigenvalues <=1. This bounds the entire infinite tail by monotonicity in n,l; no higher mode has been discarded.

The min-max principle follows directly by minimizing the Rayleigh quotient over finite-dimensional subspaces. Zero extension maps each such subspace of H01(Q') into H01(I) and the inequality (S4) lowers all its Rayleigh quotients. Consequently

    lambda_3^axis(Q) >= lambda_3(-Delta_I-16/1369)>1. (S6)

Independently, the actual trial function in 004 belongs to this same axisymmetric space and proves lambda_1^axis(Q)<1. It is the outer trial rectangle (39/8,69/8)x(-4,4), not a surrogate material or altered source. Therefore

    lambda_1^axis(Q)<1<lambda_3^axis(Q).             (S7)

There is room for at most ONE eigenfunction at eigenvalue 1. Its position or simplicity was never assumed; (S7) proves that multiplicity bound at this value.

## 4. Consequence for the ACTUAL full feedback

The two real eigenfunctions forced by the original p in section 2 contradict (S7). Hence equality of complete far fields is impossible for this exact finite v2 pair. In particular the actual complete port systems (F1), with their whole chamber kernels and fixed b1,b2, cannot reconstruct R=0. Changing algebraic port variables, retaining more transverse modes, or eliminating a full block cannot repair this contradiction without changing the physical geometry or source.

This is more information than failure of a chosen transfer inverse: it rejects the full matching antecedent for this actual pair. It supplies no positive numerical lower bound for ||R|| and no uniform bound over deformations. Its general mechanism is an old source/multiplicity screen, so it must not be promoted to a new CB bridge merely because its concrete geometry and arithmetic are current.

## First open arrow and exact handoff

The one further finite candidate authorized for this B2 attempt has now been tested and rejected. Its positive geometry, lambda_1<1 calibration, complete tube bound and p-preserving defect calculation remain useful failure records. The exact first obstruction is the source-required two-dimensional eigenspace versus the proved capacity (S7), not the original .5 thin pocket and not the dual-cylinder Bessel test.

The construction arrow still open for the SAME physical chamber/two-tunnel family is a real finite reprofile whose ACTUAL source-generated full feedback reaches zero; any next profile must first escape this paid two-phase capacity constraint and then pay the whole exterior/chamber feedback. Merely crossing another eigenvalue, losing (S6), or enlarging another radius is not that arrow. B2 does not start another geometry or descendant here; the existing lead decides concentration/reassignment within the same C122 window. This author mechanism boundary is not batch closeout.

Reproduce S1-S7 from the explicit 004 profiles, the all-wall original field and the exact rectangular eigenbasis. Only elementary rational inequalities and analytic spectral comparison are used. No floating calculation, spectral scan, numerical continuation or approximation to the actual scattered field was run. Evidence status: AUTHOR_RESEARCH, NOT_SUBMITTED, NOT_FORMALIZED.
