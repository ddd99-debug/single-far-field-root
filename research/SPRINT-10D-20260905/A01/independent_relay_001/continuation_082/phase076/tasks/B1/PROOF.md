# C082 B1: a smooth asymmetric cup and an exact membrane condition

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author derivation, not independently verified. No claim to solve the original alternatives.

## Exact selected statement and hypotheses

Normalize k=1 and d=e3 temporarily. Write r=|x| (SPHERICAL radius), rho=sqrt(x1^2+x2^2), z=x3. Fix delta>0, R>=2delta, epsilon=delta/(2sqrt(2)), h=epsilon log 2, and set

    F(x)=((r-R)/delta)^2+exp((z-h)/epsilon),
    D={F<1},
    a=R-delta/sqrt(2),
    Sigma={z=0, rho<a},
    C={z<0, r<R, F>1}.

Then D is a bounded open, one-sided smooth obstacle with connected exterior. C is a bounded connected open subset of its exterior. Its complete boundary is the disk closure plus the inner physical wall below z=0. If U is the ACTUAL coefficient-one-plane sound-soft field for D and U vanishes on the WHOLE Sigma, at least one bounded GLOBAL component of {U!=0} exists.

The actual field is axisymmetric. Put f(z)=U(0,0,z), analytic near zero. Vanishing on Sigma is equivalent to the infinite condition

    f^(2m)(0)=0 for every integer m>=0.                    (1)

No finite truncation of (1), approximate equality, or finite sampled disk zero is asserted sufficient.

If S is reflection z -> -z, the common exterior of D and S(D) has a bounded component containing the origin. Thus continuation of an odd field from Sigma in that component is not continuation to infinity.

## Dependencies

Only the standard physical direct solution, its smooth boundary regularity, uniqueness, and interior analyticity are used; their exact meanings and elementary proofs are in phase075/tasks/B4/CARRYING_FOUNDATIONS.md F1-F4, which was read. No search result is imported as a theorem. Native theorem searches and web background searches were performed; their returned statements did not prove the required physical membrane identity. The elementary axisymmetric Taylor recurrence is proved below.

## 1. Smooth legal geometry, with the old wall retained

D lies in R-delta<r<R+delta and z<h. Since R-delta>0, F is real analytic near its closure, despite r not being differentiable at the origin (which is outside that neighborhood). Off the z axis,

    F_rho=2(r-R)rho/(delta^2 r),
    F_z=2(r-R)z/(delta^2 r)+exp((z-h)/epsilon)/epsilon.

If F_rho=0 off axis then r=R; on F=1 this forces z=h, and F_z=1/epsilon!=0.

There is no boundary point on the positive axis: F=1 requires r>R-delta>h while exp((r-h)/epsilon)>1. On the negative axis put t=-z=r and

    g(t)=((t-R)/delta)^2+exp((-t-h)/epsilon).

On (R-delta,R), g is strictly decreasing from >1 to <1, so has exactly one simple root t_minus. On (R,infinity), g is strictly convex, begins below 1 and tends to infinity, so has exactly one root t_plus>R and its derivative there is positive. Thus the gradient is also nonzero on the axis. The level set is smooth everywhere and bounds the one-sided open set F<1.

For a direct meridian description, z<h and F=1 give

    r=R +/- delta sqrt(1-exp((z-h)/epsilon)).

The two branches join smoothly at the top rim z=h,r=R and meet the negative axis at -t_minus and -t_plus. Rotating this closed meridian arc produces a smooth sphere-type boundary of a connected cup solid. This also shows that all physical boundary pieces are included.

Here is a path proof of exterior connectedness that does not rely on a picture. For F>1 and r>=R, increase rho at fixed z: F is nondecreasing, and one reaches infinity. For F>1 and r<R, decrease rho at fixed z: F is nondecreasing, and one reaches the axis. The resulting negative-axis point, if any, has t<R and g(t)>1, hence t<t_minus. It can move upward to infinity without encountering the one obstacle interval [-t_plus,-t_minus]. Points on F=1 are not in the exterior G=R3\closure(D); hence this path proof covers every point of G. D is admissible.

At z=0, exp(-h/epsilon)=1/2. The central component of G intersect {z=0} is exactly Sigma. Its boundary circle is part of the old physical wall; no old wall has been omitted.

## 2. The complete lower chamber and its conditional physical consequence

C is bounded by r<R. For z<=0 and r=R, F<=1/2<1, so no artificial r=R portion occurs in boundary(C). Its remaining boundary pieces are z=0, rho<=a and F=1, z<=0, r<R. The latter is exactly the complete lower inner wall of D.

The same radial path used above joins each point of C to its negative-axis point and then upward to a fixed point just below the origin; all these paths stay in C. Thus C is connected and nonempty. It is wholly in G.

Assume the exact, currently UNPROVED condition U|Sigma=0. U is already zero on the old wall. Continuity therefore gives U=0 on all of boundary(C). The physical field cannot be identically zero on C: interior continuation through connected G would make it zero everywhere, contrary to its coefficient-one incident plane and outgoing scattered asymptotics. Choose any connected component V of C intersect {U!=0}. It is nonempty and bounded. A path in the global nonzero set from V to outside C would have to cross boundary(C), where U=0. Open connected sets in R3 are path connected, so V is a GLOBAL component, not merely a local component in an arbitrarily selected window.

This is a genuine conditional physical bridge. It does not say that Sigma is a complete second smooth obstacle wall; even a realized V would still require the separate legal-wall step for original alternative B.

## 3. Whole disk equals an infinite axial germ

Rotations about e3 preserve both D and the coefficient-one incidence. Rotating the physical solution gives another solution of the same direct problem; outgoing uniqueness makes U axisymmetric.

Interior analyticity near the axis gives a convergent expansion

    U(rho,z)=sum_{m>=0} a_m(z) rho^(2m).

The axisymmetric Helmholtz equation is

    U_rhorho+rho^(-1)U_rho+U_zz+U=0.

Comparing coefficients yields

    4(m+1)^2 a_(m+1)+(partial_z^2+1)a_m=0,
    a_m=(-1)^m (partial_z^2+1)^m f / [4^m(m!)^2].           (2)

Consequently U(rho,0)=0 near the origin iff every (partial_z^2+1)^m f(0)=0. These expressions are triangular combinations of f(0),f''(0),...,f^(2m)(0), with coefficient 1 on the last derivative. Induction proves equivalence to (1). If the local disk germ vanishes, the restriction of U to the connected open disk Sigma is real analytic and vanishes throughout Sigma by the real analytic identity theorem. The converse is immediate.

This derivation explicitly keeps ALL m. A finite jet is a necessary test only. The computation below did not even zero f(0).

## 4. Exact hostile geometry for an automatic reflection-to-infinity step

At every point of the sphere r=R,

    min(F(x),F(Sx))=exp((-|z|-h)/epsilon)<=1/2<1.

Thus the entire sphere belongs to D union S(D), while the ball r<R-delta is outside both. The common exterior therefore has a bounded component containing that ball. Each individual exterior is connected by Section1. Connected individual exteriors do not ensure that the common reflection component reaches infinity.

If the membrane identity held, W(x)=U(x)+U(Sx) would have zero value and zero normal derivative on an interior patch of Sigma. Analytic Cauchy uniqueness gives W=0 near that patch and then on its connected common-exterior component. That component is bounded here. This does not contradict the traveling plane at infinity. This paragraph is conditional; no actual odd physical field has been produced.

At rho=a,z=0, the two components of the gradient of F in the meridian plane are -sqrt(2)/delta and +sqrt(2)/delta. The physical wall and the membrane plane meet at an acute angle pi/4. The candidate deliberately avoids the old irrational-angle test. No claim is made that all earlier rational-angle or higher-order exclusions have been checked.

## 5. Return to the frozen k,d

Choose an orthogonal Q with Qe3=d. Set D_(k,d)={Qy/k:y in D} and U_(k,d)(x)=U(kQ^T x). Then the equation is (Delta+k^2)U_(k,d)=0, the incident term is exactly exp(ik x dot d) with coefficient one, and the transformed scattered field is outgoing. A normalized far field f transforms to k^(-1)f(Q^T hatx) in the standard exp(ikr)/r convention. Thus the construction and the conditional V statement transform back exactly. No change of incidence is used.

## First unproved line and scope limitation

The first unproved physical arrow is: find parameters or an admissible deformation of this actual cup for which its exact physical U satisfies the entire disk identity U|Sigma=0, equivalently ALL conditions (1). Neither the supplied geometry nor the numerical experiment proves or refutes this identity for the family. No actual bounded V or same-data pair was constructed. The original full problem remains unresolved.
