# Complete author-side proof of the affine-flow obstruction

RH_MODE=RETHLAS_ONLY. Original fixed k,d and coefficient-one plane retained. No verifier call. The statement is STATEMENT.md. The old rotational mechanism is explicitly reused; the additional non-Killing affine classification and escaping screw/translation orbit test are the bounded follow-through.

## 1. Dependencies, domains, and analytic continuation

The physical facts are those proved in the frozen B4 CARRYING_FOUNDATIONS.md: U is real analytic in connected G_D, smooth up to its original wall; its outgoing s has a full far-radius expansion from a fixed-sphere Green integral, with every fixed number of derivatives; zero far field gives s=0 in G_D. That same fixed-sphere integral makes all angular far-field derivatives smooth. We use NO continuation through D.

The complete old rotation-polynomial argument actually read is phase035/A.md Section 6, reproduced with complete explanations in phase059/P_CORE.md Sections 1-3. The exact off-axis filling argument phase060/P_CORE.md was also read for comparison; no filling theorem is used here. Phase045 was narrowly searched for screw/annihilator terminology and returned no hits. No novelty beyond this targeted history comparison is claimed.

Every coefficient of P(L) is a polynomial in x. Consequently P(L)U is real analytic on G_D. Its vanishing on a nonempty open set implies its vanishing throughout connected G_D by the real-analytic identity theorem. This step requires neither [Delta,L]=0 nor that P(L)U solve Helmholtz. There is no evaluation at a rotated, translated or flowed point outside G_D.

If P has degree zero, the identity would say U=0 on G_D, inconsistent with U=p+s and |p|=1, s=O(1/r). Thus its degree N is at least one. Divide by its nonzero leading coefficient so it is monic.

## 2. Exact affine commutator and the hostile non-Killing test

For every smooth v, direct differentiation gives

    [Delta+k^2,L]v = 2 sum_{i,j} A_{ji} partial_i partial_j v.     (1)

The second derivatives of Ax+b vanish; the antisymmetric part of A contracts to zero with the symmetric Hessian. Hence every skew A commutes, while a nonzero symmetric part does not commute as a differential operator.

The failure is substantive on ACTUAL solutions: for dilation E=x dot grad, (1) is 2Delta, so

    (Delta+k^2)(EU) = -2k^2 U.                                  (2)

Since U is not identically zero, EU is not a homogeneous Helmholtz solution. Thus importing the old homogeneous-PDE continuation step for E would be false. Section 1 repairs it by analyticity of the full expression. The exact polynomial-arithmetic test in exact_test.py independently checks (1) and (2)'s underlying operator identity; it does not approximate an actual scattering field.

## 3. Leading incoming polynomial and leading outgoing radial factor

Set p=exp(ik x dot d), beta(x)=d dot (Ax+b), and q(theta)=theta dot Atheta. Then

    Lp=ik beta(x)p.

For every polynomial R, L(pR)=p[LR+ik beta R]. If A^T d is nonzero, induction therefore gives P(L)p=p times a polynomial of degree N whose top homogeneous part is

    (ik d dot Ax)^N.                                            (3)

Indeed L preserves the degree of a polynomial, whereas multiplication by the nonconstant linear part of beta raises it by one. Lower powers in P cannot cancel (3).

Write x=r theta about the fixed coordinate origin. The affine differential operator is

    L=(r q(theta)+b dot theta) partial_r
        +[Atheta-q(theta)theta+r^-1(b-(b dot theta)theta)] dot grad_S.

The fixed-sphere Green representation supplies a differentiable expansion

    s(rtheta)=exp(ikr)[r^-1 f(theta)+O(r^-2)].

For every fixed N, applying the displayed L repeatedly yields

    P(L)s(rtheta)=exp(ikr)[r^(N-1)(ik q(theta))^N f(theta)
                              +O(r^(N-2))].                    (4)

For N=1 its remainder is O(r^-1). All needed angular/radial derivatives of the remainders are controlled by differentiating the fixed compact-source Green kernel. A direct induction verifies the leading term: only the r q partial_r derivative of exp(ikr) raises the algebraic radial power by one; differentiating a coefficient or amplitude, angular differentiation, or the bounded translational part does not. Lower powers of L have at most r^(N-2). In particular P(L)s=O(r^(N-1)) in all cases, including q=0. Equation (4) is not a truncated replacement of s: it is an asymptotic consequence of its complete outgoing solution.

If A^T d were nonzero, take a unit theta with d dot Atheta nonzero. Along that ray (3) has magnitude comparable to r^N, whereas (4) is O(r^(N-1)). The identity P(L)p+P(L)s=0 is impossible. We have proved the necessary condition

    A^T d=0.                                                     (5)

Condition (5) alone does NOT say that A is skew. It now gives the exact formula P(L)p=P(gamma)p, gamma=ik b dot d.

## 4. Every non-Killing affine field is excluded

Suppose the symmetric part S=(A+A^T)/2 is nonzero. The quadratic form q(theta)=theta dot Stheta is then not identically zero on the sphere. Its nonzero set is dense: vanishing on an open spherical patch would make its homogeneous quadratic polynomial vanish on an open cone and hence identically, forcing S=0.

First let N>=2. Divide the full identity P(gamma)p+P(L)s=0 by exp(ikr)r^(N-1) and let r tend to infinity along a fixed theta. The plane term has magnitude O(r^(1-N)), and (4)'s remainder tends to zero. Thus (ikq(theta))^N f(theta)=0. On the dense set q!=0, f=0. Continuity makes f zero everywhere. Rellich gives s=0 on G_D, which contradicts the whole Dirichlet trace p+s=0 on the nonempty physical wall because p never vanishes.

For N=1 the two leading terms have the SAME size, so the preceding dominance argument would be invalid. Instead fix theta with mu=theta dot d !=1. The exact asymptotic identity is

    P(gamma) exp(ik mu r)+ik q(theta)f(theta)exp(ikr)+O(r^-1)=0.

Multiply by exp(-ik mu r), average over r in [R,2R], and let R tend to infinity. The average of exp(ik(1-mu)r) is bounded by 2/[k|1-mu|R], and the averaged remainder is O(1/R). Hence P(gamma)=0. Substitution then gives q(theta)f(theta)=0 for all theta with mu!=1. The subset on which additionally q!=0 is dense, so again f=0 everywhere and the same contradiction follows. This handles exactly the exceptional first-order oscillatory case and does not replace oscillations by magnitudes.

Therefore S=0: A is skew-symmetric. In particular transverse dilation A=diag(1,1,0), b=0, d=e_3 is excluded even though Lp=0 exactly. The condition Lp=0 is not by itself an exception for a non-Killing flow.

## 5. Decay of Killing derivatives despite growing coefficients

For a skew A with A nonzero, write Ax=omega cross x, Omega=|omega|, a=omega/Omega. Decompose b=b_perp+h a and set o=(omega cross b)/Omega^2. Then A o=-b_perp and

    L=Omega [a cross (x-o)] dot grad+h a dot grad.                 (6)

The rotational and axial translation derivatives commute. Every fixed composition of them applied to the outgoing s is O(1/|x-o|). To see the rotational estimate without losing a power to its O(r) coefficients, use a fixed-sphere Green representation centered at o. For y on that sphere, |x-y|=r|theta-(y-o)/r|. Positive angular derivatives of this distance are O(1), uniformly for large r, so every fixed angular derivative of exp(ik|x-y|)/|x-y| is O(1/r). Ordinary Cartesian derivatives and bounded source derivatives have the same bound. Differentiation under the fixed-sphere integral proves the mixed assertion. Pure translations obey it directly. This is the old phase035/059 angular estimate with ordinary axial derivatives retained.

By (5), when A is nonzero, d is parallel to omega. Therefore Lp=gamma p with gamma=ik h a dot d. Since P(L)s=O(1/r), the global identity forces P(gamma)=0. It follows that

    P(L)s=0 throughout G_D.                                     (7)

When A=0 and b!=0 the same argument starts directly with Lp=ik b dot d p and Cartesian derivative decay, and proves P(ik b dot d)=0 and (7). This includes the exact exception Lp=0 when b is perpendicular to d; it does not rescue the translation case below.

## 6. Translation and genuine screw orbits force zero scattering

An elementary ODE fact is needed: an entire real-line solution of a nonzero constant-coefficient polynomial ODE P(partial_t)y=0 which tends to zero as t tends to BOTH plus and minus infinity is identically zero. Factoring P over C gives y=sum_lambda sum_{j<m_lambda} c_lambda,j t^j exp(lambda t). Terms of maximal positive real part are eliminated at plus infinity by dividing by their maximal exponential/polynomial growth and averaging the squared leading trigonometric polynomial. Terms of negative real part are eliminated the same way at minus infinity. Of the remaining purely imaginary terms, all positive polynomial degrees are similarly eliminated; a finite trigonometric polynomial tending to zero has mean square tending to zero, while its mean square over growing intervals tends to sum|c_lambda,0|^2. All coefficients vanish. This argument allows repeated and nonimaginary roots; it does not assume a simple or unitary ODE spectrum.

For a nonzero translation L=b dot grad, choose every line x(t)=y+t b with the perpendicular distance of y from Rb larger than a radius containing closure(D). The ENTIRE line lies in the actual fluid. Along it the chain rule and (7) give P(partial_t)s(x(t))=0. Also |x(t)| tends to infinity at both ends, so outgoing decay gives s(x(t))->0 at both ends. The ODE fact makes s zero on every such line, hence on a nonempty open exterior set. Continuation gives s=0 on G_D and the nonvanishing plane contradicts its Dirichlet trace.

For (6) with h!=0, choose transverse radius rho greater than a radius about o containing closure(D). The complete orbit is

    x(t)=o+R_{Omega t}(y_perp)+(z_0+h t)a,
    |y_perp|=rho.

Its distance from o is at least rho, so EVERY point is in G_D; its distance tends to infinity at both t ends. Again its scattered restriction obeys the full constant-coefficient ODE by (7) and decays at both ends, hence vanishes identically. Varying y_perp and z_0 gives an open set of actual fluid zeros and the same contradiction. No orbit passing through D is used, and no global invariance of D is assumed.

We conclude A!=0 and h=0. Equivalently omega dot b=0. Then (6) is a pure rotation about o+R a, gamma=0, and P(0)=0.

## 7. Remaining angular modes and the exact physical exception

On each sufficiently far circular orbit about this axis, all points lie in G_D. The restriction of U is periodic and satisfies P(Omega partial_phi)U=0. Integrating this equation against exp(-im phi) gives P(iOmega m) times its m-th Fourier coefficient equal to zero. Only finitely many integers m can be roots of nonzero P, and Fourier completeness gives exactly finite angular support there. Multiple roots do not create phi-polynomial terms because the solution is periodic. No conclusion that the nonzero allowed coefficients vanish has been proved.

For a ball centered at o, with d parallel to a, rotations around that axis preserve its exterior, its entire wall, the original plane and radiation. Rotating the ACTUAL direct solution gives a second solution of the identical exterior problem, so uniqueness makes it invariant. Therefore LU=0. This is an exact physical example showing why the pure aligned rotation exception cannot be deleted. It is a single obstacle, not a second wall or a bounded component construction. If D were empty, many additional affine annihilators of the bare plane would exist; this is why the selected theorem explicitly assumes nonempty D.

## 8. Effect on the original rough-component route

The accepted rough-component reduction supplies an open physical V, so any FULL germ identity P(L)U=0 there is covered. The theorem sharply restricts a proposed finite-dimensional affine-flow closure even when no flow preserves V. In particular a non-Killing affine attempt can be ruled out without pretending its commutator vanishes.

The first unproved original arrow is deriving ANY such nonzero constant-polynomial annihilator from an arbitrary bounded global nonzero component or from its two physical walls. Finite-dimensionality of the Dirichlet eigenspace does not supply this: L generally fails to preserve its whole Dirichlet trace, and for non-Killing fields it also fails to preserve the equation. We have not substituted an arbitrary cavity eigenfield for the actual U. Original A/B remains unresolved. This complete selected statement is author-only and outside every native verifier request in this sprint.
