# C142 — arbitrary ellipsoid reference, working mathematical manuscript

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Author research, not independent acceptance.
The unchanged target is T_ell in STATEMENT.md. The webpage MATH_NOTE is a
candidate to be checked, not a premise. This manuscript is being developed
in place; frozen review versions, when any exist, will be separate immutable
copies. No numerical scattering or finite-mode surrogate is used.

## 1. Actual coordinates and the complete differential identity

Work in the given orthonormal principal frame, without rotating the incident
direction relative to the ellipsoid. For a1>a3 put

    f=(a1^2-a3^2)^(1/2), alpha=(a1^2-a2^2)/f^2,
    q=kf, z0=a1/f>1, Omega=C\[-1,1],
    Q={omega in C^3: omega.omega=1},
    D_alpha(z)=diag(z,sqrt(z^2-alpha),sqrt(z^2-1)),
    X(z,omega)=c+f D_alpha(z)omega.

All square roots have quotient by z tending to 1 at infinity. For alpha=0
the middle entry is exactly z. Initially 0<=alpha<1; alpha=1 and the sphere
will be treated in their precise historical scope. Complex dots are bilinear;
norms of complex vectors are Hermitian.

For 0<a<=1 the infinity-normalized root on C\[-sqrt(a),sqrt(a)] exists
by the Joukowski map. On Omega its difference from z has modulus less
than sqrt(a), since sqrt(z^2-a)-z=-a/(z+sqrt(z^2-a)). In particular

    ||D_alpha(z)-zI||<=1.                              (1.1)

For real z>1, X is a real analytic diffeomorphism onto R^3\Sigma, where

    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1}, y=x-c.

Indeed sum y_i^2/[f^2(z^2+a_i)] is strictly decreasing in z>1, where
here and only here a=(0,-alpha,-1). At infinity it is zero. At 1 its
limit is infinite if y3!=0, and greater than 1 exactly at the points of
the plane outside the displayed closed disk. There is therefore exactly
one solution of the level equation with right-hand side 1 at some z>1
for every y outside Sigma. The derivative there is negative. The implicit
function theorem and omega_i=y_i/[f sqrt(z^2+a_i)] give the inverse and
its analyticity. Extending z by 1 on Sigma is continuous: any bounded
sequence has bounded z, and a subsequential limit greater than 1 would
give a level equation at a point in Sigma, which is impossible. The wall
of E is z=z0 and is a positive distance from Sigma.

### Lemma 1.1. Metric identity, including every first-order term

Set u=z^2, s_i=u+a_i, D=s1 s2 s3, h=sum omega_i^2/s_i, and
L_ij=omega_i partial_j-omega_j partial_i. On real u>1 the exact identity is

    f^2 D h (Delta_x+k^2)
      =4D partial_uu+2D' partial_u+q^2 u^2-u A+B,       (1.2)
    A=-Delta_S2+q^2(1+alpha-alpha omega2^2-omega3^2),
    B=-L_12^2-alpha L_13^2+q^2 alpha omega1^2.           (1.3)

Proof. A tangent vector v at omega satisfies omega.v=0. Direct
differentiation of X gives g_uu=f^2 h/4, g_u,v=0, and
g(v,w)=f^2 sum s_i v_i w_i. On the tangent plane the determinant of
diag(s_i) is omega.cof(diag(s_i))omega=Dh, so the volume density is
f^3 sqrt(D)h/2 relative to du dOmega. Its radial divergence gives exactly
(4D partial_uu+2D' partial_u)/(f^2 Dh).

The inverse angular tensor multiplied by Dh is

    K=sum_{i<j} s_k (omega_i e_j-omega_j e_i)
                         tensor (omega_i e_j-omega_j e_i),
    {i,j,k}={1,2,3}.

To check it, on the tangent plane the cofactor of the restricted matrix S
is (tr(S|T))I_T-S|T. Its quadratic form is
(sum s_i-omega.S omega)|v|^2-v.Sv, which expands into
sum s_k(omega_i v_j-omega_j v_i)^2. This is precisely K. In the
Laplace divergence expression the factor h cancels against the volume
density and sqrt(D) is angularly constant. Since each rotation L_ij is
divergence-free for dOmega, the full angular operator is sum s_k L_ij^2.
In ambient derivatives, explicitly,

    L_ij^2=omega_i^2 partial_jj+omega_j^2 partial_ii
            -2omega_i omega_j partial_ij
            -omega_i partial_i-omega_j partial_j.

Thus no first-order drift has been suppressed. The angular sum equals
u Delta_S2-L_12^2-alpha L_13^2. Finally

    Dh=u^2+u(alpha omega2^2+omega3^2-1-alpha)
                      +alpha omega1^2.

Multiplying k^2 by f^2 Dh and collecting proves (1.2). As an independent
first-order check, the right-hand side with k=0 annihilates each physical
coordinate sqrt(s_i)omega_i: its coefficient is
-D/s_i^(3/2)+D'/sqrt(s_i)-(s_j+s_k)sqrt(s_i)=0.
The identity is first a real-coordinate identity. Holomorphic coefficient
continuation does not authorize division at a complex Jacobian zero. QED.

### Lemma 1.2. Full commutator and quadratic forms

On C-infinity(S^2), [A,B]=0 and 0<=B<=A as quadratic forms.

Proof. Write V=sum a_i omega_i^2, s=sum a_i and
T=sum a_j a_k omega_i^2. Then A=-Delta+q^2(V-s),
B=sum a_k L_ij^2+q^2 T. The Casimir Delta commutes with each rotation
and hence its square. For each pair, L_ij T=-a_k L_ij V, and consequently
L_ij^2 T=-a_k L_ij^2 V. For every smooth F,

    [L_ij^2,F]=(L_ij^2 F)+2(L_ij F)L_ij.

It follows, retaining both displayed terms, that
[Delta,T]+sum a_k[L_ij^2,V]=0. Substitution gives [A,B]=0.
The skew symmetry of each real rotation follows by its measure-preserving
flow. Integration by parts therefore gives

    <BY,Y>=||L_12 Y||^2+alpha||L_13 Y||^2
                       +q^2 alpha||omega1 Y||^2>=0,
    <(A-B)Y,Y>=(1-alpha)||L_13 Y||^2+||L_23 Y||^2
           +q^2 integral[1-(1-alpha)omega3^2]|Y|^2>=0. (1.4)

These assertions include alpha=0 directly. No limiting spectrum is used. QED.

## 2. The entire joint spectrum, with multiplicities

Put H=A-q^2 alpha=-Delta+V0, where
V0=q^2[omega1^2+(1-alpha)omega2^2] and 0<=V0<=q^2.
The closed H1 form defines a selfadjoint operator with compact resolvent:
in the complete spherical harmonic decomposition, the H1 unit ball has
L2 tail bounded by 1/[1+L(L+1)] above degree L, and finite heads are
compact. A bounded real potential preserves the form construction and
compact embedding. Elliptic regularity makes its eigenfunctions smooth.

For each eigenvalue of A, Lemma 1.2 maps its finite-dimensional smooth
eigenspace into itself by B. The restriction of B is real symmetric.
Diagonalize it there, simultaneously with antipodal parity, which commutes
with both A and B. This produces a complete real orthonormal joint basis
Y_j, with

    AY_j=lambda_jY_j, BY_j=beta_jY_j,
    0<=beta_j<=lambda_j.                               (2.1)

This argument does not require B to have compact resolvent. Order the
A spectrum with multiplicity, labeling positions n^2+1 through (n+1)^2
by (n,rho), 1<=rho<=2n+1. Min-max on the full sphere gives

    n(n+1)+q^2 alpha<=lambda_(n,rho)
                       <=n(n+1)+q^2(alpha+1).         (2.2)

Overlapping low clusters and every eigenspace multiplicity remain present.
No m-sector, simple spectrum or preferred direction of d has been assumed.

### Lemma 2.1. Compressed full-degree tails and parity

Let Pi_l denote the entire degree-l spherical harmonic projection, d_l=l(l+1),
nu_j=lambda_j-q^2 alpha, and N=max(2,ceil(q^2)+2). For every joint
eigenfunction indexed by (n,rho),

    ||Pi_(<=n-2r)Y_j|| <= (q^2/n)^r/r!,
       n>=N, 1<=r<=floor(n/2),                         (2.3)
    ||Pi_(>=p+2r)Y_j||
       <=(q^2/2)^r/[r!(p+1)...(p+r)]
       <=(q^2/2)^r/(r!)^2,
       p>=max(n,N), r>=0.                              (2.4)

For n>=N, Y_j has parity (-1)^n. These are full-degree block estimates,
not estimates on a fixed azimuthal order.

Proof. Multiplication by a quadratic polynomial on the sphere has only
degree differences 0,+2,-2. For completeness, a harmonic homogeneous
polynomial H_l times omega_i omega_j decomposes into harmonic homogeneous
degrees l+2,l,l-2 by successively subtracting multiples of |omega|^2;
parity excludes the other degrees. Thus V0 has this bandwidth and operator
norm at most q^2, even though it mixes the components within degree l.

For a low cutoff a, the compressed H is at most d_a+q^2. Project
(H-nu_j)Y_j=0 and invert the low compression whenever its gap is positive.
The cross block sees only the part of Y_j of degrees <=a+2, giving
E_a<=q^2 E_(a+2)/(nu_j-d_a-q^2), E_a=||Pi_(<=a)Y_j||.
For a=n-2r the denominator is at least
2r(2n-2r+1)-q^2>=nr. Iterating from E_n<=1 gives (2.3).
For a high cutoff a, its compressed H is at least d_a and similarly
F_a<=q^2 F_(a-2)/(d_a-nu_j). At a=p+2r, r>=1, the denominator is at
least 2r(2p+2r+1)-q^2>=2r(p+r). This proves (2.4), including its empty
product at r=0. The resolvents are bounded inverses of the corresponding
compressed closed forms, not a finite truncation of the eigen-equation.

For n>=N the diagonal operator d_l-nu_j on all l!=n has inverse norm
at most 1/n: below n the gap is >=2n and above n it is >=2n+2-q^2>=n.
Consequently ||Pi_(l!=n)Y_j||<=q^2/n<1. Its degree-n projection is nonzero.
The previously chosen parity eigenvector must therefore have parity (-1)^n.
This uses no simplicity of its A or joint eigenspace. QED.

### Lemma 2.2. Entire angular continuation and joint growth

Every Y_(n,rho) has a single-valued holomorphic extension to Q. With

    M=2(1+||omega||), C_S=6(N+2), a_S=N+2+2q,

one has

    |Y_(n,rho)(omega)|<=C_S(n+1)M^n exp(a_S M).         (2.5)

All fixed derivatives of each angular expansion converge normally on
compact subsets of Q.

Proof. For any real orthonormal spherical harmonic basis H_lm, the
polynomial addition identity continued in its two independent sphere
arguments gives

    sum_m |H_lm(omega)|^2
                  =(2l+1)P_l(||omega||^2)/(4pi).

One can continue first in one variable from the totally real sphere and
then in the other; Q is connected. The elementary generating function
gives P_l(t)=pi^(-1) integral_0^pi(t+sqrt(t^2-1)cos v)^l dv for t>=1.
Thus P_l(t)<=(2t)^l. Since ||omega||>=1, Cauchy-Schwarz within the entire
degree block gives

    |(Pi_lY_j)(omega)|<=||Pi_lY_j|| sqrt(l+1) M^l.      (2.6)

For n>=N the head through n is at most (n+1)M^n. Its remaining degrees
have the single parity n, and (2.4) bounds their sum by

    sqrt(n+1)M^n sum_(r>=1) sqrt(2r+1)
                       (q^2 M^2/2)^r/(r!)^2
       <=sqrt(n+1)M^n exp(2qM).

Here sqrt(2r+1)<=2^r and sum x^r/(r!)^2<=exp(2sqrt(x)); the latter
follows by comparing with the even terms of exp(2sqrt(x)), since
(2r)!/(r!)^2<=4^r. For n<N retain the head through N+1 and use (2.4)
on both tails starting at N,N+1. Their sum is bounded by
3(N+2)M^(N+1)exp(2qM), absorbed by the displayed constants. The same
bounds prove normal convergence on every angular compact. Derivatives
follow by Cauchy estimates on slightly enlarged Q charts. Their real L2
sum is the original Y_j. No angular square-root or longitude branch was
introduced. QED.

### Lemma 2.3. Factorial coefficients for the one actual incident plane

Put v0=D_alpha(z0)d, t0=q|v0|, B0=exp(t0+q^2), and

    a_j=integral_S2 exp(iq v0.omega)Y_j(omega)dOmega.

Then for every n and 1<=rho<=2n+1,

    |a_(n,rho)|<=C_I B0^n/n!,                         (2.7)
    C_I=sqrt(4pi)e^t0[1+e^t0 max(1,t0)]+sqrt(4pi)N!.

Proof. The complete degree-l projection b_l of the same plane has norm
at most sqrt(4pi)e^t0 t0^l/l!. Subtract its Taylor polynomial of degree
l-1, whose degree-l projection is zero, and bound the remainder on the
real sphere to prove this estimate. There is no multiplicity factor:
this is the norm of the entire degree-l projection, not a scalar bound
summed over individual m. For n>=N, (2.3) and parity bound the low-degree
part of a_j, after the common prefactor, by

    sum_(r=0)^floor(n/2) (q^2/n)^r t0^(n-2r)/[r!(n-2r)!]
      =[s^n]exp(t0 s+q^2 s^2/n)
      <=n^(-n)exp((t0+q^2)n)<=B0^n/n!.

For l>n use ||Pi_lY_j||<=1 and
sum_(l>n)t0^l/l!<=e^t0 t0^(n+1)/(n+1)!
<=e^t0 max(1,t0)B0^n/n!. For n<N the L2 norm of the plane gives
|a_j|<=sqrt(4pi), covered by the last term of C_I. All sums converge
absolutely. No incident coefficient is presumed nonzero or divided by. QED.

## 3. Actual radial modes and the fixed physical inverse

Write P(z)=(z^2-alpha)(z^2-1), S(z)=sqrt(z^2-alpha)sqrt(z^2-1).
Thus S^2=P, S is nonzero and single-valued on Omega, and S>0 on z>1.
Changing u=z^2 in (1.2) gives exactly

    P r''+(P'/2)r'+(q^2z^4-lambda_j z^2+beta_j)r=0.   (3.1)

Indeed 4D partial_uu becomes (D/z^2)partial_zz-(D/z^3)partial_z,
and 2D'partial_u contributes (D'/z)partial_z; since D=z^2P,
the combined first derivative is P'/2. All finite singularities lie in
[-1,1]. In particular alpha=0 gives P=z^2(z^2-1), with no singularity
on Omega or the real interval z>1.

### Lemma 3.1. Real outgoing existence, flux and physical single-mode identity

For every j there is a unique outgoing solution normalized by

    R_j^+(z)=e^(iqz)z^(-1)(1+O_j(z^(-1))),
    (R_j^+)'=e^(iqz)(iq/z+O_j(z^(-2)))                (3.2)

on the real positive half-line. Its conserved flux is

    S(z) Im(conjugate(R_j^+)(R_j^+)')=q.              (3.3)

Hence R_j^+(z0)!=0 and r_j=R_j^+/R_j^+(z0) is well defined. The real
field u_j(X(z,omega))=r_j(z)Y_j(omega), z>=z0, is exactly the outgoing
Dirichlet solution for whole-wall datum Y_j on Gamma=partial E.

Proof. On z>1 set v=P^(1/4)R. Direct differentiation, including the
first derivative removal, gives

    v''+(q^2+V_j)v=0,
    V_j=(q^2z^4-lambda_jz^2+beta_j)/P-q^2
                     -P''/(4P)+3(P')^2/(16P^2).      (3.4)

For each fixed j, this real smooth potential is O_j(z^(-2)). The Volterra
equation

    v(z)=e^(iqz)-q^(-1) integral_z^infinity
                       sin(q(t-z))V_j(t)v(t)dt       (3.5)

has a convergent successive-substitution series. Its term of order h is
bounded by [q^(-1) integral_z^infinity |V_j|]^h/h! on every sufficiently
far real half-line. Thus v=e^(iqz)+O_j(1/z); differentiating the integral
gives v'=iqe^(iqz)+O_j(1/z). The integral equation differentiated twice
gives (3.4); its derivative sign is consistent with (D^2+q^2) of the
integral kernel being V_jv. Real ODE continuation reaches every z>1.
As P^(1/4)=z(1+O(z^(-2))), this gives (3.2). Uniqueness with the two
outgoing asymptotics follows from the same Volterra equation, or the
constant Wronskian and its zero asymptotic. Equation (3.1), in the form
(S R')'+(q^2z^4-lambda_jz^2+beta_j)R/S=0, makes the flux constant.
Its limit from (3.2) is q, proving (3.3) and nonvanishing.

The coordinate identity and smooth Y_j show that u_j solves Helmholtz
and has datum Y_j. If rphys=|x-c| and theta=(x-c)/rphys, direct expansion
of the inverse coordinate equation, uniformly for theta in S2, gives
z=rphys/f+O(rphys^(-1)), omega=theta+O(rphys^(-2)),
partial_rphys z=1/f+O(rphys^(-2)), partial_rphys omega=O(rphys^(-3)).
Using (3.2) and the fixed smooth Y_j gives the Sommerfeld condition and
O(1/rphys) decay. Fixed exterior Dirichlet uniqueness identifies the
solution. This is only fixed-j existence; no joint estimate was inferred
from the O_j constants. QED.

### Lemma 3.2. Independent source bounds and normalized radial initial trace

The fixed smooth-obstacle outgoing foundation used here is C048_P.md,
complete Appendix F. Its exact statement is: for a fixed bounded smooth
sound-soft obstacle with connected exterior, real k>0 and an enclosing
sphere, the exact outgoing DtN T_k:H^(1/2)->H^(-1/2) is bounded; on H1
functions with zero inner trace, the form

    a_k(u,v)=integral(grad u.grad conjugate(v)-k^2u conjugate(v))
                         -<T_k gamma_R u,gamma_R v>

is an isomorphism onto the dual. It yields the unique outgoing Dirichlet
solution, smooth one-sided traces for smooth data, O(1/r) decay and the
full complex far-field Rellich implication. There is no interior-frequency
exclusion and no assertion of a uniform inverse over changing obstacles.
Source identifier C048, Appendix F, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; exact path and hash in
DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).

Choose delta=1/2, z1=z0+delta and Rphys=f(z1+1). On the fixed shell
X_R=B_Rphys(c)\closure(E), let C_a>=1 bound the form on H1 x H1 and
beta>0 be its inf-sup constant on the zero-inner-trace subspace. These
constants exist independently of any analytic continuation by that theorem.
Set sigma_j=sqrt(1+lambda_j), and

    C_E^2=f^3 z1^2 S(z1) delta/[3(z0^2-1)]
                          +f S(z1)/delta
                          +f z1^2 delta/[3S(z0)],
    C_*=C_a(1+C_a/beta) C_E^2/f.

Then

    S(z0)|r_j'(z0)|<=C_* sigma_j^2,                   (3.6)
    ||t_j||H^(-1/2)(Gamma)+||Y_j||H^(1/2)(Gamma)
                         <=C_src sigma_j,             (3.7)
    t_j=partial_nu u_j,

where nu points from E into its exterior, and C_src depends only on the
fixed physical shell and k. In the trace norm, Y_j denotes its pullback to
Gamma by X(z0,omega).

Proof. The metric calculation also gives the exact real volume and energy

    dx=f^3 z^2 S(z)h dz dOmega,
    integral|grad G|^2 dx
      =f integral [S|G_z|^2
              +S^(-1)sum_(i<j)(z^2+a_k)|L_ij G|^2] dz dOmega. (3.8)

Let chi(z)=1-(z-z0)/delta on [z0,z1], zero above z1, and G_j=chi Y_j.
Since h<=1/(z0^2-1) in this collar, z^2+a_k<=z1^2,
sum||L_ijY_j||^2=||grad_S2Y_j||^2<=lambda_j, and ||Y_j||2=1,
(3.8) proves ||G_j||H1<=C_E sigma_j. The piecewise linear lift is H1
and vanishes near the outer sphere. Writing u_j=G_j+w_j in the fixed
variational problem gives ||u_j||H1<=(1+C_a/beta)C_E sigma_j.

The exact area and normal scale satisfy dS/h_z=f S(z0)dOmega. Green
pairing against G_j, with the inner normal of X_R equal to -nu, gives

    a_k(u_j,G_j)=-f S(z0)r_j'(z0).

The form bound proves (3.6). For arbitrary psi in H^(1/2)(Gamma), choose
a fixed bounded trace extension E_Gamma psi in H1(X_R) with inner trace
psi and outer trace zero. Fixed smooth charts, half-space trace extension
and a partition of unity give its norm bound C_ext||psi||H^(1/2).
The weak normal identity
<t_j,psi>=-a_k(u_j,E_Gamma psi) gives
||t_j||H^(-1/2)<=C_a C_ext(1+C_a/beta)C_E sigma_j.
The trace of G_j bounds ||Y_j||H^(1/2) by C_trace C_E sigma_j.
Their sum supplies the explicit permissible C_src. Thus both physical
layer sources, not just a Dirichlet datum, have independently paid norms.
QED.

The first presently unproved arrow is the actual two-layer Green estimate
at a common complex infinity neighborhood -> the complete single-valued
two-phase field. Subsequent sections are being derived; T_ell is not yet
established.
