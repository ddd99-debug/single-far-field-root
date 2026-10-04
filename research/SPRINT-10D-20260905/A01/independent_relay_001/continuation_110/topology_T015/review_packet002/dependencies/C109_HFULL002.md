# Exact ordered map and the complete actual-source core

AUTHOR_RESEARCH; unreviewed. RH_MODE=RETHLAS_ONLY, HISTORY_AWARE. Requested gpt-6-astra / ultra; backend UNKNOWN. This is a reconstruction and a downstream gap analysis, not a new zero state or inverse theorem. All formulas below use the actual C105 state S0 at s0=s*/4 unless a separate conditional geometry is expressly specified.

## 1. State, physical field and spaces

Use the FULL C105 STATEMENT and PROOF Parts I–X, including its existing fixed-space margins. In normalized coordinates p(x)=exp(ix3), epsilon=1-t and

    q_z(x)=exp(-iz)q0(x+z e3),
    q0=exp(i chi)[-i H0(a) j0(r)-i (u+iv) H3(a) j3(r)P3(mu)],
    v=1/10, zeta=u+iv, I=epsilon q_z+t p,
    U=I+P_A[-I|A].

S0 is existentially specified by the old exact arc, not by numerical coordinates. It is positive-t and has c_sec=0, while epsilon q_z remains. Both materials are ball-like, strictly nested, and have connected complete exteriors. All original physical data are restored by x_original=O x/k, Oe3=d; k and d are not controls. Only the scattered part is outgoing.

Let E=Tr_B P_A, Mf=f_B-E f_A. This evaluates the same outgoing inner field only in its actual fluid. With material-outward normals define

    a=exp(-i chi) partial_nuA U, b=exp(-i chi) partial_nuB U,
    Rf=Re f-(u/v)Im f, Sf=Im f/v,
    b_R=Rb, b_I=Sb, m=b_I/b_R, J_b f=Sf-mRf,
    c0=v alpha/gamma,
    A_S h=c0 J_b E(a h), e_S(f)=c0 J_b M(exp(-i chi)f).

The reciprocal b_R is legal only with its complete complex-domain margin. This condition is supplied by C105 at S0. Ordinary forward solvability on other geometry does not supply it. No individual complex normal is inverted.

The real inner Hilbert space X=A_sigma^(1/4) has norm sum exp(2sigma l)(l+1)^(1/2)|h_l|^2 in normalized Y_l0. In P_l coordinates the equivalent squared polynomial weight is (l+1)^(-1/2). The outer width is EXACTLY H=sigma+log(1/Q). Reflected slots use the same geometry and coefficient reflection, not two independently prescribed physical fields.

Let N Y_l0=lY_l0 and

    K^+=Q^-N M_1^(1/2) E Q^(-1/2) M_Q^(-1/2),
    C_Q(f)=Q^-N M_f Q^N.

The geometric M_r and J_r, both polar removals, true derivative (r sqrt(J_r))^-1 partial_s and area r^2 M_r sqrt(J_r)dOmega are exactly C095's. In particular the operator for the same outgoing field is y_ss-(N+1/2)^2 y+W_Phi y=0, y=exp(s/2)sqrt(M_r)w. K^- is the coefficient-reflected companion.

## 2. Exact ordered principal expression

For real h, write a=a_R+zeta a_I with a_R=Ra, a_I=Sa. Directly inserting E's factorization into J_b gives

    Q^-N A_S = c0 sqrt(Q)/(2iv) [
      C_Q((1+m conjugate(zeta))M_1^-1/2) K^+ M_(M_Q^1/2 a)
      -C_Q((1+m zeta)M_1^-1/2) K^- M_(M_Q^1/2 a#)].            (O1)

The products are ordered. If a proved exact-width estimate yields

    K^+-=sqrt(Q)I+R^+-, R^+-:X -> A_sigma^(5/4),

then the remainder in (O1) is compact in X after the bounded actual multipliers, and its principal part is

    c0 Q [C_Q(M_1^-1/2) M_(M_Q^1/2 a_I)
              -C_Q(m M_1^-1/2) M_(M_Q^1/2 a_R)].               (O2)

This follows because the difference of the two reflected normal products is 2iv(a_I-m a_R), retaining the location of each outer multiplier. No commutation through Q^N occurs. C108's actual nonconstant-phase countersequence rules out that commutation modulo compactness.

For completeness, with W_sigma h=(exp(sigma l)(l+1)^(1/4)h_l), multiplication by mu has adjacent Jacobi entries (l+1)/sqrt((2l+1)(2l+3)) tending to 1/2. Its weighted matrix is therefore the Toeplitz matrix with symbol mu_sigma(z)=(exp(sigma)z+exp(-sigma)z^-1)/2 plus compact diagonals. Polynomial multiplication preserves this conclusion by the unilateral-shift identities; analytic multipliers with spare width follow by operator-norm Legendre approximation. Exactly

    W_sigma C_Q(f) W_sigma^-1 = W_H M_f W_H^-1.

Consequently the symbol before the high shift is

    a_sym(z)=c0 Q M_1(mu_H(z))^-1/2 M_Q(mu_sigma(z))^1/2
                [a_I(mu_sigma(z))-m(mu_H(z))a_R(mu_sigma(z))]. (O3)

The square roots are the actual geometric branches. This formula uses the actual response normals of I, not seed polynomials. In particular nonconstant m, a physical phase Gram lower bound, or invertible K do not separate the bracket in (O3) on the complex circle.

The original denominators are D_n(u)=A_seed,n+3,n(0) for n<32 and A_seed,n+3,n(u) for n>=32, then D_n(Q,u)=(Q/Qbar)^(n+1)D_n(u). At fixed geometry these are coordinates, not physical spectral eigenvalues. Put d_n=D_n/Qbar^(n+1); complete radial estimates give d_n -> d_infinity=(5v/16)(alpha Qbar^3-beta), nonzero. For f=sum f_l P_l and hat f_l=Q^-l f_l,

    N_(Q,u)f=(Q hat f_1,Q^2 hat f_2,
                  {Q^2 d_n^-1 hat f_(n+3)}_(n>=0)).           (O4)

Thus the two low rows are unchanged physical f_1,f_2. The normalized Y-coordinate shift includes sqrt((2n+7)/(2n+1)); it tends to one but is retained in the exact matrix. Let B=N_high A_S and L=P_(1,2)A_S. Then, conditional on the same compact gain and actual analytic multiplier bounds,

    W_sigma B W_sigma^-1=T_lambda+K_high,
    lambda(z)=Q^2 exp(-3sigma) z^-3 a_sym(z)/d_infinity.         (O5)

If lambda is separated from zero, its winding kappa determines index(B)=-kappa. One factors its annular logarithm into negative and nonnegative Laurent parts, with the middle shift z^kappa; finite-rank approximation of the compact remainder preserves the index. This is the C108 argument, not new solvability. At S0 the old high isomorphism supplies index zero and rules out symbol zeros by a long high-frequency packet. This does not furnish a lower bound on a newly enlarged state set.

## 3. What a successful lead lens estimate additionally implies

The lead's TWO_SIDED_LENS_ATTEMPT_001 requires a farther real level b_lens>H+2delta and legal geometry over its entire complex lens. Its DD Green kernel inverts only partial_s^2-(N+1/2)^2, not the physical resonant shell equation. If that full proof establishes K=sqrt(Q)I+compact at the SAME width, physical uniqueness supplies an individual bounded inverse of K without assuming one:

K g=0 means the actual outgoing field has zero outer trace. Exterior Dirichlet uniqueness gives zero outside B. Unique continuation in the connected exterior of A gives zero throughout it, and hence g=0. After multiplication by Q^-1/2, identity plus compact has index zero (finite-rank approximation followed by finite-dimensional linear algebra), so injectivity implies surjectivity and a bounded inverse.

This does not give a numerical bound, a uniform bound on a noncompact family, or a real shape inverse. The homogeneous real shape equation has nonzero inner trace -a h and outer trace -b k; outgoing uniqueness does not set either to zero. Applying the preceding injectivity argument to B is therefore the first invalid shortcut. The first missing estimate after C1, absent separately checked phase data, is control of the actual reflected difference (O3) and its source response, not control of K alone.

## 4. Complete source core with a possible high kernel

This is exact finite-dimensional bookkeeping derived from the full operator. It is not an assumption that B is Fredholm everywhere. At a geometry where (O5) and symbol separation establish Fredholmness, let

    K0=ker B, Z0=(ran B)^perp,
    Pi: X -> Z0, X0=K0^perp,
    G:ran B -> X0 be the inverse of B|X0,
    q(f)=N_high e_S(f), l(f)=P_(1,2)e_S(f).

All orthogonal complements are in the declared real weighted Hilbert spaces. For a genuine entire source f the full high and low equations hold exactly iff

    Pi q(f)=0,
    h=G q(f)+n, n in K0,
    L G q(f)-l(f)+L n=0.                                    (C1)

Neither high-cokernel components nor low images of new kernel vectors may be discarded. For the legal source, before barycenter recovery,

    f0=t_dot(p-q_z)+epsilon(q_z,u u_dot+i q_z chi_dot),
    c_sec=dot c_sec=0.                                      (C2)

Insert (C2) into every column of (C1). If dim K0=k0 and dim Z0=c0dim, there are c0dim+2 conditions on k0+2 unknowns n,u_dot,chi_dot for a prescribed t_dot. When index B=0 these numbers agree, but solvability still needs actual source range. When the winding changes their difference must be retained. The old two-row C_S is defined only where k0=c0dim=0; continuing it unchanged across a new kernel silently loses equations.

The equivalent late-tail elimination, only if the actual full tail T is separately invertible, is

    h_T=T^-1(e_T-A_TH h_H),
    (A_HH-A_HT T^-1 A_TH)h_H=e_H-A_HT T^-1 e_T.

The actual source columns and barycenter functional acquire the same complete feedback: ell_H-ell_T T^-1 A_TH and source term ell_T T^-1 e_T. This records all coupling and is not used as a new estimate or main mechanism.

## 5. Weighted constant, physical outer speed, and center exactly once

At a complete zero the shell Green identities against the two real components of U give

    integral_B b_R A_S h dS=integral_B b_R e_S(f)dS=0.

These use the actual area dS=M_1 sqrt(J_1)dOmega and the inner normal source; a real normal velocity gives zero skew product with its own normal. After all high rows vanish the remaining residue is C0+C1 P1,S+C2 P2,S, so, when the actual integral denominator is nonzero,

    C0=-omega1 C1-omega2 C2,
    omegaj=integral_B b_R Pj,S dS / integral_B b_R dS.          (C3)

The two low conditions therefore imply the whole phase equation. Outside S0's old margin the denominator must be checked anew; the forward theorem does not supply it. Recover the real outer normal by

    k=-R[M(exp(-i chi)f)-E(a h)]/b_R.                         (C4)

It is the actual full equation, not a separate arbitrary outer velocity.

With true inner barycenter z,

    ell(h)=Vol(A)^-1 integral_Awall (x3-z) h dS,
    tau_i=e3 dot nu_i, ell(tau_A)=1.

For any solution of (C1)–(C2), set s=ell(h), X_A=h-s tau_A and X_B=k-s tau_B. The exact translation identity is

    L_phys(tau_A,tau_B)=M(DI), D=partial3-i,
    A_S tau_A=-e_S(DI), DI=epsilon Dq_z.                     (C5)

Thus the centered source is f_true=f0+s DI, and L_phys(X_A,X_B)+M f_true=0. The source center is recovered, not added as a legal third control. Even at a high kernel, Pi q(DI)=0. If P_K=I-GB is the kernel projection, Gq(DI)=-tau_A+P_K tau_A. Its apparent low core is L P_K tau_A and is canceled by shifting the kernel coordinate. Equivalently n'=n+s P_K tau_A reduces back to (C1), and ell(X_A)=0 fixes s=ell(Gq(f0)+n'). This proves the center cancellation without assuming a unique high solve.

The Eulerian outgoing derivative is exactly

    dot w=P_A[-f_true|A-partial_nuA U X_A].                  (C6)

Its fixed-sphere Cauchy data use the entire outgoing solution; the total derivative f_true+dot w is not outgoing. On any enclosing sphere the total field satisfies (partial_r-Lambda_out)U=(partial_r-Lambda_out)I, including the complete incident load and every mode.

## 6. Q-dot and actual meridian reconstruction

For the complete pre-centering speeds h,k set g_A=h/(Q sqrt(J_Q)), g_B=k/sqrt(J_1) and write their even Laurent coefficients A_n,B_n. Then

    Q_dot=Q(A_0-B_0), f_0=B_0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi(w)=w Phi'(w) sum_(n in Z) f_n w^n.                    (G1)

The inner embedding rate includes Phi'(Q exp(+-i theta))Q_dot exp(+-i theta). The two means determine Q_dot; it is not an incidence Q_j rate. Center by subtracting s from Xi; this gives the centered velocities while retaining the same Q_dot. The nonzero residual's outer transport term Im(f)partial_theta F must remain in an actual nonlinear step. It vanishes in the first derivative at the exact state, not in later iterates.

The old Laurent estimate has analytic width losses: ||Xi||_(12,H-3eta)<=C eta^-15 ||forcing|| and the complete old residual bound is C eta^-40 ||forcing||^2, with both controls present in that proof. These exact estimates cannot be transplanted as a zero-control nonlinear inverse merely because the forward collar now has a new bound.

## 7. Actual test at S0 and the first unsupported implication

At S0, B is the old isomorphism, K_Q=[C_S(Q1,z),C_S(Q2,z)] is the old augmented response, and the differentiated old section yields

    r=C_S(p-q_z)=-t K_Q d_t,
    A_lambda=[C_S(epsilon q_z,u),C_S(epsilon i q_z)]
                =-t K_Q D_lambda d,
    d=c_sec/t.                                               (S1)

The old actual arc gives r t_s+A_lambda lambda_s=0, with no simple-root inference. At s0=s*/4 it witnesses exact full source-relative range; it does not show A_lambda invertible. The old ramified bound |lambda_t|<=2L s0^(1-m)/(m kappa) is inherited, not an increment.

A new forward estimate can replace the forward smallness use in (O1), provided its stronger geometric and physical-forward hypotheses are met. It does not change (S1) into a new estimate on D_lambda d, nor does it bound the generalized G and the enlarged core (C1) at other states. There is currently no demonstrated zero-control correction/range beyond old SECTION in this lane. No physical obstruction to its existence is inferred from that lack of evidence.

First open arrow, under the successful lens premise and the actual normal/projection margins: obtain a controlled real solution of the FULL ordered source equation (C1)–(C2), with its nonlinear residual loads, on a genuinely enlarged legal region. Symbol separation may be its first sub-obligation; it is not assumed in the region definition.

## Dependencies and reproduction

Bindings are in SOURCE_VALIDATION.json. C108 H originals including the failed seed draft, repair and BYTE_ACCOUNT were read in full and remain AUTHOR_RESEARCH. C095 analytic_foundations and infinite_inverse were read in full. C105 PROOF Parts I–X and main theorem were read in full; the embedded certificate body is not replayed. Four specified C102 originals were read in full. No historical verdict is a premise.

Reproduce (O1) by inserting the exact gauge factors; (O3)–(O5) by the Jacobi coefficient limit with the actual row shift; (C1) by solving on the range complement; (C3) by actual shell Green; (C5) by differentiating the synchronized translation; (G1) by checking its two real Laurent boundary values including the means. No new numerical computation is involved.
