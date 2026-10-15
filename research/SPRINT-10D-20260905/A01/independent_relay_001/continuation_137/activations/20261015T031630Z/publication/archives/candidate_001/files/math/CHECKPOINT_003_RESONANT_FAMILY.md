# Checkpoint 003 — an explicit paid nonconfocal family with multiplicity at least three

Evidence: AUTHOR_RESEARCH. This completes the local construction required after Checkpoints 001–002; a consolidated full proof and independent review are still required. ROOT_MATH_NOTE_001 supplies a candidate Rayleigh comparison, checked and proved below rather than treated as an accepted theorem.

## 1. A genuine concentric reference with its entire kernel

On A={1<|x|<2}, let X_i be the closed Dirichlet H1_0 subspace odd under reflection of coordinate i and even under the other two coordinate reflections. These are nonzero (a radial compactly supported bump times x_i is a test), pairwise L2-orthogonal, and permuted by coordinate permutations. Define the positive finite number

    mu=min_(0!=u in X_1) integral_A |grad u|^2/integral_A |u|^2.

Poincare makes it positive; a test makes it finite; weak compactness in H1_0 and compactness in L2 give a minimizer. Put rho=sqrt(mu)/k and

    D_-^0=B_rho, D_+^0=B_(2rho), Omega_0={rho<|x|<2rho}.

Then the first eigenvalue in each scaled parity subspace is exactly k^2. The parity projection is an orthogonal projection for both L2 and the Dirichlet form, since coordinate reflections preserve the domain and Euclidean energy. A minimizer's Euler equation against its parity subspace therefore holds against every test after applying that projection. Thus these are FULL-domain eigenfunctions, not constrained eigenfunctions with unexplained residuals. The full E_0 has complex dimension at least three; all additional modes and accidental multiplicities stay in E_0 and in the characteristic polynomial defining Q_0.

Use x0=0, protected B=B_(rho/4), and exterior sphere S_R with R=4rho. Apply the full reference construction and delta_* of Checkpoints 001–002 to this actual reference. No numerical value of mu or of the rest of its spectrum is required or asserted.

## 2. Fixed explicit spatial cutoffs

Let b(s)=exp(-1/s) for s>0 and b(s)=0 for s<=0. Let H(s)=b(s)/(b(s)+b(1-s)); this is smooth, zero for s<=0 and one for s>=1. For r>=0 set

    tau(r)=H((r-3rho/4)/(rho/8)) H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4)) H((3rho-r)/(3rho/4)).

Then tau is supported in (3rho/4,5rho/4), equals one near r=rho, and psi equals one on [3rho/4,9rho/4] and vanishes for r<=rho/2 and r>=3rho. All endpoint derivatives match smoothly.

For omega on S2 let f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5. Its range is [-4/15,2/5], so it is nonconstant and invariant under all signed coordinate permutations. Define, with zero continuation near the origin,

    V(x)=tau(|x|) f(x/|x|) x/|x|,
    W(x)=psi(|x|)x,  Z(x)=psi(|x|)V(x)=V(x),
    L_1=max(1,||DV||Linf),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

These are explicit smooth compactly supported fields and finite fixed constants; no solution norm or spectral derivative occurs in C_F.

## 3. Full Rayleigh quotient and the geometric scale

For eta=L_1|t|<=1/4 put H_t=id+tV. It is a global orientation-preserving smooth diffeomorphism: its displacement has Lipschitz norm at most eta<1, so x=y-tV(x) has a unique solution by contraction for each y. Its derivative has positive determinant along the straight path from I. It is cubically equivariant, sends the outer sphere to itself and sends the inner sphere to radius rho+t f(omega).

Let Omega_t=H_t(Omega_0) and lambda_1(t) be the minimum Rayleigh quotient on its odd-x1/even-x2,x3 Dirichlet subspace. It exists and is positive by the same compact argument. The pullback H_t preserves each parity subspace. Singular-value and Jacobian bounds give, for every nonzero parity test u on Omega_0,

    (1-eta)^3/(1+eta)^5 * R_0(u)
       <= [integral_Omega0 J_t DH_t^-1 DH_t^-T grad u dot grad conjugate(u)]
                       /[integral_Omega0 J_t |u|^2]
       <= (1+eta)^3/(1-eta)^5 * R_0(u).

Taking minima on both sides is legitimate because pullback is a bijection of the entire parity spaces. Hence

    (1-eta)^3/(1+eta)^5 <= lambda_1(t)/k^2
                              <= (1+eta)^3/(1-eta)^5.       (R)

Put a(t)=sqrt(lambda_1(t))/k. For eta<=1/4, log(1+eta)<=eta and -log(1-eta)<=eta/(1-eta) give

    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta,
    |lambda_1(t)/k^2-1|<=100eta.                            (A)

The last bound uses |a^2-1|=|a-1|(a+1). These are usable quantitative estimates. They do not assume a simple eigenvalue or a differentiable eigenbranch.

Coordinate permutations give equal minimum eigenvalues in the other two parity spaces. Their three minimizers are nonzero and mutually orthogonal. The reflection projection argument again promotes each to a full weak eigenfunction. Scaling the entire shell by a(t) divides every eigenvalue by a(t)^2. Thus on the actual shell a(t)Omega_t, the fixed original k^2 is a Dirichlet eigenvalue with complex multiplicity at least three.

## 4. Realization fixing the protected regions and an explicit nonzero interval

Define the single global map

    F_t(x)=x+(a(t)-1)W(x)+a(t)t Z(x).

On a neighborhood of closure Omega_0, psi=1 and therefore F_t=a(t)H_t. Near B_(rho/4) and near S_(4rho) it is identity. From (A),

    ||F_t-id||C4 <= C_F |t|.

Choose the concrete positive number

    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.        (T)

For EVERY real t with 0<|t|<=t_*, the bound above is at most delta_*/2<=1/4. Thus F_t is a global smooth orientation-preserving diffeomorphism by the same contraction argument. Its spatial smoothness does not require any smoothness of t->a(t). The reference annulus maps EXACTLY to a(t)Omega_t. The two actual solids are

    D_-^t={r omega:0<=r<a(t)[rho+t f(omega)]},
    D_+^t=B_(2a(t)rho).

The inner radius is positive and below the outer one since |t|<=rho/4 and |f|<=2/5. Both solids and exteriors are connected; their complete boundaries are embedded one-sided C-infinity connected surfaces. They are strictly nested, with their full fluid shell retained.

At t!=0 the inner wall is NOT an ellipsoid. If a bounded ellipsoid is invariant under all signed coordinate permutations, its unique center is fixed by the group and hence zero. Reflections force its symmetric quadratic matrix to be diagonal; permutations force the diagonal entries to agree. Such an ellipsoid is a sphere. The displayed inner radial function is nonconstant, so this is impossible. In particular these actual pairs are not confocal ellipsoids in any frame or center. Scaling by a(t) does not change this conclusion.

Finally epsilon_src(F_t)A_*(F_t)<=1/4<1, using delta(F_t)<=delta_*/2 in Checkpoint 002. This holds for the SAME domains carrying at least three exact resonant modes at the SAME original k, with the SAME arbitrary original unit direction d and coefficient-one p. No spectrum of the actual domain is inverted; only lambda_1(t) is used to DEFINE this family, and no actual gap enters its payment.

## Scope and first open arrow

The source bound, actual-plane response bound, strict certificate, and nonconfocal multiplicity-at-least-three calibration are now connected in an author derivation. This is not an evaluated numeric threshold, a full-E radiation norm estimate, general N/CB, a same-data counterpair, or a claim of global novelty. The first general open arrow remains a full-source separation mechanism for arbitrary original nested geometries outside this paid neighborhood.
