# Independent proof of the candidate-amplitude nonvanishing

This proof was developed from the root exploration and the existing complete
actual-source input. Its coefficient formula was reported to root before
root supplied the matching conclusion from the newly terminated native
mellin_borel lane. No PROOF_NEW or other result of that new lane has been
read at the time of this independent snapshot. Root's later matching-result
message is chronology, not a premise. The original physical goal and the
complete actual signed lower remain unresolved.

## 1. Exact actual inputs used, with their proof boundary

The mathematical dependencies are the complete M02 inverse and the actual
source lemmas in sources/M02_COMPLETE_PROOF.md and ACTUAL_SOURCE_PROOF.md.
Their full source arguments, rather than any PASS label, are the inputs.
They select x_0=x_1=0 and the unique bounded solution of

 -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                         =f_(l-2)-f_l,

where q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
d_j=conj(q_(j+2))-conj(q_j), kappa_j=j(j-1)/[2(2j+1)],
p_j=kappa_j delta_j/d_j, t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
G_j=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2 and f_j=(G_j-G_(j+2))/d_j.
No right-hand side or head value is changed here.

The M02 proof derives this recurrence from both full wall equations. Its
finite exact interval inverse and unsampled tail bound produce a bounded
inverse, and summing the two parity differences restores every original
degree. The present task does not rerun that certificate. Its complete
current code and raw M02 certificate are retained as explicit upstream
computational premises; they are not replaced by native acceptance.

Write i^l h_l(r)x_l/h_l(a)=U_l(r)+iV_l(r). The complete actual-source
Lemma0 establishes, with uniform fixed constants, for large l,

 V_l(r)>0,
 V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)[1+O(l^-1)],
 V_l(b)=Q_l V_l(a)[1+O(l^-7)],
 Q_l=alpha^(l+1)[1+O(l^-1)], gamma_r=b^2/r.             (4)

Both V and T have complete factorial-cubed upper bounds. The needed sharper
shifted comparisons in its Lemma3 are

 T_n(a)/V_(n+2)(a)=8n/a+O(1),
 T_n(b)/V_(n+2)(b)
   =-2(1-c)(2n+1)^2/(c b)+8n/b+O(1).                 (5)

The O(1), rather than merely O(n), in the second line is material here.
We checked its derivation from the complete actual formula

 T_n=-2n(n-1)sigma_n U_n-(2n+1)j_n sigma_n
   +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
       [(zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j],       (6)
 sigma_n=1/(r^2|h_n|^2), zeta_n=Re(h_n'/h_n).

This formula is derived by differentiating before wall restriction and
using the radial Wronskian. The source's radial expansion gives
zeta_(n+2)-zeta_n=-2/r+O(n^-2), so the first V term of its actual full
tail is (8n/r+O(1))V_(n+2); the remaining V tail is bounded by (4).
At a all sigma contributions are exponentially smaller. At b the diagonal
comparison uses

 V_(n+2)(b)=c*2kappa_n theta_n U_n(b)/(1-c)[1+O(n^-2)],
 sigma_n(b)/theta_n=(2n+1)/b[1+O(n^-2)].                (7)

The 1/n terms cancel in j_n(b)y_n(b), and the complete radial derivative
remainder supplies the indicated uniform errors. Dividing the diagonal
term in (6) by V_(n+2) gives exactly the quadratic polynomial in (5),
with bounded error. The other sigma and plane contributions are smaller
than the diagonal by O(n^-3), hence contribute at most O(1) after this
normalization. Thus (5) includes the full tail and plane term, not a
truncated or separately chosen T sequence.

The source Lemma0 proves (4) by subtracting its explicit real-radial
comparison from the unchanged recurrence: the forcing-fixed leading
imaginary correction is p_(l-2)x^0_(l-2); its remaining terms have a
uniform relative O(l^-2) bound. Its exact quotient identity and radial
transport give (4). The present conclusion uses these stated inequalities
as mathematical dependencies; it does not independently rederive every
finite interval or all higher geometric claims in their packets.

## 2. Every angular shell, including the full Taylor coefficient error

Set v_(r,n)=[w^n]F_(V_r), t_(r,n)=[w^n]F_(T_r). The exact positive angular
matrix is

 [w^n]sum_l Z_l S_l
     =L_n sum_(s>=0)(n+1/2)_s Z_(n+2s)/s!.            (8)

It follows directly from the finite Rodrigues polynomial; the complete
derivation and convergence are also supplied in SIGNED_TRANSFORM_PROOF.
Factorial-cubed bounds justify every sum in (8) absolutely.

We record the all-s control so that the n^2 cancellation below has a
genuinely small remainder. From (4) there is K such that for large n,

 V_(n+2s)/V_n
   <=K^s/product_(h=0)^(s-1)(n+2h+1)^6.

Since n+h+1/2<=n+2h+1, the s term of (8), normalized by L_n V_n,
is at most [K/(n+1)^5]^s/s!. Summing every s>=1 gives O(n^-5).
Consequently

 v_(r,n)=L_n V_n(r)[1+O(n^-5)].                       (9)

For T, (5) makes |T_n| comparable to n^d V_(n+2), with d=1 at a and
d=2 at b, beyond a fixed threshold. Thus

 |T_(n+2s)/T_n|
  <=C(1+2s/n)^d K^s/
                        product_(h=0)^(s-1)(n+2h+3)^6.

The extra polynomial factor is bounded by (1+2s)^2 times a fixed constant.
The exponential series sum_(s>=1)(1+2s)^2 z^s/s! is O(z) for 0<=z<=1.
Substitution in (8) therefore gives the complete relative estimate

 t_(r,n)=L_n T_n(r)[1+O(n^-5)].                       (10)

In particular multiplying (10) by a quantity of order n^2 costs only
O(n^-3) in the normalized formula below. All low degrees remain in the
entire definitions; they do not need to vanish for (9)--(10).

## 3. The exact coefficient identity and the surviving n term

Coefficient extraction in the exact definition (1) gives, for EVERY n>=0,

 (-1)^n h_n
   =-2(n+2)(n+1)v_(b,n+2)/A_b
       -2 C_b b t_(b,n)/A_b
       +2 C_a beta alpha^(n+3)t_(a,n)/A_a.             (11)

Reflection contributes (-1)^n and the argument rescaling in the last
term contributes alpha^n. The two derivatives in the first term produce
(n+2)(n+1); there is no missing reflection sign from an even derivative.
This identity includes T_0 and every other low coefficient exactly.

Normalize (11) by the positive L_n V_(n+2)(b). The leading coefficient
ratio is the exact identity

 (n+2)(n+1)L_(n+2)/L_n=(2n+1)(2n+3).                 (12)

Therefore the first contribution is

 -2(2n+1)(2n+3)/A_b+O(n^-3).                        (13)

Since 2C_b b=c b/(1-c), the second, using (5),(10), is

 2(2n+1)^2/A_b-8c n/[(1-c)A_b]+O(1).                (14)

The n^2 terms in (13)--(14) cancel exactly. Their complete sum is

 -4(2n+1)/A_b-8c n/[(1-c)A_b]+O(1)
              =-8n/[(1-c)A_b]+O(1).                (15)

For the third term, (4) at l=n+2 implies

 V_(n+2)(a)/V_(n+2)(b)
             =alpha^(-n-3)[1+O(n^-1)].               (16)

Equations (5),(10),(16) show its contribution to the same normalization is

 [2C_a beta/A_a]*(8n/a)+O(1)
               =8n/[alpha^3(1-c)A_a]+O(1).           (17)

The relative transport error O(1/n) multiplies a linear term only, and
therefore contributes bounded error. No n^2 term is exposed to that
coarser transport estimate.

Adding (15) and (17) proves

 (-1)^n h_n/[L_n V_(n+2)(b)]
    =8n/(1-c)[alpha^(-3)/A_a-1/A_b]+O(1)=-Dn+O(1).   (18)

Because A_a<0<A_b, D in the statement is strictly positive. Substitution
of the displayed Lambda gives D=4Lambda/[b(1-c)] exactly. Positivity of
V_(n+2)(b) for all sufficiently large n now proves (3), including its
uniform O(1/n) relative error and eventual alternating nonzero sign.
Every term that could affect the surviving linear coefficient has been
retained. This is not positivity of just one original source summand.

## 4. Whole-function growth and the precise nonzero conclusion

The complete V,T factorial-cubed bounds imply the same Taylor class in (8).
One elementary majorant is enough: S_l has nonnegative coefficients and
their sum S_l(1)<=3^l by its recurrence. Hence each coefficient is at most
3^l. If |Z_l|<=C K^l/(l!)^3, then

 |[w^n]sum_l Z_l S_l|
 <=C sum_(l>=n)(3K)^l/(l!)^3
 <=C_1 (3K)^n/(n!)^3.

The last step uses (n+m)!>=n!m! and the convergent series
sum_(m>=0)(3K)^m/(m!)^3. Fixed derivatives, fixed scales and finite linear
combinations preserve this class; their polynomial factors are absorbed
by an enlarged K, or directly by the factorial ratios. Thus the complete
H has |h_n|<=C K_1^n/(n!)^3.

Putting x=(K_1R)^(1/3), the diagonal terms of exp(x)^3 show
sum_(n>=0)(K_1R)^n/(n!)^3<=exp(3(K_1R)^(1/3)). This proves the stated
growth bound. By (18), H is nonzero and nonpolynomial, so it is a valid
nonzero input to the previously proved good-radius theorem with any
fixed p between1/3 and1/2. This is an at-most-order statement; no exact
order/type computation is asserted in this independent version.

No free head was varied to obtain (18). The later HEAD_SENSITIVITY result
concerns a different function, namely a perturbation response of the full
affine comparison source; that response is not H as defined here. Its
generic exceptional-head conclusion plays no role in this proof.

## 5. What the theorem does not establish about the complete source

The root exploration obtains the candidate (1) by replacing certain entire
comparison blocks with proposed positive-ray leading terms, then applying
a spectral leading approximation. Those replacements have not been justified
as an exact full-source decomposition with a relative remainder here.
Thus H is a rigorously nonzero ACTUAL radiation expression and a candidate
amplitude, not yet a proved effective amplitude of Psi.

The complete literal source remains

 C_r=[F_V''(-w)F_D(w)+F_V''(w)F_D(-w)
                  -F_U''(-w)F_T(w)-F_U''(w)F_T(-w)]/A_r,
 Psi=C_b-Q C_a.

The exact replacement of U,D by the fixed real comparison U^0,D^0 leaves
an F_3 error only because each resulting difference product has TWO F_3
factors. This is proved in the full AUDIT source. It does not say that any
one small amplitude times a positive-type block is negligible.

A sufficient remaining statement is an exact decomposition

 Psi(w)=Even[w exp(bw)H(w)]+E(w),

with E proved relatively negligible on usable H-good radii, or with E of
strictly smaller exponential type. Even denotes the value at w plus the
value at -w, so both reflected endpoints and the sign from the prefactor w
are kept. The latter strict-type condition is sufficient by the good-radius
minimum of H, but is not established for the actual remainder.

Whole-function F_3 growth of remaining amplitudes alone cannot provide that
estimate. A precise auxiliary countertest is E(w)=-w exp(bw)H(w). It has
the form exp(bw) times another F_3 amplitude, because wH belongs to F_3,
yet cancels the whole proposed positive endpoint exactly. Evenizing also
cancels its reflected endpoint. This example is not the actual remainder
and does not satisfy any additional coefficient-relative or operator
identity hypothesis that may later be proved. It refutes only the weak
inference from F_3 membership and one fewer explicit written factor w.

More quantitatively, a bound exp(br)exp(C r^(1/3)) on an actual remainder
and the good-radius lower r exp(br)|H(r)|>=r exp(br-Kr^p log r) do NOT
give a ratio tending to zero. They only give an upper ratio as large as
r^(-1)exp(Cr^(1/3)+Kr^p log r). The missing step is therefore genuinely
relative or structural; merely establishing H!=0 does not close it.

The scalar Bessel Mellin closure supplies complete local symbols for finite
radial operations. It does not by itself supply an exact common-carrier
identity for every actual angular product and unbounded parity tail. The
proved spectral endpoint theorem is useful after identifying one such
carrier; it cannot be substituted for this missing signed-source step.

The actual forcing-fixed signed lower, QTAIL and the original physical
obstacle alternatives remain unresolved by this independent result.
