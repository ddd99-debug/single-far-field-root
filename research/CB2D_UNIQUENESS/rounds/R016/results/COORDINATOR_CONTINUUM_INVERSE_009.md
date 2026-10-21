# A continuous source-error bound on the actual event rectangle

2026-10-21, original R016 activation. COORDINATOR AUTHOR_RESEARCH. This note instantiates a standard external estimate and supplies a residual conversion and a less restrictive topological tolerance. It is not an independent review, a new inverse theorem, an enclosed residual or a certified source event. It does not change the original illumination.

## External input and exact operator normalization

Chandler-Wilde and Monk, *Wave-Number-Explicit Bounds in Time-Harmonic Scattering*, SIAM J. Math. Anal. 39 (2008), 1428--1455, [author-hosted published PDF](https://www.personal.reading.ac.uk/~sms03snc/CWMonkSIMA2008.pdf), Section 4, Assumption 3, Theorem 4.3 and its full proof on pp.1447--1454 were read. The PDF's SHA256 is 5a2913ff175b985657b13911d59c8802f70944ffeccbd3bb714a708faff7e08f. The local text/PDF is retained only as a reading record, not republished.

The theorem applies to positive Lipschitz radial graphs with piecewise C2 regularity. Its operators use twice our single-layer and normal-derivative kernels. Consequently its A' equals 2A, where A=.5I+K'-iV in the normalized k=1 problem. With delta_-=inf x.nu, delta_+=sup x.nu, delta_*=sup|x-(x.nu)nu| and R0=sup|x|, its bound gives

    ||A^{-1}||_(L2(ds)) <= 1+2 sqrt(S),
    S=(delta_+/delta_-+4 delta_*^2/delta_-^2)
        (2 delta_+/delta_-+delta_*^2/delta_-^2)
        +(1+2 R0)^2/(2 delta_-^2).

This is an estimate for the full continuous operator and retains every interior resonance. It is not the standard combined operator's coercivity, not an asymptotic high-frequency assertion, and not a discrete inverse estimate.

## Actual geometry and a rational bound

Use the SAME outer graph R(theta)=b-t cos4theta and the SAME C002 event rectangle, t in [1.602939303,1.604939303]. The inherited exact b bracket is [7.01558,7.01559]. This analytic positive radial graph satisfies the external theorem's geometric assumptions. For c=cos4theta,

    x.nu=R^2/sqrt(R^2+16t^2(1-c^2)),
    |x-(x.nu)nu|^2=R^2 16t^2(1-c^2)/(R^2+16t^2(1-c^2)).

The accompanying Fraction-arithmetic script partitions c in [-1,1] into 2000 closed intervals. Products t*c are bounded at all rectangle corners. If R is in [Rl,Rh] and v^2=16t^2(1-c^2)<=V, then monotonicity gives

    (x.nu)^2 >= Rl^4/(Rl^2+V),
    |x-(x.nu)nu|^2 <= Rh^2 V/(Rh^2+V).

All cells prove delta_->4.6, delta_*<4.85, R0<8.621, and delta_+<=R0. Substituting these rational bounds gives

    S < 863731890037/22387280000 < (6.5)^2,
    ||A^{-1}||_(L2(ds)) < 14.                         (I)

The script is exact rational arithmetic conditional on the already reviewed b bracket and on the cited continuous theorem. No finite shell eigenvalue or approximate density is used. The inner circle A(t) does not occur in this exterior source bound.

## Turning a full residual into a pointwise source bound

Let q_N be any explicitly defined continuous approximate density, with its coefficients treated as exact declared numbers. Define the FULL residual r=(partial_nu p-i p)-A q_N. The exact original source satisfies A q=(partial_nu p-i p), hence, by (I),

    ||q-q_N||_2 <= 14 ||r||_2.

Let B=K'-iV and

    M_B=sup_x (integral_Gamma |partial_nu_x Phi(x,y)-i Phi(x,y)|^2 ds_y)^(1/2).

This is finite for each smooth planar wall: the single layer has only a logarithmic singularity and the normal kernel is bounded at the diagonal. It has NOT been numerically enclosed here. Since .5(q-q_N)=r-B(q-q_N), Cauchy--Schwarz gives

    ||q-q_N||_infinity <= 2||r||_infinity+28 M_B ||r||_2
       <= (2+28 M_B sqrt(length(Gamma))) ||r||_infinity.       (II)

The identity applies to both real phases and every omitted mode. To use (II), r must be bounded over the entire wall and parameter interval with all quadrature, kernel, Bessel and coefficient errors. Sampled r or a matrix residual cannot be substituted. This conversion pays the continuum inverse gate without proving an arbitrary analytic source inverse; the residual and M_B gates remain genuine work.

## The original rectangle admits a larger sufficient error

C002's 2e-7 sufficient target is valid but not necessary for its degree proof. For its exact decimal J, the exact inverse row sums are

    307495000000/924592511 < 333,
    482435000000/15718072687 < 31.

Thus even a strict uniform remainder smaller than 3e-6 satisfies

    ||row_1 J^{-1}||_1 * remainder < .001,
    ||row_2 J^{-1}||_1 * remainder < .0001.

The same two opposite-face signs and straight homotopy used by C002 still force a zero in the ORIGINAL rectangle. No larger geometry interval or altered target is required. This modest tolerance relaxation is a standard degree consequence, not an event estimate. Parameter/location linearization error must be added to the genuine source error in (II); neither has been established here.

The next actual test is whether a full residual enclosure, a finite explicit M_B bound, and a uniform parameter remainder fit this paid inverse/tolerance budget. If not, retain the failure. Even success gives only an original-source zero on the variationally resonant geometry, not complete rank two, symmetry-broken locking, q-to-normal matching, a near-root or an exact counterpair.
