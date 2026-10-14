# N05 first formula — actual wall half-vorticity and full source

2026-10-14, controlled round05. AUTHOR_UNVERIFIED. No native theorem
submission is authorized. This is an early mathematical calculation,
not a report of a verified result.

On the actual simple outer divisor of accepted e1a550f65eb9c368, write
U=n b(T+i eta), T=t-Re zeta, eta=-Im zeta=gamma(s)n^2+O(n^3),
with b nonzero and |gamma| bounded below on the stated patch.
For n>0 the phase one-form is exactly

    alpha=d arg b+(T d eta-eta dT)/(T^2+eta^2).

It is locally integrable up to the wall: its t derivative has bounded
t integral, its n derivative has O(n log(1/n)+n) t integral, and its
s derivative has O(n^2 log(1/n)+n^2) t integral. The regularized
one-form beta_e=|U|^2 alpha/(|U|^2+e^2) therefore converges in L1.
The wall trace of its second summand, in tangential distributions, is

    -pi sign(gamma(s)) delta(t) dt.

Consequently the candidate limit two-form is

    delta(n) dn wedge d_Gamma arg b_0
       +pi sign(gamma(s)) delta(n)delta(t) dt wedge dn.

The second term corresponds to a half-vortex line, with tangent
oriented by grad t cross grad n. This records all unit and root-shift
dependence through the exact factorization. Uniform total variation
and pairing against the actual weak Newton potential remain to be
proved in PROOF.md.

For the canonical w=R_-f_a (not a free response), set
C=w grad(bar U)-bar U grad w and extend it by zero. At positive e,

    div C0=f_a bar U-t_a bar r delta_Gamma+,
    curl C0=2 1_Omega grad w cross grad bar U,
    C0=curl A_w+grad V_w,
    integral C0.beta_e=integral A_w.omega_e-integral V_w div beta_e.

An independent pointwise algebraic simplification, with D=|U|^2+e^2,
g=w/U off the zero set, and J=Im(bar U grad U), is

    C.beta_e=-J.grad(w bar U/D)
       +e^2 g J.grad(|U|^2)/D^2-2i g |J|^2/D.

This suggests a whole-source dependence test after controlling the
regulator term. No limiting identity or sign conclusion is asserted
here before the complete estimates are supplied.
