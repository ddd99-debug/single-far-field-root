# P005 — full-chain reconstruction of the fixed-seed linear range exclusion

Same P identity; RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK.
Participating nonauthor of C003/C004, not a fresh terminal reviewer.
Overall verdict: **CHECKPOINT**. No original U/B/N or general
N2/X2/X0/M candidate is being reviewed.

The mathematical and code chain below has been reconstructed without
an identified carrying gap. Fresh execution remains a separate
obligation: the initial replay wrappers failed before running either
certificate. The preserved failures are in REPLAY_FAILURE_005.md.
Final execution disposition, if available, is recorded in RESULT_005
and the separately named returns; an existing author's pass label is
not a fresh run.

FIRST_REPORT_005 was frozen before any repair contribution, at
2026-10-20T17:37:31.2404517Z, SHA256
`0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d`.
No mathematical repair or new theorem is contributed in this review.
P004's separate nonlinear cancellation is not used.

## 1. Sources, signatures and exact review boundary

The two complete carrying texts were read:

| Source | Lines | SHA256 |
|---|---:|---|
| C003/PERSONAL_CONSTRUCTION_003.md | 716 | `3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4` |
| C004/PERSONAL_RANGE_ATTACK_004.md | 784 | `e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec` |

All files present in the delivered frozen manifests matched their
recorded byte counts and hashes; no manifest member was missing.
The manifest hashes are:

- C003: `272cb58becab3b483ae88b16ca55cc270e48674fd9c42d4c0efe729f07d3de88`.
- C004: `93b6edac860dcb17a77b8c6cad22de6d97286b936954361a0756f3b28988f675`.

The carrying computational inputs are fixed objects:

| Object | Exact definition | SHA256 |
|---|---|---|
| dual_exact_003.json | 92 integer numerators / 10^10 | `7ac9bde7cc2b3dbc7d36865e1024590d73daf86002867d3589b2d7f7dfefbafc` |
| interval_certificate_003.cjs | C003 complete interval program | `197f48dbfd0a7a5268769da8f7581f5210bd721863878c3f8e76651361fe68e8` |
| finite_block_004.json | 400 by 581 integer matrix / 10^14 | `a722bcfa9e11535e2f3c0c4383a9a174cb740bc7e29b282e75e73b54207e2acc` |
| parametrix_discovery_004.json | 321 Laurent numerators / 10^16, indices -160 through 160 | `ee0ea0542788e487ca54dfd25559372f87f8ea3dc92a2797813dfa9dd8608832` |
| interval_core_004.cjs | complete fixed-point Bessel core, MAX=800 | `81f9ed3a8070fbb37d26b656fd82ce3af89e9b7ba8a7036b4493d8b90634013b` |
| range_certificate_004.cjs | complete range certificate | `396421af422af955bb686d67b571e45059ee1f08923272a0c798845fb9238189` |

Both certificate sources and the interval core were read completely.
The floating discovery sources were also read, but their QR/FFT
correctness is not a premise: their resulting rational integers are
arbitrary exact inputs to the subsequent interval check.
Every one of the 232400 matrix integers, 321 Laurent integers and 92
dual integers was parsed and checked as a canonical decimal integer
string; all shapes, indices and denominators were checked. The large
matrix was not purportedly read by visually displaying a hash.

The actual physical differentiability dependency is unchanged C001 §9,
whole-file hash
`d000d1b71b036c2209a6a8acaafc826dd04ed9d85946391c09559788e950bf09`.
It was fully read in prior P stages, including P004, and supplies the
actual small real shape map; it is not a new inverse hypothesis.
The original problem and R001 normalization were fully read previously
at their unchanged hashes. Neither coordinator winding calculations,
another reviewer, R013 finiteness nor a numerical pass label carries
the present argument.

## 2. Physical source and the necessary full real equation

Work in y=k O^T x, Oe1=d. Radii 2 and 6 mean physical radii 2/k
and 6/k. Incidence is still exactly e^{iy1}. For each actual disk,
\[
 U_R(r,\theta)=\sum_{n\in\mathbb Z}i^n
 \left[J_n(r)-J_n(R)H_n(r)/H_n(R)\right]e^{in\theta},
\quad q_{R,n}=-2i\,i^n/(\pi R H_n(R)).
\]
The Wronskian sign was checked against the derivative of this total
field. H_n(R) cannot vanish on the positive real axis because J_n,Y_n
cannot both vanish there. This does not exclude any interior or
annular eigenmode.

Set e_n=H_n(6)/H_n(2), T_n=i^n[J_n(6)-e_nJ_n(2)].
For real speeds h,g, the actual derivatives have boundary values
-hq2 and -gq6. At radius 6 their outgoing difference has trace
-E(hq2)+gq6. The actual base far-field difference has trace T.
Injectivity of the complete outgoing trace-to-far-field multiplier
\(-4i(-i)^n/H_n(6)\), checked mode by mode, therefore gives precisely
\[
 E(hq_2)-gq_6=T.                                      \tag{P5.1}
\]
The outer load is the genuine actual q6=b-Lambda T, not b.
The full Newton equation has no extra incident column.

Normalize angular L2 by dtheta/(2pi), and let P_n=3^{-|n|}.
Multiplication of (P5.1) by bar q6 and taking the imaginary part
of the function gives, for real g,
\[
 Lh=f,\quad Lh=P^{-1}\Im(\bar q_6 E(q_2h)),\quad
 f=P^{-1}\Im(\bar q_6 T).                              \tag{P5.2}
\]
There is no division at a normal zero. A solution of (P5.2) need
not solve (P5.1); that sufficiency is unnecessary for excluding a
solution of (P5.1).

Physical derivatives scale by k and physical speeds by 1/k, so
their products in (P5.1) are unchanged. The lower speed bound
2272 is consequently 2272/k in physical length units. The operator
norms below are for the explicitly normalized operator, not an
unannounced physical derivative with missing k factors.

## 3. Function-level imaginary part, both signs and boundedness

The actual coefficients obey q_{R,-n}=q_{R,n}, e_{-n}=e_n and
T_{-n}=T_n; these are complex evenness, not reality. For real h,
h_{-j}=bar h_j. If C is the complex matrix for
M_bar(q6) E M_q2, then C_{-n,-j}=C_{nj}. In
\((Ch)_n-\overline{(Ch)_{-n}}\), substitute this evenness and the
real-control conjugacy before dividing by 2i. The result is
\[
 L_{nj}=\sum_\ell 3^{|n|-|\ell|}
       \Im\{\bar q_{6,n-\ell}m_\ell q_{2,\ell-j}\},
\quad m_\ell=3^{|\ell|}e_\ell .                       \tag{P5.3}
\]
Thus scalar imaginary parts in this real matrix are legitimate.
They would not be the formula for arbitrary complex boundary controls.
Its complexification is
P^{-1}(M_bar(q6) E M_q2-M_q6 bar(E) M_bar(q2))/(2i),
where bar(E) means conjugation of the multiplier.

Since \(3^{|n|-|\ell|}\le3^{|n-\ell|}\), the global |m|<12 gives
both row and column sum bounds
\[
 12 W_3(q_6)W_1(q_2).
\]
Adding \(s^{|n-j|}\le s^{|n-\ell|}s^{|\ell-j|}\) gives
12 W_{3s}(q6)W_s(q2). Schur's inequality extends the expression
from trigonometric polynomials to all real L2. This pays the
apparently unbounded P^{-1} on this range; it is not an assertion
that P^{-1} is bounded on arbitrary errors.

Reflection commutes with L and f is even. A solution's even part
must solve the same equation. In the orthonormal cosine basis,
the exact folding is L00, sqrt(2)Ln0, sqrt(2)L0j, and
Lnj+Ln,-j for n,j>0. Odd controls cannot alter the even residual.

## 4. The exact arithmetic and all-order special-function bounds

The interval lattice is 10^-80. Signed floor division correctly
handles negative numerators and denominators; ceiling is
-floor(-a/b). Multiplication takes extrema of the four endpoint
products, division the four endpoint quotients after excluding zero.
The square routine uses zero as its lower endpoint when an interval
crosses zero. The square-root routine takes integer square roots of
the scaled endpoints and adds one lattice unit above. Its use of
the integer bit length to choose a starting Newton iterate is not
a floating-point inequality about a special function.

Machin's arctangents are enclosed by symmetric next-term errors
after 160 terms. The log series uses a positive geometric remainder.
For gamma, Euler–Maclaurin on 1/x gives
\[
 H_N-\log N-\frac1{2N}
 +\sum_{j=1}^{6}\frac{B_{2j}}{2jN^{2j}},\quad
 |R|\le\frac{691}{32760N^{12}},\quad N=1024.
\]
The endpoint signs agree with the harmonic-number expansion.
The remainder follows by integrating |(1/x)^(12)| and using the
absolute Fourier sum of the periodic even Bernoulli polynomial:
its maximum modulus is at most |B12|. The same-order error after
retaining B12 is deliberately loose and still valid.

For x=z/2, J_n is evaluated from its convergent series. In Y0,Y1
the complete finite singular term and harmonic/logarithmic series
are retained with the correct negative signs. Terms 0–100 are
summed. The first omitted term is index 101; all subsequent
ratios are <=u/[102(n+102)], u=x^2. In the Y tail,
H_j+H_{n+j}+2|gamma| is bounded by a linear function of the
remaining index; the code sums both the geometric series and its
first moment. Only n=0,1 use that Y initializer.

Higher imaginary parts use the exact recurrence
\[
 \widetilde H_{n+1}(z)=\widetilde H_n(z)
 -z^2\widetilde H_{n-1}(z)/(4n(n-1)).
\]
The real part is separately obtained from J_n. At n=0 the code
uses unnormalized H0 and the explicit 1/pi factor in q0; at n>=1
it uses pi x^n/(n-1)! normalization and the corresponding q
factor. This special treatment at zero is correct. Ratios of
normalized Hankels give exactly m_n, including m0.
All finite indices used by the C003 program are <=320; those in
C004 are <=640, inside its MAX=800. These maxima do not truncate
the mathematical operator.

For n>=20 the singular polynomial S_n has successive term ratios
<=9/(n-1), giving 1<=S_n<=1.9 and S_n(9)>=S_n(1).
Put \(D_n=9^n/[n!(n-1)!]\). The normalized regular imaginary
error is bounded by
\[
 [n+6+2u/(n+1)]e^{u/(n+1)}D_n<2(n+8)D_n.
\]
The normalized real part is <=pi e^{u/(n+1)}D_n<8D_n,
also below that bound. The common bound decreases for n>=20,
and its exact base is <2.301e-15. Hence
\[
 |\widetilde H_n(2)|>1-\varepsilon,\quad
 |\widetilde H_n(6)|<1.9+2\varepsilon,\quad |m_n|<2.
\]
Subtracting the ratio S_n(9)/S_n(1) gives error
<=6epsilon/(1-epsilon)<10^-12. Consequently
Re m_n>.99 and |Im m_n|<10^-12. The finite n<20
calculation supplies global |m|<12, including negative indices.

The source bound is
\[
 |q_{z,n}|\le(4/z)(z/2)^n/(n-1)!,\quad n>=20.
\]
Its two-sided weighted tail after c>=19 is
\[
 \tau(z,w,c)=\frac8z\frac{(wz/2)^{c+1}}{c!}
                     \frac1{1-wz/[2(c+1)]}.          \tag{P5.4}
\]
Both signs and every omitted coefficient are included.

The floating discovery values are not substituted for these intervals.
In particular the final code treats all decimal strings defining R,B,w
as exact integers divided by their fixed denominators. The input audit
found no unsafe JSON numeric coefficients or omitted matrix entries.
The different source-sum values in C003 and C004 are consistent:
C003 uses |Re q|+|Im q| as an upper bound, while C004 encloses the
Euclidean complex modulus by an integer square root. The latter may
give a smaller sum, or a wider interval near extremely small entries;
neither is substituted for the other without its own upper bound.

## 5. C003: actual dual, both omitted tails and the actual f

Let w be the exact rational cosine vector, supported through 91.
Its two-sided Fourier coefficients are w0 and w_n/sqrt(2) at ±n.
Define
\[
 v_\ell^0=\sum_{|n|\le91}\widehat w_n
           3^{|n|-|\ell|}\bar q_{6,n-\ell},\quad
 v_\ell=m_\ell v_\ell^0,\quad t_\ell=3^{|\ell|}T_\ell .
\]
Directly transposing the real matrix gives
\[
 (L^*w)_j=\Im\sum_\ell v_\ell q_{2,\ell-j},\quad
 \langle w,f\rangle=\Im\sum_\ell v_\ell^0t_\ell .
 \tag{P5.5}
\]
The code's positive-index loops add both q_{|n-l|} and q_{n+l}.
This is the exact even folding of (P5.5), not a one-sided adjoint.
The norm squares use the zero coefficient plus twice the positive
Fourier coefficient squares.

For |ell|>160 and |n|<=91, |n-ell|>69. Thus
\[
 \sum_{|\ell|>160}|v_\ell^0|
 \le\|\widehat w\|_1\tau(6,3,69)<2.398\,10^{-31}.
\]
The entire omitted-inner contribution to the adjoint is bounded by
12 times this quantity times W1(q2), less than 1.201e-29.
The pairing error is at most 10^9 times this quantity.

The separate actual adjoint output tail beyond 160 uses the
weighted Schur estimate with s=2 and displacement >69:
\[
 \|1_{|j|>160}L^*w\|
 \le12W_6(q_6)W_2(q_2)2^{-69}\|w\|<1.900\,10^{-10}.
 \tag{P5.6}
\]
The extra internal error is not used to pretend the output stops
at 160. Triangle inequality combining these two errors with the
finite norm is valid even if their conservative bounds overlap.

The actual t, not a freely chosen right side, satisfies
\[
 |t_n|\le3^9\,9^{|n|}/|n|!+36/|n|!,\quad
 W_1(t)<10^9,\quad W_2(t)<2\cdot3^{27}+648.
\]
For example \(W_1(t)<2\cdot3^{18}+216<10^9\);
this follows from e<3 and the full exponential series.
Computing f0 through f80 with |ell|<=160 has internal error bounded
by W3(q6) times the explicit factorial tail of t. The entire output
tail is <=2^-80 W6(q6) W2(t). Thus no unbounded P^-1 is applied
to an unexplained RHS tail.

The supplied exact arithmetic output gives the following strict
upper bounds and sign (fresh replay status is separately recorded):

| Quantity | Bound |
|---|---:|
| norm w squared | 0.99999999997924678049 < 1 |
| pairing | < -71.8186828951 < -71 |
| finite adjoint norm squared | < 0.000924598766051 |
| full adjoint norm | < 0.030407215881 < 1/32 |
| full f norm | < 771.735767534 < 800 |

These imply \(\|h_{\rm even}\|>32\cdot71=2272\) for any solution.
The small adjoint image is nonzero; it is not being relabeled as an
exact cokernel at this point.

## 6. C004: complete source truncation and transfer differences

Define the finite sources
F_u=3^u bar(q6,u), |u|<=60, and Q_v=q2,v, |v|<=40.
Let L_b be the matrix (P5.3) retaining these source indices but
retaining the exact m_ell for every internal index.
Schur's inequality gives the whole-operator error
\[
 \|L-L_b\|\le12\{\tau(6,3,60)W_1(q_2)
                 +W_3(q_6)\tau(2,1,40)\}
 <1.523\,10^{-22}=:\epsilon_b^{\rm upper}.             \tag{P5.7}
\]
The second term safely also covers the overlap of the two source
tails. This estimate ranges over all rows and columns, so no
finite output cutoff is hidden in it.

Subtracting consecutive normalized Hankel ratios using the exact
recurrence gives, for n>=21,
\[
 |m_{n+1}-m_n|
 \le\frac{|m_n||\widetilde H_{n-1}(2)|
                   +9|\widetilde H_{n-1}(6)|}
              {|\widetilde H_{n+1}(2)|\,n(n-1)}
 <\frac{24}{n(n-1)}.
 \tag{P5.8}
\]
The numerator is <22, and 22/(1-epsilon)<24. Therefore when
ell,j>=128,
\[
 |r_\ell-r_j|\le24|\ell-j|/(128\cdot127),\quad r_j=\Re m_j .
\]
This controls a discrete difference. The much larger estimate
for m_n-1 cannot be substituted for it in the argument.
The original failed coarse comparison is an inadequate sufficient
bound, not evidence that the actual operator error is large.

## 7. The high rows, including every crossing and conjugacy issue

The exact real Laurent vector B has indices -160,...,160.
Put A=Im(F*Q), C=B*F. The exact interval check evaluates
all coefficients of these finite convolutions, with
support(A) subset [-100,100], support(C) subset [-220,220],
and support(B*A) subset [-260,260].

For n>=400 set
\[
 (S_{\rm hi}y)_n=r_n^{-1}\sum_{s=-160}^{160}B_s y_{n-s}
\]
in the cosine basis. All y indices are >=240, and r_n>.99.
Thus \(\|S_{\rm hi}\|\le\|B\|_W/.99\).

For positive t the exact truncated operator, acting on real even
Fourier coefficients, is
\[
 (L_bh)_t=\Im\sum_\ell3^{\ell-|\ell|}
                         F_{t-\ell}m_\ell(Q*h)_\ell .
\]
The real B can be pulled through this scalar imaginary part.
In the product at n>=400 the C stencil requires ell>=180.
The Q stencil then requires j>=140. Hence all contributing internal
and input indices are positive and at least 128. In this part
\(3^{\ell-|\ell|}=1\) exactly. Negative-internal contributions
are handled in the low block or (P5.7), not discarded as small.

Commuting the real diagonal R=diag(r_j) through Q gives
\[
 B L_bh=(B*A)Rh+\Im\{C[R,Q]h\}
                    +\Re\{C\,\mathrm{diag}(\Im m_\ell)Qh\}.
 \tag{P5.9}
\]
Here Im is coefficientwise, justified by real even input Fourier
coefficients and real B. In particular this is not an incorrect
operation taking the imaginary part of a function by merely
imaginary-parting arbitrary complex Fourier coefficients.

In the commutator, the factor is
(r_ell-r_j)Q_{ell-j}. Both its row and column sums, restricted
to the actual indices just identified, are bounded by
24 sum_v |v||Q_v|/(128*127). Convolution by C multiplies this
by norm C. The real diagonal has norm <12. The remaining imaginary
part uses only ell>=180, where its modulus is <10^-12.

Conversion of the positive Fourier output error to cosine
coefficients costs at most sqrt(2), while the full two-sided
input norm is the physical normalized L2 norm. The result is
\[
 e_{\rm hi}\le\frac{\sqrt2}{.99}\left[
 12\|B*A-\delta_0\|_W+
 \frac{24\|C\|_W\sum|v||Q_v|}{128\cdot127}
 +10^{-12}\|C\|_W\|Q\|_W\right]<.277875 .
 \tag{P5.10}
\]
The reciprocal defect is actually checked on all its 521
possible coefficients. A nonzero symbol or winding is not a
replacement for this bound.

## 8. The low rows and all cross blocks

The exact rational R-matrix, denoted mathsf R here, is 400 by
581, with output rows 0–399 and data columns 0–580:
S_lo=mathsf R Pi_{<=580}. Discovery QR only fitted input
columns 0–480. This is not the range tested in the certificate.

The even-folded L_b has bandwidth 100. The positive-index term
requires |n-j|<=100; the reflected term requires n+j<=100,
which is contained in the same displayed band. Thus the entire
product S_lo L_b depends on columns 0–680. Columns 481–680
are included in the exact product, and every input column >680
is exactly zero for this source-truncated product.

The interval program builds all potential entries of the 581 by
681 band. For n>=0 it retains both j and -j, and for ell<0
the exact factor 3^{2ell}. Its zero row and column use the correct
sqrt(2) weights; entry(0,-j)=entry(0,j) by changing ell to -ell.
All cached m orders are <=640 and q2 orders <=40.

The number of possible band entries is
581*201-(1+...+100)=111731. The midpoint-to-denominator-10^10
rounding is toward zero, not nearest, and the code computes the
actual interval radius about that rational number. If rho is
the maximum of these radii,
\[
 \|\Pi_{\le580}L_b-D\|_F\le\sqrt{111731}\rho .
\]
The exact integer product checks each of the 400*681 entries of
mathsf R D-Pi_{<400}; its nonzero band summation is exhaustive.
It separately exports the squares for j<=480 and for 481–680.

The finite bound is therefore
\[
 e_{\rm lo}\le\|\mathsf R D-\Pi_{<400}\|_F+
       \|\mathsf R\|_F\sqrt{111731}\rho<.001343912.
 \tag{P5.11}
\]
Frobenius norms dominate operator norms without an omitted
dimension factor. The entry uncertainty already includes the
square root of the number of potential entries.

## 9. Final constant, actual range obstruction and exact dual

The supplied interval packet gives:

| Quantity | Strict upper bound |
|---|---:|
| norm B | .328304 |
| norm C | 22.330509 |
| norm Q | 3.423062 |
| Q first absolute moment | 5.900278 |
| reciprocal defect | 3.513e-9 |
| norm mathsf R, Frobenius | 1.301454 |
| rational product error | .001343868 |
| matrix interval uncertainty | 3.343e-8 |
| complete low error | .001343912 |
| complete high error | .277875 |
| whole source error | 1.523e-22 |
| sigma | 1.343039 |
| eta | .277878 |
| sigma/(1-eta) | 1.859850 < 1.86 |

These upper bounds refer to computed enclosing expressions.
An interval for a norm upper bound is not automatically a
lower bound for the unknown norm.

The outputs of S_lo and S_hi are orthogonal, even though their
inputs overlap. Therefore
\[
 \|S\|\le\sigma=\sqrt{\|\mathsf R\|_F^2+(\|B\|_W/.99)^2},
\quad
 \|SL-I\|\le\eta=\sqrt{e_{\rm lo}^2+e_{\rm hi}^2}
                                      +\sigma\epsilon_b .
\]
The source term is added once after assembly. If the checked
intervals are reproduced, eta<1 gives directly
\[
 \|h\|\le\frac{\sigma}{1-\eta}\|Lh\|<1.86\|Lh\|,
 \quad h\ne0,\ h\ {\rm real\ even}.                    \tag{P5.12}
\]
No right inverse or surjectivity is assumed. This proves zero
kernel and closed range on the even sector.

Now (P5.12), norm f<800 and the C003 dual force any solution to
have norm <1600 and >2272. Hence this actual f is not in the
range. For an arbitrary real h, its odd residual is orthogonal
to the even residual, so the conclusion covers unrestricted
real controls, not just the finite cosine ansatz.

The claimed residual bound also checks. For
e=norm(f-Lh_even), norm h_even<1600+2e, and
71<e+norm h_even/32<50+(17/16)e. Thus e>336/17 for each
control and the infimum is at least 336/17 in this phase norm.

The optional exact cokernel upgrade in C004 §7.1 is also valid
under the same operator estimates. With G=(SL)^-1 S, define
\[
 v=w-G^*L^*w
   =w-S^*\sum_{j\ge0}(I-L^*S^*)^jL^*w .
 \tag{P5.13}
\]
Because GL=I, L*v=0. The series ratio is eta<.278,
its omitted tail after j=J is
<1.86/32*(.278)^{J+1}, and
norm(v-w)<1.86/32=93/1600.
Consequently norm v<1693/1600 and
pairing(v,f)<-71+(1.86/32)*800=-24.5.
The stronger phase-norm distance bound 39200/1693 follows.
For finite evaluation, S* increases support at most to
max(580,M+160), and the weighted L* estimate supplies the
separate infinite coefficient tail. The exact v is an
operator-series object, not a finite approximate null vector.

## 10. Scope, first unpaid arrow and reproduction

No analytic implication or code defect was identified in this
scoped chain. The outstanding operational check is fresh execution
of the copied integer programs; their initial launch failed before
execution. This distinction is essential: a launch failure is not
evidence that the theorem is false, but it cannot be reported as
successful reproduction.

If reproduced, the correct consequence for main is to drop the
exact 2/6 seed as a solvable full Newton equation for the actual
right side, even with arbitrary-size real controls. This excludes
no nonlinear physical pair. Neither a different current geometry,
a different seed nor a nonlinear construction path has been ruled
out. The first unsupported further arrow is from this linear
nonrange statement at a nonroot seed to any nonlinear or general
geometry exclusion.

All original normal zeros, real controls, resonances and actual
sources are retained. No hidden-fluid field is identified with a
different field; no extra illumination or endpoint source is added.
No finite-fiber argument is invoked. P004's nonlinear work is
neither erased nor used to certify this linear claim.

Reproduction inputs are byte-identical copies in
replay_005/C_003 and replay_005/C_004. Their __dirname-based
relative paths require no code or data edits. PREPARE_REPLAY_005
binds the full source and matrix/vector bytes. No author's output
was copied over a replay destination. The failed wrapper logs
and returns are immutable; any later authorized execution has
separate names and an explicit record.

No whole-problem verifier, Lean build or terminal acceptance is
claimed. Completion of P005 does not end R014.
