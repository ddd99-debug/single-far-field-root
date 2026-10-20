# Exact threshold and mandatory remaining-regime attack

AUTHOR_RESEARCH; verify all calculations. This supplements 001, not a verdict.

Let F(u,v)=-u^4/2+3u²v²-v^4/2+2uv-1. Along the stated curve
u=x+y, v=x-y. At x=q, v=q; immediately v decreases (y grows like
sqrt(x-q)); at infinity v~(2-sqrt(2))x tends to infinity.
At an interior minimum, F_u=0 gives u³=3uv²+v.
Set z=(u/v)². Then

    G(z)=2z³-15z²+24z+1=0, z>3,
    v_*²=1/[sqrt(z_*) (z_*-3)].

G'=6(z-1)(z-4), G(3)=-8, G(4)=-15, G(5)=-4, G(6)=37.
There is exactly one root z_*>3, lying between 5 and 6.
This should identify the unique global minimum once monotonicity of u(x)
and all stationary possibilities are checked. The proposed exact ratio is

    rho_* = v_*/q.

Prove the full-source contradiction for every 0<rho<rho_* and all k,d.
No numerical approximation is needed. Simple rational evaluations of G can
bound rho_* away from the old rho0; such exact algebra is allowed.

The old COMPLETE shell bound (used in C153, full body present in refs) yields
k(1-rho)>=pi/Rmax at any hypothetical collision. For the nonconstant quartic
radial radius its inequality should in fact be strict: radial 1D Poincare
is strict after integration because R(theta)<Rmax almost everywhere and a
nonzero shell eigenfield cannot concentrate on finitely many directions.
Use the exact existing proof, do not silently strengthen its verdict.

If this strict statement is paid, rho>=rho_* implies

    k > pi/[Rmax(1-rho_*)],
    Rmax²=(sqrt(21)-3)/2.

Consequently the new source theorem + that COMPLETE spectral bound would
exclude ALL ratios at every k up to this explicit threshold. This is a
corollary, not an independent new mechanism. Keep its proof/scope exact.
Without strictness, use k strictly below the threshold instead.

## Remaining regime is not automatically settled

For rho>rho_*, the particular conjugate-coordinate path reaches x-y=rho q.
At xi=(rho q,rho q,0) on the actual inner wall its radicand is then zero.
At points with x-y<rho q<x+y it is negative there but positive at the
opposite plane-section point, hence a real source zero occurs by continuity.
This diagnoses the specified fixed-source path, NOT a singularity of the
actual summed field and NOT failure of all continuation paths. Sphere source
representations already warn that integrated cancellation can remove
individual kernel problems. Do not claim rho>=rho_* collisions exist.

After freezing a complete regional candidate, make a substantive attempt
on the remaining rho>=rho_* regime: e.g. actual correlated density
cancellation at this first contact, a different legal source representation,
or the original large-angular-order route. Do not simply relabel the cut
contact as a global impossibility or stop at a preparation identity.
