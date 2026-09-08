Run_id: 20260908T185805Z_dc005ed30aab. Statement: # No exact bounded straight-product zero cell for a physical plane-wave field

Fix k>0 and a real unit d. Let D be a NONEMPTY bounded one-sided C-infinity open obstacle in R^3 with connected exterior G=R^3\closure(D), and let U=exp(ik x dot d)+u^s be its actual coefficient-one sound-soft field, with u^s outgoing and U zero on the entire obstacle boundary.

1. For any real unit direction e and any nonzero complex polynomial P, P(partial_e)U cannot vanish identically on a nonempty open subset of G.

2. For any real unit e, any bounded nonempty open set A in e-perp, and real a<b, the bounded straight product

       C={y+t e:y in A, a<t<b}

   cannot simultaneously satisfy C subset G and have the continuous exterior field U equal to zero at every point of its entire topological boundary partial C. No regularity assumption on partial A is needed, and partial C is allowed to touch partial D. The direction e need not be parallel or perpendicular to d. The claim also excludes translated versions, since the real interval and planar set may be specified in any translated orthogonal coordinate frame.

These are statements about the exact complete boundary field of the original physical class, not a finite Green-source representation. Part 2 excludes a straight separable full-zero-cell construction; it makes no claim that an arbitrary ambiguity-producing bounded nonzero component is a straight product, and does not resolve original inverse uniqueness or give a distinct same-data pair.
. Proof:
# Complete proof and dependency boundary

RH_MODE=RETHLAS_ONLY. This proof addresses the complete scoped statement in statement.md. The original problem remains full fixed-plane uniqueness or an exact distinct physical same-data pair. The exact new hypothesis tested here is an entire bounded straight-product zero cell of the actual physical field. No finite Green-source theorem, finite azimuthal theorem, previous verification verdict, or change of incident wave is used.

We use the prescribed smooth exterior scattering solution: U and its derivatives are smooth up to the exterior side of partial D, it is analytic in connected G, and u^s=O(1/|x|) uniformly outside a sufficiently large ball. Analyticity follows by lifting any Helmholtz solution f(x) to the harmonic function exp(ks)f(x) in four real variables. The all-order derivative decay needed below is proved from the same lift. We use the elementary structure theorem for a scalar constant-coefficient ODE, with its relevant two-sided decay consequence proved below, and the ordinary complete Fourier sine basis on a bounded interval. H_0^1 means completion of compactly supported smooth functions in the H^1 norm, including on rough open sets. All applications of this space are justified below.

# lemma lem:all_order_outgoing_decay

## statement

For each fixed nonnegative integer N, every derivative of u^s of order at most N is O(1/|x|) uniformly for sufficiently large |x|.

## proof

Fix a point x far enough that the unit ball about it misses closure(D). On the corresponding four-dimensional unit ball about (x,0), W(z,s)=exp(ks)u^s(z) is harmonic. The physical O(1/|z|) bound gives sup |W|<=C/|x| there. For a harmonic function, differentiating the Poisson formula on the unit ball and evaluating in its concentric ball of radius one half bounds each fixed-order derivative by a constant times that supremum. The constant depends only on the order, dimension and fixed radius. Applying this estimate at (x,0) proves the asserted spatial derivative bounds. This argument applies to the real and imaginary parts separately and requires no differentiation of an uncontrolled far-field remainder. QED.

# lemma lem:two_sided_constant_ODE

## statement

Let P be a nonzero polynomial. If a smooth complex function f on the entire real line satisfies P(d/dt)f=0 and f(t)->0 both as t->infinity and as t->minus infinity, then f is identically zero.

## proof

For a degree-zero nonzero P this is immediate. Otherwise the elementary constant-coefficient ODE solution formula gives

    f(t)=sum_lambda p_lambda(t) exp(lambda t),

where the finite sum ranges over the distinct complex roots of P and each p_lambda is a polynomial of degree less than the multiplicity of its root. This formula follows by factoring P into its first-order factors and solving each inhomogeneous first-order equation successively; hence it accounts for every solution, not only a selected ansatz.

Suppose some nonzero term has Re lambda>=0. Select the largest real part alpha among nonzero terms, and within that real part the largest polynomial degree j. Divide the expression for f(t) by exp(alpha t)t^j as t->positive infinity. Since alpha>=0 and j>=0 and f(t)->0, the quotient tends to zero. Terms of smaller real part or smaller degree tend to zero, leaving a finite trigonometric sum of the leading nonzero coefficients at the selected real part and degree, which must therefore tend to zero.

A finite trigonometric sum sum_n c_n exp(i beta_n t) with distinct real beta_n can tend to zero at positive infinity only when every c_n=0. Indeed its mean squared modulus on [T,2T] tends both to zero, by the assumed limit, and to sum_n |c_n|^2, by explicit integration of its distinct-frequency cross terms. This contradicts the selected leading coefficients. Thus no nonzero term with Re lambda>=0 exists.

All surviving roots would have negative real part. Apply the same argument to f(-t), whose roots then have positive real part, and its limit as t->positive infinity. All those terms also vanish. Hence f=0. QED.

# lemma lem:no_local_directional_ODE

## statement

Under the stated physical hypotheses with D nonempty, P(partial_e)U is not identically zero on any nonempty exterior open subset, for any real unit e and nonzero polynomial P.

## proof

Suppose it vanished on such an open set. It is a real analytic complex-valued function in the connected set G, so it vanishes throughout G. Equivalently, one can note that the constant-coefficient directional operator commutes with the Helmholtz operator and use the same analyticity principle. Put p=exp(ik x dot d). Then

    P(partial_e)U=P(ik d dot e)p+P(partial_e)u^s=0.

By the preceding all-order decay lemma, the second term is O(1/|x|). Since |p|=1, sending |x| to infinity proves P(ik d dot e)=0. Therefore P(partial_e)u^s=0 throughout G as well.

Choose R with closure(D) subset B_R. For any y in e-perp with |y|>R, the ENTIRE line y+t e, -infinity<t<infinity, lies in G. The smooth function f_y(t)=u^s(y+t e) solves the same constant-coefficient ODE on that entire real line. Moreover |y+t e| tends to infinity at both ends, so f_y tends to zero at both ends. The two-sided ODE lemma gives f_y=0.

The union of these complete lines, {x:|x-(x dot e)e|>R}, is a nonempty open subset of G. Analytic continuation therefore gives u^s=0 throughout connected G. Then U=p there. Taking its continuous trace at any boundary point of the nonempty bounded smooth open obstacle gives 0=p(q), impossible because |p(q)|=1. Thus the assumed local ODE cannot exist. Notice why one-sided decay alone would not suffice: an ODE can have exponentially decaying solutions on a half-line. Using complete lines with large transverse displacement supplies both ends and removes that loophole. QED.

# lemma lem:zero_cell_H10

## statement

Suppose C is any bounded open subset of G and the continuous exterior field U is zero on its entire topological boundary. Then U|C belongs to H_0^1(C).

## proof

The compact closure of C meets no interior point of D. Smooth up-to-boundary regularity on finitely many exterior boundary charts, and interior regularity on the remaining compact set, make |U| and |grad U| bounded on C. Let rho=|U| and choose a smooth chi with chi=0 for rho/epsilon<=1, chi=1 for rho/epsilon>=2 and bounded derivative. Define U_epsilon=chi(rho/epsilon)U on C. It is smooth even at any interior zero of U, because it vanishes identically near such a point. Its support is contained in the compact subset closure(C) intersect {rho>=epsilon}, which is away from partial C by the continuous zero boundary values. Thus U_epsilon belongs to C_c^infinity(C).

Where rho>0, |grad rho|<=|grad U|. On epsilon<rho<2epsilon differentiation gives |grad U_epsilon|<=C_chi|grad U|, with a constant independent of epsilon. At a nonzero point U_epsilon and its gradient eventually agree with U and grad U. At a zero of U, convergence of gradients needs the standard elementary fact that the weak gradient of a smooth function is zero almost everywhere on its zero set: for each real component this follows, for example, by the one-dimensional fact along coordinate lines and Fubini. Hence grad U=0 almost everywhere on the complex zero set as well. Dominated convergence therefore gives U_epsilon->U in H^1(C). This proves U in H_0^1(C) without a Lipschitz-boundary premise. QED.

# lemma lem:finite_longitudinal_sine_expansion

## statement

Let A be a bounded nonempty open subset of R^2, I=(a,b), ell=b-a, and C=A times I. If U in H_0^1(C) is a weak Helmholtz solution with wavenumber k in C, then its longitudinal sine coefficients

    u_n(y)=(2/ell) integral_a^b U(y,t) sin(n pi(t-a)/ell) dt

belong to H_0^1(A) and vanish whenever n pi/ell>=k. Hence U has only finitely many nonzero longitudinal sine modes, with frequencies strictly less than k.

## proof

The map from H^1(C) to H^1(A) given by the displayed coefficient is continuous by Cauchy--Schwarz and differentiation under the integral in the weak sense. Approximate U by compactly supported smooth functions on C. Their coefficients are compactly supported smooth functions on A, and converge in H^1(A). Thus u_n belongs to H_0^1(A), even when partial A is rough.

Put gamma_n=n pi/ell. For phi in C_c^infinity(A), the product phi(y) sin(gamma_n(t-a)) is an H_0^1(C) test function: the sine belongs to H_0^1(I) and can be approximated there by compactly supported smooth functions, while phi has compact support in A. The weak Helmholtz equation can be tested against it by density. Integrating the longitudinal weak derivative by parts, using the zero endpoint traces of U on almost every longitudinal interval, gives

    integral_A grad_y u_n dot grad_y conjugate(phi)
       =(k^2-gamma_n^2) integral_A u_n conjugate(phi).            (1)

The endpoint traces and the integration by parts can also be obtained directly by approximating U in H_0^1(C) by the same compactly supported smooth functions; thus no product-boundary regularity is implicit. By H_0^1 density, set phi=u_n in (1). If gamma_n>=k, the right side is nonpositive and the left side is nonnegative. Hence grad_y u_n=0. A bounded open A has a Poincare inequality on H_0^1(A): extend by zero into a fixed containing square and apply the elementary one-dimensional estimate along one coordinate. Thus u_n=0, including at equality gamma_n=k.

The sine functions form a complete orthogonal basis of L^2(I). Fubini and this completeness give

    U(y,t)=sum_{1<=n<k ell/pi} u_n(y) sin(gamma_n(t-a))

in L^2(C). This is a genuinely finite sum; if there is no positive integer n<k ell/pi, then U=0. No restriction on the transverse spectrum, eigenvalue multiplicity, or geometry of A has been inserted. QED.

# theorem thm:no_physical_straight_product_zero_cell

## statement

For the fixed prescribed k,d and any nonempty admissible smooth sound-soft obstacle D, its actual coefficient-one total field U has neither a local nonzero constant-coefficient directional ODE nor an entire bounded straight-product zero cell C={y+t e:y in A,a<t<b} as specified in statement.md, for any real unit e and bounded nonempty planar open A. The cell may touch the obstacle boundary and its own lateral boundary need not be regular. No claim that arbitrary bounded complex nonzero components have this geometry is made.

## proof

The local ODE conclusion is the preceding physical rigidity lemma. If an alleged product cell existed, its continuous full zero trace and boundedness would give U|C in H_0^1(C) by the zero-cell cutoff lemma. Apply the longitudinal sine lemma in the orthogonal coordinates with axis e. If every sine coefficient vanishes, U=0 on C and analyticity in G contradicts the unit plane at infinity. Otherwise let N be the finite set of positive integers n<k(b-a)/pi and set

    P(z)=product_{n in N}(z^2+(n pi/(b-a))^2).

This is a nonzero polynomial. The finite expansion shows P(partial_e)U=0 in distributions on C; since U is analytic there, this is a classical identity on the nonempty open set C. The local ODE conclusion rules it out. Translations and orthogonal coordinate changes preserve all arguments; the direction d was arbitrary throughout. QED.

# First unsupported extension and reproducibility

The claim is an exact obstruction to a particular full-zero-cell construction, using the physical field rather than an auxiliary separable standing wave. Its proof contains all dependencies and no numerical computation or finite Green-source premise. A fresh verifier must receive this full text and the complete statement.md.

The first unsupported extension is to assert that an arbitrary curved ambiguity-producing bounded zero component admits the same finite constant-coefficient longitudinal ODE. General domains have no product sine separation; straightening their boundaries introduces variable coefficients that no longer commute globally with the physical Helmholtz operator. Thus this theorem does not exclude the remaining curved bounded components and does not solve the original uniqueness or exact-pair target.


Use AGENTS.md to verify the above proof for the statement.