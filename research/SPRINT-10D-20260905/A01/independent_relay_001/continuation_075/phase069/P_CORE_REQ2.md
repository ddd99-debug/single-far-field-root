# Complete proof of full finite-order twisting-zero matching and ninth-wall obstruction

This is a new standalone extension. The entire earlier selected statement and complete proof, including C033 and the exact orthogonal algebra, are appended as carrying mathematical texts. No verifier verdict is used as a premise. Parts A-C here are new; the old original-scope limitation remains.

# Dependent full-jet matching after the first amplitude

Complete new selected proof; exact req1 remains frozen as a separate historical request.

The all-rational recursion permits a stronger orthogonal specialization than its first homogeneous equation. At each even degree j>=2 write P_j=Q_j+A_j H_j, with Q_j the particular polynomial fixed by lower degrees and A_j the still free harmonic amplitude. Odd degrees have no harmonic freedom. The compatibility at degree j+2 is an INHOMOGENEOUS equation

 L_j A_j=F_j,
 L_j=tau partial_s+tau'/2-(j+1)delta.

Here F_j is completely determined by the lower amplitudes and actual geometry. It is not a freely supplied load. Define it explicitly by setting A_j=0 in the polynomial recursion, computing P_(j+1), and taking the resonant angular Green residual R_lower at degree j+2 (boundary term minus integral of the PDE forcing against sin((j+2)phi) over0..pi/2). Then

 F_j=(j+1) R_lower/[j(j+2)].

The coefficient multiplying A_j follows from the full old curvature calculation: the additional Green residual caused by A_j H_j is -j(j+2)L_j A_j/(j+1). This is valid because both the PDE and all wall trace substitutions are LINEAR in field coefficients; geometry is fixed. In particular A_j'' cancels only after that exact projection, and no lower forcing is omitted. F_j uses all required wall coefficients through at most j+1 and their tangential derivatives, as supplied by the finite recursion. A_(j+2) is free at this stage, but faces the next equation.

## Complete smooth local matching at a simple twist zero

Put x=s-s0, tau=x t(x), t0!=0, beta=((j+1)delta-tau'/2)/t=lambda+x h, H(x)=integral_0^x h. With A_j=exp(H) B and G=exp(-H)F_j/t the exact equation is

 x B'-lambda B=G(x), lambda=(j+1)delta(s0)/tau'(s0)-1/2.

Its smooth coefficient equations are (r-lambda) B_r=G_r. If lambda is NOT a nonnegative integer, there is one and only one smooth germ B. If lambda=m>=0 is an integer, a smooth germ exists exactly when G_m=0; then it has one free complex coefficient B_m, with every other coefficient and its full smooth remainder fixed. The homogeneous freedom is one common x^m term, not independent constants on two sides.

Proof of actual smooth existence, not only formal jets: choose N>max(lambda,0), subtract the Taylor polynomial of G through N (and, at integer lambda, use G_m=0). Divide each remaining polynomial coefficient by r-lambda, leaving the free integer coefficient as specified. For the remainder R vanishing through order N set

 B_rem(x)=integral_0^1 t^(-lambda-1) R(tx) dt.

All x derivatives converge locally uniformly: through order N+1 Taylor remainder supplies t^(N+1), and above it the t^r differentiation factor suffices. Integration of the t derivative gives (x partial_x-lambda)B_rem=R. This works on BOTH signs of x with the same smooth expression. A difference of two solutions is C_±|x|^lambda; the simple-zero classification gives the stated uniqueness/free term.

## Closed-curve matching at every degree

If tau has only simple zeros, there are finitely many. At each such point the preceding construction gives either no germ, one fixed germ, or an affine one-parameter family. Choose disjoint small zero neighborhoods; on each intervening regular interval use the exact integrating-factor solution of L_j A_j=F_j. Equality at one point in each overlap is equivalent to equality throughout it by ODE uniqueness. Hence global smooth periodic solvability is exactly a finite affine linear matching system in the zero-germ parameters (or the usual one-period affine condition if there are no zeros). This is a constructive criterion from the WHOLE functions F_j and geometry, not a principal-value prescription.

Iterating these tests over even j is equivalent to a complete smooth periodic FORMAL normal jet. It does not assert convergence in transverse variables, an actual PDE solution, or global outgoing realization. An arbitrary higher-order zero without the physical geometry order law can retain flat homogeneous pieces. FINITE_ORDER_ZERO_MATCHING.md supplies the stronger reduction for ALL finite-order zeros after the actual physical order law is imposed. Truly flat zeros remain outside that complete matching classification.

## Exact failure of a first-amplitude-only test

If a leading degree n=2 has simple-zero order m=0, the first relation allows delta(s0)/tau'(s0)=1/6. The later amplitude j=8 has lambda=1, so its actual forcing must satisfy [exp(-H)F_8/t]_1=0. This is an additional condition not present in the first homogeneous transport. The scalar forcing G=x has no smooth solution (the forced term is x log|x|); it is only a scalar diagnostic unless G is actually generated by the complete wall/PDE recursion. No independent physical forcing is presumed.


# Physical order law turns every finite twist zero into a regular-singular matching problem

Complete new selected proof, outside req1. This follows through the physical order law, rather than accepting the earlier scalar irregular examples as a final boundary.

At a twist zero of order ell, req1's formal physical argument forces delta to have order ell-1. Let x=s-s0, tau=x^ell t, t0!=0. For EVERY even degree j, define b_j=(j+1)delta-tau'/2. Then

 beta_j=b_j/(x^(ell-1)t)=lambda_j+x h_j,
 lambda_j=(j+1)[delta]_(ell-1)/[tau]_ell-ell/2,

is smooth. In particular b_j/tau has only a SIMPLE pole even when tau itself has a higher-order zero. The incompatible scalar example tau=x^3,delta(0)!=0 cannot be used to infer irregular behavior after actual physical compatibility has been imposed.

For the actual inhomogeneous equation tau A_j'-b_j A_j=F_j, smoothness first requires F_j to vanish through order ell-2. Conversely, if this divisibility holds, the exact gauge A_j=exp(H_j)B, H_j'=h_j, gives

 x B'-lambda_j B=G_j,
 G_j=exp(-H_j)F_j/(x^(ell-1)t),

with G_j smooth. The full smooth remainder integral proved for simple zeros now applies VERBATIM to this genuinely derived equation. Thus there is a unique smooth germ for noninteger/nonnegative lambda, and for lambda=m in N0 there is a smooth germ exactly when [G_j]_m=0, with one common complex free coefficient across both sides. Together with the divisibility of F_j, these conditions are necessary and sufficient for smooth local scalar matching at every FINITE-order zero under the stated physical geometry order law.

If all twist zeros on a closed contact curve have finite order, they form a finite set: each is isolated, and an infinite compact zero set would have a nonisolated zero. The finite affine interval-gluing criterion therefore applies at every degree exactly as in the simple-zero proof, now retaining the extra divisibility tests.

For the globally first amplitude A, F=0. A nonzero solution propagates across every finite zero by this regular-singular classification; its exponent must be a nonnegative integer, and it cannot be flat. Hence the same global n works at all zeros, with

 (n+1)[delta]_(ell_i-1)/[tau]_(ell_i)=m_i+ell_i/2.

The closed leading-amplitude criterion is still M=sum m_i even and integral h=0, using R=product[2sin(pi(s-s_i)/L)]^m_i and h=((n+1)delta-tau'/2)/tau-R'/R. This h is genuinely smooth after the local order cancellations. No principal value is introduced.

Flat twist zeros are NOT included in this reduction. Physical flatness of delta there is necessary, but a quotient of two flat functions need not have a regular pole or even controlled growth. The scalar flat examples remain relevant at that boundary. Further actual PDE information is required for complete flat-set matching; no all-route impossibility is inferred.


# A later resonant forcing generated by an actual wall jet

Complete new selected proof, separate from req1. This is a dependent test of full twist-zero matching, not an arbitrary scalar forcing.

Consider the following actual local orthogonal wall germs about a straight contact segment gamma(s)=(0,0,s). Choose a rotating orthonormal normal frame with rotation angle s^2/2, so kappa1=kappa2=0 and tau=s. In its genuine Euclidean tube put

 wall1: X=Y^3/6+eta s Y^9,
 wall2: Y=0.

These are real analytic embedded transverse wall germs, with fluid quadrant chosen by X-Y^3/6-eta sY^9>0,Y>0. Their whole first/second/cubic jets at the contact segment are retained, delta=1/6, tau'(0)=1, and the parameter eta affects ONLY the ninth transverse wall coefficient derivative. The curve/frame/twist and all wall jets through order8 are unchanged. The statement below is an obstruction to any original physical pair possessing this exposed germ, not a construction of bounded obstacles or freely prescribed loads.

At s=0 take the first nonzero formal tangential-series transverse degree n, as in req1's physical finite-jet argument. Its amplitude has order m, and the first equation forces n=6m+2 and A_n=c s^m exactly as a formal series, c!=0. Lower transverse series vanish. The later scalar operators are

 L_j=s partial_s-(j-2)/6.

For j=n+2 and n+4 their exponents are m+1/3 and m+2/3, respectively; every formal coefficient is therefore uniquely determined by the actual lower geometry/field coefficients. There is no free complex control at those stages. After fixing c, all their coefficients lie in c Q(K), K=k^2, because every operation in the polynomial recursion is addition, multiplication, differentiation and division by a nonzero rational number, with geometry coefficients rational and K fixed. Up to degree n+7, eta has not entered.

At j=n+6 the exponent is m+1, so the coefficient of s^(m+1) in its actual source F_j MUST vanish. The ninth-wall term first enters the degree n+8 trace, and enters only through the leading P_n. At X=0,

 partial_X H_n=-n epsilon_n Y^(n-1), epsilon_n=(-1)^(n/2).

Thus the change in the required P_(n+8) axis value is n epsilon_n c eta s^(m+1). The angular Green boundary term at degree n+8 multiplies this by -(n+8)epsilon_n. Therefore

 delta R_lower=-n(n+8)c eta s^(m+1),
 delta F_(n+6)=-n(n+7)/(n+6) c eta s^(m+1).

The coefficient is nonzero. No earlier field coefficient or metric term changes with eta; higher substitutions involving the cubic graph have strictly greater transverse degree.

There is an additional exact parity calculation. At eta=0 the entire transverse recursion preserves tangential parity: D=partial_s-sJ changes parity, so D^2=partial_s^2-J-2sJ partial_s+s^2J^2 preserves it; the fixed k^2 term and the constant cubic wall substitution preserve it too. The initial amplitude c s^m has parity m. At the intervening even degrees n+2,n+4 the formal inhomogeneous operators s partial_s-lambda preserve parity and have no zero diagonal coefficient, so their uniquely solved amplitudes have that same parity. All intervening odd transverse degrees also retain it by polynomial inversion. Therefore the base source F_(n+6) at eta=0 has parity m, and its coefficient of s^(m+1) is EXACTLY zero for every m, independently of k.

The later resonant condition thus reads -n(n+7)c eta/(n+6)=0. Since c!=0, EVERY eta!=0 is excluded. The first simple-zero ratio alone allows n=6m+2 for every m and does not detect this obstruction. This is an actual wall-source calculation using all intervening degrees, not a freely specified scalar forcing. The bounded exact standard-library checks at m=0,1,2 are sanity only; the parity proof covers every m.

No existence claim is made for eta=0. Later resonances, convergence and actual global unit-plane outgoing realization remain distinct obligations. The earlier weaker countable-exception conclusion is preserved in NINTH_JET_PHYSICAL_TEST_v1_preserved.md as an unsubmitted author derivation, not a rejection or frozen request repair.

The same effect can be interpreted as an actual smooth high-order graph perturbation eta s Y^9 near the germ. This does not assert a global path through a hypothetical equal-data pair. The local obstruction alone is enough for its stated physical implication.
