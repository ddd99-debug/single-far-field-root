# C2 continuation03 — correction of the physical derivative stress

AUTHOR/UNVERIFIED working derivation. Same Stage08 and original T0.
No submission, descendants, mathematical computation, or external writes.
The quota continuation override is read; no replacement deadline.

## First formula: the complete unscreened derivative defect

Write V=(d.grad-ik)U to avoid confusing the derivative field with Im U.
Set A=Re(grad V tensor grad bar V), rho=|V|^2 and
T_V=2A-(tr A-k^2 rho)I. Since V is an actual outgoing Helmholtz field,

    div T_V=0,    Delta rho/2+k^2 rho-tr A=0.

Thus the raw pair has ZERO bulk adjoint residual. Its defect is the
pointwise domination and its complete original-wall traces, not an
omitted interior Helmholtz force. On Gamma let delta=d.nu, d_T=d-delta nu,
S=d_Gamma nu and H_Gamma=tr S. Then

    g=V|Gamma=delta q,
    h=partial_nu V=d_T.grad_Gamma q-(delta H_Gamma+ik)q,
    a=grad_Gamma g=delta grad_Gamma q+q S d_T,
    rho|Gamma=|g|^2,
    partial_nu rho=2 Re(bar g h),
    T_V nu=2 Re(bar h a)+(|h|^2-|a|^2+k^2|g|^2)nu.

Any corrected pair Z=lambda A+B, z=lambda rho+c satisfying the C2c02
D12 dual must cancel both scalar traces, all tangential traction, and
all forbidden covariance directions, in addition to its coupled bulk
system. Here lambda>0 is a fixed normalization, not an assumed bound.

This file will carry the complete derivation and the explicit estimate
or scoped obstruction for the corrected ansatz. No completion claimed.
