# One finite nonaxisymmetric SC pair excluded at every prescribed k,d

This is an exact example of B-CN's exclusion class, not a matched pair, near-root, floating scattering computation or limiting material.

## Definitions after k,d have been fixed

Choose a unit vector e perpendicular to the already fixed d. Set e1=d and e2=e cross d, giving an orthonormal frame (e1,e2,e). Put N=256 and, for omega in S², define the real smooth polynomial restriction

    g(omega)=Re[(omega·e1+i omega·e2)^256].

Set

    r1(omega)=(50/k)[1+g(omega)/20],
    r2(omega)=(100/k)[1-g(omega)/20],
    Dj={0} union {t omega:omega in S², 0<t<rj(omega)}.

The actual entire material walls are precisely Gamma_j={rj(omega)omega:omega in S²}. The plane remains p(x)=exp(ik d·x), coefficient one; the choice of e has not changed d or p. The normal traces qj in PROOF.md are those from these exact full-wall exterior Dirichlet problems, with s alone outgoing.

## Smoothness, topology, finite gap and common exterior

Since |g|<=1, r1 is between 47.5/k and 52.5/k, and r2 between 95/k and 105/k. Both radial functions are positive C∞. The radial graphs are smooth embeddings of S²: their radial derivative in the local defining equation |x|-rj(x/|x|)=0 is one. Each graph has a smooth one-sided bounded interior. No seam, cap, connector or auxiliary wall is omitted.

Each Dj is star-shaped with respect to 0; the contraction x maps to (1-t)x remains in Dj. Hence it is connected and simply connected. Its exterior is connected because an exterior point can follow its ray outward to a fixed large sphere, after which any two such points can be joined. Thus both materials satisfy SC directly, and also CB; this does not rely on a topology label as premise.

The closure of D1 lies in the closed ball of radius 52.5/k, while D2 contains the open ball of radius 95/k. Consequently

    cl(D1) compactly contained in D2,
    dist(Gamma1,Gamma2)>=42.5/k>0.

The two boundaries are disjoint. The shell is explicitly parameterized by

    (omega,t) maps to [(1-t)r1(omega)+t r2(omega)]omega, 0<t<1,

so it is a connected smooth shell. The common exterior is exactly G2 and there is no hidden common-fluid component.

## Finite cyclic symmetry, and absence of continuous axial symmetry

Rotation by 2pi/256 around L=R e multiplies omega·e1+i omega·e2 by exp(2pi i/256). Hence g, both radial functions and both materials are invariant. Both are also invariant under reflection across the plane perpendicular to e through 0, so their centroids are 0: cyclic invariance puts a centroid on L, and this reflection fixes its e coordinate to zero.

For each material, the maximum distance of a boundary point from 0 is achieved at exactly 256 distinct equatorial directions. For r1 these satisfy cos(256 theta)=1; for r2 they satisfy cos(256 theta)=-1. Suppose either material had continuous rotational symmetry about some line. Its centroid would be on that line, so the line would pass through 0. The continuous rotations would preserve its finite set of maximal-radius points. Each point in a finite set fixed setwise by a connected rotation group must be fixed individually. A rotation axis has only two unit directions, so it cannot contain these 256 distinct equatorial directions. Therefore neither material is a body of revolution about any line.

## Exact inequality and actual response consequence

The outer cylindrical radius about L satisfies R_L<=105/k. Therefore

    floor(N/2)=128 > 105 >= k R_L.

Since d is perpendicular to e, it is oblique in the theorem's sense. B-CN proves that the exact complete complex far fields of these two finite nonaxisymmetric SC materials differ for this fixed k,d,p. The electrical outer radius is of order 100, so this example is not a small-body or thin-layer calibration. No individual angular mode or resonant eigenspace has been removed from its response.

## Reproducibility

All claims follow from the displayed polynomial, the bounds |g|<=1, the two rational radial intervals and the proof in PROOF.md. No executable or numerical scattering certificate is needed or claimed. Altering these geometries alters their actual fields; the proof never transports an old field to a changed wall.
