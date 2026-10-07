# Exact unmatched-pair jump terms and the limited claim being tested

This records the lead's scope check explicitly. The round2 proof does NOT apply the compact H_0¹ shell identity to an unmatched pair.

Let Omega=D2\cl(D1), F=U1|Gamma2, q12=partial_nu2 U1|Gamma2, and q2=partial_nu2 U2|Gamma2. For arbitrary actual nested fields, q12 and q2 are different quantities. The equality q12=q2 is NOT assumed. Gamma2 is in the true fluid of U1, so q12 is well-defined without extending U1 into its own solid.

## The shell-only extension would have the extra terms

Let z be U1 on Omega and zero elsewhere. When F is nonzero, z has a jump across Gamma2 and is generally NOT H¹. Its exact distributional source is

    (Delta+k²)z
       =q1 delta_Gamma1 - q12 delta_Gamma2
                         -div(F nu2 delta_Gamma2).       (A)

The double-layer distribution is defined precisely by

    <-div(F nu2 delta_Gamma2),psi>
         =int_Gamma2 F partial_nu2 psi.

Formula(A) follows directly from Green's second identity. Dropping its last term, replacing q12 by q2, or testing z as an H¹ function without F=0 would be false.

## The actual exterior difference cancels those jumps

Let h be U1-U2=s1-s2 in G2 and zero in D2. Its actual outer-wall trace is F, and its derivative in direction nu2 is q12-q2. Its distributional source is

    (Delta+k²)h
       =(q12-q2) delta_Gamma2 +div(F nu2 delta_Gamma2).   (B)

The normal for the exterior-domain integration at Gamma2 is -nu2, which fixes both signs in(B). Thus z+h is continuous in the H¹ trace sense and

    w=z+h=V1-V2,
    (Delta+k²)w=q1 delta_Gamma1-q2 delta_Gamma2.          (C)

Here Vj is the actual Uj extended by zero only through Dj, across its OWN zero wall. Each Vj is H¹ locally independently of any matching assumption. Both the derivative correction and double-layer term in(A) cancel exactly with(B); they were not omitted. Outside D2, w is the actual outgoing difference, not zero in general.

PROOF.md Lemmas1–2 use precisely(C), retaining its full exterior outgoing DtN term on Sigma_R. It is legitimate to apply arbitrary whole-space rotations to w because the correct wall sources rotate with it. There is no evaluation of Uj inside Dj and no free choice of qj.

## Scope of the physical sign countertest

The ellipsoid pair is defined independently of any matching hypothesis. Its ACTUAL fields give strictly positive real work for w=V1-V2. This refutes an UNCONDITIONAL assertion that nesting and original-plane loading alone force nonpositive real work for this globally defined actual response difference.

It does NOT refute a proposed inequality whose hypothesis includes f1=f2 or F=0. Under f1=f2, all-mode Rellich gives h=0, F=0, q12=q2, and(C) becomes exactly the compact H¹ shell identity from round1. The positive-sector inequality still holds conditionally, but the low-sector compensation sum rule remains compatible with it. No actual same-data pair has been supplied, and no arbitrary shell eigenfunction is presented as a unit-plane field.

The first open arrow remains an independent original-plane estimate, under hypothetical equality, preventing the necessary negative low-sector compensation. The current strict physical test only rejects dropping that additional hypothesis from a hoped-for sign theorem.
