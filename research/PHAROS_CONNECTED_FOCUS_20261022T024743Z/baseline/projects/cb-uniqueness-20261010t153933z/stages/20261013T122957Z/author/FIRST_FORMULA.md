# Stage10 first complete finite scalar formula (author derivation)

Status AUTHOR_UNVERIFIED. No native review calls. This is a real angular implementation, derived from accepted 5c672a0e2a039ba2. All quantities x,y,tau,k,a,b,c,d1,e,f,g,d2,delta,w,h_j,ell0,B,R and Vaux have exactly the definitions in that accepted statement and proof. Let f_{i,r} be the actual wall Taylor coefficients through r=7. Work on D0: psi(L)=0, Knew=0, J5+Z=0, tau nowhere zero.

## 1. The complete forced primitive, without deletion

Set Lambda=w(a^2-e^2)/2, V=w Vaux, and define the two basepoint-zero primitives

    I0(s)=integral_0^s (w/tau)(d1-d2+B),
    IR(s)=integral_0^s (w/tau)R.

Both are periodic on D0. Write DeltaLambda=Lambda(s)-Lambda(0), DeltaV=V(s)-V(0). The accepted identity F_n=(d1-d2)+n Lcal+B+R/(n+1)+(Sder-R)/(n+3) and its two weighted derivative identities give

    Z_n(C):=z_n(C)/h_n
      =w^(-1)[ C - n(n+3) I0/(n+2)
                 -n^2(n+3) DeltaLambda/(n+2)
                 -2n IR/((n+1)(n+2)) - n DeltaV/(n+2) ].       (1)

All s derivatives below act on this full expression. No homogeneous equation is substituted for z_n.

## 2. Real coefficient arrays and operators

Write W_{n+j}/h_n on the unit circle as

    sum_q [c_{j,q} cos((n+q)theta)+s_{j,q} sin((n+q)theta)].

At j=0 only q=0 occurs, with (c,s)=(0,1). At j=1 only q=1 occurs. At j>=2 the allowed offsets are q=2-j,4-j,...,j; offsets may give zero or negative actual frequency at n=2. They are retained as signed frequencies, and the resulting homogeneous polynomial is unambiguous. There is no division by n-2.

For each q put m=n+q and ell=ell0-(n+1)delta/tau. Define the real two-component differential operator

    T_q(c,s)=(c'+ell c-tau m s, s'+ell s+tau m c).

It differentiates all coefficients on its right. For real functions u,v, define the multiplication map M(u,v) by adding

    ((u c-v s)/2, (v c+u s)/2) at q+1,
    ((u c+v s)/2, (-v c+u s)/2) at q-1

for each input pair (c,s) at q. Thus M is multiplication by u cos(theta)+v sin(theta). Let M_r=M(x,y), M_b=M(x'-tau y,y'+tau x), and M_e=M(eta1,eta2), where eta1,eta2 are as in the accepted fact. T acts componentwise at each offset. For a=0,...,4 define

    Qhat_a=(a+1) M_r^a T^2
       +a(a+1) M_r^(a-1) M_b T
       +(a+1) Kc M_r^a/4
       +a(a+1) M_r^(a-1) M_e/4
       +5a(a-1)(a+1) M_r^(a-2) M_b^2/24
       +k^2 1_{a=0} Id.                                  (2)

Terms with a zero numerical coefficient are omitted before powers are taken. This is precisely h_n^(-1) Q_a h_n, restricted to the unit circle; all original potential terms remain.

## 3. Explicit finite scalar wall maps

For 0<=j<k<=6, q of the parity of j, and 1<=h<=k-j define

    D_{j,q,h}(n)=sum_{v=0}^h (-1)^(h-v)
       binom(n+(j+q)/2,v) binom((j-q)/2,h-v),
    T_{i,m,h}=sum_{a1+...+ah=m, all a_l>=1} product_l f_{i,a_l+1}.

The latter is zero when m<h. These are explicitly finite scalar sums. Define

    U_{1,k}=sum_{j=0}^{k-1} sum_q sum_{h=1}^{k-j}
       T_{1,k-j,h} D_{j,q,h}
       [cos(h pi/2)c_{j,q}+sin(h pi/2)s_{j,q}],
    U_{2,k}=sum_{j=0}^{k-1} sum_q sum_{h=1}^{k-j}
       T_{2,k-j,h} D_{j,q,h}
       [cos((q+h)pi/2)c_{j,q}+sin((q+h)pi/2)s_{j,q}].       (3)

Here U_{1,k}=S_{1,k}/h_n and U_{2,k}=S_{2,k}/(sigma_n h_n), sigma_n=(-1)^(n/2). Indeed at the first ray the complex angular factor is (1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2), whose u^h coefficient is i^h D. At the second ray it is additionally multiplied by sigma_n i^q. Formula (3) therefore uses the actual directions (0,1) and (-1,0), respectively.

## 4. Five fully specified corrections

For j=1,...,5 form the source array

    G_j=-sum_{a=0}^{j-2} Qhat_a V_{j-2-a},                 (4)

where V_t denotes its pair array, and an empty sum is zero. For each q=2-j,4-j,...,j-2 set the particular coefficients

    (p^c_{j,q},p^s_{j,q})=(G^c_{j,q},G^s_{j,q})/
                                  [(j-q)(2n+j+q)].        (5)

At j=1 there are no particular terms. Set all c_{j,q},s_{j,q} at q<j equal to these particular coefficients. Then set

    c_{j,j}=-U_{1,j}-sum_{q<j}p^c_{j,q}.                  (6)

For odd j put

    s_{j,j}=-sin(j pi/2)[U_{2,j}
                      +sum_{q<j} sin(q pi/2)p^s_{j,q}].   (7)

For the two even rows put s_{2,2}=Z_n(C), s_{4,4}=0. These are the only free-harmonic choices in this construction. The first even compatibility is the accepted leading transport for h_n. The second even compatibility is the full accepted forced equation for z_n(C), so D0 makes all five constructed sections periodic and compatible with both walls. The s_{4,4}=0 choice is temporary bookkeeping for computing the forcing, paid by the response/invariance argument below.

## 5. Complete second row

Form G_6 by (4) (now a=0,...,4). Write G^c_{6,q} for its cosine coefficients. Its sine projection against sin((n+6)theta) is zero, and the only cosine offsets with nonzero projection are q=-4,0,4. Explicitly

    P_{n+6} G_6=(n+6)[G^c_{6,-4}/(10(n+1))
                       +G^c_{6,0}/(6(n+3))
                       +G^c_{6,4}/(2(n+5))].             (8)

Therefore define the EXPLICIT finite scalar

    E_n(C)=U_{1,6}+U_{2,6}+G^c_{6,-4}/(10(n+1))
                     +G^c_{6,0}/(6(n+3))+G^c_{6,4}/(2(n+5)).  (9)

This includes W_{n+5} through U_{i,6}. All inputs to (9) are explicitly specified finite scalar operations (1)--(7), not an unspecified remainder.

The full raw residual is h_n(n+6)E_n(C). Adding y H_{n+4} and its forced odd response -(n+4)y[a C_{n+5}+e H_{n+5}] changes it by exactly L_{n+4}y. Thus

    Theta_n(C)= (n+5)/(n+4) integral_0^L (w^2/tau) E_n(C),
    Theta_n/[n(n+5)/(n+4)]=J7+B_n^(2),
    J7=integral_0^L (w^2/tau)(f_{1,7}+f_{2,7}),
    B_n^(2)=integral_0^L (w^2/tau) E_n(0)|_{f_{1,7}=f_{2,7}=0}/n.  (10)

Setting f7=0 in the last scalar expression extracts the lower-wall polynomial part; it does not modify the actual walls. The complete seventh-order contribution is n(f_{1,7}+f_{2,7}) in E_n. It comes only from the h=1 shift of W_n and the second-ray sign sigma_{n+6}=-sigma_n, so this is a sum for every even n including 2.

## 6. Constant response and representatives

Change C to C+eta and subtract the complete states (4)--(7). Their first nonzero difference is eta h_{n+2} H_{n+2}; its degree n+3 section is the complete odd response for that origin. At degree n+4 the difference solves exactly the origin-(n+2) second PDE and both ray constraints, and hence differs from eta times the accepted canonical origin-(n+2) particular section by chi(s) H_{n+4}, for a smooth periodic chi. At degree n+5 linearity and odd uniqueness give exactly eta times its accepted third section plus -(n+4)chi[a C_{n+5}+e H_{n+5}]. The degree n+6 residual difference is consequently eta times the accepted raw first residual at origin n+2 plus L_{n+4}chi. This proves, at the same raw normalization,

    Theta_n(C+eta)-Theta_n(C)=eta O_{n+2}^{(1)}.           (11)

The integral of L_{n+4}chi/(c_{n+4,1}h_{n+4}) is the integral of (chi/h_{n+4})', hence zero. On D0 O_{n+2}^{(1)}=0. This pays for use of C=0 in (10); the entire particular (1) and its derivatives remain. Changing a periodic representative at n+4 similarly adds only that derivative. Changing the representative at n+2 while subtracting the same function from the actual resonant coefficient leaves the complete lower state unchanged and reduces to the same n+4 change. No claim is made for n+8.

## 7. Rational dependence: proved bounded form, simplification continuing

The coefficient operations above contain n only algebraically and rationally; both primitives I0,IR and all wall/curve functions are independent of n. After C=0, all V_j have coefficients of growth O(n^j) at infinity. A frequency-resolved denominator audit gives:

    V2: denominators divide (n+1)(n+2);
    V3: denominators divide (n+1)(n+2);
    V4: denominators divide (n+1)(n+2)(n+3);
    V5: denominators divide (n+1)(n+2)(n+3)(n+4).

For V4 the particular q=-2,0,2 denominators divide n+1, (n+1)(n+2), (n+1)(n+2)(n+3), respectively. For V5 the q=-3,-1,1,3 denominators divide n+1, (n+1)(n+2), (n+1)(n+2)(n+3), (n+1)(n+2)(n+4), respectively. The final projected q=-4,0,4 source terms have denominators dividing n+1, (n+1)(n+2)(n+3), (n+1)(n+2)(n+3)(n+5), respectively. Hence D(n)=product_{a=1}^5(n+a) clears E_n exactly. E_n=O(n^6), so D E_n has polynomial degree at most 11.

Furthermore E_n(0)=0 as a rational identity evaluated at n=0: the signed-frequency formulas reconstruct identically zero physical sections from H_0=0 and Z_0(0)=0. All inverse factors remain nonzero there; the binomial identities remain polynomial identities. Thus the apparent factor 1/n in (10) cancels algebraically. D(n)[J7+B_n^(2)] is a real polynomial of degree at most 10, with coefficients given by the explicit finite operations and the one final integral. D(n)>0 for every n>=2. This is a proved upper bound, not a claimed exact generic degree; further cancellations are being analyzed.

An additional immediate cancellation: the only use of W_{n+5} is its first normal derivative. Substituting (7) cancels the n+4 inverse factor. In its first-wall derivative the multipliers for q=-3,-1,1,3 after (5) are -1/[2(n+1)], 1/6, -1/[2(n+3)], 1/2, respectively. The second-wall derivative has the corresponding cos-mode factors. Therefore n+4 is removable from the final scalar denominator, yielding the sharper candidate D_*(n)=(n+1)(n+2)(n+3)(n+5) and numerator degree at most 9; the exact second-wall sign and a complete tabulated audit will be written in the full proof before this sharper version is relied on.

No new scoped exclusion, realizability, genericity, or native acceptance is claimed yet. Main owns the finite polynomial consumer and the final geometry check.
