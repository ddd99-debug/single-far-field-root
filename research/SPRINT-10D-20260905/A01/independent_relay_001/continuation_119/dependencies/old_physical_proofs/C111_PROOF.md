# Full proof of the declared local seed and physical correction statement

The statement fixes the exact physical objects. The dependency corpus supplies the complete old seed inverse/certificate and C105 selected analytic section; the following proof checks the actual new signed quantities and every subsequent local physical implication. It does not use a historical verdict as a mathematical premise. The executable arithmetic, literal outputs and source bindings form part of this proof.

## 1. Reused complete seed facts and their precise bounds

The regular/outgoing decomposition at the seed is

    U0=e^(i chi)(phi0+zeta phi3 P3)=q0+s0,
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    s0=e^(i chi)[i j0(a)H0(r)+i zeta j3(a)H3(r)P3].

The recurrence and Wronskian in C095_infinite_inverse, seed-data/seed, give zeros on both complete spheres, normal factors gamma(1+zeta P3), alpha+beta zeta P3, E0=a/b, E3=(a/b)^4(15-6b^2)/(15-6a^2), and no real normal zero. They give .7<a<.71,6.9<b<7,.100<a/b<.101,-.21<alpha<-.20,8<beta<9,|gamma|>2. Only s0 is outgoing. The complete same-plane mismatch is f in the statement; g0,g1 are its real phase coordinates, not separately adjustable incident waves.

Applying mu P_l=((l+1)P_(l+1)+lP_(l-1))/(2l+1) three times gives the only nonzero coefficients of M:

    M_(l+3,l)=5(l+1)(l+2)(l+3)/[2(2l+1)(2l+3)(2l+5)],
    M_(l+1,l)=3l(l+1)(l+2)/[2(2l-1)(2l+1)(2l+5)] (l>=1),
    M_(l-1,l)=3(l-1)l(l+1)/[2(2l-3)(2l+1)(2l+3)] (l>=2),
    M_(l-3,l)=5l(l-1)(l-2)/[2(2l-3)(2l-1)(2l+1)] (l>=3).

All are nonnegative, <=1, with column sum1 and M_(n+3,n)>=5/16. Expanding the actual reality equation Im((alpha+beta zeta P3)^sharp Fwall)=0 gives A and r_j. Every intermediate M ei M degree is retained. Row zero is exactly zero at this seed, since ei0=ei3=f0=f3=0 and alpha E0=beta E3. This seed identity is not a license to delete the moving-wall weighted row.

Here is the whole infinite inverse scope used below. The old finite certificate bounds the first32 preconditioned rows through column40; its complete analytic tail proof uses the exact radial recurrence and the entire j_l series, not a finite tail sample. If D_n(u) is the old normalization (fixed at0 for n<32, actual diagonal for n>=32), Bhigh=D(u)^-1 P_high A and P=diag(Rpre,I), then

    ||I-P Bhigh||<.288140, ||P||<5.623,
    tail offdiagonal row sum<.035965<.04.

Rpre is the exact rational preconditioner defined by the supplied old code. The head inequality makes Rpre invertible. Thus P is a two-sided automorphism and the complete Neumann series is legitimate. This is not inference from invertibility of a finite head. The exact old code/data, finite enclosures and all-degree proof are present for inspection.

For n>=32 put qplus=.105, rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!], rho=10^-18. The radial proof gives er_n>0, er_(n+k)<=qplus^k er_n, |ei_(n+k)|<=rho_n er_(n+k), and

    |D_n(u)|>=v beta er_n M_(n+3,n)(1-1.001rho)>.049(a/b)^(n+1).

Parity excludes a two-M term from this diagonal. Consequently

    |D_n(u)/Dstar_n-1|<.055rho.

P commutes with this row rescaling because it is identity on the tail and the head scaling is unchanged. The old tail row norm is <1.04, so for the actual fixed-Dstar T,

    K=I-PT, ||K||<.289, ||T^-1||<5.623/.711<8.       (1)

T is a bounded operator polynomial of degree2 in u on real/complex ell-infinity. Write u=m+h x, m=17/200,h=1/200, K=K0+K1 x+K2 x^2. Evaluating at x=0,+1,-1 proves ||K0||<=.289, ||K1||<=.289, ||K2||<=.578. Therefore ||K'||<=5(.289)/h=289 on I. The resolvent identity, with T^-1=(I-K)^-1P, gives

    ||T^-1 T'||=||(I-K)^-1 P T'||<=289/.711<407.       (2)

The same polynomial estimates on |z-u0|<=.001 give ||K(z)||<1; thus the actual h_j=T^-1 V_j and C are analytic near I. No nonlinear-section analyticity is inferred from this seed argument.

The actual source tails, not arbitrary forcing, satisfy

    |(r_j)_(n+3)/D_n(u)|<=G_n=20000*70^n/(2n-1)!!,
    |(r_j')_(n+3)/D_n(u)|<=3G_n, n>=32.              (3)

For the second bound r_j'=gamma^-1 beta M Im g_j. The four participating source degrees are n,n+2,n+4,n+6. The whole-plane bound |f_l|<=16 b^l/(2l-1)!!, |gamma|>2,beta<9 and the denominator above give coefficient <=288/(.049(a/b))<60000 and b/(a/b)=b^2/a<70. This proves (3) in all degrees. For fixed Dstar both bounds acquire only factor1+55*10^-21. No derivative of a moving denominator is being omitted: V_j'=r_j'/Dstar directly. Since G_(n+1)/G_n=70/(2n+1), its tail maximum is G35.

The old complete endpoint enclosure is F(.08) in(53365,53367), F(.09) in(-41184,-41181). Its proof evaluates actual finite trial residuals through row203 and the remaining full source tail from204, then applies (1); it does not assert the determinant of a finite matrix equals F. C095_infinite_inverse and certificate contain this proof, the original algorithm and literal certificate. These are the only endpoint signs used.

## 2. Exact finite dual rows, with every output retained

For any finite real row psi and actual h_j=T^-1 V_j,

    L_r h_j=psi V_j+(L_r-psi T)h_j.                 (4)

Its error norm is the sum of absolute residual coefficients, the exact finite ell1 functional norm on ell-infinity. No identification of the entire Banach dual with ell1 is required.

We define the same single symbolic trial for each target row b=L1,L2 and ell=R22 L1-R12 L2. Let Fidx=0..31,Hidx=0..11 and Q agree with T on this square except Q_nc=0 when n>=12,c<n. Delta=T_FF-Q consists of the actual lower-band entries. The row S(b)=b Q^-1 is obtained by the exact12-column solve

    sum_(n=0)^11 psi_n T_nc=b_c (c=0..11)

followed by the exact ascending recurrence

    psi_c=[b_c-sum_(n<c)psi_n T_nc]/T_cc (c=12..31).

This is an auxiliary dual trial, not an inverse of the physical truncated equations. All divisions exclude zero throughout I. Define

    psi0=S(b), psi1=S(-psi0 Delta), psi2=S(-psi1 Delta),
    psi=psi0+psi1+psi2, extended by zero outside0..31.

Exact cancellation gives b-psi T_FF=-psi2 Delta. For columns32..40 evaluate b_c-sum_(n<=31)psi_n T_nc directly. Beyond40 it is exactly zero: row n of T has support max(0,n-3)..n+9, and L1,L2 have support through8. In particular no return from a deleted infinite tail is ignored; the whole infinite h_j still enters (4). These fixed12 head equations,20 recurrence entries and2 feedback passes are used everywhere. There is no parameter grid, added cutoff search, or finite-harmonic physical wall.

The trial is the exact parameter-dependent rational expression defined by those operations. Interval arrays enclose it; they are not asserted to be its exact coefficients. This distinction justifies the exact unit/zero entries after Gaussian elimination. It would be wrong to treat rounded midpoint rows as satisfying those identities.

## 3. Complete executable enclosure argument

The code directory contains the complete carrying executable and frozen input. Its following properties make a finite returned enclosure a proof, rather than a sampled sign test.

All scalar interval endpoints are integers divided by10^110. Floor division corrects negative truncation; ceiling is minus floor of the negated numerator. Products minimize/maximize all four signed products with outward rounding. Reciprocal reverses endpoints and rejects every interval containing zero. Decimal parsing, factorials and double factorials use exact integers. JavaScript Number is used only for small exact integer indices/coefficient numerators (<2^53), never floating scattering arithmetic.

The finite exact Hankel polynomial is

    S_l(r)=sum_(j=0)^l (l+j)!/[j!(l-j)!]*(i/(2r))^j,
    H_l(r)=(-i)^(l+1) exp(ir) S_l(r)/r,
    E_l=(a/b) S_l(b)/S_l(a).

The last equality uses the exact b-a=2pi. Wronskians yield

    ei_l=-phi_l(b)/|H_l(a)|^2,
    exp(ia)f_l=(2l+1)(-1)^l ei_l conjugate(S_l(a))/a.

The code multiplies by cos(a)-i sin(a) to recover the actual original plane, then uses g1=-if. Degrees0,3 use their exact resonances. Sine/cosine terms of degree<80 are enclosed with a two-sided1/80! remainder because0<a<1. All degrees needed through40 are evaluated; any omitted intermediate index >40 has zero participating M factor since actual matrix rows<=34. These finite radial formulas do not truncate the whole field. The remaining source degrees are covered by (3).

Parameter x=200(u-.085) ranges over [-1,1]. A Taylor model consists of coefficients through degree8 plus a bounded interval remainder. Products form all coefficients through degree16; terms9..16, both polynomial-remainder products and remainder-product enter the new remainder. For a quotient, a formal polynomial q of degree8 is followed by the FULL residual estimate

    a/b-q=(a-bq)/b.

The denominator is bounded away from zero on the whole interval including its remainder. This pays every discarded coefficient and rounding effect. Odd powers use[-1,1], positive even powers[0,1]. Lost correlations widen rather than narrow an enclosure.

For the derivative program each quantity has a separately enclosed actual-u first jet. u has value .085+.005x and derivative1. Every sum/product/quotient propagates this jet; division uses (a/b)'=(a'-(a/b)b')/b. No unknown Taylor remainder is differentiated. Exact symbolic eliminated zeros and unit pivots have derivative zero; every other derivative remainder is enclosed independently by the same arithmetic.

The12 pivot ranges are contained in

    (.99,1.01), (1.84,1.96), (-.91,-.69), (.9999,1.0001),
    (2.17,2.33), (-3.26,-2.77), (.16,.26), (.68,.72),
    (.89,.91), (.97,.98), (.995,.997), (.999,1.001).

All20 recurrence denominators and all radial/model denominators undergo the same nonzero guard. A guarded failure would produce no successful proof for that trial. Literal outputs retain the complete41-coordinate residuals, all value/derivative remainders and the head pivots. Reproduction must copy the executable/input to a fresh reproduction directory: do not execute the frozen packet in place, since the original N executable writes its output beside itself. Path-only portable adaptations and output byte identities are bound separately.

## 4. The actual signed pairing and derivative bounds

For ell=R22 L1-R12 L2, cancellation of raw products gives N=ell h1. The literal whole-I output gives

    108.737198 < psi V1 <145.781137,
    ||ell-psi T||_1<1.630328*10^-22,
    8 ||ell-psi T||_1 ||V1||_infinity<.029289.

Every source row0..31 is evaluated. The rest uses (3), with

    22456333896693347004<G35<22456333896693347005.

Thus (4) proves N>108 (indeed108.707909<N<145.810426). The large full source norm has not been deleted; the new useful estimate is the small actual dual defect.

For the two target rows L_r, write e_r=L_r-psi_r T and

    a_rj=psi_r V_j-R_rj,
    C_rj=a_rj+e_r h_j,
    C'_rj=a'_rj+e'_r h_j+e_r h'_j.                  (5)

Both derivatives of the backward defect are retained. The residual and its derivative have support0..40 exactly. For each actual source column let Vmax_j,Vprime_max_j be the maxima of all computed head bounds and G35,3G35 respectively, with the fixed-Dstar factor. From (1),(2),

    H0_j=8 Vmax_j,
    H1_j=8 Vprime_max_j+407 H0_j

bound the complete h_j,h'_j, because h'_j=T^-1 V'_j-T^-1 T' h_j. Hence errors

    E_rj=||e_r||_1 H0_j,
    Eprime_rj=||e'_r||_1 H0_j+||e_r||_1 H1_j        (6)

apply to (5). The output gives E_1j<.023,E_2j<.204,Eprime_1j<10,Eprime_2j<90. No source-tail or inverse-derivative term is missing.

Form det a as a correlated Taylor model before taking its range. In each differentiated determinant product AB with errors eA,eB, use

    |AB-ab|<=eA |b|+eB |a|+eA eB.

All four products and their cross errors are included. The returned complete intervals, safely widened, are

    -14584660 < (det a)' < -4947609,
    |F'-(det a)'|<71088,
    -14655747 < F' < -4876522.                     (7)

The exact returned intervals, not multiplication of these separately rounded displays, give the last line. They also give |C_rj|<1000 and |C'_rj|<60000. The code, full output and enclosure lemmas above reproduce every strict inequality, not just a printed PASS flag.

## 5. Simple seed root, exact phases and actual local graphs

The endpoint signs and (7) prove exactly one simple u* in I's interior. A zero2x2 matrix has zero determinant derivative, so C(u*) has rank one, also following from N>108. It has exactly two unit real kernel vectors e,-e, hence two phases modulo2pi.

Let J rotate real vectors by pi/2. Differentiating det[Ce,CJe]=det C at fixed phase and using Ce=0 gives

    det[C'e,CJe]=F'(u*).

By the actual expansion of c/t this matrix B_* is precisely D_lambda d at the seed. Its first-column entries have absolute value<120000 and its second-column entries<2000. The adjugate maximum row sum is<240000; (7) gives ||B_*^-1||_infinity<1/20. The Euclidean operator norm is at most sqrt2 times that infinity norm, hence <M=1/10. No finite matrix has replaced the infinite high solver.

The old C105 proof supplies real analyticity of THIS selected d and G into fixed smaller positive-width spaces on ONE parameter neighborhood. Specifically Parts III.5--7 and IV.3 prove complex inverse holomorphy, uniform delta^-15 corrections and delta^-40 residual summability on a common external domain; Part V gives actual forward/embedding/center recovery, and Part IX gives G=G_seed+t W_G. This is not inferred merely from analytic individual iterates. The full used old proofs, corrected Leibniz signature, actual certificate and gauge are included. We use no global return, torus realization, or old degree after topology change.

Choose disjoint Euclidean parameter balls about the two seed points, with radius2r inside the old common domain. On a compact neighborhood let L_d bound variation of D_lambda d and B_t bound |partial_t d|. Shrink r,tau so

    ||D_lambda d-B_*||_2<=5,
    M B_t tau<=r/4.                                  (8)

One explicit sufficient choice is L_d(tau+2r)<=5 together with the second inequality. Derivative suprema are actual finite constants on this domain, not numerical radii claimed without calculation. The preconditioned difference has norm<=1/2, so lambda->lambda-B_*^-1 d(t,lambda) is a contraction of the radius-r ball, with its root in the radius-r/2 ball. The analytic implicit-function theorem (or convergent analytic contraction on a smaller complex ball) yields lambda_pm(t). The averaged Jacobian between any lambda in that ball and its root also differs from B_* by<=5. Its inverse norm is<=2M=1/5; therefore

    |Delta lambda|<=|d|/5=|c|/(5t),
    |lambda_pm'(t)|<=B_t/5.                         (9)

On the compact complement in I xS1 of smaller uniqueness neighborhoods the seed d has positive minimum. Uniform convergence d(t,.)->d(0,.) excludes zeros there after another uniform shrinking of tau. This proves exactly two small-positive-t zeros on the full section cylinder. At t=0 raw c vanishes on the entire cylinder; only d has these two isolated zeros.

Any old C105 arc approaching t=0 eventually lies in one uniqueness neighborhood and hence has lambda(s)=lambda_pm(t(s)). This identifies its image germ; it does not change its chosen t(s)=kappa s^m+... or locate its prior finite S_base inside our smaller boxes. The section at tau/4 on a chosen graph is an actual attained positive state.

## 6. Complete physical response columns and their positive-width domain

For each section geometry let U_A[J]=J+P_A[-J|A] be its actual complete outgoing exterior response, and put Gamma_j=Tr_B U_A[Q_j,z]. Strict nesting puts the whole B in A's fluid, with a uniform positive clearance on our compact small domain. The complete Q_j are entire regular waves; their response is a linear forward problem on the same geometry and does not require their amplitudes to be small relative to q0. Only the nonlinear section has the old smallness premise.

The positive angular width and Banach parameter regularity of Gamma are justified by the separate fluid-collar lemma supplied as COLLAR_LEMMA.md in this packet, combined with the exact old analytic wall charts and full outgoing forward inverse. That lemma uses physical real-fluid Green kernels with uniform separation and removable polar charts; it does not deduce angular analyticity from parameter analyticity into H1. A fixed smaller rho>0 is selected once, and all needed parameter derivatives are bounded into Y there. The exterior field recovery is on a fixed pulled-back truncated exterior with exact outgoing DtN at an enclosing sphere; its full Cauchy data determine the complete outgoing continuation and far field. There is no global unweighted H1 assertion.

At t=0 the two exact seed columns are

    Gamma_j(0,lambda)=e^(i chi) gamma zeta/(alpha v) P_j.

They are orthogonal in the defined Y norm. Let w_j=exp(rho j)(j+1)^(-1/4),

    a0=min_lambda |gamma zeta/(alpha v)| min(w1,w2)>0,
    b0=max_lambda |gamma zeta/(alpha v)| max(w1,w2)<infinity.

For Euclidean real c, a0|c|<=||Gamma(0,lambda)c||_Y<=b0|c|. Let M_Gamma bound ||partial_t Gamma|| on the actual compact cylinder. Reducing tau so tau M_Gamma<=a0/2 gives

    a_Gamma=a0/2, b_Gamma=b0+a0/2,
    a_Gamma |c|<=||Gamma(t,lambda)c||_Y<=b_Gamma |c|.   (10)

Y is a fixed pullback analytic norm. Only the usual physical-L2/reference-L2 norms have direct equivalence by actual positive area density. No equivalence Y~L2 is used. A density-weighted analytic norm would require a separately bounded analytic multiplier and reciprocal; neither is silently assumed here.

The complete augmented section has Tr_B U_A[g+sum c_j Q_j,z]=0. Linearity of this SAME actual solver gives exactly

    R_phys=Tr_B U_A[g]=-Gamma c.                       (11)

The high harmonics of Gamma change with the actual walls; they are not reset to P1,P2 away from the seed. Every value in (11) is in A's actual fluid. The residual class consists precisely of these section-generated values; no arbitrary Y forcing is represented by two free coefficients.

## 7. Nonlinear finite correction, source and field costs

At fixed t>0 replace lambda by its actual root lambda_pm(t) and take the corresponding section geometry/source/field. Equation (11) makes the entire outer wall zero there; the inner wall is zero by the actual exterior solve. All controls vanish. This is a finite exact evaluation of a proved nonlinear map, not integration of an unsolved tangent or use of independently chosen boundary loads. Intermediate points along a straight parameter segment are lawful geometries but need not be zero states.

Here w always denotes the actual unaugmented scattered field P_A[-g|A]. If w_aug is the section's outgoing field, exact linearity gives w=w_aug-sum c_j P_A[-Q_j,z|A]. Thus its parameter bounds retain both the changing control coefficients and complete changing Q responses; it is not confused with w_aug off the zero set. At the corrected endpoint restriction of U_A[g] to the complete exterior of B has zero whole B trace and outgoing scattered part. Exterior Dirichlet uniqueness identifies it with B's own U_B[g]. The two complete auxiliary-incident far fields therefore agree at that endpoint, without evaluating either field inside the opposing solid. This conclusion concerns g, not p alone.

Let B_G,B_z bound D_lambda W_G,D_lambda W_z in the fixed geometry space; let B_I,B_w bound derivatives of the actual auxiliary incidence and outgoing field in their fixed input/field spaces. Combining (9)--(11) and G=G_seed+t W_G, z=t W_z gives

    |Delta lambda|<=E/(5 a_Gamma t),
    ||Delta G||<=B_G E/(5 a_Gamma),
    |Delta z|<=B_z E/(5 a_Gamma),
    ||Delta g||<=B_I E/(5 a_Gamma t),
    ||Delta w||<=B_w E/(5 a_Gamma t).                  (12)

The source and seed outgoing field depend on lambda already at t=0; no geometry factor t is applied to those costs. Source differentiation at fixed t is precisely

    D_lambda g[Delta]=(1-t)[q_z,u Delta_u+i q_z Delta_chi
                                   +(D_lambda z[Delta])(partial3-i)q_z].

For completeness the off-zero second-order remainder retains all response derivatives. If H_d bounds D_lambda^2 d,

    |c(lambda+Delta)-c-t D_lambda d Delta|<=t H_d |Delta|^2/2.

Writing R=-t Gamma d gives DR=-t[Gamma Dd+(D Gamma)d]. If G0,G1,G2 bound Gamma and its first two derivatives and D0,D1 bound d,Dd, its full Y Taylor remainder is at most

    (t/2)(G0 H_d+2G1 D1+G2 D0)|Delta|^2.             (13)

In particular the residual-dependent term (D Gamma)d is not deleted at a nonzero residual. All source, wall, area and forward response derivatives enter these actual maps. Neither c nor d is identified with the unrelated later response core C_S.

## 8. Correct centering, zero-wall identities and off-zero transport

The actual finite centering map uses the uncentered inner material's barycenter z, translates BOTH bodies by -z e3 and multiplies the field by exp(-iz). This preserves the fixed plane p and gives q_z. The center is not an independent control. The centered inner barycenter is zero, so its correct differential row is

    ell_c(h)=Vol(A)^-1 integral_(partial A) x3 h dS.

For an uncentered body it is instead Vol(Ahat)^-1 integral_(partial Ahat)(y3-z)hhat dS. Substituting x3-z on a centered body would leave a spurious z Vol'(h)/Vol term and is excluded. The exact corrected source/gauge/second-order formulas are in CENTER_FRAME_MATH_REPAIR_007, included as a carrying dependency.

At a FULL ZERO let L(hA,hB)=-E(a hA)+b hB with actual normals, E=Tr_B P_A, and M f=Tr_B f-E Tr_A f. With tau_i=e3.nu_i the actual translation identity is L(tauA,tauB)=M((partial3-i)g). For a precentered zero tangent s=ell_c(h), X_i=h_i-s tau_i and zdot=s. The incident derivative becomes f0+s(partial3-i)g once. Both Laurent means shift consistently, Qdot and all high kernel coordinates are reconstructed as in the repair.

This zero-wall formula is NOT used at intermediate states with R_phys!=0. There the outer tangential derivative of its nonzero trace also contributes. Our finite proof uses the full translated geometry/source/response maps (11)--(13), so those terms remain automatically in their actual derivatives. We neither impose zero-volume variation nor erase a residual-dependent term by applying the zero-state identity outside its hypotheses.

At corrected endpoints the entire wall trace is zero. Thus both low rows, all high rows and the physical weighted constant are zero, with true area and normals. The weighted flux row is never kept at its spherical coefficients on a moving wall. Only the scattered remainder is outgoing; the total field at an enclosing sphere satisfies its full inhomogeneous incident forcing relation.

## 9. Legal geometry, individual protection and bounded actual t-rates

Fix the compact parameter boxes strictly inside the old analytic domain, with positive radius, analytic pole/chart, embedding, nesting gap, source-clearance and full-forward-inverse margins. A positive radial graph is homeomorphic to a closed ball by radial scaling; smoothness at the center is unnecessary for this homeomorphism. Its boundary is connected and its exterior is connected. Positive nested gap makes the two materials different and gives a nonempty open shell; all walls are retained. They therefore satisfy the selected SC and CB topology conventions. This is not a reduction of arbitrary CB or SC materials to graphs.

For explicit finite-step bookkeeping put K_lambda=1/(5a_Gamma), K_G=B_G/(5a_Gamma), K_z=B_z/(5a_Gamma), K_I=B_I/(5a_Gamma), K_w=B_w/(5a_Gamma). Let d_lambda be the parameter-chart clearance, g the actual wall gap, m_emb a positive embedding/chart margin, m_I an input margin, L_emb convert X_G to sup wall displacement, L_chart bound margin change, and g_src the clearance of the old fixed generating sphere. Sufficient separate inequalities are

    K_lambda E/t<=d_lambda/2,
    2 L_emb K_G E<=g/2,
    L_chart K_G E<=m_emb/2,
    K_I E/t<=m_I/2,
    (L_emb K_G+K_z)E<=g_src/2.                       (14)

A margin depending on both geometry and incident/source parameters, with Lipschitz constants L_O,G,L_O,I,L_O,lambda and initial margin m_O, additionally uses

    [L_O,G K_G+(L_O,I K_I+L_O,lambda K_lambda)/t]E<=m_O/2.

All constants are finite actual compact-domain suprema, not global inverse constants. The same inequalities protect the straight segment. They are useful local sufficient margins, not a claim that finite total length alone preserves a gap. The angular width rho and a fixed positive strong wall width are chosen once; smooth endpoints follow from these actual analytic spaces, not merely C2 convergence.

On the corrected graph, lambda' is bounded by (9), and

    G'=W_G+t partial_t W_G+t D_lambda W_G lambda'

is bounded in X_G. The source derivative is the full expression in the statement, including the recovered z' once. All its derivatives are uniformly bounded on the old entire-input compact. The actual outgoing field is an analytic forward reconstruction on the fixed truncated exterior and in full Cauchy/radiation spaces, hence its composition with the bounded lambda' has bounded t-rate. Its nonzero seed lambda derivative is retained. Integrating these local rates gives finite costs only within this proved local domain, not a continuation to1.

## 10. Final scope

Equations (1)--(7) establish a new signed complete-source seed estimate and strict transversality, not a finite-mode surrogate. Equations (8)--(14), with the complete old analytic section and the fluid-collar lemma, establish actual transverse correction for the precisely quantified section-generated physical residual class, with all high/PDE recovery and the stated costs. The old arc's image is locally an analytic t-graph; its existing parametrization need not have exponent1. No new protected state region beyond OLD SECTION is produced. At t<1 the auxiliary q_z remains. The first open arrow toward the original target is a protected actual zero-control range beyond that old domain with paid full source/field/geometry costs. CB and SC remain unresolved. No formal proof-assistant claim is made.
