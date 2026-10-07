## 2. Entire finite geometry and genuine absence of C3

The meridian disks for K_± have centers (R,±h), radius a, and lie strictly in rho>0. Their rotations are embedded solid tori with analytic one-sided boundaries. Each disk contains (R,0), because h=a/2<a. Their union is star-shaped about that point. The complement in the meridian half-plane rho>=0 is path connected to infinity: from an exterior point extend a ray from (R,0) away from the disks; convexity of each disk containing the center ensures that it is not reentered. If that ray reaches the axis, continue on the obstacle-free axis; otherwise it reaches the exterior of a large disk. The outer region and axis can be joined without meeting the two disks. Lifting these meridian paths in a fixed azimuth proves connectedness of the three-dimensional single and common exteriors. This argument does not assert that their cornered union is a smooth original obstacle; each separate torus is smooth, which is what the original pair requires.

The two circles of intersection have z=0, rho=t_±=R±sqrt(3)a/2. Their outward normals have meridian components ((t_±-R)/a,∓h/a). Their scalar product is (3/4)-(1/4)=1/2, so the angle is pi/3. Both contacts border the local exterior sector of the union of disks, and the connected common exterior just proved gives full exposure. No extra contact is omitted: subtracting the two disk boundary equations forces z=0, then the two listed radii.

The inversion point c is in the common exterior, with positive distance from both closures because b>R+2a. The map I is an involutive analytic diffeomorphism of R^3 minus {c};
 DI=lambda O_x, lambda=L^2/r^2, O_x=Id-2ee^T, e=(x-c)/r.
It multiplies lengths by lambda, areas by lambda^2, and absolute volumes by lambda^3. Compact obstacle closures away from c therefore map to compact closures away from c. The image boundaries are analytic, embedded and one-sided. Distinctness is preserved by injectivity.

The identity
 G_(D_j) minus {c}=I(G_(K_j) minus {c})
(and its common-exterior counterpart) proves connectedness after deleting c by the elementary point-removal fact in section1. The point c is an interior fluid point in the images, since the original solids are bounded. Adding it back preserves connectedness. Inversion takes each contact circle to a circle, not a line because c is not on it, preserves its transverse angle, and takes the actual common exterior sector into the image common exterior. Thus exposure also persists.

We verify genuinely non-C3 geometrically, rather than by referring to a finite Taylor perturbation. For an oriented surface let its normal curvature in a unit tangent v mean v dot D_v n, where n is its outward normal. The image outward normal is n'=O_x n. Differentiating O_x along v gives
 (D_v O_x)n=-(2/r)(n dot e)O_x v
when n dot v=0. Therefore the image normal curvature in tangent O_x v is
 k'=lambda^-1[k-2(n dot e)/r]
    =[r^2 k-2n dot(x-c)]/L^2.                         (2)
This computation uses the outward normal of the mapped solid, independent of the orientation reversal of I as a map of ambient space.

On either contact circle of either old torus the tangent within that wall perpendicular to the contact circle is its meridian principal direction, with curvature 1/a. Put t=rho on that circle and u=t-R=±sqrt(3)a/2. At z=0,
 r^2=t^2+b^2+c_z^2-2bt cos theta,
 n dot(x-c)=[u(t-b cos theta)±h c_z]/a,
where the sign distinguishes the walls. Substitution in (2) gives
 k'(theta)=C_(wall,circle)-[2bR/(aL^2)]cos theta.        (3)
It has a unique maximum and a unique minimum as a function on that image contact circle, since theta parametrizes it bijectively. The distinguished tangent used is still the tangent within the image wall orthogonal to its contact circle, by conformality. Any nonidentity rotation about the axis of that image circle preserving the contact system would preserve this geometric curvature function on each wall. An order-three rotation cannot interchange two walls or two contact circles, so it preserves each; more directly the assertion in (A) is about rotations preserving both walls and the selected circle. Its unique maximum would have to be fixed. A nonidentity rotation of a circle about its perpendicular central axis fixes no point of the circle. Contradiction. In fact this proves the stronger no-nonidentity assertion stated in (A). Taking c_z!=0 avoids simply retaining the old horizontal Euclidean reflection. No absence of every conceivable other symmetry is needed or claimed.

