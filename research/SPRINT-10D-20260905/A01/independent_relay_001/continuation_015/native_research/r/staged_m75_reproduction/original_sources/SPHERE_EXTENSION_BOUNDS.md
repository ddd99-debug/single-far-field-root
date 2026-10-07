# Exact exterior extension bounds for the root's physical opposing test

These estimates were requested by the root after its fresh two-sphere numerical vortex search. They do not certify that vortex and do not construct an equal-far-field counterpair. All radii in this note use the root's auxiliary coordinates k=1. Scaling back is the root's responsibility. No numerical observation about that vortex is used as a premise.

## Statement

Let S_a f be the outgoing Helmholtz extension outside the sphere of radius a, with boundary value f. Normalize

\[
\|f\|_{\mathrm{mean}\,L^2}^2=(4\pi a^2)^{-1}
 \int_{|x|=a}|f|^2\,dS.
\]

For r>a put

\[
C_a(r)^2=\sum_{l\ge0}(2l+1)
 \frac{|h_l^{(1)}(r)|^2}{|h_l^{(1)}(a)|^2},
\]

\[
G_a(r)^2=\sum_{l\ge0}\frac{2l+1}{|h_l^{(1)}(a)|^2}
 \left(|(h_l^{(1)})'(r)|^2+
 \frac{l(l+1)}{r^2}|h_l^{(1)}(r)|^2\right).
\]

Then for |x|=r,

\[
|S_af(x)|\le C_a(r)\|f\|_{\mathrm{mean}\,L^2},\qquad
|\nabla S_af(x)|\le G_a(r)\|f\|_{\mathrm{mean}\,L^2}.
\]

Both squared constants are decreasing in r. Exact rational computations plus the proved infinite tails below give

\[
C_3(13)^2<\frac58<\left(\frac45\right)^2,
\quad C_3(18/5)^2<25,
\quad G_3(18/5)^2<121.
\]

Thus C_3(r)<4/5 for every r≥13; C_3(r)<5 and G_3(r)<11 for every r≥18/5.

## Dependencies and derivation

Take complex spherical harmonics orthonormal for dΩ/(4π). Their addition formulas are Σ_m|Y_lm(ω)|²=2l+1 and Σ_m|∇_{S²}Y_lm(ω)|²=(2l+1)l(l+1). The first is the rotation-invariant projector diagonal with its integral trace 2l+1. For the second, apply Δ_{S²} to the constant first sum and use ΔY_lm=-l(l+1)Y_lm. Expand f in this basis, multiply its coefficients by h_l(r)/h_l(a), and apply Cauchy–Schwarz. For the full vector gradient, bound its operator norm by the squared sum of the norms of the basis gradients; the radial and tangential parts are orthogonal. This yields the two bounds above.

For real r>0 the exact positive polynomial identity is

\[
S_l(r):=|h_l(r)|^2=\sum_{m=0}^l c_{lm}r^{-2m-2},
\quad
c_{lm}=\frac{(2m)!(l+m)!}{2^{2m}(m!)^2(l-m)!}>0.
\tag{7}
\]

Complete external formula source: NIST DLMF, paper_id=NIST_DLMF_Chapter10, theorem_id=equations 10.49.17–18, arXiv_id=not applicable; https://dlmf.nist.gov/10.49#iv. The spherical j_l,y_l and h_l=j_l+i y_l are as defined in PROOF.md. This identity concerns real unmodified spherical radial functions. The formula and its surrounding derivation notes were read. It may also be checked by multiplying the finite polynomial (1) of PROOF.md by its conjugate and collecting powers; the coefficients are precisely (7).

The radial ODE gives h_l''=-(2/r)h_l'-(1-l(l+1)/r²)h_l. Differentiating S_l twice therefore gives

\[
|h_l'|^2+\frac{l(l+1)}{r^2}S_l
=\frac12 S_l''+\frac1r S_l'+S_l
=\sum_{m=0}^l c_{lm}r^{-2m-2}
 \left(1+\frac{(m+1)(2m+1)}{r^2}\right).
\tag{8}
\]

All coefficients in (7) and (8) are positive. This proves monotonicity and makes every finite sum in the certificate exactly rational at the rational radii used here.

## Infinite tail bounds

The finite outgoing polynomial in PROOF.md and its factorial-ratio estimate give, for every real r>0,

\[
|h_l(r)|\le e^r(2l-1)!!\,r^{-l-1}.
\]

The leading positive term of (7) gives |h_l(a)|≥(2l-1)!!a^{-l-1}. Hence, with q=(a/r)²<1,

\[
\frac{S_l(r)}{S_l(a)}\le e^{2r}q^{l+1}.
\tag{9}
\]

For the gradient, (8) and m≤l give the upper bound

\[
\frac{|h_l'|^2+l(l+1)S_l/r^2}{S_l(a)}
\le e^{2r}q^{l+1}\left(1+\frac{(l+1)(2l+1)}{r^2}\right).
\tag{10}
\]

The C tail from l=N is bounded by

\[
e^{2r}q^{N+1}\left(\frac{2N+1}{1-q}+
 \frac{2q}{(1-q)^2}\right).
\]

For the G tail, set M_j=Σ_{n≥0}(N+n)^j q^n, for j=0,1,2,3. Each is rational, obtained by expanding (N+n)^j and using

\[
\sum q^n=\frac1{1-q},\quad \sum n q^n=\frac q{(1-q)^2},\quad
\sum n^2q^n=\frac{q(1+q)}{(1-q)^3},\quad
\sum n^3q^n=\frac{q(1+4q+q^2)}{(1-q)^4}.
\]

The tail is bounded by

\[
e^{2r}q^{N+1}\left[2M_1+M_0+
 \frac{4M_3+8M_2+5M_1+M_0}{r^2}\right].
\]

Use e^{26}<3^{26} at r=13 and e^{36/5}<e^8<3^8 at r=18/5, where e<3 follows from its power series. The script uses N=30 for r=13 and N=80 for r=18/5. All comparisons thereafter use fractions.Fraction and are exact. The separately printed decimals are diagnostics only.

## Reproducibility and output

Run the existing installed interpreter on sphere_extension_bounds.py. It produces sphere_extension_bounds.json, containing the exact rational finite sums, tail upper bounds, total bounds and positive threshold margins. The raw run output is sphere_extension_bounds.log. No installed package beyond the standard library is used.

## Application boundary and first missing evidence

The two radius-3 spheres centered at ±8e3 have every point of one boundary at radius at least 13 from the other center. Thus each cross-sphere outgoing trace map has mean-L2 operator norm less than 4/5 (pointwise bound followed by mean-L2 averaging). The off-diagonal two-sphere operator has norm less than 4/5 in either the maximum of the two mean-L2 norms or their Hilbert product norm. I+K is invertible by its Neumann series, with norm at most 5. This is an exact estimate.

It does not by itself certify a computed approximate solution: the actual boundary residual must still be bounded in this norm. Nor does it certify a vortex: a subsequent winding/degree argument must compare the exact field with an approximation on a closed zero-free test loop. Those tasks belong to the root; this helper reports no completed vortex certificate.

