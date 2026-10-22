# K40 equatorial negativity and exclusion of an enclosing inner zero wall



Fix any real k>0 and unit vector d in R^3. Keep the coefficient-one incident
plane p(x)=exp(ik d·x), put R=40/k, and use the complete actual sound-soft
sphere response, continued mathematically to R^3 minus {0}:

\[
U_R(x)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
\left[j_\ell(k|x|)-\frac{j_\ell(40)}{h_\ell^{(1)}(40)}
h_\ell^{(1)}(k|x|)\right]P_\ell\!\left(\frac{d\cdot x}{|x|}\right).
\]

Here j_l and y_l are the standard real spherical Bessel functions,
h_l^(1)=j_l+i y_l, and P_l(1)=1. No angular order is discarded.

**Theorem.** For every x with d·x=0 and 0<k|x|<40,

\[
\operatorname{Re}U_R(x)<0.
\]

Consequently there is no bounded open set E with 0 in E and
closure(E) compactly contained in B_R(0) for which U_R vanishes on all
of boundary(E). In particular there is no smooth embedded ball interior
with the inner common zero wall specified in T003. This conclusion allows
nonspherical and nonstarshaped E; the ray argument does not require
axisymmetry or boundary regularity.

The quantitative proof uses an exact interval certificate for a finite
**upper bound** on the real field, together with a proof that all omitted
even orders have negative real contribution. It is not a truncated-field
zero test. The center and r=R endpoints are controlled analytically.

For every smooth bounded material E as above with connected exterior, its actual sound-soft far field for this same p and k therefore differs from that of B_R. This physical conclusion is an exact equality exclusion, not a stability estimate.

Scope: this excludes the fixed K=40 centered-sphere seed. It does not
prove general CB or SC uniqueness, and does not change the original
incident direction, amplitude, phase, wavenumber, or far-field data.
