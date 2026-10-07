# C006 — testing the COMPLETE phase pair with its correlated kernel

AUTHOR_RESEARCH. This is the requested bounded follow-through on B006, read FULL, for the SAME actual A001 torus U_A. It is an exact fixed-geometry source calculation. It does not assert a constructed real wall, a small residual, or a new theorem of Fredholm theory. C003/C004 remain limited filters and are not expanded.

## 1. Fixed object, true domains and complete residual

Let B be a conditional fixed smooth complete nested material with closure(A) inside B, Sigma=boundary B wholly in G_A, connected Omega=B\closure(A), and the full CB conditions. The initial thin collar stays rejected. No favorable new B is supplied here.

Use the full operators and actual source of B002/B006:

    q_B=partial_nu p-Lambda_B(p|Sigma),  M=P -> p|Sigma P,
    H=M^{-1}(D-Lambda_B)M,              Q=M^{-1}q_B.

D is the real reduced shell DtN on compatible data; phi_j is a real L2(Omega)-orthonormal basis of the ENTIRE shell Dirichlet kernel; t_j=partial_nu phi_j on Sigma; Tc=sum c_j t_j. Compatibility of g means integral_Sigma g t_j=0 for EVERY j. For real P in B006's K_p, put g=iMP. Given one complex coefficient vector c, define the COMPLETE residual

    r=Q-i H P-M^{-1}Tc.                                      (C6.1)

This single complex residual retains the coefficient correlation of B006(6.2). It cannot be replaced by two separately discarded real spans. Norms below are H^{1/2}(Sigma) for traces, H^{-1/2}(Sigma) for normal data, and ell2 for c. Multiplication by p is unitary in L2 only; its finite Sobolev multiplier norms are retained.

## 2. An auxiliary source operator on the actual A exterior

For f in H^{-1/2}(Sigma), let S_A f be the unique outgoing, continuous-trace transmission field on G_A with zero Dirichlet trace on ALL boundary A and

    (Delta+k^2) S_A f = -f delta_Sigma.                        (C6.2)

This is auxiliary source bookkeeping, not freedom to change the physical illumination. With nu pointing out of B, its normal jump is

    partial_nu(S_A f)_outside - partial_nu(S_A f)_inside = -f.

Existence and the needed cost follow directly from the already FULL-read phase059 appended fixed-A variational foundation. Choose one enclosing sphere of radius R and X=B_R\closure(A). Its full outgoing form a_k on V=H1(X) with zero inner trace is invertible; the same full outer DtN and every angular mode are used. The source functional is

    a_k(S_A f,w)=<f,trace_Sigma w>.

For the internal trace constant C_tr and inverse norm K_A,k,R of that fixed form,

    ||S_A f||_{H1(X)} <= K_A,k,R C_tr ||f||_{H^{-1/2}(Sigma)}.

This is ordinary full forward control. Constants depend on the actual A,k,R and the actual Sigma's trace geometry/gap; none is uniform over proposed walls or small by assertion. Let

    V_A,Sigma f = trace_Sigma(S_A f).

It is bounded H^{-1/2}->H^{1/2} with norm at most C_tr^2 K_A,k,R. No trace-to-shape or weak-to-C^m estimate follows.

## 3. Exact actual-source representation and exact resonant kernel

Let U_B be B's actual coefficient-one-plane response and extend it by zero into B, only as a distribution on G_A. Its normal layer on Sigma is q_B delta_Sigma: the exterior normal from the solid is nu. Therefore

    U_A - zero_extension(U_B) = S_A q_B,
    F_actual:=U_A|Sigma = V_A,Sigma q_B.                       (C6.3)

The difference is outgoing outside B and zero on boundary A. The extension is NOT a source-free field through B. Inside Omega the left side is U_A; outside B it is U_A-U_B. Both values and the actual normal-layer sign are retained.

The COMPLETE kernel of V_A,Sigma is exactly S_complex=range T. Indeed S_A(t_j) equals phi_j in Omega and zero in G_B: the extended eigenfunction has precisely the source -t_j delta_Sigma and zero A trace. Conversely, if V_A,Sigma f=0, outgoing exterior Dirichlet uniqueness gives S_A f=0 in G_B. Its inner restriction lies in the whole Dirichlet eigenspace on Omega, and the jump condition gives f=Tc. Thus

    ker V_A,Sigma = range T.                                  (C6.4)

The finite kernel is not removed by an assumed inverse. Its sources produce the complete interior shell eigenfields and no exterior radiation. The normal traces remain tied to the same coefficient vector c.

## 4. Paired residual controls the entire actual trace error

Assemble the candidate field from the compatible g=iMP and that SAME c:

    U_cand = W_g + sum c_j phi_j              in Omega,
    U_cand = p+P_B[g-p|Sigma]                 in G_B.

It is continuous across Sigma, zero on the entire A wall, and has outgoing scattered part. Its inside-minus-outside normal jump is

    (D-Lambda_B)g+Tc-q_B = -M r.

Hence its distributional Helmholtz source is +M r delta_Sigma. The difference from actual U_A is uniquely

    U_cand-U_A = -S_A(M r).

Taking the complete trace gives the exact identity

    F_actual - iMP = V_A,Sigma(M r).                           (C6.5)

Consequently

    ||M^{-1}F_actual-iP||_{H^{1/2}}
       <= C_fixed ||r||_{H^{-1/2}},                            (C6.6)

where one valid explicit cost is

    C_fixed = ||M^{-1}||_{H^{1/2}->H^{1/2}}
              C_tr^2 K_A,k,R
              ||M||_{H^{-1/2}->H^{-1/2}}.

If c_actual is the true L2 shell-kernel projection of U_A, orthogonality of each reduced W_g to the FULL kernel also gives

    ||c-c_actual||_ell2
       <= K_A,k,R C_tr ||M||_{H^{-1/2}->H^{-1/2}}
          ||r||_{H^{-1/2}}.                                   (C6.7)

The same reasoning with zero physical forcing gives a fixed-geometry stability estimate for the complete homogeneous pair, including the finite coefficients. Thus weak radiation alone does NOT imply that all strong estimates for the combined system fail. The full Cauchy relation already has the ordinary forward bound above. This agrees with the order-one principal behavior noted by M; no pseudodifferential symbol argument is needed for this exact residual identity.

## 5. Actual forcing and the remaining real-wall obstruction

Write the actual demodulated trace M^{-1}F_actual=u+i v with real u,v. For ANY real compatible P and correlated c, C6.5 gives

    u+i(v-P)=M^{-1}V_A,Sigma M r.                              (C6.8)

In particular ||u||_{H^{1/2}} <= C_fixed ||r||_{H^{-1/2}}. The actual full real component is an unavoidable residual floor for this fixed Sigma; its value has not been estimated on a complete nonrotational candidate. If a complete real wall u=0 actually exists, then the exact full pair identifies its UNIQUE remaining phase as P=v. It does not make v zero or small. With no such real wall given, ordinary complex forward solvability does not imply a real P solves the restricted pair.

For an exact complex wall P=0, C6.1 requires q_B in range T, equivalently V_A,Sigma q_B=0 by C6.3-C6.4. This is precisely the old full Cauchy inclusion. It is not newly paid by ellipticity, radiation positivity, or the commutator's symbol.

In B006's two projected equations, the discarded real and imaginary residuals may lie in the larger real span generated by Re(M^{-1}t_j) and Im(M^{-1}t_j). Unless they combine with one complex c in W=M^{-1}range T, they cannot be set to zero in C6.1. The source response V_A,Sigma M r can then remain nonzero. This is where the actual correlation6.2 matters; two separately small projected residuals do not certify the full estimate's small right-hand side.

## 6. Outcome and exact first gap

The combined pair DOES have fixed-geometry forward stability in its natural full trace/normal norms, with the whole resonant kernel retained. Its exact actual-source inverse action is the trace representation C6.3/C6.5. This bounded attempt yields no new source-specific smallness, no full phase sign, no real-wall construction, and no nonlinear geometric cost. It supplies no reason to discard a possible strong joint estimate merely because the radiation part alone is weak.

FIRST OPEN ARROW: on an actually constructed complete nonrotational real wall of this torus field, prove source-specific structure or quantitative control of v (equivalently the correlated actual source projection), sufficient to close the whole phase while paying geometry. If no real wall is constructed, that prerequisite remains part of this same arrow. No new root or inverse is postulated.

Dependencies: B002/B006 full shell decomposition and actual q_B; phase059's FULL fixed-A variational foundation for the outgoing source resolvent; whole-boundary Green/jump identities printed above. No external paper, finite angular approximation, model residual or old verifier verdict is used. Reproduce by the two piecewise field constructions, checking inside-minus-outside normals before applying the fixed-A source operator. This is an author-level boundary calculation, not a new terminal contribution or independent acceptance.
