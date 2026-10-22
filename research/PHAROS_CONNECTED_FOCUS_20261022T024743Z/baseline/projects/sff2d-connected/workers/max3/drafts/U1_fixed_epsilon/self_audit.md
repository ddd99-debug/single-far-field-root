# Fixed-epsilon whole-proof self-audit

Worker max3, 2026-10-22. AUTHOR self-audit only; no native verdict.
The audited object is fixed_epsilon_obstruction.md in this directory.
Equation numbers below refer to that manuscript. The test result is
NOT REFUTED: no carrying gap identified by this audit. That is not a
substitute for independent review and the native verifier.

## Quantifiers and dependency checks

The claim is for each one sufficiently small nonzero real epsilon and
one hypothetical order-four v on both complete smooth closed halves.
Every subsequent shrinking radius and bound may depend on this fixed
pair. Equation (66) uses r tending to zero, not epsilon tending to zero.
No epsilon derivative, family, difference quotient, limiting compactness,
or uniform bound on hypothetical solutions enters the proof.

Native483bc1 is the sole predecessor. It supplies the exact geometry and
the analytic reference defect. The new result is not inferred from its
first-variation conclusion. The entire unverified collar argument has
been independently adopted into Sections 3–5, rather than listed as a
native predecessor. Its complete source and the complete advisory audit
were read, and their hashes match the assignment. The primary CDN
carrying proof was freshly read because uniformity in this adoption is
an actual load-bearing external use. MHP's endpoint statement is not
used as a black box; the whole kernel calculation is present.

## The finite-jet bridge

Flat wall composition really gives both pure-axis jets zero. Taking PDE
derivatives and limits within the original fluid gives (5) with common
overlap jets. Induction on either even index kills all even-index terms;
there is no claim that the odd mixed coefficients vanish. Exact order
four makes the odd harmonic quartic nonzero, with coefficient (9).

In the finite lift induction, the residual homogeneous term B_n has
Laplacian -k^2 times the already matched degree n-2 residual, hence is
harmonic. The scalar radial coefficient in (7) cancels because
4m(n+m) times that coefficient equals -k^2 times the preceding one.
Thus the reference is an exact entire solution, not a Taylor polynomial
mistaken for a solution. Its finite sum matches all jets through ten
and preserves both odd parities. The collar input is therefore actually
met. No step presumes the unknown infinite Taylor series converges.

## Complete collar adoption

The rescaled operator (18) retains determinant-one principal matrix,
mixed term -2G', drift -G'', and potential (kr)^2. The trace for w=v-A
is -A on the actual wall, not zero. The lift b_r(xi) removes that trace
and its exact forcing is (19); no mixed-term contribution acts on that
constant-normal lift. Original H^1 scale and forcing analytic scale are
both r^11. Their amplitudes may depend on A and v, while the Cauchy disk
and factorial bases stay fixed after shrinking the physical radius.

CDN's input is checked at every nonzero negative parameter. There is a
uniform compactly localized zero-Dirichlet H^2 estimate by odd extension
and small principal perturbation. All tangential derivatives keep zero
trace, so this specialization does not need a new low-order estimate
for arbitrary boundary data. Normal recovery uses a uniformly invertible
coefficient. The primary proof allows the fixed nested rectangular
domains. Neither the vertex nor artificial rectangle corners are treated
as analytic physical boundary points.

Taylor convergence using all factorial derivative bounds identifies a
true PDE extension; an arbitrary smooth Taylor extension is used only
for (10). All-scale rectangle intersections are connected and contain
original fluid, so there is one extension. Opposite negative families
are disjoint, and the original open overlap glues the two fluid fields.
The resulting sector is slightly wider than the three quadrants. It
does not fill the missing quadrant or prove a full-disk extension.

The full kernel identity (28) includes t=0 and t=r through removable
continuity. The beta integral (27) was rechecked, including j=l=0,
where it is (r^2-t^2)/2. The telescoping inner coefficient leaves
t^n-(-r)^n, with the right sign. Volterra invertibility supplies both
orders of inverse on continuous ray functions. Thus it includes flat
functions and does not use jet equality for injectivity. Complex eta
is allowed since every identity is justified by convergent entire
kernel series, giving the later complex-ray inverse.

The m=0 upper endpoint in harmonic reduction is f, not zero. With that
endpoint, the coefficient identity (29) cancels all neighboring terms.
The potential has a common zero limit because an angular arc integral
is O(r^11); it is not separately normalized on different sectors.
The product-domain bound uses genuine Cauchy disks of radius comparable
to r in two independent variables. All second mixed derivatives needed
for the physical coordinate estimates are included.

## Exact normal quotients and branch ledger

Both fields satisfy f(axis)=-g_j times its averaged coordinate-normal
derivative, so the two minus signs cancel in (42). On negative real
parameters D(-r)<0 for small r, and its sign is kept algebraically.
Only the modulus enters the lower bound. There is no division by q,
g_j, or an oscillating cosine. At zeros of q the same identities and
bounds remain valid.

The positive endpoint zero identities are first genuine physical
identities, with the other half supplying the internal axis, then
holomorphic identities on the parameter sector. The segments and a
complex neighborhood are inside the one product domain. The complete
identities, not real-ray bounds, are continued.

At a negative physical horizontal point the pair is (-r,-r), with
arguments pi,-pi. At a rotated positive vertical parameter tau=ir it
is (-r,r). Equation (55) evaluates at the latter pair. Its real part
is the sum of the two physical harmonic traces; it is never asserted
to be the value at the former pair. Negative physical wall graphs are
not identified with g_v^+(ir) or g_h^+(ir).

The sharp negative graph bound (38) is reproved by the small-root
contraction with E_-, rather than imported from the collar's weaker
b_0 estimate. The original b is retained in all final comparisons.
The full known Q derivative is O(r^(-3/2)E_*), including the m=0
derivative and both complete m>=1 tails. All segment shifts change
the known exponents by o(1).

The error accounting was recomputed from the exact subtraction:

| source of ratio error | bound after division by B_j~r |
| --- | --- |
| unknown V-A first normal derivative | r^9 |
| displacement of A's first derivative | r abs(g_j) <= C abs(epsilon) E_* |
| known epsilon Q derivative in denominator times R_j | abs(epsilon) r^(-1/2) E_* |
| sine-product denominator displacement | absorbed by the preceding term |

Multiplication by the already extracted |epsilon|E_* gives exactly
(47). A bare polynomial error is never added to the exponential-scale
data. All field-dependent constants are fixed before the r_n limit.

## Weighted compositions and full common-field compatibility

The bound (49) explicitly absorbs negative polynomial powers by part
of the radial decay, preserving the endpoint envelope itself. This is
needed for the nonlinear p=-1/2 term; simply bounding t^p by one
would fail. The beta/Gamma estimate then bounds all terms of both
complete operators at once and yields the extra r^(5/2) in (51).
Sums of envelope bounds are handled at the level of absolute integrals;
no unjustified analytic splitting of an error is used. A rotation is an
identity of the complete kernels, and the bound on the rotated input
was already proved throughout the relevant complex domain.

The two equations in (56) follow algebraically from the actual single
F and the exact inverse. They are not imposed on unknown separate
sector solutions. The analytic part and every flat harmonic part are
still in F. Analytic axis-zero homogeneous contributions have zero
axis traces; additional flat contributions have to satisfy the very
same exact averaged-wall identity. The four errors in (46) cannot be
chosen independently to cancel the reference defects.

The two full defects in (60) have the exact native operator signs K,
-K and the two error combinations (62). Evenness of R_j makes the
physical negative multiplier R_j(-r)=R_j(r), and makes R_j(ir) real
when taking real parts. The normalized residual is (66), with powers
r^5 and r^(-9/2) times an extra E_-. Either defect contradicts the
accepted nonzero limit; both were retained and derived.

## Required countertests

The construct-counterexamples skill was applied to the fragile
real-to-complex error step using the diagnostic already in the assigned
348-line probe. Let an integer m>=2, d=mc+ib, and

    f_d(z)=z^4 exp(-d/sqrt(z)), h_1=Re f_d,
    h_2(x,y)=h_1(y,x).

On a sufficiently narrow enlargement of the three-quadrant sector,
these are compatible smooth flat harmonic fields. The exponent real
coefficients of h_1 on +x,+y,-x,-y are respectively

    mc, (mc+b)/sqrt(2), b, (mc-b)/sqrt(2).

Using (c+b)/sqrt(2)=c and (c-b)/sqrt(2)=b, the second and fourth
coefficients are c+(m-1)c/sqrt(2) and b+(m-1)c/sqrt(2).
Thus both positive-axis traces of h_1-h_2 are o(r^N E_+) for every fixed N,
whereas on r_n=(c/(2*pi*n))^2 its negative horizontal trace divided
by r_n^4 E_-(r_n) tends to 1, and its negative vertical trace has
limit -1. Indeed the negative-horizontal phase is mc/sqrt(r_n)=2*pi*m*n.

Applying the full T_K produces actual positive-k Helmholtz diagnostic
fields. The same endpoint estimate (50),(51), with p=4, proves the
correction is O(r^(13/2) times the corresponding envelope), so the
two limits persist. These examples refute exponential rotation based
only on tiny positive real traces, even with all finite jets, the PDE,
and complete three-sector compatibility.

They do not refute (47): no actual common moving-wall zero identities
have been imposed on them. In fact the common-potential identity (56)
shows their positive complex traces after S_K on tau=ir must carry a
term of order r^4 E_-. They therefore fail the r^9 E_-+epsilon times
r^(-1/2)E_-^2 bound at those complex points. The new proof excludes
precisely that missing premise by the exact zero-wall quotient.
Status for the new theorem: NOT REFUTED, not established by this test.

At k=0 the coefficient k^2L/15 vanishes, so the contradiction does not
persist. One must use a nondegenerate Cxy reference in that comparison,
not set a=0 in a quotient by a sin(at). The harmonic examples
u=Im P, v=Im(P^2) with a holomorphic flat perturbation P of z^2
therefore do not contradict this positive-k argument. The proof keeps
the positive potential in (18),(29) and in the native coefficient.

## Outcome and first unpaid arrow

No carrying error was identified by this self-audit. The candidate
contains a complete author-level proof, not a conditional consumer of
an unaccepted lemma. The next unpaid arrow is whole-result independent
review and, only if separately authorized by main, the serialized
native gate. There is no unresolved mathematical interface identified
within the stated candidate; this wording does not assert native
correctness. General QCE and original far-field uniqueness remain open.
