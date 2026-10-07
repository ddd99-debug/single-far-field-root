# Actual finite object and source — preparation, version 001

This is a lawful starting family for testing a construction, not an equal-data pair or a controlled near-root. The C106 first corpus gate is saved; exact mechanism screening remains separately recorded by N. No conclusion about the complete CB/SC target follows from topology alone.

## Fixed source and whole materials

For the originally fixed k>0 and d, choose orthogonal O with O e3=d and put y=k O^T x. Work below in coordinates (X,Y,Z)=y and return the materials by x=O y/k. The incident is exactly p(y)=exp(i Z); in original coordinates it is exp(ik d.x), coefficient one.

Set a=12, h1=4, h2=8 and

 W=(X^2+Y^2)^2-4a^2 X^2,
 w=W/(4a^3),
 psi=XY/(2a)+X^2/(10a)+Y/7,
 F=w^2+(Z-psi)^2,
 D_j={F<h_j^2}.

Every point of F=h_j^2 is a real sound-soft material wall. The two holes through each solid are fluid, connected to its whole exterior. The waist is material, not a missing interface or an exterior-only connection. There are no separate components to join, no caps to omit, no hidden prescribed boundary loads and no limiting zero-thickness construction. Any later mathematical port must be the actual fluid portion of its cutting surface and must preserve its value/flux relation; no such reduction is assumed here.

## Smoothness, boundedness and separation

The global shear (X,Y,Z)->(X,Y,Z-psi(X,Y)) is a smooth diffeomorphism. W has gradient

 W_X=4X(X^2+Y^2-2a^2),  W_Y=4Y(X^2+Y^2),

so its critical points are (0,0) and (+/-sqrt(2)a,0), with W values 0 and -4a^4. A critical point of F must have Z-psi=0 and w grad w=0; its value is consequently 0 or a^2. Both chosen h_j^2 are strictly between these values. Thus both complete boundaries are regular real-analytic compact surfaces.

Write r^2=X^2+Y^2. On closure(D_2), W<=4a^3 h2, while W>=r^4-4a^2 r^2. Hence

 r^2 <= 2a^2+sqrt(4a^4+4a^3 h2)<660,   r<26.

Also |psi|<=r^2/(4a)+r^2/(10a)+r/7<23 and |Z|<31. Thus closure(D_2) lies strictly inside B_41, so S_64 is one fixed enclosing sphere for the full problems.

Closure(D_1) is strictly contained in D_2 because 16<64. A crude positive distance is explicit. On B_64,

 |grad w|<=64(4096+288)/1728<163,
 |grad psi|<=64/24+64/60+1/7<4,
 |grad(Z-psi)|<5.

The Euclidean norm sqrt(F)=|(w,Z-psi)| is therefore Lipschitz with constant less than 164 on that convex ball, including its zeros. Points of the two boundaries have sqrt(F) values 4 and 8, so their distance is at least 4/164=1/41. In original units the lower bound is 1/(41k). This is a geometric lower bound, not a spectral or scattering bound.

## Exact topology and complete exterior

For 0<h<a the planar projection P_h={|W|<4a^3 h} is a disk with two holes. Here is a direct verification. In polar coordinates X=r cos(theta), W=r^4-4a^2 r^2 cos^2(theta). The positive level W=c has the unique positive radial root

 r^2=2a^2 cos^2(theta)+sqrt(4a^4 cos^4(theta)+c),  c=4a^3 h>0.

It bounds a star-shaped disk W<c. For the negative sublevel W<=-c, one needs cos^4(theta)>=h/a, and the two roots are

 r^2=2a^2[cos^2(theta) +/- sqrt(cos^4(theta)-h/a)].

There is one angular interval about the positive X axis and one about the negative X axis. In each, the radial interval between these roots collapses only at its two angular endpoints and forms a closed disk. Its boundary is smooth by the critical-value calculation. These disks are disjoint, lie strictly inside W<c, and are the only removed components. Thus P_h is connected and has one outer and two inner boundary curves.

In the sheared coordinates, D_h has the interval fiber

 -sqrt(h^2-w^2)<Z-psi<sqrt(h^2-w^2)

over P_h. Contraction of Z-psi to zero retracts D_h onto P_h. Cutting P_h along two disjoint arcs joining its two inner circles to the outer circle produces a disk; reversing these cuts identifies its fundamental group as the free group on two generators. In particular D_h is not simply connected.

The upper and lower sheets of partial D_h are two copies of closure(P_h), joined on all three boundary circles. Each is connected, their intersection is nonempty, and their union is the complete boundary. It is a connected smooth genus-two surface: doubling the cut planar region attaches the two corresponding handles. Equivalently its Euler characteristic is twice (1-2)=-2, and the explicit double is orientable and connected. The fundamental-group argument, not a homology inference, establishes failure of SC.

Every exterior point can escape vertically on its existing upper or lower side. Over a planar point outside P_h, the entire vertical line is free unless it meets a wall point at an equality endpoint; an exterior point on such a line still moves away from that endpoint on its own side. Above or below a bound exceeding max|psi|+h over the compact planar projection, horizontal travel reaches the outside of that projection; there the two sides join by a free vertical line. Consequently the whole exterior is connected. This proves CB for each D_j (whole material, boundary and exterior connected) and excludes SC for this selected family. No all-CB-to-SC reduction is asserted.

## Actual two scattering problems and admissible changes

Let P_j be the complete outgoing Dirichlet solution operator on G_j=R^3\closure(D_j). Define

 s_j=P_j[-p|partial D_j],  U_j=p+s_j,
 R=f_1-f_2 in L^2(S^2;C).

Each U_j vanishes on its own WHOLE wall. Only s_j is outgoing. On S_64 the total field obeys

 (partial_r-Lambda_out)U_j=(partial_r-Lambda_out)p

with every spherical harmonic retained. The ordinary complete fixed-obstacle proof supplies existence/uniqueness; it supplies no matching inverse or small R. Strict nesting permits F_physical=U_1|partial D_2. It does not permit evaluation of U_2 inside D_2.

Independent real smooth ambient diffeomorphisms supported in disjoint collars of the two compact walls define the local construction controls. The collars exist by smoothness, positive reach of each fixed wall and the positive gap. Sufficiently small C1 changes preserve embedding, whole connected topology, exterior connectivity and a positive gap; the reference radii and chart constants remain actual fixed-geometry constants. All wall functions and all outgoing modes are retained. If normal speeds are v_j, the actual shape derivatives satisfy dot s_j=P_j[-v_j partial_nu_j U_j]. Finite-dimensional loop amplitudes are not controls.

The open research obligation is to carry the actual full R by such REAL whole-wall changes with a complete nonlinear cost/margin argument. Neither the topology nor this standard derivative establishes that obligation. A scalar two-loop model, ordinary descent or a conditional inverse statement would not establish P1.
