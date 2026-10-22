# R2 independent whole-chain scope-repair review, T038 / packet002

Terminal verdict: PROVED.

This verdict is restricted to the mathematical statement of packet002: the original, already specified old four-control family has nonempty Z1, and every point of that Z1 satisfies Re H2 <= -50/a^3. First unsupported mathematical arrow: NONE. This is an informal independent audit, not verification-service acceptance, a general uniqueness theorem, or a full CB/SC solution.

The input-binding error is real: the newly supplied old author A proof already specified a different integer from packet001. The current repair successfully covers that original integer without enlarging its radius or changing its degrees, signs, budget, source, or geometry. The previous R2 verdict is not a premise of this conclusion. Unchanged mathematical derivations were reused only after exact byte equality and application checks; the changed finite-radius inequalities were checked afresh.

RH_MODE=RETHLAS_ONLY. Role: SAME independent NONAUTHOR R2. Requested configuration gpt-6-astra / reasoning_effort ultra; actual backend UNKNOWN. No descendants, no peer discussion, no peer report, no ROOT_STEER file, no current final metadata, no stage RESULT/DECISION, and no service verdict were read. Author-status and provenance sentences inside the mathematical packet were exposed but did not supply mathematical premises. No candidate byte was edited. This report adds no carrying AUTHOR repair.

## 1. Bound object and exact scope

Packet002 manifest SHA256:
3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1.
Statement SHA256:
ed80084818cde5ce0ae68874a3c72cf4f8d8a60196d4a3c4d8891ab20bc26e6b.
Proof SHA256:
68fa453773d7a9af0af20bfcbeee56f91ef87d78a99f8012fa4b7aa315549bdc.
Old-family identification SHA256:
fa41eef7ca212abae055f0dc35e3eceeb670cf90c7bdb31c6302bd10e1eb1acd.

All 48 manifest entries match. The packet has 49 files including the manifest. All 33 files in its packet001 subdirectory agree byte for byte with R2's previously fully read packet001 inventory. READ_SCOPE records full ranges and explicitly separates fresh full reads, full rereads, and prior full exact-byte coverage. SOURCE_BINDING files were read as provenance maps; their path labels do not authorize reading their external targets.

Fix the original k>0 and incident direction d. The incident field remains p(x)=exp(ik d.x), with coefficient one. FF4 means s(x)=exp(ikr)F(hat x)/(4 pi r)+O(r^-2). Put E=exp(36), W=36E,

\[
C_B=9+3E[(W+1)^2+72],\quad R_m=2^{m-1}48^m,\quad
C_2=R_2+C_B+216E,
\]
\[
M=16C_2+448R_3+1792R_4+1024000C_*.
\]

Here C_* is precisely the finite full-source recursion specified in section 4 below, not a replacement ceiling. Define

\[
C_6=e^6(6^4+21\,6^3+135\,6^2+258\,6+90)/72,
\quad K_6=C_6+2(9+C_6)^2,\quad D_6=10K_6+1000,
\]
\[
A_{\rm rank}=\max(100,2(10+C_6),2816^2,64D_6,3200),
\quad A_0=\max(A_{\rm rank},100000,32,8M).
\]

The radius in this review is EXACTLY

\[
n_{\rm old}=\lceil A_0/\pi\rceil+1,\quad
a=\pi n_{\rm old},\quad b=a+\pi.
\]

Set j0=0 and j_i=floor(sqrt(1+4 i n_old pi^2)/2) for i=1,2,3; epsilon_i=(-1)^(j_i+1). For real z in the CLOSED l1 ball |z|1<=4/a, put f_z=sum epsilon_i z_i P_(j_i)(d.omega). The inner material is the radial solid r<(a+f_z)/k; the outer material is the fixed ball of radius b/k. Solve each complete sound-soft original-plane problem on its own exterior.

Let A_l=kF_l/(4pi) denote its zonal Legendre coefficient, H_l=A_l(inner)-A_l(outer), Z1={|z|1<=4/a, H0=H1=0}, and Z2={z in Z1:H2=0}. The statement audited is: Z1 is nonempty, all stated fixed-family geometry protections hold, and

\[
\forall z\in Z_1,\qquad \operatorname{Re}H_2(z)\le -50/a^3,
\quad |H_2(z)|\ge 50/a^3,\quad Z_2=\varnothing.
\]

The quantifier includes every component and every possible boundary root, not a chosen Brouwer root or a unique branch. Rotational invariance of the entire physical problem makes all nonzonal output coefficients vanish; it does not remove modes from the PDE. There is no full farfield match, new physical state, radius limit, or arbitrary-family exclusion asserted.

## 2. Historical identification is a genuine correction

The new old_instance_source/authors/A/PROOF.md, hash 5eba216fcaf9843111b7c3706041216caf86eff0587300c1200a09972ea94a19, Lemma 4 explicitly chooses n_old as above ONCE. Its statement says the integer is analytically specified by that proof. Its Lemma 3 gives C3=7R3, C4=7R4 and C5=1000C_*. Consequently

\[
16C_2+64C_3+256C_4+1024C_5
=16C_2+448R_3+1792R_4+1024000C_*=M
\]

with equality of the actual definitions, not merely an upper bound. The old dependency binding identifies B007 with the exact included P2 hash 8863ad6ced0fb513f1cbac6212d0475f51f309a655c0355a45a40baf42b6aa99, and C008 with the exact included P3 hash 45fecb968fc90254a32d447b1a85e460bd1e81e98545dbc200fd73668d24b75e. Thus the C_* used to set the old radius is the same complete-source constant used below.

Packet001 instead used n_new=ceil(T)+1, with
T=100000+8M+2(C6+10)+128L6+(128*56)^2+128*132,
L6=10(K6+1000).
Every term of A0 is below T; in particular 128L6>64D6 and (128*56)^2>2816^2. Since A0>=100000 and pi>3, ceil(T)>ceil(A0/pi). These are different exact integers. The earlier assertion that no symbolic old integer had been supplied cannot identify the requested family once this source is included.

This is a substantive input-scope error, not a notation issue or a refutation of the old-instance exclusion. I do not presume the old selection was revoked. I also do not infer an exhaustive historical negative from files outside this packet: none were read. The supplied explicit old choice and the user's repaired scope determine the present target.

The displayed degree formula equals nearest-integer rounding of [sqrt(1+8a(i pi/2))-1]/2. A rounding tie would make pi^2 rational, impossible. Therefore identifying the old radius also identifies a unique old degree list, irrespective of an unstated tie convention. Signs, including epsilon0=-1, are exact symbolic parities. No enumeration, optimization, new selection, or enlargement occurs here.

## 3. Original physical response, Gaunt algebra, and low-root existence

Use y=k O^T x with Oe3=d. The incident wave becomes exp(iy3), and physical FF4 is the dimensionless FF4 divided by k. On the entire sphere exterior the total field is

\[
U_0(r,\mu)=\sum_{s\ge0}(2s+1)i^s
[j_s(r)-j_s(a)h_s(r)/h_s(a)]P_s(\mu).
\]

Only the second term is outgoing. With
\(\mathcal H_s(a)=\sum_{r=0}^s(s+r)!/[r!(s-r)!](i/(2a))^r\),
h_s(a)=(-i)^(s+1)e^(ia) mathcal H_s(a)/a, the Wronskian gives the COMPLETE normal source

\[
Q_s=-\frac{(2s+1)i^{s+1}}{a^2h_s(a)}
=\frac{(2s+1)(-1)^s e^{-ia}}{a\mathcal H_s(a)}.
\]

For every s, the squared-Hankel recurrence has positive coefficients
c0=1, c_r=(2r-1)[s(s+1)-r(r-1)]c_(r-1)/(2r).
It proves |mathcal H_s|>=1 and the stronger factorial lower bound for |h_s|. Hence |Q_s|/(2s+1)<=1/a in every degree, not just the selected band.

The exact Legendre Gaunt coefficients are nonnegative, sum to one, have triangle/parity support, and satisfy C_(ij)^l/(2l+1)=C_(il)^j/(2j+1). Their factorial formula in old PROOF section 7 follows by Rodrigues integration. This supplies both weighted-sequence multiplication and finite reverse support of a fixed output functional. The forward fields themselves retain every degree.

At a=n_old pi, b=a+pi, H0(0)=0 and H1(0)=3pi/[(a+i)(b+i)]. Define G=(H0,a(H1+3H0)) with output norm |u|+|v| and real input l1 norm. The exact Gaunt source derivative is

\[
DA_0[P_j]=-(-1)^jt_j,\qquad
DA_1[P_j]=3(-1)^jt_1
\frac{j t_{j-1}+(j+1)t_{j+1}}{2j+1},\quad t_j=\mathcal H_j^{-1}.
\]

The finite Hankel product, including its zero coefficients above degree j, gives uniformly for lambda=j(j+1)/(2a)<=6 the reciprocal expansion with error K6/a^2. P3 retains signed neighbor moments
E Delta=1/a, E Delta^2=2lambda/a+1/a^2,
E Delta^3=4lambda/a^2+1/a^3, and
E Delta^4=4lambda^2/a^2+6lambda/a^3+1/a^4.
These cancel the apparent square-root neighbor error. The j=0 endpoint is direct, not an omitted negative index.

For signed heights epsilon_j P_j the limiting real columns are
(e^(-i lambda_i),3(2i+lambda_i)e^(-i lambda_i)),
lambda_i=0,pi/2,pi,3pi/2. If w=v-6iu, their inverse is
z2=-Re w/(3pi), z0=Re u+z2,
z1=Im w/(3pi)-(3/2)Im u,
z3=Im w/(3pi)-(1/2)Im u.
Its norm is <=4. The generic calculation in OLD_THRESHOLD_BINDING_PROOF yields

\[
\|J_a-J_\infty\|\le L_6/a+56/\sqrt a,\qquad
|aG(0)-(0,3\pi)|\le132/a.
\]

These generic inequalities do not require its erroneous historical introduction or its replacement instantiation. The old a pays them independently in section 5. They imply ||J_a^-1||<8 and, for the ACTUAL Newton center zN=-J_a^-1 G(0),

\[
|az_N-(1,0,1,0)|\le
8[132/a+2(L_6/a+56/\sqrt a)]<1.
\]

Thus |zN|1<3/a. Full P2, reconstructed next, gives the whole physical value remainder

\[
|R_G(z)|\le C_2Z^2+7aR_3Z^3+7aR_4Z^4
+1000C_*a^3Z^5\le M/a^2,\quad Z=|z|_1\le4/a.
\]

The real map z -> zN-J_a^-1 R_G(z) preserves the closed l1 ball of radius 1/a about zN because a>8M. It is continuous for the actual PDE, as checked below. Brouwer proves Z1 nonempty. Rank alone would not suffice; both the actual Newton source center and this full nonlinear bound are used.

## 4. Complete Taylor construction and physical remainder

Put W0=U0. For m=1,...,4 define the full outgoing series Wm with reference trace

\[
W_m(a)=-\sum_{q=1}^m f^q\,\partial_r^q W_{m-q}(a)/q!.
\]

These are homogeneous coefficients without factorials. No infinite shape-series convergence is assumed. The exact quadratic trace is

\[
W_2(a)=fT_a(fQ)+f^2Q/a=i f^2Q+fS_a(fQ),
\quad T_a=i-1/a+S_a,\quad S_a=\mathcal H'/\mathcal H.
\]

The curvature terms cancel exactly. The neighbor identity bounds
|D(A1+3A0)[Pj]|<=C_B/a on the requisite band. Transposition pays the second quadratic term with its complete Q. Combined with the finite reverse-path radial bounds this gives precisely C2, 7R3 and 7R4 in the G remainder, not a generic uncomputed matching inverse.

For the full wall and all modes, P2 uses sigma=1/(4a) and

\[
\|v\|_{\sigma,s,a}^2=
4\pi\sum_{\ell\ge0}\frac{|v_\ell|^2}{2\ell+1}
e^{2\sigma\ell}(1+\ell/a)^{2s}.
\]

The incident sequence is bounded by P_s, where
P_s^2=4pi[81*9^(2s)+S_s] and
S_s=sum_(l>=0)(2l+1)(1+l)^(2s)4^(-l).
The latter is exactly [(2D+1)(D+1)^(2s)(1-z)^(-1)]_(z=1/4), D=z d/dz. For l<=8a use Parseval and bounded weights; for the tail use |j_l(a)|<=a^l/l!, l!>=(l/e)^l, e<3, and exp(sigma)<4/3, obtaining exp(sigma l)|j_l(a)|<=2^(-l). This bounds the entire source, not a finite incident wave.

Positive Gaunt matrices and their unweighted L2 norm <=1 give the multiplication bound M_s Z with M_s=3*5^s. The radial ODE and adjacent Hankel modulus inequality give
|partial_r^t h_l(r)|<=D_t(1+l/a)^t|h_l(r)| for r>=a/2,
D_t=8^t t!, for all finite t needed. The squared-Hankel positivity gives
|h_l(r)/h_l(a)|<=exp(sigma0(l+1)) for |r-a|<=1/8,
sigma0=log[a/(a-1/8)]<sigma.
The weighted analytic margin constructs all comparison fields on the bilateral collar and the whole true graph exterior before any inward graph evaluation.

The exact finite constants carried from P2 are

\[
B_{q,s}=2^{(s+1)q}P_s+D_qP_{s+q},\quad
C_{m,s}=\sum_{q=1}^m\frac{M_s^q}{q!}
\begin{cases}B_{q,s},&q=m,\\D_qC_{m-q,s+q},&q<m.\end{cases}
\]

Use E_t=8(D_t+D_(t+1)+D_(t+2)), K0=10sqrt(4pi)+E5 P7,
Km=E_(5-m) C_(m,7-m) for 1<=m<=4, and

\[
C_*=\sum_{m=0}^4
\frac{1+16(5-m)}{(5-m)!}K_m.
\]

Only m+s<=7 is required. This is a finite explicitly specified real constant. The old rejected exp(1000)/K^6 ceiling is never used.

For V=sum_(m=0)^4 Wm, the ENTIRE current-wall defect is

\[
b_f=\sum_{m=0}^4\frac{f^{5-m}}{(4-m)!}
\int_0^1(1-t)^{4-m}\partial_r^{5-m}W_m(a+tf)\,dt.
\]

Variable-radius L2 evaluation is justified by radial fundamental theorem of calculus over the fixed collar followed by Minkowski, also for angular derivatives. The chain term uses |grad f|/a<=16Z; differentiation of f^q pays the factor 1+16q in C_*. Thus a fixed-radius norm is not substituted for a graph trace. The surface metric and actual Jacobian then give
||b_f||_(L2 Gamma)+||grad_Gamma b_f||<=3a C_* Z^5.

For this graph, area<=16pi a^2, beta=y.nu>=a/4, and |y|<=2a. P4's exact outgoing multiplier
Ms=y.grad s+s-i|y|s has divergence
|partial_r s-is|^2+|grad s-e_r partial_r s|^2.
Its flux at infinity vanishes for a complete outgoing field. Applied to the actual correction e with trace -b_f on the CURRENT whole exterior, the boundary inequality gives
||partial_nu e||<=72a C_* Z^5.
Green's full two-term farfield bound gives the old all-output cost 600pi a^2 C_* Z^5 and the scaled G cost 1000 C_* a^3 Z^5.

V has exactly the original plane plus outgoing terms, e is outgoing, and V+e has zero trace on the whole current wall. Exterior uniqueness identifies it with the actual inner total field. This is the physical closure of the Taylor comparison. No unknown physical field is evaluated in an opponent's solid.

Continuity uses the smooth cutoff radial diffeomorphism Psi_z with positive radial derivative. The correct mass is ONE J_z=det DPsi_z; stiffness is J_z DPsi_z^-1 DPsi_z^-T. The complete outer DtN remains diagonal h_l'(R)/h_l(R) on ALL spherical harmonics, and the unchanged nonzero right side is (partial_r-Lambda_out)p. The included clarification resolves the old ambiguous mass phrase. The resulting elliptic Fredholm problem is injective by the outgoing Green identity, expansion and connected-exterior continuation. Its bounded inverse varies locally continuously with coefficients. This is ordinary forward continuity, not a finite PDE or an unexplained matching inverse.

## 5. Every threshold is paid at the OLD radius

The old definition gives a>A0>=8M, without an extra pi factor. Expanding C_B gives

\[
C_B=9+219e^{36}+216e^{72}+3888e^{108},\qquad
a>128C_B>497664e^{108}>10^{50}.
\]

The last comparison follows from e>8/3 (the first four exponential-series terms) and exact integers. Also e<3 gives C6<125000, K6<32*10^9 and L6<4*10^11. With C36=(157985/4)e36 and R=110000 C36, R<10^27. Thus a exceeds 20000, R, 1000 C36, 2(235+C36), and 80e80, as well as every old rank, source, collar, and geometry threshold.

In particular L6/a+56/sqrt(a)<1/64; the Newton-center error is <1; and

\[
\delta=(R+77L_6)/a+5992/\sqrt a<1,\qquad 20000/a<1.
\]

All these comparisons were independently recomputed with exact rational bounds. They use a>10^50 derived from the old constants, not a>T, n_new, or a>8pi M.

The same rounding inequalities give J<=4sqrt(a), selected lambda in [0,6], and error <2/sqrt(a). Spacing pi/2 makes the four degrees distinct. Reverse paths through the quadratic and needed neighbors stay below lambda=36; for cubic output l<=2 they obey lambda_s<=72+30/sqrt(a)+3/a<80; through 2+4J one has 1+s/a<6. These are numerical band bounds derived from a>=100000, valid at this fixed old integer.

## 6. Rational linear expansion and ALL-root real elimination

Keep three different objects distinct: A's scalar L is K=H2+5H1+10H0; B's angular L_B=-Delta_S2/2; C's angular L_C=-Delta_S2=2L_B.

For u=1/a, q=j(j+1), lambda=q/(2a), w=-i mathcal H_j'/mathcal H_j, v=1+w, the exact neighbor identities give

\[
E_1(t)/t_j=v/D_1,\quad D_1=v^2+ivu+qu^2,
\]
\[
E_2(t)/t_j=N/D_2,
\]
\[
D_2=1+4ivu+[(4q-3)v^2-(4q+3)]u^2
+i(4q-3)vu^3+q(4q-3)u^4,
\]
\[
N=1+ivu+q(v^2-5/2)u^2+iqvu^3+q^2u^4.
\]

The three E2 weights are 3j(j-1)/[2(2j+1)(2j-1)],
q/[(2j-1)(2j+3)], and
3(j+1)(j+2)/[2(2j+1)(2j+3)]. Zero weights remove negative-index terms at j=0,1. Clearing denominators proves these identities. The exact actual signed column is

\[
DK[\epsilon_jP_j]=5t_j F,\quad
F=t_2N/D_2-3t_1v/D_1+2.
\]

The finite-product remainder is differentiated at FIXED j, multiplying each coefficient by -s/a before taking the convergent majorant. This gives |r'|<=42C36/a^3, not differentiation of an unexplained O-term. Division using |mathcal H_j|>=1 yields

\[
|w+\lambda u-(i\lambda-\lambda^2/2)u^2|
\le1000C36\,u^3.
\]

Substitute w0=-lambda u+eta u^2 and q=2lambda/u into the rational F. Its exact coefficient of u^2 is -12+9i lambda+3lambda^2+3eta, with zero constant and linear terms. With eta=i lambda-lambda^2/2, this becomes -12+12i lambda+(3/2)lambda^2. The prior independent sparse rational check verifies this polynomial identity for symbolic parameters, not sampled degrees; its exact bytes and applicability were rechecked.

On the complex disk |u|<=1/10000, lambda in [0,36], the explicit bounds |D1-1|<.015, |D2-1|<.001, |N|<1.03 make F pole-free and |F|<7. The previously checked majorants are exact rational numbers, not floating approximations. Cauchy gives tail <=14*10^12 u^3 at real u<=1/20000. The actual w segment has |partial_w F|<10 and |w|<=37u once a>=1000C36. Finally |t_j-e^(-i lambda)|<=235u. These give, uniformly through the quadratic height band,

\[
|DK[\epsilon_jP_j]-\Phi(\lambda)/a^2|\le R/a^3,\quad
|DK[\epsilon_jP_j]|\le12000/a^2,
\]
\[
\Phi(\lambda)=e^{-i\lambda}(-60+60i\lambda+(15/2)\lambda^2).
\]

These algebraic and disk estimates apply at old a by section 5. The module's stronger replacement-radius conclusion is not imported.

Define ell(u,v)=60Re u+15pi Im u+(5pi/2)Re v-20Im v. Its norm is <77. At the four target phases the real Phi row is
(-60,30pi,60-(15/2)pi^2,-90pi)=ell Jinf.
The derivative norm of Phi on [0,6] is <=840. With rounding and the true low matrix this gives Erow=a^2 Re DK-ell J_a and ||Erow||<=delta<1.

The exact anchor is H2(0)=-15pi(ab+3)/[Q2(a)Q2(b)], Q2(x)=x^2+3ix-3. Thus

\[
K(0)=15\pi N_0/[(a+i)(b+i)Q_2(a)Q_2(b)],
\]
\[
N_0=2i(a+b)(ab-6)-3(a^2+b^2)-11ab+12.
\]

Direct numerator clearing was independently checked. After division by a^6 the denominator has modulus >=1 and differs from 1 by <=24/a; |N0/a^3-4i|<=42/a. Along with the exact G source, these imply

\[
|a^3\operatorname{Re}K(0)-\ell(aG(0))+(15/2)\pi^2|
\le20000/a<1.
\]

For EVERY actual z in Z1, J_a z=-G(0)-R_G(z), with |R_G|<=M/a^2. Hence

\[
a^3\operatorname{Re}[K(0)+DKz]
=a^3\operatorname{Re}K(0)-\ell(aG(0))
-\ell(aR_G)+aE_{\rm row}z.
\]

At the OLD radius the source-correlated remainder costs 77M/a<77/8; it is not <4 by the argument available here. Also |a Erow z|<4. Therefore, using pi>3,

\[
a^3\operatorname{Re}[K(0)+DKz]
<-(15/2)\pi^2+1+77/8+4<-423/8.
\]

This uses the complete value remainder at each root. It neither asserts uniqueness nor extrapolates from the Newton center.

## 7. Dangerous quadratic source term

The complete W2 trace has BOTH i f^2Q and fS(fQ). Set
mathcal L_a(h)=a e^(-ia)<Q,h>=sum_s (-1)^s t_s h_s,
where the pairing is bilinear Legendre integration. The equality uses e^(-2ia)=1, true at every integer-pi old radius. Put
Tlow=5[t2P2+3t1P1+2],
T0=(15/2)(1+mu)^2, ||Tlow-T0||_coeff<=45/a.
Then DKh=-mathcal L_a(h Tlow).

Transposing the full diagonal S and the two multiplications transforms the dangerous quadratic output to mathcal L_a(f S(f Tlow)). On its exact reverse band,

\[
S=-iL_B/a^2+\mathcal R,\quad
|\mathcal R_s|\le17532e^{36}/a^2,\qquad L_B=-\Delta/2.
\]

The one-factor source cancellation is
|mathcal L_a((1+mu)h)|<=(468e36+38)||h||_coeff/a.
It follows by signed source parity and exact neighboring reciprocal bounds. One cannot replace this by a uniform source norm without losing the needed order.

The product rule, in B's convention, gives exactly

\[
fL_B(fT_0)=\frac{15}{2}\{
(1+\mu)^2[fL_Bf-2(1-\mu)ff']
+f^2(1+\mu)(3\mu-1)\}.
\]

Thus the leading term retains the source-cancelling factor (1+mu). Its quotient coefficient norm is <=800aZ^2. The Tlow-T0 term costs <=450Z^2 after the angular multiplier payment; the remaining diagonal cost is 30*17532e36 Z^2/a^2. The i f^2Q term is -i DK[f^2] and uses the uniform rational-column gain.

Combining the explicit constants gives

\[
|K[W_2]|\le C_Q Z^2/a^2,\quad
C_Q=4816210+\frac{2222279895}{2}e^{36}
+\frac{374388903375}{4}e^{72}<C_B/100.
\]

The polynomial coefficients and C_B domination were independently checked. Since old a>128C_B and Z<=4/a,

\[
a^3|K[W_2]|<1/800.
\]

There is no retained pi denominator and no deletion of fS(fQ).

## 8. Noncommuting cubic, full quartic, and current-wall output

With L_C=-Delta=2L_B, the outgoing second radial operator is
D2=-2T/a-1+L_C/a^2. Substituting it into the complete Taylor recurrence gives

\[
W_3(a)=\frac23 f^3Q
-i[f^2S(fQ)+fS(f^2Q)]
-fS(fS(fQ))
+\frac{f^2L_C(fQ)}{2a^2}-\frac{f^3L_CQ}{6a^2}.
\]

All pure curvature terms cancel. The order of f,S,L_C is retained. In particular L_CQ is present and is not equated to L_C(fQ)/f. R2's unchanged symbolic ordered-word computation independently expands six times this formula and the recurrence to the same six words.

Through degree 2+3J, |S_s|<=W80/a with W80=80e80 and |(L_C)_s|<=160a. The signed first and second Gaunt moments give a first-order derivative gain on f^3:
|DK[f^3]|<=C_D Z^3/a,
C_D=40E80+30*80+105, E80=e80*80*83/6.
The leading cubic, two single-S terms, double-S term, and two L_C terms then cost respectively (2/3)C_D, 60W80, 30W80^2/a and 40*80, times Z^3/a. Because old a>W80 the sum is <=40000e80 Z^3/a.

The old-radius cubic payment is therefore

\[
a^3|K[W_3]|<
\frac{2560000}{497664}e^{-28}<10^{-8}.
\]

This last comparison uses e>8/3, independently checked as a rational inequality. The replacement-radius proof using an extra pi and merely e>2 is not reused.

For the entire quartic recurrence, exact reverse support is <=2+4J. The radial ODE multipliers and the complete source derivatives are bounded by 48^q q!, giving R_m=sum_(q=1)^m48^q R_(m-q)=2^(m-1)48^m. Each output costs (2l+1)R_mZ^m; the K weights sum to 5+15+10=30. Consequently

\[
|K[W_4]|\le30R_4Z^4,\qquad
a^3|K[W_4]|<\frac{7680}{8\cdot1792}=\frac{15}{28}.
\]

The final e is the actual CURRENT exterior correction constructed in section 4. Projecting its COMPLETE two-term Green formula onto l<=2 gives

\[
A_l(e)=\frac{\pm(2l+1)(-i)^l}{4\pi}
\int_{\Gamma_f}[e\,\partial_\nu\psi_l-\psi_l\partial_\nu e]\,dS,
\quad\psi_l=j_l(r)P_l(\mu).
\]

On r in [a-1/8,a+1/8], the exact elementary j0,j1,j2 formulas give |j_l|,|j_l'|<=2/a. Since |grad_S P_l|<=3, the TRUE normal derivative is bounded by the full ambient gradient, <=3/a, including both poles. With area^(1/2)<=4sqrt(pi)a, boundary norm <=3aC_*Z^5 and normal norm <=72aC_*Z^5, one obtains
|A_l(e)|<100(2l+1)aC_*Z^5. Both Green terms and the actual normal and area are paid.

\[
|K(e)|\le3000aC_*Z^5,\qquad
a^3|K(e)|<
\frac{3072000}{8\cdot1024000}=\frac38.
\]

This projects an already controlled full physical response; it is not a finite PDE replacement or a sharpened whole farfield norm.

Combining ALL nonlinear terms at the old radius,

\[
a^3|K[W_2]+K[W_3]+K[W_4]+K(e)|
<\frac1{800}+10^{-8}+\frac{15}{28}+\frac38
=\frac{638375007}{700000000}<1.
\]

At every actual low root K=H2. The exact full-field decomposition and section 6 now give

\[
a^3\operatorname{Re}H_2<-423/8+1=-415/8<-50.
\]

This proves the claimed non-strict -50 bound with margin at the original old finite instance.

## 9. Exact physical geometry and protection

For Z<=4/a, a>=100000 and J<=4sqrt(a), the finite positive expansion for P_j' gives |P_j'|<=j(j+1)/2. The two spherical Hessian eigenvalues are mu P_j'-j(j+1)P_j and -mu P_j', with regular limits at the poles. Hence G1=||grad f||<=32+8/sqrt(a)<40 and G2=||Hess f||<=96+24/sqrt(a)<120.

The normal-chord argument in the complete old proof/P2 gives reach at least

\[
\frac{(a-Z)^2}
{(a+Z)+(\pi^2/4)(G_1+G_2)+(\pi^2/2)G_1^2/(a-Z)}.
\]

Using pi<4, its denominator is bounded by a+4/a+640+12800/(a-4/a)<2a and numerator >(a^2)/2. Therefore the old stronger reach protection >a/(4k) holds after scaling. This reconstructs it from included complete formulas without importing an unavailable old A004 verdict.

Radius remains positive, the gap to the outer wall is at least (pi-4/a)/k>=pi/(2k), and support is b/k. A smooth cutoff supported in |r-a|<pi/4, with derivative <=16, gives a radial ambient diffeomorphism whose radial derivative is >=1-64/a>1/2. It is identity near the origin and outside its collar. Thus the whole material, complete wall and own exterior have the required connectivity, and the material is ball-like. Four fixed polynomial modes over a compact coefficient ball give compactness in C-infinity and finite bounds of every derivative order at this SAME radius.

The ball centered at (a+pi/2)d/k with radius pi/(8k) has radial range [a+3pi/8,a+5pi/8]/k. It is outside every inner material and strictly inside the outer material. It supplies the fixed positive differentness witness. The outer sphere reach is b/k. The common accessible exterior is the outer sphere exterior; comparing its two outgoing farfields does not evaluate either unknown field in solid.

## 10. Dependency boundary, errors, and contribution axes

All nontrivial quantitative scattering estimates here are reconstructed from the supplied complete P2/P3/P4 and A/B/C formulas. Standard tools used with their ordinary hypotheses are: finite-dimensional Brouwer for a continuous self-map of a compact convex ball; outgoing exterior Dirichlet existence/uniqueness for a smooth bounded obstacle with connected exterior; the full spherical expansion/Green identity and elliptic Fredholm formulation on a smooth truncated exterior; Cauchy's coefficient estimate for an explicit rational function proved pole-free on its closed disk; elementary Legendre/Bessel identities. No external paper result, hidden theorem-service judgment, finite scattering solve, or formal-assistant axiom is imported.

Some historical A001/A004/A006/A007 labels occur in the newly supplied old A source. They identify its provenance. They are not additional carrying black boxes in this review: physical formulas, finite asymptotics, whole source/collar bounds, continuity and reach are all supplied completely by the integrated dependencies actually inspected. The old A radius and constants are read directly; the old A rank ledger's sufficiency is not presumed.

The erroneous replacement-family identification is substantive and remains recorded. The old integrated proof's ambiguous mass phrase is a wording issue resolved by its supplied one-determinant derivation. Neither issue is silently erased. The weakened old-radius payments replace the replacement-radius -58, <4 row cost, pi-divided quadratic/quartic/wall costs, and combined <1/3 high-order cost. Those stronger claims are not asserted for the old instance here.

Correctness: packet002 supports exactly the stated old-family exclusion and nonempty Z1. First unsupported arrow within that statement: NONE.

Compared-prior novelty: A008 supplied only a degree-two upper bound of order a^-2, without a sign, lower bound, or next root. T038's mechanism supplies a strict separating sign of order a^-3 on every Z1 root. Packet002 itself adds no new response mechanism relative to packet001; it repairs the essential historical family binding and pays all changed constants at the original instance.

Actual state increment: zero new matched physical state, zero new geometry selection, zero Pi2 root. The old Pi1 feasibility persists and a particular fixed continuation family is excluded.

Full CB/SC contribution: a targeted fixed-family obstruction only. General CB/SC uniqueness and counterexample questions remain unresolved. No theorem promotion, canonical state update, service acceptance, or broader strategy decision is made by this review.

## 11. Reproducibility and completion

All new packet files were fully read; the exact-byte reused packet001 files and reread files are distinguished in READ_SCOPE.md/json. The prior R2 symbolic source and raw log were reread and hash-bound only for unchanged algebra. In particular their former pi-dependent final comparisons are excluded from this application.

The new standard-library-only exact_old_radius_checks.py performs 29 exact integer/Fraction checks and makes no file writes itself. Its actual command, raw stdout/stderr capture, exit code 0 and all true returns are preserved. No new mathematical execution error occurred. A PowerShell hash table was display-clipped; its hashes were immediately reread as full JSON. The two historical initial-review JavaScript wrapper errors remain in immutable old execution records and are not new repair executions.

Memory: NOT_INITIALIZED. Search: NOT_SUBMITTED. Verification service: NOT_SUBMITTED. Known refusals were not retried or bypassed. No external search, install, Lean, model test, account/config/DB/service operation, peer message or descendant was performed.

REPORT, full read/exposure record, exact input/output binding, raw check evidence, completion status and checksums are saved in scope_repair001 only. Previous R2 output and candidate bytes remain unchanged. Pending requests: 0. No peer discussion has occurred before this report and binding freeze. Return normally; no self-close.
