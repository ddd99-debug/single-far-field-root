# A03 first actual-source formula

2026-10-14T10:23Z. AUTHOR_UNVERIFIED. No fact_submit is authorized.

Keep the two original obstacles and unit plane. Let L=Delta+k^2,
T_z=partial_z-ik(d.z), W_i=1_(G_i)U_i, mu_i=q_i delta_(Gamma_i),
f_(i,z)=(z.nu_i)q_i, v_(i,z)=T_z U_i. Let h be a real smooth compact
ambient multiplier, with ALL annular and longitudinal derivatives.
Let P_i be the full outgoing own-exterior Poisson map and put

 Z_(i,z)[h]=-P_i(h f_(i,z)),
 Y_(i,z)[h]=Z_(i,z)[h]+h v_(i,z),
 y_(i,z)[h]=partial_nu_i Y_(i,z)[h].

The zero extension of Z through its own material is denoted Z^0. Define

 eta_(i,z)[h]=y_(i,z)[h]+q_i partial_z h
                         -2 (partial_nu_i h) f_(i,z).

Then the complete distributional source identity is

 T_z S(h mu_i)=Z_(i,z)^0[h]+S(eta_(i,z)[h] delta_(Gamma_i)),       (F1)

where S is convolution with exp(ik|x|)/(4pi|x|), L S=-Id.
This retains the FULL outgoing response y, including its whole-wall tail.
It does not assert equality of auxiliary fields or Green kernels.

Derivation: L W_i=mu_i and T_z W_i=1_(G_i)v_(i,z), since U_i has zero
wall trace. Thus

 C_h(T_z W_i)=1_(G_i)C_h v_(i,z)
                         +2(partial_nu_i h)f_(i,z)delta_(Gamma_i).

Here C_h=2grad h.grad+Delta h. Also
L Y_(i,z)^0=1_(G_i)C_h v_(i,z)+y_(i,z)delta_(Gamma_i).
Subtract L(h T_z W_i), use h T_z mu_i=T_z(h mu_i)-(partial_z h)mu_i,
and apply the full outgoing inverse -S. The result is (F1).
There are no material Helmholtz fields in this calculation: W_i,Z_i^0
are explicitly distributional zero extensions.

The flux is exactly

 y_(i,z)[h]=h Lambda_i f_(i,z)-Lambda_i(h f_(i,z))
                                      +(partial_nu_i h)f_(i,z),
 eta_(i,z)[h]=h Lambda_i f_(i,z)-Lambda_i(h f_(i,z))
                         +q_i partial_z h-(partial_nu_i h)f_(i,z). (F2)

For the relative combination subtract i=2 from i=1 in (F1). For the
parity-adjusted combination use 1,-lambda and retain its extra
(1-lambda) wall-2 column. These operations use only the actual source.
The bilinear translation factorization is

 sum_(r=1)^3 T_(z_r)^t T_(z_r)=-L,
 T_z^t=-partial_z-ik(d.z),                                    (F3)

for any real orthonormal basis. It is bilinear, NOT a positive Hermitian
factorization. Its complete scalar consumer and all residual boundary
terms are the next calculation; (F1) alone is not a source restriction.
