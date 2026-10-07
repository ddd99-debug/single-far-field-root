# Exact hidden-fluid topology attack
Role: GEOMETRY_TERMINAL nonauthor reviewer. This is an auxiliary geometry diagnostic, not an equal-data construction. Any use as a carrying claim requires independent review by a different role.

## Targeted unsupported implication
"Each original exterior is connected; therefore the common fluid is connected."

## Explicit admissible geometry
Write x=(x_1,x_2,z), r=|x|, delta=1/100, a=1/2, and define
F_+(x)=(r^2-1)^2-delta(z+a),
F_-(x)=(r^2-1)^2-delta(a-z),
D_+={F_+<0}, D_-={F_-<0}.
Both are nonempty bounded open sets. Reflection z -> -z swaps them. They are distinct: the north-pole point (0,0,1) is in D_+ and not in closure(D_-).

## Complete smoothness check
It suffices to check F_+. If F_+=0 and grad F_+=0, then
grad F_+=4(r^2-1)x-delta e_z.
The case r^2=1 is impossible since then grad F_+=-delta e_z. Thus x_1=x_2=0 and r^2=z^2. The equations give
delta=4z(z^2-1),
(z^2-1)^2=delta(z+a).
Dividing by z^2-1 !=0 after substitution yields
z^2-1=4z(z+a), hence 3z^2+2z+1=0.
Its discriminant is -8, so there is no real solution. Consequently0 is a regular value; the bounded level set is a compact smooth boundary with the indicated one-sided sublevel. Closure(D_+)={F_+<=0}; every regular-level point has negative values on one side. The reflected argument handles D_-.

## Complete connected-exterior check
For z>-a let rho^2=x_1^2+x_2^2 and set
l(z)=1-z^2-(1/10)sqrt(z+a),
u(z)=1-z^2+(1/10)sqrt(z+a).
Then F_+>0 is equivalent to rho^2<l(z) or rho^2>u(z).

For an outer point rho^2>u(z), increasing rho at fixed z stays in F_+>0 and reaches arbitrarily large radius. For an inner point rho^2<l(z), decreasing rho reaches the z-axis without leaving F_+>0. The axis then reaches z<-a while staying outside: on -a<t<=0,
l(t)>=3/4-(1/10)sqrt(1/2)>0;
on t>=0, l'(t)=-2t-1/[20sqrt(t+a)]<0. Thus whenever l(z)>0, all t between -a and z have l(t)>0. At t=-a the axis has F_+>0, and for t<-a the entire horizontal plane has F_+>0.

If the starting point has z<-a, its whole horizontal plane is already outside. If z=-a and F_+>0, a sufficiently short downward segment stays outside by continuity and reaches the preceding case. Hence every point of G_+={F_+>0} reaches the complement of a common sufficiently large ball. That complement is connected, proving G_+ connected. Reflection proves G_- connected.

## Bounded common-fluid component
At the origin, F_+=F_-=1-1/200>0. The origin is in G_+ intersect G_-. Every point on the unit sphere lies in D_+ union D_-: there F_+=-delta(z+a) and F_-=-delta(a-z), and at least one of z+a,a-z is positive. A path in G_+ intersect G_- from the origin to a point of radius>1 would cross the unit sphere by continuity and is impossible. The common-fluid component containing the origin is therefore bounded.

## Exact scope
This is a legitimate pair of original GEOMETRIES for any fixed k,d; physical direct scattering responses exist in their respective connected exteriors. No far-field equality is asserted or computed. The example defeats a geometric inference from individual connectivity; it does not defeat any theorem using additional same-data constraints. It also supplies no compact-source physical ambiguity or original terminal counterpair.

## Reproducibility
The displayed polynomial equations, gradient calculation, discriminant and paths are the full proof. No numerical residual or package is used.

## Dependency/first open line
Only elementary algebra, the regular-level implicit function theorem and the intermediate value property are used. All geometry claims are proved above. The first unsupported PHYSICAL implication would be that these two actual scattering fields have the same full far field; no such implication is proposed.

