# Lead candidate: exact-width lens estimate from a farther real fluid surface

AUTHOR_RESEARCH, unreviewed, 2026-10-04. This is an actual parametrix attempt, not a claim that an outside-SECTION zero state already exists. It uses the same outgoing field and the exact meridian gauge. The whole physical exterior inverse is an allowed separately checkable ordinary input; the critical estimate is NOT assumed.

## Geometric inputs to test

Write a=log Q=-D, H=sigma+D, p=1/4. Choose a real outer level b>H+2delta with an additional complex margin eta>0. Require Phi to be holomorphic, real under conjugation, and to generate regular embedded nested surfaces on ALL real levels [a,b], with that shell in the actual exterior of X_Q. Require Phi and its inverse/domain bounds, nonzero branches of M,J and the regular gauge, on the complex annulus

    exp(-H-eta)<|w|<exp(b+eta).

In addition require the physical finite-shell H1 norm of the actual outgoing solution bounded by a stated ordinary exterior inverse/lifting constant F times the H^(1/2) inner datum. This is ordinary fixed-sphere outgoing wellposedness, not C1. Bounds may depend on the real domain/metric and F, without any closeness-to-sphere assumption.

The farther real surface is a substantive geometric requirement. A short collar alone does not imply it. If a retained globally embedded meridian annulus contains all these levels it is checkable directly; otherwise the present argument gives only the stronger class, not the task's broadest proposed envelope.

## Exact two-sided representation

The gauge satisfies y_ss-A^2 y+W(s)y=0, A Y_l0=(l+1/2)Y_l0, W=k^2 e^(2s)J+(J/M^2-1)/(4(1-mu^2)). The pole singularities are removable by the actual Schwarzian calculation. No smallness is used in this local identity.

Use the Dirichlet Green operator for d_s^2-A^2 on [a,b], NOT a physical resonant Helmholtz shell inverse. Its eigenvalues A_l are positive including l=0. In each mode,

    y_l(s)=L_a,l(s)g_l+L_b,l(s)h_l - integral G_l(s,t)(Wy)_l(t)dt,
    L_a=sinh(A_l(b-s))/sinh(A_l(b-a)),
    L_b=sinh(A_l(s-a))/sinh(A_l(b-a)),
    G_l=-sinh(A_l(min(s,t)-a))sinh(A_l(b-max(s,t)))
                    /[A_l sinh(A_l(b-a))].

Here g=y(a) is the actual inner datum and h=y(b) is the actual outer trace of the SAME physical outgoing solution. It is not independently assigned. The sign follows the +1 derivative jump of G. There is no assumption of nonresonance for the physical shell; only the elementary reference operator is inverted.

For b-a bounded below, the lifts are bounded by C exp(-A_l(s-a)) and C exp(-A_l(b-s)), and |G_l|<=C/(l+1) exp(-A_l|s-t|). Constants can be explicit from 1-exp(-(b-a)).

Define the tent width

    theta(s)=min(H+s,b-s).

It is nonnegative, one-Lipschitz, theta(a)=sigma, theta(b)=0, and theta(s)=sigma+s-a for s<=delta because b>H+2delta. On its angular ellipse, s-theta(s)>=-H and s+theta(s)<=b. Thus every Phi argument lies in the specified annulus with the SAME spare eta. Uniform analytic bounds for W on wider ellipses are geometric, including both poles.

## Avoiding a circular analytic regularity assumption

For an integer cutoff K define E_K(s)Y_l0=exp(theta(s) min(l,K))Y_l0. These are bounded on the ordinary physical Sobolev space for each finite K, so the actual field already has a finite norm Y_K=sup_s ||E_K(s)y(s)||_H^p. Do not assume the untruncated norm finite.

Multiplication by analytic W(s) is uniformly bounded in all these truncated norms. Expand W=sum_j w_j P_j; the Legendre product has bandwidth j, and |min(l,K)-min(n,K)|<=|l-n|<=j. The polynomial weight ratio is <=(j+1)^|p|. The spare-width coefficient decay makes the Schur row/column sum finite uniformly in K and s. This is the old complete multiplier proof with a Lipschitz truncated weight, not a finite Galerkin approximation.

Because theta is one-Lipschitz, the conjugated Green exponential is <=exp(l|s-t|) exp(-(l+1/2)|s-t|)<=1. Its high-output block l>L therefore has norm <=C(b-a)/(L+1) times the uniform multiplier bound. Choose the finite L from these actual constants so this is <1/2; no small geometry is required.

The low-output block l<=L is bounded instead by exp(theta_max L) times the UNWEIGHTED physical norm of Wy. It does not contain an unknown large weighted norm. Consequently

    Y_K <= C(||g||_(A_sigma^p)+||h||_H^p)
          +C_L ||y||_(sup H^p) +(1/2)Y_K.

The actual H1 physical bound controls sup H^p and h. One direct trace proof in the pulled cylinder is the one-dimensional inequality

    (l+1)|y_l(s)|^2 <= C integral_a^b[(l+1)^2|y_l(t)|^2+|y_l'(t)|^2]dt,

uniformly in s,l when b-a has a positive lower bound. Sum and use p=1/4<1/2. The regular gauge/metric constants transfer physical H1 to the cylinder norm. Inner g in A_sigma^p controls the required physical H^(1/2) datum by its positive width and the gauge multiplier. Hence all constants on the right depend only on stated geometry, F, sigma,Q,b,eta and k, not K.

Absorb and let K tend to infinity using monotone convergence of nonnegative harmonic sums. This yields the exact tent norm, and its restriction s<=delta is C1 with NO angular-width loss. The low finite modes are retained through the physical norm; no finite-tail zero or kernel deletion occurs.

## Transfer follow-through to test

Evaluate this SAME representation at s=0. After Q^(-N), the inner reference lift differs from sqrt(Q)I by an exponentially small diagonal term. The actual outer-trace lift gains exp(-(b-H)l), while h is bounded in ordinary H^p by the physical inverse. The integral gains one polynomial order since theta is one-Lipschitz and theta(0)=H. This suggests directly

    Q^(-N)y(0)=sqrt(Q)g+R g,
    R:A_sigma^p -> A_sigma^(p+1),

without estimating an analytic DtN difference or deleting a boundary term. The outer trace remains the actual outgoing response. No inverse of the compact-perturbed transfer, ordered physical shape map, source core or endpoint follows merely from this.

## Explicit non-small geometry check to complete

For Phi(w)=B(w+gamma/w), gamma>0, set c=gamma/r^2. Then M=B(1-c), J=B^2[(1-c)^2+4c(1-mu^2)], and K=c/(1-c)^2. These are nested prolate spheroids for r>sqrt(gamma), with regular polar geometry. Taking gamma/Q^2=1/2 gives inner axial ratio 3, far from infinitesimal round perturbation. It permits an annulus lower endpoint exp(-H-eta)>sqrt(gamma) whenever sigma+eta<(log 2)/2. Verify global univalence and real fluid before using it; this is not a double-zero state or a new original-p candidate.

Current gaps to inspect: exact uniform multiplier constants through both poles; full geometry-to-ordinary-H1 constants at the outer trace; the stated far-level embedding requirement compared with the task's short-collar input; full ordered/source/core reconstruction after the forward bound. This draft is not accepted and may require repair.
