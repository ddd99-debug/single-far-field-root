# MAIN01 — the actual two-phase current on both sides of an orthogonal curve

2026-10-14, new independent ten-hour activation. AUTHOR_UNVERIFIED.
This is main's own finite-jet calculation, not a new accepted fact or a
general source-sign theorem. No geometry, incident field or physical density
is varied. All unprinted higher terms belong to the same actual field.

## 1. Actual input and a first correction which has already been paid

Use the precise exposed closed orthogonal nowhere-zero-twist setting of
5c672a0e2a039ba2, with T'=x e1+y e2, e1'=-xT+tau e2,
e2'=-yT-tau e1, e1=nu2, e2=nu1, and the ORIGINAL walls
Gamma1:(X,Y)=(r,a r²+...), Gamma2:(X,Y)=(-e r²+...,r).
Here e is the second-wall quadratic coefficient, not a shell eigenfunction.
Put u=delta/tau, ell_j=-tau'/(2tau)-(j+1)u.

An actual constant phase rotation allows us to write the leading real and
imaginary terms as A(s)H_n and B(s)H_m, with distinct even n<m, A,B nowhere
zero, A'/A=ell_n, B'/B=ell_m. This is a mathematical decomposition of the
SAME physical U; it does not supply a second incident measurement. The wall
current Im(conj(q) grad_Gamma q) is invariant under that constant rotation.

With h=1-xX-yY, the accepted gauge is W=h^(1/2)U. For a real phase with
origin j and amplitude C, its exact degree-j+1 correction is

    W_(j+1)=-j C[a C_(j+1)+e H_(j+1)].                 (1)

This is 5c672 proof(3.1), reread in the actual graph, not a fresh result.
Differentiating U=h^(-1/2)W at the two ACTUAL walls gives

    q1[C,j]=j C r^(j-1)[1+(x/2-(j+1)e)r]+O(r^(j+1)),
    q2[C,j]=epsilon_j j C r^(j-1)
                    [1+(y/2+(j+1)a)r]+O(r^(j+1)),       (2)
    epsilon_j=(-1)^(j/2-1).

For example grad U=q1 nu1 on Gamma1, so partial_Y U=q1(nu1.e2),
and nu1.e2=1+O(r²). This avoids silently replacing the whole physical
normal derivative by a graph-coordinate derivative at the next order.
The evaluation shift Y=a r² contributes only at relative order two to
partial_Y H_j. The same argument applies to Gamma2 and partial_X.

## 2. Complete leading two-phase covector current

Write N=n+m, h0=m-n, K0=nm A B, sigma=epsilon_n epsilon_m.
For q=q_Re+i q_Im define the current covector components
j_r=Im(conj(q) partial_r q), j_s=Im(conj(q) partial_s q).
Equation(2) and B'/B-A'/A=-h0 u give

    j1_r=K0 h0 [r^(N-3)+(x-(N+3)e)r^(N-2)]
                                                   +O(r^(N-1)),
    j2_r=sigma K0 h0 [r^(N-3)+(y+(N+3)a)r^(N-2)]
                                                   +O(r^(N-1)),
    j1_s=-K0 h0 u r^(N-2)+O(r^(N-1)),
    j2_s=-sigma K0 h0 u r^(N-2)+O(r^(N-1)).          (3)

The next radial coefficient is important: if real and imaginary factors
are 1+c_n r and 1+c_m r, it is
(h0+1)c_m+(h0-1)c_n, not h0(c_m+c_n).
No later free constant enters these first corrections. Higher constants
remain in the fixed-field remainders; uniform bounds over all origins
or geometries are not asserted.

## 3. The actual incident-direction current and two-sided cancellation

Put d0=d.T, d1=d.e1, d2=d.e2 along the curve. These are the components of
the ONE prescribed incident direction. On Gamma1,

    nu1=e2-r(2a e1+tau T)+O(r²),
    partial_r Phi1=e1+2ar e2+O(r²),
    partial_s Phi1=(1-xr)T+tau r e2+O(r²),
    dS1=(1-xr+O(r²)) ds dr.

On Gamma2 the corresponding formulas are

    nu2=e1+r(2e e2+tau T)+O(r²),
    partial_r Phi2=e2-2er e1+O(r²),
    partial_s Phi2=(1-yr)T-tau r e1+O(r²),
    dS2=(1-yr+O(r²)) ds dr.

The inverse surface metrics have no first-order mixed component. Hence,
for the physical scalar (d.nu_j) Im(conj(q_j) d_Tj.grad_Gamma q_j),
the leading odd power integrates to zero over the WHOLE symmetric
two-sided coordinate collar -epsilon<r<epsilon. Define

    H1=2a(d2²-d1²)-tau d0 d1-(N+3)e d1 d2-u d0 d2,
    H2=2e(d2²-d1²)+tau d0 d2+(N+3)a d1 d2-u d0 d1.

Its exact first possible collar integrals are

    I1(epsilon)=2 epsilon^(N-1)/(N-1)
                      integral_0^L K0 h0 H1 ds+O(epsilon^N),
    I2(epsilon)=2 epsilon^(N-1)/(N-1)
                      integral_0^L sigma K0 h0 H2 ds+O(epsilon^N). (4)

The x and y terms in(3) cancel the corresponding surface-Jacobian terms.
The tau terms from the normal tilt and the u terms from tangential phase
transport remain. Omitting them would give a different physical current.
Since n>=2,m>=4, N>=6, these fixed-field collar contributions are O(epsilon^5)
or smaller. Formula(4) is a signed asymptotic, not a positivity assertion.

## 4. Actual full-wall consumer and its precise limit

At the same fixed physical source, accepted edce6d1507222d53 gives on EACH
complete original wall

    integral_Gamma_j (d.nu_j) Im(conj(q_j) d_Tj.grad_Gamma q_j)
       =-k² Fgap,
    Fgap=k/(16pi²) integral_S² [1-(d.omega)²]|F(omega)|² >0. (5)

Therefore the ENTIRE complementary original wall contributes

    Ij_rest(epsilon)=-k² Fgap-Ij(epsilon).             (6)

This computes the first two-phase local term which a proposed A-source
comparison must match, with correct k² normalization. It does not remove
the complementary wall, identify (4) with the high-jet P-zero periods,
or prove an opposite bound on(6). The complementary terms converge to
the strictly negative fixed source value. Both A07 all-zero and two-origin
period branches remain compatible with this calculation until an actual
global comparison is supplied. No sign of H1/H2 or of their integrals is
inferred from the already-zero scalar periods.

Progress classification: a new proposed finite-jet source calculation
for a specific comparison, requiring checking; no new exclusion yet.
Accepted inputs are unchanged and need no resubmission. General N/X/CB/SC
remain OPEN. The next concrete test is whether A07's full weighted source
combination has a lawful global Green representation with the complete
rest term(6), rather than merely agreeing with a collar coefficient.
