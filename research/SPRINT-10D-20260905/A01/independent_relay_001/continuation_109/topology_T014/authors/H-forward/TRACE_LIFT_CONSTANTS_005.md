# Explicit trace and lifting constants for the ordinary forward input

H-forward AUTHOR_RESEARCH. Additive to GEOMETRY_CONSTANTS_002 and GAUGED_DTN_DERIVATION_004; no prior byte object is overwritten.

Let ell=b-a>0, and use the ordinary cylinder energy

    E(y)=integral_a^b [|y_s|^2+|grad_S2 y|^2+|y|^2] ds dOmega.

For lambda=l+1, a one-dimensional H1 function v, and any s, integrate
|v(s)|^2 <=2|v(t)|^2+2|s-t| integral|v'|^2 over an interval of length d=min(ell,1/lambda) containing s. This gives

    lambda |v(s)|^2 <=2 max(1,1/ell) integral lambda^2|v|^2
                                      +2 integral|v'|^2.

Since (l+1)^2<=2[1+l(l+1)], summing all degrees proves

    sup_s ||y(s)||_H^(1/2) <= C_tr sqrt(E(y)),
    C_tr=2 sqrt(max(1,1/ell)).                               (T1)

The same bound controls H^(1/4), including both endpoints. No angular truncation, assumed analytic trace, or hidden low-mode omission is used.

For a collar length 0<ell0<ell use chi(t)=max(1-t/ell0,0) and the exact lifting y(a+t)=chi(t)exp(-t A)g, A=N+1/2. This Lipschitz cutoff suffices for an H1 trace extension and vanishes before the far surface. Per degree, with A_l=l+1/2,

    integral |d_t(chi e^(-A_l t))|^2
       <=ell0^-2/A_l+A_l,
    integral [1+l(l+1)]chi^2 e^(-2A_l t)
       <=A_l/2+3/(8A_l).

Using A_l<=l+1 and 1/A_l<=2(l+1),

    E(y) <=(9/4+2/ell0^2)||g||_H^(1/2)^2,
    C_chi=sqrt(9/4+2/ell0^2).                              (T2)

Higher smoothness, when needed for dense-domain statements, is obtained with a smooth cutoff; the weak bound above is already sufficient for C1 and the actual physical forward norm.

Let E_geom be the reverse metric constant on this lifting collar from 002, and G the forward metric constant on the entire shell [a,b]. At a fixed enclosing sphere use the exact outgoing variational form with norm L and inverse norm K. Its actual solution to gauged inner datum g then satisfies

    sup_s ||y(s)||_H^(1/4)
      <= C_tr G (1+K L) E_geom C_chi ||g||_H^(1/2).

For tau>0, normalized harmonic coefficients give

    ||g||_H^(1/2) <= C_tau ||g||_A_tau^(1/4),
    C_tau=sup_l (l+1)^(1/4)e^(-tau l)
             <=e^tau(1/(4e tau))^(1/4).

Therefore the F appearing in 004 can be taken explicitly as

    F=C_tr G (1+K L) E_geom C_chi C_tau.                    (T3)

This also bounds the actual h=y(b). The definition of K is the ordinary physical H1 inverse and L its full form norm; both retain ALL outgoing sphere eigenvalues. For example L<=max(1,k^2)+||T_R|| C_outer_trace^2 is a valid coarse bound in the physical norm. The exterior sphere trace constant is an ordinary real-domain constant. Neither K nor T3 encodes critical analytic propagation. K is not the inverse of the phase/shape operator, and no uniform bound for that latter inverse follows.

The non-small Joukowski bounds from 002 give explicit G and E_geom. Thus T3 is an ordinary geometric/physical input formula for the lead lens and D6, rather than an assertion that an unspecified continuity constant is finite.
