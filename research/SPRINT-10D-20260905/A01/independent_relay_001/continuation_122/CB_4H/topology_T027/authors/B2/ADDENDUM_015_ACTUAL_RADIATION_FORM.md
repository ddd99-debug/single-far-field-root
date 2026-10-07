# Completion of the one correlation test: exact full-radiation quadratic form

This is the norm counterpart of 014's wall and forward moments, not a new direction, new geometry or arbitrary-density counterexample. It uses the SAME actual torus U and the same full cutoffs already reduced exactly to the physical trace hT. It does not claim any inequality is false for the physical family merely because an abstract operator would not imply it.

Let P_D be the full outgoing Dirichlet solver on the current own fluid, F_D its complete far-field map under s=e^(ikr)f/r, and Lambda_D g=partial_nu P_D[g], with nu MATERIAL-outward. For smooth traces Green's formula over the whole exterior gives

    Q_D(g):=(1/k) Im int_Gamma bar(g) Lambda_D g
            =||F_D g||_L2(S2)^2.                    (N1)

The sign follows because the fluid's inner normal is -nu and the outgoing outer flux is k||f||^2. The identity extends by the full H^(1/2)-H^(-1/2) trace duality. Thus the positive radiation form is K_D=(Lambda_D-Lambda_D^*)/(2ik)=F_D^*F_D, understood as a form with that duality. This is not a new physical incoming load.

Now restrict to the ACTUAL source trace

    t=T|Gamma=-nu_z sigma,  sigma=partial_nu U,
    h|Gamma=cos(3phi).

The exact translation correlation pays only

    Q_D(t)=k^2 int_S2 (1-hat x_z)^2 |f(hat x)|^2 d hat x. (N2)

The genuine shear radiation after the COMPLETE cutoff cancellation is instead

    Q_D(ht)=<t,h K_D h t>.                          (N3)

The intended use of |h|<=1 as a contractive correlation would require, on THIS actual t,

    <t,(h K_D h-K_D)t><=0.                         (N4)

Positivity of K_D and the pointwise bound |h|<=1 do not imply N4; they do not compare a nonlocal radiation form before and after multiplication. No commutation of the whole exterior map with h has been proved. Even at b=0, rotational invariance commutes with rotations, not with a multiplication that moves m=0 to m=+/-3. At b!=0 the full C3 response couples all allowed angular sectors. This is the precise all-mode norm quantity missing from the proposed correlation argument. We have neither proved nor disproved N4 for the actual torus field.

The finite radius/shear attempt also needs a genuine mixed source form. For unit radius speed let g_a=-sigma/N, and let g_b=ht. Its full derivative radiation is F_D[dot a g_a+dot b g_b], whose squared norm is

    dot a^2 Q_D(g_a)+dot b^2 Q_D(g_b)
      +2 dot a dot b Re <g_a,K_D g_b>.               (N5)

Every factor is the current actual unit-plane response; no conormal coefficient is independently specified. The mixed term vanishes at b=0 by the complete angular-sector calculation in 014, but no useful finite-b sign or bound has been obtained. At distinct path times the actual F_D and source traces both change, so integrating a bound on a frozen T0 would not control the finite A2 endpoint. A9 retains those actual changed operators/fields and the full radius/shear interaction.

Finally, N4 alone would bound a derivative's norm, not its alignment with the actual target residual. The requested finite improvement needs the residual cross pairing and the quadratic increment on the SAME controls and complete response. That is not supplied by the translation factor, by the true but unsigned wall moment A5, or by N1's positive radiation form. No far-field norm is inverted into a stronger outer-sphere norm.

Outcome of this bounded attempt: the carrier cancellation and translation-field correlation are exact. After paying cutoffs, they leave the concrete physical forms A5, A8 and N3-N5, which have not acquired a useful sign/range estimate. Therefore no correlated finite gain is currently established on an honestly certified nonscreened range. This is the exact failure boundary of the proposed estimate, not a claim that arbitrary family parameters cannot match.
