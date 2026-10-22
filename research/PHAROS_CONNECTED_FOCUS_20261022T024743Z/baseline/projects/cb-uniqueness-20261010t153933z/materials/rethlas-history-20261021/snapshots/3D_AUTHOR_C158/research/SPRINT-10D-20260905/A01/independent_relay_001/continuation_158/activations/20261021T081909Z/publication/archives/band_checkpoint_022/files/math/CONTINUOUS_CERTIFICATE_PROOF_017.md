# Six frequency families: continuous and arithmetic proof, revision 017

This is author research, with the explicit arithmetic premises below. It
does not claim independent acceptance. The individual physical inequalities
are asserted only after the exact assembly script has checked a completed
surface run. This revision extends the derivation in
`CONTINUOUS_CERTIFICATE_PROOF_006.md`; the latter's final pending-work paragraph
is superseded for certificate006 by `certificate_006/PHYSICAL_CERTIFICATE_008.json`.

## Statement, exact fields, and source classes

For each integer c=11,...,16 let J_c=[c-1/2,c+1/2], zeta=2(kappa-c),
and let the exact dyadic sources and coefficient components be those of
`certificate_013/INPUT_c.json`. Define

    u_c(y;kappa)=exp(i kappa y1)
       +sum_s (sum_(j=0)^9 a_js zeta^j) exp(i kappa |y-z_s|)/(4pi |y-z_s|).

Each field solves the exact exterior Helmholtz equation and has an outgoing
scattered part at every real frequency in its entire closed band. There are
4496 sources in 562 orbits of eight. The coefficient identity within each
orbit, its exact sign/swap geometry, and each strict source inclusion are
checked by `analytic_013_c.py` using Fractions on the actual input bytes.
The original physical K and unit incident wave are unchanged.

Centres11,12,13,14,16 use alpha=750001/1000000, D=196/1000,
Dc=9/100. Centre15 uses a separately frozen source dictionary with
alpha=700001/1000000, D=235/1000, Dc=128/1000. This is the successful
source-shift family011, not the failed family008 at centre15. Its candidate
construction multiplied the old auxiliary dictionary by14/15 and rounded;
the proof uses only the resulting frozen dyadics, whose inclusion is checked
anew. A singular-subspace fit, its regularization, or its condition number
is not a premise of any physical estimate.

## Analytic bounds on the complete bands

The real/complex quartic charts, area and metric estimates, symmetry
fundamental domains, and one-coordinate holomorphic continuations are as
proved in revision006. The same tau=1/20 and displacement eps=105/1000
apply because these concern the physical surface only. For either source
class, convexity gives real distance>D and distance<L=156/100. The exact
checks are (1-alpha)*.785>D and (1+alpha)*.89<L. On a complex slice,

    Re r_s^2 >= r0^2/2-eps^2 > Dc^2,
    |r_s|<1.665, |Im r_s|<eps,
    |partial_u r_s|, |partial_v r_s| < B=4(D+eps)/Dc.

For the last estimate use |y_u|,|y_v|<4 and the decreasing function
(r0+eps)/sqrt(r0^2/2-eps^2), r0>=D. This newly pays the improved distance
for centre15. It is not an inherited coefficient or source bound.

Let A_j be the sum of the strict 48-bit dyadic square-root upper brackets
of |a_js| and A=sum_j A_j, all saved as exact rationals. Take h=1/2,
Q=14, R=.89, L=1.56. Truncate only the frequency expansion of the residual
and its chart derivatives at q=Q; the PDE field above is never truncated.
Its degree is J+Q=23. With L_q(t)=exp(t)t^(q+1)/(q+1)!, use

    V=L_Q(hR)+A/(12D)L_Q(hL),
    W=.787[c L_Q(hR)+h L_(Q-1)(hR)
       +A/(12D){(c+1/D)L_Q(hL)+h L_(Q-1)(hL)}].

Every exponential is replaced by the exact 40-term positive-series upper
bracket, including its geometric remainder. The same derivative calculation
as revision006 pays W directly. On spatial complex slices exp(c eps)<6;
take the following integer ceilings, computed separately for every family:

    M0=ceil(6 exp(h*.995)+A*6/(12Dc) exp(h*1.665)),
    M1=ceil(24(c+h)exp(h*.995)
             +A*6/(12Dc)*B*(c+1/Dc+h)exp(h*1.665)).

The actual P16/n40 grid is unchanged. The parameter2 Bernstein ellipse is
within distance3/64<tau of its real panel, including both end caps. Gauss
aliasing and Lambda40<9 give E0=80M0/2^40 and E1=80M1/2^40. This uses
one complex coordinate at a time and does not require h_panel<tau.
All constants are in `ANALYTIC_c.json`; no sampled residual substitutes for
these continuous bounds. The complete weighted L2 assembly uses

    factor=(787/1000)^2*(22/7)^2*(1/16)^2,
    S0=factor sum_p d_p m_(p,0)^2,
    S1=factor sum_p d_p (m_(p,u)^2+m_(p,v)^2),
    G=sqrt(S0)+(17/5)(E0+V),
    T=(17/5)[sqrt(S1)+(17/5)sqrt(2)(E1+W)].

All square roots in final assembly are strict rational upper brackets.
Each of256 symmetry patches contains1600 actually evaluated nodes. The
domains and their multiplicities are checked in exact index order, and the
raw log must equal the complete node object. The weighted quadrature and
Minkowski proof in revision006 applies without changing any geometric
constant. The new nodal errors and tails are used for each family.

## Newly paid orbit-summed arithmetic

The actual evaluator computes each real q-kernel for all4496 sources,
reshapes it into562 consecutive groups of eight, sums each group, then
multiplies the resulting matrix by the562 by20 matrix of identical
per-source real/imaginary coefficients. It does NOT replace the coefficients
by the group totals. Thus algebraically

    sum_s k_s a_js = sum_g (sum_(s in g) k_s) a_(j,8g).

Equality follows from the exact orbit coefficient identity already checked.
No cancellation inside the orbit sum is assumed. Let u=2^-53,
eta=2^-1074 and gamma_m=mu/(1-mu). If each exact real kernel is bounded in
modulus by M with evaluated error e, the evaluated orbit sum has error at
most

    e8=8e+gamma_8*8(M+e)+8eta/(1-8u),

and exact modulus at most8M. This allows arbitrary association of the
eight-term sum, with an extra operation allowance. For
S=sum_g |a_(j,8g)| the following 562-term real dot product has error at most

    e8*S+gamma_1124*(8M*S+e8*S)+1124eta/(1-1124u).

The actual real/imaginary combinations, q-to-power accumulation, incident
terms and chart derivatives are then enclosed by Ball operations. The
power-to-Chebyshev matrix now has24 rows and columns. Its entries are exact
nonnegative dyadics, each row sums to one, and its 24-term real dot products
are paid with gamma48. The final component additions and24-term absolute
sums are paid separately. `audit_c.py` carries out these rational recurrences
and binds the evaluator, input, chart/trigonometric helper and Ball helper
hashes. Some inherited docstrings still name the old J/Q; the executed
constants, loop bounds, dimensions and this proof are J9/Q14/degree23.

The source and chart error ranges are valid for the actual graph: each
source coordinate has modulus<.67, each real derivative has norm<.787,
and the distance clip uses that family's D. The sharper chart node input
error2^-44+2^-51 proved for the same P16/n40 graph is retained, with its
two exact Fraction comparisons and helper identity in prepare_audit007.
The explicit Taylor sincos routine, PI bracketing, underflow allowances and
phase domain |t|<=64 are unchanged and apply here too. No library sin/cos
accuracy assumption is used.

The declared arithmetic hypotheses are binary64 nearest basic operations
and correctly rounded sqrt, gradual underflow, no overflow, and classical
real dot products with arbitrary association/FMA. The exact audit proves
the error implication under these hypotheses; it is not machine formal
verification. Installed Python/NumPy versions and commands are recorded in
the raw runs and ownership ledger. The C157 machine audit is not inherited
as acceptance of these changed arithmetic graphs.

## Continuous observation rectangles, all six completed

For each family the original outer-wall witness is x0=r_*e2 and the fixed-K
point is x0/rho, for every rho in[3/4,5/6] and kappa in J_c. The same
conservative alpha=.750001 gives real distance bounds .353<r_s<1.717 for
all six dictionaries, including the deeper centre15 sources. On complex
rho slices of radius.03, displacement<.044 and |r_s|>.245. On complex
kappa slices of radius.03, |zeta|<=1+.03/.5. The holomorphic continuation
of the real trace is the explicit real-coefficient expression

    f=1+sum_s [p_(s,R)(zeta) cos(kappa r_s)
                     -p_(s,I)(zeta) sin(kappa r_s)]/(4pi r_s).

Set S_j=sum_s(|Re a_js|+|Im a_js|), C=sum_j S_j and
Cc=sum_j S_j(1+.03/.5)^j. Separately paid slice bounds are

    Mr=ceil(1+3C/(12*.245)),
    Mk=ceil(1+exp(.03*1.717)Cc/(12*.353)).

The factor3 is justified by exp((c+.5)*.044)<3, even for c=16.
The actual grid has8 rho intervals of width1/96 and32 kappa intervals of
width1/32; each uses16 Gauss nodes in both coordinates. The rho ellipse
parameter6 and kappa ellipse parameter3 have semimajor axes less than.03.
Their one-dimensional interpolation errors are respectively
4Mr*6^-15/5 and4Mk*3^-15/2. Writing

    f-I_k I_r f=(f-I_k f)+I_k(f-I_r f)

and using Lambda16<6 gives the paid total

    EP=4Mk*3^-15/2+6*4Mr*6^-15/5.

This order uses only a real value of the other parameter in each slice.
Every endpoint, seam and interior rho value is included. The point
evaluator uses the full kernel and degree9 Horner polynomial, with its own
new audit at the actual c,h and input coefficients; it is not the grouped
surface graph. Each raw run records all256 DCT coefficients in every one
of256 rectangles and checks computed node modulus<2. Exact assembly
reconstructs

    b_patch=c00-sum_(m,n)!=(0,0)|c_mn|
                -961*node_error-DCT_error-EP.

The factor961=(1+2*15)^2 and DCT errors are paid as in revision006, with
the newly computed node errors. The six actual completed minima are,
as rounded diagnostics only, .4866945370, .5191805462, .5519181710,
.5847324968, .6155925605, .6507478986 for centres11 through16. The exact
rationals and full logs are in POINT_CERTIFICATE_c.json and POINT_RUN_c.jsonl.

## Physical implication, scope, and first open arrow

For each completed surface certificate define epsilon_c=b_c-29G_c-(8/5)T_c.
If its exact rational value is positive, the full Green transfer applied
to u_c-U_K proves Re U_K(x0/rho;kappa)>=epsilon_c on the full rectangle.
All J_c lie below50/3, so the transfer frequency scope is respected. Use
only kappa=rho*k with original k<=20 in the final A158 claim.

Closed band unions may pay a leaf whose product interval crosses a shared
endpoint. Each cited certificate must cover all the leaf's rho values;
the exact intersections must form a gapless cover of its whole product
interval. Distinct candidates estimate the same unique U_K; their
coefficients need not agree or be glued. This is the argument of the
coordinator's FREQUENCY_UNION_012.md, checked here as author research.

First open arrow at this revision: completion of each actual surface run
and its strictly positive exact physical margin. No unpaid original leaf
is promoted merely from the six positive approximant observations.

## Reproduction

Inspect the frozen input, analytic checker, surface/point evaluator and
corresponding audits before reuse. `prepare_batch_013.py` created only new
C158 files. `precheck_batch_015.py` paid the analytic and arithmetic bounds.
`points_batch_015.py` completed every observation rectangle. Surface lanes
A/B016 run disjoint families serially with two BLAS threads each. Each
command is registered with PID, creation time, parent identity, output paths
and log before computation. Use the ownership wrapper for any rerun and
choose a fresh output revision: existing logs and certificate inputs must
not be overwritten. Independent verification remains root-managed.
