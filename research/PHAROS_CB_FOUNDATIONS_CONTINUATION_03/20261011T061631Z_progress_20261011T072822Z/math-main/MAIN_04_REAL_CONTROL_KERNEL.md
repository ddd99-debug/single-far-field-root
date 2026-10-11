# Main derivation04 — rigid translations and the actual real control adjoint

2026-10-11T07:21Z. UNVERIFIED main synthesis for the newly assigned N boundary-control probe. These are consistency constraints and a precise residual operator, not a uniqueness theorem or an accepted fact.

Fix an actual hypothetical strictly nested matched pair at the original k,d. Write U for the inner obstacle's total field on its full connected exterior, q for its inner material-normal derivative, and r for its outer-wall derivative. Equality identifies U=0 and r=q_+ on the complete outer wall; this is used only at the matched base point. A real inner normal speed h produces an outgoing Euler derivative v_h with trace -h q. Let P(x,y)=partial_nu_y G_-(x,y). With L Phi=-delta and material normal into fluid,
  v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
  A h(x)=Im(conjugate(r(x))v_h(x)), x in Gamma+.
The smooth positive wall separation makes this a smoothing integral map between any fixed finite Sobolev orders. It is real-linear. Its compactness alone gives no range bound from below.

## Rigid translations necessarily survive

Translate BOTH original obstacles by t b, b real. The actual total fields obey
  U_(D+t b)(x)=exp(ik t d·b) U_D(x-t b).
The original incident wave is unchanged by the displayed compensation. Both translated scattered far fields acquire the same factor exp(ik t(d-theta)·b), so a hypothetical equality persists, although the common data usually change. The derivative is
  v_b=ik(d·b)U-partial_b U.
Its incident contributions cancel exactly, making v_b outgoing. Its inner trace is -(b·nu_-)q. Its outer trace is -(b·nu_+)r, since U=0 there. Hence
  A(b·nu_-)=0,
with the smooth real outer velocity h_+=b·nu_+ satisfying the full wall equation, including r=0. The map b↦b·nu_- is injective: the height in a nonzero direction b attains a maximum on the smooth compact boundary, where the normal has a nonzero b component. Thus A has at least a three-dimensional real kernel under the matched hypothesis.

Consequences: injectivity of this full first-order matching map is not a plausible general producer. Any claimed rank statement must quotient these known motions or formulate a different map. Moreover, even injectivity after that quotient would show at most local rigidity of matching pairs, not absence of an isolated pair. It cannot turn C023's fixed-data finite fiber into a same-data deformation.

## Exact real adjoint as a field with the other complete wall retained

For a real smooth test z on Gamma+, use real L2 pairings. Fubini, justified by separation, yields
  integral_Gamma+ z A h = integral_Gamma- h A^t z,
  A^t z(y)=-Im(q(y) partial_nu_y W_z(y)),
where
  W_z(y)=integral_Gamma+ z(x)conjugate(r(x)) G_-(x,y)dS_x.
The outgoing Green reciprocity G_-(x,y)=G_-(y,x) is bilinear, not sesquilinear. W_z has zero inner trace, is outgoing at infinity, and satisfies
  L W_z=-z conjugate(r) delta_Gamma+
in the inner exterior. The adjoint annihilator is therefore the inner-boundary phase-locking condition Im(q partial_nu W_z)=0, together with the COMPLETE source on Gamma+. It is not a homogeneous field on all G_- and its outer derivative jump cannot be dropped.

This is a useful comparison with C054's source-variable argument: there the real-analytic phase identity lives on an open fluid set and can be continued to infinity. Here it lives on a merely smooth boundary; the full opposite-wall source remains. No continuation of that phase identity has been proved. The source can also degenerate where r=0; no division by r is made.

## Reading and present use

Main personally read C054 P.md lines1–180, including §§1–11 and only the initial part of Appendix F, at fixed source ref35219379611d7b9d278a77239e939e99072511fc. The full Appendix F has not yet been reconstructed by main. Sub12's advice and current accepted facts do not establish a new real-control rank theorem. max round6 is independently developing the full mapping/critical-zero analysis; the formulas here are consistency checks to compare with its eventual report, not an authorized fact dependency. No mathematical computation or new physical construction was used.

## Complete-wall constant adjoint mode (additional derivation07:26UTC)

There is also a forced cokernel direction, which prevents a naive dense-range conclusion. The shell Green identity for the ACTUAL pair U and v_h, with material normals retained, gives
  integral_Gamma+ conjugate(r) v_h
   = integral_Gamma- conjugate(q) v_h
   = -integral_Gamma- h |q|².
Both U traces vanish, while the inner outward shell normal is -nu_-. Taking imaginary parts yields
  integral_Gamma+ A h =0
for every real h. Thus the constant real function1 lies in ker A^t, independently of the critical zeros of r.

This mode can be read directly in the source representation. Let W equal conjugate(U) on the shell and0 in G_+. It is continuous with zero trace across Gamma+, is outgoing (indeed compactly supported in the inner exterior), vanishes on Gamma-, and has
  L W=-conjugate(r) delta_Gamma+.
The fixed inner-domain outgoing uniqueness identifies W=W_1. Its inner derivative is conjugate(q); hence A^t1=-Im(q conjugate(q))=0. The source on Gamma+ is essential to this equality, rather than a negligible correction.

This is another automatic two-wall conservation identity, not a new separator. It does, however, rule out two overly strong probe conclusions at once: A cannot be injective because of translations, and its range cannot be dense in the full real L²(Gamma+) because of the constant annihilator. Any useful estimate must retain these directions and explain how a quotient conclusion returns to the prescribed source. It does not imply that A is Fredholm; the cross-wall map is smoothing/compact on fixed Sobolev scales.
