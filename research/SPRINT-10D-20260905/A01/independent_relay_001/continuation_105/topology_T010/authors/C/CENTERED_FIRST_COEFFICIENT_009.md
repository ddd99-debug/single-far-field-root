# AUTHOR C — uniform forward Taylor and the centered differentness witness

AUTHOR_RESEARCH. This checks the lead's proposed differentness witness and provides its complete physical domain/sign derivation. It is conditional on the actual old-local section and supplied real zero arc with the stated expansions. It requires neither a selected-root derivative nor the C104 lower-cost theorem. It supplies only the G1 temporal-differentness obligation, not a new lower-cost terminal theorem.

## 1. Precise inputs and coordinates

Use the normalized Helmholtz equation Delta+1, the exact C095 radii a,b, the coefficient-one fixed direction p=exp(ix3), and the entire source

    q0(lambda)=exp(i chi)[-i H0(a) J0-i zeta H3(a) J3],
    J_l(x)=j_l(|x|)P_l(x3/|x|), zeta=u+iv, v=1/10.

Every J_l is defined by its entire solid-mode series. The real parameters lambda(s) remain in the compact old source cylinder and tend to lambda*. The old seed physical field U0(lambda) vanishes on both spheres for EVERY lambda, so

    M0 q0(lambda)=0                                (D1)

is exact, not an asymptotic at lambda*. Here M0 f=f|b-E0(f|a), and E0 is the full outgoing propagation from radius a to b.

Suppose the actual supplied zero-control arc has t(s)=kappa s^m+O(s^(m+1)), kappa>0, m>=1, and t_s>0 for small positive s. Let its centered radial walls and its recovered source-center parameter satisfy

    rho^c(s)=t(s)V^c(s), z(s)=t(s)Z(s),
    V^c(s)->V^c(0) in C3 pair space, Z(s)->Z(0).     (D2)

For the temporal conclusion additionally require V^c(s) differentiable with bounded derivative and t/t_s=O(s). These follow from the analytic section/arc premise in RAMIFIED_PHYSICAL_BUDGET_007, not from a merely continuous selection. The variable z is the barycenter of the UNcentered inner material. The centered inner material has barycenter zero. The centered source is

    q_z(lambda;x)=exp(-iz)q0(lambda;x+z e3),
    g=(1-t)q_z+t p.                                (D3)

The map translates both old bodies by -z e3 and multiplies the translated field by exp(-iz); thus the unit plane is invariant. In particular the regular source center is at -z e3, and

    partial_z q_z|z=0=(partial_3-i)q0=:Dq0.         (D4)

The sign of zDq0 is POSITIVE. Replacing it by minus would correspond to a different coordinate transformation.

## 2. Actual Taylor operator and material-normal signs

For two small centered radial graph displacements rho=(rho_A,rho_B), define

    M_rho f=f|boundaryB_rho
             -Tr_boundaryB_rho P_(A_rho)[f|boundaryA_rho].

All outer traces are in A_rho's actual fluid, with a uniform positive separation from its material. The total solution is f+P_(A_rho)[-f|A_rho]. Only its scattered part is outgoing.

At the zero seed for q0(lambda), write

    a_lambda=partial_nuA U0(lambda)|a,
    b_lambda=partial_nuB U0(lambda)|b,

where BOTH normals point outward from their respective materials, hence radially outward on these spheres. For a real radial displacement pair h, the complete first derivative of M_rho q0 at rho=0 is

    M0'[h]q0(lambda)
       =-E0(a_lambda h_A)+b_lambda h_B=:L_lambda h. (D5)

Proof: differentiate the inner zero in a pulled-back fluid collar. The Eulerian derivative has incident derivative zero, is outgoing, and has inner trace -a_lambda h_A. Whole exterior uniqueness gives its field P_a[-a_lambda h_A], and its evaluation at the displaced outer wall adds +b_lambda h_B. This gives the minus inner / plus outer signs in(D5). These are material-normal signs; the outward normal of the shell on its inner component is opposite, and must not be inserted into(D5).

For a further independent sign check, differentiating the explicit synchronized translation of U0 yields

    L_lambda(tau_A,tau_B)=M0 Dq0(lambda),
    tau_i=e3.nu_i.                                (D6)

Indeed DU0 has incident Dq0 and inner value a_lambda tau_A, since U0=0 there. Therefore DU0 is the total solution for incident Dq0 plus the outgoing field with inner trace a_lambda tau_A. At b this gives b_lambda tau_B=M0Dq0+E0(a_lambda tau_A), precisely(D6). Equivalently uncentered first walls V^u and centered first walls V^c are related by V^u=V^c+Z tau. Both checks give the same positive center term.

## 3. Uniform remainder without differentiating lambda(s)

There is a fixed C>0 on the small old C3 geometry neighborhood and compact source cylinder such that the pulled outer trace satisfies

    M_rho q_z(lambda)
      =L_lambda rho+z M0Dq0(lambda)+R,
    ||R||_L2(S2)<=C(||rho||_C3²+|z| ||rho||_C3+z²). (D7)

Also M_rho p=M0p+O(||rho||_C3) in the same norm. The constants are uniform in lambda; no derivative of lambda is used.

Here is the domain justification. Choose fixed reference collars around r=a and r=b, an enclosing sphere R>b, and a smooth cutoff deformation of the truncated reference fluid exterior a<r<R that carries the inner boundary to A_rho and is the identity near the outer collar and r=R. Its Jacobian stays invertible in the fixed small C3 ball. The pulled variational coefficients are det(DPsi)DPsi^-1DPsi^-T and det(DPsi), with the exact full outgoing spherical DtN at R. Their first and second norm Taylor bounds and the resolvent identity give the same bounds for the actual exterior solution with the pulled entire Dirichlet input. All lambda-dependent sources and their spatial derivatives are uniformly bounded on the fixed larger entire-input compact.

Near B the physical deformation can be the identity for the forward inner problem; all such B collars remain fluid for every A_rho under consideration. Interior elliptic estimates there upgrade the variational Taylor remainder to a fixed C1 or L2 outer-trace estimate, and ordinary Taylor evaluation at the B radial graph supplies its own quadratic term. At A the derivative is defined by the pullback and its one-sided fluid trace. No nonzero-rho field is evaluated inside its moving solid, and no field is continued through an opponent's solid. Cross terms with z follow by the ordinary entire-source expansion(D4) and uniform operator continuity. The actual area/Jacobian factors are contained in the pulled variational operator; they are not frozen to flat measure.

This proves(D7) using a forward physical Taylor estimate, not a derivative of the selected roots. Because of(D1), there is NO term [M0q0(lambda(s))-M0q0(lambda*)]/t to estimate: both expressions are exactly zero. Even a poorly differentiable lambda(s) cannot spoil that cancellation.

Use the exact complete state equation M_rho g=0, substitute(D2)-(D3), and divide by t>0. Since ||rho||+|z|=O(t), (D7) yields

    (1-t)[L_(lambda(s)) V^c(s)
                 +Z(s) M0Dq0(lambda(s))]
                       +M0p+O(t)=0.                (D8)

The remainder is uniform in the whole outer L2 trace. Taking s down to zero gives

    L_(lambda*) V^c(0)+Z(0) M0Dq0(lambda*)+M0p=0.  (D9)

No lambda_t or selected-root derivative occurs in(D8)-(D9).

## 4. The complete plane forces a nonzero centered coefficient

The regular-wave identity

    partial_3 J_l=[l/(2l+1)]J_(l-1)
                        -[(l+1)/(2l+1)]J_(l+1)

follows from the spherical radial and Legendre recurrences (at l=0 only the second term occurs). Thus Dq0 involves only degrees0,1,2,3,4. Since M0 is the complete spherical diagonal map, M0Dq0 has no degree7. In fact its degrees0 and3 vanish by the exact resonances, but that additional cancellation is unnecessary here.

The coefficient-one plane mismatch has its exact degree7 coefficient

    (M0p)_7=15 i^7[j7(b)-E7 j7(a)]
           =15 i^8 phi7(b)/H7(a).                  (D10)

H7(a)!=0 by the real Wronskian. If phi7 vanished at both a and b, its real radial ODE, multiplied by phi7 and integrated, would give

    0=integral_a^b [r²(phi7')²+(56-r²)phi7²]dr>0,

since the exact seed has b²<49<56 and phi7'(a)=-a^-2. Hence phi7(b)!=0. This is an exact all-degree radial argument specialized to one necessary coefficient, not a sampled scattering residual.

If V^c(0)=0 as a pair of whole functions, (D9) would reduce to Z(0)M0Dq0+M0p=0. Its degree7 coefficient contradicts(D10). Therefore

    V^c(0) != 0.                                   (D11)

The actual walls may have infinitely many angular modes. No truncation of their equations has been made; one bounded Legendre coefficient functional detects this impossibility. This proves a differentness witness only, not a new uniform quantitative lower-cost theorem.

## 5. One fixed functional varies on the whole small interval

For t>0 differentiate the actual identity rho^c=t V^c(s(t)):

    rho_t^c=V^c(s)+(t/t_s)V_s^c(s) -> V^c(0).       (D12)

The convergence uses precisely the bounded s derivative and t/t_s=O(s), not bounded lambda_t. Let v0=V^c(0) in the real L2 wall-pair space, with v0!=0 by(D11). Define the fixed bounded REAL functional

    ell(h)=<h,v0>/||v0||.

After reducing t_* once, ell(rho_t^c)>=||v0||/2 for every 0<t<t_*. The bounded derivative gives absolute continuity through t=0, so for EVERY 0<=t0<t1<=t_*,

    ell(rho^c(t1)-rho^c(t0))
                         >=(t1-t0)||v0||/2>0.       (D13)

Consequently the centered material PAIR strictly changes along the entire selected small interval. This is independent of the positive nesting gap that already makes A(t) different from B(t) at each fixed t. The full outgoing field and equal auxiliary far fields at a fixed t are those of the supplied exact section; varying t changes the auxiliary incident, so(D13) is not an original-plane nonuniqueness theorem.

## Dependency and scope conclusion

This proof uses the exact C095 seed identity, its complete full-plane mismatch, standard radial recurrences proved in the original source, the original actual forward Taylor/variational chain, and the supplied arc/factorization premises. It does NOT use any C104 lower-cost statement, constant, or acceptance. It may replace PHYSICAL_BUDGET_003's optional C104 temporal-differentness paragraph once the relevant branch premises are established. RAMIFIED_PHYSICAL_BUDGET_007 section6 is consistent with this derivative-free-in-lambda proof.

First open arrow remains the actual legal zero-control branch/analytic-arc premise. No G2, t=1 endpoint or original CB/SC conclusion follows. Reproduction consists of the explicit domain pullback Taylor estimate, identities(D1)-(D10), and the real functional integration(D12)-(D13); no computation or service request was needed.
