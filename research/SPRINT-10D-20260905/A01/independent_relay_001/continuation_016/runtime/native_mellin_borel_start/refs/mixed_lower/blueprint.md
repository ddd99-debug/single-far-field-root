# Independent mixed-lower checkpoint blueprint

Terminal verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. One lead; no delegation or verifier. The exact original target appears last. The statements below are scoped derivations, not a verified complete proof of either physical alternative. The complete actual signed lower remains unresolved.

# Independent audit of the complete mixed-error transfer

RH_MODE=RETHLAS_ONLY. Single native lead; no helper or verifier. This is a mathematical reconstruction, not a status-based acceptance. Required configuration: gpt-6-astra/ultra; effective backend identity UNVERIFIED.

## Binding and scope

All names below denote complete immutable copies in data/relay001/continuation_016_mixed_lower.refs/. Exact bytes were checked against its CHECKSUMS.sha256; logs/relay001/continuation_016_mixed_lower/source_binding_and_adaptation.json records 35 bindings. No provenance origin path was followed. COMPLEX_ORDER_BLUEPRINT was read in full, recovering the truncated middle by bounded reads; both root proofs, the fixed-delta addendum, the seven original mathematical documents, companion methods/source scopes, and all staged executable sources were inspected. The long integer certificates were parsed in full and every row checked structurally; their underlying arithmetic was rerun for the M02 dependency.

The audit finds no unsupported implication in the stated root error theorem after independently reconstructing the dependencies below. This finding supplies no signed lower. The additional source statements about higher wall jets are outside the dependency chain here and are not promoted.

## 1. Actual input and exact finite/infinite inverse

Let a<b be the first two positive zeros of j_1, A_r=j_1'(r), alpha=a/b, c0=alpha^2, beta=b^2/a and gamma_r=b^2/r. Here 4<a<9/2, 77/10<b<8, alpha<3/5, A_a<0<A_b. The spherical normalization is the stated j series, y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r and y_{l+1}=(2l+1)y_l/r-y_{l-1}; h_l=j_l+i y_l. The seed radii and k=1 radial notation are auxiliary. No physical counterpair is constructed.

Define
q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
d_j=conj(q_{j+2})-conj(q_j),
kappa_j=j(j-1)/(2(2j+1)),
p_j=kappa_j delta_j/d_j,
t_j=-(kappa_{j+2}+1)delta_{j+2}/d_j,
G_j=(-i)^j(j_j(b)-conj(q_j)j_j(a))/2,
f_j=(G_j-G_{j+2})/d_j, F_l=f_{l-2}-f_l.

The actual equation is
-p_{l-2}x_{l-2}+(1-t_{l-2}+p_l)x_l+t_l x_{l+2}=F_l,
l>=2, x_0=x_1=0.

The angular identity
(1-t^2)P_l''=-l(l-1)P_l+2 sum_{j<=l-2, same parity}(2j+1)P_j
is obtained from the Legendre ODE and the telescoping identity
tP_l'=lP_l+sum_{j<=l-2,parity}(2j+1)P_j.
Rodrigues integration of exp(irt) gives the incident coefficients
(2j+1)i^j j_j(r). Eliminating the outgoing order-zero traces from the two walls gives
sum_{l>=j+2,parity}(q_l-conj(q_j))x_l=kappa_j delta_j x_j+G_j.
Two same-parity differences yield precisely the displayed recurrence.

The finite Hankel formula
h_l=(-i)^{l+1}e^{ir}r^{-1} sum_{v=0}^l (l+v)! (i/(2r))^v/[v!(l-v)!]
follows by its recurrence and degrees zero and one. Its squared modulus is
r^{-2} sum_{v=0}^l (l+v)!(2v)!/[(l-v)!(v!)^2(2r)^{2v}].
For an independent algebra check, |r h_l|^2 satisfies
K'''+4(1-l(l+1)/r^2)K'+4l(l+1)K/r^3=0;
coefficients obey C_0=1,
C_{v+1}=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].
The top coefficient is B_l^2, B_l=(2l-1)!!. Descending successive terms have ratio at most 2r^2/[(l+1)(l-v+1)]. Hence
B_l/r^{l+1} <= |h_l(r)| <= B_l r^{-l-1} exp(r^2/(l+1)),
|j_l(r)| <= r^l exp(r^2/[2(2l+3)])/(2l+1)!!.
The j bound follows directly from its convergent series.

For j>=128 let eps_j=2*8^{2j+1}/[(2j-1)!!(2j+1)!!].
These bounds give |q_{j+2}/q_j|<3/4, |d_j|>|q_j|/4,
|delta_j/q_j|<=4 eps_j,
|p_j|<=4j eps_j, |t_j|<=4(j+6)eps_{j+2}.
Indeed the ratio is bounded by (9/25) exp(64/130+81/512)
<(9/25)exp(2/3)<18/25<3/4; the other estimates follow by quotient algebra, kappa_j<=j/4 and the reverse triangle inequality.
Also eps_{j+1}/eps_j=64/[(2j+1)(2j+3)]<1/1000.

Fresh executed source: results/relay001/continuation_016_mixed_lower/certify_blocks.py.
Only its destination differs from the inspected staged source; original bytes and exact diff are archived. The exact run used the permitted Python with -Xutf8 -B and produced logs/.../block_02_certificate.json with stdout/stderr. It encloses the two roots in rational intervals of width 10^-70 and checks opposite strict signs of sin r-r cos r. The tangent branches identify the first two roots uniquely. It verifies all d_0,...,d_131 nonzero and the inverse of degrees 2,...,129 below 13 in the complex coefficient-l1 sup norm.

Arithmetic endpoints are integers divided by 10^110. Products and divisions take all endpoint combinations with outward integer rounding. Complex division encloses conjugate(z)/(|Re z|^2+|Im z|^2) and refuses any unproved positive denominator. The sine/cosine and j sums include indices 0,...,180; twice the first omitted absolute term bounds their tails for r<=8. Imposing j_1=0 is the exact defining equation of each enclosed root. Interval LU checks every reciprocal. For unit RHS, forward bounds obey Y_i=1+|mult_i|_1 Y_{i-1}; backward bounds obey X_i=|pivot_i^{-1}|_1(Y_i+|upper_i|_1 X_{i+1}). These enclose every row of the actual inverse, not an approximate residual.

The new run's maximum numerator is
1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622,
over denominator 10^110, strictly below 13.
It also checks the exact rational 10^5 eps_128<10^-100.

Let A_0 be this head direct-summed with the identity at l>=130. Including both joining couplings, the tail estimates give
||A-A_0||<=10^5 eps_128.
Thus ||A_0^{-1}(A-A_0)||<13*10^-100<1; the geometric operator series yields the unique bounded solution. The forcing is factorial since the radial estimates bound reciprocal |q_j| by a geometric factor. Rearranging the recurrence then makes x factorial.

To recover rather than assume the wall equations, set
Y_j=p_jx_j+t_jx_{j+2}+f_j.
The recurrence says Y_j-Y_{j+2}=x_{j+2}, and factorial decay gives Y_j->0. Summation recovers each genuine parity tail including j=0,1. The eliminated residual is constant in each parity and tends to zero. The recovered outgoing traces are
conj(c_j)=[-j(j-1)x_j+2(2j+1)sum_{l>=j+2,parity}x_l
 -(2j+1)(-i)^j j_j(a)]/conj(h_j(a)).
This fixes the coefficient-one forcing. Factorial convergence justifies all radial/angular operations on compact annuli.

## 2. Real comparison and the complete reduced/central bridge

For j>=128 define Q_j=y_j(b)/y_j(a),
G_j^0=(-i)^j(j_j(b)-Q_j j_j(a))/2,
f_j^0=(G_j^0-G_{j+2}^0)/(Q_{j+2}-Q_j).
For l>=130 set x_l^0=f_{l-2}^0-f_l^0,
U_l^0(r)=i^l y_l(r)x_l^0/y_l(a); set U_l^0=0 below 130.
Set lambda_l^0=y_l'/y_l, and, for n>=130,
D_n^0=(2n+1)/(r^2 y_n)
 +2(2n+1)sum_{s>=1}(-1)^s(lambda_{n+2s}^0-lambda_n^0)U_{n+2s}^0;
set D_n^0=0 below 130. These heads are fixed exactly.

No complex-order asymptotic is required for this integer audit. The reversed finite Hankel sum has coefficient
a_{l,s}=prod_{v<s}(1-v/l)/(1-v/(2l)).
For s^2<=l, expand the product after writing u_v=v/(2l-v); the sum of u_v is bounded, its quadratic error is O(s^4/l^2), and
sum u_v-s(s-1)/(4l)=O(s^3/l^2).
For s^2>l, use 0<=a_{l,s}<=1. Together these prove a bound C(1+s)^4/l^2, including the omitted s>l terms when the finite coefficient is zero. Summation against r^s/s! and its derivative gives uniformly for r in [a,b]
j_l=r^l/(2l+1)!!(1-r^2/(4l)+O(l^-2)),
y_l=-B_l/r^{l+1}(1+r^2/(4l)+O(l^-2)).
Consequently high Q differences are bounded below by a positive constant times alpha^{l+1}. Already for every j>=128, |j_l/h_l|<eps_l and
|y_l/h_l|=sqrt(1-|j_l/h_l|^2) give |Q_{j+2}/Q_j|<3/4.
All comparison denominators are therefore legitimate.

Put eta_j(r)=j_j(r)/y_j(r), theta_j=eta_j(a)-eta_j(b). Exact identities are
q_j-Q_j=-Q_j theta_j/(eta_j(a)+i),
delta_j=2i Q_j theta_j/(1+eta_j(a)^2).
Here eta,theta have factorial-square bounds. Common denominators in f-f^0 then give a factorial-cubed bound. Subtract the comparison from the exact recurrence; every remaining product is a factorial-square p or t times factorial x. Thus U-U^0 and V are factorial-cubed, where i^l h_l(r)x_l/h_l(a)=U_l+iV_l.

Let sigma_n=1/(r^2|h_n|^2), zeta_n=Re(h_n'/h_n).
The Wronskian j_n y_n'-j_n' y_n=1/r^2 follows from the ODE and degree-zero normalization. Differentiation before wall restriction gives
D_n=2n(n-1)sigma_n V_n+(2n+1)y_n sigma_n
 +2(2n+1)sum_{s>=1}(-1)^s[(zeta_{n+2s}-zeta_n)U_{n+2s}-(sigma_{n+2s}+sigma_n)V_{n+2s}],
T_n=-2n(n-1)sigma_n U_n-(2n+1)j_n sigma_n
 +2(2n+1)sum_{s>=1}(-1)^s[(zeta_{n+2s}-zeta_n)V_{n+2s}+(sigma_{n+2s}+sigma_n)U_{n+2s}].
Every tail converges absolutely. The identity eta'=-1/(r^2y^2) gives
zeta-lambda^0=eta eta'/(1+eta^2), factorial-fourth-power,
and sigma=1/[r^2y^2(1+eta^2)], factorial-square.
Subtracting D^0 shows D-D^0 is factorial-cubed; the exact T formula shows T is factorial-cubed. Polynomially weighted parity tails preserve these classes by their eventual successive ratio below 1/2.

Write F_p for Taylor bounds C K^n/(n!)^p, and S_l(w)=i^{-l}P_l(iw).
Rodrigues expansion gives positive coefficients and exactly
[w^n]sum Z_l S_l=(B_n/n!)sum_{s>=0}(n+1/2)_s Z_{n+2s}/s!.
The coefficient sum of S_l is at most 3^l. Thus factorial-cubed spectral bounds imply F_3 Taylor bounds. F_3 is closed under reflection, fixed derivatives and multiplication: in the last operation use sum_k binom(n,k)^3<=8^n.

The literal scalar source is G_r=(E_r^* B_r-E_r B_r^*)/(iA_r), E=sum X_l P_l'', B=v_r-(u_r)^*. Direct coefficient conjugation, followed by evenization at t=iw, gives
C_r=[F_V''(-w)F_D(w)+F_V''(w)F_D(-w)
 -F_U''(-w)F_T(w)-F_U''(w)F_T(-w)]/A_r.
C_r^0 replaces only U,D by U^0,D^0. Each difference product has TWO F_3 factors; hence C_r-C_r^0 is F_3. This does not follow from multiplying a single small factor by a large factor.

All inner y divisors are nonzero: at a,
y_1>0, y_2=-cos(a)(3/a^3+2/a)>0,
y_3=-cos(a)(15/a^4+9/a^2-1)<0.
The bracket is <-97/256; y_4=(7/a)y_3-y_2<0 and y_4/y_3>1.
For l>=4, negative successive y values with ratio>1 give
y_{l+1}/y_l=(2l+1)/a-y_{l-1}/y_l>9/a-1>1.
No outer y divisor is needed. Thus Q_l is defined for every l>=1, with |Q_l|<=M alpha^{l+1}.

The operator L=(1+w^2)partial_w^2+4w partial_w+2 has eigenvectors S_l' with eigenvalues lambda_l=l(l+1), and
Lw^k=(k+1)(k+2)w^k+k(k-1)w^{k-2}.
Finite polynomial spectral interpolation proves
Q(w^k)=sum_{j=0}^{floor(k/2)} k!/(k-2j)! Delta_{k-2j,j} w^{k-2j},
where Delta_{n,j}=Q[lambda_{n+1},...,lambda_{n+2j+1}].
The barycentric formula and node separation >=(4n+10)|h-k| yield
|Delta_{n,j}|<=M alpha^{n+2}(1+alpha^2)^j/[(4n+10)^j j!].
Consequently
[w^n]Qf=sum_{j>=0}(n+2j)! f_{n+2j} Delta_{n,j}/n!.
Absolute convergence follows from factorial coefficients. Agreement with the infinite spectral action follows by Taylor-polynomial approximation: an antiderivative's Rodrigues coefficients have a common factorial majorant, so multiplication by Q_l and subsequent differentiation pass to the locally uniform limit.
This same formula shows Q preserves F_3, without deleting any shell.

For clarity define u_n,v_n,d_n,t_n as the Taylor coefficients of F_U,F_V,F_D,F_T and
J_r(m,q)=m(m-1)v_{r,m}d_{r,q}-(q+2)(q+1)u_{r,q+2}t_{r,m-2}.
The exact amplitudes are
M_n(m)=1_{m<=n+2}J_b(m,n+2-m)/A_b
 -A_a^{-1}sum_{j>=max(0,ceil((m-n-2)/2))}
 (n+2j)! Delta_{n,j}J_a(m,n+2j+2-m)/n!.
For even n, k_n^central=2 sum_{m=2}^{n+2}(-1)^m M_n(m).
This retains every internal angular and radial index.

To audit the overflow, put k=n+2j, q=k+2-m. Factorial/cubic estimates give
k!|J_a(m,q)|<=C H^k binom(k+2,m)/(m!)^2,
after absorbing fixed shifts and polynomial weights. For m>n+2, replace (m!)^-2 by ((n+3)!)^-2 and sum binomials by 2^{k+2}. The divided-difference bound makes the absolute overflow in n! coefficients at most
C M alpha^{n+2}(2H)^n/((n+3)!)^2
 *sum_{j>=0}[(2H)^2(1+alpha^2)/(4n+10)]^j/j!.
After division by n!, it is F_3. Without the restriction on m, the same majorant proves legitimate reindexing. Therefore
Psi^central-Psi^0 in F_3, Psi^0=C_b^0-QC_a^0,
and also Psi-Psi^0 in F_3 for the complete original mismatch.

## 3. Error audit: gap, leakage, precise rates, whole operator, extraction

For ||f||_s=sum m!|f_m|/s^m, if |F_q|<=C R^q(q+1)^A/q!, s>R,
||Fe||_s<=C(s/(s-R))^{A+1} sum |e_m|(m+A)!/(s-R)^m.
This follows by Tonelli and
sum_q (q+m)!(q+1)^A t^q/q!
<=sum_q(q+m+A)!t^q/q!=(m+A)!/(1-t)^{m+A+1}.
The strict gap is essential: F=e^{Rw}, e=1 has infinite norm at s=R.

For the actual recurrence let D_l=1-t_{l-2}+p_l.
The PT bounds imply |D_l-1|<1/2 for l>=130. The local path formula with
load F_l/D_l and neighbors p_{l-2}/D_l,-t_l/D_l is proved by finite substitution. Its exact depth-m remainder is the sum of endpoint x values times the ordered path products. The absolute sum of outgoing edge weights, not a separate 2^m factor, bounds each expansion layer. The prescribed depth floor(l/4) only uses indices >=130 when l>=260, so bounded endpoints are established in Section 1. The root estimate C_c exp(-c l^2 log l), c<1/4, is valid uniformly in the output cutoff.

Retain x_l exactly for l<L and the stated finite path expression above L. In U,V,T errors the plane term cancels. Transport |h_l(r)/h_l(a)|<=CD^l, |zeta_l|<=C(l+1), and bounded sigma_l show every error map is diagonal/upper-triangular with kernel <=CD^l(l+1)^q. Fixed compositions have the same form. Thus all low Taylor leakage is bounded by
C sum_{l>=L}D_0^l(l+1)^Q(l+A)!g^{-l} exp(-c l^2 log l).
For fixed delta>0, L=floor(delta N^{1/3}) and g^{-1}<=C_g N imply
log(g^{-1})<=3 log l+O_delta(1).
The other factors therefore cost only 4l log l+O_delta(l+log l), absorbed by the strict c-c' slack. The resulting bound is C exp(-c' L^2 log L).
In particular spectral support above L does NOT mean Taylor support above L: S_2=(3w^2+1)/2 already disproves that shortcut.

The large comparison factors obey the PRECISE rate gamma_r:
|U_l^0|+|D_l^0|<=C(l+1)^A gamma_r^l/B_l.
This follows from |H_l|<=C b^l/(2l+1)!!, |Q_{l+2}-Q_l|>=c alpha^{l+1}, fixed shifts in f^0 and transport, and the uniformly summable D^0 parity tail. The plane term fits since r<=gamma_r. The exact angular conversion above, using
B_{q+2s}/B_q=2^{2s}(q+1/2)_{2s},
bounds its residual sum by
sum_s(q+2s+1)^A(gamma_r^2/4)^s/[s!(q+s+1/2)_s]
<=C(q+1)^A.
Thus |[w^q]F_Z^{(h)}|<=C gamma_r^q(q+1)^A/q! for each fixed derivative, without enlarging gamma_r.

From the complete divided differences,
||Qf||_{alpha s}<=M alpha^2 exp(s^2/5)||f||_s.
Indeed a term with k=n+2j, relative to k!|f_k|/s^k, is bounded by
M alpha^2[s^2(1+alpha^2)/10]^j/j!;
the nonnegative rearrangement sums all j.

Use s=b+1/N at b, and s=beta+1/(alpha N) at a. Their positive gaps are respectively 1/N and 1/(alpha N); the inner radial norm maps exactly to b+1/N. The product prefactors are fixed powers of N. Consequently for each fixed delta>0 and 0<kappa<delta^2/12,
||Psi^0-Psi^[N,delta]||_{b+1/N}
<=C_{delta,kappa} exp(-kappa N^{2/3}log N).
This follows by choosing 3kappa/delta^2<c'<c<1/4 and
L^2log L/(N^{2/3}log N)->delta^2/3.

Finally, extraction costs (b+1/N)^N<=b^N exp(1/b). The fixed F_3 bridge is used ONLY at degree N, where N! times its error is C K^N/(N!)^2. This is smaller than the required stretched-exponential error. The full central-coefficient assertion follows. Its norm would not tend to zero merely because its high coefficients do.

No constant uniform in delta->0 was established; delta(N) cannot be inserted. Choosing a lower with a base tau<b does not suffice for this error comparison: (tau/b)^N decays faster than the error's stretched exponential. Missing a lower is distinct from a false transfer claim.

## Reproducibility and boundary

Fresh exact checks also include the 57 monomial multiplier cases and conjugate-product identity, nine central/overflow reindexings and 83 angular conversions, in the adapted transform_checks and reduction_checks outputs. These are finite checks of independently proved algebraic identities, not infinite signed-lower evidence.

The source's complex-order cone proof, fixed-depth holomorphy statements, residue countertest, and interpolation ambiguity were read. This error audit obtains its needed integer radial bounds directly; it does not use complex-order interpolation or any source label. The initial absence-of-mpmath evidence is preserved as a failed run, not a successful test.

First unresolved implication for the actual selected source: noncancellation of its complete signed coefficients. No obstacle uniqueness or physical pair follows from this audit.



# A sharper error for the unchanged local path approximants

# lemma path:layerwise-bound

## statement

Under the actual recurrence and PT estimates reconstructed in AUDIT.md, let l>=260 and m=floor(l/4). The prescribed path expression P_m(l), with exactly the same coefficients, forcing and depth as the root, satisfies
|x_l-P_m(l)| <= B prod_{s=0}^{m-1} eta(l-2s),
eta(j)=16(j+6)eps_{j-2}, B=sup_{j>=128}|x_j|.
For every 0<d<3/8 there is a finite C_d, independent of l and of the outer output index N, such that
|x_l-P_m(l)| <= C_d exp(-d l^2 log l).

## proof

The PT bounds give |D_j-1|<1/2 for j>=130 and
|p_{j-2}/D_j|+|t_j/D_j|<=eta(j).
The explicit ratio eps_{j+1}/eps_j<1/1000 shows eta(j) decreases on j>=130.

At path depth s the current index is at least l-2s. Consequently the sum of the absolute extension weights at that layer is at most eta(l-2s), times the existing total absolute path weight. Induction and the bounded endpoints give the product bound. This is stronger than applying the worst final-layer bound at every layer. No all-down-path domination of signed weights is assumed; only their total absolute weight is estimated.

The elementary estimate eps_k<=16*64^k/(k!)^2 and
log(k!)>=k log k-k give
log eta(j)<=-2(j-2)log(j-2)+O(j+log j).
Here every j=l-2s lies between l/2+O(1) and l. Write
log(j-2)=log l+log((j-2)/l).
The second logarithm is uniformly bounded on this range, so its summed contribution is O(l^2). Exactly,
sum_{s=0}^{m-1}(l-2s-2)=m(l-m-1)=3l^2/16+O(l).
Therefore
log prod_{s=0}^{m-1}eta(l-2s)
<=-(3/8)l^2 log l+O(l^2).
The strict slack 3/8-d absorbs the O(l^2) term for large l, and a finite increase of C_d handles the remaining indices. The constant includes B; if B=0 the error is identically zero.

# theorem path:improved-complete-transfer

## statement

For the SAME x^[N,delta] and Psi^[N,delta] as the root, for every fixed delta>0 and every 0<kappa<delta^2/8,
||Psi^0-Psi^[N,delta]||_{b+1/N}
<=C_{delta,kappa} exp(-kappa N^{2/3}log N)
for sufficiently large N, and
|N!k_N^central-N![w^N]Psi^[N,delta]|
<=C_{delta,kappa} b^N exp(-kappa N^{2/3}log N)
for sufficiently large even N.

## proof

The previous lemma replaces c<1/4 by d<3/8 in the actual input error while changing no sequence values. Every audited linear, angular, product and radial map is identical. The whole-degree majorant still costs only exp(4l log l+O_delta(l)), so it absorbs into any strict d-d' slack.
Choose 3kappa/delta^2<d'<d<3/8.
Then L_delta^2 log L_delta/(N^{2/3}log N)->delta^2/3 gives the norm bound after the fixed polynomial factors. Extraction and the fixed F_3 central bridge are exactly as in AUDIT.md. This proves the coefficient estimate for the complete central sum.

## Limitations and first unsupported extension

This improves an upper error bound for the actual fixed approximants. It is not a lower for their signed values and does not remove possible cancellation. It remains a fixed-delta theorem: constants and threshold can depend on delta. No moving delta, changed depth, complex contour estimate or physical alternative is asserted.

Reproducibility: the proof is elementary and uses the exact audited PT bounds. new_exact_tests.json checks the integer index-sum formula in representative residue classes; those finite tests are not premises of the all-l identity.



# Actual retained-head sensitivity and its noncancellation boundary

## Definitions and hypotheses

Use the exact radial functions, bounded forced x, fixed comparison U^0,D^0 (zero spectral heads below 130), actual T formula, S_l, A_r and full Q from AUDIT.md. In this file c0=(a/b)^2 and
C_r=b a^2/[2r^3(1-c0)], gamma_r=b^2/r.
Use u^0_{r,n}=[w^n]F_{U^0_r}, d^0_{r,n}=[w^n]F_{D^0_r}.

Define the real-affine functional R(z) by: transport an input sequence z through
i^l h_l(r)z_l/h_l(a)=U_l(z;r)+iV_l(z;r); compute T(z;r) by the complete exact local/upper-tail formula with unchanged plane term; then form
C_r(z)=[F_{V(z)}''(-w)F_{D^0}(w)+F_{V(z)}''(w)F_{D^0}(-w)
 -F_{U^0}''(-w)F_{T(z)}(w)-F_{U^0}''(w)F_{T(z)}(-w)]/A_r,
R(z)=C_b(z)-Q C_a(z).
The comparison factors do not vary. These operations are affine over the real numbers because the only non-linear-looking steps here are real/imaginary projection and multiplication by fixed functions. In particular R(x)=Psi^0.

For any fixed delta>0 and large output N, let L=floor(delta N^{1/3})>=260.
The given approximant is R(x^[N,delta]) where x^[N,delta]_l=x_l for l<L and
x^[N,delta]_l=P_{floor(l/4)}(l) otherwise. Precisely, P_m(l) is the sum over paths of lengths t=0,...,m-1, with j_0=l, j_h=l+2 sum_{v<=h}epsilon_v and epsilon_v in {-1,+1}, of
prod_{h=0}^{t-1} c(j_h,epsilon_{h+1}) times F_{j_t}/D_{j_t},
where D_j=1-t_{j-2}+p_j, c(j,-1)=p_{j-2}/D_j and c(j,+1)=-t_j/D_j.
No part of this construction changes the actual head or forcing.

A finite perturbation below is a sensitivity test of this exact functional, not a new bounded solution of the forced recurrence. Write e_2 for the coordinate sequence supported at l=2. Define the entire response
H(w)=R(x+i e_2)-R(x).
By affinity H is independent of the base sequence x. It is exactly the derivative with respect to a real parameter epsilon in R(x+i epsilon e_2). Because 2<L, it is also the exact response of every retained-head approximant to that same head-parameter variation while its actual p,t,F and high path values are held fixed.

# lemma hs:comparison-leading

## statement

For r=a,b, as n ranges through all sufficiently large integers,
n!u^0_{r,n}=2 C_r gamma_r^{-2} n gamma_r^n(1+O(n^-1)),
and n!|d^0_{r,n}|<=C(n+1)gamma_r^n.
Constants depend only on a,b.

## proof

The integer radial bounds with remainders in AUDIT.md imply
Q_l=alpha^{l+1}(1+O(l^-1)),
Q_{l+2}/Q_l=c0(1+O(l^-2)),
j_l(r)=r^l/(2l+1)!!(1+O(l^-1)).
In H_l=j_l(b)-Q_l j_l(a) the subtracted term is smaller by O(alpha^{2l+1}), so
f_l^0=-(-i)^l C_a beta^l/(2l+1)!!(1+O(l^-1)).
The phase at l-2 is minus the phase at l, and f_l^0/f_{l-2}^0=O(l^-2). Restoring transport therefore gives
U_l^0(r)=C_r gamma_r^{l-2}/(2l-3)!!(1+O(l^-1)).
This is an estimate for the exactly defined comparison sequence, not a replacement of the actual radiation data.

Uniformly in s>=1 and sufficiently large n,
|U^0_{n+2s}/U^0_n|<=C (gamma_r^2/4)^s/(n-1/2)_{2s}.
Insert this in the exact angular conversion. Since
(n+1/2)_s/(n-1/2)_{2s}
=1/[(n-1/2)(n+s+1/2)_{s-1}] <=(n-1/2)^-s,
the sum over every s>=1 is O(1/n). Consequently
u^0_n=(B_n/n!)U^0_n(1+O(1/n)).
As B_n/(2n-3)!!=2n-1, this proves the leading assertion.

For D^0, the plane term (2n+1)/(r^2y_n) is bounded by C gamma_r^n n/B_n because r<=gamma_r. Its parity tail, using |lambda^0_j|<=C(j+1), is bounded by C U^0_n/n: the first possible entry is U^0_{n+2}=O(U^0_n/n^2), the outer factor is O(n), and all subsequent terms form a uniformly summable series. The coarser bound |D^0_n|<=C(n+1)gamma_r^n/B_n follows. The exact angular identity and the same double-factorial ratios preserve the polynomial factor n+1. Thus n!|d^0_n|<=C(n+1)gamma_r^n. Finite heads affect neither assertion. All remainders are uniform beyond a fixed threshold.

# theorem hs:degree-two-response

## statement

For the response H defined above, H is even and for sufficiently large even N,
N![w^N]H=K N^3 b^N(1+O(N^-1)),
where
K=24 C_b sigma_2(b) Im(q_2)/(A_b b^2)>0.
In particular [w^N]H is positive for every sufficiently large even N, and H has exact exponential type b.

This statement includes both reflected mixed products, actual complex radial transport at both radii, every angular shell of the comparison factors, and the complete infinite Q action. It is uniform in the output cutoff N and in any fixed delta for which the retained head contains index 2.

## proof

The perturbation is delta x_2=i. Since i^2=-1, at a it gives
delta U_2(a)=0, delta V_2(a)=-1.
At b it gives
delta U_2(b)=Im(q_2), delta V_2(b)=-Re(q_2).
Every other U,V coefficient perturbation is zero.

Apply the ACTUAL T operator. Only its degrees 0 and 2 can change:
delta T_2(r)=-4 sigma_2(r) delta U_2(r),
delta T_0(r)=-2[(zeta_2(r)-zeta_0(r))delta V_2(r)
 +(sigma_2(r)+sigma_0(r))delta U_2(r)].
The plane contribution cancels exactly. No upper-tail term has been suppressed: the sole nonzero upper-tail entry is the displayed n=0,l=2 entry.
Since S_2=(3w^2+1)/2, the Taylor perturbations are
delta F_V=delta V_2 S_2,
delta F_T=delta T_0+delta T_2 S_2.
Let t_c=delta T_0+delta T_2/2. In even degrees N the full product identity gives exactly
[w^N]delta C_r =
(2/A_r)[3 delta V_2 d^0_{r,N}
 -t_c(N+2)(N+1)u^0_{r,N+2}
 -(3/2)delta T_2 N(N-1)u^0_{r,N}].                         (HS1)
Odd coefficients vanish. This finite formula still uses the full infinite comparison functions.

At b, the last term in (HS1), multiplied by N!, equals
(12 sigma_2(b) Im(q_2)/A_b)N(N-1)N!u^0_{b,N}
=K N^3 b^N(1+O(N^-1)).
By the comparison lemma, the other two terms are O(N b^N).
At a, delta U_2=0, so delta T_2=0. Both remaining terms are O(N beta^N) in N! coefficients.

The full inner radial contribution is therefore O(N b^N), not merely its top term. Explicitly, for a suitable constant,
|N![w^N]Q(delta C_a)|
<= C M alpha^{N+2} beta^N
 sum_{j>=0}(N+2j+1)
 [beta^2(1+alpha^2)/(4N+10)]^j/j!
=O((N+1)b^N).
Here alpha beta=b, and the last sum is (N+1+2t)e^t with t=O(1/N).
This includes every j and proves the asserted asymptotic for H.

It remains to prove K>0 using the actual radii. At a j_1 root, j_0=A_r=cos r and j_2=-A_r. Also
y_2=-A_r z_r, z_r=3/r^3+2/r.
Hence h_2=-A_r(1+i z_r) and
Im(q_2)=(A_b/A_a)(z_b-z_a)/(1+z_a^2)>0:
A_b/A_a<0, whereas z_b<z_a because r->3/r^3+2/r is strictly decreasing. All other factors in K are positive. This is an exact sign proof. Fresh integer intervals in new_exact_tests.json independently enclose Im(q_2), K and p_2 away from zero; they are finite checks of these constants, not the proof of the all-N asymptotic.

The coefficient lower implies limsup_even |N![w^N]H|^{1/N}=b. Taylor majorants and Cauchy's estimate show that this limsup equals exponential type: for any T above the limsup the coefficient series is bounded by C exp(T|w|); conversely a type bound below T and Cauchy on radius N/T give the reverse bound after taking Nth roots. No Pólya theorem is required.

# corollary hs:at-most-one-exception

## statement

For real epsilon define
R_epsilon=R(x+i epsilon e_2)=Psi^0+epsilon H.
Every R_epsilon has exponential type at most b. At most one real epsilon can have exponential type strictly below b. Every other value has type exactly b.

For the corresponding output-dependent approximants
A_N(epsilon)=N![w^N]R(x^[N,delta]+i epsilon e_2),
one has the exact relation A_N(epsilon)=A_N(0)+epsilon N![w^N]H.

## proof

The fixed head perturbation adds polynomials to the V,T Taylor functions. Their mixed products have type at most gamma_r; Q contracts type by alpha. Therefore all R_epsilon have type <=b. If epsilon_1!=epsilon_2 both had type below b, their difference would have type at most the larger of those two strictly smaller types. But their difference is (epsilon_1-epsilon_2)H, which has type b by the theorem. This is a contradiction. The approximant formula is exact affinity and 2<L.

This is a sharp generic result along the displayed free-head line. It DOES NOT identify the possible exceptional value, and epsilon=0 is the only value representing the prescribed actual forced x in this line.

# lemma hs:response-borel-singularity

## statement

Let BH(zeta)=sum_{N even}N![w^N]H/zeta^{N+1}. As real zeta decreases to b from above,
BH(zeta)=3K b^3/(zeta-b)^4+O((zeta-b)^-3).
Thus BH has a nonremovable singularity at the actual point b.

## proof

The coefficient error in the preceding theorem is O(N^2 b^N). Its series is O((zeta-b)^-3). Put t=b/zeta. The even part of sum N^3 t^N is
(1/2)[t(1+4t+t^2)/(1-t)^4
 +(-t)(1-4t+t^2)/(1+t)^4].
As t->1 the second summand remains bounded and the first is
3/(1-t)^4+O((1-t)^-3).
Multiplication by K/zeta gives the asserted leading term. This proves nonremovability from an actual convergent exterior expression, without presuming a continuation to the other side.

## Adverse test and the first unsupported application

The perturbation satisfies x_0=x_1=0, retains all high entries, preserves factorial bounds, uses the original complex transports, keeps the plane term, and uses the full T and Q operators. But it fails the unchanged recurrence at l=4: its residual there is -i p_2. Since kappa_2=1/5, delta_2=2i Im(q_2)!=0 and d_2!=0, p_2!=0. The fresh interval test verifies this independently. Thus epsilon!=0 is not another admissible actual first field, much less a physical obstacle counterexample.

The first unsupported application would be:
"At most one free-head value is exceptional; therefore the forced value epsilon=0 is not exceptional."
No probabilistic or genericity argument justifies that line. The actual tail can contribute precisely the negative of the response singularity. The theorem prohibits deleting a low head contribution but does not prohibit cancellation by the complete actual tail.

It is also invalid to treat a small fixed delta as making index 2 disappear: every allowed cutoff eventually contains it, and its response already has size K N^3 b^N.

## Reproduction and scope

AUDIT.md proves the exact actual input, comparison and Q dependencies. new_exact_tests_v2.py checks the constant sign by integer intervals and the finite algebra; its failed predecessor and both logs are retained. Neither these finite tests nor the response asymptotic computes the value of Psi^0 at the forced head. No claimed lower for Psi^[N,delta] itself, QTAIL verdict, or physical endpoint follows.



# Complete Borel identities and a direct positive-type attempt

Use the exact objects and constants of AUDIT.md and HEAD_SENSITIVITY_PROOF.md. The Borel convention here is
Bf(zeta)=sum_{n>=0} n! f_n/zeta^{n+1}, f(w)=sum f_n w^n.
This is the exterior Laurent transform of an entire function, not the opposite operation that divides the coefficients of a finite-radius series by n!.

# lemma borel:product-and-domain

## statement

Suppose |F_n|<=C R^n(n+1)^A/n!, with R>0 and a fixed integer A>=0, and |e_m|<=C_e K^m/(m!)^3. Then for |zeta|>R,
B(eF)(zeta)=sum_{m>=0}e_m(-partial_zeta)^m BF(zeta).             (B1)
The series converges locally normally. Moreover, on ANY open domain to which BF has a specified single-valued holomorphic continuation, the same series converges locally normally and continues B(eF). It is not an assertion that such a continuation domain exists across any singularity.

The exact elementary rules are
B(F')=zeta BF-F(0),
B(F'')=zeta^2 BF-zeta F(0)-F'(0),
B(wF)=-partial_zeta BF,
B(F(-w))(zeta)=-BF(-zeta).                                    (B2)

## proof

Termwise differentiation of zeta^{-q-1} gives
(-partial_zeta)^m(q!zeta^{-q-1})=(q+m)!zeta^{-q-m-1}.
The coefficient convolution of eF is therefore exactly (B1) if absolute summation is justified. For rho=|zeta|>R, the same geometric-series calculation as the audited product estimate bounds the absolute inner sum by
C rho^A (m+A)!/(rho-R)^{m+A+1}.
Multiplication by |e_m| makes the m sum converge: its terms are bounded by a fixed polynomial in m times [K/(rho-R)]^m/(m!)^2.
This proves the exterior identity and local normal convergence.

On a compact subset of a continuation domain, choose a common closed disk radius h>0 about every point still lying in that domain; the continued BF has a common finite bound M there. Cauchy's estimate gives |partial^m BF|<=M m!h^{-m}. The e series again converges uniformly, and the locally uniform sum is holomorphic. Its exterior germ is (B1), hence it is the prescribed continuation on a connected continuation domain. There is no uniqueness-from-integer-data claim.

Equations (B2) follow by reindexing absolutely convergent Laurent series. The minus sign in reflection is essential.

## Application to the ACTUAL four mixed products

Put U=F_{U^0}, D=F_{D^0}, V=F_V, T=F_T at one radius; these are the exact full functions, including their specified heads and every angular shell. Set
u_B=BU, d_B=BD, u_{2,B}=zeta^2 u_B-zeta U(0)-U'(0),
and R_B phi(zeta)=-phi(-zeta).
Then, exactly on |zeta|>gamma_r,
B C_r^0 =
[ V''(partial_zeta)d_B + V''(-partial_zeta)R_B d_B
 -T(-partial_zeta)R_B u_{2,B}-T(partial_zeta)u_{2,B} ]/A_r.     (B3)
Here V'' and T are entire symbols, expanded in their actual Taylor coefficients; the signs arise from (B1)-(B2). V'' and T are F_3, so all four operators satisfy the normal-convergence proof above.

This formula makes the cancellation question explicit. Even though the symbols are small-order entire functions and the comparison factors have sharp positive type, the four continued terms can annihilate one another. Formula (B3) supplies a convergent exact representation, not a surviving singularity.

# lemma borel:full-radial-equation

## statement

For an entire f of finite exponential type, define its exact spectral continuation
H(r,w)=Q_r f(w), Q_r(S_l')=[y_l(r)/y_l(a)]S_l', a<=r<=b.
All inner denominators are nonzero by AUDIT.md, and H(b,w)=Qf(w).
On a sufficiently large common exterior zeta domain put Phi(r,zeta)=BH(r,.)(zeta). Then
r^2 Phi_{rr}+2r Phi_r+(r^2-zeta^2)Phi
 -zeta^2 Phi_{zeta zeta}
 +zeta H(r,0)+H_w(r,0)=0.                                  (B4)

The operator identity underlying this equation is
B(Lf)=zeta^2[(Bf)''+Bf]-zeta f(0)-f'(0),
L=(1+w^2)partial_w^2+4w partial_w+2.                         (B5)

## proof

A factorial common bound for the Legendre-derivative coefficients of f follows by applying Rodrigues to an antiderivative, as proved in AUDIT.md. On [a,b], high y_l(r)/y_l(a) and every fixed radial derivative are bounded by a geometric factor times a polynomial in l, by the reversed finite Hankel estimate or the radial recurrence and |y_l| comparable to |h_l| in high degrees. The finitely many remaining coefficients are continuous on [a,b]. This proves smooth radial and locally uniform entire convergence. It also supplies a common exterior zeta domain for every derivative used below.

Each spectral term solves
r^2 H_{rr}+2r H_r+r^2 H-LH=0
because S_l' has L eigenvalue l(l+1) and y_l solves the spherical radial ODE. Apply (B2). In particular
B(w^2 f'')=partial_zeta^2(zeta^2 Bf)=zeta^2(Bf)''+4zeta(Bf)'+2Bf,
B(4w f')=-4partial_zeta(zeta Bf-f(0))=-4zeta(Bf)'-4Bf.
The other terms cancel exactly to give (B5). Substitution proves (B4), including its low-coefficient forcing terms.

The principal part in (B4) has two characteristic families r zeta=constant and zeta/r=constant away from zero. That observation alone does not choose a family or prove propagation of any singularity. The specified y_l spectral solution also fixes H_r(a,w), whose multiplier is y_l'(a)/y_l(a). Omitting that data would permit a different radial solution. This PDE is not a replacement of Q by dilation.

# lemma borel:near-circle-transfer

## statement

For each fixed delta>0 and 0<kappa<delta^2/8, the newly sharpened actual error gives
|B(Psi^0-Psi^[N,delta])(zeta)|
<=C_{delta,kappa}(b+1/N)^{-1}
 exp(-kappa N^{2/3}log N)
uniformly for |zeta|>=b+1/N and sufficiently large N.

The Borel transforms of Psi, Psi^central and Psi^0 differ by functions holomorphic throughout zeta!=0. A proof that the complete Borel transform of Psi^0 fails to extend as a single-valued holomorphic function to the punctured plane would therefore prove positive exponential type of the actual full mismatch and the central function.

## proof

For |zeta|>=s,
|Bf(zeta)|<=|zeta|^{-1} sum n!|f_n|/s^n<=s^{-1}||f||_s.
Apply SHARPER_PATH_ERROR.md with s=b+1/N.
For an F_3 error its Borel series is bounded on every compact punctured set by
sum C K^n/(n!)^2 |zeta|^{-n-1}, which converges normally.

For completeness the qualitative criterion needs no external indicator theorem. If limsup |n!f_n|^{1/n}=0, the exterior Laurent series converges normally everywhere off zero. Conversely, if its germ has a single-valued holomorphic continuation throughout the punctured plane, its Laurent coefficients on each circle of radius r are the same coefficients, by contour deformation through the annulus. Cauchy's integral gives
|n!f_n|<=M_r r^{n+1} for EVERY r>0. Thus the limsup is zero. For even functions only even n contribute; the argument is unchanged. As proved in HEAD_SENSITIVITY_PROOF.md, this limsup equals exponential type.

This is an equivalent direct endpoint, not a new assumed hypothesis for the actual source.

## Substantive attempt and its stopping point

The degree-two response H has an actual nonremovable Borel singularity at b with an explicit fourth-order divergence, proved in HEAD_SENSITIVITY_PROOF.md. This demonstrates a genuine singular channel in the full radial/mixed map; the operator does not annihilate all finite-head data.

For the forced x, (B3)-(B4) still do not establish whether the complete radiation tail cancels that channel. The exterior convergence and upper bounds do not continue the actual comparison Borel factors across their boundary, determine the continuation's local singular germs, or prove that their full combination is nonzero. No asserted contour deformation fills that gap.

An explicit adverse model meets the tempting analytic-size hypotheses and defeats their proposed conclusion. Fix gamma_a=beta, gamma_b=b, let
U_r(w)=exp(gamma_r w), D_r(w)=U_r''(w),
V_r(w)=sum_{m>=0} w^m/(m!)^3, T_r(w)=V_r''(w).
The U,D factors have precise exponential type gamma_r; V,T are nonzero nonpolynomial F_3 functions. Both reflected mixed products are present, and the exact actual radial operator Q can still be applied. But the four terms cancel pairwise at EACH radius:
V''(-w)U''(w)+V''(w)U''(-w)
 -U''(-w)V''(w)-U''(w)V''(-w)=0.
Consequently the full mismatch is identically zero, despite all those upper bounds and nonzero factors.
This is an analytic method counterexample, not the actual sequence: it does not satisfy the forced recurrence or the actual T formula. It refutes precisely the inference from factor types and radiation nontriviality alone.

A finite-dimensional version of the same logical issue is
F_epsilon(w)=epsilon H(w)+E(w), E in F_3.
All epsilon except zero have exact type b while epsilon=0 is exceptional. It shows why the "at most one exception" theorem cannot decide the prescribed epsilon without using the recurrence.

## Source binding and applicability

Public retrieval followed complete matching-reference reads. Native theorem search returned general convolution bounds and unrelated operators; none supplies actual-source noncancellation. Web search found W. Pauls and U. Frisch, "A Borel transform method for locating singularities of Taylor and Fourier series", arXiv:nlin/0609025v2, paper_id=PaulsFrisch2007, Section IV equations (31)-(41), https://arxiv.org/abs/nlin/0609025.

The PDF was downloaded to matching refs/retrieval and extracted with the already installed pdftotext after pypdf import failed. Raw failure and successful extraction logs are retained. Section IV's definitions and its exponential and finite-pole examples, and Section V's numerical-method qualifications, were read in extracted text. The paper explicitly does not provide the full proof of the general Pólya theorem. Accordingly that theorem is NOT an imported proof dependency here.

The useful diagnostic lesson is exact: the paper relates an already determined singular set of a Laurent germ to growth, while the present task still has to determine a nonremovable singularity for its actual mixed sum. A fitted indicator or finite Taylor table cannot do that work. The elementary rules and the qualitative criterion actually used are proved above with our normalization. No numerical method or omitted source proof is used as a theorem.

## Reproduction

new_exact_tests_v2.py checks (B1), (B2) and (B5) on 16 rational polynomial cases with integer parity signs and compares actual degree-two constants by exact interval arithmetic. All-N and continuation-domain statements follow from the proofs, not the finite tests.

The sole active first open arrow is the actual forced value x -> nonremovability of a nonzero Borel singularity of the COMPLETE Psi^0, equivalently positive exponential type of its complete signed coefficients. No alternative physical target is substituted.



# final target: original fixed-incidence inverse obstacle problem

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.

## proof status

Neither alternative A nor alternative B has been established. No exact physical obstacle pair, endpoint continuation or whole-class uniqueness theorem is asserted. The input's task-specific no-verifier instruction overrides its quoted generic verifier step for this lane; none was called.

The original fixed k,d, coefficient-one plane wave, full complex far field, obstacle class and quantifiers remain unchanged. The auxiliary derivations above cannot substitute for them.

One first open arrow: For the unique bounded solution of the unchanged forced M02 recurrence, prove that the complete actual Psi^0 has positive exponential type; equivalently, its Borel germ does not extend single-valuedly and holomorphically throughout zeta != 0. In the head-sensitivity formulation, the actual epsilon=0 must be shown nonexceptional.

Terminal verdict: CHECKPOINT.
