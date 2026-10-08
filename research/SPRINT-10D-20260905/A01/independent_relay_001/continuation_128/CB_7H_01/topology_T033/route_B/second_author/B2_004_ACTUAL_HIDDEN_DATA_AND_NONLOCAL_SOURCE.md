# Return to the two actual hidden datasets and the original-p source equation

AUTHOR_RESEARCH. This file is part of the fixed-B004 test, not a new geometry. It gives a nonautomatic constraint on the actual hidden Cauchy data, its exact nonlocal source form, and the limit of using that constraint alone. The exterior parity exclusion is the separate complete author derivation B2_003.

## 1. Exact retained hidden Cauchy pair

Use B004's true connected hidden component

    H={1/2<r<sqrt(2), -b_epsilon(x1,x2)<z<b_epsilon(x1,x2)},
    Sigma_H={z=0, 1/2<r<sqrt(2)}.

Define g=U1|Sigma_H and h_H=partial_z U1|Sigma_H. The letter h_H is a field derivative; it is unrelated to the geometric height 2 sqrt(2). Reflection fixes the original p and gives exactly

    (U1,partial_z U1)|Sigma_H=(g,h_H),
    (U2,partial_z U2)|Sigma_H=(g,-h_H).                 (H1)

Thus the two values coincide but the two same-oriented derivatives differ by 2h_H. Both are actual solutions on their own fluids. No choice of a hidden eigenfield or density has entered.

## 2. The actual hidden derivative is nonzero on every open patch

Claim (author proof): h_H cannot vanish identically on any nonempty relatively open subset of Sigma_H, for any of the original k>0. In particular U1 and U2 are not equal on H. This claim does NOT assume farfield parity.

Suppose h_H vanished on one such open patch. The actual difference D=U1-U2 is defined and analytic in H. By (H1), both D and its z derivative vanish on that patch. All higher normal derivatives vanish there by the Helmholtz recurrence partial_z^2 D=-(partial_1^2+partial_2^2+k^2)D, and analyticity gives zero in a three-dimensional open neighborhood. Connected continuation inside H alone gives U1=U2 on H.

Now take the disk-rim point q=(1/2,0,0). The perturbation psi is zero near r^2=1/4, so b_epsilon=b there. Both sheets z=+/-b are tangent to z=0 at q and are infinitely flat along their joining rim. For 1/2<r close to 1/2 the gap is positive and belongs to the actual H. Equality on H and the true zero trace of U2 on its upper wall z=-b would make U1 zero on that secondary sheet. U1 already vanishes on its own lower wall z=b.

Set t=-z. The true U1 side near q is t>f(x1,x2), with f=-b. The secondary zero sheet is t=g_*=b>f on the open set A={r>1/2} in a sufficiently small horizontal neighborhood of q. This A accumulates at q, and f,g_* have the same value and tangent plane there. This is precisely C033_COMPLETE Lemma A, not the theorem about exposure to the unbounded E: a nonzero real Helmholtz solution smooth to and zero on t=f cannot also vanish on t=g_*>f over an accumulating open set when the two smooth graphs are tangent. Its complete proof is FULL read and uses the finite boundary-order lemma and the divided-difference jet, without a cone or a positive gap lower bound.

Apply that lemma to Re U1. Nontriviality on every own-fluid open set follows from the original coefficient-one plane and connected G1, exactly as in B2_003. This is a contradiction. The equality U1=U2 on H is impossible, so h_H has the asserted nonvanishing-on-open-patches property.

This proof does not continue either field into the opponent's material. The only continuation of the difference is INSIDE the real H. It supplies a concrete negative test for any attempted completion that silently identifies the hidden Cauchy data. It gives no pointwise sign, lower norm bound or nonvanishing at every individual point.

## 3. Actual nonlocal source constraint, with the sign fixed

Let nu_j be the outward material normal and q_j=partial_(nu_j)U_j on the whole Gamma_j. Put Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta. Let W_j be the own zero extension of U_j into D_j. Integration by parts against a compactly supported smooth test function gives

    (Delta+k^2)W_j=q_j delta_(Gamma_j).

Indeed the own-fluid outward normal is -nu_j and U_j=0, leaving +q_j times the test trace. Therefore

    W_j=p-S_j q_j,
    S_j q(x)=int_(Gamma_j) Phi_k(x-y)q(y)dS_y.          (S1)

For completeness the difference W_j-p+S_jq_j is a globally homogeneous Helmholtz distribution, smooth by elliptic regularity and outgoing outside a ball. The imaginary flux over that ball and the full outgoing expansion force zero farfield; continuation gives zero everywhere. Thus (S1) is for the actual q, not a prescribed layer solution. In material (S1) is only a mathematical source representation, never a physical homogeneous continuation of U_j.

Since the ORIGINAL incident p is independent of z, (S1) on the genuine interior fluid Sigma_H gives

    h_H(x)=-int_(Gamma1) partial_(x3)Phi_k(x-y)q1(y)dS_y. (S2)

Every observation x here is separated from Gamma1; the integral and derivative are ordinary smooth ones. Section 2 proves that this ENTIRE-wall original-p functional cannot vanish identically on any open subset of Sigma_H. It is a substantive constraint on the actual source, with the bad/sign-changing complex q1 retained. It is not imposed on an arbitrary density and is not inferred from mere support connectivity.

The complete exterior parity residual is, in the stipulated 4pi normalization,

    F1(theta)-F1(R0theta)
      =-int_(Gamma1) q1(y)
           [exp(-ik theta dot y)-exp(-ik theta dot R0y)]dS_y. (S3)

This uses the actual identity q2(R0y)=q1(y), including normal orientation, and all angles theta. B2_003 proves that (S3) is not identically zero for THIS fixed object. It does not evaluate one field in an opponent's solid or choose a favorable source sign.

## 4. Why a hidden correction cannot repair B004, and what remains open globally

On the opposite disk P, q1=q2 is exact, so the distribution q1 delta_(Gamma1)-q2 delta_(Gamma2) cancels there. On H the actual difference has the Cauchy pair (0,2h_H), with h_H nontrivial by section 2. These two facts coexist: cancellation on a common wall patch is not equality of the actual fields in adjacent hidden fluid.

If the entire original-p equation (S3)=0 held, its only immediate common-field consequence would be equality on E. In B004 that is already enough to produce the impossible exposed spherical germ of B2_003. Every contribution from the actual hidden sources is included in that germ and still solves homogeneous Helmholtz there; it cannot change the geometrically fixed positive mixed potential in (3) of B2_003. Thus the full same-data antecedent DOES close the parity equation in the negative direction for this object, without identifying the hidden traces.

The hidden nonzero functional (S2) ALONE does not prove (S3) nonzero. The missing implication would be that a nonzero hidden Cauchy defect must radiate through this complete actual two-source system. Rellich gives no such implication across the separating material, and no definite-sign pairing of the actual q1,q2 has been established. We do not substitute an arbitrary nonradiating source as a physical counterexample. B2_003 supplies a different decisive implication only because of B004's precise exposed spherical faces.

For an arbitrary CB pair avoiding those faces, there is no reduction to B004 and no established global source coercivity here. Full-CB same-data uniqueness and full-CB counterexample existence remain unresolved. In particular the new hidden constraint is not a whole-CB theorem, a source inverse, or evidence for positive realization.

## Reproduction and dependency scope

Check B004's actual reflection and hidden domain; apply interior Cauchy uniqueness on Sigma_H and then the exact C033 Lemma A at the rim with t=-z, f=-b and g_*=b. Independently check the integration-by-parts sign and the 4pi farfield expansion of Phi_k in (S1)–(S3). The proof uses no numerical evidence or service verdict. The precise unresolved arrow beyond this fixed geometry is the actual two-source global restriction without its exposed spherical-face hypothesis.
