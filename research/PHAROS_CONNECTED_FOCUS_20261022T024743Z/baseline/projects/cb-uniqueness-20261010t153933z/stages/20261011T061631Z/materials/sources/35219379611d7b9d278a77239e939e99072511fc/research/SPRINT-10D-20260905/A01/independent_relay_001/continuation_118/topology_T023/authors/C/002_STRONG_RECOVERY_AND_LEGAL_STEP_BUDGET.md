# Actual full-normal trial: strong recovery and one legal-step test

AUTHOR_RESEARCH, bounded author C. This develops 001 on the same attained S_b. It is a conditional estimate with an explicitly unresolved quantitative substitution, not a new state, protected interval, or principal carrying theorem.

## 1. Spaces, proof boundary and exact recovery

Set D=w partial_w, A_h={exp(-h)<|w|<exp(h)} and

    ||Phi||_(12,h)=max_(0<=j<=12) sup_closure(A_h)|D^j Phi|.

This is the ORIGINAL C095 meridian norm, with the full Phi used in the following product bound (one may bound it by ||Phi-bw||+b exp(h)). The normal inputs have the actual matched widths sigma=H-log(1/Q), H and polynomial order p=1/4. Controls use their original real Euclidean coordinates. Choose 0<xi<=1 and h+xi below the paid anchor annulus. All normal/area multipliers, both pole disks and J branches are those of the current including-c geometry.

For ANY lawful real normal pair V, let A_n(V),B_n(V) be the even Fourier coefficients of V_A/(Q sqrt J_Q),V_B/sqrt J_1. Define

    q(V)=Q[A_0(V)-B_0(V)], f_0(V)=B_0(V),
    f_n(V)=2[B_n(V)-Q^n A_n(V)]/(1-Q^(2n)),
    f_-n(V)=2[Q^n A_n(V)-Q^(2n)B_n(V)]/(1-Q^(2n)), n>=1,
    Xi(V)=D Phi f(V).

These formulas realize BOTH actual normal velocities including both means and modulus. The normal at the inner wall gets the additional q(V) sqrt J_Q term. An even real Fourier input is holomorphic in cos(theta) at each pole; the recovered real-symmetric map and old nonzero J branches preserve that removability. The two control coordinates are not substitutes for the two means.

## 2. A usable coefficient-level strong bound, including the map derivative

Put K_Phi=||Phi||_(12,h+xi) and

    p_12(n,xi)=(n+1)^12-1+xi^(-1), n>=0.

Then

    ||Xi(V)||_(12,h)
       <=K_Phi sum_(n in Z) p_12(|n|,xi)|f_n(V)| exp(h|n|).  (S1)

Proof: for derivatives through order11 the product rule uses at most twelve derivatives of Phi. For the twelfth derivative, the j=12 derivative on D Phi costs ||D^13 Phi||_h<=xi^-1 K_Phi by Cauchy's formula in the logarithmic coordinate. All other product terms on a Fourier monomial sum to ((|n|+1)^12-1)K_Phi. Since xi<=1 this upper bound also dominates every lower derivative. Absolute convergence proves (S1); it is not a same-width estimate with twelve map derivatives alone.

An explicitly comparable version of its right side is

    K_Phi {xi^-1 |B0|
      +4/(1-Q^2) sum_(n>=1) p_12(n,xi) exp(hn)
                                  [|B_n|+Q^n|A_n|]}.       (S2)

Indeed |f_n|+|f_-n|<=4[|B_n|+Q^n|A_n|]/(1-Q^2). These are physical coefficients of the actual recovered normals, not Legendre truncations of the scattering operator. Any infinite sum in (S1)/(S2) needs its complete tail bound.

For example, with old strip constants

    |A_n|<=C_A delta^-2 E_A exp[-(sigma-delta)n],
    |B_n|<=C_B delta^-2 E_B exp[-(H-delta)n],

set h=H-delta-z, z>0. The exact identity Q^n exp[-(sigma-delta)n]=exp[-(H-delta)n] supplies the tail. For j>=0 and qz=exp(-z), a fully explicit safe tail is

    sum_(n>N) n^j qz^n
      <=qz^(N+1) sum_(r=0)^j binom(j,r)(N+1)^(j-r)
                                            r!/(1-qz)^(r+1). (S3)

To prove (S3), expand (N+1+m)^j and use sum_m m^r qz^m<=r!/(1-qz)^(r+1), following from m^r<=r! binom(m+r,r). Expand p_12 in powers of n and apply (S3) through j=12. This gives a finite head plus FULL tail expression. No finite cutoff is a zero-tail assumption. The generic C095 bound C delta^-15 E remains available and can be smaller than this coefficient expression. No improved universal loss exponent is claimed.

For the definite mean trial of 001, Xi(vhat)=B0^W D Phi and q(vhat)=Q(A0^W-B0^W). Thus

    ||Xi(vhat)||_(12,h)<=K_Phi xi^-1 |B0^W|.

More importantly apply (S1) directly to Jhat=-W+vhat BEFORE any triangle estimate: f_0(Jhat)=q(Jhat)=0 and f_n(Jhat)=-f_n(W) for n!=0. Its true cost is the NONZERO-mode sum in (S1). This is the precise cancellation obtained. It does not make that sum small. The physical tangent remains

    Xi_H=Xi(h^rho/t_b)-t_b Xi(Jhat),
    q_H=q(h^rho/t_b)-t_b q(Jhat),
    chat=d_b+t_b khat.                                   (S4)

For this particular trial khat=0, q(Jhat)=0. Keeping d_b here is essential. A trial control choice does not prescribe the control drift of a corrected exact family.

## 3. Radial conversion is a separate paid operation

For a real radial wall x=R(omega)omega,

    omega.nu=[1+grad_S log R . grad_S log R]^(-1/2).

Consequently its real reciprocal is bounded by sqrt(1+||grad_S log R||_infty^2). The complex continuation uses the BILINEAR dot product and needs a branch and a nonzero R on the whole complex chart. A sufficient quantitative test is |grad_S log R . grad_S log R|<=theta<1 there; it gives an analytic square-root branch and |(omega.nu)^-1|<=sqrt(1+theta). The multiplier norm still needs the declared wider analytic domain or its algebra bound. A positive real lower bound alone is insufficient.

For the exact response the normalized radial speed is -Y_full,i/(omega.nu_i). Its error from a trial is bounded only after multiplying by that same paid reciprocal at the same output width. The meridian construction above does not divide by omega.nu and hence does not silently pay this radial cost. Returning to radial coordinates, or using rho/t as a state variable, must include it.

## 4. A definite finite physical trial, including chart acceleration

Use the trial in 001 and its recovered (Xi_H,q_H,chat). For local parameter s define, only as a TEST curve,

    Phi_s=Phi_b+s Xi_H, Q_s=Q_b+s q_H,
    t_s=t_b+s, c_s=c_b+s chat,
    I_s=(1-t_s)q0+t_s p+c_s.Q,
    U_s=I_s+P_(A_s)[-I_s|A_s], R_s=U_s|B_s.

There is no assertion R_s=0, c_s/t_s constant for a true solution, or extension of a frozen C115 predictor. It is a local actual re-solve for evaluating the chosen full-normal trial. The only entire inputs are the fixed full templates q0,p,Q1,Q2; both controls and every plane angular coefficient are retained. The source derivative is fhat=p-q0+chat.Q, and the uncentered source second derivative is zero on this TEST curve.

The boundary velocity from the meridian map generally has a tangential part. With w=Q_b exp(i theta), the inner meridian acceleration at s=0 is

    Acc_A=(2q_H/Q_b) D Xi_H
                     +(q_H/Q_b)^2 (D^2 Phi_b-D Phi_b),     (S5)

under the real/imaginary revolving embedding; Acc_B=0 in this parametrization. Formula (S5) follows by differentiating Phi_s(Q_s exp(i theta)) TWICE. Bounds for D Xi_H require the corresponding spare width. Its current-s version replaces Q_b,Phi_b,w by Q_s,Phi_s,Q_s exp(i theta). A linear update in Phi,Q is not a zero acceleration of the physical inner wall.

Writing V_i=H_i nu_i+T_i, the normal-graph acceleration is

    j_i=Acc_i.nu_i-2 T_i.grad_i H_i+II_i(T_i,T_i).          (S6)

Even the outer j_B is generally nonzero. The boundary-map Taylor error r_chart therefore contributes R_x r_chart to the physical residual. It is accounted for by (S5)/(S6) or by the exact composition in R_s; it cannot be omitted by calling Phi_s affine. A bound is ||r_chart||<=s^2 sup_path||Acc||/2 in the specified chart norm, followed by the actual R_x bound.

## 5. Complete off-zero derivative and finite remainder

At s=0 the exact anchor has R_0=0, so tangential transport vanishes there and 001 gives R'_0=-t_b e_b. Away from zero use C112's COMPLETE identities. For a fixed-base normal graph, with W=U', Z=U'',

    W=U_A[f]+P_A[-a H_A],
    Z=U_A[f2]+P_A[-a j_A-2H_A partial_nA W+curv_A a H_A^2],
    R''=M f2+L(j_A,j_B)
       +E[curv_A a H_A^2-2H_A partial_nA W]
       +2H_B partial_nB W-curv_B b H_B^2
       -H_B^2(Delta_B+1)R.                               (S7)

For the actual meridian chart instead use

    R'=W|B+b H_B+T_B^tan.grad_B R,
    R''=Z|B+2 grad W.V_B+Hess U[V_B,V_B]+grad U.Acc_B.     (S8)

The expanded Hessian in (S8) contains 2H_B[T_B^tan.grad b-II(T_B^tan,grad R)], Hess_B R[T_B^tan,T_B^tan], b II(T_B^tan,T_B^tan), and -H_B^2[curv_B b+(Delta_B+1)R], in addition to the source/normal terms. The current outer normal is

    b=partial_nB U_B[I]+DtN_B R                           (S9)

by uniqueness in the COMMON exterior of B. This retains the full off-zero DtN_B R and all its derivatives. U_B is never evaluated in its solid.

The area and normal derivatives are those of the current surfaces:

    (dS)'=(curv H+div T)dS,
    nu'=-grad H+D_T nu.

Using the genuine current field, the shell identity is integral_B Im(conj(R)b)dS=0. A projected nonlinear remainder zeta c_*+E2 gives

    |c_*|<=||btilde_new||_L1 ||E2||_C0 / |beta_new|,
    beta_new=int_Bnew Im(conj(zeta)btilde_new)dS.

On complex states use C105's PAIRED bilinear flux and its nonzero complex scalar, not an imaginary-part inequality on invented independent fields. The source terms, current normal, surface area, both low rows, and that scalar remain in every correction.

Here is an exact-expression finite remainder certificate that retains all these terms. Let r_path>0 be such that the entire complex curve above for |s|<=r_path is contained in the OLD proved complex state/chart/source domain, with actual modulus, both pole disks, full inverse/projection bounds and a fixed smaller trace space Y_h. Let M_R=sup_(|s|<=r_path)||R_s||_Yh, using the paired continuation when necessary. C105 III.5–6 proves its finiteness under these hypotheses. Then for 0<=s<=r_path/2,

    ||R_s||_Yh <= t_b s E_b + 2 M_R(s/r_path)^2,
    E_b=||e_b||_Yh.                                     (S10)

Proof: Cauchy's coefficient bound on this ACTUAL residual map bounds the n>=2 terms by M_R (s/r_path)^2/(1-s/r_path). It automatically includes (S5)–(S9), R_x r_chart and all source/mixed terms. It supplies no new-domain bound unless r_path and M_R have been proved there. A formal linearized wall residual cannot replace R_s in this argument.

One sufficient explicit choice of r_path is the minimum of each remaining complex state margin divided by twice its curve Lipschitz bound, of Q_min/(2|q_H|), and of c_width delta Q_min/(2|q_H|) for the log-modulus disk. Zero denominators remove their restrictions. The curve bounds include ||Xi_H||_(12,h+spare), ||fhat||_L in BOTH slots, and the current embedding-source compact. These are finite OLD quantities, not evaluated radii claimed here.

## 6. Cumulative nonlinear correction: no restored width

After the trial, a legitimate full projected correction uses residual norm e_0=||R_s|| at its starting width H_corr. Freeze constants C_N,C_G,C_c,c_step for the OLD uniform neighborhood, with

    e_(n+1)<=C_N delta_n^-40 e_n^2,
    ||Delta Phi_n||_(12,H_(n+1))<=C_G delta_n^-15 e_n,
    |Delta Q_n|+|Delta c_n|<=C_c e_n,
    e_n<=c_step delta_n^16,
    delta_n=delta0 2^(-n-1), H_(n+1)=H_n-8delta_n.

Define A=max(1,C_N) delta0^-40 2^80 and eta=A e_0. If eta<=1/2 then

    e_n<=A^-1 2^(-40n) eta^(2^n)<=e_0 2^(-40n),
    sum ||Delta Phi_n||<=L_G e_0,
      L_G=C_G delta0^-15 2^15/(1-2^-25),
    sum (|Delta Q_n|+|Delta c_n|)<=L_c e_0,
      L_c=C_c/(1-2^-40).                                (S11)

For the first inequality set w_n=A2^(40n)e_n and check w_(n+1)<=w_n^2. The final majorant proves the small-step hypothesis for ALL n if e_0<=c_step delta0^16 2^-16, since 2^-40n<=2^-16n. The total correction width expenditure is EXACTLY 8delta0; trial recovery and its residual evaluation spend their prior widths in addition. Require H_corr-8delta0>max_allowedQ log(1/Q)+sigma_min. No output on a smaller annulus is reused as input on the initial one.

Choose an admissible correction cap

    e_cap=min{1/(2A), c_step delta0^16 2^-16,
              m_Phi/(2L_G), m_Q/(2L_c),
              m_I/(2 C_Q L_c), other_margin_caps}.        (S12)

Here m_Phi,m_Q,m_I are remaining STRICT margins AFTER the trial, C_Q bounds the full two-source map, and the other caps below are separate. The complete physical residual class is preserved by each actual forward re-solve; no arbitrary trace is given a flux equation.

Combining (S10)–(S12), the particular trial can be certified by

    0<s<=min{r_path/2,
               e_cap/(2 t_b E_b),
               r_path sqrt(e_cap/(4 M_R))}.              (S13)

These expressions are exact conditional comparisons. A denominator that vanishes is omitted. They are not a newly instantiated state interval. At fixed requested s the first missing quantitative substitution is

    E_b <= [e_cap-2M_R(s/r_path)^2]/(t_b s),              (S14)

with positive numerator and all strict margins independently paid. This is the actionable full-defect target; it is much stronger than saying the response has a finite norm.

## 7. Geometry, source and center margin table

Let D_Phi=s||Xi_H||+L_G e_0, D_Q=s|q_H|+L_c e_0, D_c=s|chat|+L_c e_0. Use the actual source map Q and original t. Each K below is a proved embedding/derivative Lipschitz constant on the chosen OLD complex chart; it cannot be imported to a new chart without proof.

| Protection | Sufficient cumulative inequality |
|---|---|
| Two walls, radius, nesting and common shell | If D_i<=K_i(D_Phi+D_Q), require D_A+D_B<=gap_b/2 and D_A<=radius_A,b/2 |
| Reach and global embedding | Require K_C2(D_Phi+D_Q)<=m_tube/2 in an anchor tubular C2 neighborhood with its local inverse and distant-chart separation margins; a C0 gap alone does not protect reach |
| Outer channel / enclosing sphere | D_B<=clearance_outer/2, using the same complete exterior and exact outer DtN |
| Modulus and paired width | D_Q<=dist(Q_b,partial I)/2 and cumulative 8delta0 plus trial losses below the retained width; also protect the complex log-Q disk |
| Both poles, M,J branches, radial complex conversion | The full complex chart perturbation times its Lipschitz constants is less than half EACH nonzero denominator/branch margin, including any omega.nu reciprocal actually used |
| Real phase and full real inverse | K_bR state_distance<=margin_bR/2 and the whole augmented operator perturbation remains below the PAID inverse reserve, INCLUDING both Q high columns |
| Weighted constant | |beta_new-beta_b|<=|beta_b|/2, or the corresponding paired complex scalar bound; current area and normal enter this difference |
| Entire input | s||p-q0||_L+sum_j(s|chat_j|+sum_n|Delta c_n,j|)||Q_j||_L<=remaining_input_margin |
| Explicit singular seed/source navigation | D_A plus any recovered center shift stays below the clearance of the explicit U0 singularity/generating compact; only explicit U0 is evaluated along radial segments |

Centering is recovered ONCE: z'=Vol(A)^-1 int_boundaryA(y3-z)H_A dS. In particular |z'|<=C_z||H_A||, where C_z=Vol(A)^-1||y3-z||_L2(dS) times the stated pullback bound. Subtract z'e3 from BOTH embeddings and translate/phase the ENTIRE I. The source derivative gains z'(partial3-i)I_z, including every c_j Q_j,z term. The second derivative includes z''DI_z+2z'D fhat_z+(z')^2D^2 I_z. The exact uncentered quotient formula is

    z''=V^-1 int[(y3-z)j_A+(nu3+curv_A(y3-z))H_A^2]dS
                                               -2(V'/V)z'.

On centered A use x3, not x3-z. Source-norm margins after centering include these derivative costs and the translation of the full source compact. At off-zero states the translation residual has the tangential and -iR terms in C112; the zero-state translation identity does not remove them. The source is still I-p=(1-t)(q0-p)+c.Q, with the synchronized centered version after recovery. None of the bounds above sets it to zero.

## 8. Actual test result and first unpaid arrow

For the fixed mean trial, substitute the actual expressions (C3), (S1) and (S4) in (S10)–(S14). The known generic estimate is

    E_b<=||rbar||+||E a||_Mult ||Q sqrt J_Q|| |A0^W|
                         +||b||_Mult ||sqrt J_1|| |B0^W|.

It contains order-one normalized terms from the complete actual G_i/t_b^2 and W. No additional t_b or tail cancellation is obtained. The nonzero-mode strong sum of W is likewise not paid by its canceled means. The current records do not supply a source-specific evaluation satisfying (S14) for a step with a new useful margin or coverage. That is a QUANTITATIVE UNKNOWN, not a proof E_b is large or that continuation is impossible. This particular trial thus fails as an improved certificate. Its lawful construction and the scale t_b E_b are preserved for comparison with the distinct current-recovery preconditioned trial in 003.

Nearest old results: C095 an:conformal-correction, an:complex-Q, an:iteration; C105 III.5–7 and V; C110 center repair; C112 off-zero §§1–5. (S1)–(S3) are coefficient-explicit bookkeeping for the old recovery, not a new universal regularity theorem. (S10)–(S13) instantiate the old complex/iteration mechanism with the trial's ACTUAL defect. No source-specific new protected state is claimed.

Reproduction: exact Fourier recovery, product rule/Cauchy formula, twice differentiating Phi_s(Q_s e^(i theta)), actual outgoing uniqueness and shell Green identity, then the displayed scalar majorant. No floating scattering, scan, optimization, external search, service, or finite-mode scattering calculation was used.
