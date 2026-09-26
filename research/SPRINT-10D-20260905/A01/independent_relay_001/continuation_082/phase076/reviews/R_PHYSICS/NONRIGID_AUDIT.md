# Independent audit: post-submission nonrigid compensation threshold

Terminal verdict: CHECKPOINT.

## Exact object and finding

Reviewed complete file:
phase_076/POST_SUBMISSION_NONRIGID_COST.md

SHA256:
cec75c4696fbb823551f6a5708a10f570b16e960323e55747a0e2c27f7db9809

Reviewer: C082 R_PHYSICS; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra/ultra; backend identity UNVERIFIED. This is a separate informal nonauthor audit, OUTSIDE frozen req1. No service result is inherited.

No gap was identified in the exact conditional threshold and quotient statements. The variable-coefficient commutator, complete rough-domain pairing, fixed-plane physical shape dependence, sign, and constants check as detailed below. This does not settle the original inverse problem.

The dependency boundary is the complete comparison-domain, scattering and rough-cutoff proofs already read in P_DRAFT1.md, SHA256 7b31816287f930aca1b9d201b8df7e8fae9f2c8d2002694425a9fd7afd419c15. This audit uses their mathematical arguments, not any verifier status.

## 1. Actual common smooth deformation

X is a real smooth vector field on a neighborhood of the bounded geometry and is extended compactly. Thus DX is globally bounded. For |t| ||DX||_infinity<1, Phi_t=Id+tX is injective by the Lipschitz estimate and surjective by solving x=y-tX(x) via contraction. Its derivative is invertible everywhere, so it is a smooth global diffeomorphism.

Consequently both actual moved obstacles remain bounded, open, one-sided smooth, and with connected exterior. The same invertible map preserves distinctness and all components. This applies to one COMMON ambient X; it does not encompass every independently prescribed pair of wall motions.

The original plane p is fixed during the deformation. The actual direct problem is solved on each moved obstacle. No anisotropic or nonlinear pullback of an old field is falsely declared to solve the unchanged Helmholtz equation.

The smooth-dependence argument from the affine case extends as stated. In the boundary pullback the correct source factors are

    J_t(y)=det(DPhi_t(y)) |DPhi_t(y)^(-T)nu(y)|,
    nu_t(Phi_t y)=DPhi_t(y)^(-T)nu(y)/|DPhi_t(y)^(-T)nu(y)|.

The transformed distance uses Phi_t(x)-Phi_t(y), not a frozen linear approximation. For the double-layer singularity, write

    Phi_t(x)-Phi_t(y)
      =DPhi_t(y)(x-y)+O(|x-y|^2).

The leading normal contraction equals
nu(y).(x-y)/|DPhi_t(y)^(-T)nu(y)| and is already second order on the smooth original surface; the remainder has the same order. Smooth parameter derivatives retain these uniform cancellations. The same weakly singular mapping estimates and invertible combined-field operator therefore give local shape differentiability in the necessary compact and up-to-own-wall smooth norms.

At fixed k, the Eulerian w_j is the derivative of the outgoing scattered part, because p is independent of t. Differentiating its fixed-sphere representation proves outgoingness and the ordinary derivative far field. Its whole wall trace is -(X.nu_j)q_j. The material field z_j=w_j+X.grad U_j is zero on the whole own wall, and is NOT asserted outgoing.

## 2. Exact commutator and integration indices

Write L=Delta+k^2, u_i=partial_i u, and u_ij=partial_i partial_j u. The pointwise identity in the actual exterior is

    L z=(Delta X_i)u_i+2(partial_j X_i)u_ij.

Repeated indices are summed. No term involving k^2 X.grad u remains because Lu=0 and Lw=0.

Let I be the integral of this source against conjugate(u) over Omega. The clean two-step calculation is

    I
      = integral partial_j[(partial_j X_i)u_i] conjugate(u)
        + integral (partial_j X_i)u_ij conjugate(u)
      = -integral (partial_j X_i)u_i conjugate(u_j)
        -integral (partial_i partial_j X_i)u_j conjugate(u)
        -integral (partial_j X_i)u_j conjugate(u_i).

Since partial_i partial_j X_i=partial_j(div X), and the first and third terms combine symmetrically,

    I=-2 integral sym(DX) grad u . grad conjugate(u)
      -integral grad(div X).grad u conjugate(u).

This has the same sign and index contraction as the author formula. In particular neither a skew term nor an uncontrolled Delta Y term survives. The cancellation is an identity, not an estimate assuming small higher derivatives.

These integrations use conjugate(u) in H01(Omega), approximated by compact tests. The other coefficients and the first two derivatives of the ACTUAL U2 are bounded on this bounded region by original-wall regularity. Hence each required vector field lies in H1(Omega) and each divergence lies in L2; integration against the H01 approximation is legitimate. No surface integral over rough boundary(Omega) is used.

## 3. The divergence-weighted eigenfunction test

Because div X is smooth with bounded first derivatives on closure(Omega), multiplication by div X maps H01(Omega) into itself. Indeed multiply a compactly supported smooth approximation to u by div X and pass in H1.

The weak eigenfunction equation tested with (div X)u therefore gives exactly

    integral grad(div X).grad u conjugate(u)
      =-integral div X (|grad u|^2-k^2|u|^2).

No boundary flux or phase term has been discarded. The identity also shows the left side is real, although that was not obvious before the test. Thus

    B(z,u)=-I
      = integral [2 sym(DX) grad u . grad conjugate(u)
                  -div X (|grad u|^2-k^2|u|^2)]
      =Q_X(u).

The symmetric real matrix makes the gradient quadratic expression real even for complex u. Hence Q_X is real.

## 4. Why matched physical derivatives force Q_X=0

Under the hypothetical original matched data, U1=U2 on E only. If the complete derivative far fields match, outgoing Rellich and continuation give w1=w2 on E. The COMMON X then gives z1=z2 on E.

Both material fields have complete own-wall zero trace. The same own-wall/other-exposed-wall argument makes z2 zero on all of boundary(Omega), including all original-wall pieces. Its own-wall first-order zero extension is Lipschitz. The distance cutoff gives z2 in H01(Omega), just as for u. Hidden common-fluid components remain in Omega.

Now the eigenfunction equation gives B(z2,u)=0 by Hermitian symmetry. The preceding exact identity proves Q_X(u)=0.

Outgoingness is used only for the Eulerian difference w1-w2. It is not assumed for the material fields. Nor is the zero extension treated as a source-free second-order Helmholtz field through a solid.

## 5. The stated sufficient constant

Let X=Mx+b+Y on Omega, S0=sym M>=s I, and epsilon=sup_Omega ||sym DY||_op. By the exact energy identity,

    integral |grad u|^2=k^2 m^2,       m=||u||_2>0.

The constant affine divergence tr M multiplies a zero integral. Thus

    Q_(Mx+b)(u)=2 integral S0 grad u . grad conjugate(u)
               >=2s k^2 m^2.

Pointwise,

    |div Y|=|tr(sym DY)|<=3 epsilon,
    |sym DY grad u . grad conjugate(u)|<=epsilon |grad u|^2.

Therefore

    |Q_Y(u)|
      <=2 epsilon integral |grad u|^2
        +3 epsilon integral (|grad u|^2+k^2|u|^2)
      =8 epsilon k^2 m^2.

It follows that

    Q_X(u)>=(2s-8 epsilon) k^2 m^2.

The strict assumption epsilon<s/4 makes this positive, contradicting derivative matching. The constant is a valid sufficient bound. This audit neither optimizes it nor treats 1/4 as a sharp physical threshold.

For unit common dilation, s=1, exact first-order compensation by such a common perturbation therefore requires epsilon>=1/4. The norm is the symmetric ambient strain on the actual Omega. It is not a norm of separate wall normal speeds, not an intrinsic norm independent of the chosen extension, and not a global endpoint estimate.

## 6. Quotient lower bound without derivative matching

Without matched derivative data, z2 remains in H1(Omega), while u remains in H01(Omega). The same commutator calculation still gives B(z2,u)=Q_X(u). For every h in H01,

    B(h,u)=0,
    |Q_X(u)|<=||z2-h||_k ||u||_k
              =sqrt(2)k m ||z2-h||_k.

Taking the infimum gives

    dist_k(z2,H01(Omega))>=|Q_X(u)|/(sqrt(2)k m)
                         >=sqrt(2)(s-4 epsilon)k m

in the stated positive regime. The factors agree with the affine and pure-dilation special cases. This is a rough quotient boundary-class bound, not a normal-surface formula or a uniform L2 far-field inverse estimate.

## 7. Hostile checks and physical limitations

1. X=x reproduces Q=2k^2m^2 and z=k partial_k U for actual dilation. This agrees with the complete A3 frequency calculation.
2. Common rigid motions have sym DX=0 and div X=0, so Q=0. Translations, and rotations preserving d, have the expected conditional equal-data covariance.
3. Y=-Mx-b gives X=0 and epsilon=||S0||>=s. The smallness assumption correctly excludes this cancellation.
4. A reviewer-derived ancillary test is a smooth nonaffine velocity supported in a ball strictly inside the canonical directed defect and away from BOTH old walls. The obstacle sets remain unchanged for small t, w_j=0, and X.grad u is compactly supported in Omega, giving Q_X=0 by the same weak identity. This is an interior reparametrization diagnostic, not an actual counterpair or a new geometric wall motion. It illustrates why nonzero nonaffine ambient velocity alone cannot imply data separation. It is recorded for independent checking and is not a separately accepted reviewer-authored theorem or a dependency of the audit finding.
5. Different velocities X1,X2 would leave the additional term (X1-X2).grad U in the comparison of material fields on E. The present zero-trace argument cannot delete it. A common field is essential.
6. Large or indefinite nonrigid corrections may pass Q_X=0 without satisfying complete derivative-data matching. The identity is necessary, not sufficient.
7. No equality-preserving deformation path or actual original same-data pair has been constructed. A nonzero derivative can coexist with an isolated base equality.

## First open arrow and reproduction

Exactly one first open arrow remains toward the original problem:

    these conditional derivative/cost restrictions exclude or realize
    an isolated original same-frequency coincidence under unrestricted
    admissible real geometric correction.

The report supplies no such implication. Original alternatives remain unresolved.

Reproduce the audit by the two indexed integrations above, the H01 multiplier test, the elementary 8 epsilon estimate, and the actual shape/trace comparison inherited from the bound complete selected proof. An actual native theorem search for the nontrivial weak commutator claim returned unrelated results; none was imported. No numerical or verifier evidence is asserted.
