# Actual off-zero residual, source, centering, and weighted constant

This is an AUTHOR calculation on the same S0 as NONLINEAR_CLOSURE_TEST_001. It is not a new augmented section, a reviewer report, or a verification-service verdict. All identities are for actual differentiable smooth physical families; analytic norm bounds require the specified spare widths. The original fixed k,d are normalized only by y=k O^T x, Oe3=d. Below k=1.

## 1. Full physical definitions and first two derivatives

Let I be the entire actual incident, possibly augmented by the two real controls. For A strictly inside B set

    U=I+P_A[-I|A], R=U|B, a=partial_nA U, b=partial_nB U,
    E=Tr_B P_A, M f=Tr_B(f+P_A[-f|A]),
    L(h_A,h_B)=-E(a h_A)+b h_B.

P_A is the unique outgoing exterior Dirichlet solver on the complete exterior of A. B and the shell B\A are in that actual A-fluid. Each field is used only on its own declared fluid domain. At a fixed enclosing sphere the total field satisfies

    (partial_r-Lambda_out)U=(partial_r-Lambda_out)I.

Every eigenvalue of Lambda_out and every angular coefficient is retained. For moving walls one pulls the actual exterior to a fixed truncated domain, equal to the identity near that sphere. Differentiating its bounded variational inverse, then subtracting the material transport, gives the Eulerian field derivatives used below. The full local justification is C095 analytic_foundations an:variational/an:projected-correction and C105 Parts III--V, read at full used scopes.

For fixed-base normal graphs with first velocities h_i and second accelerations j_i, and f=I', f2=I'', differentiating U_s(X_A(s))=0 gives

    W=U_A[f]+P_A[-a h_A],
    Z=U_A[f2]+P_A[-a j_A-2h_A partial_nA W+H_A a h_A^2].       (1)

Here H=div_surface n, positive for an outward-oriented sphere. The boundary Helmholtz decomposition is

    partial_nn U+H partial_n U+Delta_surface(U|surface)+U|surface=0.

It proves (1) on A, whose whole trace is zero. Evaluating the same actual W,Z on B yields

    R'=M f+L(h_A,h_B),
    R''=M f2+L(j_A,j_B)+E[H_A a h_A^2-2h_A partial_nA W]
          +2h_B partial_nB W-H_B b h_B^2-h_B^2(Delta_B+1)R.   (2)

This is the complete second wall forcing, not a second normal displacement formula with the PDE omitted. The last term survives off-zero. The mixed source/shape terms occur in W and f2, including the derivatives of all control incidences.

For a true path the finite remainder is the integral of the current second derivative, not the base-state expression with coefficients frozen:

    R(1)=R(0)+R'(0)+integral_0^1(1-s)R''(s)ds.               (3)

Formula (3) is meaningful in a common smaller analytic space only after bounding the entire path in that space.

## 2. Tangential transport and both actual forward problems

For an arbitrary parametrization with boundary velocity V=h n+T and acceleration A_vec, the coordinate-free exact formula is

    R'=W|B+b h+T.grad_B R,
    R''=Z|B+2 grad W.V+Hess U[V,V]+grad U.A_vec.             (4)

Writing II(V,V)=D_V n.V, its expanded second formula is

    Z|B+2h partial_n W+2T.grad_B(W|B)
    -h^2[H b+(Delta_B+1)R]
    +2h[T.grad_B b-II(T,grad_B R)]
    +Hess_B R[T,T]+b II(T,T)
    +b(A_vec.n)+grad_B R.(A_vec)_T.                        (5)

Indeed Hess U(n,T)=T(b)-II(T,grad_B R) and Hess U(T,T)=Hess_B R(T,T)+b II(T,T), which follow by differentiating grad U=b n+grad_B R. Equations (4)--(5) include the real chart transport; replacing them by (2) requires an actual normal-graph reparametrization and its changed j_i.

Let U_B[I]=I+P_B[-I|B] be the independent complete B-forward solution. On the complete exterior of B, exterior uniqueness gives

    U_A[I]-U_B[I]=P_B[R],
    b=partial_nB U_B[I]+T_B R.                            (6)

T_B is the physical outward-normal DtN, not its area-weighted version. Thus off-zero one cannot use B's zero-wall normal in the A-field shape equation: the missing full response is T_B R. Differentiating (6) also differentiates T_B, R, the pullback, and both forward solves. These are not bounded by the two-dimensional control Jacobian. Equation (6) uses only the common exterior; it never evaluates U_B in B.

## 3. Entire source and real controls, with the original t

Set D=partial_3-i and q=q_z(u,chi). Along the physical path,

    q'=q_u u'+i q chi'+Dq z',
    q''=q_u u''+i q chi''+Dq z''
          +2i q_u u'chi'+2Dq_u u'z'+2i Dq chi'z'
          -q(chi')^2+D^2q(z')^2.                         (7)

There is no q_uu term: this particular C095 q is affine in u. For g=(1-t)q+t p,

    g'=(p-q)t'+(1-t)q',
    g''=(p-q)t''-2t'q'+(1-t)q''.                        (8)

For I=g+sum c_j Q_j,z use in (1)--(5)

    f=g'+sum(c_j' Q_j,z+c_j Q_j,z'),
    f2=g''+sum(c_j'' Q_j,z+2c_j' Q_j,z'+c_j Q_j,z'').     (9)

The same D, u and chi derivative rules give Q_j,z' and Q_j,z''. Their actual regular entire formulas and nonzero radial denominators are the ones in the C111 statement/collar, without replacement loads. At off-zero c, the c_j Q_j,z' and c_j Q_j,z'' terms cannot be discarded. Neither u nor chi is a fixed-source correction parameter: changing them changes the physical entire incidence. At t<1, (1-t)q persists.

If a new completed section were proved, its normalization would be d_j=c_j/t. On t>=t0/2 this divides by the original positive t. It supplies no identity c_j(t0,lambda)=0 for all lambda and no replacement denominator t-t0. For its actual residual R=-t Gamma d, at fixed t,

    D_lambda R=-t[Gamma D_lambda d+(D_lambda Gamma)d],
    D_lambda^2 R[v,v]=-t[Gamma D_lambda^2 d[v,v]
                      +2(D_lambda Gamma[v])D_lambda d[v]
                      +(D_lambda^2 Gamma[v,v])d].         (10)

These identities hold only after that section exists; (2)--(5) do not imply the two-column factorization.

## 4. True center at off-zero states

The uncentered inner material has z=integral_Ahat y3/Vol(Ahat). With uncentered normal graph velocity eta and acceleration jhat,

    z'=V^-1 integral_(boundary Ahat)(y3-z)eta dS,
    z''=V^-1 integral[(y3-z)jhat+(nu3+H(y3-z))eta^2]dS
          -2(V'/V)z', V'=integral eta dS.                 (11)

This is the quotient derivative of the moment and volume, hence includes the quotient cross term. It recovers the center once. On the CURRENT centered A the first moment functional is instead

    ell_c(h)=V^-1 integral_A_boundary x3 h dS.

It is not integral(x3-z)h/V. A centered normal-graph path obeys

    integral[x3 j+(nu3+H x3)h^2]dS=0.                    (12)

For translation of the uncentered graph, put tau=nu3, T=e3-tau n. With h=eta-z'tau its centered normal-graph acceleration is

    j=jhat-z''tau+2z'T.grad eta-(z')^2 II(T,T).           (13)

Equations (11)--(13) are the complete frame repair; their proof is supplied in CENTER_FRAME_MATH_REPAIR_007, read in full. The actual field transformation is U(x)=exp(-iz)Uhat(x+z e3); its first and second derivatives also produce z'DU, z''DU, 2z'DUhat' and (z')^2D^2U. They are exactly the source terms in (7)--(9), not an additional free control.

Off-zero the correct translation identity is

    L(tau_A,tau_B)=M(DI)-T_B^tan.grad_B R+iR,             (14)

where T_B^tan=e3-(e3.nu_B)nu_B, unrelated to the DtN T_B in (6). To prove it, D U has inner trace a tau_A and outer trace b tau_B+T_B^tan.grad R-iR. Its outgoing remainder is D of the actual outgoing remainder, so D U=U_A[DI]+P_A[a tau_A]. Taking the B trace proves (14).

Consequently replacing precentered normal velocities h by h-s tau and f by f+sDI changes the NORMAL-ONLY residual derivative by s(T_B^tan.grad R-iR). The actual translated parametrization also has tangential velocity -s T_B^tan, leaving the correct total phase derivative -isR. At a full zero these terms vanish; at intermediate residuals they must be paid. This is why the full-zero translation identity cannot be reused unchanged.

## 5. Exact physical residual class and nonlinear weighted constant

Every actual inner-solved field, whether R=0 or not, satisfies

    integral_B Im(conjugate(R)b)dS=0.                   (15)

Proof: integrate conjugate(U)(Delta+1)U on B\A. Its real volume terms have zero imaginary part, and its entire inner boundary term is zero because U|A=0. This uses the actual shell, actual normals, and actual area, not a prescribed pair of Cauchy traces.

Use phase-normalized F=e^-i chi R and btilde=e^-i chi b; zeta=u+i/10. Define the actual weighted coefficient

    beta(S)=integral_B Im(conjugate(zeta)btilde)dS.       (16)

If a projected real correction and actual re-solve produce

    F_new=zeta_new c_*+E2, c_* real,

then (15) gives, exactly,

    c_* beta(S_new)=-integral_Bnew Im(conjugate(E2)btilde_new)dS,
    |c_*|<= ||btilde_new||_L1 ||E2||_C0 / |beta(S_new)|. (17)

Thus the correct closed class is the set of actual full Helmholtz responses obeying (15), together with a paid nonzero (16), not the two-column span. The C095 proof obtains E2 by a FULL real projected inverse and the actual conformal update. Its corresponding nonlinear argument is already present in an:projected-correction, an:complex-Q and C105 III.6; it is not a new C112 chart theorem.

Here is a useful exact rate check on the prospective flux budget. For a differentiable actual family with boundary velocity h n+T, write W=U' and retain u',chi'. Differentiating the normal and area gives

    bdot=partial_n W+h[-H b-(Delta_B+1)R]
                       +T.grad b-grad h.grad R,
    (dS)dot=(Hh+div T)dS.

In the derivative of (16), the H terms cancel, the tangential terms form an integrated surface divergence, and integration by parts cancels h Delta_B R with grad h.grad R. Therefore

    beta'=integral_B Im{e^-i chi[
           conjugate(zeta)(partial_n W-h R)
                    +(u'-i chi' conjugate(zeta))b]}dS.  (18)

This exact identity exposes the full-field and source rates that a beta lower bound must pay. It is not an inverse estimate. In original units the hR term is k^2 hR. A sufficient finite protection test is integral|beta'|<|beta(S0)|/2; a bound for the actual W in (18) must be supplied.

## 6. Classification

The actual physical residual class is preserved by full physical re-solves. Its weighted scalar can be controlled by (17) if the projected correction and uniform bounds are already proved. At the same S0 these facts are inherited within the exact old neighborhood. Neither this derivation nor the C109 pure complex transfer gives a new full real projected inverse, a new source/control elimination, or coverage beyond OLD SECTION. The first unsupported arrow is the quantitatively bounded full real augmented solve on the proposed new protected domain, for the actual physical residuals in (2)--(5).

Reproduction: differentiate the exact inner zero trace; use the boundary Helmholtz decomposition; apply the same outgoing uniqueness to identify W,Z and (6); differentiate the finite centered map; integrate the actual shell Green identity. No finite angular experiment, service call, or numerical solver is needed or performed.
