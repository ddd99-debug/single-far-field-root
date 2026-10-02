# Actual original-plane matching and every physical fluid region

This document applies to exactly the controlled shifted family in STATEMENT.md. It derives the whole-response consequence of PROOF.md, with every wall, mode and resonance retained. It does not prescribe a free even field. R0=3a encloses every allowed material, since rho±<=417a/160.

## Actual response and common fluid

For each sign U±=p+s± is the unique full exterior Dirichlet solution with the same fixed coefficient-one p(x)=exp(i*k*d.x), zero on its whole actual wall. The covariance

    U-(x)=U+(Rx), x in G-,
    f-(theta)=f+(R theta)

follows because the entire controlled minus geometry is the reflection of the plus geometry, p is unchanged, and outgoingness of s is preserved. Thus equal full data are equivalent to the actual complete response f+ being R-even. This equivalence does not supply such a response. PROOF.md excludes it by the curved-edge compatibility of these actual fields.

The full common fluid is E={r omega:r>max(rho+,rho-)}. Radial escape proves it connected, so all-mode Rellich equality propagates there and nowhere else without an additional argument. There is no hidden common-fluid component. No physical field is evaluated in its own solid.

## Difference lobes, actual zero faces, and gluing

Because rho+-rho- has the sign of omega1, the two bounded difference lobes are

    L+=D+ minus closure(D-)={r omega:omega1>0, rho-<r<rho+},
    L-=D- minus closure(D+)={r omega:omega1<0, rho+<r<rho-}.

They are reflected by R. They are open connected radial strips, since each open hemisphere is connected and each radial interval has positive length. Their two smooth faces meet transversely with angle pi/2 at the circle, making bounded Lipschitz domains. The field defined on L+ is U-, since L+ is in G-; the field on L- is U+.

Under hypothesized equal data, U- vanishes on the inner face of L+ by its own minus-wall condition. At its outer plus face, U- is an interior fluid field whose limit from E equals U+'s own zero trace, so it also vanishes there. The analogous statement holds for U+ on L-. Thus each actual lobe restriction is a Dirichlet Helmholtz solution with zero on both curved faces, in H0^1 of the Lipschitz lobe. No generic-simple-spectrum premise is used; all possible lobe eigenspaces remain.

Equality on the overlap E permits U+ and U- to glue on G+ union G-. This is the exterior of the closed material intersection; the glued field is a genuine Helmholtz solution with no inserted interface source. Its boundary is the radial minimum profile, generally nonsmooth at the seam. The wall of the radial union is also a zero set of the glued field, by the same actual limits. This is PDE bookkeeping only. Neither nonsmooth intersection nor union is substituted for a legal smooth CB/SC material. The proof uses the original smooth own-wall jets and needs no extension into the intersection.

## Complete whole-sphere Cauchy relations

Put Sigma={r=R0}, X=H^(1/2)(Sigma), and Omega_j=B_R0 minus closure(D_j), for j=+,-. The entire Sigma lies in actual fluid; it is not a cut aperture. Define

    V_j={u in H^1(Omega_j):trace u=0 on the entire Gamma_j},
    a_j(u,v)=integral_Omega_j (grad u.grad conjugate(v)-k^2*u*conjugate(v)).

Define C_j as all (g,t) in X times H^(-1/2)(Sigma) for which a u in V_j has trace g, satisfies a_j(u,z)=0 for every z in H0^1(Omega_j), and has outer conormal t. In energy notation, for any lift R_j phi with zero inner-wall trace and outer trace phi,

    <t,phi>=a_j(u,R_j phi).

This is independent of the lift, since the difference is in H0^1. The radial normal on Sigma points outward from Omega_j. A zero outer-trace interior mode h is retained as (0,N_j h), where

    H_j={h in H0^1(Omega_j):a_j(h,z)=0 for all z in H0^1(Omega_j)},
    <N_j h,phi>=a_j(h,R_j phi).

No Dirichlet inverse is assumed. Equivalently the complete relation includes the Fredholm annihilation conditions against every N_j h and every free conormal contribution of H_j. The direct relation definition above is sufficient at all resonances and does not require choosing a regular part.

## True affine sphere forcing in all modes

In the complete orthonormal spherical harmonic basis Y_lm on S2, let h_l=j_l+i*y_l denote the outgoing spherical Hankel function. Its positive-real values are nonzero: the Wronskian j_l*y_l'-j_l'*y_l=1/t^2 prevents simultaneous zeros of the real factors. The outgoing exterior-sphere DtN is

    Lambda_out Y_lm=k*h_l'(kR0)/h_l(kR0)*Y_lm, for every l,m.

The full plane expansion is

    p(r theta)=4pi sum_lm i^l*j_l(kr)*Y_lm(theta)*conjugate(Y_lm(d)).

Consequently the true total-field load is

    b_p=(partial_r-Lambda_out)p,
    (b_p)_lm=-4pi*i^(l+1)*conjugate(Y_lm(d))
                         /[k*R0^2*h_l(kR0)].

The sign follows from j_l*h_l'-j_l'*h_l=i/(kR0)^2. The l=0 coefficient is already nonzero. No homogeneous outgoing condition is imposed on U itself.

Define the full matching set of traces and realizing fields by

    M={ (g,u+,u-):
          (g,Lambda_out*g+b_p) in C+ intersection C-,
          u± realize the respective complete relation elements }.

There is no angular cutoff, kernel deletion, artificial incident phase or adjustable source.

## Exact equivalence and emptiness

Equal actual farfields imply equal outside fields by full Rellich. Restricting each actual field inside Sigma produces an element of M.

Conversely, from an element of M solve the unique outgoing exterior-sphere problem for s with trace g-p, and set U=p+s outside Sigma. Its radial derivative is Lambda_out*g+b_p. Equal H^(1/2) traces glue this field to each respective inside witness in H1. The equal conormals cancel the interface distribution in Green's formula, so each glued field solves Helmholtz weakly on its whole actual own exterior, is zero on all its material walls and has incident p with an outgoing remainder. Exterior uniqueness identifies it with the actual U_j. Their shared exterior field gives equal complete farfields. Thus

    M nonempty if and only if f+=f-.

This proof remains valid at every interior resonance. If two witnesses had the same g and conormal, their difference would glue to zero outside Sigma; interior continuation would then make that difference zero. This checks why a kernel cannot evade matching without having been discarded.

PROOF.md now excludes equal actual data for every finite a>0, real tau in[1/40,1/20], and every stated real eta. Therefore M is empty throughout this family, including all scales and every interior resonance. The nonlinear dependence of C_j on geometry is fully retained: this is not a frozen-domain inverse estimate or a residual calculation.

## Source and scope

The whole-sphere relation and gluing argument reconstruct the exact C096 energy/Rellich framework in this geometry. The lead integration document lead/SHIFTED_COMPLETE_MATCHING.md was read and its claimed implication checked by the reconstruction above. The emptiness conclusion comes from the new generalized curved-wall equation and positive periodic energy, not from the mere definition of C_j or the old shared-wall port theorem.

General CB/SC remain unresolved. No local jet condition is declared sufficient for a physical match, and no lobe is promoted to a separate admissible competitor.

