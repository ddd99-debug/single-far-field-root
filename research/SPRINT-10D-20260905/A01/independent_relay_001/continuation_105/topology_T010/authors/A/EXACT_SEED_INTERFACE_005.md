# Exact seed matrix and optional concrete complex strip

This records the definitions needed to read the final author packet without
consulting an earlier conversation. It also reconstructs the explicit seed
strip in Author B COMPLETE_SEED_AND_DERIVATIVE section 5. That result was read
after the general uniform-strip proof in A003; the quantitative version is
not a new computation, simple-root certificate, or nonlinear continuation.

Write E_l=H_l^+(b)/H_l^+(a), er=diag(Re E_l), ei=diag(Im E_l), with these
real numbers FIXED from the exact real seed radii. Let M be multiplication
by P3 on the P_l coefficient basis. For real u, and then its formal
coefficient complexification, the complete scalar matrix is

    A(u)=alpha ei+v(alpha er M-beta M er)
         +u(alpha ei M+beta M ei)+(u^2+v^2)beta M ei M.

Every intermediate index in the double product is retained. Define

    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)],
    r(u,g)=gamma^-1[alpha Im g+u beta M Im g-v beta M Re g],

for the TWO FIXED load sequences g=f and g=-i f. The Re/Im coefficients
in these seed load sequences are fixed real numbers; they do not conjugate
the moving u. In terms of these complete real data,

    D_n(u)=A_(n+3,n)(0) for n<32,
    D_n(u)=A_(n+3,n)(u) for n>=32,
    B(u)_(n,l)=A(u)_(n+3,l)/D_n(u).

The exact high candidates h^(j) solve B h^(j)=(r^(j)_(n+3)/D_n)_n in
the whole infinite space. The actual seed core is

    C_seed,rj=(A h^(j)-r^(j))_r, r=1,2.

Row zero is the exact spherical redundant row, not a row removed from
the nonlinear problem; its nonlinear replacement is the actual weighted
Green relation. This C_seed is distinct from every later physical response
core. Its fixed-point control signs are c_sec=t C_seed e(chi)+O(t²).

For completeness the only nonzero entries of M in column l are

    M_(l+3,l)=5(l+1)(l+2)(l+3)/[2(2l+1)(2l+3)(2l+5)],
    M_(l+1,l)=3l(l+1)(l+2)/[2(2l-1)(2l+1)(2l+5)], l>=1,
    M_(l-1,l)=3(l-1)l(l+1)/[2(2l-3)(2l+1)(2l+3)], l>=2,
    M_(l-3,l)=5l(l-1)(l-2)/[2(2l-3)(2l-1)(2l+1)], l>=3.

They are real nonnegative, at most one, with column sum one and
M_(l+3,l)>=5/16. The full normalized bandwidth and backward entries in
the imported complete-tail proof are exactly those of this matrix.

## A concrete complex seed strip from the old complete contraction

Freeze Dstar=D(17/200), set T(u)=Dstar^-1 P_high A(u), and let P be the
OLD exact finite rational preconditioner extended by the identity on the
tail. Then T(u) is an operator polynomial of degree at most two. Its
coefficients are bounded on complex ell-infinity by the complete tail
bounds, not merely a finite block.

The double-M term has even degree shift, so it contributes nothing to
the row n+3,column n denominator in the tail. With rho=10^-18 and the
old radial-ratio bounds,

    |D_n'(u)/D_n(u)|
       <=10rho[1+(21/800)(.105)^3]/(1-1.001rho)<11rho

on the real interval. The tail denominators are linear in u, so throughout
I=[.08,.09] their relative difference from the midpoint is <.055rho.
The finite head denominators are fixed, hence unchanged. P commutes with
this row rescaling, because its nonidentity block is wholly in that head.
Using the old FULL bound ||I-P B(u)||<.288140 and tail row norm <1.04,

    ||I-P T(u)||<.288140+.1rho<q*=.289.

Let m=17/200, h=1/200, x=(u-m)/h, and write
K(u)=I-P T(u)=K0+K1 x+K2 x². Evaluations at x=0,+1,-1 give
||K0||<=q*, ||K1||<=q*, ||K2||<=2q*. Therefore for real u0 in I,
||K'(u0)||<=5q*/h and ||K''||<=4q*/h². At |z-u0|<=1/1000=.2h,
the EXACT quadratic Taylor polynomial gives

    ||K(z)||<=q*(1+5*.2+2*.2²)=3757/6250<1.

Thus T(z)^-1=sum_(m>=0)K(z)^m P is normally convergent on this union of
complex disks. Its norm is <5.623/(1-3757/6250)<15. The old full argument
already proves P invertible, so this is a two-sided inverse. No numerical
sampling, new Bessel computation, or finite root test was performed.

The complete Hilbert completion extends to this complex neighborhood.
Indeed |z|<.1 there; the actual normalized tail diagonal remains one and
its whole forward and superfactorial backward absolute bounds persist
with |u| in place of u. For sigma in its fixed compact positive interval,
the same sufficiently late weighted tail has row sum <.1 and column sum
<1.2, hence Hilbert operator norm <sqrt(.12)<1/2. For a weighted forcing,
take the bounded solution supplied by the just proved complete inverse,
fix its finite head, and solve the weighted tail. Weighted vectors are
bounded; uniqueness of the unweighted tail solution identifies the two.
This gives membership, bounded inverse and surjectivity in the actual
weighted space. It does not infer an ell2 inverse from ell-infinity alone.
The finite-to-tail block and all backward coupling are retained. Bounds
are uniform on a slightly smaller closed complex strip. Completing the
two unchanged low rows supplies the augmented seed inverse used in U11.

This optional quantitative seed-domain proof agrees with A003's generic
norm-continuity proof and may be used to fix a concrete u neighborhood.
It proves no order-one zero of det C_seed; its contribution is ONLY the
uniform complex seed inverse for the actual full pencil.
