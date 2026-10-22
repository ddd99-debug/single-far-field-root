# One-column time reversal closes without determining the operator

Fix the original real k>0 and d in S^2. Use the far-field convention
u^s(r theta)=exp(ikr)A(theta,eta)/r+O(r^-2) for the coefficient-one
incident plane exp(ik x dot eta). Set alpha=k/(2*pi), and define on
L^2(S^2,dS)

    (Fh)(theta)=integral_S2 A(theta,eta)h(eta)dS_eta,
    S=I+i*alpha*F,       (Jh)(theta)=conjugate(h(-theta)),
    H[h](x)=integral_S2 exp(ik x dot eta)h(eta)dS_eta.

For two original admissible sound-soft obstacles at the fixed k,d,
suppose their complete complex far-field columns agree:
A_1(theta,d)=A_2(theta,d)=a(theta). Then the known entire incident field

    q(x)=exp(-ik x dot d)-i*alpha*H[Ja](x)

has total field conjugate(U_j(x;d)) in the jth exterior and has common
far field Ja. In generalized density notation its incident density is
g=delta_-d-i*alpha*Ja. The reciprocity/unitarity data operation

    a known direct pair Sf=w gives S(Jw)=Jf

is an antilinear involution on incident data. Starting with
S delta_d=delta_d+i*alpha*a, and allowing this operation and complex
linear combinations of known direct pairs, its direct-input closure
is exactly span_C{delta_d,g}. This span contains no nonzero L^2 density.
This is a statement about the specified closure operation, not a claim
that every logical consequence of physical realizability has been listed.

Moreover, for the same k,d there exist two distinct abstract operators
F_1,F_2 on L^2(S^2) such that both are compact, normal, injective with
dense range, and have jointly real-analytic kernels obeying reciprocity
A_j(theta,eta)=A_j(-eta,-theta). Both S_j=I+i*alpha*F_j are unitary and
satisfy S_j^*=J S_j J. They have the same nonzero d-column but different
(-d)-columns. Their common-input equality space in L^2 has codimension
one, hence contains no dense incident family.

The operator construction is auxiliary and is not asserted to be the
scattering operator of any obstacle. It refutes propagation from the
listed abstract operator properties and one column to a dense incident
family. It neither supplies an original physical equal-data pair nor
proves original obstacle uniqueness.
