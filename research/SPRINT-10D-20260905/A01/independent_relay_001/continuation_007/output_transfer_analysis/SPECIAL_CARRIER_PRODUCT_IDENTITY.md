# Exact explanation of the z=b cancellation

This supporting identity was suggested by azimuthal_audit during direct
coordination and independently checked here. It is not a cancellation
claim about N. It explains the vanishing c_1 and positive c_2 of the
complete output-transfer theorem by a separate exact coefficient identity.

The convergent plane Legendre series and its termwise derivative give

    exp(-izt)=sum_(l>=1) (2l+1)(-i)^(l-1) j_l(z)/z *P_l'(t).

This also follows directly from the exact 0F1 projection in the main
proof, so no additional expansion premise is needed. At every
sufficiently large index define

    M_l=[b j_l(b)y_l(b)]/[a j_l(a)y_l(a)].

Its denominators are nonzero there. At these indices one has exactly

    nu_l [(2l+1)(-i)^(l-1)j_l(b)/b]
       =xi^2 M_l [(2l+1)(-i)^(l-1)j_l(a)/a].

Thus V exp(-ibt)=xi^2 M exp(-iat) modulo finitely many modes, where
M acts on the complete output expansion. If some low j_l(a) is zero,
the undivided left-hand side is kept and placed into that finite
polynomial. In particular no division by the resonant j_1(a)=0 is
made in the actual two-sphere setting.

The convergent regular and irregular Bessel series, with the whole-tail
bounds of the main proof, yield

    R j_l(R)y_l(R)
       =-1/(2l+1) [1+R^2/(2l^2)+O(l^-3)].

To see the cancellation explicitly, the first regular correction is
-R^2/[2(2l+3)] and the first irregular correction is
+R^2/[2(2l-1)]. Their sum is
2R^2/[(2l-1)(2l+3)]=R^2/(2l^2)+O(l^-3).
The R^4 coefficients at order l^-2 are 1/32+1/32-1/16=0;
terms of degree at least R^6 have magnitude O(l^-3) for fixed R
by the proved full series estimates. Therefore

    M_l=1+(b^2-a^2)/(2l^2)+O(l^-3).

There is no 1/l term. On the forward ray for exp(-iat), the same
whole Poisson-summation estimates used in the main proof show that
the l^-2 multiplier contributes 1/(a^2T^2)+O(T^-3), relative to
exp(aT). Finite polynomials are exponentially negligible there.
Consequently

    V exp(-ibt)(iT)
      =xi^2 exp(aT)[1+(b^2-a^2)/(2a^2T^2)+O(T^-3)],

in agreement with c_1=0 and c_2=(1-xi^2)/(2xi^2)>0.
This exact regular-irregular product identity shows why a leading
coefficient transport alone would miss the first surviving correction.
