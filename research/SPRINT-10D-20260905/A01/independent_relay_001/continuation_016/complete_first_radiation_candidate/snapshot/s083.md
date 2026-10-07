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

