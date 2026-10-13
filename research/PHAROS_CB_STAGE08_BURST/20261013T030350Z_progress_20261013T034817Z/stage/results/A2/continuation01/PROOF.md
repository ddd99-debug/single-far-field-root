# A2 continuation01: inner matching and the real two-wall quadratic

Advice/source-author candidate only. No native submission or acceptance.
The latest direct human override and its two named control records have
actually been read. The former absolute stop is superseded; no replacement
deadline is imposed. The original A2 body is preserved unchanged.

We retain its original strictly nested CB hypotheses and notation. Put
L=Delta+k^2, u=U_- on Omega, p=exp(ik d.x), T=partial_d-ik,
e=p^2 conjugate(u)-u, f=4ik p^2 conjugate(Tu), and
kappa_+=p^2 conjugate(r)-r. The full outgoing Dirichlet Green kernel of
G_- is G_-. Write S for its complete outer-wall single-layer trace.

The starting identities, which are candidates in the preserved A2 body,
are

    S r = S conjugate(r) = 0,
    W=G_-(kappa_+ delta_Gamma+),  V=G_-(1_Omega f),
    1_Omega e=W-V,
    Re(V,f)-Re(W,f)=4 k^2 ||u||_Omega^2.

In particular with H=Re G_-, beta=Im(conjugate(p) r),

    Re(W,f)=4 integral_Gamma+^2 H(x,z)
                    cos(k d.(z-x)) beta(x) beta(z),
    integral_Gamma+ beta = -k/(16 pi^2) ||F||_S2^2 < 0.

For B=r(x)conjugate(r(z)), t=d.(z-x), the same full boundary work is

    integral_Gamma+^2 H [(cos(2kt)-1) Re B - sin(2kt) Im B].

Both factors in the sine product reverse under x/z exchange, so that
term is symmetric and will be retained. Also, with delta=d.nu_+,
j_(r/p)=Im(conjugate(r) grad_Gamma+ r)-k|r|^2 d_T,

    integral_Gamma+ delta d_T.j_(r/p)
       =E_D+k integral_Gamma+ delta^3 |r|^2.

The continuation will test concrete sign implementations against the
complete inner-wall response, then derive a different estimate. These
starting identities alone establish no contradictory inequality.
