# G1 continuation02 — a whole-source budget for an exposed contact divisor

AUTHOR DERIVATION / UNVERIFIED. No submission or descendants. Same original
helper home and Stage08; the direct user cancellation of the old deadline
applies. This file is the developing principal mathematical body.

## First formula: a global source test rather than another cap coefficient

Let H=H_2(omega)>H_1(omega), h=H-H_1(omega), and let x_0 be any exposed
point of the original second wall. For a real unit e perpendicular to
omega and d, put Q=integral_Gamma1 |q_1|. The COMPLETE first-obstacle source
gives, on the entire complex strip |Im z|<h,

    F_e(z)=p_0-integral_Gamma1 Phi_k(x_0+z e-y)q_1(y)dS_y,
    p_0=exp(ik d.x_0),  |p_0|=1.                         (S1)

The complex kernel uses the analytic square root of
(x_0+z e-y).(x_0+z e-y), positive on the real axis. For 0<a<h,

    |F_e(z)|<=M_a:=1+e^(ka)Q/(4pi sqrt(h^2-a^2))
                                         (|Im z|<a).   (S2)

Let N=m+l be the genuine leading plane order in C30. F_e has a zero of
order at least N at zero, even when G_m(e)V_l(e)=0. The strip-to-disk map
z -> tanh(pi z/(4a)) and the elementary Schwarz lemma therefore give

    |F_e(R)|<=M_a tanh(pi |R|/(4a))^N.                 (S3)

For r_R=dist(x_0+R e,Gamma_1), the same COMPLETE source and the coefficient
one plane give |F_e(R)|>=1-Q/(4pi r_R). Consequently every actual exposed
divisor obeys, writing rho_R=tanh(pi |R|/(4a)),

    Q >= 4pi(1-rho_R^N)
                /[r_R^(-1)+e^(ka)(h^2-a^2)^(-1/2)rho_R^N].    (S4)

This is a concrete source cost for the actual contact order; no local
Helmholtz recurrence yields it. All q_1 components are retained. A full
proof, sharpened whole-source version, divisor/next-jet tests, and exact
remaining transition terms are being developed below. This first saved
formula is a candidate, not an accepted fact or a uniqueness claim.
