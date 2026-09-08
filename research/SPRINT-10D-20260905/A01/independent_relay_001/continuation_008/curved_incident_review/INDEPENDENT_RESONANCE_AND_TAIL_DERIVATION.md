# Independent resonance and full-tail derivation

Prepared during review on 2026-09-08 UTC, before the new author manuscript was available. This is an independent derivation to compare with that manuscript, not a verdict on unread text. The complete M33 first-order construction, M36 paired-block proof, M39 physical two-jet proof and its collar supplement were re-read. No fresh numerical or native-verifier run is a premise of this note.

Set k=1 and let a<b be the first consecutive positive zeros of j_1 from M33. Put Psi=theta_x+i theta_y, kappa_R=j_1'(R), and lambda=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b). Use the canonical common first-order plane field W_p and real velocities f_R, and Q_R=f_R partial_r W_p.

## 1. Correcting all shell resonances with real smooth functions

The exact complete angular load has the form

    Q_R=bar(Psi) A_R(t)+Psi M_R(t)+Psi^3 B_R(t),

with entire coefficient functions. Define A_{R,1} and M_{R,1} as the coefficients of P_1'=1 in their weighted P_l' expansions. Only the sectors m=-1,1,3 occur, so the degree-one projection is

    Pi_1 Q_R=bar(Psi) A_{R,1}+Psi M_{R,1}.

The degree-one projection of bar(Psi)(1-t^2) is (4/5)bar(Psi). Directly, the azimuthal norm cancels and the remaining ratio is

    integral_-1^1 (1-t^2)^2 dt / integral_-1^1 (1-t^2) dt
      = (16/15)/(4/3)=4/5.

For a real function

    h_b=c+eta bar(Psi)^2+bar(eta)Psi^2,

where c is real and eta is complex, its product with Psi has degree-one projection

    Pi_1(Psi h_b)=c Psi+(4/5)eta bar(Psi).

Its remaining term bar(eta)Psi^3 has m=3 and therefore no degree-one part. There is no m=0 degree-one forcing to correct.

Write

    A_*=A_{b,1}-lambda A_{a,1},
    M_*=M_{b,1}-lambda M_{a,1}.

The canonical first-order shell flux makes Im M_*=0. Indeed on each sphere W_p=-kappa_R Psi f_R, and the conserved flux Im integral bar(W_p)partial_r W_p gives

    Im integral bar(Psi)[b^2 kappa_b Q_b-a^2 kappa_a Q_a]dOmega=0.

Only M_{R,1} contributes. The Wronskian identity kappa_R y_1(R)=-1/R^2 supplies exactly the displayed lambda. Hence choose

    h_a=0,
    c=-M_*/kappa_b,
    eta=-5 A_*/(4 kappa_b).

These functions are real analytic on the entire sphere, including the poles. If

    F_R=-Q_R-kappa_R Psi h_R,

then Pi_1(F_b-lambda F_a)=0 exactly. Thus the complete degree-one boundary data, not just a phase relation away from the poles, satisfy the shell compatibility condition.

## 2. No other radial shell resonance

For degree l let

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a).

At l=1, Delta_1=0 and compatibility is exactly the relation in Section 1. For l=0,

    Delta_0=sin(b-a)/(ab).

The certified root intervals imply 3.231<b-a<3.233, which lies strictly between pi and 2pi, so this is nonzero.

For l>=2, a vanishing determinant would provide a nonzero radial Dirichlet eigenfunction psi for

    -psi''+l(l+1)psi/r^2=psi

on (a,b). The positive ground-state function -r j_1(r) gives the nonnegative form

    integral_a^b (|v'|^2+(2/r^2-1)|v|^2) dr>=0

on H_0^1(a,b), first by the ground-state transform on compactly supported smooth functions and then by density. Adding [l(l+1)-2] integral |v|^2/r^2 makes it strictly positive for nonzero v. This rules out the purported eigenfunction. Consequently degree one is the entire resonance space, with its three usual angular dimensions; the m=0 component is absent from these actual loads.

## 3. Complete j/y block solution and its bounds

Use orthonormal spherical harmonics Y_lm. For l other than one, define

    alpha_lm=(F_a,lm y_l(b)-F_b,lm y_l(a))/Delta_l,
    beta_lm=(j_l(a)F_b,lm-j_l(b)F_a,lm)/Delta_l.

These are the exact coefficients of alpha_lm j_l(r)+beta_lm y_l(r). For degree one take alpha_1m=0 and beta_1m=F_a,1m/y_1(a). The preceding compatibility verifies its value at b. Finite choices at l=0,1 do not affect any tail estimate.

Let D_l=(2l-1)!!, E_l=(2l+1)!!. The full normalized Bessel series, or the complete local-symbol proof supplied earlier in c008, gives at each fixed positive R

    j_l(R)=R^l/E_l [1+O(1/l)],
    y_l(R)=-D_l R^(-l-1)[1+O(1/l)].

It follows, keeping both terms until their exponentially unequal sizes are compared, that

    Delta_l=(b/a)^l/[a(2l+1)] [1+O(1/l)+O((a/b)^(2l+1))].

In particular, for all sufficiently large l,

    |y_l(a)|/|Delta_l|+|y_l(b)|/|Delta_l| <= C E_l b^(-l),
    |j_l(a)|/|Delta_l|+|j_l(b)|/|Delta_l| <= C a^(l+1)/D_l.

Assume the actual boundary coefficients obey an A1 bound, uniformly over their finitely many azimuthal sectors:

    |F_R,lm| <= C B^l/l!.

Then E_l/l! <= (2l+1)2^l and D_l>=l! imply

    |alpha_lm|<=C B_1^l,
    |beta_lm|<=C B_2^l/(l!)^2.

Polynomial factors in l, including those converting the unnormalized fixed-m bases into orthonormal harmonics, are absorbed by increasing fixed B_1,B_2. These estimates concern all l, after increasing C for finitely many low modes. Merely supergeometric input coefficients would not by themselves establish the stated geometric alpha bound; the A1 input is an actual carrying premise to verify.

## 4. Why the canonical complete loads satisfy that A1 premise

M33's actual infinite inverse gives, not only qualitative supergeometric decay, but the explicit estimate

    |S_l|<=C 16^l/(2l-3)!!+30l H_(l-2)^* ||S||_infinity,
    H_l^*=8^(2l+1)/(D_l E_l).

The first term is bounded by C B^l/l! because (2l-3)!!>= (l-1)!, and the second has at least two factorial denominators up to fixed shifts. Thus S_l and Y_l=S_l-S_(l+2) are A1. The complete triangular map BY adds a fixed polynomial factor and a parity tail; a factorial tail is again bounded by C B_1^l/l!. The plane coefficients are A1 as well. Consequently the complete X_l in M33 are A1.

Hankel transfer ratios at the two fixed spheres are at most geometric, and one radial derivative adds a fixed polynomial factor, by the exact positive Hankel identity and its recurrence. It follows that the functions K_R, P_R and L_R in the exact formulas

    f_R=-(Psi K_R+bar(Psi)K_R#)/kappa_R,
    partial_r W_p=P_R+Psi^2 L_R

are entire of finite exponential type in t, with a fixed polynomial factor permitted. One way to see the full bound is to use the finite Legendre coefficient formula: the total absolute coefficient sum of any fixed derivative is at most C^l times a polynomial in l. Summing C B^l/l! times (1+|t|)^l gives C exp(C'(1+|t|)), with polynomial factors absorbed. Complex conjugate reflection preserves this class, as does multiplication of these entire angular functions. Hence A_R, M_R and B_R in the complete product Q_R have this same finite exponential-type bound.

For clarity, this does not assert a coefficientwise product rule for the angular functions. To obtain their actual harmonic coefficients, approximate each entire coefficient function by its degree n Taylor polynomial on [-1,1]. Cauchy's estimate on a circle of radius proportional to n gives error bounded by C B^n/n!, after adjusting constants by Stirling's elementary factorial bounds. Orthogonality in the fixed-m Gegenbauer/associated-Legendre basis removes the low polynomial approximation; the remaining projection costs only a fixed polynomial factor in n. Thus the actual complete products have A1 harmonic coefficients. Multiplication by the finite polynomials used for h_R preserves the bound. This accounts for high-degree products contributing to lower harmonics; no finite angular truncation is used.

## 5. Genuine entire incident and outgoing parts

The common shell solution splits exactly as

    Z=sum_lm(alpha_lm+i beta_lm) j_l(r)Y_lm(theta)
               +sum_lm(-i beta_lm) h_l(r)Y_lm(theta)
      =v_2+V_2.

The first sum extends through r=0 and is a globally entire Helmholtz solution. Geometric regular coefficients suffice: j_l(r)Y_lm(theta) is a regular solid harmonic times the entire normalized Bessel series divided by E_l. On every bounded complex spatial set the solid harmonic costs at most a geometric factor times a polynomial in l; the factorial denominator ensures normal convergence, with every derivative. In particular the statement is stronger than real-analytic continuation only within the annulus. It does not assert that v_2 has an L2 Herglotz density.

The singular coefficients beta_lm are A2. On every closed radial interval [a,S], h_l(r) and each fixed derivative are bounded by C_S D_l a^(-l-1) times a polynomial in l. Since D_l<=2^l l!, their products with beta_lm are A1 and hence smoothly summable. The series V_2 equals the outgoing spherical Poisson solution of its complete smooth boundary trace at a, mode by mode, proving the radiation condition and smooth far field without a nonuniform interchange with r tending to infinity.

## 6. Physical second-order realization and scope

For the curved incident path

    v_epsilon=(1-epsilon)U_0+epsilon exp(ix_z)+epsilon^2 v_2,

the expected total coefficients are U_0, W_p-U_0 and Z=v_2+V_2. Take

    g_R=h_R+f_R+f_R^2/R.

The exact boundary coefficient of epsilon^2 for the radial graph R+epsilon f_R+epsilon^2 g_R is

    Z_R+f_R partial_r W_p+kappa_R Psi(g_R-f_R-f_R^2/R),

which is zero by construction. The fixed-domain argument of M39 extends by adding the known second incident coefficient to the variational right side. Its inverse remains smooth in epsilon, and the remainder is O(epsilon^3) in H1. The fixed enclosing-sphere far-field map is bounded into every C^m. Outgoing Dirichlet uniqueness identifies the actual two scattered coefficients with the common V and V_2, proving agreement through degree two for genuine small radial graphs.

Replacing epsilon^2 v_2 by epsilon^2(1-epsilon)v_2 changes only the third and higher incident coefficients near zero. The same degree-two construction and O(epsilon^3) difference follow. The incident formula at epsilon=1 is exactly the coefficient-one plane, but no validity of the radial shapes, exact equality, or continuation of the small-parameter construction to that endpoint follows. This does not weaken a theorem about the different, fixed linear incident path.
