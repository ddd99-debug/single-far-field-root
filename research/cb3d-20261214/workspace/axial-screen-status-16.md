# Two moving radial walls under the prescribed plane

Exploratory computation only, 13 December 2026. No counterexample, uniqueness claim or certified lower bound.

Use k = 1 and d along the positive third axis. The two trial walls are surfaces of revolution with analytic positive radii a(t) and a(t)+g(t), t the polar cosine. The two functions a and g each have a positive offset and a bounded multiple of tanh of a real Chebyshev series. Their minima are strictly positive by construction. Both solids are connected with a connected smooth full boundary and connected exterior. This restricted family was chosen only to look for a counterexample.

The outgoing part is a linear combination of outgoing spherical Hankel multipoles, with poles at the origin. The scalar trial field at the physical endpoint is that outgoing sum plus exactly exp(i z). For fixed profiles the joint amplitudes minimize a complex linear least squares residual. For a real displacement, if the residual is r = V c + p, the derivative is

\[
 \dot r=(1-V V^\dagger)(\dot V c+\dot p)-
                (V^\dagger)^*\,\dot V^* r
\]
at full column rank. This follows by differentiating the normal equations. The computations use column scaling and an SVD. The two shape vectors are updated together. A small high-degree penalty is part of the numerical search and absent from the reported trace errors.

For the eight selected angular degrees 3, 5, 7, 8, 10, 12, 15, 17 the start radii have gap \(2\pi\) and solve the radial phase condition for the corresponding degree and for the constant degree. The auxiliary calibration wave is \(j_0+i j_\ell P_\ell\). It supplies one start through intermediate mixtures. Two more starts use the prescribed input from the outset. Only weight one is compared to the original target.

| Diagnostic at weight one | Initial screen | Denser control |
|---|---:|---:|
| Terminal profiles | 24 | 24 |
| Lowest resampled joint outer RMS | 0.249962 | 0.369173 |
| Lowest outer RMS after independent inner-wall fit | 0.307942 | 0.433639 |
| Lowest maximum over both walls on the resampled joint traces | 1.415768 | 1.103856 |
| Largest ratio of resampled to fitted inner RMS | 341853.37 | 1.2361 or less |
| Largest maximum residual on the weight-zero calibration | 1.36e-14 or less | 1.45e-14 or less |

Each minimum is taken separately. RMS uses equal weights at the indicated angular nodes. The inner-wall refit changes both the grid and the multipole order. It is still a finite approximation. These results establish no rigorous error for the true scattering solutions. The initial screen had major variation between sampling points. The denser control reduces the inner radius variation, changes the shape degree, increases sampling, penalizes rapid oscillations and checks a recurrence-based evaluation against the special functions. Because several settings change, this is not a convergence estimate. There is no surviving approximate root to send to interval verification. Further changes of precision on these profiles would not address an exact cancellation mechanism.

The two scripts are [initial screen](two-wall-axial-variable-projection-16.py) and [control](two-wall-axial-resolution-controls-16.py). Their 48 JSON records in free-axial-screen-16 and free-axial-dense-16 contain all terminal profiles and the intermediate stages of the calibrated paths. The environment used Python 3.12.14, NumPy 2.3.5 and SciPy 1.16.3. Checksums are in axial-screen-manifest-16.json.
