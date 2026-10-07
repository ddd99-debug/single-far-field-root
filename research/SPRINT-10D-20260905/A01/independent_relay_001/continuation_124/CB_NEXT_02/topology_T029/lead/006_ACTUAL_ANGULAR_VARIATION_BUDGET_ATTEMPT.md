# M006 — actual-source angular-variation budget: bounded follow-through, not a new root

AUTHOR_RESEARCH draft001. This tests B007 on the SAME actual normalized torus A={(rho-3)^2+z^2<1}, original p=exp(ix), U=U_A. It is not a new spherical seed, auxiliary incident or a presumption that B exists. Original coordinates restore by x=Oy/k. This note uses dimensionless coordinates throughout; no dimensional constant is silently reused.

## 1. Paid conditional geometry and fixed forward data

Fix epsilon>0 and eta>0 with epsilon<2-eta. Consider only a hypothetical complete matched toroidal graph B_h with epsilon<=h(alpha,phi)<=2-eta, all angles included, and U=0 on its ENTIRE boundary. The initial h<1/2 range remains OLD-excluded; it is not reopened. Set r=1+h and K_eta={1<=r<=3-eta}, a compact true-fluid closure around A. The toroidal map has rho=3+r cosalpha>=eta, so its metric is nonsingular there.

The actual full fixed field is smooth up to its first wall. Define finite forward constants
Kr=sup_Keta |partial_r U|, Kg=sup_Keta |grad U|.
They are not supplied numerical estimates or real shape inverse constants. Both are positive: Kr=0 would make U constant along each radial fiber, hence zero on an open fluid annulus from its inner wall, contradicting the original plane; Kg>=Kr. No control of these constants on a changing A is asserted.

All such B lie in ball radius6. Use the reference ball C of radius7 (not a physical obstacle) and D=C minus cl(A), as in B007. Choose the single integer m=8, so m²/7²-1=15/49>0. In the rotational INNER collar 1<r<1+epsilon, define
cm(epsilon)=integral_meridian-collar |(U)_m(rho,z)|² rho drho dz.
This is strictly positive by the actual transverse incident coefficient i^m J_m(rho), outgoing decay and meridian UC, exactly as B007 section3. It is actual full forward data, not an assigned incident mode or a finite approximation. The whole actual field still has all m.

## 2. A full-wall amplitude estimate that keeps the source correlated

Let omega(h)=sup_alpha(max_phi h(alpha,phi)-min_phi h(alpha,phi)). On any boundary point x=X(r(alpha,phi0),alpha,phi0), fix r and alpha and vary phi in the angular projection. The actual point X(r,alpha,phi) remains in K_eta and hence true A-fluid. At that same (alpha,phi), U is zero at r=1+h(alpha,phi). The entire intervening radial segment lies in K_eta. Therefore the exact fundamental theorem of calculus gives
|U(X(r,alpha,phi))|<=Kr omega(h).
This is a bound on this actual field, using its hypothesized whole wall, not on arbitrary traces.

Let w be B007's zero extension: U inside B minus cl(A), zero outside B within D. Its continuous trace vanishes on Sigma=boundary B. Its angular projection w_m at a point of Sigma averages some of the above true-fluid values, with the exact indicator of the inside of B. Thus
|w_m(rho(x),z(x))|<=Kr omega(h) for every x in Sigma.
No derivative of the indicator is discarded: this step uses value averaging only. The weak source equation in B007 retains its full normal layer separately. Also |q_B[p]|=|partial_nu U|<=Kg on Sigma.

## 3. Complete coercive mode source pairing and bound

With B007's normalization of the azimuthal coefficient,
a_m(w_m,w_m)=(1/(2pi)) integral_Sigma q_B[p] exp(-im phi) conjugate(w_m(rho,z)) dS.
The reference-container energy is coercive for m=8 and satisfies
a_m(w_m,w_m)>= (15/49)||w_m||²_(L2(D2,rho)) >=(15/49)cm(epsilon),
because w_m=U_m on the entire common inner collar. The right side is real and positive, not an absolute-value phase choice. Combining with the exact whole-source bound gives
omega(h) Area(Sigma) >= [2pi (15/49) cm(epsilon)]/(Kg Kr).       (M6.1)
All normal/area factors are actual. This is a necessary angular-variation/area budget for a matched wall in this fixed compact graph region. It includes every Fourier mode in U and in the zero-extension equation; testing ONE required mode does not replace the other matching equations.

## 4. What this pays and what it does not

The numerator is a strictly positive actual incident-response quantity for the SAME torus. The estimate cannot be deduced by treating the outer density as a free complex load. An area upper bound Amax would give omega(h)>=2pi(15/49)cm/(Amax Kg Kr). Without a strong geometry or area budget, arbitrarily corrugated walls are not excluded. No explicit bound has been obtained here for cm/(Kg Kr), no assertion that it is large enough to exclude the permitted nonrotational graphs, no actual second real wall, and no controlled nonlinear correction. The exact estimate is therefore not yet a useful matching-range certificate.

Nearest-prior scope: phase059's full proof already excludes omega=0 and gives nonvanishing high incident modes; ordinary forward continuity also excludes sufficiently small perturbations of each fixed symmetric wall. M6.1 quantitatively organizes a full-source necessary cost, but it does NOT by itself establish a geometric exclusion beyond that old qualitative neighborhood, and no novelty/firstness or terminal gain is claimed. It must not be reviewed/submitted merely as an easy standalone consequence to label this stage successful.

First unpaid arrow remains a useful actual-source estimate or complete zero-wall construction beyond the OLD screen. In particular this lower budget is not an upper real correction estimate and not a positive gap guarantee for a nonlinear solve. A hypothesis of exact matching is used only to test a possible wall, never as a construction base.

