# Complete author-proof comparison and hostile review

Review date: 2026-09-08 UTC. This report is bound by the final manifest to
the exact `operator_countermodel/proof.md` and `STATEMENT.md` bytes read.
The entire proof and statement were inspected, including the additional
individual-column nonvanishing assertion, optical identities and dense
range. Native-verifier status is not a premise of this review.

**Finding:** no material mathematical defect found in the final
four-weight operator theorem. It remains strictly an operator
countermodel, with no asserted obstacle or exterior PDE realization.

## 1. Independent core derivation and source correspondence

`FOUR_WEIGHT_INDEPENDENT_CHECK.md` supplies the independent derivation
of the core formula specification. It checks all distribution orders,
the smoothing exponential, reciprocal conventions, exact matching set,
and joint derivative. The final author proof uses the same theta=pi/6,
epsilon=1/100 and weights x,y,1-t^2+s,s. Its norm bounds imply
0<=K and ||K||<4/25<1 at every real frequency. The displayed first
inequality for the third weight uses (1+|s|)^2<=2(1+s^2); the subsequent
sum is bounded by 4(1+s^2). There is no operator-commutation assumption
hidden in that estimate.

The initial three-weight proposal and the precise joint first-order
null direction are preserved in `INITIAL_THREE_WEIGHT_REVIEW.md`. The
root changed the design before freezing to address that real limitation.
The old design still met the initially listed separate frequency and
tangent tests; it did not meet the subsequently identified stronger
joint-frequency test. This history is not described as a native
rejection or a physical counterexample.

Sections 1–3 of the final proof correctly extend the positive harmonic
pairing to distributions. Every weighted distribution has polynomially
growing coefficients; the heat weights make the quadratic series
absolutely convergent. Zero sum forces xg=yg=0 at the matching frequency,
and the local-coordinate point-support argument eliminates every
derivative of the two Dirac masses. At other frequencies the nonzero
constant fourth multiplier annihilates only the zero distribution.
Congruence by the invertible finite-rank adjustment preserves the exact
kernel description.

The real J-commutation calculation includes the t-moment sign and the
anti-linearity of J. The odd/odd/even/even parity of the four weights
ensures J K J=K. Since J H J=H*, the product H exp(iK)H has exactly
J S J=S*, rather than the incorrect ordinary commutation with J.

Section 4's two-ended analytic kernel estimate for K^n is sufficient
for the full exponential. The factorial series converges normally on
every relevant complex angular compact and local complex frequency
neighborhood. The proof does not assert entire-frequency or
upper-half-plane resolvent analyticity; q=k+i,k-i are explicitly
excluded from the rational construction. The normalized F is used
only for q>0.

The inverse extension of phi(K)=iI+C to distributions is valid. For
distribution v, the formula

    u=v/i-phi(K)^(-1)(Cv/i)

uses the L^2 inverse only on a smooth function. Substitution gives
phi(K)u=v. Any distributional kernel vector is smooth because
iu=-Cu, then vanishes by L^2 invertibility. The same identity bounds
the inverse on each Sobolev space. This is stronger than the core
kernel argument needed in the independent check and does not use a
spectral theorem on distributions or an inverse of the compact K.

## 2. Exactly one matching column

The equation (S_2-S_1)delta_e=0 reduces to
H delta_e in P span{delta_d,delta_(-d)} only at q=k. Comparing singular
Dirac coefficients first excludes all other directions. At either
pole it fixes the candidate combination uniquely. The d column matches,
while the -d column differs from its sole candidate by
2i sin(theta)c, a nonzero smooth constant. Allowing arbitrary complex
linear combinations or higher-order distributions does not evade
this comparison; the preceding kernel calculation has already removed
all derivatives. The common normalized column is
(exp(2i theta)-1)/(2ik), which is nonzero.

The full distribution kernel has dimension two, but every nonzero
element retains an atomic singularity at a pole. It has zero
intersection with L^2. This proves L^2 injectivity of the difference
at every positive frequency without contradicting the matching Dirac
column. Reciprocity makes the L^2 adjoint injective as well, so the
range is dense. Neither closed range nor a bounded inverse of the
difference is asserted.

## 3. Additional assertion: every individual column is nonzero

S_1-I has its same nonzero constant column at every direction. The
new S_2 assertion also holds. Suppose S_2 delta_e=delta_e and put
v=H delta_e=delta_e+z c. Then

    (E-I)v=-2i b c, b=sin(theta)>0.

With the author's inner product linear in the first variable,

    <c,v>=(1+conj(z))/(4pi)=(a-i b)/(4pi),
    Im<-2i b c,v>=-2ab/(4pi)<0,

where a=cos(theta)>0. Thus the sign and normalization in the proposed
contradiction are correct and independent of the incident direction e.

For completeness, the distributional positive-sector step can be
proved without defining K^(1/2) on arbitrary distributions. Let v_N
be the real-spherical-harmonic truncation of v. On L^2,

    Im<(E-I)v_N,v_N>=<sin(K)v_N,v_N> >=0,

because the spectrum of K lies in [0,4/25]. The operator sin(K) is
smoothing by its full power series, with the same two-ended kernel
estimates as E-I. Harmonic truncations converge in distributions and
remain bounded in a fixed negative Sobolev norm. Smoothing then gives
sin(K)v_N -> sin(K)v in every positive Sobolev norm. Splitting the
quadratic-form difference into its two terms proves convergence of
the pairings. Consequently the distributional limit is nonnegative,
contradicting the explicitly negative value above. This is the
alternative approximation argument already supplied in the author
proof, written out to expose its topology. No extra positivity
premise is needed.

The real-part identity also shown in the proof is deliberately not
used as a contradiction. In fact its value is -2b^2/(4pi), exactly
consistent with -||-2ibc||^2/2. The author correctly labels that
attempt insufficient and uses the imaginary spectral sector instead.

## 4. Joint rank three, complexification and all fixed C^m estimates

At the base all four incident-side weights vanish. Differentiating
the full kernel therefore kills derivatives of A and of the scalar
prefactor. Frequency selects the output weight 1-t^2; the two
incident tangent derivatives select x,y. The finite-rank correction
in P^(-1)H delta_e has no first derivative at d. Thus the exact
derivative is the injective fixed output factor applied to

    [(1-t^2)sigma+x u+y v] A delta_d.

A delta_d is analytic and not identically zero. Its nonzero open
patch and analyticity reduce a putative linear dependence to a
polynomial identity on the sphere. Evaluating at the equatorial
axis points proves independence over C, not merely over R. The
normalizing factor 2pi/(iq) contributes no extra derivative term
because the underlying column difference vanishes at the base.

The proof obtains column real analyticity from the joint kernel.
It does not incorrectly treat e->delta_e as an analytic map when
tested against arbitrary C-infinity functions. Ordinary first-order
distributional differentiation is sufficient for the explicit formula.

For each fixed m, an injective finite-dimensional derivative into C^m
has a positive minimum norm on the unit parameter sphere. The C^m
Taylor remainder is little-o of the parameter norm. This proves the
claimed lower bound, after using equivalence of local spherical
coordinates and |e-d|. Constants and neighborhoods may depend on m
and k; the theorem does not assert otherwise. The complexified
derivative is injective by the same three-function independence.

## 5. Reciprocity, optical factors and primary-source comparison

For S=I+iqF/(2pi), multiplying S*S=SS*=I gives

    F-F*=iq F*F/(2pi)=iq FF*/(2pi).

The reciprocal kernel convention follows from JFJ=F*, with the two
complex conjugations explicitly canceling to give
f(omega,e)=f(-e,-omega). At a diagonal kernel value the first
optical identity becomes exactly

    2 Im f(e,e)=q/(2pi) integral |f(omega,e)|^2 d omega.

The factors of two, pi and q are consistent with ordinary area
measure and unit-mass Dirac columns.

The primary Colton PDF was independently opened. Its Section 3,
Theorem 3.4, equations (3-5),(3-6), and the subsequent definition of S
on printed pages 82–83 give this normalization and the normality/
unitarity identities for the sound-soft problem. The proof's use of
the Dirichlet boundary trace is visible in Lemma 3.3. These are
necessary properties of actual scattering, not a converse realization
theorem. [Primary source](https://library.slmath.org/books/Book47/files/colton.pdf).
This is a focused source comparison, not a claim to have independently
read or audited the entire 44-page chapter. No full PDF was copied into
the public audit directory.

## 6. Scope retained

The author statement correctly claims abstract real-frequency analytic,
reciprocal, unitary families, exactly one matching nonzero Dirac column,
nonzero individual columns, joint first-order separation, and L^2
injectivity with dense range. Those conditions are shown insufficient
by this exact construction at their stated operator level.

It does not realize an obstacle, potential, local scatterer, full
Dirichlet boundary, physical near field, outgoing field, or a physical
resolvent. In particular, the model is not asserted to satisfy every
additional boundary or geometric condition derived for actual
obstacles. It is not a counterexample to the original coefficient-one
plane-wave uniqueness problem. No original-goal status change follows.

The initial notation used H for both the Hilbert space and the unitary
finite-rank operator; interpreting the space as script-H resolves the
prose unambiguously. This is a notation clarification, not a
mathematical repair. Final source hashes and any such pre-freeze
notation-only changes are recorded separately.

All writes from this review are confined to the authorized new audit
directory. No author proof, prior frozen file, native request, Git/
GitHub state, Goal, B, installation, account or publication was changed.
