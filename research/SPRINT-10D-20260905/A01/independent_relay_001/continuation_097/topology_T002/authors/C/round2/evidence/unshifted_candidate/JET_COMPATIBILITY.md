# Exact curved-face compatibility at every leading order

This calculation is a necessary condition on actual same-data fields. It is not a finite angular truncation, an approximate scattering computation, or a sufficient local-to-global construction. Its use in a complete scoped exclusion is in PROOF.md.

## Geometry and actual one-sided jets

Use the revised family

    rho±(omega)=a[1±omega1+(1/2)omega1^2+tau*omega1^2*omega2*omega3].

Choose e1 perpendicular to the frozen d and e3=d. Let x1=aX, sqrt(x2^2+x3^2)=a(1+T), and (x2,x3)=a(1+T)(cos psi,sin psi). Reflection is X->-X, leaving T,psi fixed. The crossing circle is X=T=0. Write

    b(psi)=tau*cos(psi)*sin(psi), v=b'=tau*cos(2psi), lambda=(ka)^2.

Thus b''=-4b and v^2=tau^2-4b^2. Parameterizing the plus wall by w=omega1 gives exact identities

    r/a=1+w+(1/2+b)w^2-bw^4,
    X=w+w^2+(1/2+b)w^3-bw^5,
    1+T=(1+w+(1/2+b)w^2-bw^4)*sqrt(1-w^2).

The implicit derivative dX/dw at w=0 is1. Its exact Taylor inverse gives T=g(X,psi), with

    g=X+(b-1)X^2+(1-3b)X^3
       +(-11/8+15b/2-2b^2)X^4
       +(15/8-35b/2+15b^2)X^5+O(X^6).

The remainder is smooth uniformly along the compact circle for each fixed finite tau. All computations below use only the corresponding finite jets of the exact wall.

Actual U=U+ obeys on its own physical side

    U_XX+U_TT+(1+T)^(-1)U_T+(1+T)^(-2)U_psipsi+lambda*U=0.

Set W=sqrt(1+T)*U, purely as a change of dependent variable in the physical collar. Then

    Delta_XT W + [lambda+(1+T)^(-2)(partial_psi^2+1/4)]W=0.       (J1)

Equal full farfields and reflection covariance make every seam jet even in X. Smooth own-wall jets define smooth periodic coefficient functions of psi. No physical PDE extension through material is assumed. Each coefficient identity follows from actual one-sided PDE derivatives and limits; polynomial identities then hold in the formal variables.

Let N be the least total transverse degree whose coefficient function is not identically zero on the whole circle. Such an N exists by the pinned C033 finite-boundary-order lemma: if all transverse coefficient functions vanished, all their psi derivatives would vanish and the full boundary jet would be flat. All lower transverse coefficients, and hence their psi derivatives, vanish identically. The leading part is consequently harmonic in X,T by (J1), even in X, and zero on the tangent line T=X. Therefore

    N=2 modulo4, N>=2,
    W_N=A(psi)*H_N(T,X), H_m(T,X)=Re(T+iX)^m,

where A is a nonzero smooth complex periodic function. No fixed upper bound on N is used.

## Exact recurrence through the first resonant degree

Put R2=T^2+X^2 and D=partial_psi^2+1/4. A basis for each even homogeneous polynomial is R2^s H_m with 2s+m equal to its degree. The elementary identities are

    Delta_XT(R2^(s+1)H_m)=4(s+1)(m+s+1) R2^s H_m,
    T*H_m=(H_(m+1)+R2*H_(m-1))/2, m>=1,
    T*H_0=H_1.

These supply a particular inverse I of Delta by sending R2^s H_m to R2^(s+1)H_m/[4(s+1)(m+s+1)]. Harmonic parts are kept as free coefficients, not deleted. For j=1,2,3,4 form

    Q_(N+j)=I[-lambda*W_(N+j-2)
      -sum_(h=N)^(N+j-2) (-1)^(N+j-2-h)(N+j-1-h)
                         T^(N+j-2-h)*D W_h],                 (J2)

with missing lower-index terms zero. Set W_(N+j)=Q_(N+j)+B_j(psi)H_(N+j). The coefficient of X^(N+j) in the full wall identity W(X,g(X,psi),psi)=0 determines B_j for j=1,2,3. For j=4, H_(N+4)(1,1)=0, so B_4 cannot alter that compatibility condition.

This is the entire calculation; no coefficient of a true eigenfunction, radiation mode, or angular tail is assumed zero. The coefficient B_4 is a retained free higher-order harmonic jet. It cannot repair a failed condition at its own resonant order.

For convenient exact evaluation let h=H_(N-1)(1,1), which is nonzero for N=2 mod4. The ratios H_(N+s)(1,1)/h for s=-4,-3,-2,-1,0,1,2,3,4 are

    0, 1/2, 1, 1, 0, -2, -4, -4, 0.

Wall substitution is finite: use the displayed four coefficients of g/X-1, expand H_m(1+z,1)/h as sum_q binomial(m,q)[H_(m-q)(1,1)/h]z^q, and multiply by (2+2z+z^2)^s for R2^s. Only powers q<=4 are needed. Equations(J1)-(J2) therefore give a direct reproducible finite algebraic derivation for arbitrary N, without bounding the physical value of N.

## Resulting exact necessary differential equation

Let M=(N+1)(N+3) and put

    a0(psi)=b(1+2b), c(psi)=1-b+2b^2,
    V_N=-M/8+(8N+9)b/4+(N^2/2+10N+10)b^2
                     -5M b^3-2M b^4+(N^2-1)v^2/2.

The coefficient of X^(N+4) in the wall identity, divided by h, is exactly

    N/[(N+1)(N+3)] * L_N A,
    L_N A=a0*A''-(N+1)*a0'*A'+[lambda*c+V_N]*A.             (J3)

Hence every actual same-data field gives L_N A=0 on the entire crossing circle for some N=2 mod4 and nonzero smooth periodic A. The prime denotes the actual psi derivative, not a fictitious independent angular control.

## Exact computation certificate and why it covers every N

edge_compatibility.js first derives the same condition directly in the Cartesian monomials X^(2j)T^(n-2j) for the original U-equation; its raw output for N=2,6,10 is evidence/edge_compatibility.json. That is a diagnostic check, not by itself an all-order proof.

edge_identity.js independently implements(J1)-(J2) in the harmonic basis for W. It verifies(J3) by exact BigInt rational polynomial algebra. Its output evidence/edge_identity.json is an algebraic-identity certificate, for the following reason.

After dividing by h, all ratios in the displayed table are constant as N ranges over2mod4. A wall Taylor coefficient involves at most four derivatives, so its numerator is polynomial in N of degree at most4 before denominator clearing. The only inverse-Laplacian denominators through orderN+4 are factors of N+1,N+2,N+3. A double inversion uses (N+1)(N+2), not a repeated factor. This can be checked directly from the possible bases: orderN+2 contains R2 H_N; orderN+3 contains R2 H_(N+1), R2^2 H_(N-1); orderN+4 contains R2 H_(N+2), R2^2 H_N, R2^3 H_(N-2). Harmonic wall solves for j=1,2,3 divide only by the constants -2,-4,-4. The psi derivative does not change the degree in N. Thus multiplying the difference between(J2) and(J3) by (N+1)(N+2)(N+3) gives, coefficient by coefficient in b,v,lambda,A,A',..., a polynomial of degree at most7; degree12 is a conservative bound used in the script.

The script checks13 distinct values N=2,6,...,50 and obtains exactly zero for every coefficient difference. A polynomial of degree at most12 with13 distinct roots is identically zero. This certifies(J3) for all N=2mod4. It is not inference from the first13 physical modes: there is a separately proved finite-degree identity and no physical angular truncation. A reviewer can instead substitute the short symbolic basis recurrence directly into(J3).

## Limits

Equation(J3) is necessary, not sufficient. Its coefficients already imply that A cannot be a nonzero finite Fourier polynomial when tau!=0: the potential term -2M b^4 supplies a nonzero highest Fourier shift of8, whereas every other coefficient has shift at most6. This optional consequence does not replace the global contradiction in PROOF.md.

At tau=0 the condition degenerates to [lambda-M/8]A=0. That is not a matched axial seed: later compatibility, complete actual scattering and the fixed plane are still required. No implicit-function argument from such a formal resonance is used.
