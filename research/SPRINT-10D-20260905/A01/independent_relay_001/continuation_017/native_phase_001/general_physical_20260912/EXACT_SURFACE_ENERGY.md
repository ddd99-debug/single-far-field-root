# Exact hostile test for the compact surface-source energy

Status: auxiliary exact counterattack within the general source route. Not an original physical counterpair.

Fix the original k>0. Let R=3π/(2k), and choose either a_−=π/(4k) or a_+=3π/(4k). For a chosen a define

    u_a(r)=sin(kr)/sin(ka),                         0≤r≤a,
           sin(k(R−r))/sin(k(R−a)),               a≤r≤R,
           0,                                    r≥R,

and w_a(x)=u_a(|x|)/|x|, with the removable value k/sin(ka) at x=0.

Both denominators are nonzero. The field is continuous at r=a since both formulas give 1 there, and at r=R since u_a(R)=0. At zero, sin(kr)/r has an even analytic power series. Hence w_a belongs to H¹(R³), has compact support, is smooth away from the two spheres, and solves (Δ+k²)w_a=0 away from those spheres. Its distributional source μ_a consists only of the normal derivative jumps on r=a and r=R; there is no volume source and no point source at zero. It is an exact nonradiating surface source, since w_a is identically zero outside r=R and −Sμ_a=w_a.

For any real radial w=u/r with u(0)=u(R)=0 and this regularity, direct expansion gives

    ∫|w|² dx=4π∫_0^R u² dr,
    ∫|∇w|² dx=4π∫_0^R (u')² dr.

Indeed r²(w')²=(u')²−(u²/r)', and the boundary terms vanish. Integration by parts separately on (0,a) and (a,R) therefore gives

    Q_a:=k²||w_a||²−||∇w_a||²
        =4π u_a(a)[u_a'(a+)−u_a'(a−)]
        =−4πk [cot(ka)+cot(k(R−a))].

For a_−, the angles are π/4 and 5π/4, so Q_−=−8πk.
For a_+, the angles are 3π/4 and 3π/4, so Q_+=+8πk.

Thus the form has both signs even on compact, piecewise Helmholtz fields whose entire forcing consists of smooth surface densities. The outer sphere and k are the same in both examples; both sources can be regarded as supported on the common union of the three spheres a_−,a_+,R, with zero density on the unused sphere.

This is stronger than testing the form on arbitrary compact H¹ functions: it retains the exact surface-only source equation relevant to a difference of zero-extended physical fields.

It still does NOT satisfy the two physical reproduction conditions S_{∂D_j}q_j=p_d inside two obstacles. No such densities or admissible physical counterpair are asserted. Consequently this test refutes coercivity derived solely from compactness, zero radiation, surface support, and the Helmholtz equation off the sources. It does not refute coercivity that genuinely exploits both nonlinear physical reproduction constraints.

Reproduce by the displayed radial differentiations and the exact cotangent values. exact_surface_energy.py checks the rational coefficients; no floating point values are used.

