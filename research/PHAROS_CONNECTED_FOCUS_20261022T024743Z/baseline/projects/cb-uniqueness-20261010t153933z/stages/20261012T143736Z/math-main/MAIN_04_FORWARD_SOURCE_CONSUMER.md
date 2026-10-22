# Main04 — a finite signed source consumer and its exact remaining load

AUTHOR / UNVERIFIED synthesis. No new submission or task. The forward radiation-pressure mechanism is OLD: native memory563aaaa2c6cde54c already records its D_L version. Accepted ccec61f8b1a236b2 proof Section4 contains the complete outgoing-boundary identity and common translation formula used below. This note checks their use as a consumer for the new geometric estimate, not their novelty.

## 1. Recover the complete source sign, not a source-free approximation

Keep one ORIGINAL sound-soft exterior G_j, its material-outward normal nu_j, total U_j=p+s_j, q_j=partial_nu_j U_j, and original p=exp(ik d.x). Use FF4 normalization s_j=e^(ikR)F_j(omega)/(4pi R)+O(R^-2). For any outgoing homogeneous v with complete wall trace f, the full Green identity used in ccec Section4 is

    integral_Gamma_j f conjugate(q_j)
       =F_v(d)-i k/(8pi^2) integral_S2 F_v conjugate(F_j).     (F1)

Its proof is the Green representation plane term plus the outgoing/incoming Wronskian, not a missing incidence or independent illumination. In ccec this is proved for the original outer obstacle in the nested setting. Repeating this same single-exterior calculation for either X obstacle would be a reconstructed extension of that argument, NOT an enlargement of ccec's accepted statement by fiat. All needed original smoothness, complete zero boundary and own-exterior connectedness must hold. Here that extension is unverified.

The source-matched genuine translation derivative

    v=ik U_j-d dot grad U_j

has ZERO incident part and remains outgoing. Its full wall trace is f=-(d dot nu_j)q_j, and its far field is F_v=i k(1-d dot omega)F_j. Therefore(F1) gives

    integral_Gamma_j (d dot nu_j)|q_j|^2
      =-k^2/(8pi^2) integral_S2 (1-d dot omega)|F_j|^2.       (F2)

The right side is strictly negative for a nonempty original sound-soft scatterer: F_j cannot vanish identically (otherwise exterior Rellich gives s_j=0 and the nonvanishing unit plane would violate its wall trace), and its smooth far field cannot be supported only at the single point d. No imaginary derivative or source factor has been lost. For an equal-data pair both complete wall integrals equal the SAME negative number, not opposite numbers. Thus(F2) alone is not a two-obstacle contradiction.

## 2. How it could consume a geometric restriction

A sufficient new restriction would be

    integral_Gamma_j (d dot nu_j)|q_j|^2 >=0                 (F3)

for at least one original j, or another actual-pair inequality contradicting the common strictly positive forward loss in(F2). This specifies a real full-source target without demanding zero-order annihilation. It is not claimed that the two walls imply(F3).

X26's developing local inequality controls instead

    P_s=integral_localwall2 (-V dot n_2)|partial_n2 U|^2>0,

where n_2 is the local fluid integration normal and V is the chosen conformal normal dilation. In the lawful actual exterior side n_2=-nu_2, so the coefficient is V dot nu_2. Its positivity and local cap bound do NOT compare it with the full signed coefficient d dot nu_2 on the entire original boundary. The unobserved wall remainder and multiplier deformation are precisely additional loads. Equal far fields do not remove them.

One can smoothly extend the local V to the CONSTANT vector d near infinity and extend its scalar a to zero there. The exterior bulk then vanishes identically in the far region, unlike inward dilation's negative O(R^3) plane bulk. The exact stress identity becomes

    Q_d - integral_Gamma_j (V dot nu_j)|q_j|^2
       = integral_G_j B_(V,a),                             (F4)

with B_(V,a) the complete strain/mass/Delta(a) expression of MAIN01, supported in the finite deformation region, and Q_d the genuine constant-translation sphere flux. Both the unknown complete-wall remainder and the finite mixed/deformation bulk remain. A sign or absorption estimate for these on the SAME actual U is the specific unpaid arrow. Choosing a constant exterior vector therefore avoids one unbounded dilation defect but does not solve the transfer problem.

## 3. Scope and current decision

This is a consumer clarification within the existing X question. MAIN02's failure of a uniform all-mode radiation dual norm does not preclude(F2), because the source-matched derivative exploits the exact plane and its forward zero. Neither does X26's direct inward-dilation transfer failure rule out(F4). No new N input follows unless the actual original geometry controls the complete loads in(F4); no such input is proved here. N/X/CB/SC remain OPEN. No new actor, review, physical counterpair or mathematical computation was used.
