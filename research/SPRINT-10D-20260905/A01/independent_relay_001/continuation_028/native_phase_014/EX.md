# Exact next-resonance test in the remaining equal-radius geometry

Author computation and interpretation; outside req1 and req2. No full PDE realization or all-order theorem is claimed here.

The geometry left open by the pi/3 obstruction has equal carrier radii and n_1 dot n_2=-1/2. In orthonormal coordinates about the acute-angle bisector, scale X=sqrt(3)s, Y=t and choose the transverse displacement of the inversion origin as sqrt(3). The actual Kelvin equation is

 ((1/3)partial_s^2+partial_t^2+partial_Z^2)v
   + K/[3(s+1)^2+t^2+Z^2]^2 v=0,
 v=0 on t=s and t=-s, K=k^2>0.

This is the exact variable potential induced by these carrier spheres, not a prescribed arbitrary load. Its evenness in t permits decomposing compatible local jets into the two t parities. Choose a least nonzero transverse family of degree n divisible by3, and work in the parity of that family. The first free homogeneous degree in the SAME parity is n+6; degree n+3 is the opposite parity. Thus this parity restriction does not discard a free coefficient that could affect the same-parity equation at n+6. The opposite parity can be treated independently by linearity.

jet.py first evaluated K=1,2. jet2.py then retained K as a formal indeterminate, so the final statements below are not interpolated from those two values. It uses exact rational coefficients, expands the actual potential to the finite transverse degree needed, retains edge Taylor coefficients through Z^12, and represents every A^(j)(0) as a separate formal linear coordinate. This margin is larger than the maximum of six tangential differentiations affecting the tested residual at Z=0. It solves every intermediate homogeneous polynomial equation with the exact two plane traces, and computes the actual cokernel at degree n+6.

For n=3 the exact residual is

 (K/210)[A''(0)-88 A(0)+(4K/27) A(0)].

In particular A'''' and A^(6) were included and cancel in this projection. The A'' coefficient does NOT cancel. At this tested order the equation is compatible with any chosen nonzero A(0) by setting A''(0)=(88-4K/27)A(0). Taking A''=0, or dropping the lower-degree corrections before the projection, would create a false nonexistence conclusion.

The same actual test was run for n=6,9,12. Up to a nonzero scalar factor times K, it gives respectively

 A''(0)-(206-4K/27)A(0),
 A''(0)-(372-4K/27)A(0),
 A''(0)-(586-4K/27)A(0).

These are FOUR finite transverse-order calculations. No formula extrapolated to arbitrary n is accepted, and no growing cutoff is used as proof. The computations confirm the surviving tangential amplitude condition in the tested cases; they do not give an actual shared source, a convergent full solution, or a physical same-plane pair. The full coefficient chain beyond n+6 and its global physical continuation are still missing.

There is also no implication that A may be chosen freely in an actual obstacle problem: it is the actual leading edge trace of the unknown physical field. The computation tests whether this particular local coefficient contradicts that field. It does not; any global restriction on A must be proved from the actual PDE, whole boundaries and original outgoing incidence.

Files jet.py/jet.json and jet2.py/jet2.json are preserved separately. repro.py replayed both with exit0, retaining exact stdout, stderr and source hashes in jet.log/jet2.log. The independent verifiers were not asked to certify these finite diagnostics, and no verifier replay is claimed for them.
