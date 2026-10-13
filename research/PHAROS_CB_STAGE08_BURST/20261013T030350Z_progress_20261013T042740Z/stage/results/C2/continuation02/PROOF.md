# C2 continuation02 — compatible stress dual for the full negative budget

AUTHOR/UNVERIFIED. Same Stage08, original T0/account/model. The explicit
quota continuation override has been read. No native submission, descendants,
physical construction, or mathematical computation. All old bodies preserved.

## First formulas, 2026-10-13 04:24 UTC

For the actual own field U, put H=Re(grad U tensor grad bar U), r=|U|^2,
and Q=G minus the closed prescribed collar. The complete cost is

    N(X,a)=int_Q [tr(H M_-)+r W_-]
             +int_Gamma |q|^2(-X.nu)_+,
    M=2 sym DX+(a-div X)I,
    W=k^2(div X-a)-Delta a/2.

For every measurable Z,z,b with 0<=Z<=H, 0<=z<=r and 0<=b<=|q|^2,

    N(X,a)>=-int_Q [Z:M+z W]-int_Gamma b X.nu.       (D1)

The SHARP convex support minorant at each point is

    sup_(0<=Z<=H,0<=z<=r)(-Z:M-z W)
      =tr((H^(1/2) M H^(1/2))_-)+r W_-.

This is in general strictly below tr(H M_-)+r W_-. We must not assert
the latter is convex. No Schur inverse or desired infimum is introduced.

The simultaneous interior adjoint equations needed for a genuine dual are

    K=2Z-(tr Z-k^2 z)I,
    div K=0,
    Delta z/2+k^2 z-tr Z=0.                         (D2)

These follow by varying X AND a in (D1); the Delta z term cannot be
discarded. Boundary and interface conditions, and evaluation on the
actual physical choice Z=H,z=r,b=|q|^2, are being derived next.

Current first unpaid implication: the dual is a LOWER certificate. It
does not furnish the requested upper comparison by E_s/2+E_D/k.
