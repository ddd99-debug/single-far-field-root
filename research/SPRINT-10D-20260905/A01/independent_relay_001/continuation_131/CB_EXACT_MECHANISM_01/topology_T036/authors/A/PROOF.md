# A004 — complete author proof of the scoped cup obstruction

This proof supports only STATEMENT.md in this directory. It is not submitted to a verifier and has no independent-nonauthor verdict. Elementary PDE facts and the exact boundary/source definitions are stated explicitly below. No historical verdict is a premise.

## 1. Smooth finite cups and their actual fluid components

The cutoff eta is C-infinity, nondecreasing, zero for s<=1/2 and equal to2 for s>=3/4. On (1/2,3/4) it is real analytic and strictly increasing. eta(s)=1 exactly at s*=5/8, with eta'(s*)>0. These statements follow directly by differentiating the displayed positive quotient sigma; sigma(1/2)=1/2 and sigma'(t)>0 on (0,1).

Write t=(r-m(s))/h(s), where h(s)>0. D is described by t^2+eta(s)<1 and is contained in R<r<T(s). It is empty for s>=s*. For s<s*, its radial interval is

    I_D(s)=(r_-(s),r_+(s)),
    r_+-=m(s)+-h(s) sqrt(1-eta(s)).

For s<=1/2 this interval is exactly (R,T(s)). The boundary is smooth: away from t=0 its defining function has nonzero radial derivative 2t/h; at t=0 on the boundary, s=s*, and the tangential derivative eta'(s*) is nonzero. At s=+-1 the boundary is either absent (+axis) or simply one of the smooth spheres/radial graphs away from the origin (-axis). At s=1/2 the cutoff is flat, so the radial inner and outer spherical/radial pieces join their lip pieces smoothly. There is no rounding-after-solution step.

The two radial boundary sheets over the disk {omega1<=s*} meet on their common rim and form a single smooth embedded two-sphere. Their interior is connected: each radial interval connects to r=m(s), and this middle surface is connected. Equivalently the smooth lens in each meridian, including the negative axis, gives a ball-like material. This also directly identifies its complete boundary, not merely a selected wall.

The own exterior is connected. The whole inner ball and the region beyond every T(s) are joined along the positive x1-axis, where eta=2 and there is no material. A point in a missing part of the shell can be carried to that aperture by increasing s while preserving its normalized radial coordinate t; t^2+eta(s)>=1 is preserved. Thus every such fluid part joins the same aperture or the outer fluid. Reflection gives the corresponding facts for SD, using its negative-axis aperture.

For each direction s, at least one of eta(s),eta(-s) is zero. Thus at least one cup occupies the full radial interval from R to its own T(+-s). If both cups are present, their intervals overlap: the lower endpoint of either is at most its middle radius, bounded above by25R/16, whereas the full partner interval reaches at least15R/8. Therefore the union of the material intervals is exactly (R,tau(s)) for a positive continuous radial upper envelope tau. No additional radial gap occurs. Hence

    G_D intersect G_SD = {r<R} disjoint-union {r>tau(s)}.

The outer set is connected by outward radial paths and a sufficiently large sphere. In particular H is a genuine hidden overlap component, although BOTH own exteriors are connected. No inference from the unbounded overlap to H is used below.

The common inner sphere patches lie on the boundary of H and are not exposed to the unbounded component. Away from the lip caps, outer walls r=T(s) and r=T(-s) agree only on s=0, a circle. In a positive lip cap, SD has a full radial interval and only its inner/outer radial boundary; the nontrivial lip is inside the cap of D alone. The equation r_+(s)=T(-s), if it holds, cannot hold on an open s interval: both sides are analytic on (1/2,5/8), and their limiting values at1/2 differ. The lower sheet satisfies r_-<=25R/16<15R/8<=T(-s), so cannot coincide with that outer wall. Reflection treats the negative cap. Thus there is no common exposed open wall patch. Isolated tangencies or intersection curves are not promoted to shared open walls.

## 2. Local Cauchy uniqueness used here

A C2 Helmholtz solution with zero Dirichlet and zero same-normal Neumann trace on a smooth open hypersurface patch extends by zero across that patch as a distributional solution. Green's formula cancels both surface distributions. Interior elliptic regularity then gives a smooth Helmholtz solution; the constant-coefficient equation is analytic-hypoelliptic, so its vanishing on the zero side forces local vanishing on the original side. The same analyticity gives continuation of zero on a connected open Helmholtz domain. This is the only local-to-connected-domain uniqueness principle used. The domain must be specified every time; no disconnected overlap continuation is allowed.

For an own-wall patch J, the actual q_D=partial_n U cannot vanish identically along with U on J. Otherwise this argument makes U vanish on its connected OWN exterior. That contradicts U=p+O(1/r), with |p|=1. Boundary smoothness and the homogeneous Dirichlet condition supply the required local regularity.

## 3. Proportional actual hidden fields force a full Dirichlet chamber

Suppose U_S=lambda U on H with lambda nonzero. U cannot vanish identically on H, since H belongs to connected G_D. As S preserves H, applying S twice also gives lambda^2=1, although this restriction is not needed for the contradiction.

For a direction s<=1/2 the inner sphere r=R is an actual boundary piece of D, so the interior trace of U from H is zero. For s>1/2, eta(-s)=0 and the same point is on the actual inner wall of SD; U_S has zero trace there. Proportionality supplies the zero U trace there too. Smooth traces at the transition circles follow from the own-domain regularity. Consequently U|H solves

    (Delta+k^2)U=0 in B_R,     U=0 on the entire sphere r=R.

This condition was DERIVED from the actual two copies. No chamber field was assigned freely.

## 4. Complete resonant spectrum and its entire extension

Let Y_lm, l>=0 and -l<=m<=l, be a complete orthonormal spherical-harmonic basis with -Delta_S2 Y_lm=l(l+1)Y_lm. Separation of the Euclidean Laplacian gives, for each angular coefficient f_lm(r),

    (r^2 f_lm')'+(k^2 r^2-l(l+1))f_lm=0.

Regularity at the origin excludes the singular radial solution. Hence f_lm=a_lm j_l(kr), where j_l is the regular spherical Bessel solution. This separation retains EVERY angular mode. The full Dirichlet trace gives a_lm j_l(kR)=0 separately for each l,m.

There are only finitely many permitted degrees. If a nonzero radial regular f has f(R)=0, multiplication of its radial equation by conjugate(f), integration and the endpoint conditions give

    k^2 integral_0^R r^2 |f|^2 dr
      = integral_0^R r^2 |f'|^2 dr + l(l+1) integral_0^R |f|^2 dr.

For l>=1 this implies l(l+1)<(kR)^2, since r^2<R^2 on the open interval and f is nonzero. The l=0 mode contributes at most one angular degree and does not affect finiteness. Thus all nonzero coefficients belong to a finite set of l, with their ENTIRE multiplicities 2l+1. No assertion of simple eigenvalues, no truncation error, and no omitted tail is involved: the remaining modes vanish exactly by the boundary equation.

For every allowed l,m, j_l(kr)Y_lm(omega) has an entire real-analytic extension to all x in R3. Indeed its convergent power series is a homogeneous harmonic polynomial of degree l multiplied by an entire power series in |x|^2. Consequently

    E(x)=sum over all resonant (l,m) a_lm j_l(k|x|)Y_lm(x/|x|)

is an entire Helmholtz solution and agrees with U on H. The sum is finite and retains all possible multiplicities. The elementary fixed-l radial asymptotic j_l(kr)=sin(kr-l*pi/2)/(kr)+O(r^-2), obtainable from j_0 and the radial recurrence, gives E(r omega)=O(1/r) uniformly in omega.

This reasoning includes nonvacuous degenerate resonances. For example, a fixed kR equal to a zero of j_1 has its three l=1 modes present. The proof does not select or vary R, and does not depend on which other degrees resonate.

## 5. Actual incident source contradicts that chamber germ

Compare U with the independently constructed entire E only on G_D. Both solve the same Helmholtz equation there, they agree on the nonempty open H, and G_D is connected via its actual positive-axis opening. Section2 therefore gives U=E throughout G_D. No actual U has been evaluated in D.

Outside a ball containing D, the actual scattering condition gives U=p+O(1/r), while E=O(1/r). Thus p=O(1/r), contradicting |p|=1. This proves that the supposed hidden proportionality is impossible. The contradiction uses the original coefficient-one plane wave, not an L2 incident density, a chosen exterior source or a radiation condition on the total field.

## 6. The concrete open seam and both source-normal traces

Take any nonempty open subpatch of

    J_-={r=R, s<-1/2}.

It is an actual inner wall of D. It lies strictly in G_SD: when eta(-s)>0 the reflected lower lip is above r=R, and when eta(-s)>=1 the reflected material is absent entirely. On the H side both fields are available; immediately across the wall into D, only U_S is available. This is precisely an image-material availability handoff, not an ordinary seam in common fluid.

Let n be the normal out of D; here n=-e_r. Let the H-side field be alpha U+beta U_S and the newly exposed-side field gamma U_S. Value and the SAME n derivative give exactly

    (beta-gamma) U_S=0,
    alpha q_D+(beta-gamma) partial_n U_S=0.

All quantities here are actual traces. If alpha is nonzero and beta=gamma, the second equation forces q_D=0 on the patch, contrary to Section2. If beta differs from gamma, these equations make alpha U+(beta-gamma)U_S have zero full Cauchy data there from H. It vanishes locally and then on the connected H, giving the prohibited nonzero constant proportionality of Section5. Therefore the handoff cannot satisfy both traces on even one open seam subpatch.

The seam cap ends on the real-wall circle r=R,s=-1/2, where the reflected smooth lip joins the inner sphere to infinite order. The actual cup walls are C-infinity there by Section1; the decomposed fluid sliver can be cusp-shaped. No Lipschitz trace theorem on that cusp, cut-off surface density, or edge cancellation is assumed. The attempted construction already fails on every ordinary interior patch of J_-; an edge term cannot repair a nonzero sheet defect on an open patch. Thus no full source-free exit or rounded target is falsely credited. The reflected cap is identical by S.

## 7. Scope boundary

The finite entire-extension argument is special to the chamber class just proved. For a nonseparable chamber, a Dirichlet eigengerm need not have an entire continuation. Its local existence does not produce the actual exterior trace or global fixed-p output. The cup calculation therefore rejects this SPECIFIC hidden handoff, not a general CB pair, not every hidden component, and not every possible coefficient assignment to H. The remaining source-normal/global-exit problem is recorded separately in NONSEPARABLE_BOUNDARY.md.
