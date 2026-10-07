# Closed coefficient form for independent reconstruction

This is an algebraic expansion of JET_COMPATIBILITY.md(J2), not an additional physical assumption. The lead supplied a closed-form reconstruction; the author independently checked its residual against the already derived general-b operator with exact rational polynomial arithmetic. The full harmonic recurrence remains the primary derivation.

Use H_m=Re(T+iX)^m, R2=T^2+X^2, h0=H_(N-1)(1,1), D=partial_psi^2+1/4, Eop=lambda+D, and

    c_g=b-1, d_g=1-3b,
    e_g=-11/8+15b/2-2b^2,
    f_g=15/8-35b/2+15b^2.

The symbol c_g here is the quadratic wall coefficient, not c=1-b+2b^2 in the potential. For every N=2mod4,

    W_N=A H_N,
    B1=N*c_g*A/2,
    W_(N+1)=B1 H_(N+1),
    q2=-Eop(A)/[4(N+1)],
    B2=N*[d_g+(N-1)*c_g^2/2]*A/4,
    W_(N+2)=q2*R2*H_N+B2*H_(N+2),
    alpha=[D(A)-Eop(B1)]/[4(N+2)],
    beta=D(A)/[8(N+1)],
    Q_(N+3)=alpha*R2*H_(N+1)+beta*R2^2*H_(N-1),

and

    B3={A*[N*e_g+N(N-1)*c_g*d_g+N(N-1)(N-2)*c_g^3/12]
         +B1*N(N+1)*c_g^2/2
         -2(N+2)*c_g*B2+2N*c_g*q2-4alpha+4beta}/4.

Set W_(N+3)=Q_(N+3)+B3 H_(N+3). The degreeN+4 particular trace divided by h0 is

    traceQ=-2[-Eop(B2)+D(B1)-3D(A)/4]/(N+3)
                -D(A)/[2(N+1)].

The R2^2 H_N term has zero trace, so its possible A'''' contribution cancels at this order. Adding the lower-degree wall corrections gives the complete residual/h0:

    traceQ
    +A*[N*f_g+N(N-1)*(c_g*e_g+d_g^2/2)
                    +N(N-1)(N-2)*c_g^2*d_g/4]
    +B1*[N(N+1)*c_g*d_g+N(N+1)(N-1)*c_g^3/6]
    -2(N+2)*d_g*B2
    +q2*[2N*d_g+N(N+1)*c_g^2]
    -4(N+3)*c_g*B3
    +c_g*[-4alpha+4(N+1)*beta].

Substitution and the product rule yield N/[(N+1)(N+3)] times the general L_N A in JET_COMPATIBILITY.md. The displayed formula also makes the universal denominator and degree bounds transparent: denominators divide (N+1)(N+2)(N+3), and after clearing them the numerator degree is at most7. No residue-dependent exponential of N remains after normalization by h0.

edge_closed_form.js implements exactly these expressions, retaining b'',b''',b'''' independently. evidence/edge_closed_form.json reports exact coefficient equality at13 values2,6,...,50. Together with the proved degree bound this is another complete algebraic-identity certificate, not sampled scattering evidence. It agrees with the separate direct harmonic recurrence and the original Cartesian U recurrence.

