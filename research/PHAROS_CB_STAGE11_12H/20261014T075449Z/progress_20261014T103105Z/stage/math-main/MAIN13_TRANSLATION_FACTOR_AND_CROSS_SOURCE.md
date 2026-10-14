# MAIN13 — complete bilinear versus Hermitian translation contraction

2026-10-14. Main AUTHOR_UNVERIFIED scrutiny of existing A03 FIRST_FORMULA,
not another assignment or fact. Original fields and source densities
remain. This identifies exactly which contraction is a universal kernel
identity and which retains an actual directional source term.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), S=Phi_k*, L=Delta+k^2, LS=-Id,
T_z=partial_z-ik(d.z), and z1,z2,z3 a real orthonormal basis. Compact
smooth auxiliary volume densities g,h first avoid distribution issues.
Use B(g,h)=int g S h (bilinear, NO conjugation), and
H(g,h)=int conjugate(g) S h. S commutes with all constant derivatives.
The two adjoints are different:

 T_z^t=-partial_z-ik(d.z),   T_z^*=-partial_z+ik(d.z).

Direct multiplication and |d|=1 give

 sum T_z^t T_z=-L,
 sum T_z^* T_z=-L+2ik T_d,   T_d=partial_d-ik.       (1)

Consequently the EXACT whole convolutions satisfy

 sum B(T_z g,T_z h)=int g h,
 sum H(T_z g,T_z h)=int conjugate(g)h
                           +2ik H(g,T_d h).         (2)

No radiation norm or sign is involved in the first equality. The second
retains the full outgoing kernel and its directional source moment;
one cannot exchange t and * to obtain a positive zero sum.

## Actual localized transverse cross-wall sources

Use the ORIGINAL exposed orthogonal edge, and compact smooth ambient
cutoffs a,b supported in a tube whose wall intersection is exactly that
edge. Put g=a q1 delta_Gamma1, h=b q2 delta_Gamma2. Both actual q_i
vanish on the edge because the actual field has normal order at least2.
No arbitrary densities or material fields are substituted.

The equalities can be defined by one common smooth ambient mollifier
and passed to the limit. In the overlap of the epsilon tubes around the
two transverse sheets, each q_i is O(epsilon); its mollified wall density
is therefore O(1). That overlap has volume O(epsilon^2) along the compact
edge, so BOTH contact integrals in(2) tend to zero. This proves the
contact conclusion without multiplying tangent surface distributions.
Transversality is essential; no other intersection class is included.

The original cross potentials and the first directional derivative have
absolutely integrable kernels. Near a pair of coincident edge points,
the difference coordinates are three dimensional (longitudinal difference
and the two transverse wall parameters), and |grad Phi_k|=O(R^-2).
The second differentiated kernel in the individual contracted terms is
O(R^-3), multiplied by q1 q2=O(R^2); it is integrable as well. The smooth
away-diagonal remainder is retained. Thus the regularized limits agree
with these complete cross-wall pairings, and(2) becomes

 sum B(T_z(a q1 delta1),T_z(b q2 delta2))=0,
 sum H(T_z(a q1 delta1),T_z(b q2 delta2))
     =2ik H(a q1 delta1,T_d(b q2 delta2)).            (3)

All cutoff derivatives are included inside T_z(a q_i delta_i). The
first row holds for ANY such localized sources and follows already
from L Phi_k=0 away from the contact diagonal. It therefore cannot by
itself be a new incompatibility of the matching pair. Substituting A03's
F1 into it is useful only if a new independent constraint on its COMPLETE
response/source terms is proved; the zero contraction alone supplies none.

The second row is not zero. Its right side is a specific full complex
directional moment. Its real part is -2k Im H(g,T_d h) and imaginary
part is 2k Re H(g,T_d h). Neither has an asserted sign. The relative
combination and parity-adjusted combination must retain their distinct
wall2 SUM column when applying these identities. No assertion is made
that diagonal self-pairings share the transversal contact limit; those
have their own singular contact terms and need their own complete bound.

This check preserves A03's intended full physical-column comparison,
including actual y_i, eta_i and hidden-fluid limitations. It rules out
only the algebraic shortcut from a bilinear factorization to a positive
Hermitian zero. General P-zero/N/X/CB/SC remain OPEN. No native call.
