# Exact exclusion at the ORIGINAL already specified T037 instance

This packet corrects input scope. No old packet, family selection or report is edited, and no prior review is a correctness premise.

Fix the original k>0,d and coefficient-one p=exp(ik d.x), FF4 as s=exp(ikr)F/(4pi*r)+O(r^-2). Use EXACTLY the integer already specified in old_instance_source/authors/A/PROOF.md Lemma4, SHA256 5eba216fcaf9843111b7c3706041216caf86eff0587300c1200a09972ea94a19:

    n_old=ceil(A0/pi)+1, a=pi*n_old, b=a+pi,
    A0=max(A_rank,100000,32,8M).

All constants and A_rank are the exact old definitions restated in this packet PROOF section1 and bound to complete P2/P3 bytes. This is not a new choice of radius and is NOT n_new in the unchanged packet001/FAMILY_FREEZE.json.

Set j0=0, j_i=floor(sqrt(1+4*i*n_old*pi^2)/2) for i=1,2,3, epsilon_i=(-1)^(j_i+1). For REAL z with |z|1<=4/a, let f_z=sum epsilon_i*z_i*P_(j_i)(d.omega). Inner material is r<(a+f_z)/k; outer is the fixed ball b/k. These are the SAME old instance, with the same true complete original-plane scattering problems and only the scattered parts outgoing. Let A_l=kF_l/(4pi), H_l=A_l(inner)-A_l(outer), Z1={|z|1<=4/a,H0=H1=0}, and Z2={z in Z1:H2=0}. Full physical axial symmetry yields all m!=0 outputs zero without truncating the PDE.

Conclusions: Z1 is nonempty; every fixed old geometry protection (gap, support, positive reach, all-order smoothness, whole material/wall/exterior connectivity, ball topology and exclusive-ball differentness witness) remains; and for EVERY z in Z1,

    Re H2(z)<=-50/a^3, so |H2(z)|>=50/a^3>0 and Z2 is empty.

No root uniqueness, selected-root test, equation-count argument, physical radius limit, source change, new control or improved whole-farfield norm is asserted. This repairs coverage of the original old fixed family; it is not general CB/SC uniqueness, a full matched state or a counterexample. CB/SC remain unresolved. The erroneous T038 replacement freeze and its separately valid theorem stay preserved as records, with no claim they were the requested family.
