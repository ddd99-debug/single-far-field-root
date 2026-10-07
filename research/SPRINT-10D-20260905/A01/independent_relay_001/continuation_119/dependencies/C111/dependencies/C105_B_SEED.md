# Actual C105 seed core and bounded root attack

AUTHOR_RESEARCH. This is a partial author derivation, not a carrying G1 proof or an independent verification. RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra/ultra; backend UNKNOWN. Problem c018_topology/T010, predecessor T009, same Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.

## 1. Frozen object and hypotheses

Everything below concerns the exact two spherical C095 seed walls, not an arbitrary deformed state. Normalize y=k O^T x with Oe3=d, k=1 in the formulas, and keep the fixed coefficient-one p(y)=exp(iy3). Put

    T=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+T), b=a+2pi, qbar=a/b,
    H_l=j_l+i y_l, E_l=H_l(b)/H_l(a),
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    v=1/10, zeta=u+i v, I=[2/25,9/100], chi in R/(2pi Z),
    gamma=-a^(-2), alpha=-(ab)^(-1), beta=-1/(b^2 E_3).

The materials are the different strictly nested balls A=B_a and B=B_b. The shell and the entire exterior r>=a are genuine fluid for the A problem. The seed source and total field are

    q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(mu)],
    U0=e^(i chi)[phi0(r)+zeta phi3(r)P3(mu)],
    s0=e^(i chi)[i j0(a)H0(r)+i zeta j3(a)H3(r)P3(mu)],
    U0=q0+s0.

Only s0 is outgoing. Both entire walls have U0=0; their MATERIAL-outward normals are radial, with phase-reduced derivatives gamma(1+zeta P3) and Bnormal=alpha+beta zeta P3. The Wronskian and exact radial identities proving these statements are in C095 infinite_inverse.tex, an:seed-data and an:seed, read in full here. In particular E0=qbar and E3=qbar^4(15-6b^2)/(15-6a^2) are real; both normal factors have no real zero. All l>=0 are retained. This is auxiliary illumination at t=0. It is not an original-plane pair.

The exact finite input used below is the existing directed data in certificate.tex and reproduction_001/CERT.json, with the complete infinite-tail proof of infinite_inverse.tex. Their successful historical replay is provenance, not a fresh calculation here. The old bounds are

    .7<a<.71, 6.9<b<7, .100<qbar<.101,
    -.21<alpha<-.20, 8<beta<9, |gamma|>2,
    ||I-P Bhigh(u)||_infinity < .288140,
    ||P||_infinity < 5.623, u in I.

P=diag(R,I) is the old finite rational 32-row preconditioner with the identity on the infinite tail. Its full residual includes the head columns through 40. The exact old definition generates R by directed checks of a rational candidate; neither the R entries nor the rational load-solution arrays are serialized in CERT.json. This does not make their mathematical definitions missing, but does mean the JSON contains no derivative candidate or signed derivative enclosure. No old solve was replayed for credit.

## 2. Complete matrix, forcing, and feedback

M is multiplication by P3 in the UNNORMALIZED Legendre basis. Its four possible entries in column l are

    M_(l+3,l)=5(l+1)(l+2)(l+3)/[2(2l+1)(2l+3)(2l+5)],
    M_(l+1,l)=3l(l+1)(l+2)/[2(2l-1)(2l+1)(2l+5)]       (l>=1),
    M_(l-1,l)=3(l-1)l(l+1)/[2(2l-3)(2l+1)(2l+3)]       (l>=2),
    M_(l-3,l)=5l(l-1)(l-2)/[2(2l-3)(2l-1)(2l+1)]       (l>=3).

They are nonnegative, at most one, have column sum one, and M_(n+3,n)>=5/16. Write er=diag(Re E_l), ei=diag(Im E_l). The complete coefficient-one plane mismatch is

    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)],
    g_0=f, g_1=-i f.

For j=0,1 set

    A(u)=alpha ei+v(alpha er M-beta M er)
           +u(alpha ei M+beta M ei)+(u^2+v^2) beta M ei M,
    r_j(u)=gamma^(-1)[alpha Im g_j+u beta M Im g_j-v beta M Re g_j]. (2.1)

Every intermediate index of M ei M is included. Derivation: the actual first outer trace from inner real speed h is F=e^(-i chi)f-gamma E((1+zeta P3)h); reality of the outer speed is Im(Bnormal^# F)=0. Expanding its reflected product gives (2.1). Reflection is coefficient reflection, not conjugation of a complex argument. The two real columns arise because e^(-i chi)f=cos(chi) f+sin(chi)(-i f).

Define the shifted row denominators and high operator by

    D_n(u)=A_(n+3,n)(0) for n<32,
    D_n(u)=A_(n+3,n)(u) for n>=32,
    (Bhigh h)_n=(Ah)_(n+3)/D_n(u),
    b_j,n=(r_j)_(n+3)/D_n(u).

All D_n are nonzero under the finite data and analytic denominator estimate. Then

    h_j=Bhigh^(-1)b_j,
    C_rj=(A h_j-r_j)_r, r=1,2.                         (2.2)

This is C_seed. In particular rows 1,2 are evaluated AFTER the unique INFINITE high solve. Bhigh has tail backward columns n-3,n-1 as well as forward columns; deleting them changes (2.2). If the high space is split at any N, the exact head equation is

    [B_HH-B_HT B_TT^(-1)B_TH] h_H
         =b_H-B_HT B_TT^(-1)b_T,
    h_T=B_TT^(-1)(b_T-B_TH h_H).                        (2.3)

Neither feedback term in (2.3) is zero. The old proof separately completes this inverse on the weighted Hilbert space sum exp(2 sigma n)(n+1)^(-1/2)|h_n|^2<infinity, for every fixed positive sigma, corresponding to output width sigma+log(1/qbar).

Row zero of A and r_j vanishes exactly at the spherical seed because f0=f3=0, ei0=ei3=0, and alpha E0=beta E3. On moving walls it is instead the actual weighted flux identity with true normals and area; this seed cancellation licenses no frozen row deletion there.

The actual controls are

    Q_j=e^(i chi)gamma zeta/[alpha v (j_j(b)-E_j j_j(a))] j_j(r)P_j(mu), j=1,2.

Their scalar forcings are exactly P_j, their high solutions are zero, and their compatibility columns are -e_j. Consequently the old selected section has c_sec=t C_seed(u)e(chi)+O(t^2), with e=(cos chi,sin chi). This connects the seed matrix to the control coefficients. It is not the C104 response core. At a deformed state, the Q response matrix and the complete high inverse must also be differentiated; none is fixed by (2.2).

## 3. Exact derivatives of the actual seed pencil

Set A2=beta M ei M and A1=alpha ei M+beta M ei. At fixed spheres,

    A'=A1+2u A2, A''=2A2,
    r_j'=gamma^(-1) beta M Im g_j, r_j''=0.             (3.1)

Differentiate the UNNORMALIZED solved equation P_high(Ah_j-r_j)=0. Invert its complete normalized high part to obtain

    h_j'=Bhigh^(-1) D^(-1)P_high(r_j'-A' h_j),
    h_j''=Bhigh^(-1) D^(-1)P_high(-A'' h_j-2A' h_j'),
    C_j'=P12(A' h_j+A h_j'-r_j'),
    C_j''=P12(A'' h_j+2A' h_j'+A h_j'').               (3.2)

The normalization derivatives disappear because the high residual is zero, not because D is independent of u. An approximate solution still has normalization derivatives in its differentiated residual certificate. Formula (3.2) includes derivative feedback through every high coefficient. Differentiating a finite head alone does not compute C'.

## 4. Explicit bounds for the differentiated infinite tails

The following are actual seed estimates obtained from the radial proof, with no new scattering computation. Define

    qplus=21/200, rho=10^(-18),
    rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!],
    G_n=20000*70^n/(2n-1)!!,
    S=1+qplus^2+qplus^4+qplus^6, d0=1-1.001 rho.

For n>=32, the old radial argument gives er_n>0, er_(n+k)<=qplus^k er_n and |ei_(n+k)|<=rho_n er_(n+k). To verify the last assertion explicitly, its radial series gives |j_l(x)/(-y_l(x))|<=t_l=rho_l/4. The quotient formula for Im E/Re E gives <=2t_l/(1-t_l^2)<4t_l=rho_l; rho_l decreases here. The old denominator bound is

    |D_n(u)|>=v beta er_n M_(n+3,n) d0>.049 qbar^(n+1). (4.1)

The same lower bound holds when the denominator is frozen at u=17/200.

For r=n+3, the one-M part of A' has columns n,n+2,n+4,n+6, and M ei M has intermediate indices exactly in that set. Each such intermediate row has at most four possible columns. Using M<=1 and M_(n+3,n)>=5/16 gives

    sum_c |A'_(n+3,c)/D_n(u)|
      <=32 rho_n [S+4(21/800)qplus^3+(.18)4S]/d0
      <64 rho_n,
    sum_c |A''_(n+3,c)/D_n(u)|
      <=256 S rho_n/d0 <300 rho_n.                    (4.2)

The sums include backward columns. The rational coefficient checks in EXACT_OLD_DATA_ALGEBRA.json establish the last strict inequalities; they are not estimates from sampled matrix rows. For r_j', the old full-plane coefficient bound |f_l|<=16 b^l/(2l-1)!! gives four terms with l=n,n+2,n+4,n+6. The bound decreases between these degrees after extracting its n term. Thus |gamma|>2 and beta<9 give

    |(r_j')_(n+3)/D_n(u)|
       <=[288/(.049 qbar)] (b/qbar)^n/(2n-1)!!
       <60000*70^n/(2n-1)!!=3G_n.                    (4.3)

Here b/qbar=b^2/a<70. Both phase columns satisfy (4.3).

Put K_m,j=sup_(u in I)||h_j^(m)(u)||_infinity for m=0,1,2 and H_m,j(n)=sup_(u in I, l>=n)|h_j^(m)(u)_l|. These K are finite by section5 below. Splitting the old complete tail equation into its backward part (at most20 rho_n) and its forward off-diagonal part (at most.04), (3.2) yields, for n>=35,

    .96 H_0,j(n) <=G_n+20 rho_n K_0,j,
    .96 H_1,j(n) <=3G_n+64 rho_n K_0,j+20 rho_n K_1,j,
    .96 H_2,j(n) <=300 rho_n K_0,j+128 rho_n K_1,j
                                      +20 rho_n K_2,j. (4.4)

G and rho decrease for n>=35. Each derivative is therefore an entire angular inner-speed function, with its first two parameter derivatives controlled on each fixed angular ellipse. These are seed augmented-load responses; for incompatible raw phases, they are not unaugmented double-zero velocities. No second derivative of a moving nonlinear section is asserted.

## 5. Actual seed analyticity with a proved complex neighborhood

This result is about (2.2), not analytic d(t,u,chi). Freeze Dstar=D(17/200) and put

    T(u)=Dstar^(-1)P_high A(u), V_j(u)=Dstar^(-1)P_high r_j(u).

T is an operator polynomial of degree two on complex ell-infinity, V_j is affine, and their polynomial coefficients are bounded by the finite head and the complete tail estimates. Since the two-M term has even parity, it contributes nothing to D_n for n>=32. Directly from (4.1),

    |D_n'/D_n(u)| <=10 rho(1+(21/800)qplus^3)/d0<11rho.

Consequently |D_n(u)/Dstar_n-1|<.055rho throughout I. P commutes with this row rescaling: its nonidentity part only acts on the first32 rows, where the rescaling is one. The tail row norm of Bhigh is less than1.04. Therefore

    ||I-P T(u)||<.288140+.1rho<qstar=.289.              (5.1)

This is a bound on the whole infinite operator, not on a sampled finite matrix. Let m=17/200 and h=1/200 and write K(u)=I-P T(u)=K0+K1 x+K2 x^2, x=(u-m)/h. Evaluating at x=0,+1,-1 proves

    ||K0||<=qstar, ||K1||<=qstar, ||K2||<=2qstar.

Hence at any real u0 in I, ||K'(u0)||<=5qstar/h and ||K''||<=4qstar/h^2. For |z-u0|<=1/1000=.2h,

    ||K(z)||<=qstar(1+5*.2+2*.2^2)=3757/6250<1.

The Neumann series T(z)^(-1)=sum_(m>=0)K(z)^m P is thus normally convergent, with norm <15 on that union of disks. P is invertible as proved in the old full inverse argument. This proves actual holomorphic dependence of the SEED inverse and h_j(z)=T(z)^(-1)V_j(z), and hence of every entry of C(z), on this explicitly justified neighborhood. All complex parameters here are complexifications of the real coefficient pencil, not newly admitted physical controls. No common complex neighborhood is inferred for the nonlinear iteration.

In particular F(u)=det C(u) is real analytic near I. Its old nonzero endpoint values imply that it is not identically zero; expansion at a zero then gives a finite order unless it vanishes in a neighborhood, which analytic continuation along overlapping disks excludes. Compactness and the same expansion show that I contains finitely many roots. Opposite endpoint signs imply an odd number of roots of odd multiplicity, counted as sign changes; in particular at least one root has finite odd order. THIS DOES NOT GIVE ORDER ONE, rank one of C at that root, or a positive-t parameter graph.

## 6. Old exact data and the root test

The complete old data give

    F(.08) in (53365,53367), F(.09) in (-41184,-41181).

The more precise complete compatibility enclosures in CERT.json were used only for the following small exact rational algebra. No Bessel function, new inverse, collocation system, or parameter scan was evaluated. Convenient outward decimal summaries are

    C(.08) in [[(240,241),(262,263)], [(-872,-871),(-730,-729)]],
    C(.09) in [[(202,203),(317,318)], [(-407,-406),(-843,-842)]].

Write the actual columns C0,C1. A compatible root with unit e(chi*) satisfies C(u*)e=0. Then

    det[C'(u*)e,C(u*)e_perp]=F'(u*).                  (6.1)

Proof: det[Ce,Ce_perp]=det C and det[e,e_perp]=1; differentiate at fixed chi and use Ce=0. To combine this with a C2 selected section, one still has to PROVE F'(u*)!=0. The endpoint signs, and the finite-odd-order conclusion in section5, do not prove that.

Here are two concrete sufficient inequalities for the actual complete matrix.

### 6a. Determinant curvature

If sup_I |F''|<1,890,920,000, then F'<0 on I. Indeed the secant slope is less than -9,454,600. For L=.01 and M=sup|F''|,

    |F'(u)-(F(b)-F(a))/L|
       <= M[(u-a)^2+(b-u)^2]/(2L)<=ML/2.

Thus the old existing root is unique and simple under this displayed bound. Here a,b in the elementary secant formula denote interval endpoints, not the physical radii. No such curvature upper bound has been established.

### 6b. Entry-sensitive chord comparison

Let Chat(u)=(1-s)C(.08)+s C(.09), s=100(u-.08), using the EXACT old matrices, and let R=C-Chat. Exact rational interval operations on their old enclosures show

    (det Chat)'(.08)<-7,000,000,
    (det Chat)'(.09)<-7,000,000,
    det(C(.09)-C(.08))<0.

The first two statements already imply (det Chat)'<-7,000,000 on I since it is affine. Full long rational enclosures are in EXACT_OLD_DATA_ALGEBRA.json. Therefore another sufficient inequality is

    sup_I |F'-(det Chat)'|<7,000,000.                 (6.2)

The exact error is

    det(R0',Chat1)+det(Chat0',R1)+det(R0',R1)
      +det(R0,Chat1')+det(Chat0,R1')+det(R0,R1').       (6.3)

This is a useful sign-sensitive comparison, NOT a proof that (6.2) holds. The derivatives in R must come from (3.2). If entry-specific bounds E_rj>=sup|C_rj''| were established, then |R_rj|<=E_rj/80000 and |R_rj'|<=E_rj/200; these may be inserted individually into (6.3). Signed estimates can do better than these absolute-value bounds. The old endpoint data contain none of the needed E_rj values.

## 7. A concrete failure of the crude whole-norm approach

The old entries force

    [C21(.09)-C21(.08)]/.01>46400.

This is already implied by the outward integer intervals above; the exact script also checks it against the full decimal endpoints. The mean-value theorem gives sup_I |C21'|>46400.

Suppose one bounds all entries and their derivatives by nonnegative m0,m1,m2. The usual determinant triangle inequality gives

    |F''|<=4(m0 m2+m1^2).                            (7.1)

But any valid m1 is >46400, so the RIGHT SIDE of (7.1) is necessarily greater than 8,611,840,000. It cannot satisfy the sufficient threshold1,890,920,000 in section6a. This is an exact obstruction to THAT certificate strategy using actual old data. It is not a lower bound on the actual |F''| and not a physical refutation of a simple root. It explains why replacing all feedback by one inverse norm loses the information needed here.

The complete resolvent still gives rigorous derivative inequalities. In the fixed-Dstar convention let Kinv=sup||T^-1||, V_m,j=sup||V_j^(m)||, T_m=sup||T^(m)||. Then

    H0,j<=Kinv V0,j,
    H1,j<=Kinv(V1,j+T1 H0,j),
    H2,j<=Kinv(T2 H0,j+2T1 H1,j).                     (7.2)

For each ACTUAL low row r, put L_m,r=sup sum_l |A_rl^(m)| and W_m,rj=sup |r_rj^(m)|. Equation (3.2) gives

    |C_rj|<=L0,r H0,j+W0,rj,
    |C_rj'|<=L1,r H0,j+L0,r H1,j+W1,rj,
    |C_rj''|<=L2,r H0,j+2L1,r H1,j+L0,r H2,j.         (7.3)

To improve (7.3), one must preserve the source and the low row through the inverse. If Y_r=(row_r A)T^-1 is the whole summable adjoint row, then exactly

    C_rj''=(row_r A'')h_j+2(row_r A')h_j'
                     +Y_r(-T''h_j-2T'h_j').         (7.4)

For h_j' the analogous source is V_j'-T'h_j. The last term of (7.4) retains cancellation and every tail contribution. Formula (7.4) or (2.3), with actual componentwise bounds, CAN in principle prove (6.2) or a direct F'<0 estimate without a parameter scan. Nothing here establishes that those inequalities are true. The old aggregate contraction and endpoint matrices alone do not supply their signed pairings. A new coefficient-specific proof or a separately authorized rigorous derivative certificate is still needed; no such new computation was initiated.

For clarity, polynomial high equations and a small inverse defect alone also cannot force simplicity. Let x=u-.085, let N e3=e2, N e2=e1, N e1=0, and extend N by zero on an infinite tail. Take B=I-xN, first high load e3, and first low row -Kx e1^T. Give a second column zero high load and low forcing -1 in its independent second coordinate. Then C=diag(-Kx^3,1), B^-1=I+xN+x^2N^2, and ||I-B||<=.005, yet the sign-changing determinant has a triple root. This is ONLY a counterexample to an abstract inference; it is not the physical scattering matrix or a substitute for its data.

## 8. Full physical recovery and limits of the interface

At a compatible seed phase h=cos chi h_0+sin chi h_1, set

    Fwall=e^(-i chi)f-gamma E((1+zeta P3)h), h_b=-Fwall/Bnormal.

Compatibility, seed row-zero cancellation, and all high equations give the whole real outer speed. The C095 polynomial coprimality argument for Bnormal and Bnormal^# cancels every possible complex zero in this quotient; it is entire. The actual complete first field is W=p-q0+S with

    d_a=-partial_r U0(a)h-[p(a)-q0(a)],
    S(r,mu)=sum_(l>=0)(d_a)_l H_l(r)/H_l(a) P_l(mu), r>=a.

The complete Hankel polynomial bound in an:entire-velocities proves convergence with the needed derivatives and Sommerfeld radiation on the entire exterior. This is a first variation only. It constructs no positive-t nonlinear zero-control state or path.

At the sphere the physical barycenter rate is h's P1 coefficient s. Actual centering subtracts s(e3.nu_i) from BOTH wall speeds and synchronizes the source derivative of q_z=e^(-iz)q0(y+ze3). It does not supply an extra core column. An actual positive-t path must additionally retain varying Q, actual weighted constant row, both normals, Jacobians, complete outgoing field, and this recovered source center. The original variables are restored by x=Oy/k. No source singularity or hidden fluid is introduced in the seed formulas.

## 9. First unproved line and reproducibility

Exactly one first open arrow for this author lane: establish F'(u*)!=0 at an actual seed root, including the signed whole-inverse feedback; inequalities6a or6.2 are sufficient concrete targets.

No actual simple root, C1 zero-control branch, finite nonlinear advancing step, G1/G2/G3, or original CB/SC conclusion has been obtained. The supplied lead work on C2 regularity is an author interface, not a premise established here. No genuinely analytic d premise is available. Consequently the BM1988 arc route is not applied; root has clarified that its Theorem0.2 is rectilinearization, not literally curve selection. No public source theorem is used as a black box.

Reproduce the matrix from the four M coefficients, the exact Bessel definitions and (2.1)-(2.2), using the unchanged old finite certificate together with its full tail proof. Equations3-5 and7 are analytic derivations. The ONLY new executable mathematics is exact rational arithmetic on the existing two-by-two endpoint enclosures and the stated rational tail constants, implemented in exact_old_data_algebra.js; invoke its body with the parsed old CERT object. The initial Python invocation produced no stdout, stderr, or output artifact and is recorded as an unsuccessful execution attempt, not a passed calculation. The JavaScript result was actually returned and saved. No certificate replay or new sweep occurred.
