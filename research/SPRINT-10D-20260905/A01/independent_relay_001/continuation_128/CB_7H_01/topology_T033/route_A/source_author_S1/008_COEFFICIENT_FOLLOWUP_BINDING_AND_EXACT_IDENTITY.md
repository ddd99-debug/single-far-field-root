# 008. New bounded coefficient follow-up: exact condition

This is the same S1 context after its completed initial/follow-through return, under a new bounded instruction. It is not recorded as uninterrupted running. Requested Astra/ultra and backend UNKNOWN are unchanged. Initial observed follow-up UTC: 2026-10-07T23:51:57Z. Prior files and their evidence remain preserved.

The new instruction is to test one coefficient-based arrow for the actual fixed arbitrary z>0: derive the complete imaginary-part condition for q(t)q(-t), equivalently reality of q e, and test high-degree asymptotics without radius selection, scans, indicator inference, cross-section monotonicity, arbitrary normals, external services or descendants. M separately owns the physical integral/scaling route.

## Exact radial and Taylor data

For fixed z=kR>0, write

    Q_l=A_l-i B_l,
    A_l=-k y_l(z)/(z^2|h_l(z)|^2),
    B_l= k j_l(z)/(z^2|h_l(z)|^2),

where A_l,B_l are real; neither is assumed positive at low l. Define entire functions

    u(t)=sum_l(2l+1)i^l A_l P_l(t),
    v(t)=sum_l(2l+1)i^l B_l P_l(t).

Then, exactly,

    q=u-i v,  u^*=u_-,  v^*=v_-,  e=2i v_-.

Consequently

    q q_-=u u_- -v v_- -i(u v_-+u_-v),
    q e=2v v_-+2i u v_-.

The opposite-point product is real as an entire-star identity if and only if

    u v_-+u_-v=0.                                      (1)

It is also equivalent to q e being real. No pointwise normal division or common-zero premise occurs.

Use the exact coefficient of t^n in P_(n+2j):

    (-1)^j (2n+2j)!/[2^(n+2j) j!(n+j)! n!].

The phase i^(n+2j) cancels its (-1)^j. Thus

    u(t)=sum_n i^n U_n t^n,
    v(t)=sum_n i^n V_n t^n,

with REAL coefficients given by the complete convergent sums

    U_n=(1/n!) sum_{j>=0}
       [(2n+4j+1)(2n+2j)!/(2^(n+2j)j!(n+j)!)] A_(n+2j),

    V_n=(1/n!) sum_{j>=0}
       [(2n+4j+1)(2n+2j)!/(2^(n+2j)j!(n+j)!)] B_(n+2j).   (2)

No j-tail is dropped in these definitions. Factorial radial bounds ensure absolute convergence and justify coefficient extraction on every complex compact set.

For every integer N>=0 put

    C_N=sum_{m=0}^N (-1)^m U_(N-m) V_m.                 (3)

The odd coefficients of (1) cancel identically. Its degree 2n coefficient is 2(-1)^n C_(2n). Therefore the EXACT exceptional-radius condition is

    C_(2n)=0 for every n>=0.                            (4)

Equivalently the imaginary part of the t^(2n) coefficient of q q_- is -2(-1)^n C_(2n), and that of q e is +2(-1)^n C_(2n). Equations (2)–(4) retain the entire Legendre tails, all product terms, and the actual Hankel phases at the same fixed radius.

## Source and geometry scope

Only the actual complete original-plane sphere normal is used. No claim follows yet that any C_(2n) is nonzero at every radius. The prior actual-source reduction in 006–007 remains conditional until that or another valid obstruction is established.
