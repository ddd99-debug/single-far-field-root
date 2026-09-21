# Full simple-zero jet matching and an actual ninth-wall-jet obstruction

Fix the original k>0,d in S^2 and coefficient-one p=exp(ik x dot d). Every physical obstacle below is bounded open, one-sided C-infinity, with connected exterior; arbitrary permitted components and topologies remain allowed. Total fields are zero on their WHOLE boundaries, and only scattered parts are outgoing. Equality means the SAME complete complex far field for this fixed unit plane. E denotes only the unbounded common exterior. No field is continued through a solid.

## A. Every orthogonal resonance, with its actual lower forcing

On a whole exposed smooth orthogonal contact curve (or a connected open contact segment), use arclength s and the outward orthonormal normal frame n1,n2. Put tau=<n1',n2>, and write actual normal-plane graphs X=sum_(l>=2)a_l(s)Y^l and Y=sum_(l>=2)b_l(s)X^l at the level of Taylor coefficients; delta=a3-b3. The complete normal-tube operator and polynomial recursion are specified and proved in the full carried statement/proof included with this submission.

At each even transverse degree j>=2, after all lower compatibility conditions have been imposed, write P_j=Q_j+A_j H_j, H_j=Im(X+iY)^j, where Q_j is the particular polynomial fixed by lower degrees with zero H_j coefficient in the specified polynomial-inversion convention. The condition at degree j+2 is exactly

 L_j A_j=F_j,
 L_j=tau partial_s+tau'/2-(j+1)delta.                      (1)

F_j is fixed by the ACTUAL lower coefficients and wall/metric jets, not an independently prescribed load. Explicitly set A_j=0, solve the nonresonant degree j+1, and let R_lower be the angular Green residual at degree j+2: required boundary term minus the integral of its full PDE forcing against sin((j+2)phi) on0<=phi<=pi/2. Then

 F_j=(j+1)R_lower/[j(j+2)].                               (2)

The complete normal recursion defines every term in(2) by finite coefficient extraction, including curvature/twist and tangential derivatives and wall coefficients through at most order j+1. Adding A_j H_j changes the residual by -j(j+2)L_j A_j/(j+1). Thus no A_j'' term is silently discarded: it cancels in that exact projection. The new free amplitude A_(j+2) is subject to the next equation. These statements also hold in formal tangential Taylor series at any fixed point, so lower flat coefficient functions cannot generate missing nonflat forcing.

## B. Exact smooth matching at simple zeros, at every degree

At a simple zero s0 of tau let x=s-s0, tau=x t(x), t0!=0, beta=((j+1)delta-tau'/2)/t=lambda+x h(x), H(x)=integral_0^x h. Put A_j=exp(H)B and G=exp(-H)F_j/t. Equation(1) becomes

 x B'-lambda B=G, lambda=(j+1)delta(s0)/tau'(s0)-1/2.

If lambda is not a nonnegative integer, there exists exactly one smooth complex germ B. If lambda=m is a nonnegative integer, such a germ exists exactly when the coefficient [G]_m=G^(m)(0)/m! vanishes; then it is an affine one-complex-parameter family differing by c x^m. The same coefficient controls both sides of zero. These are actual C-infinity germs, not just formal series: the proof constructs their remainder by an integral on0<t<1.

If all twist zeros on a closed curve are simple, for each degree j global smooth periodic solvability is equivalent to these local tests and a finite affine linear matching system obtained by integrating on intervening regular intervals and equating values at overlap points. With no zeros this is the ordinary affine one-period condition. Iterating over even degrees is an exact criterion for a specified COMPLETE smooth-periodic FORMAL normal jet. It does not prove transverse convergence, a local PDE solution, global radiation or physical realization. Higher-order and flat zeros retain only the separately proved necessary physical constraints in the carried statement; the simple-zero classification is not extended to them.

## C. A later obstruction from an actual analytic wall germ

No original physical same-data pair can have the following exposed orthogonal contact germ for ANY real eta!=0, at ANY fixed original k>0,d.

In Euclidean coordinates let gamma(s)=(0,0,s), e1(s)=(cos(s^2/2),sin(s^2/2),0), e2(s)=(-sin(s^2/2),cos(s^2/2),0), and Phi(s,X,Y)=gamma(s)+X e1(s)+Y e2(s). In a neighborhood of s=X=Y=0 the actual walls and exterior sides are

 Gamma1: X=Y^3/6+eta sY^9,  G1 side X>Y^3/6+eta sY^9,
 Gamma2: Y=0,               G2 side Y>0.

The common fluid quadrant must belong to the actual E, as required by exposed contact. All other geometry and components are unrestricted. These are legitimate real analytic transverse wall germs; no globally bounded pair is being constructed from them.

Their twist is tau=s, delta=1/6. The first finite physical-jet condition alone permits every n=6m+2, m>=0, with leading formal amplitude A_n=c s^m, c!=0. Nevertheless the subsequent n+2,n+4 amplitudes are uniquely determined in formal series because their indicial exponents are m+1/3,m+2/3. At the next resonance j=n+6, the required coefficient of s^(m+1) in the ACTUAL F_j is

 -n(n+7)c eta/(n+6),

which is nonzero. The base eta=0 coefficient is zero by the parity of the complete PDE and wall recursion; the eta contribution comes from the actual degree n+8 whole-wall trace, with no free scalar forcing. Therefore no nonflat common physical jet exists for eta!=0, contradicting the finite boundary order of the original field.

No existence or physical pair is asserted for eta=0. This is a higher-resonance physical exclusion beyond the first simple-zero algebra, not a full original-class uniqueness theorem. The original alternative remains UNRESOLVED. Exact finite arithmetic checks and subsequent author explorations are not premises or additional accepted claims.
