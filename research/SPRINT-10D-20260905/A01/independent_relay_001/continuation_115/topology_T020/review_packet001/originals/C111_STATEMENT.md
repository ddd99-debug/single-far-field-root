# Actual seed transversality and a complete local physical residual correction

This statement concerns the precise C095 augmented section with its C105 common-parameter analytic realization, specified below. It does not assert a solution of the original coefficient-one-plane CB or SC problem.

## Objects and conventions

Normalize the fixed original data by y=k O^T x, Oe3=d; all formulas below use k=1 and p(y)=exp(iy3). Restore x=Oy/k at the end. Put I=[2/25,9/100], v=1/10, zeta=u+iv and

    tau0=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+tau0), b=a+2pi,
    H_l=j_l+i y_l, E_l=H_l(b)/H_l(a),
    gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2 E3).

Use unnormalized Legendre coefficients P_l(1)=1. M is the full multiplication by P3, er=diag Re E_l, ei=diag Im E_l, and

    A=alpha ei+v(alpha er M-beta M er)
      +u(alpha ei M+beta M ei)+(u^2+v^2) beta M ei M,
    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)], g0=f, g1=-if,
    r_j=gamma^-1[alpha Im g_j+u beta M Im g_j-v beta M Re g_j].

For n<32 set Dstar_n=A_(n+3,n)(0); for n>=32 set Dstar_n=A_(n+3,n)(17/200). Set T_nc=A_(n+3,c)/Dstar_n, V_j,n=(r_j)_(n+3)/Dstar_n, L=P12 A, R=P12[r0,r1] and C=LT^-1[V0,V1]-R. T^-1 is the complete real ell-infinity inverse, not a finite-section inverse. Index C and R by rows1,2 and columns1,2 corresponding to g0,g1. Define F=det C and N=R22 C12-R12 C22.

The selected old section is the actual C105 analytic map G(t,lambda), c(t,lambda), lambda=(u,chi), on a neighborhood of {0}xI xS1. G contains both centered and uncentered embeddings, modulus and actual uncentered inner barycenter z. On the real slice its strict nested analytic ball-like materials are A_G,B_G; every boundary component is retained. With q_z=e^(-iz)q0(u,chi;y+ze3) and Q_j,z defined the same way, it satisfies the complete augmented two-wall equation for

    g=(1-t)q_z+t p,  g_aug=g+sum_j c_j Q_j,z,
    q0=e^(i chi)[-i H0(a) j0-i zeta H3(a) j3 P3],
    Q_j=e^(i chi) gamma zeta j_j P_j /
        {alpha v [j_j(b)-E_j j_j(a)]}, j=1,2.

These are entire regular Helmholtz waves. The same section obeys c=t d, d(0,lambda)=C(u)(cos chi,sin chi)^T and G=G_seed+t W_G in a fixed positive-width strong geometry space X_G. Its complete proof and exact domains, including the common complex parameter neighborhood, all high/low/weighted constant rows, actual normal/area factors and outgoing reconstruction, are supplied as dependencies. No acceptance label is a premise.

## Conclusions

1. On all of I, N>108 and

       -14,655,747 < F'(u) < -4,876,522 < -4,800,000.

   Together with F(.08)>53365 and F(.09)<-41181, this gives exactly one simple root u* in the open interval. C(u*) has rank one. There are exactly two compatible phases chi_+,chi_- modulo2pi. At either lambda*=(u*,chi_*),

       B_* = D_lambda d(0,lambda*)=[C'e,CJe],
       det B_*=F'(u*),  ||B_*^-1||_2<1/10.

   Here and throughout finite parameter/core norms are Euclidean; the infinite trial uses the explicitly different ell-infinity/ell1 pairing.

2. There are r,tau>0 within the OLD SECTION domain and two actual analytic graphs lambda_+(t),lambda_-(t), 0<=t<=tau, such that for 0<t<=tau these are all zero-control states of that section over I xS1. On their local parameter balls,

       ||(D_lambda d)^-1||_2<=1/5,
       |lambda-lambda_pm(t)|_2<=|c(t,lambda)|_2/(5t).

   Any old C105 zero-control arc germ agrees with one graph after composition with its own t(s). Its original ramification parameter is not changed. A previously chosen finite S_base is not claimed to lie in the shrunken boxes. A transparent positive state is the section at t=tau/4 on either specified graph.

3. This inverse has the following complete physical meaning for precisely the SECTION-GENERATED residual class. For each actual section geometry use its whole inner-material outgoing solver P_A and define

       U_A[J]=J+P_A[-J|A],
       Gamma_j=Tr_B U_A[Q_j,z],
       R_phys=Tr_B U_A[g].

   The trace is on the entire outer wall, pulled back to a fixed sphere; B lies in A's actual fluid. There is a fixed rho>0 and fixed analytic Hilbert norm

       ||h||_Y^2=sum_l exp(2rho l)(l+1)^(-1/2)|h_l|^2

   such that Gamma is parameter analytic into L(R^2,Y), and positive finite constants a_Gamma,b_Gamma satisfy

       R_phys=-Gamma c,
       a_Gamma |c|_2<=||R_phys||_Y<=b_Gamma |c|_2.

   Y is not identified with physical unweighted L2. The width is paid by an actual separated fluid collar and the old analytic wall charts/complete forward response. It is not inferred from H1 parameter analyticity alone.

4. At fixed 0<t<=tau, replacing lambda by lambda_pm(t) is an actual finite nonlinear correction. Both full zero walls are restored with c=0 and real parameters, all modes, true center and the complete outgoing scattered field. There are finite constants, defined from the actual compact-domain derivative suprema in the proof, with E=||R_phys||_Y,

       |Delta lambda|<=K_lambda E/t,
       ||Delta G||_XG<=K_G E, |Delta z|<=K_z E,
       ||Delta g||_input<=K_I E/t,
       ||Delta w||_field<=K_w E/t.

   The field norm is on a fixed pulled-back TRUNCATED exterior with exact outer outgoing DtN, together with full enclosing-sphere Cauchy/far-field data. It is not unweighted global H1. Individual parameter/source, radius, embedding, positive gap and generating-region clearance margins are protected by the explicit inequalities in the proof. The fixed angular width is positive throughout. The corrected materials are distinct, smooth, ball-like, with connected whole boundaries and own complete exteriors; hence they belong to the selected SC and CB classes.

5. The graphs have bounded actual t-rates in those fixed geometry, source and field spaces. Their true incident derivative is

       p-q_z+(1-t)[q_z,u u'(t)+i q_z chi'(t)+z'(t)(partial3-i)q_z].

   The source center is recovered from geometry once. At full zeros the centered barycenter row is Vol(A)^-1 integral_(partial A) x3 h dS. At off-zero intermediate states one differentiates the actual finite maps and retains transport terms of R_phys; the zero-wall translation identity is not applied there unchanged.

## Exact limits of the claim

The nonlinear correction applies only to residuals generated by this complete section and its own physical response. It is not a right inverse on arbitrary Y residuals or arbitrary wall pairs. All neighborhoods remain inside OLD SECTION; no new protected t range is asserted. At t<1 the entire auxiliary illumination (1-t)q_z remains. No original-p pair, original-p near-root, general CB/SC uniqueness, or CB/SC completion is claimed. The quadratic cokernel coefficient is not asserted nonzero and is not needed for the simple-root route. Worldwide and full-corpus firstness are not asserted. Formalization: NOT_FORMALIZED.
