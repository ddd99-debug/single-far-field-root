# A full-source finite-control chart-exit test

Status: lead research derivation, not the C101 terminal bridge, not independently reviewed. This strengthens a local chart test only. It does not estimate the real geometric correction after departure from that chart.

## Accurate claim

Fix 0<a<b and k=1. Let A0 and B0 be the concentric closed balls of radii a,b. For small real C2 perturbations A,B of their complete boundaries, retain positive separation and define the actual full outgoing inner Dirichlet solver P_A and M_AB f=Tr_B(f-P_A Tr_A f), using fixed boundary pullbacks. There are a C2 neighborhood V of (A0,B0) and Z<infinity such that, for every real |z|>Z, the equation M_AB f=0 has no nonzero solution of the form

    f(x)=c p(x)+exp(-iz) sum_(l=0)^3 c_l j_l(|x+ze3|) P_l((x3+z)/|x+ze3|),

where c,c_l are arbitrary complex numbers. The regular entire interpretation applies at the translated origin. In particular this excludes an actual affine zero state in V with t>0, even allowing arbitrary coefficients of the old finite Q1,Q2 controls; no lower bound on their backward-plane amplitude is assumed. The geometry need not remain axisymmetric. This is a local geometric departure test, not general uniqueness.

## A fixed finite family containing every such source

On the axis x=(0,0,s), the translated regular harmonic is j_l(z+s), for either sign of real z. For negative z+s this follows from j_l(-r)=(-1)^l j_l(r) and P_l(-1)=(-1)^l, and then from analytic continuation. The exact sine/cosine expressions for j0,...,j3 have denominator at most (z+s)^4. Hence the axis restriction of f has the exact form

    f(0,0,s)=(1+s/z)^(-4) [exp(is) P(s)+exp(-is) Q(s)],        (1)

where P,Q have degree at most four. Coefficients are unrestricted; the factors z^4 and exp(-2iz) are absorbed in them. The term c p contributes c(1+s/z)^4 to P. This is containment in a ten-dimensional family, not a claim that these ten coefficients are independently physically controllable.

For delta near zero and a coefficient vector v in C^10, define a_delta,v(s)=(1+delta s)^(-4)[exp(is)P_v(s)+exp(-is)Q_v(s)]. Its regular axisymmetric local Helmholtz extension is

    J_delta v(x)=sum_(m>=0) [-(x1^2+x2^2)/4]^m/(m!)^2
                              (partial_s^2+1)^m a_delta,v(s), s=x3. (2)

Every regular axisymmetric Helmholtz solution is uniquely determined by its axis datum: expansion in rho^2 gives 4(m+1)^2 a_(m+1)=-(partial_s^2+1)a_m. Thus (2) equals the actual entire source (1) on the fixed real region where both are defined. It is not an extension of a scattered field through material.

Fix any desired complex ball containing both walls and an exterior truncation. Choose an axis disk much larger than that ball and then |delta| small enough to put the pole -1/delta outside twice that disk. Cauchy's derivative bound gives, on |s|<=M, |a_delta,v^(2j)(s)| <=K |v| (2j)! D^(-2j), with D larger than |rho| on the required compact. For each summand of the binomial expansion in (2), writing m=j+n and using (2j)!<=4^j(j!)^2 and j!/m!<=1/n!, its absolute value is at most

    K |v| (|rho|^2/D^2)^j (|rho|^2/4)^n/(n!)^2.

The double sum converges. On a slightly larger compact it also controls every fixed spatial derivative by Cauchy's formula. It follows that J_delta:C^10 -> C^m(K) is continuous, indeed holomorphic, in delta near zero for each fixed m. No growth restriction on v was imposed; this is an operator-norm statement on its finite coefficient space.

At delta=0 the series terminates after m=4, since (partial_s^2+1) acting on exp(plus/minus is) times a polynomial lowers its degree at least one. Thus J_0 v is an entire exponential-polynomial Helmholtz field. The map v -> J_0 v is injective: its axis datum is exp(is)P+exp(-is)Q, and these ten functions are linearly independent (for example, compare growth on the two imaginary half-axes).

## Injectivity of the actual round-wall mismatch on the limit family

Suppose M_A0B0 J_0 v=0. Expand the entire regular incidence in spherical harmonics. Its l,m mode is d_lm j_l(r). The actual scattered part for the inner sound-soft sphere is -d_lm j_l(a) H_l(r)/H_l(a), where H_l=j_l+i y_l and H_l(a) is nonzero for real a>0 by their Wronskian. The full outer mismatch in that mode is therefore

    d_lm [j_l(b)-j_l(a)H_l(b)/H_l(a)].                         (3)

This bracket can vanish only if phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a) vanishes at b. It already vanishes at a, with nonzero derivative there. Multiplication of its real radial equation by phi_l and integration yields

    integral_a^b {r^2 |phi_l'|^2+[l(l+1)-r^2]|phi_l|^2} dr=0.

For l(l+1)>b^2 this is impossible. Thus all sufficiently high incident coefficients vanish, and J_0 v is a finite sum of regular spherical modes. Its axis restriction is consequently O(1/|s|) as real |s| tends to infinity. But exp(is)P(s)+exp(-is)Q(s) cannot have this decay unless both polynomials vanish. For a direct proof, take their highest degree coefficients and evaluate along s=2pi n and s=pi/2+2pi n; the two limiting linear equations set both leading coefficients to zero, and induction removes every degree. Therefore v=0.

This uses the complete original outgoing solution at every angular order. It is not an eigenvalue simplicity assumption or a fixed-radius orthogonality argument on a varying wall; the spherical computation occurs only at the round comparison geometry.

## Stability under actual geometric perturbation

Use L2(S2) for the pulled-back outer trace. The injective map M_A0B0 J_0 on C^10 has a positive minimum kappa on its unit coefficient sphere. The actual map (A,B,delta) -> M_AB J_delta is continuous in operator norm from this fixed finite-dimensional coefficient space to L2(S2). Here is the physical justification, so this assertion does not import a real shape inverse:

Choose a fixed exterior sphere outside B0. A small compactly supported real diffeomorphism takes the reference inner exterior to the deformed one and is the identity near the outer sphere. The exact full spherical outgoing DtN is imposed at that exterior sphere. The pulled-back Helmholtz variational operator has coefficients continuous in the C1 deformation. Its inverse at A0 is bounded by outgoing uniqueness and the compact-perturbation argument, and the resolvent identity gives a bounded inverse for small perturbations. Finite smooth incident traces vary continuously, so actual solutions converge in H1 on the fixed truncated domain. In a collar containing every nearby B the coefficients are the unchanged constant ones; interior elliptic estimates upgrade this to C1 convergence on a smaller collar. Evaluation on the moving B then proves continuity of the complete trace. This argument retains all outgoing modes and imposes no artificial zero wall.

Consequently, after shrinking V and choosing Z, ||M_AB J_(1/z)-M_A0B0 J_0||<kappa/2 for (A,B) in V and |z|>Z. Thus ||M_AB J_(1/z)v||>=kappa |v|/2. It follows that a zero mismatch in the source class (1) has v=0 and f=0 on the physical region.

For the actual affine source with t>0, f cannot vanish identically: on the real axis each translated j_l(s+z) is O(1/|s|), while t exp(is) has modulus t. The old Q1,Q2 are scalar multiples of the translated regular l=1,2 fields, and q0 uses l=0,3; all are covered by the enlarged complex source class.

## What is and is not a geometric cost

If an exact family starting in V has |z| become arbitrarily large, it must leave this fixed V. In a chosen C2 chart this supplies a positive necessary displacement from the round comparison geometry before such escape. It supplies no signed deformation, no solution of L^0 h+s MR_z+epsilon M(partial_lambda q_z dotlambda)=e, no cumulative path-length upper bound, and no control of the gap after chart exit. A general real shape inverse is neither used nor established. The estimate cannot be reset for free around successive shapes.

The first unproved arrow remains the actual centered real geometric range and useful cumulative cost outside the old separated chart. This test does not answer it. It is retained as a complete candidate-specific local countertest, alongside the independently derived curvature response in author A, rather than as C101 success.

No floating computation, certificate replay, new external theorem, service submission or formalization was used in this derivation. Constants are existence constants in the explicitly stated finite source space and small physical geometry neighborhood; no numerical values are claimed.
