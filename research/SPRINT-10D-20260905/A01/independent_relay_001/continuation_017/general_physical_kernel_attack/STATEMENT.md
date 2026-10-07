# Exact physical obstruction to the proposed kernel-regularity bridge

Status: AUTHOR_CANDIDATE / NOT_FRESH_VERIFIED. The original fixed-plane-wave uniqueness problem is UNRESOLVED. No native/helper/verifier was invoked by this bounded preparer.

For a smooth sound-soft obstacle D, define F_D g as the complete complex far field for the incident entire Helmholtz solution

    v_g(x)=<g(omega), exp(ik x dot omega)>.

The bracket is linear distributional pairing, without a conjugation. For a finite measure this is the ordinary integral. The far-field convention is u^s(r theta)=exp(ikr)F_D g(theta)/r+O(r^-2).

**T1 (counterexample to stronger regularity).** For every fixed k>0, the explicit positive antipodally invariant finite atomic probability measure g in PROOF.md has two different bounded star-shaped open sets D1 strictly contained in D2, with real-analytic boundaries and connected exteriors, such that

    F_D1 g = F_D2 g = 0,
    g not in L2(S2), and g not in C-infinity(S2).

Both scattered fields are exactly zero. Their total fields vanish on their ENTIRE respective boundaries. Thus the statement that every distributional kernel element of every physically realized difference F_D1-F_D2 is L2 or smooth is false. In fact the same g belongs separately to both distributional kernels F_Dj.

The measure is a sum over a completely specified 2048-by-2048 spherical grid, with exact positive trigonometric weights. No large numerical table or fitted boundary is an input. The exact boundaries are the unique radial zero graphs in the bands |k|x|-pi|<1/4 and |k|x|-2pi|<1/4. Uniform analytic inequalities establish their existence and regularity.

**T2 (general physical interface, not a uniqueness claim).** GENERAL_PHYSICAL_BRIDGE.md derives an exact boundary-system formulation for arbitrary admissible D1,D2, without nesting or boundary-connectedness assumptions. It also derives the time-reversal kernel action

    g -> J conjugate(S_D g),  S_D=I+ik F_D/(2pi),
    (Jg)(omega)=g(-omega).

If delta_d belongs to ker(F_D1-F_D2), this gives another kernel element delta_-d plus a smooth density. It does not say that each kernel element has antipodally paired atomic support. The explicit remaining assertion needed to exclude delta_d is given at the end of that file.

**Not claimed.** T1 uses a standing superposition of many plane waves, not the prescribed single coefficient-one plane wave. It is therefore NOT a counterexample to the original inverse obstacle problem. T2 does not prove exclusion of delta_d, global uniqueness, an elliptic angular far-field estimate, or any new formalized result. Nested examples suffice to disprove the universal stronger bridge; the general interface itself covers nonnested and disconnected obstacles.
