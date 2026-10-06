# Natural fixed-label drift and the actual anchor test

The shared object and unchanged starting family are in ACTUAL_FAMILY_AND_SOURCE.
The labels are fixed; the geometry and both real controls are determined by the
complete including-c wall equation. No damping or control-power law is imposed.
Every formula below is on an actual state with the paid complete real response.

With L H=-E(a H_A)+b H_B, define the full response by

    L X(f)+M f-sum (Pi f)_j M Q_j=0.

Then Pi Q_j=e_j and X(Q_j)=0, while X(I)=Pi(I)=0 at the complete zero. Therefore
c_t=(c+Pi q0)/t and d_t=Pi q0/t^2. These are reused identities, not a family
construction. The actual incident derivative is p-q0+sum c_t,j Q_j; its plane
column never disappears by normalization.

## Tested source-specific endpoint estimate

Lead001–002 compare the actual field with the explicit old seed field U0.
Let rho_i be the actual radial displacement, v_i=rho_i omega,
h_i=v_i.nu_i, and J_i the exact endpoint Hessian integral of U0. Put

    r_i=grad(U-U0).v_i+J_i,
    R_*=-r_B+E r_A=M q0-L(h_A,h_B).

This expression retains tangential transport for the separately nonzero q0 and
V sources. Only the explicit U0 is evaluated along a radial segment; unknown
fields are used in their declared actual fluid. The full response yields

    Pi q0=ell R_*, X(q0)=-h+X_*,
    H_t=h/t-X_*/t, d_t=(ell R_*)/t^2,
    (rho_i/t)_t=-X_*,i/[t^2(omega.nu_i)].

The old critical-width forward bounds give a quadratic bound for R_*/t^2 in
terms of the strong normalized displacements and the complete source norm.
They give no independent new bound for the full normalized high inverse or the
two-control matrix. Lead004 records why the remaining delta^-15 and delta^-40
losses cannot be inserted into a one-space Gronwall argument.

## Actual S_b: control cancellation is not geometric cancellation

A009 derives the complete own-exterior substitution at the positive anchor.
Write v_i=h_i nu_i+T_i, P_b=p+d_b.Q and u_i=U0|i=a_i h_i-r_i. Since
V_b=(P_b-I_b)/(1-t_b), the endpoint remainder satisfies

    r_i=-a_i w_i+G_i,
    w_i=h_i Lambda_i^re h_i+T_i.grad_i h_i+t_b h_i/(1-t_b),
    R_*=L w+R_red, R_red=-G_B+E G_A.

G_i retains the actual plane/control source normals, normal commutator,
complete imaginary outgoing DtN, tangential normal variation, seed Hessian
integral, and h_i Lambda_i r_i+T_i.grad_i r_i. All operators and normals are
those of S_b, not spherical transfers. The lead independently checked each
substitution from the exact own-exterior equations.

Consequently the complete response satisfies

    X_*=-w+X(R_red), ell R_*=ell R_red.

The real principal term is annihilated only in the control output; it returns
as actual wall motion. An improved control commutator estimate is not by itself
an improved full geometry estimate. A009(5)–(7) give valid old-local strong-to-
weak bounds, with actual d_b columns and old inverse constants. They neither
improve those constants quantitatively nor enlarge the attained region.

The first central open arrow is a useful complete actual-source response and
nonlinear budget beyond the whole old sufficient domains. The present tests
identify the exact remaining terms; they do not prove that such a bound or a
larger family is impossible.
