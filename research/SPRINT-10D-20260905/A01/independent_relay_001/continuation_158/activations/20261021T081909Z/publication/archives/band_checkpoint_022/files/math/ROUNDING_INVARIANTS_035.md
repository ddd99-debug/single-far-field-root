# Arithmetic invariants for the actual new certificate graphs

All statements here have explicit hypotheses: binary64 round-to-nearest
basic operations and correctly rounded sqrt, gradual underflow, no overflow,
and classical real dot products allowing arbitrary association or FMA.
Let u=2^-53 and eta=2^-1074. Each operation satisfies
|fl(t)-t|<=u|t|+eta. Integer/Fraction operations used by the audit are exact.
The statements concern the frozen graph and inputs; they are not a formal
compiler or hardware proof.

## Rational Ball invariant

A Ball(l,h,e) means the intended exact expression x belongs to[l,h] and its
computed value differs by at most e. Error radii are rounded UP to a multiple
of2^-100. Negation is exact. Addition has pre-rounding error e_a+e_b;
multiplication has error |a|e_b+|b|e_a+e_a e_b, bounded using the interval
moduli. Each then adds u times the exact-result modulus plus that error,
and eta. For a positive denominator with b_min>e_b, division has

    e_pre <= [e_a+|a|e_b/b_min]/(b_min-e_b).

For sqrt with l>e, the difference-of-squares identity gives

    e_pre <= e/[sqrt(l)+sqrt(l-e)].

Exact integer-square-root brackets give rational lower bounds in this
denominator and an upper bound for the result modulus before its rounding
allowance is added. The clip operation narrows only the proven exact range;
it leaves the error radius unchanged and performs no clipping of actual
floating outputs. Every clip in the actual audit is justified by the real
quartic/source geometry. All division and sqrt positivity checks execute.
These rules prove the invariant by induction over the scalar graph in
audit_c.py and point_audit_c.py.

## Elementary trigonometry and input constants

The copied helper computes its own range reduction and degree17 sine /
degree16 cosine Taylor polynomials. It does not call library sin or cos.
The frozen PI/2 dyadic is bracketed by Machin's identity with alternating
rational arctangent series; its error is below2^-52. The actual integer
quadrant reduction has |m|<=42 and the completed computations check
|reduced argument|<.787. This is enough even at a rounding tie for m.
The reduction's multiplication/subtraction error is below2^-44; replacing
m*PI/2 by m*pi/2 adds at most42*2^-52.

Every factorial reciprocal used by the Taylor polynomials is checked
against its exact rational with relative error at most u. On |r|<.787,
the sum of the absolute polynomial terms is below4. Counting the Horner
paths, the rounded square and final sine multiplication is dominated by
gamma40*4+20u, gamma40=40u/(1-40u). The Taylor remainder is bounded by
.787^18/18!, which also dominates the sine's next term. The exact check

    42*2^-52+2^-44+4gamma40+20u+.787^18/18!+1000eta <2^-40

pays the complete sincos graph. Sign and integer quadrant selection are
exact. NODE_INPUT_PROOF_021.md and its executed audit then pay the actual
surface nodes, point rho/kappa inputs, and DCT entries; all relevant phase
arguments stay inside |t|<=64. The node graph was not rerun or changed.

## Surface graph and orbit sums

For a real kernel of exact modulus<=M and error<=e, the eight-source sum
has exact modulus<=8M and error

    e8=8e+gamma8*8(M+e)+8eta/(1-8u).

For each exactly identical per-source group coefficient row let
S=sum_g |a_(j,8g)|. The562-term real dot product then has error

    e8*S+gamma1124*(8M*S+e8*S)+1124eta/(1-1124u).

These path bounds include arbitrarily associated products/additions and
FMA; no cancellation is assumed. The exact source-orbit coefficient
identity makes this grouped graph equal to the4496-source exact field.
The audit next follows every real/imaginary combination, q convolution,
incident term and chart derivative. Conversion to degree23 Chebyshev form
uses24-term real products with exact dyadic coefficients, gamma48, and its
own absolute allowances. The last real/imaginary absolute additions and
24-term l1 sum are paid separately. Max selection requires no arithmetic
allowance beyond those for each finite entry. These are precisely the
stored value and derivative errors added to every actual patch maximum.

## Point evaluation, Horner and full weighted reduction

The point evaluator uses the FULL kernel at the current kappa and the
degree9 source coefficient polynomial. Its r_* uses two correctly rounded
square roots, both included in the Ball graph. The input rho/kappa errors
are each conservatively2^-42. The zeta normalization, source distances and
real/imaginary kernel parts are paid before the source polynomial reduction.

For either real coefficient component put S_j=sum_s|a_js|. If the summed
Horner modulus bound is M and summed error is E, an additional zeta
multiplication with |zeta|<=1 and error e_z has pre-rounding error
E+(M+E)e_z. Add u times M plus that updated error and N eta, N=4496.
Then increase M by the next S_j, and pay the addition by u(M+E)+N eta.
Starting with exact row9 and zero error gives the implemented summed
polynomial errors E_R,E_I and moduli M_R,M_I.

For real kernel components v_R,v_I, their errors combine with those Horner
errors by the Ball product formula. The complete real field reduction
v_R p_R-v_I p_I and its source sum are bounded by gamma_(2N+3), with
(4N+10)eta/(1-(2N+3)u) for the total absolute operations. This dominates
each multiplication/subtraction/sum path under arbitrary association. The
final incident1 addition is paid separately. The resulting newly evaluated
node error is recorded for every source family; it is never inherited from
the old C157 coefficients.

## Actual two-stage DCT

Let C be the exact16-point cosine transform with row weights1/16 and1/8,
and Chat its computed matrix. The executed input audit proves every entry
error<=delta=2^-41. Every computed field node is separately checked to have
modulus<2. Thus its exact first transform has entry modulus<=4. With
gamma32=32u/(1-32u), the actual first transform error is bounded by

    e_first=16*2delta+gamma32*16*(1/8+delta)*2
                           +32eta/(1-32u),

and the second by

    e_second=16[(1/8+delta)e_first+4delta]
        +gamma32*16*(1/8+delta)*(4+e_first)+32eta/(1-32u).

The stored total DCT coefficient allowance exceeds256e_second and includes
the further conservative final summation allowances in the audit. These
bounds compare the actual floating DCT with the exact DCT of the computed
node values; no exact orthogonality of Chat is assumed. The field-node
errors enter separately: summing the exact transform row l1 bounds gives
node-to-coefficient l1 amplification at most(1+2*15)^2=961. Hence the
actual saved dyadic coefficients certify the continuous lower bound

    c00-sum_(m,n)!=(0,0)|c_mn|-961*node_error-DCT_error-EP.

The assembly reconstructs this expression using Fractions on EVERY patch,
checks the full patch index set and source/code/log hashes, and takes its
exact minimum. All later G,T roots and physical margin comparisons are
also rational with upward square-root brackets. A positive rounded decimal
alone is never a sign certificate.
