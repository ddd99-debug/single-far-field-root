# Actual physical layer domain and accessible contact geometry

AUTHOR_RESEARCH. Finite calculations for the primary C151 mechanism. No new field domain is claimed.

## Statement and exact objects

Let Sigma=Gamma_D be the fixed compact smooth real source wall and q(Z,S)=(Z-S)^2.
Let E={Z in C^3 : q(Z,S) != 0 for every S in Sigma}.
This is open by compactness of Sigma. A physical layer sheet along a path in E means a continuous choice R(Z,S), smooth in real S and holomorphic in Z locally, starting from the positive real exterior root and satisfying R^2=q.
The relevant parameter cover may have monodromy; E alone does not select a sheet.
The original A0 disk-exclusion domain is a sufficient subdomain with the principal sheet. Its boundary includes cut events and is not automatically partial E.

On a compact path of E carrying that lift, q has a positive minimum and |Z-S| has a finite maximum. A ball of radius r with 2Mr+r^2<min|q|/2 continues every root by the near-one square root. The compact layer integral then defines both physical phases, with all their actual densities and plane terms, and the original germ matches on the initial open overlap.
This elementary result pays only paths for which the complete source-root lift exists and avoids every q zero.

## A relevant contact that can be proved, and its exact old scope

On the unmodified center of the inner cap, before translation, put h=h_mu in (0,b) and theta=(h+sqrt(h^2+e^2))/2>h. The two N strips are separated from eta=0, so this central source remains A+h nu+i theta t. All mu are retained.
The auxiliary path Z(y)=A+h nu+i y t, 0<=y<h, lies in the physical tube and has the original principal layer root.
At y=h, its full closed characteristic disk touches Dbar only at A: n>=0 with unique n=0 point A, by global support. Thus q(Z(h),A)=0, every other real source avoids the cut, and this is a genuine nonreal kernel contact approachable from the actual original layer domain.
It supplies the initial inner-cap source through the ALREADY paid compact A-leaf collar (the selected e is within the original buffer).
This is not a new missing interface: C150's original endpoint/leaf continuation already passes it. In particular the present preferred test cannot label this old contact as new progress.

## Why a generic rank-two contact cannot be a first root-free-domain boundary

Fix Z0 not real and S0 in Sigma with q=0. Write Z0-S0=x+i y; x.y=0, |x|=|y|=J>0.
The real map S -> (Re q,Im q) has differential -2(x_T,y_T).
If its rank is2 at S0, the real implicit theorem solves q(Z,S(Z))=0 for every Z in a full neighborhood of Z0. Hence Z0 is an interior point of the incidence cloud C^3\\E. It cannot be approached from E.
Consequently any nonreal contact at a boundary point of E must have real rank1 (rank0 is impossible by the next calculation), at EVERY contact of that boundary point.
This is a necessary accessibility test, not a construction of the boundary or proof that a given missing atlas point is on it.

## Exact quantitative tangential calculation

If d_Tq=0, x+i y=c nu with nu real unit, so q=c^2=0 forces Z0=S0, contrary to nonreality.
More quantitatively,
||d_Tq||_H^2=4(2J^2-(x.nu)^2-(y.nu)^2)>=4J^2.
The inequality follows by projecting the unit normal onto the real orthonormal pair x/J,y/J.
Rank1 is equivalent to (x cross y).nu=0, so nu lies in span_R{x,y}. The nonzero complex tangential derivative is compatible with rank1; it never gives a real two-variable inverse.

## Smooth simple incidence fronts are characteristic

This part is conditional on a regular simple contact front, not an assumption about arbitrary smooth D.
Take real coordinates (u,v) on Sigma at a rank1 contact. Choose a constant complex phase lambda so Im(lambda q_u) != 0 and Re(lambda q_u)=0 there. Eliminate u by Im(lambda q)=0, obtaining u=u(Z,v) in real target coordinates. Put g(Z,v)=Re(lambda q(Z,S(u(Z,v),v))).
At the contact g_v=0. If g_vv !=0, the implicit theorem supplies v=v_c(Z); define h(Z)=g(Z,v_c(Z)).
At the contact, source terms in dh vanish: the real part of lambda dq annihilates both tangent directions, and the imaginary equation accounts for u. Thus
dh=Re(2lambda (Z0-S0).dZ).
Its complex (1,0) conormal is a nonzero scalar multiple of Z0-S0. For the Helmholtz principal symbol p2(zeta)=sum zeta_j^2,
p2(partial h)=0.
Therefore the resulting smooth boundary of the root-free layer domain is characteristic, despite d_Tq !=0.
Degenerate contacts or multiple competing contacts are not asserted to have such a single smooth h; they cannot be silently discarded.

## Mechanism implication

Tangential nonstationarity does not supply the noncharacteristic-domain hypothesis of a holomorphic PDE continuation theorem. At the ordinary accessible simple front that hypothesis actually fails by the displayed exact symbol calculation.
This is not a proof that the actual field is singular. The already paid support contact is a direct example where the actual field crosses a characteristic layer-domain front using the additional Q-zero/Goursat or elliptic-real-form input.
For the next missing inner-disk slice, neither E-accessibility of a specified interface nor such a new Q interface has yet been proved. The complete old atlas remains available; a finite-atlas failure is not substituted for this missing proof.

## Reproducibility and exclusions

Differentiate q in real source and complex target coordinates, apply the ordinary real implicit theorem only where its stated rank conditions hold, and substitute the conormal in sum zeta_j^2.
No assumption on genus, analytic D, convexity of D, generic contact, or spectral invertibility is added.
No current argument proves a new ambient chart, a larger entire-class interval or a new Q middle.
