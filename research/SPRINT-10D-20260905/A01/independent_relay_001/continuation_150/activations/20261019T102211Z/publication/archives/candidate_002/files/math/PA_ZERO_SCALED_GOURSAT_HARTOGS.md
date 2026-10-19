# Finite-contact endpoint: scaled Goursat charts and a paid Hartogs figure

AUTHOR_RESEARCH. This draft is outside frozen review_001 and inherits no verdict. The review_001 R/G/L acceptance is used only for its exact physical tube, zero-label, and proved coefficient construction. This document gives a new proposed quantitative application, with all scales checked below. Original P, both actual fields, original support plane, original M and target t are unchanged. Auxiliary real support feet and directions occur only in the source construction.

## Proposed statement

Let Y0=(a0,0,0), A=Re a0>0, be an original physical root endpoint, in its support-null coordinates. Assume P_a(Y0)=0 and chi(Y0)!=0. Then P_s(Y0)!=0. The actual two-phase Helmholtz fields on

T={Re a>0, Re b>0, Re a Re b>(Im s)^2}

have compatible full ambient holomorphic Helmholtz extensions near Y0, vanishing on the actual local Q. The proposed proof treats every possible finite a-contact m=2,3,4 and makes no assumption on P_b. It does not treat P_a=chi=0, prove whole-M coverage, connect Xi, or claim a new middle arrival. C0!=0 remains necessary for consumption of the old short carrying history.

## 1. Actual local zero component

Write Q as s=psi(a,b), using P_s(Y0)!=0. In real coordinates a=a0+u+iv, b=x+iy, put

g=x Re a-[Im psi(a,b)]^2.

At the origin g_x=A>0. Choose a small real rectangular graph box with g_x>=A/2, positive Re a, and opposite signs on its x end faces. The other three widths can be decreased after choosing the x width. Its intersection with T is the connected epigraph theta(u,v,y)<x<e, where theta>=0 is the unique zero of g. The incoming physical lift is in this box for tau<1 close to one and carries a Q-open zero germ, by accepted R. Holomorphic identity therefore labels this entire local Q portion zero for both actual phases. All constructions below lie in this fixed graph box when delta is sufficiently small.

## 2. A complete circle of boundary null leaves

Fix a positive real delta. In the original coordinates set

Psi(a,B,zeta)=(a,B-zeta^2/(2A),zeta).

This is a holomorphic coordinate map with Jacobian one. Let B_ref=delta^2/(2A). For zeta=delta exp(i theta) define

Y_ref(theta)=Psi(a0,B_ref,zeta).

Here b_ref(theta)=B_ref-delta^2 exp(2i theta)/(2A) denotes its original b coordinate; it is different from the real scalar B_ref.

Exactly, Re a Re b-(Im s)^2=0 at Y_ref, because

A Re b=delta^2(1-cos(2theta))/2=delta^2 sin(theta)^2.

Also Re a=A>0. Thus the full circle is on the same boundary of the actual common support tube.

Each point has a real support-foot representation Y_ref=S_theta+h_ref(nu+i t_theta). To see this without a direction choice assumption, write its Cartesian coordinates relative to the original foot as X+iI, with X_n>0. Boundary equality is X_n^2=|I_T|^2. Define

t_theta=I_T/X_n, h_ref=X_n+i I_n, S_theta,T=X_T+I_n t_theta,

and keep S_theta,n on the original support plane. Then t_theta is a real unit tangential vector and the representation is exact. These feet need not be in M. The actual common tube depends only on the support plane, so it is unchanged. Choose the perpendicular real tangential vector l_theta continuously near the original l; this is possible as t_theta stays near t.

Write J=Im a0. Uniformly in theta,

t_theta,l=2 delta sin(theta)/A+O(delta^3),
S_theta,t-S_t=O(delta^2),
S_theta,l-S_l=delta[cos(theta)+(J/A)sin(theta)]+O(delta^3),
a_ref=2h_ref=a0+b_ref=a0+O(delta^2).

Use adapted null coordinates (a_theta,b_theta,s_theta) relative to this frame and foot. Y_ref=(a_ref,0,0) in these coordinates. The Laplacian is still 4 partial_a partial_b+partial_s^2, by the real orthonormal change of frame; this is a coordinate change, not a rotation of the defining quartic object.

## 3. Uniform simple roots on every circle leaf

At the original endpoint write

P(a0+alpha,0,0)=c_m alpha^m+O(alpha^(m+1)), c_m!=0,

where 2<=m<=4. The leading quartic coefficient is positive, (1+t2^4+t3^4)/16, so this restriction cannot vanish identically. In the adapted coordinates let F_theta(alpha)=P(a_ref+alpha,0,0). Taylor expansion of the original polynomial, and the preceding uniformly small real affine coordinate change, give

delta^(-1) F_theta(delta^(1/m) z)
=c_m z^m+P_s(Y0) exp(i theta)+O(delta^(1/m))

uniformly on every fixed bounded z disc, together with its z derivative. Indeed the constant coefficient is P_s(Y0) delta exp(i theta)+O(delta^2); each lower a coefficient is O(delta); the mth coefficient is c_m+O(delta); and higher powers contribute O(delta^(1/m)) after scaling.

The limiting roots have fixed nonzero modulus and a fixed positive pairwise separation, uniformly in theta. Choose disjoint fixed relative-radius discs about those roots, on local theta arcs. On their boundaries the limiting polynomial has a uniform positive minimum. For sufficiently small delta the displayed error is smaller than that minimum. Rouche on each disc gives one root there, and the derivative estimate gives |P_a|>=c delta^((m-1)/m). Compactness of the theta circle permits finitely many arcs and uniform constants. Roots may permute; no global branch or genericity assumption is made.

Moreover, allowing |b_theta|,|s_theta|<c delta perturbs the scaled polynomial by at most Cc on those contours. Choose c small first, then delta small. Each root remains simple in this complete complex bidisc and defines a holomorphic graph a_theta=phi_theta(b_theta,s_theta). The roots remain in the fixed local Q graph box. On a slightly smaller bidisc, uniform constants H,c0>0 give

|phi_theta-a_ref|<=H delta^(1/m),
|phi_b|+|phi_s|<=H delta^(1/m-1),
|phi_ss|<=H delta^(1/m-2).

These follow from the root localization and Cauchy inequalities on bidiscs whose radii are fixed multiples of delta. Choose R_b=R_s=c0 delta so C=phi_s^2-4phi_b, D=2phi_s, E=phi_ss have coefficients at (epsilon,0) bounded respectively by

K_C R_b^(-j)R_s^(-d), K_D R_b^(-j)R_s^(-d), K_E R_b^(-j)R_s^(-d),

with K_C<=H1 delta^(2/m-2), K_D<=H1 delta^(1/m-1), K_E<=H1 delta^(1/m-2). All constants are independent of theta and sufficiently small delta. The branches are used locally on the finite arcs, with actual-field matching on overlaps.

## 4. Scaled Goursat estimate beyond the boundary deficit

Choose C_A>64H, and choose a fixed C_S>0 small enough that S_g=C_S delta<R_s/2 and that a complete twice-larger s disc remains in the graph domain. Set

A_g=C_A delta^(1/m), epsilon=c_e delta^(2-1/m), B_g=4epsilon.

Choose c_e>0 sufficiently small, after C_A,C_S,H1,c0. The precise sufficient inequality is

4[K_C B_g/A_g+K_D B_g/S_g+K_E B_g]+A_g B_g/S_g^2+kappa^2 A_g B_g<4. (SG)

The first four terms are bounded, independently of delta, by

16 c_e H1[1/C_A+1/C_S+1]+4 c_e C_A/C_S^2.

Choose c_e to make this bound less than 2. The last term is 4 kappa^2 C_A c_e delta^2, which tends to zero. Also B_g/R_b tends to zero. This is why the three coefficient bounds must be kept separate.

The actual initial slice b_theta=epsilon pays |alpha|<=a_* and |s_theta|<=2S_g, where alpha=a_theta-phi_theta(epsilon,s_theta) and a_*>0 is a fixed small constant. For delta small, Re phi>=A/2 and choose a_*<=A/8. Then Re a>=3A/8 and

(Im s_theta)^2<=4 C_S^2 delta^2 < (3A/8) epsilon.

Thus the entire closed complex initial polydisc has a neighborhood in T. Both actual fields have finite bounds there, uniformly over the finite compact theta/branch cover for this fixed delta. Since their graph traces vanish by Section 1, their initial data vanish at alpha=0.

Apply the exact recurrence and factorial majorant from review_001 G, now with separate K_C,K_D,K_E and the radii just specified. The only change in its proof is replacing the common-K sum by (SG). Initial Cauchy estimates are dominated because A_g<a_* and S_g<2S_g for delta sufficiently small. The recurrence gives actual holomorphic fields on

|alpha|/A_g+|b_theta-epsilon|/B_g+|s_theta|/S_g<1.

They agree with the actual field on an open neighborhood of the initial slice. In particular they exist on the full polydisc

|alpha|<A_g/8, |b_theta|<epsilon/2, |s_theta|<S_g/8.

The estimate |phi-a_ref|<=H delta^(1/m)<A_g/64 ensures this contains a rectangular neighborhood of the reference point, not merely of the displaced Q root. For example |a_theta-a_ref|<A_g/64 and sufficiently small fixed multiples of epsilon in b_theta,s_theta are inside it. Here epsilon/delta tends to zero, so both transverse variables stay in the graph domain and within S_g/8. No derivative-based inverse-coordinate loss is required: use the uniform bound on phi itself.

Consequently there is a constant c_r>0, independent of theta and small delta, for which a Cartesian ball of radius r_delta=c_r epsilon centered at every Y_ref(theta) carries both actual fields. To justify matching throughout its T overlap, connect the initial graph point to a_ref at b_theta=epsilon,s_theta=0 within the convergent domain and T, and then use the path a_theta=a_ref,s_theta=0, b_theta decreasing through positive reals. Along this path |alpha|<=H delta^(1/m). The ball/T overlap is convex and meets this path. The identity theorem gives actual agreement throughout that overlap.

Fields on intersecting balls agree: two open Euclidean balls centered in the closed convex set closure(T), if they intersect, have in their intersection a point on the segment between their centers. A small displacement into T stays in both balls. Their intersection is convex, so the identity theorem applies. Thus the entire circle has one glued actual field on T union these balls, with a finite subcover and finite compact bounds. The fields retain their original phase histories.

## 5. Full Hartogs annulus and nonempty full-disc core

Fix a sufficiently small delta as above. Put eta=r_delta/C_* for a fixed sufficiently large geometric constant C_*, and define the connected base

Omega={|a-a0|<eta, |B|<eta}.

Because 2-1/m<2, delta^2/eta tends to zero. A fiber annulus delta-eta/C_*<|zeta|<delta+eta/C_* maps by Psi into the union of the preceding balls, uniformly for all base points in Omega. Indeed choose theta=arg zeta; the coordinate differences from Y_ref(theta) are bounded by a constant times eta+delta^2, and the null-to-Cartesian map has bounded norm. Taking C_* large and delta small makes this less than r_delta. This pays every complex angle on a genuine open annulus, with positive base thickness.

For the core take a smaller open a disc and

|B-delta^2/A|<delta^2/(10A).

This core lies in Omega for delta small. For the entire fiber disc |zeta|<R=delta+eta/C_*, the exact tube expression is

Re a Re B-(Re a/(2A)) Re(zeta^2)-(Im zeta)^2.

At Re a=A this is A Re B-|zeta|^2/2, bounded below by (9/10)delta^2-R^2/2>delta^2/3 for small delta. Here eta/delta tends to zero. The error from |Re a-A|<eta is O(eta delta^2), uniformly on the core. Decrease delta to keep the expression positive. Also Re a>0; positivity forces Re b>0. Thus this nonempty open core times the full fiber disc is in the actual T.

On the union of annulus and core disc, use the same glued actual field. At |zeta|=delta its finite compact bound follows from finitely many previously paid balls. For every negative Laurent coefficient, its contour integral is holomorphic on connected Omega and vanishes on the core by Cauchy's theorem. Hence it vanishes on all Omega. The nonnegative Laurent series, equivalently the Cauchy integral with denominator zeta-w, gives a holomorphic extension to Omega times {|w|<delta}. It agrees on the annulus by the Laurent expansion and with the actual field on the core. This is a full-dimensional neighborhood of (a0,0,0) after applying Psi; no circle or core is assumed without payment.

The Helmholtz equation holds by holomorphic identity, since it holds on the open core. The extension region contains a Cartesian ball centered at Y0 of radius c eta for a fixed sufficiently small c>0: on such a ball, |a-a0|,|b|,|s| are O(c eta), B=b+s^2/(2A) stays within eta, and |s|<delta. Its tube overlap is convex. Since delta^2/eta tends to zero, the core point (a,b,s)=(a0,delta^2/A,0), and a neighborhood of it, lie in this ball for small delta. Thus the new field equals the actual one on the whole overlap by the identity theorem. Its restriction to Q vanishes first on the nonempty local Q/T open set supplied by the incoming physical lift and then on the connected smooth local Q graph. This supplies the actual zero germ, not only zeros along a selected curve.

## 6. Current scope and next checks

This is a complete proposed mechanism, subject to author rechecking and independent review. No new review has been submitted. The first essential estimate to audit is Section 3's uniform joint root-graph bidisc, followed by Section 4's scaled recurrence and Section 5's actual overlap. The construction uses the same missing-piece repair as the Goursat method, quantitatively adapted to the full Hartogs circle. It does not invoke a general boundary ellipticity theorem, a finite jet analyticity inference, or generic density.

If confirmed, the only endpoint class left by R/G and this construction is P_a=chi=0. Even then whole-M coverage requires handling that class or proving its required leaves already have another paid seed. The original Xi period -U, both Green terms, plane compensation, root covers, both walls, all sides and negative-b carrying pieces remain unchanged and unpaid for any new long transport.

For clarity, the exact immediate source consequence is as follows. Let M_seed be the subset of the original whole M admitting a physically lifted endpoint at which P_a!=0 or chi!=0. For every compact E contained in M_seed, retain the original h_lambda,h_0,h_c and define the original K_E exactly as in accepted L. Each S in E has one actual seed by accepted G or the present construction. The complete original 007 proof, reproduced in review_001, propagates that seed along its same positive-real leaf. Explicitly choose a bounded smooth a-domain G with closure in Re a>0 containing the endpoint and desired compact segment, a closed seed disc G0, its actual transverse radius r0, and 0<epsilon_leaf<min(min_G Re a/4,r0/4). Put R=2epsilon_leaf. The actual tube pays the transverse ball of radius epsilon_leaf about (epsilon_leaf,0); the actual seed pays radius R over G0. Actual finite bounds M_r,M_R and the harmonic measure omega give rho_C=min_C r^(1-omega)R^omega>epsilon_leaf after r increases sufficiently close to epsilon_leaf. Choose epsilon_leaf<r'<rho_C; the bound max(M_r,M_R)/(1-r'/rho_C) pays a full compact-leaf neighborhood. Cover K_E by smaller Cartesian balls centered at its boundary-T points. Its compactness gives finitely many, and the segment-of-centers argument above glues all their fields. This gives a positive collar of K_E, with both phases and all derivatives. It does not assert M_seed=M or a uniform collar over an unproved residual support set.

This immediate K_E test is source information only. It supplies no three-chain from the original negative-b carrying faces into those collars. CARRYING_CLASS_TRANSPORT.md retains that first unpaid carrying implication, all root histories and the original nonzero ambient period.
