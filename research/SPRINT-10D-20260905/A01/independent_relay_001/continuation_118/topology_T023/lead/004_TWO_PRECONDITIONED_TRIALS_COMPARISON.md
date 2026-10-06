# Compare endpoint-load and reduced-load trials on the same complete coordinates

AUTHOR_RESEARCH. This compares A002 and B002 mathematically, rather than voting between them. Both use the same current reduced map Acal_S=[T V;Llow qQ], seed map Acal_0, current projection, full row normalization and current outer recovery.

Let f_r be the reduced load from rbar, f_F from F=R*/t^2, and w=(W_A,0). Since F=rbar+L_phys W and the current real projection kills b W_B,

    f_F=f_r-Acal_S w.

This uses BOTH low rows; it is not only a high identity. Hence the two explicit seed trials

    z=Acal_0^(-1) f_F,
    y=Acal_0^(-1) f_r

satisfy the exact comparison

    z-(-w+y)=Acal_0^(-1)(Acal_0-Acal_S)w.                 (L4.1)

Thus preconditioning the endpoint load does not simply equal preconditioning rbar and subtracting W: the difference contains the entire current deformation applied to W, including the two current low rows. The remaining outer difference is fixed by current real recovery, not chosen independently.

Let d_F=f_F-Acal_S z and d_r=f_r-Acal_S y. Then

    d_F-d_r=-Acal_S Acal_0^(-1)(Acal_0-Acal_S)w.          (L4.2)

Both are full high/low defects. Their weighted constants are restored from their ENTIRE high parts using current b_R dS. A finite-row comparison omitting that term would not compare the physical defects.

The old C105 estimate ||Acal_0-Acal_S||<=C eps_S gives only

    ||z-(-w+y)||<=M0 C eps_S ||w||.

The old nonlinear selected section supplies eps_(S_b)=O(t_b) in its actual full complex/strong domain. Consequently these are two lawful old preconditioning applications with a controlled old-local difference. Neither relation yields a new favorable source correlation or a larger actual range. A proof of materially smaller error for one must use the ACTUAL f_F or f_r, not only the uniform operator norm.

For source accounting A002's e=M(q0/t^2-kappa.Q)+L(z-h^rho/t^2) is exact. Those separately large t^-2 terms must not be bounded independently: use F=(-r_B+E r_A)/t^2 instead. This source-specific stable form has C117's finite old bound C_R[Z^2+Z(1+|d_b|)]. It is not an independently assigned source, and the full outgoing reconstruction remains actual.

No source estimate has been evaluated more sharply here. This is a mechanism comparison, classified OLD_APPLICATION/STANDARD_TOOL, not a submitted result.
