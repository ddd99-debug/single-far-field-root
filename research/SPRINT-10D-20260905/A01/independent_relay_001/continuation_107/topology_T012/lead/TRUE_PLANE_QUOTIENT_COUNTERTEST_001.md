# Exact countertest of a two-coordinate response ansatz

AUTHOR_RESEARCH diagnostic on the selected actual geometry. This is not a theorem excluding equal far fields, not a correction estimate, and not a main contribution or eligible verification packet. It tests one tempting exact reduction before its use. Prior comparison remains separate.

Use the exact a,w,psi,F and unit plane p=exp(iZ) from ACTUAL_GEOMETRY_AND_SOURCE. For either h=4 or h=8, let U be its ACTUAL sound-soft total field. A putative complete transverse reduction would write

 U(X,Y,Z)=exp(iZ) T(w(X,Y), zeta),  zeta=Z-psi(X,Y),

with one C2 complex function T, at least throughout {w>h}. This retains the actual plane phase; it is not a change of incidence. The region {w>h} is entirely in the true fluid for every zeta, so no field is read inside solid. The ansatz asserts equality of the quotient at all points on each planar w-level; this is an extra hypothesis, not implied by the two-loop geometry.

## Exact transformed equation

Put s=X^2+Y^2, A=|grad w|^2, B=Delta w, C=grad w dot grad psi, D=|grad psi|^2, with planar gradients. Directly applying Delta+1 to exp(iZ)T gives

 A T_ww + B T_w - 2 C T_wzeta + (1+D)T_zetazeta
                   +(2i-Delta psi)T_zeta=0.                 (1)

No wall normal or outgoing part has been deleted. The exact coefficients are

 A=s^2/a^4+4ws/a^3-4w/a,
 B=4s/a^3-2/a,
 C=XY(s-a^2)/a^4 + X^2(s-2a^2)/(5a^4)+Ys/(7a^3),
 D=s/(4a^2)+X^2/(25a^2)+XY/(5a^2)+X/(7a)+1/49,
 Delta psi=1/(5a).                                         (2)

For A one uses X^2=(s^2-4a^3 w)/(4a^2); the other identities follow by differentiating the displayed polynomials. These are exact identities, not finite-mode sampling.

## Four actual points force omitted degrees of freedom

Fix w>h and zeta, and choose X,Y both nonzero on that planar level. The four points

 (epsilon X,eta Y,zeta+psi(epsilon X,eta Y)), epsilon,eta in {+1,-1},

all lie in the actual exterior. Under the ansatz the T derivatives in (1) agree at all four. Take the X-odd/Y-even character average of (1). Its only surviving coefficient is X/(7a) from D, giving

 (X/(7a)) T_zetazeta=0.

Take the X-even/Y-odd average. Its only surviving coefficient is Ys/(7a^3) from C, giving

 -(2Ys/(7a^3)) T_wzeta=0.

Thus T_zetazeta=T_wzeta=0 for every w>h,zeta. This conclusion does NOT assume that the actual obstacle or Laplacian is invariant under the nonrigid shear/reflections; it comes from explicitly comparing all coefficients of the assumed quotient ansatz at four actual fluid points.

The even equation is therefore

 (s^2/a^4+4ws/a^3-4w/a)T_ww+(4s/a^3-2/a)T_w
                      +(2i-1/(5a))T_zeta=0.                 (3)

At fixed w>0 the planar level admits a nonempty interval of s with X,Y nonzero: X^2=(s^2-4a^3w)/(4a^2) and Y^2=s-X^2 are both strictly positive between their two endpoint values. Equation (3) is a polynomial identity in this interval. The s^2 coefficient first gives T_ww=0; its s coefficient then gives T_w=0; its constant term gives T_zeta=0. Consequently T is constant on (h,infinity)xR.

Hence U=C exp(iZ) on a nonempty open true-fluid set, and interior unique continuation extends this equality through the connected actual exterior. On its nonempty whole wall U=0 while exp(iZ) never vanishes, so C=0. This would make U=0 throughout the exterior, contradicting U=p+s with unit plane and outgoing s=O(1/r). The ansatz is impossible for either actual response.

## Meaning and remaining arrow

Even after retaining the exact plane phase, the full actual response cannot collapse to a function of the two displayed cross-sectional coordinates. Thus an exact two-coordinate/common-loop-amplitude model is not available for this geometry. The full longitudinal/angular dependence is physical, not a removable average error. This is a strict countertest of that particular reduction; it says nothing about feasibility of independent real whole-wall changes with all degrees retained. It proves neither R nonzero nor unreachable, supplies no useful nonlinear correction cost, and does not close P1/P2/D as required by the current stage. The next task remains the actual full response and real source-specific range.
