# Odd local charge in the actual physical relation

## 1. Exact claim and reason for this test

The full A proof already constructs connected exact physical zero sets using the two-boundary winding difference -2. That even integer gives no nonzero mod-two count when orientation information is discarded. We now test the ACTUAL compatibility matrix, not an abstract finite map, to split this charge into two odd pieces. This is a specific continuation obstruction, and not another angular cutoff study or a claim of a global degree.

Use exactly the first row/first column C_00 of the complete carrying construction: row1 compatibility for forcing f (the full plane mismatch). For EVERY u in [2/25,9/100], we prove
202 < C_00(u) < 242.                                  (O1)
No simple zero or derivative sign of det C is assumed. In particular every zero of det C in this interval has rank one.

## 2. All-parameter certificate, with its complete error argument

Keep the original angular cutoff N=200 solely as support of an APPROXIMATE vector. It is not a truncation of the actual range equation. The complete shifted operator Bcal(u) from the carrying proof is invertible on bounded sequences uniformly, with
||Bcal(u)^(-1)|| <= 5.623/(1-.288140) < 8.              (O2)
Its rows correspond to r=n+3, divided by the exact denominators D_n(u) stated there. For n<32 the denominator is the fixed D_n(0); for n>=32 it is A_(n+3,n)(u). The full carrying proof includes the finite core and all infinite tail terms establishing(O2).

In UNNORMALIZED rows A(u) is a quadratic polynomial in the real parameter u and its forcing r(u) for f is affine. Write x=u-.085, |x|<=.005,
A(u)=A0+x A1+x^2 A2, r(u)=r0+x r1.
Here
(A2)_(r,c)=beta sum_j M_(r,j) Im(E_j) M_(j,c),
(A1)_(r,c)=(alpha Im(E_r)+beta Im(E_c))M_(r,c)+2*.085(A2)_(r,c),
(r1)_r=beta sum_c M_(r,c) Im(f_c)/gamma.
These are the full signed formulas. All intermediate indices in A2 are included.

The new program constructs exact DECIMAL approximate vectors h_m, 0<=m<=12, supported in 0..N. Gaussian elimination using midpoint entries produces them; its errors are not presumed small. They are interpreted as exact rational decimal numbers and independently tested by outward interval residual arithmetic. Define
h_app(u)=sum_(m=0)^12 h_m x^m.
For every row r compute ALL coefficients q_(r,m), 0<=m<=14, of
A(u)h_app(u)-r(u).
Thus
q_(r,m)=sum_(j=0)^2 sum_c (Aj)_(r,c)(h_(m-j))_c
        -1_(m=0)(r0)_r-1_(m=1)(r1)_r,
with nonexistent vectors set to zero. The program evaluates each coefficient with directed100-digit interval operations from the complete radial definitions. This is an EXACT finite-degree polynomial identity in u; it is NOT a finite-order approximation to a physical wall or field.

For n=0..N+3 divide the bound sum_m |q_(n+3,m)|(.005)^m by the rigorously positive minimum of |D_n(u)| on the WHOLE interval, using its interval enclosure. For n>N+3 the supported vector contributes zero: the smallest possible column in shifted row n is n-3>N. The remaining normalized forcing is bounded uniformly by
20000*70^(N+4)/(2(N+4)-1)!!,
and decreases thereafter, as proved in the carrying infinite-tail argument. Hence the computed supremum residual controls EVERY row, not only the finite block.

The actual exact solution h(u) therefore satisfies
sup_u ||h(u)-h_app(u)||_infinity <=8 R,
where R is that full residual bound. For low row1, define the polynomial q_1(u) similarly. The exact C_00 differs from q_1(u) by at most
8 R sup_u sum_c |A_(1,c)(u)|.
Only columns0..7 occur in this row; all are retained. Bound q_1 on the parameter interval by its central coefficient plus/minus the absolute sum of its other coefficients times (.005)^m. Combining those two bounds proves an interval enclosing C_00 at EVERY u.

The first trial used a linear parameter polynomial and returned a very wide enclosure, about [-71279,71723]. This was inconclusive, not evidence that C_00 changes sign. Its complete source odd.py, approximate vectors h.json and ODD.json are retained. The successful test uses degree12 in u with the SAME angular N=200 and the complete residual through degree14. No extra physical jet or increased angular precision/cutoff supplies the conclusion.

The complete actual successful output is supplied below. Its coarse consequences are
R < .059055,
8R < .472434,
central polynomial coefficient in (222.0103,222.0105),
polynomial variation <19.8081,
low row absolute sum <.010088,
and consequently
C_00(u) in (202.1976,241.8232).
The output field named center_C00 is the central coefficient of the APPROXIMATE residual polynomial; its name does not erase the final uniform solution-error correction. The certified final enclosure, not that intermediate field, is the asserted exact interval. This establishes(O1) with substantial slack.

The standalone check.py below contains the complete radial/matrix functions, approximate solves and all residual bounds used. It requires only the installed Python standard library. The full supporting proof of(O2) and the tail majorant is in the carrying F. The author performed the two genuinely different parameter-residual tests; no old certificate was rerun merely as unchanged deterministic evidence.

## 3. Two disjoint parameter sectors, each with odd charge

For the actual H of A,
H_1(0,u,0)=C_00(u)>202,
H_1(0,u,pi)=-C_00(u)<-202.
Uniform H(t)=H(0)+O(t) preserves these strict signs for sufficiently small t. The two u-boundaries are also nonzero by the full carrying winding proof. Thus the two rectangles
M_+=I times[0,pi], M_-=I times[pi,2pi]
have no boundary zeros for every t in one COMMON small interval, and their boundary degrees are constant in t.

At t=0, H(u,chi+pi)=-H(u,chi). The shift of chi preserves the rectangle orientation du wedge dchi; multiplication by -I preserves the orientation of R2. Therefore the two rectangle degrees are equal. Their sum is the annulus degree -2: the shared cut edges cancel in the oriented boundary winding, and both cut edges are nonzero by(O1). Each rectangle degree is consequently -1. This argument uses the winding/triangular signed-count definition proved in A; it assumes neither isolated roots nor a simple zero of det C. Modulo two, each count is one.

The polyhedral continuum proof in A section2 works verbatim for a rectangle: its only required surface fact is a finite oriented triangulation and the signed count on its boundary. Applying it to each rectangle, for every sufficiently small 0<=a0<b0, gives TWO compact connected subsets K_+,K_- of the EXACT H=0 set, each projecting onto [a0,b0]. Each avoids all four rectangle boundary edges. They therefore lie in the disjoint open phase sectors 0<chi<pi and pi<chi<2pi. These are disjoint parameter-record continua; equality of some geometries between them is NOT excluded or assumed.

At positive t, both exact finite controls vanish and the full actual physical conclusions of A apply unchanged. Under A's source normalization z=t exp(-i chi)/(1-t), K_+ lies in Im z<0 and K_- in Im z>0. Each has an odd local degree. Reversing either source or target orientation changes -1 to +1 and leaves its nonzero mod-two value unchanged. This removes the need to choose an integer orientation for this LOCAL counted starting block, not the need to identify the full physical maps or prove properness during global continuation.

## 4. Downstream scope and main claim

The new all-parameter estimate is used immediately to split the actual nonlinear coefficient-free relation into two separately counted physical sectors. It is not accumulated as an unused coefficient bound. The source amplitudes and whole-field constraints are those of A; every low/high row and the original full plane are retained.

What remains unproved is a global continuation domain on which these actual odd blocks can be transported and compactness can be controlled. A parity count does not identify arbitrary different residual maps merely because their zero sets agree. It does not create a global physical component, an approaching sequence, or the required geometry bounds. The actual-field secant test in ATTACK remains author research and is not assumed to occur. No original physical pair or full-class uniqueness is asserted.

No new external theorem is imported: the topological proof is complete in A and the analytic/numerical foundations are included in F. The exact original k,d are restored by the carrying scaling, which changes normals by the same positive k factor and changes distances by1/k; it leaves all zero identities and the prescribed plane expression exact. This entire result is a scoped physical continuation starting-block statement.
