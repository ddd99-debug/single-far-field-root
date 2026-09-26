# Exact hidden-common-fluid geometry test

This is a geometric countertest using original-admissible obstacles, with NO equality-of-data assertion. It is not an original alternative B.

Let a=sqrt(2/3), and define two perpendicular open solid tori

    D_z = {(x,y,z): (sqrt(x^2+y^2)-1)^2+z^2 < 2/3},
    D_x = {(x,y,z): (sqrt(y^2+z^2)-1)^2+x^2 < 2/3}.

Equivalently these are the bounded polynomial sublevel sets

    (x^2+y^2+z^2+1/3)^2 < 4(x^2+y^2),
    (x^2+y^2+z^2+1/3)^2 < 4(y^2+z^2).

The polynomial and square-root descriptions agree: after completing the square in rho, the first is (rho-1)^2+z^2<a^2; since rho^2+z^2+1/3>0, squaring introduces no sign branch.

Each is a bounded connected open set with smooth one-sided boundary. For D_z the parametrization

    ((1+a cos(v)) cos(u), (1+a cos(v)) sin(u), a sin(v))

has rank two because 1+a cos(v)>=1-a>0; it gives the standard embedded torus boundary. The D_x assertion follows by rotating axes. In a meridian half-plane rho>=0, the closed torus section is the disk (rho-1)^2+z^2<=a^2, which is strictly separated from rho=0. The complement of this disk in the half-plane is path connected and reaches arbitrarily large positive z. Rotating/lifting meridian paths therefore proves each three-dimensional exterior is connected. Thus each obstacle separately satisfies the original geometric class, including connected exterior and connected boundary.

The origin belongs to both exteriors, because its squared distance from either core circle is 1>2/3. A full neighborhood does as well.

Nevertheless the entire unit sphere lies strictly inside D_z union D_x. On x^2+y^2+z^2=1, at least one of x^2,z^2 is <=1/2. If z^2<=1/2 then the squared distance to the z-axis core circle is

    (sqrt(1-z^2)-1)^2+z^2
       =2-2sqrt(1-z^2) <= 2-sqrt(2) < 2/3.

The strict last inequality follows exactly from sqrt(2)>4/3, equivalently 2>16/9. Thus the point is in D_z. If x^2<=1/2 the same proof puts it in D_x.

A path in G_z intersect G_x from the origin to a point of norm>1 would cross the unit sphere, which is forbidden. Hence the common-fluid component containing the origin is bounded, while the common exterior also has its ordinary unbounded component. The fields for these two tori are not claimed to agree on either component or at infinity.

Consequences: connected individual exteriors and smooth connected original boundaries do not imply connected common exterior. Rellich equality, when separately assumed for some same-data pair, may first be used only on its unbounded common component. Geometry alone cannot authorize gluing across the trapped pocket. The argument neither asserts nor refutes same-data equality for these explicit tori.

No imported theorem beyond elementary path connectedness and the intermediate value theorem is used. All formulas and the decisive rational inequality are exact.
