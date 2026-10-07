# Independent analysis/quantifier review of C1 FULL_ARGUMENT_R1

Terminal verdict: PROVED, limited to the exact restricted-source theorem and explicit amplitude-template diagnostics in the frozen R1 argument, at independent informal mathematical-audit level. This is not a verifier-service return or a result about an original same-data pair.

Critical errors: none found. Blocking gaps: none found. First actual unsupported line within the selected scoped theorem: none identified. Original full problem: UNRESOLVED.

## Input binding, exposure, and evidence level

The complete file phase_081/tasks/C1/FULL_ARGUMENT_R1.md was hashed before reading:

    SHA256 87428a8b169ac124125ff607ff9bc2006baae68ee8c0d2618dd1cc7ff8934e33

An unchanged copy is C1_FROZEN_ARGUMENT_R1.md. Its main statement is at lines 200–211; the whole argument, including A–H, was read. No unreleased two-source notes were read. No author file was edited.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE NEW_CONTEXT; configured gpt-6-astra/ultra; effective backend UNVERIFIED. The review is independent of C1 authorship and separate from this reviewer's earlier auxiliary operator constructions, which are not premises here. No child or verifier was launched.

One actual native theorem search was made and archived as C1_NATIVE_SEARCH.json. Its results were off-target and none is used. The complete four-page extracted Hansen source was read, with text SHA256 9423594c6defdd345dfa1f1b9995edcec46c0ac85bce769dd531b165cb881646, and the primary PDF was independently opened on the web. Its relevant content is only the branch-disk convention and complex-source Green/far-field formulas; all carrying new deductions are proved in R1.

## Exact theorem and true scope reconstructed

The fixed data remain k>0, d in S², and p(x)=exp(ikd·x) with coefficient one. For each real c, nonzero real b, and finite polynomial constant-coefficient differential operator P with complex coefficients, define R=sqrt((x-c-ib)·(x-c-ib)) using the root with positive real part on the complement Omega of the complete closed branch disk. The claims are:

1. p+P(partial)[exp(ikR)/R] has no nonempty embedded C1 two-dimensional zero-surface patch in Omega.
2. Its scattered far field cannot be the physical far field of any nonempty original admissible sound-soft obstacle, even if the disk is not assumed contained in that obstacle.
3. Every nonzero family member has infinitely many real-center spherical degrees about c.
4. The separate explicit amplitude-matched analytic wall is legal, but its template has boundary residual at least sqrt(2) for every source phase and far-field sup-distance greater than 1/k from every actual physical far field.

The first three claims allow arbitrary finite order, not a fixed maximum degree. They do not allow a convergent infinite-order operator, nonrational prefactors, several distinct centers, arbitrary actual scattering responses, or a second physical zero wall. No passage to such a limit is present.

## 1. Algebraic logarithmic derivatives and the nontrivial Jacobian

Finite differentiation really preserves the form q=exp(ikR)A(x,R) with rational A, since R_j=(x_j-c_j-ib_j)/R and R is nonzero in Omega. For real x, the conjugate expression involves the separately algebraic Rbar. Taking real and imaginary parts of dA/A+ik dR-ik d·dx therefore makes alpha=dlog|q/p| and beta=darg(q/p) algebraic one-forms wherever q!=0. No logarithm or argument is incorrectly declared algebraic.

The outgoing expansion is also stable under arbitrary fixed finite differentiation:

    F(theta)=exp(-ik theta·c) exp(k theta·b) P(ik theta).

The square-root series at large r gives the radial and angular derivatives of the remainder needed below. On a patch with F!=0, division by F and taking a local logarithm are legal. If q were nonzero but F zero, the supplied fixed-degree Rellich argument and connected continuation on Omega would give a contradiction. Thus nonzero q implies nonzero real-analytic F.

I independently obtain from the two differentiated asymptotic formulas

    (alpha wedge beta)(partial_r,T)
       -> k T(d·theta)-k(1-d·theta)T log|F|.

The sign of the first term comes from (-1/r)(-kr T(d·theta)); the second term has the displayed negative sign. If every algebraic Cartesian minor vanished identically, this limit would vanish for every tangent T. Multiplication, rather than division near zeros, gives

    T[(1-d·theta)² |F(theta)|²]=0

on the dense open set F!=0, theta!=d. The bracket is smooth globally, so the identity extends to the entire sphere. Connectedness makes it constant, and its value at d is zero. Consequently F is zero away from d and then everywhere by continuity. This proves the required nontriviality of some algebraic minor J.

The argument does NOT prove pointwise nonvanishing of J. That weaker conclusion is precisely what the next two steps require, and R1 does not confuse the two statements.

## 2. From a merely C1 zero wall to a regular algebraic patch

On a zero wall q/p=-1, so q is nonzero and both one-forms annihilate its two-dimensional tangent space. The annihilator of such a tangent space is one-dimensional. Hence their wedge, and every Cartesian minor including the nonzero J, vanishes there.

The minimal-polynomial argument is valid. A nonzero algebraic element J has a minimal polynomial over C(x) with nonzero constant coefficient; otherwise that irreducible polynomial has a factor in its indeterminate. Clearing denominators gives a genuine nonzero polynomial constant coefficient H(x). The relation holds where rational coefficients are defined and, once cleared, extends by analytic continuity. Evaluation at J=0 gives H=0 on the wall, including points originally on a coefficient-denominator zero set. Splitting into real and imaginary coefficient polynomials supplies a nonzero real vanishing polynomial.

The least-degree step at R1 line 102 correctly avoids an unjustified analytic-boundary assumption. Choose a nonzero real polynomial of smallest degree that vanishes on the C1 patch. If its gradient vanished everywhere there, any nonzero first derivative would be a smaller-degree nonzero polynomial vanishing there. This is impossible in characteristic zero. At a point with nonzero gradient, its zero set is a regular analytic algebraic surface.

The remaining relative-openness claim follows from the ordinary C1 inverse function theorem: tangent planes of the contained C1 surface and the regular polynomial surface have the same dimension and coincide. Projection onto any pair of tangent coordinates is locally invertible on each. The polynomial surface has a unique local graph over those coordinates, so the C1 graph agrees with it on an open coordinate neighborhood. Thus the proof has legitimately obtained an analytic algebraic subpatch without assuming the original wall analytic.

## 3. Restriction to an algebraic curve and the exponential argument

The field argument in Lemma A is correct; an explicit tower is useful for checking its quantifiers. If nonconstant algebraic f(t) and algebraic A(t) lie in a finite extension E of C(t), then a polynomial relation H(t,f)=0 with positive degree in t makes t algebraic over C(f). Therefore C(t,f) is finite over C(f), and E is finite over C(t,f). Thus A is algebraic over C(f), giving a nonzero Q(f,A)=0 after clearing denominators.

If A=-exp(ikf), the entire function Q(z,-exp(ikz)) vanishes on the image of a nonconstant analytic germ, which has an accumulation point. It must vanish identically. Choosing the largest exponential degree and setting z=-it makes every lower exponential term decay relative to the highest; its nonzero polynomial coefficient cannot tend to zero. This contradiction proves the needed statement. The same reasoning works for any nonzero complex exponential rate after choosing the appropriate ray.

For the surface application, solve its regular polynomial equation as x3=h(x1,x2). At a point where the surface derivative of f=d·x-R is nonzero, one coordinate derivative is nonzero. Fixing the other coordinate produces an analytic arc with nonconstant f. The specialized polynomial for h cannot be identically zero because its x3 derivative is nonzero at that point. Thus h, R, f, and A are algebraic functions of the varying parameter on a smaller interval, and Lemma A applies. R and every used denominator remain regular on the zero-wall patch.

This excludes every point with nonzero surface derivative of f. On the connected regular subpatch, df=0 therefore makes f constant. The proof neither uses an arbitrary nonalgebraic curve nor invokes an exponential-transcendence theorem outside its one-variable algebraic scope.

## 4. Constant complex phase fibers

Away from the e-axis, the oblate coordinates (u,v,phi) are regular with u>0 and |v|<a. Such an off-axis subpatch exists because a two-dimensional embedded surface cannot lie in a line. Constancy of Im(d·x-R) makes v=v0. Since v is a coordinate, its level set is a regular two-surface; the contained two-surface is relatively open there by the same dimension/projection argument.

Writing d=sigma e+tau e1, the real phase restriction is

    d·c + tau sqrt((u²+a²)(1-v0²/a²)) cos(phi)
         -u(1+sigma v0/a).

For tau>0 its phi derivative is -tau sqrt((u²+a²)(1-v0²/a²)) sin(phi). It cannot vanish throughout an open (u,phi) rectangle. The exceptional phi=0,pi lines are only one-dimensional, so they do not rescue a surface. For tau=0, sigma=+/-1 and the u derivative is -(1+sigma v0/a), which is strictly negative because |v0|<a. Thus no two-dimensional constant complex-phase fiber exists. This closes the new arbitrary-finite-multipole wall exclusion.

## 5. Independent exact counterattack on the critical locus

I tested the tempting but false strengthening that the Jacobian is nowhere zero. For a monopole with k=a=1 and axial incidence d=sigma e, put T=u²+v². Direct differentiation gives

    alpha_u=-u/T, alpha_v=-1-v/T,
    beta_u=1+sigma v+v/T, beta_v=sigma u-u/T,
    J=1+sigma v+[1+2v+sigma(v²-u²)]/T.

The script C1_exact_countertest.py checks the complete polynomial numerator identity with exact rational coefficients for both sigma signs. For sigma=+1, J=0 on the circle specified by u²=3/4, v=-1/2. At this circle both beta components vanish; therefore local critical sets really occur. However the Jacobian of (Re f,Im f) in (u,v) is 1+sigma v=1/2 there, so f is not constant on a surface. At u=1,v=0 the same J is 1, confirming nontriviality. This is not a counterexample to R1; it confirms that its D–E steps do indispensable work after C.

The script also checks the nonaxial phi-derivative squared at a rational direction, and the exact rational constants used in G–H. All checks passed; raw output is C1_exact_output.json. These computations are independent algebra checks, not a numerical PDE certificate or a finite-sample substitute for the proofs above.

## 6. Physical far-field consequence and infinite angular tail

The supporting-point argument in F preserves the true domains. A nonempty open obstacle cannot be confined to the disk plane, so some positive height maximum or negative height minimum exists. At the corresponding smooth physical wall point, the local exterior side connects to the supporting outer half-space. That path remains strictly off the disk plane and then reaches infinity, so it lies in the legal unbounded component of G_D intersect Omega. Rellich comparison therefore holds on the exterior side of an open wall patch. Taking the actual zero trace produces precisely the forbidden C1 zero-surface patch. No assumption that the disk lies inside D is needed.

For the infinite-degree claim, a finite spherical-harmonic sum about c would restrict to an algebraic function of t=theta·e on every meridian. Choose a meridian on which P(ik theta) is not identically zero; such a meridian exists if q!=0. On an interval avoiding its zeros, the quotient would make exp(ka t) algebraic, contrary to Lemma A. The removed translation phase is exactly the change from a fixed origin to the real center c; this is not a silent finite-mode approximation.

## 7. Explicit amplitude wall and optical-theorem separation

Although the principal assignment concerned A–F, the full R1 main statement includes G–H, so those were also checked. Positivity of u(v) gives a graph in valid oblate coordinates. The nonzero derivative of rho² at each endpoint makes z analytic in rho² and supplies regular caps. The closed disk lies strictly inside because u(v) has a positive lower bound; neighborhoods on both sides of every disk point are included. The exterior u>u(v) is connected by first increasing u beyond the graph maximum and then varying angular coordinates. Thus the construction gives an actual legal analytic obstacle, though its chosen q is not its physical scattered field.

The phase formula and the two endpoint values in G are correct. Their span exceeds pi, so some two ratios q/p are antipodal for every source phase. The identity |1+w|²+|1-w|²=4 then proves the unnormalized supremum residual bound on the complete surface.

The optical-theorem normalization in H is also consistent. On an enclosing sphere, write A=int pbar partial_n s and B=int s partial_n pbar. The cross-current has imaginary part Im(A+conjugate(B))=-Im(B-A)=-4pi Im F(d); the outgoing self-current is k int|F|². Zero complete Dirichlet flux yields the stated identity. This uses every physical wall and no single-component positivity.

For f=kF and f0=4 exp(i gamma) exp(theta·d), the normalized squared L² norm is 8 sinh(2), while Im f0(d)<=4e. The sup-error bounds both forward evaluation and the normalized L² difference, yielding h<=(2alpha+1)epsilon+epsilon². Exact rational checks give alpha²>4015/144, h>2431/144>16, alpha<11/2, and a right side <13 if epsilon<=1. Hence the strict far-field separation >1/k follows. Translation multiplies by a unit-modulus phase equal to one at the forward direction, so the argument returns correctly to the fixed original k,d and incident coefficient.

## Source scope, limitations, and first open arrow

Hansen2011GaussianBeamTransmission, equations (3)–(4), provides the primary complex-source Green expression, disk cut, and outgoing exponential angular factor. The full source was read. Its finite-L transducer approximations and neglect of transducer interactions are not used as exact physical-realization premises. No external algebraic-transcendence result is needed because Lemma A gives its own proof.

No author correction is required by this review. No first unsupported line was identified within the frozen restricted theorem. The first unproved extension would be to multiple genuinely distinct centers, infinite-order/nonrational source controls, or arbitrary actual scattering responses; none is asserted in R1. Toward the original target, a second complete distinct legal zero wall for an actual fixed-plane-wave response is still unconstructed and unexcluded.

This verdict does not promote an auxiliary family exclusion into uniqueness of arbitrary physical obstacles. No verifier service was called, and no formalization was performed. Root retains adjudication authority.
