# B hostile check of lead current / relative-flux formulas

Read exact lead/CURRENT_AND_RELATIVE_FLUX.md at approximately 2026-10-02 15:06 UTC. This is an author cross-check, not a fresh nonauthor audit.

The signs in equations (1), (3)–(7) are correct with the declared material-to-fluid normals and far field exp(ikr) f/(4 pi r). In particular exterior integration gives Im integral(conj(F) Lambda_out F)=k ||delta_f||²/(16 pi²); hence Im integral(conj(q_plus)F) is positive, while Im integral(conj(q)F)=0. The total field is never treated as outgoing.

For the off-root check, let C=Tr_+ P_- and D=partial_nu+ P_-. Full shell Green identity, with outward shell normal -nu_- on the inner wall, gives

    C* q = a + D* F,     a=partial_nu- U_-.

Consequently, for L(h,t)=-C(a h)+q t and real h,t,

    L*(i q) = (Im(conj(a) D*F), 0).

This yields exactly lead equation (7). At F=0 it reduces to a genuine annihilator; away from zero the displayed defect must remain. No conclusion that iq exhausts the adjoint kernel follows.

Because w_h is outgoing outside the outer material, D=Lambda_out C. Thus C*q_plus=a+C*(Lambda_out*−Lambda_out)F. This recovers the source-correct derivative of the relative radiation norm in (6). Its strict nonnegativity is a useful hostile test of a scalar sign-bracket mechanism; it is not a bound controlling the physical shape norm.

Scope: PRE-N2 MASTER_DERIVATION and PREN2_MEMBERSHIP_AUDIT have now been read with the root provenance manifest. Their q-identity is an antecedent independently rederived here. No Schur membership or mixed-DN spectral statement is used to infer collision, and no historical density distinction is counted as new research.

B independent checkpoint: CHECKPOINT_01.md specifies a triaxial actual inner obstacle and complete remote triaxial trial walls. Work continues on an actual-residual cost theorem and a smooth q-zero-patch countertest; neither relies on this scalar conserved-current identity as its entire result.
