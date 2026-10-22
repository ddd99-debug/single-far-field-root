# Controlled restriction after the actual first coupling

UNVERIFIED AUTHOR ANALYSIS; all proofs below are internal to this note.
It does not consume the unverified coupling candidate as an accepted fact.
The candidate equations are tested conditionally here, with their derivation
in PROOF.md. No new fact has been submitted or accepted in this round.

## 1. A precise bound which is sufficient

Let S be a subset of the integers whose tail minimum spacing tends to
infinity. Let E be a fixed nonempty finite set of integers, and put Lambda=S+E.
On the circle use the orthonormal exponentials e_j(theta)=exp(ijtheta)/sqrt(2pi).
Let H_Lambda be their closed span. Then for every nonempty open arc I,

    ||f||_(L2(I)) >= c_(I,S,E)||f||_(L2(T)), f in H_Lambda,    (R1)

for a strictly positive constant. Restriction is injective and has closed
range. If f in H_Lambda is analytic on one arc, it is analytic on the
entire circle. This permits a finite set of shifted copies of the sparse
spectrum; individual frequencies need not have increasingly large gaps.

Here is a self-contained quantitative tail proof. Choose a nonnegative
smooth w, nonzero and compactly supported in I. Put R=max_(e in E)|e|.
The finite matrix

    G_(e,e')=(1/(2pi)) integral w exp(i(e-e')theta)

is positive definite: a nonzero trigonometric polynomial with frequencies
in E cannot vanish on an open interval, as follows on multiplying it by
a suitable exponential from the polynomial identity theorem. Let gamma>0
be its least eigenvalue. Twice integrating by parts supplies a constant C
such that every nonzero Fourier coefficient of w has modulus at most
C/|j|^2, with the factor 1/(2pi) included in C.

Remove finitely many centers from S so that remaining centers are mutually
at least Delta apart, where Delta>=4R. The clusters s+E are disjoint.
In the weighted Fourier Gram matrix, the diagonal blocks are all G.
For a row in any cluster, the sum of moduli of all off-block entries is
at most

    2|E|C sum_(q>=1)(q Delta-2R)^(-2)
       <=8|E|C Delta^(-2) sum_(q>=1)q^(-2).                (R2)

Choose Delta so this is less than gamma/2. The inequality
2|a b|<=|a|^2+|b|^2 bounds the entire off-block form by that row bound
times the squared coefficient norm. Thus on the tail clusters

    ||f||_(L2(I))^2 >= gamma/[2||w||_infinity] ||f||_2^2.    (R3)

There are only finitely many remaining frequencies, irrespective of any
overlap between removed and retained clusters. To prove injectivity after
restoring this finite head, suppose f vanishes on I and choose J compactly
inside I. Take the tail estimate (R3) for J. If its finite complementary
head is {lambda_1,...,lambda_N}, choose a small nonzero h such that all
N forward translates of J stay in I and
exp(i(m-lambda_j)h)!=1 for every tail m and every j. Only countably many
h are forbidden. The product of translation differences

    product_(j=1)^N (T_h-exp(i lambda_j h))

kills the head, remains supported in the tail, and vanishes on J.
Its vanishing follows from (R3), and its nonzero tail multipliers kill
every coefficient of f in the tail. The remaining finite polynomial is
also zero. With an empty head simply use (R3).

For the full lower bound, a sequence f_j of global norm one with restricted
norm tending to zero has a weakly convergent subsequence. Its limit
vanishes on I, hence is zero by injectivity. The finite head projections
tend strongly to zero, and (R3) makes the tails tend strongly to zero as
well, a contradiction. This proves (R1); the Cauchy criterion then gives
closed range.

For analytic reconstruction take I_0 compactly inside an analytic arc
I_1 of f, with bounds |q^(j)|<=M j! a^(-j) for its analytic representative
q on I_1. The j-th finite difference Delta_h^j f is still in H_Lambda.
Its restriction on I_0 equals the corresponding difference of q for
sufficiently small h. Applying (R1), dividing by |h|^j and using Parseval
and Fatou as h tends to zero gives

    ||partial_theta^j f||_2 <= C M sqrt(|I_0|) j! a^(-j).

The one-dimensional Sobolev inequality applied also to the next derivative
gives uniform factorial derivative bounds, with a smaller positive radius.
Taylor's remainder proves global real analyticity. No convergent Fourier
series was assumed in advance.

This finite-cluster result is consistent with the broader sparse-set
Ingham theorem in Capistrano-Filho, Komornik and Pazoto,
*Observability of the linear Zakharov--Kuznetsov equation*,
[arXiv:2311.09844v3](https://arxiv.org/abs/2311.09844v3), section 3,
Theorem 3.2 and the preceding definition. Their notion of sparse allows
finite unions of large-gap sets; it is broader than pairwise tail gaps.
The current version and section 3 were personally read; its general theorem
is stated there by reference, so that general theorem's original proof
is not claimed as read. The elementary proof above is the proof used here.
Matlas returned unrelated results for three targeted queries; no unrelated
hit is used as a dependency. Exact PDF and once-extracted text are in the
worker's downloads/2311.09844v3.{pdf,txt}.

One explicit sufficient perturbation bound can now be stated. Suppose
vectors k_j, j in Lambda, satisfy for some a>0, with hats denoting
coefficients in the orthonormal exponential basis,

    sum_(j in Lambda) sum_(ell in Z)
                  exp(2a|ell|)|hat k_j(ell)|^2 < infinity.  (R4)

Define T e_j=e_j+k_j and M=T(H_Lambda). Then M is a proper closed
subspace of L2(T), restriction on M is injective and bounded below on
every nonempty arc, and analytic restriction on an arc implies global
analyticity. This supplies a concrete norm test for a fixed synthesized
angular space; it is stronger than a bare formal expansion.

Proof: (R4) makes K=T-inclusion Hilbert--Schmidt and hence compact.
Cauchy--Schwarz in the j index and then the exponentially weighted ell
index show K maps bounded sets to uniformly analytic functions; specifically
||partial_theta^q Kf||_infinity<=C_a q!(2/a)^q ||f||_2 times the square
root of (R4). This follows from t^q<=q!(2/a)^q exp(at/2) and summability
of exp(-a|ell|). The kernel of T is finite dimensional by the orthonormal
sequence/compactness argument. On its orthogonal complement T is bounded
below: otherwise compactness of K turns a normalized weakly convergent
sequence with Tf_j->0 into a strongly convergent nonzero kernel vector
in that complement. Thus M is closed and minimal preimages are bounded.

If g=Tf is analytic on an arc, f=g-Kf is analytic there, so the preceding
reconstruction makes f, hence g, analytic everywhere. In particular zero
restriction of g implies g=0. If a lower bound for restriction of M
failed, take normalized g_j in M with small restrictions and bounded
minimal preimages f_j. A weakly convergent subsequence and compact K give
a limit g with zero restriction, hence g=0. Minimality gives f=0 and
Kf_j->0. Then (R1) applied to f_j forces ||f_j||->0, a contradiction.

The complement of H_Lambda is infinite dimensional: the bounded finite
clusters leave arbitrarily long gaps, and the case of finite S is even
more direct. If M were all of L2, its bounded minimal-preimage map R
would give I=QKR on that infinite-dimensional complement, with Q its
orthogonal projection, making the identity compact. This is impossible
on an orthonormal sequence. Therefore M is proper.

The safe-fluid-box continuation mechanism would apply to a FIXED such M
if actual open fluid slices were known to lie in it. In a safe box the
slice is an analytic L2-valued function of meridian variables. Every
continuous annihilator of the closed restricted range propagates its
zero by the analytic identity theorem. Across overlapping boxes, globally
analytic auxiliary angular representatives agree on an overlap arc and
therefore on the larger safe arc. This never assigns physical values in
material. Properness still needs a separate source-end test; it is not
itself a prescribed-plane contradiction.

## 2. What the actual first coupling supplies and fails to supply

The candidate calculates g_2-g_1=epsilon cos(r theta). Through n+6,
the forced angular functions are in S_b+{-r,0,r}, plus homogeneous
resonant functions still in S_b. Thus (R1) is a plausible bounded
restriction for this finite set of coefficients. The appearance of
sidebands has NOT refuted every useful restriction space.

The natural unweighted synthesis of the first added jet, however, is
not a bounded perturbation on all arithmetic channels when S_b is
infinite: the n+4 H coefficient sends e_m to

    -n epsilon/(2eta zeta)(e_(m+r)+e_(m-r)).                (R5)

After finitely many frequencies these outputs are disjoint and outside
S_b. Their norms grow linearly with n. This rules out a bounded, let
alone compact analytic-smoothing, estimate for this RAW jet operator.
It does not rule out a resummed map at a fixed nonzero perturbation.

The forced B coefficient gives the same issue after the actual next
compatibility has been imposed. Write c=sqrt(b). Along an infinite
positive arithmetic channel, m=c(n+3/2)+O(1/n); c is irrational, since
the rational case of S_b is finite. For fixed nonzero integer q,
formula (6) of the candidate has

    B_(m+q)/(n g_q A_m)
        -> 2/(kappa eta zeta) * (2c-q)/(3c-q).             (R6)

Both denominator and numerator are nonzero. Thus no decay appears at
the first completed resonant solve. Dividing these columns artificially
by n leaves a nonzero limiting shifted column, still not compact.
Such rescaling changes the proposed coefficient norm and cannot be
silently inserted as a uniform angular estimate.

The conditional compact-space obstruction in the candidate is stronger:
if actual compatible germs occur at infinitely many leading degrees,
any fixed closed angular space containing all their slices has an
infinite-dimensional intersection with H_(S_b)^perp. A compact deformation
of H_(S_b) has a finite-dimensional such intersection. This is a precise
failure of that particular replacement UNDER ITS PRINTED EXISTENCE
HYPOTHESIS. The full recurrence has not proved that existence hypothesis;
it might eliminate all or all but finitely many channels.

Nor does unbounded first variation prove failure of every Riesz-type
replacement. For example, if phi is a real-analytic orientation-preserving
circle diffeomorphism and w is nonvanishing analytic, then

    M={w(theta)f(phi(theta)): f in H_(S_b)}

has lower restriction bounds by change of variables, using the positive
minimum/finite maximum of |w| and phi'. Analytic reconstruction follows
by division by w and composition with phi^(-1). For
phi_epsilon(theta)=theta+epsilon sin(r theta), |epsilon|r<1,
the derivative on finite trigonometric sums of composition with phi_epsilon
at epsilon=0 sends e_m
to im sin(r theta)e_m, an unbounded operator on H_(S_b) if that space
is infinite dimensional. Every fixed composition map is nevertheless
bounded and boundedly invertible on L2. This is an abstract countertest
to the inference 'unbounded first-order mode coupling rules out a bounded
deformed space', not a physical counterpair or an assertion that the
actual coupling has this form.

## 3. A bound the FULL recurrence really does provide

At every resonant degree j in 3N, the new free harmonic amplitude A_j
faces, three degrees later, the same diagonal homogeneous operator

    T_j=L-c_j D,
    T_j A_j=F_j(lower amplitudes and actual wall/metric coefficients).

To see this without omitting forcing, fix all lower coefficients and
vary only A_j H_j. The variation of the next two degrees is exactly
the calculation of sections 1 and 3 of PROOF.md with n replaced by j.
The quartic coefficient is the first wall displacement; all fifth and
higher coefficients enter that variation strictly later. Linearity
therefore identifies the homogeneous operator T_j, while setting A_j=0
in the complete finite coefficient extraction defines every term of F_j.

Once any nonzero periodic leading coefficient exists, b=P/Q is a positive
rational number in reduced form, since
b=(4m^2-1)/[4(n+1)(n+2)]. At frequency ell the multiplier of T_j is

    kappa^2[Q+4P(j+1)(j+2)-4Q ell^2]/(4Q).

Hence every NONZERO multiplier has absolute value at least
kappa^2/(4Q), uniformly in j and ell. The inverse on the complement
of the full periodic kernel consequently has L2 operator norm at most
4Q/kappa^2. The same bound holds in a Fourier l1 or l2 norm weighted
by exp(a|ell|), on that complement. This is a genuine reduced inverse
bound, not an assumed spectral gap deleting zero modes.

The zero modes remain exact solvability conditions: whenever
1/4+b(j+1)(j+2)=M_j^2 with M_j a positive integer, the two Fourier
coefficients of F_j at +/-M_j must vanish, and both coefficients of
A_j at those modes remain homogeneous freedoms until later conditions.
The recurrence gives no freedom to prescribe F_j independently.

Thus arbitrarily small nonzero Fourier divisors are NOT the outstanding
problem in this fixed first-resonance diagnostic. Polynomial growth of
F_j, its angular derivatives, increasing shift width, all resonant
projections and normal convergence remain to be controlled together.
The explicit order-n terms (R5)-(R6) exhibit the first loss that such a
control must address.

## 4. Why a finite-width estimate is not yet a full producer

Even if every higher wall coefficient is theta independent, repeated
use of the fifth coefficient can move the Fourier index by repeated
steps +/-r. For a FULL compatible formal jet, induction through the T_j
equations makes each fixed-degree coefficient have finite Fourier support:
multiplication by cos(r theta), differentiation, finite coefficient
extraction, diagonal inversion and addition of the complete finite
homogeneous kernel preserve finite support. A truncated system's last
unsolved free coefficient does not yet have this property. No single finite set E independent
of the degree has been proved to contain all shifts generated by the
complete recurrence. If higher wall coefficients are arbitrary smooth
functions, even this finite-frequency simplification is absent.

There cannot be a lower bound from growing support sets alone, uniform
in N, for Lambda_N=S_b+{qr:q in Z, |q|<=N}. Fix m_0 in S_b and an arc I of
length less than 2pi/r. Choose a nonzero smooth 2pi/r-periodic function
q supported away from the image of I in the quotient circle. Its Fourier
partial sums q_N have frequencies in {qr:|q|<=N}, converge to q in L2,
and tend to zero in L2(I). Then e_(m_0)q_N have support in Lambda_N,
nonvanishing limiting global norm and vanishing restricted norm. Each
is analytic. This refutes a DEGREE-UNIFORM support-only version of (R1).
It does not refute a space with additional correlations among those
coefficients imposed by the full recurrence.

There is a further physical logical step: normal formal compatibility
does not put an actual angular slice on a nonempty OPEN fluid box in
any candidate space. The original walls are only C-infinity, and neither
the normal series of a smooth solution up to such a wall nor an arbitrary
compatible formal series is known to converge. After nonrotational wall
coupling, a Fourier projection of U also loses its own-wall zero trace,
so C076's finite-boundary-order argument for each averaged mode is no
longer available. The calculation has not silently replaced that step
by formal Taylor uniqueness.

Finally, in the diagnostic n=3,b=3/80,r=1, finite shifted support already
admits the angular mean. The explicit B_0 and n+4 trace in the candidate
show why C076's zero-mean source consumer cannot simply be reused.
Even a proved proper deformed space would need a source-sensitive
annihilator; a proper space alone may contain the actual incident trace.
No constant-coefficient Q(partial) relation on an open fluid box has
been produced, and the operator note's Q consumer is not invoked here.

After writing the candidate and this analysis, max2 read main's
MAIN_02_DEFORMED_SPACE_SOURCE_CONSUMER.md and the author-exposed sub13
advice DEFORMED_CONSUMER_AUDIT.md. MAIN_02 supplies an unverified conditional
nonaxial source consumer for a fixed compact deformation, and identifies
1 notin M as the additional axial condition. That narrows the missing
step further toward the actual producer; it does not establish the
producer. The sub13 report independently mentions the conditional
infinite-channel compact-space obstruction already written in PROOF.md.
Neither reading is a verification, a fresh reconstruction, or a new
accepted dependency; no review credit is claimed for the present candidate.

## 5. Exact first unpaid arrow and a concrete follow-up

The first unpaid estimate is a GEOMETRY-DEFINED, degree-uniform synthesis
or correlation bound for actual admissible amplitudes, strong enough to
place actual open-fluid slices in one fixed proper space with controlled
short-arc restriction. Neither (R4), fixed finite cluster width, nor a
bounded weighted-composition representation follows from the recurrence.
The current complete algebra identifies the first shifted coefficients
which that estimate must handle; it does not show that all replacements
are impossible.

A concrete different next question is to fix the exact analytic
diagnostic f_1=a_1 t^4 and f_2=a_2 t^4+epsilon cos(r theta)t^5, with the
printed negative D and first resonance, and work with the full reduced
operators T_j just described. Prove an analytic majorant for the coupled
amplitudes in a norm such as sum_j rho^j sum_ell exp(a|ell|)|hat A_j(ell)|,
retaining and testing EVERY kernel projection, or identify the first
nonzero forced kernel coefficient that prevents such a germ. The
uniform 4Q/kappa^2 inverse is already paid; forcing growth and the
infinite kernel constraints are the exact targets. This is a local
proof-architecture question, not a construction of matching obstacles,
new radii, donors or physical counterpairs. An estimate for this analytic
diagnostic would still require a separate route to the general C-infinity
X geometry and the original source consumer.
