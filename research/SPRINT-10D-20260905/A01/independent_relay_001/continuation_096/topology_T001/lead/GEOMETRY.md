# Explicit finite nested connector family

Finite construction; all dimensions are positive and finite. Fix original k,d,p. The connector axis may be any fixed axis; no assumption d is axial is made. Write x=(x₁,x₂,z), ρ=(x₁²+x₂²)^(1/2). Fix a<b. One choice is a=1/k, b=(1+2π)/k; the reference round shell then has a radial eigenmode at k², but no resonance of the modified finite domain is asserted. Fix c=1/k, L=b+10/k, and σ=b+3/k. Choose ε>0 sufficiently small compared with a,b−a,c,1/k. No ε=0 material is used.

Let θ:R→[0,1] be the explicit smooth step θ(t)=q(t)/(q(t)+q(1−t)), where q(t)=exp(−1/t) for t>0 and 0 for t≤0. Let ψ be an even, nonnegative C∞ mollifier of integral one supported in [−1/4,1/4], and R(t)=∫|t−s|ψ(s)ds. Thus R is smooth, R≥|t| and R=|t| for |t|≥1/4. Put

    M(s)=(s+1+R(s−1))/2,
    P(s)=1+(s−1) θ((s−5/4)/(3/4)).

M(s)≥max(s,1), M(s)=s for s≥5/4, and M(s)=1 for s≤3/4. P(s)=s for s≥2, P(s)=1 for s≤5/4, and 1≤P(s)≤s when s≥5/4.

The inner central profile is the sphere radius sqrt(a²−z²) for z≤0. For z≥0 while z<a replace it by ε M(sqrt(a²−z²)/ε), and continue it as the constant ε before and beyond z=a; M is already constant near a, so this continuation is smooth. The lower pole remains the original smooth spherical pole. Call this profile f₁(z).

The outer central profile is the sphere radius sqrt(b²−z²) for z≤0. For z≥0 while z<b use ε P(sqrt(b²−z²)/ε), and continue it as ε beyond its constant threshold. Call it f₂(z). At z=0 both formulas agree with their spheres in a neighborhood because ε is small. For small ε, f₁≤f₂ wherever both are defined, and the outer material also contains the portion −b<z≤−a.

For z up to σ and further along the connector, define D_j by ρ<f_j(z). Both profiles are ε in a whole neighborhood of z=σ. The inner rounding contains the original ball B_a; the outer rounding is contained in B_b union the cylinder ρ<ε. Set K={(0,0,z):a≤z≤b}. The locality claim below concerns only the comparison region; the individual common cylinders and remote bodies extend far beyond K. The difference region

    Ω_ε=D₂\cl D₁

lies within Ω=B_b\cl B_a. Outside a fixed Cε-neighborhood of K, Ω_ε=Ω. The cylinder removes a nonempty open subset of Ω. At the upper end where f₂ smoothly becomes ε, Ω_ε has a tangential flat cusp. It is not silently treated as Lipschitz.

## SC completion by a remote ball

For z≥L, use the spherical profile sqrt(c²−(z−L)²) up to its smooth top pole z=L+c. For z<L near that remote ball's lower pole use its reflection of the outward M rounding, and the common constant ε profile elsewhere between the two nodes. This gives each D_j two ball 0-handles joined by one positive solid 1-handle, with the same remote ball and same junction. Both entire boundaries are C∞ and one-sided. The intersection with Σ has the actual material cap ρ≤ε,z>0, not the whole sphere.

The two materials are distinct: a fixed equatorial point with radius strictly between a and b is in D₂ and outside cl D₁ for all small ε. Each material is a smooth ball: attaching a 1-handle between different ball components is their boundary connected sum, again a ball. It can also be seen directly from the single positive radial profile and its two spherical poles by an orientation-preserving axial/profile change to a round ball. Its exterior is connected, as can be checked by radial escape at each z and then an outside large sphere. Thus this completion is SC and CB.

## CB completion by a remote solid torus

Alternatively use the same straight cylinder through Σ, then a fixed smooth embedded arc to the interior of the standard torus

    ((sqrt(x₁²+x₂²)−2/k)²+(z−L)²) < (1/(2k))².

The arc initially follows the z-axis, then bends in the x₁-z plane toward the core point (2/k,0,L); it is disjoint from the torus except near its terminal transverse attachment disk. One concrete centerline before smoothing is the axial segment up to z=L−2/k followed by (x₁,z)=((2/k)(1−cos t),L−2/k+(2/k)sin t), 0≤t≤π/2. Smooth its curvature junction in a fixed small ball away from B_b and the torus. Take a sufficiently small positive ε tube and round the terminal attachment in a tubular boundary chart. All this common material lies outside B_σ, so it changes neither Ω_ε nor the port collar. The outer completion is identical for both j.

This attaches a ball to one solid torus by a single tree edge. Van Kampen with contractible attachment disks gives π₁=Z, and the boundary connected sum S²#T² is T². Both are genus-one handlebodies, so CB and not SC. Connectedness of the exterior follows from the collar Mayer–Vietoris argument for connected material with connected boundary; no assertion that a knotted complement is itself a standard handlebody is needed. The same complete port obstruction applies independently of this remote completion.

All smoothing functions are fixed at each positive ε before solving the actual scattering problems. Small tube volume is never used to discard its zero wall or conormal source.
