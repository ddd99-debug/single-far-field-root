# A003 — stable actual field trial and the complete correlated defect test

AUTHOR_RESEARCH. This finishes A002's source-specific test rather than adding preconditioner iterations. The anchor, physical fields, two real controls and matched analytic spaces are unchanged. No new state or interval is asserted.

## 1. Explicit physical leading field, with no large separate t^-2 estimates

Let V=p-q0+d_b.Q=P_b-q0, t=t_b, U0=q0+s0, u_i=U0|i and Dcal=(U-U0)/t. Put Zvec_i=(rho_i/t)omega=H_i nu_i+Tbar_i, j_i=J_i/t^2 and rbar_i=r_i/t^2. Here rbar_i is an INDIVIDUAL wall endpoint remainder; the shared reduced trace is still rbar=R_red/t^2.

The SAME actual A exterior gives

    Dcal=U_A[V]-P_A[u_A/t],
    rbar_i=Zvec_i.grad Dcal+j_i,
    F=E rbar_A-rbar_B.                                (A3.1)

The source V has the original full plane and BOTH d_b,j Q_j. No P_t=p+[c_b+(1-t)c'_b].Q is substituted. The singularity of U0 remains inside A; unknown fields are not continued into a solid. At either own exterior, exterior uniqueness gives

    Dcal|i=-u_i/t,
    partial_n Dcal=N_i V-Lambda_i(u_i/t),
    grad_Gamma Dcal=-grad_Gamma(u_i/t).                 (A3.2)

Therefore the exact source-specific endpoint load is

    rbar_i=H_i N_i V-H_i Lambda_i(u_i/t)
                         -Tbar_i.grad_Gamma(u_i/t)+j_i. (A3.3)

Every Lambda here is the full complex outgoing own-exterior DtN, including its imaginary part. The two nonzero split-source tangential traces remain. These formulas independently reconstruct the stable endpoint version of C117 A009 without its artificial separated (1-t)^-1 terms.

Let (z,kappa) be A002's explicit seed-action trial, with its current outer recovery and whole defect e=F+Lz-Gamma kappa. The corresponding fixed-label PHYSICAL trial rates and field are

    Hhat_i=H_i-t z_i,
    chat=d_b+t kappa,
    fhat=V+t kappa.Q,
    Uhat_t=U_A[fhat]+P_A[-a Hhat_A].                    (A3.4)

This is a lawful explicit field expression and real shape/control vector at the actual anchor. It uses the actual outgoing solver, not a sphere or a truncated scattering system. By u_A/t=a H_A-t rbar_A,

    Uhat_t=Dcal+t Vcorr,
    Vcorr=U_A[kappa.Q]+P_A[a z_A-rbar_A].               (A3.5)

This is the known physical leading comparison response requested for A: Dcal is a difference of two known fields at this attained state, with the explicit stable forward representation (A3.1); Vcorr is one fully specified correction driven by the nonlocal seed-action trial. It is not the unknown exact derivative renamed. All outgoing and incident parts are specified.

On A, Uhat_t=-a Hhat_A exactly. On B,

    Uhat_t|B+b Hhat_B
      =t[rbar_B+Gamma kappa+E(a z_A-rbar_A)-b z_B]
      =-t e.                                         (A3.6)

This independently checks lead002's sign using a stable full-field decomposition. Only Uhat_t-fhat is outgoing, with the full incident forcing relation on the enclosing sphere. In particular a small e gives a small first residual -t e; it does NOT give e^2.

For normal derivatives of this actual trial field the complete formulas are

    partial_nA Uhat_t=N_A fhat-Lambda_A(a Hhat_A),
    partial_nB Uhat_t=N_B fhat-Lambda_B(b Hhat_B)-t Lambda_B e,
    grad_B(Uhat_t|B)=-grad_B(b Hhat_B)-t grad_B e.        (A3.7)

The B formulas use its OWN exterior solution with its actual nonzero trace -b Hhat_B-t e. They demonstrate precisely the full imaginary-DtN and tangential error terms that a false zero-wall substitution would drop. An off-zero nonlinear candidate path additionally changes the base value/normal, both transports, actual areas and source, as in C112; (A3.7) is not a substitute for that path calculation.

## 2. The attempted genuinely correlated estimate

Define the actual boundary differences before norms:

    dA=rbar_A-a z_A,   dB=rbar_B-b z_B,
    e=E dA-dB-Gamma kappa.                             (A3.8)

Equations (A3.3), (A3.5), (A3.8) retain the correlations between the source V, both wall displacements, the full scattered field, seed Hessian and both control returns. Bounding dA or dB after declaring a real local division would recreate the lead's failed phase trial, so that substitution is not made.

The complete reduced defect is exactly A002(A2.6), with both high columns V_b kappa and both current low rows. Thus a potentially useful, as yet unevaluated correlated quantity is

    chi_b=||f_b-mathcalT_b mathcalT_0^-1 f_b||,
    f_b=Red_b[E(Zvec_A.grad Dcal+j_A)
                      -(Zvec_B.grad Dcal+j_B)].         (A3.9)

This displayed quantity is the actual full vector, not an operator norm on arbitrary data. Its weighted constant is the FULL high-plus-low restoration in A002(A2.7). No termwise Green compatibility is asserted.

I tried to bound (A3.9) from the source representation (A3.1)--(A3.3) before applying a general perturbation norm. The surviving products are current transfer/normal/projector differences applied to z_A, together with BOTH deformed source columns times kappa. The finite support of q0 and Q_j does not make these products finite: Dcal includes the plane and the actual inner datum u_A/t, and z_A is the full seed inverse of that entire current data vector. Tangential terms and Lambda^im remain inside them. No identity from N_i I=a_i cancels these complete terms; that identity yields precisely the endpoint F already used.

What the read proofs actually supply is ONLY the whole U1 bound on these normalized differences. This is a failure to obtain a sharper correlated bound, not proof that chi_b is large or that additional cancellation is impossible.

## 3. Complete available old-local bound and exact cost comparison

Fix strong input widths with positive spare margin, at least the A^(17/4) inputs used in the actual conormal proof. Use the same matched output widths sigma,H and exponent1/4 as A002. Products below are bounded at higher polynomial order before inclusion in the weak space; no product theorem at exponent1/4 is assumed.

Let Z_A,Z_B be actual strong chart bounds for rho_A/t,rho_B/t, including normal/tangent pullbacks. Let V_*=||p-q0+d_b.Q|| on the fixed entire source compact. The old full forward estimates, retaining the correlation as long as available, yield

    ||grad Dcal|A|| <= C_f(Z_A+V_*),
    ||grad Dcal|B|| <= C_f(Z_A+V_*),
    ||j_i|| <= C_Hess Z_i^2.

The first two bounds follow from (A3.1) and the explicit U0 trace bound ||u_A/t||<=C Z_A, with complete differentiated Green kernels and true normal factors. They do not require a new inverse. Consequently

    ||F||_(H,1/4) <= B_F,
    B_F=C_R[Z_A^2+Z_B^2+Z_A Z_B+(Z_A+Z_B)V_*].          (A3.10)

This is C117 lead002's bound. V_* may be bounded by its actual exact entire norm or by C_source(1+|d_b|), with both controls retained. Neither (1-t)^-1 nor a t^-2 bound on q0 is present.

Let C_g be the current complete reduced-forcing norm, M0 the paid seed HILBERT inverse norm, and theta_b=M0 C_op eps_b<1 on the whole old domain. Equations (A2.6), (A3.9)--(A3.10) give

    ||f_b||<=C_g B_F,
    ||(z_A,kappa)||<=M0 C_g B_F,
    chi_b<=C_op eps_b M0 C_g B_F,
    ||e||<=C_rest,b chi_b.                             (A3.11)

Here eps_b includes the actual strong geometry/modulus and paired-source changes, with I_b-q0=t V. Old selected-section analyticity gives eps_b=O(t_b), but with old constants only. This yields an O(t_b) relative reduced error at the attained anchor. It is not a newly evaluated error coefficient.

For the exact reduced response x_b=mathcalT_b^-1 f_b,

    x_b=(z_A,kappa)+mathcalT_b^-1 d_b,
    ||x_b||<=M0 C_g B_F + [M0/(1-theta_b)]chi_b
             <=[M0/(1-theta_b)]C_g B_F.                (A3.12)

The final scalar identity is 1+theta/(1-theta)=1/(1-theta). It is EXACTLY the old full perturbation majorant. The full current outer recovery is the same bounded affine map of F and x_b for either calculation; the same strong meridian recovery and center map then act on both. Thus this generic estimate adds no useful full response budget over the strongest old C117 endpoint estimate, even though it is better organized than taking ||W|| and ||X(rbar)|| separately.

No additional Neumann/Richardson iterations were run. They would not supply the missing source-specific inequality. A finite partial ell-infinity seed series cannot be given a weighted/strong tail bound by reusing .288140 without the independent weighted analysis.

## 4. Explicit comparison with the other current trials

Lead004's comparison is correct in the SAME plus-control reduced convention. With w=(W_A,0), f_F=f_r-mathcalT_b w and

    mathcalT_0^-1 f_F-[-w+mathcalT_0^-1 f_r]
      =mathcalT_0^-1(mathcalT_0-mathcalT_b)w.

This includes both low rows and does not identify the trials. It provides no favorable bound beyond U1. Current outer recovery fixes their outer difference; neither outer normal is free.

The explicit linear trial in owner_actual_linear_trial_002 and lead003 is also lawful at the full zero. Set D_i=H_i Lambda_i^re H_i+Tbar_i.grad H_i. Its known vector is (-D,0), and e_linear=F-LD. The actual source identity a_i-N_iP_b=-(1-t)N_iV removes the separate denominator but not the mixed source term in (A3.10). Its possible gain requires ||D||_strong+M_strong||F-LD|| to beat the same direct endpoint budget. No such correlated inequality was derived here. At off-zero B, Lambda_B R and the changed endpoint value/transport all survive.

## First unpaid arrow

An actual correlated upper bound for (A3.9), or (A3.8), together with the directly reconstructed trial's strong cost, strictly useful in the full physical step budget. The available bound is U1 O(eps_b) and recovers old coverage. No genuinely different completed estimate surviving this comparison was found in this bounded author lane. The existence of such an estimate is UNKNOWN, not refuted.
