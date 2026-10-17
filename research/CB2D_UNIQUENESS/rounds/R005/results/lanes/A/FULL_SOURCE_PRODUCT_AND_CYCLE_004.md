# R005 A004: a nonzero source-product fiber and the full closed-collar pairing

Status: AUTHOR_RESEARCH. This continues A003 with two global source calculations. The first proves a new scoped fiber restriction using the complete deck action and the original unit plane. The second evaluates, and fails to sign, a full two-source correlation on a conditional compact cyclic mixed continuation. Neither is a proof of M.

## 1. Objects and dependencies

Use the same original q, Gamma, p=exp(lambda z+eta w), reflected original phase, and actual logarithmic lift X. Write

L=integral_Gamma [E(t_a)-J(t_a) Log_a/(4pi)]q(a)ds,
M=integral_Gamma [E^c(t_a)-J(t_a) Log_a/(4pi)]conjugate(q(a))ds.

Thus U=p-L and U#=p^(-1)-M. All original E, E^c, logarithmic terms and full-wall source turns are retained. On the physical interior and physical source trace the exact Sq=p identity gives L=p, M=p^(-1). On the selected actual S the two zero equations give the same two equalities, at its different off-physical points. No free density is introduced.

Fully read source bodies are R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002 and N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001, R003 B/SOURCE_ACTION_002, R004 B/MIXED_ACTION_FULL_SOURCE_001 and MIXED_CAUCHY_REMAINDER_002. A003 reconstructs finite mixed sheet boundedness and fixed-sheet boundary-fiber nontriviality. The entire H,H# and their characteristic Helmholtz equation are those of the original source.

## 2. A lower-growth source-only eliminant, nonzero on every fixed source fiber

Define on the actual full logarithmic cover

T(z,w,R)=L(z,w,R)M(z,w,R)-1.                         (2.1)

Both zero phases imply T=0 on S. The constant is exactly one because the original plane coefficient is one and p p^(-1)=1. This does not change either phase equation; T=0 alone is only necessary.

Claim: for every fixed b in Gamma (and likewise every fixed b in G), the legal w-fiber of T is not identically zero on any branch.

Proof. The exact deck action is

L_n=L+(i n/2)H,        M_n=M+(i n/2)H#.

Suppose T(b,w)=0 on a nonempty w-disk. The full source trace is holomorphic on the connected logarithmic cover of G*, so this identity continues on that cover, including all its deck translates. For every integer n,

0=T_n=T+(i n/2)(H M+H# L)-(n^2/4)H H#.              (2.2)

Consequently H H#=0 and H M+H# L=0 identically as fiber functions. Since LM=1, L and M are nowhere zero. The first equality makes one of the entire functions H(b,w),H#(b,w) identically zero; the second then makes the other identically zero. Reflection gives H(z,conjugate(b))=0 on the perpendicular entire characteristic line as well as H(b,w)=0. The two axis traces and the Taylor recurrence H_zw=-(k^2/4)H make H identically zero in C2. That contradicts the nonzero original source/far-field pairing. Therefore T_b is nonzero. The proof includes exceptional b for which one individual H fiber might vanish identically; it excludes the pair, not either fiber separately. QED.

This is a global monodromy consequence, not an inference from a local phase or from a positive surrogate norm. It uses all integer deck translates only to test an alleged fiber identity. It does not change the actual arriving integer at an individual S point.

On a fixed finite sheet and an exterior ray, with b fixed,

|T(b,w)| <= 1+C(1+|w|)^N(1+log|w|+|n|)^2 exp(C sqrt(|w|)). (2.3)

More generally the full bound keeps (1+|R|)^2 in place of the logarithm factor. This follows by multiplying the complete source bounds for L and M. Hence the simultaneous actual roots are contained in the discrete zero set of a NONZERO source-only fiber of square-root exponential growth. No claim that T is entire across Gamma* is made. The finite source obstacle and the logarithmic cover remain part of its domain.

The direct local consequence is another finite root correspondence available at a mixed base, now from T rather than from the order-one original U fiber. It does not supply a uniform global zero count. A fixed-sheet ray bound cannot be used on an escaping actual root path whose deck integer grows, and no global Jensen contour enclosing Gamma* has been manufactured.

## 3. Test of an overstrong growth inference

Even entire square-root-growth corrections can meet two reciprocal plane exponentials at infinitely many points. This elementary test concerns only that proposed abstract implication; its functions are not claimed to be an original compact-source Helmholtz pair.

Put c(w)=cos(sqrt(-i pi w)), interpreted by its entire power series. It has growth at most exp(C sqrt(|w|)). At w_n=i pi n^2,

c(w_n)=cos(pi n)=(-1)^n,
exp(w_n)=exp(-w_n)=(-1)^n.

Thus exp(w)-c(w) and exp(-w)-c(w) have infinitely many common zeros, while c(w)^2-1 is a nonzero entire function of square-root growth. This tests only the jump from (2.3) to finite global common roots. It retains the two reciprocal coefficient-one exponentials for that test, but does not satisfy the actual layer kernel, original q, nonzero H deck action, or the physical interior identity. It is not an obstacle counterexample. Those missing source properties are exactly what a stronger exclusion would still have to use.

## 4. Conditional closed mixed trace and a full two-source correlation

To test the compact-cycle alternative of A003, assume for this section only that a finite cyclic mixed continuation has been obtained over the ENTIRE original source circle, with d roots w_1(t),...,w_d(t) in G*. Individual labels may permute after a turn; sums below are label independent. Assume piecewise C1 boundary traces so the integrals are well-defined. This is a conditional diagnostic of that alternative, not a new global existence theorem. Each root retains its actual lifted source logarithms.

Let b(t)=gamma(t), 0<=t<T0, and define the complete source kernels

K_j(t,a)=E((b(t)-a)(w_j(t)-conjugate(a)))
 -J((b(t)-a)(w_j(t)-conjugate(a))) Log_(j,a)(t)/(4pi),
K_j^c(t,a)=K_j(t,a)-(i/2)J((b(t)-a)(w_j(t)-conjugate(a))).

Put K_Sigma(t,s)=sum_j K_j(t,gamma(s)), and similarly K_Sigma^c. Let

P_Sigma(t)=sum_j exp(lambda gamma(t)+eta w_j(t)),
Q_Sigma(t)=sum_j exp(-lambda gamma(t)-eta w_j(t)).

Multiply each exact mixed U=0 by conjugate(q(t)), each U#=0 by q(t), sum the actual roots, and integrate once around the entire source. Compactness of this conditional trace makes the logarithmic source kernels absolutely integrable; the source diagonal is only logarithmic. Fubini and interchange of the TWO source variables give the exact relation

integral_0^T0 [conjugate(q(t))P_Sigma(t)-q(t)Q_Sigma(t)]dt
 = integral_0^T0 integral_0^T0 conjugate(q(t))q(s)
       [K_Sigma(t,s)-K_Sigma^c(s,t)] ds dt.             (4.1)

The swapped kernel on the right really evaluates the mixed root over the OTHER original source point. It cannot be replaced by K_Sigma^c(t,s), a diagonal kernel, or its modulus square. All non-diagonal terms survive. Every actual integer is retained inside its kernel before the sum is taken.

For comparison, use the ORIGINAL interior identity on the physical source trace. Write p_0(t)=exp(ik d dot gamma(t)) and J_0(t,s)=J(|gamma(t)-gamma(s)|^2). Physical reciprocity gives K_0(t,s)=K_0(s,t) and K_0^c=K_0-i J_0/2. Hence

integral [conjugate(q)p_0-q p_0^(-1)]dt
 =(i/2) integral integral conjugate(q(t))q(s)J_0(t,s)dsdt
 = i ||F||_(L2(S1))^2/(4pi).                         (4.2)

The last normalization follows directly from H=-integral J_0 q and the paid pairing integral conjugate(q)H=-||F||^2/(2pi). This is the existing physical optical pairing, not a newly discovered positive form.

Subtract d copies of (4.2) from (4.1). The exact ORIGINAL-SOURCE MISMATCH is

integral {conjugate(q)[P_Sigma-d p_0]
                     -q[Q_Sigma-d p_0^(-1)]}dt
 = integral integral conjugate(q(t))q(s) D_Sigma(t,s)dsdt,       (4.3)

D_Sigma(t,s)=K_Sigma(t,s)-K_Sigma^c(s,t)-(i d/2)J_0(t,s).

This calculation retains both p terms, the complete mixed kernels, the full source circle and the old optical pairing with its actual sign. It uses the physical interior identity at its legitimate physical trace only; it does not identify an off-physical mixed trace with an interior field.

## 5. The exact failed sign step

Formula (4.3) does not yield a nonnegative quadratic form. At a mixed trace, reciprocity of the physical kernel does not give K_Sigma(t,s)=K_Sigma(s,t). Already the elementary arguments of J differ:

(gamma(t)-gamma(s))(w_j(t)-conjugate(gamma(s)))
and
(gamma(s)-gamma(t))(w_j(s)-conjugate(gamma(t))).

Equality would impose an extra relation on the mixed correspondence. Reflection sends this entire cycle to the opposite source face; it does not interchange these two original-source variables within the same cycle. Likewise Q_Sigma is not the complex conjugate of P_Sigma. Therefore neither side of (4.3) has the sign needed to contradict (4.2).

Nor is (4.1) an independent equation after the complete pointwise phase system is imposed: it is its precisely evaluated global pairing. The calculation was made to test whether the physical interior pairing adds positivity after the full source-circle sum. The explicit defect D_Sigma shows where that attempt fails. It is not registered as a new independent exclusion.

The new proved scope in this artifact is section 2: the source-product eliminant is not identically zero on any legal finite boundary fiber, by full monodromy and the entire two-phase cross-axis recurrence. The remaining first open arrow is a source-specific restriction that excludes the maximal compact cycle, corner continuation, or unbounded-coordinate alternatives. The square-root growth and the paired source-circle identity have not supplied it.

## Reproduction

Check the signs in L_n=L+i n H/2 and expand its product with M_n; use n=0,1,-1 to force both polynomial coefficients in (2.2) to vanish under the alleged identity. Check the perpendicular characteristic recurrence. For the necessary abstract growth test substitute w_n=i pi n^2 directly. For (4.1), perform the two phase multiplications before interchanging t,s, then subtract the physical identity (4.2). No numerical computation, source optimization, physical matching, new illumination, whole-target verifier or independent acceptance is used.

Terminal verdict: CHECKPOINT.
