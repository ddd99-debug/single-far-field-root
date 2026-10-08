# M004 — complete comparison-field remainder: proposed proof

AUTHOR_RESEARCH, J037 high-band inner-wall solve. No cold review yet. All variables dimensionless, k=1 after y=k O^T x. The original p=exp(i y3) retains unit coefficient. Fix a=n*pi, b=a+pi. Put J<=C_J sqrt(a), h=sum_{i=0}^3 epsilon_i z_i P_{j_i}, epsilon_i real signs, j_i<=J. Let Z=sum|z_i|. Constants below depend on C_J and finitely specified orders, not a>=pi. Eventually Z<=M/a and a sufficiently large.

## 1. Complete angular spaces and multiplier estimate

For f=sum f_l P_l define

 ||f||_{s,eta,a}²=sum_{l>=0} |f_l|²/(2l+1)*(1+l/a)^(2s)*exp(2 eta l/a).

The omitted factor4pi is fixed. For nonnegative integer s these control all physical angular derivatives through order s on the radius-a sphere, up to s-dependent constants, by its spectral Sobolev calculus. We also use the coefficient norm ||f||_*=sup_l |f_l|/(2l+1) for finite-output estimates only.

The real Legendre linearization coefficients C_{js}^L satisfy positivity, triangle selection, sum_L C_{js}^L=1, and C_{js}^L/(2L+1)=C_{jL}^s/(2s+1). For a direct factorial verification let g=(j+s+L)/2; when triangle/parity hold, C_{js}^L equals (2L+1)*(2g-2j)!*(2g-2s)!*(2g-2L)!/(2g+1)! times [g!/((g-j)!(g-s)!(g-L)!)]²; otherwise it is0. These formulas follow by integrating Rodrigues polynomials and are ordinary exact identities.

In orthonormal coordinates f_l/sqrt(2l+1), multiplication by P_j is a nonnegative symmetric matrix of operator norm<=1 (the physical L2 multiplier bound |P_j|<=1). Conjugating by weights (1+l/a)^s exp(eta l/a) changes every nonzero matrix entry by at most exp(eta j/a)(1+j/a)^s, since |l-l'|<=j. Entrywise domination by the original nonnegative matrix proves

 ||P_j f||_{s,eta,a}<=exp(eta j/a)(1+j/a)^s ||f||_{s,eta,a}.

For the coefficient norm, detailed balance and sum_s C_{jL}^s=1 give ||P_j f||_*<=||f||_*. Therefore multiplication by h or by any fixed power of h is uniformly bounded, with the corresponding power of Z. No source sequence is truncated or freely loaded.

## 2. Actual source and radial propagation at every degree

The actual normal coefficient Q_l=(2l+1)(-1)^l exp(-ia)/(a H_l(a)). The positive polynomial identity for |a h_l(a)|² gives

 |Q_l|<=(2l+1)/a *min(1,a^l/(2l-1)!!).

Hence ||Q||_{s,eta,a}<=C_{s,eta} for every fixed s,eta and all a>=pi. One explicit construction of the constant splits at l<=ceil(c a), c=exp(2+eta/pi). Below the split use |H_l|>=1 and sum(2l+1)=(L+1)². Above it use (2l-1)!!>=l!>=(l/e)^l; exp(eta l/a)*(e a/l)^l<=exp(-l). The remaining polynomial-geometric sum converges and gives a fixed numerical majorant. This proves the complete tail, not a finite sample. The incident-plane coefficients have the same exponential-weight bound: Parseval gives sum(2l+1)|j_l(a)|²=1 for the low part and |j_l(a)|<=a^l/(2l+1)!! controls the tail.

Write h_l for the outgoing spherical Hankel function. Its squared modulus polynomial has nonnegative coefficients, so

 -(l+1)/r <= Re(h_l'/h_l)(r)<=-1/r,
 Im(h_l'/h_l)(r)=1/(r²|h_l(r)|²)<=1.

For |r-a|<=1 and a>=pi, integrating the real bound yields |h_l(r)/h_l(a)|<=exp(C(l+1)/a), with C=2 sufficient. The radial ODE and induction then give, for each fixed q,

 |partial_r^q h_l(r)/h_l(a)|<=C_q(1+l/a)^q exp(2(l+1)/a).

The ODE induction pays derivatives of2/r and l(l+1)/r², all bounded by constants times powers of1+l/a on this collar. Thus radial propagation loses only a fixed amount of eta and finitely many Sobolev orders. This includes all high modes and both poles. The full seed U0=p+s0 has uniformly bounded fixed-order collar norms because p and the sphere outgoing solution with boundary -p have the preceding complete coefficient bounds.

## 3. Explicit complete Taylor fields

Set W0=U0. For m=1,...,4 define the homogeneous degree-m boundary polynomial

 b_m=-sum_{q=1}^m h^q/q! partial_r^q W_{m-q}(a),
 W_m(r,omega)=sum_l (b_m)_l h_l(r)/h_l(a) P_l(omega).

Each W_m is an explicit outgoing comparison field. The preceding norms prove convergence with all required derivatives on r>=a-1. Its only possible interior singularity is at the center, inside both actual materials; no unknown physical field is evaluated in solid. Induction using multiplication and radial bounds gives, for every fixed needed s, eta and derivative q,

 sup_{|r-a|<=1} ||partial_r^q W_m(r)||_{s,eta,a}<=C_{m,s,eta,q} Z^m.

Choose a larger fixed eta and Sobolev index at the input for the finite number of losses. All constants are explicitly bounded by finite compositions of the above norm factors and the convergent source majorants, independent of a. No uniform real shape inverse is assumed.

On the actual signed graph r=a+h(omega), let E_h=sum_{m=0}^4 W_m(a+h,omega). Algebraically its coefficients of total degree<=4 cancel. The integral Taylor remainder involves only fifth and higher fixed radial derivatives multiplied by total degree>=5 powers of h and z. For a rigorous variable-radius trace bound, use the one-dimensional inequality sup_{|r-a|<=1/2}|f(r,omega)|²<=C int_{a-1}^{a+1}(|f|²+|partial_r f|²)dr, then integrate overomega. Apply it also to physical angular derivatives. This avoids the invalid inference from separate fixed-radius L2 bounds to a variable-radius trace.

Markov/Legendre bounds give ||grad_S h||infinity/a<=C J² Z/a<=C Z. Chain rule for r=a+theta h(omega), the exact surface metric and Jacobian therefore yield

 ||E_h||_{H1(Gamma_h)}<=C a Z^5,                         (R)

where the H1 uses the actual physical surface metric. Required radial derivatives and angular derivatives were already paid in the complete norms. For Z<=1/2, r is in the proved collar. This is a whole-wall source residual, not just its low coefficients.

## 4. Actual outgoing correction and geometry

The real graph satisfies r~a, beta=y.nu=r²/sqrt(r²+|grad_S h|²)~a uniformly when Z<=M/a and a is sufficiently large depending on fixed M,C_J. Its area is O(a²). The complete Morawetz identity of B004, independently differentiable from Helmholtz, gives ||partial_n w||L2<=C||E_h||H1 for the outgoing actual correction w=P_{D_h}[-E_h]. Constants are independent of a because R/beta is bounded. The exact actual field is U_h=sum_{m=0}^4W_m+w on the WHOLE own exterior; uniqueness identifies it, and only its scattered part is outgoing.

The full boundary Green farfield formula for nonzero Dirichlet data, retaining both value and normal terms, bounds each fixed l=0,1 coefficient of w by C a||E_h||H1<=C a² Z^5. Indeed the fixed-degree plane-kernel projection and its normal derivative are uniformly bounded for r>=a/2>=1, while L1<=area^(1/2)L2. The scaled output G=(H0,a(H1+3H0)) error is consequently <=C a³ Z^5.

Geometry is a NEW finite-fourmode family, not B003's fixed exponential coefficient ball. For each chosen sufficiently large n fix its four degrees and the closed coefficient ball Z<=M/a. All derivatives of h have finite explicit bounds from those polynomials. Radius positive, whole wall and exterior connected, ball-like material, fixed support, and gap b-(a+h)>=pi-M/a>=pi/2 are paid. A reach bound follows from the global radial nearest-point inequality with actual first/second angular bounds (as in B003 but with separate gradient and Hessian constants), not from curvature alone. Fixing n gives C-infinity compactness. Nothing here supplies one common protected family for arbitrary increasing output order.

## 5. Remaining assembly and status

Combine (R) with M003's complete low Taylor bounds: second scaled coefficient O(Z²), third/fourth O(aZ³+aZ4), plus the full error O(a³Z5). On Z<=M/a the nonlinear error is O(a^-2). If A/C's exact high-band Jacobian is uniformly invertible and the actual base residual is O(a^-1), Brouwer on a sufficiently large fixed M/a coefficient ball yields an exact degree0/1 complex match for ONE fixed sufficiently large n. All m!=0 outputs vanish by actual axial symmetry. The fixed original incident plane is unchanged.

This document is an author proof attempt whose detailed inequalities require independent reconstruction. It does not assert cold acceptance, a full-data near-root, arbitrary-N feasibility, or original CB/SC resolution.

