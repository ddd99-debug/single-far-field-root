# F1 continuation02 — one complete nonselfconjugate character

AUTHOR-UNVERIFIED working derivation. No native submission, descendants,
or physical construction. Same Stage08 and quota continuation; all earlier
F1 bodies are preserved. This file is the single principal mathematical body.

## 1. Exact telescoping identity comes first

Use the exact cosine geometry and strict-slope hypotheses of accepted
24e75b775030b033 and c3b12ad171482057. Write

    P=Delta_perp+a(X)partial_theta^2+c(X),
    a=kappa^2/(1-kappa X)^2, c=k^2+a/4,
    f_1=a_1 t^4, f_2=a_2 t^4+g(theta)t^5,
    g=epsilon cos(r theta).

Let Z be an EXISTING analytic solution of PZ=0 with both full zero walls,
in character j: Z(theta+2pi/r)=exp(2pi i j/r)Z(theta), 2j!=0 mod r.
Its character contains every Fourier index ell=j+r h, h in Z; no sign
projection is made. This is a local component of an existing field, not
a separately illuminated obstacle field.

On the designated common-fluid sector let delta=s_2 sign(t_2), where
s_2 is its second-wall outward orientation, and put Q=w_2.grad_perp Z
on that wall and beta=1+f_(2,t)^2+a f_(2,theta)^2. For 0<lambda<rho,
both cuts inside the same analytic collar, define

    H(rho)=integral_(wall2 below rho) (g')^2 |t|^5 beta |Q|^2,
    B_f(lambda,rho)=integral_(sector annulus)
                            a[2f'|Z_theta|^2-f'''|Z|^2/2],
    M_f(rho)=rho integral_(complete cut)
                  [2f Re(conj(Z_theta)Z_rho)
                                  +f' Re(conj(Z)Z_rho)].

For f=-g' the COMPLETE telescope is

    H(rho)-H(lambda)
      =delta [B_f(lambda,rho)-M_f(rho)+M_f(lambda)].       (2.1)

All angular integrations here are over 0<=theta<=2pi. The same equation
holds over a single character period 2pi/r, with every term divided by r.
Quasiperiodicity cancels the angular caps because every product is
Hermitian. Both full walls and both radial cuts have been retained.

Proof: apply Green's identity to Z and D_f Z=f Z_theta+f'Z/2,
take the real part, and use the full commutator

    P D_f Z=a(2f'Z_theta theta+2f''Z_theta+f'''Z/2).

Integrating its f'' terms in theta gives B_f. The zero-wall trace of
D_f Z is -f f_(i,theta)Q_i, and the true conormal of Z is s_i beta_i Q_i.
The first wall has f_(1,theta)=0. The second wall with f=-g' gives
delta times the positive density defining H. At a radial cut the
theta integration converts the raw Green flux to M_f; its moving-end
terms vanish because Z=0 at both actual endpoints. The inner cut has
the opposite orientation. This proves (2.1), without a source deletion.

As lambda tends to zero, H(lambda) and M_f(lambda) tend to zero by the
positive actual vanishing order. Hence H=delta(B_f-M_f), but neither
B_f nor M_f has been set to zero.

## 2. Complete character phase determinant

Let u=Re Z, v=Im Z and G_ab=integral (g')^2|t|^5 beta Q_(u_a)Q_(u_b).
The geometry, integration domain and weight are invariant under T:
theta->theta+2pi/r. Since Q transforms by the same character,

    integral (g')^2|t|^5 beta Q^2
      =exp(4pi i j/r) integral (g')^2|t|^5 beta Q^2=0.

Therefore the ENTIRE matrix, not just its leading row, satisfies

    G(rho)=H(rho) I_2/2,       det G(rho)=H(rho)^2/4.       (2.2)

Strict positivity of H for nonzero existing Z follows from the zero
Dirichlet trace and analytic Cauchy uniqueness on any open wall piece
where g'!=0. Formula (2.1) thus pays the full nonzero character determinant.
It does not yet exclude Z. The coupled row and residual analysis follows.
