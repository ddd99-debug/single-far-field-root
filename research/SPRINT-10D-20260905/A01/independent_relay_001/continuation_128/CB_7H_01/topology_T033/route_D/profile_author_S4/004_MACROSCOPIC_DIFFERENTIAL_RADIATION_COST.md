# S4/004: check of the proposed differential profile radiation cost

This reconstructs the additional M calculation sent in the user message.
It is an AUTHOR-only cost result for the SAME family, not an independent
review, a profile inverse, or a new endpoint. The intact-shell screen in
S4/003 remains decisive for unequal radii in the disconnected class.

## Statement and precise fixed data

Fix the constant baseline sigma>0, gamma=2pi sigma/k,
T=(1+i gamma)^(-1), the same disk radius L=A sqrt(R), and the same two actual
old backgrounds. Fix REAL eta_1,eta_2 in C_c^infinity of the unit disk,
extended by zero to the plane, and put eta_j,L(z)=eta_j(z/L). The physical
parameter is a real radius/density variation from the positive baseline.
With eta_d=eta_1-eta_2, the full sheet paired derivative from S4/002 satisfies

    lim_(R->infinity) ||partial_t H^s_R(0)||_L2(S2)^2/L^2
      = [4pi gamma/(c_rad sigma(1+gamma^2)^2)]
                               int_(unit disk) eta_d(u)^2 du.        (18)

If eta_d is nonzero, this is a strictly positive derivative COST. It is
not a claim about the angle between that derivative and the actual residual,
not a finite-step lower bound, and not an inability-to-descend theorem.

## 1. Full free operator acting on a real slow profile

For z=Lu, |u|<1, polar coordinates around z give exactly

    C_0 eta_L(Lu)=int_0^(2pi) int_0^infinity
                         exp(ikr) eta(u+(r/L)e_phi) dr dphi.

The profile is its smooth zero extension. Its support on each ray is in
0<=r<=2L. Thus no disk-edge boundary term is discarded. Twice integrating
by parts gives

    int_0^infinity exp(ikr) a(r)dr
       =-a(0)/(ik)+a'(0)/(ik)^2
                              +(ik)^(-2)int_0^infinity exp(ikr)a''(r)dr.

Here a'(0)=L^(-1)grad eta(u).e_phi; its angular integral is zero. Since
|a''|<=L^(-2)||D^2 eta||_infinity and its support has length at most 2L,

    C_0 eta_L=(2pi i/k)eta_L+e_L,
    ||e_L||_Linfinity(Omega)<=C_eta/L,
    ||e_L||_L2(Omega)<=C_eta.                              (19)

The sign is positive imaginary, in agreement with the outgoing Fourier
multiplier. In particular B_0 eta_L=(sigma^(-1)+2pi i/k)eta_L+e_L.

## 2. The differentiated sources are solved, not assigned

At the baseline, S2's actual normalized source result is

    u_j=sigma T exp(-ikR)+r_j,
    ||r_j||_2 <= C L(E_L+R^(-1)),  E_L->0.

The notation E_L here is S2's disk-edge integral error, distinct from the
bounded remainder e_L in (19). The trial

    w_trial,j=T^2 exp(-ikR)eta_j,L

has the correct differentiated forcing because
(sigma^(-1)+2pi i/k)T^2=T/sigma. Its residual in the ACTUAL equation
B_j w_j=(eta_j,L/sigma^2)u_j has three paid parts: (19), the actual old
return of size O(L/R), and multiplication of r_j by eta_j,L/sigma^2.
The proved inverse bound in S4/002 gives

    ||w_j-T^2 exp(-ikR)eta_j,L||_2
                               <= C[1+L E_L+L/R]=o(L).     (20)

This uses each background's complete source and reflected kernel. It does
not follow by differentiating an unqualified asymptotic field limit.

## 3. Complete paired flux, including the background difference

Put v=w_1-w_2. The exact equation is

    B_1 v=b_R,
    b_R=(eta_1,L/sigma^2)u_1-(eta_2,L/sigma^2)u_2
                                            -(C_1-C_2)w_2.

The last term has norm O(L/R), since ||C_1-C_2||=O(1/R) and ||w_2||=O(L).
Consequently, in the normalized L2 sense,

    b_R=(T/sigma)exp(-ikR)eta_d,L+o(L),
    v=T^2 exp(-ikR)eta_d,L+o(L).

Using the full flux identity,

    c_rad ||P_1v||^2=4pi Im<b_R,v>.

Cauchy-Schwarz bounds every cross error by o(L^2). Also

    Im[T conjugate(T)^2]=gamma/(1+gamma^2)^2,
    int_Omega eta_d,L^2=L^2 int_(unit disk)eta_d^2.

This yields the right side of (18) for ||P_1v||^2/L^2. The actual paired
derivative is -P_1v-(P_1-P_2)w_2, and this SECOND term is retained:

    ||(P_1-P_2)w_2|| <= C R^(-1)||w_2||_1
                       <= C L^2/R = O(1).

The first inequality uses the actual auxiliary source family, whose plane
parts cancel, not a claimed uniform norm for the unrestricted P_j. Therefore
the second term and its cross term vanish AFTER division by L^2, proving
(18) for the full derivative. All angular modes, including grazing, are
included through flux.

## 4. Physical derivative realization and limitation

For each fixed R the two profiles used here are smooth. Section 5 of S4/002
proves C1 convergence of the complete finite forward outputs by differentiating
the actual operators and their residual estimates. It does NOT infer it
from undifferentiated field convergence. A holomorphic extension of the
physical problem is unnecessary for that direct argument: the explicit
first and second kernel derivatives in S4/001, the uniform fixed-R forward
inverse, and the differentiated comparison estimates supply the needed
regularity and bounds.

Thus one can choose sufficiently small h(R)>0 so the complete positive-ball
derivative error is at most R^(-1), while satisfying all separation and
positivity constraints. Then (18) transfers to those actual positive-radius
derivatives, with normal speeds h(R)^2 eta_ji. This is a diagonal existence
choice at fixed R, not a uniform homogenization rate or a computed geometry.

For common profiles eta_d=0 the leading cost vanishes; S4/002(11) gives the
stronger projected derivative estimate. For independent unequal profiles,
(18) makes the large uncancelled direct radiation explicit. It does not
grant correction of an arbitrary angular residual, and it changes neither
the intact-annulus endpoint screen nor its failure of applicability when
connecting roots destroy the full fluid shell. No new variant is proposed.

Dependencies: exact sheet coercivity/flux and source bounds in S2/002 and
S4/002, the explicit integration by parts above, and S4/001-002 for the
positive-radius derivative transfer. No ROOT opinion, review verdict,
external unexamined source or numerical evidence is a premise.
Independent review NOT_RUN; verifier NOT_SUBMITTED; formalization NOT_FORMALIZED.
