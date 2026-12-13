# Connected toroidal trials with the original axial unit plane

The frequency is normalized to 1 and the incident wave to \(e^{iz}\) by a real similarity and a rotation. Each tested body is the solid of revolution of a meridian radial disk in the \((\rho,z)\)-plane about \((R,0)\). Its profile is positive, bounded away from the axis, and real analytic in the angle. The two profiles are strictly nested everywhere. Each individual trial material, whole wall and own fluid is connected. No donor or connector is shared between the two walls.

All numerical values below are exploratory floating-point results. The residual is the unweighted meridian root mean square of the full complex total field along the outer wall. The incident modulus is one at the original endpoint. Each retained JSON stores the geometry, controls, grid sizes, starting state and convergence history.

## Direct unit-plane trials

Simultaneous fitting of both traces with fixed source rings reduced the fitting-grid residual to approximately 0.37. Interleaved-grid checks found large errors and source norms in excess of \(3\times10^5\). The independent inner-wall fits and the directly solved physical boundary integral equation were introduced to check these effects.

For the physical solver with material-outward normal, the indirect combined layer has wall matrix \(I/2+K-iS\). The true conormal is also independently computed from \(I/2+K'-iS\) with load \(\partial_\nu p-ip\), giving a second exterior evaluation \(p-Sq\). The static axisymmetric ring single layer uses the complete elliptic integral \(K(m)\) by AGM with diagonal logarithmic product integration. For the double layer the static integral of \(1/r^3\) uses \(E(m)\); the finite diagonal includes the signed meridian curvature. Smooth Helmholtz differences are integrated in azimuth. The analytic shape derivative uses the true Dirichlet variation \(-(\partial_\nu U)(\delta x\cdot\nu)\). Its directional finite-difference relative error at the first geometry was \(2.89\times10^{-4}\) on the 48-point meridian grid. These numerical comparisons do not certify a full operator error bound.

| Physical trial | Refined outer RMS | Refined pointwise maximum | Disagreement of the two exterior evaluations |
|---|---:|---:|---:|
| cfie07 | 0.554431 | 1.539635 | 0.047844 |
| cfie21 | 0.519234 | 1.495580 | 0.000786 |
| cfie29 | 0.565006 | 1.342583 | 0.002618 |

The agreement in cfie21 and cfie29 shows that a large outer residual persists when the two independent evaluations agree closely on the tested grids. Some optimized profiles developed narrow features and their discretization errors increased sharply.

## Continuation from a rotating meridian mode

For the limiting two-dimensional annulus the inner and outer circles are zeros of
\[
 [J_m(r)Y_m(a)-Y_m(r)J_m(a)]e^{im\theta}.
\]
The zero \(b>a\) used here is the first subsequent radial zero. Each trial itself used a finite major radius and the three-dimensional physical ring boundary operator. For intermediate mixing parameters the local axial Helmholtz incident load is a finite sum of \(T_\alpha(\rho)e^{iz\sin\alpha}\), with \(T_\alpha''+\rho^{-1}T_\alpha'+\cos^2\alpha\, T_\alpha=0\), \(T_\alpha(R)=1,\ T_\alpha'(R)=i\cos\alpha\). Its coefficients weight the angular order \(m\). A convergent local radial Taylor series is truncated in the computation. The load is regular on the whole toroidal material; its continuation through the axis is not required for this auxiliary calculation. The endpoint uses just the original global plane, exactly in the forward code.

| Major radius, minor reference radius, mode | Fourier degree | Smallest refined RMS over auxiliary stages | Refined unit-plane RMS | Unit-plane maximum |
|---|---:|---:|---:|---:|
| 28, 3.4, −1 | 12 | 0.006199 | 0.424801 | 1.526853 |
| 36, 4.5, 1 | 13 | 0.003975 | 0.341336 | 1.332556 |
| 47, 7.0, 2 | 6 | 0.030412 | 0.344573 | 1.458763 |

The small \(0.003975\) occurs at mixture \(0.04\), with refined outer maximum \(0.010688\). For this geometry sequence, at the pure endpoint the two exterior representations themselves disagree by RMS \(0.160639\); the near-auxiliary agreement was \(0.000115\). Increasing Fourier degree from 6 to 13 resolves additional components of the auxiliary residual, with no corresponding evidence of convergence to a pure-plane zero. A second sequence with negative meridional circulation shows the same loss on approaching the pure load. None supplies an exact or validated approximate counterpair. These trials do not exclude other profiles or other nonlinear branches.

The scripts and complete unedited floating-point outputs are bound by the adjacent SHA-256 manifest. The independent-verification service has not been asked to certify a numerical root.
