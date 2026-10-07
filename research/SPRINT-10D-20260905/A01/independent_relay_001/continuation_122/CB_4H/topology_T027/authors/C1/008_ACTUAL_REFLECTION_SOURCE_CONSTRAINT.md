# A source-specific reflection constraint on the same cap pair

CLAIM_ID=C122-C1-REFLECTION-004, version 001. Scope: the exact GEOM-003 pair in 006–007, or any smooth nonempty connected-boundary mirror pair under the same hypotheses below. AUTHOR proof only. This is a necessary condition, not the missing propagation theorem.

## Statement

Let M reflect through the plane perpendicular to the original d through the origin. The cap pair satisfies D_-=M D_+. Let U_+,U_- be its TWO actual total fields for the same original p=exp(ik d.x). Assume R=0 on the fixed enclosing Sigma. Then every nonempty physical discrepancy pocket Q of either member has at least FOUR real-linearly independent Dirichlet k^2-eigenfunctions, all induced by these same two actual fields and their reflected evaluations. Moreover their two standing-wave combinations have prescribed opposite reflection parities on O. No parity is inferred on H.

The reflected fields are mathematical functions formed from the two prescribed actual responses. This does not authorize another physical illumination, a free loading, extra measured data or a replacement target.

## Domains and complete derivation

On G_+ define

    u(x)=U_+(x),     v(x)=U_-(Mx).

The second evaluation is legal because M maps G_+ onto G_-. Both fields vanish on the WHOLE boundary of D_+. The reflected scattered part remains outgoing: orthogonal reflection preserves the radius, radial derivative and outgoing Sommerfeld expansion. The incident terms of these mathematical fields are respectively exp(ik d.x) and exp(-ik d.x). Define on this same G_+

    A=(u+v)/2,       B=(u-v)/(2i).

Their incident terms are the real functions cos(k d.x) and sin(k d.x); their scattered parts are outgoing linear combinations of the prescribed two scattered fields. No field is evaluated in material.

Let K=R^3\O and Q be any connected component of int(K)\cl(D_+). Reflection maps O to itself because it preserves the union of the materials, and maps the corresponding minus pocket to a plus pocket. Original R=0 gives U_+=U_- on O by G001. Reflecting gives an equal-data pair for the two reflected fields as a LOGICAL consequence. The complete G002 zero-boundary/Lipschitz-extension argument therefore puts BOTH u|Q and v|Q in H_0^1(Q;C), with the weak Dirichlet k^2 equation. Their linear combinations A,B and four real/imaginary parts belong to the real eigenspace. This includes the full H and all opponent-material lens cells of Q.

Suppose real a,b,c,e satisfy

    a Re A + b Im A + c Re B + e Im B = 0 on Q.

Interior continuation in the connected own exterior G_+ propagates this REAL Helmholtz identity throughout G_+. Along x=t d, as t tends to infinity, it becomes

    a cos(kt)+c sin(kt)+O(1/t)=0.

The two phase sequences kt=2pi n and kt=pi/2+2pi n give a=c=0. The remaining identity is

    Im(b A+e B)=0 in G_+.

Let T=b A+e B. It is real-valued and has real incident term b cos(k d.x)+e sin(k d.x). Its scattered part is therefore also real-valued and outgoing. A real-valued outgoing Helmholtz field must be zero: in r(partial_r s-ik s)->0, its imaginary part gives k r s->0; its full far field is zero, and the read Rellich/continuation proof gives s=0 throughout G_+.

Consequently T equals the entire standing plane b cos(k d.x)+e sin(k d.x) and vanishes on the WHOLE physical boundary. If (b,e) is nonzero, this plane's zeros are a discrete family of parallel planes. Connectedness of the compact smooth boundary would force its d-coordinate to be a single one of those discrete heights. A nonempty bounded smooth three-dimensional material cannot have its whole boundary in one plane: the maximum and minimum d-coordinates of its closure would both have that value, forcing zero interior. Thus b=e=0. The four real eigenfunctions are independent. This proves the multiplicity lower bound without a simple-eigenvalue, nonresonance, incoming-L2, or arbitrary-density assumption.

On O let U be the common original-p field. Since M O=O,

    A(x)=(U(x)+U(Mx))/2,     B(x)=(U(x)-U(Mx))/(2i).

Therefore A(Mx)=A(x) and B(Mx)=-B(x) on O. These are actual imposed Cauchy-data relations on exposed faces, not independently selected eigenfunction phases.

## Hidden mismatch retained exactly

Both A and B are defined on H, but the above parity need not hold there. Put h=U_+-U_- on H, where M H=H. Direct calculation gives

    A(x)-A(Mx)=(h(x)-h(Mx))/2,
    B(x)+B(Mx)=(h(x)+h(Mx))/(2i).

By 005–007, h is not zero on any open subset of H. In particular BOTH prescribed parity relations cannot propagate from O to all of H. The two displayed defects are linked to the two original actual fields; they cannot be set to zero by free choice of chamber coefficients.

## First unsupported step and practical limit

Four independent eigenfunctions do not contradict the general Dirichlet spectrum, including the axisymmetric subspace relevant here. No bound below four has been proved for these actual comparison pockets, and no full Cauchy-data incompatibility has been shown. Turning the multiplicity requirement into a general exclusion would repeat the prohibited unjustified simplicity/nonresonance shortcut.

The concrete unpaid question is whether the actual exposed parity/Cauchy data can coexist with these REQUIRED hidden parity defects and the whole-wall original-p scattering conditions. This refines the frozen arrow in 007 but does not prove it. C2 should attack that compatibility directly rather than generate a freely loaded four-mode eigenspace.

## Dependency and reproducibility record

Complete used sources: G001 Rellich/UCP and G002 arbitrary-pocket/H01 proofs listed in 002; own derivation above; exact reflected geometry of 006–007. G003–004 are the nearest two-dimensional predecessor. The current C107 targeted heading query returned other four-dimensional-kernel material but has not established a novelty comparison. No claim of firstness or absence from the historical corpus is made. This is a self-contained author reconstruction of the stated source-specific consequence.

Reproduce by checking reflected domains first, whole-wall zeros second, H_0^1 provenance third, and independence at infinity last. No unobserved backend identity, verifier result, numerical scattering or formal proof is asserted.
