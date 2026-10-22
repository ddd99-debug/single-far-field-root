# First full response/phase pairing — round02

2026-10-14, stage11r2n. AUTHOR_UNVERIFIED. No submission authorized.
The original p,U,q,r,E and a-source remain unchanged. For the new
same-field source f_mu=mu psi_mu, let Lv_mu=-f_mu be its actual outgoing
inner-Dirichlet response. Put rho=|U|, mu=rho*a, and let h be a smooth
periodic phase test. On ANY smooth compact subdomain V of {rho>0} in
the original shell, with its entire boundary and outward normal n,

 int_V rho f_mu conjugate(h(theta))
 +int_V a v_mu conjugate((h+h'')(theta))
 =int_boundaryV [v_mu partial_n(rho conjugate(h(theta)))
                 -rho conjugate(h(theta)) partial_n v_mu].       (F1)

This is the exact full Green row, before nodal or wall limits. It
retains the amplitude covariance theta_*(rho f_mu dx), not the zero
quantity theta_*(f_mu dx). The transformed expression therefore has
forcing rho psi_mu; phase orthogonality alone does not delete it.

For any two C1 functions v,w on such a V, the off-zero ground-state
identity is

 int_V [rho^2 grad(v/rho).grad(conjugate(w)/rho)
                         -mu v conjugate(w)/rho^2]
 =Q_V(v,w)-int_boundaryV v conjugate(w) partial_n log rho.          (F2)

With w=rho h(theta), F2 supplies the exact boundary term missing from
a formal weighted-space reduction. No outer, nodal, or endcap term is
declared zero here. The next calculation is the actual whole-shell
limit and its outgoing correction, retaining all shell resonances.

The exact old/new source comparison is

 f_mu=rho f_a+rho a[(e_a-e_mu)+(phi_a-phi_mu)(theta)],               (F3)

so the response must be the outgoing resolvent applied to ALL of F3.
It is not rho times the old response.

These formulas follow by expanding L(rho h)=a(h+h'') off rho=0,
using Lv_mu=-f_mu, and integrating their bilinear Green identity.
For F2 expand both quotient gradients and use
Delta log rho=|grad theta|^2-k^2-|grad log rho|^2. They are internal
steps of the forthcoming whole author derivation, not accepted facts.
