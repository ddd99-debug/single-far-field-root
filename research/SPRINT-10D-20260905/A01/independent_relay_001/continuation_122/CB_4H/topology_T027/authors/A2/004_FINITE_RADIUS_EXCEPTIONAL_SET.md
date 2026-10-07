# A2 global radius consequence of the actual-source constraint

CLAIM_ID=A2-FINITE-RADIUS-002, version 001. A corollary of 002 plus a proved strict domain-monotonicity argument. It is not a response gain, a complete torus exclusion, or a CB terminal result.

## Statement

Fix k,L=4/k and one inner torus (a1,b1,z0,tau1). Fix the outer centerline parameters (b2,z0,tau2), keeping the SAME z0. Only the outer real radius a varies in

    a1+A_delta < a < L.

For any a in this interval let Omega(a)=D(a,b2,z0,tau2)\closure(D1), retaining its actual full Euclidean shell operator. There are only finitely many radii a at which the two ORIGINAL coefficient-one plane far fields can be equal. Their number is at most floor(N_box/4), where

    B=k|b2|,
    N_box=# { (n1,n2,n3) in positive integers^3:
       pi^2[(n1^2+n2^2)/256+n3^2/(4(B+4)^2)] < 1 }.

At the A1 corrugation magnitude |b2|=L/3, the elementary bound N_box<=32 gives at most EIGHT such radii on the entire finite allowed interval. This says neither that any candidate radius exists nor that eight source-compatible roots exist. Each possible radius must also meet the full source-generated range condition 002 (A2.4).

The statement is global along this fixed-centerline radius slice and does not assume a thin shell, small k, simple eigenvalues, a diagonal angular block, or an evaluated field. It does not bound the number of roots when the outer centerline also varies continuously.

## Compact spectrum, with no geometric truncation

Put Omega_* = union_(a<L) Omega(a). It is a connected bounded open set. No regularity is needed at its limiting horn/axis contact: H_0^1(Omega_*) embeds compactly into L2 by zero extension into any fixed enclosing box and the usual box compactness. The Dirichlet energy therefore gives a discrete positive sequence lambda_j(Omega_*), repeated with all multiplicities. One construction is the bounded inverse of the coercive Dirichlet form, composed with this compact embedding; its compact positive self-adjoint spectral decomposition gives the sequence and the min-max formula.

The entire domain is contained in the open box of side lengths

    4L=16/k, 4L=16/k, 2(|b2|+L)=2(B+4)/k.

The explicitly separated Dirichlet box eigenvalues divided by k^2 are exactly the expression inside the N_box definition. This box is only an enclosing domain for an upper eigenvalue COUNT. It replaces neither the actual shell eigenfunctions nor their source-generated Cauchy data.

## Strict monotonicity proof, including multiple eigenvalues

If a<a', Omega(a) is a proper subset of connected Omega(a') and Omega(a')\closure(Omega(a)) has a nonempty open collar. Zero extension embeds H_0^1(Omega(a)) in H_0^1(Omega(a')), so lambda_j(a')<=lambda_j(a).

Suppose equality holds at lambda for some j. Take the j-dimensional span F of the first j inner eigenfunctions, extended by zero into Omega(a'). In the outer domain the eigenspace of all eigenvalues strictly below lambda has dimension at most j-1. Thus F contains a nonzero w orthogonal to that space. Its Rayleigh quotient is at most lambda by the inner spectral expansion, and at least lambda by the outer spectral expansion. Equality makes w an outer eigenfunction at lambda. But it vanishes on the open added collar. Interior Helmholtz continuation in connected Omega(a') forces w=0, contradiction. Hence EVERY ordered eigenvalue strictly decreases. The same proof compares a finite a with Omega_*.

For each j there is consequently at most one radius with lambda_j(a)=k^2. At a matching radius, 002 supplies at least four independent eigenfunctions, so at least four different ordered indices equal k^2. Those index sets are disjoint at distinct radii. For every such index, strict monotonicity to Omega_* gives lambda_j(Omega_*)<k^2. Domain monotonicity to the enclosing box gives lambda_j(box)<=lambda_j(Omega_*), so the index is among the N_box modes counted above. This proves the bound floor(N_box/4), without choosing any shell eigenfunction or assuming multiplicity one.

## Small exact analytic count at |b2|=L/3

Here B=4/3, so the box inequality is

    pi^2[4(n1^2+n2^2)+9 n3^2] < 1024.

Since pi>3, it implies

    36(n1^2+n2^2)+81 n3^2 < 1024.

Only n3=1,2,3 occur. Replacing each strict rational threshold by its integer floor gives:

| n3 | necessary bound on n1^2+n2^2 | number of ordered positive pairs |
|---|---|---|
| 1 | <=26 | 5+4+4+3+1=17 |
| 2 | <=19 | 4+3+3+1=11 |
| 3 | <=8 | 2+2=4 |

Thus N_box<=17+11+4=32. This is a hand-checked finite integer inequality, not a floating scattering calculation, geometry scan, optimization or interval sweep. The bound is deliberately loose; tightening this box count is not the main physical task.

## Actual source and first unpaid arrow

The common C3/S symmetry and source argument in 002 supplies the factor FOUR; a free real shell eigenmode would supply no such source conclusion. Even a four-fold spectral crossing gives only a candidate radius. The first unpaid arrow remains actual membership of (zeta_c,zeta_s), computed from the same exterior original-p response, in the two full conormal ranges. Neither the radius count nor the metric coefficient series bounds that source defect, its tail, or a finite nonlinear correction.

Reproduction uses the exact mixed operator and domains in 001, the proof in 002, zero-extension min-max, and the displayed three-row integer count. No external theorem from the public search is used. Correctness is author reasoning only; independent review and fresh acceptance are absent.
