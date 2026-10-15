# C142 — arbitrary ellipsoid reference, complete author candidate

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Author research, not independent acceptance.
The unchanged target is T_ell in STATEMENT.md. The webpage MATH_NOTE is a
candidate independently checked below, not a premise. PROOF.md is the one
main manuscript; the review snapshot and blueprint.md are byte-identical
delivery copies. No numerical scattering or finite-mode surrogate is used.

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

Write tau=(0,-alpha,-1) for the coordinate shifts, distinct from the
physical positive semiaxes. Then sum y_i^2/[f^2(z^2+tau_i)] is strictly
decreasing in z>1. At infinity it is zero. At 1 its
limit is infinite if y3!=0, and greater than 1 exactly at the points of
the plane outside the displayed closed disk. There is therefore exactly
one solution of the level equation with right-hand side 1 at some z>1
for every y outside Sigma. The derivative there is negative. The implicit
function theorem and omega_i=y_i/[f sqrt(z^2+tau_i)] give the inverse and
its analyticity. Extending z by 1 on Sigma is continuous: any bounded
sequence has bounded z, and a subsequential limit greater than 1 would
give a level equation at a point in Sigma, which is impossible. The wall
of E is z=z0 and is a positive distance from Sigma.

### Lemma 1.1. Metric identity, including every first-order term

Set u=z^2, s_i=u+tau_i, D=s1 s2 s3, h=sum omega_i^2/s_i, and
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

Proof. Write V=sum tau_i omega_i^2, s=sum tau_i and
T=sum tau_j tau_k omega_i^2. Then A=-Delta+q^2(V-s),
B=sum tau_k L_ij^2+q^2 T. The Casimir Delta commutes with each rotation
and hence its square. For each pair, L_ij T=-tau_k L_ij V, and consequently
L_ij^2 T=-tau_k L_ij^2 V. For every smooth F,

    [L_ij^2,F]=(L_ij^2 F)+2(L_ij F)L_ij.

It follows, retaining both displayed terms, that
[Delta,T]+sum tau_k[L_ij^2,V]=0. Substitution gives [A,B]=0.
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

### Fixed forward foundation used in this section

The complete used statement from C048_P.md, Appendix F, is: for a fixed
bounded smooth sound-soft obstacle with connected exterior, real k>0 and
an enclosing sphere, the exact outgoing DtN T_k:H^(1/2)->H^(-1/2) is
bounded; on H1 functions with zero whole inner trace, the form

    a_k(u,v)=integral(grad u.grad conjugate(v)-k^2u conjugate(v))
                         -<T_k gamma_R u,gamma_R v>

is an isomorphism onto the dual. It yields the unique outgoing Dirichlet
solution, smooth one-sided traces for smooth data, O(1/r) decay and the
full complex far-field Rellich implication. There is no interior-frequency
exclusion and no assertion of a uniform inverse over changing obstacles.
The complete source proof was read: its Wronskian, coercive reference form,
compact perturbation, positive outgoing flux and continuation establish
this statement independently of all the new continuation estimates.
Source identifier C048, Appendix F, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; exact path and hash in
DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).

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

Use the full fixed smooth-obstacle foundation stated above Lemma 3.1.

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
              +S^(-1)sum_(i<j)(z^2+tau_k)|L_ij G|^2] dz dOmega. (3.8)

Let chi(z)=1-(z-z0)/delta on [z0,z1], zero above z1, and G_j=chi Y_j.
Since h<=1/(z0^2-1) in this collar, z^2+tau_k<=z1^2,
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

## 4. Both actual Green layers on one common complex infinity disk

The following derivation independently checks MATH_NOTE (14)-(15) and the
new COORDINATOR_GREEN_KERNEL_001.md, including its signs and explicit disk.
Neither note is an accepted premise.

### Lemma 4.1. Exact two-layer identity

With Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), nu directed out of E, and the
actual traces of Lemma 3.2,

    u_j(x)=integral_Gamma Y_j(y) partial_nu_y Phi_k(x-y)dS_y
                                      -<t_j,Phi_k(x-.)>_Γ. (4.1)

The pairing here is the complex-bilinear distribution/test pairing. The
norm estimates in section 3 use conventional sesquilinear duality; passing
to the bilinear test convention here leaves their norm bounds unchanged
and makes holomorphy in the kernel parameter explicit.

Proof. Apply Green's second identity in B_R\closure(E), punctured at x,
using (Delta+k^2)Phi=-delta_x. Equivalently,
-u_j(x)=integral_boundary(u_j partial_n Phi-Phi partial_n u_j).
The domain normal on Gamma is -nu, giving the signs in (4.1). On the outer
sphere the leading outgoing terms cancel: both fields are O(R^(-1)) and
their radial derivative minus ik times the field is O(R^(-2)), so the
integral is O(R^(-1)) and tends to zero. This proves the formula first
with the smooth traces already available for each j and then also as the
weak Sobolev pairing. Both layers remain present. QED.

### Lemma 4.2. Explicit analytic distance branch and uniform kernel bounds

Let w0=1/[16(1+z0)], v=(y-c)/f, and, for real omega in S2, set

    s(w,omega)=(omega1,sqrt(1-alpha w^2)omega2,
                               sqrt(1-w^2)omega3),
    H(w,omega,y)^2=s.s-2w s.v+w^2 v.v,
    H(0,omega,y)=1, Psi=f(H-1)/w.

The roots in s are their power-series branches at zero. Uniformly for
omega in the real sphere, y in Gamma and |w|<=w0, these functions are
holomorphic in w, including at zero, and

    |H|>=1/sqrt(2), |H+1|>=1,
    Psi(0)=-omega.(y-c), |Psi|<=6a1.                  (4.2)

The exact normalized kernels, with z=1/w, are

    K_S:=z e^(-iqz)Phi_k(X(z,omega)-y)
                   =exp(ikPsi)/(4pi f H),             (4.3)
    K_D:=z e^(-iqz)partial_nu_y Phi_k(X(z,omega)-y)
       =exp(ikPsi)/(4pi f H) [ik-w/(fH)]
                             [-(s-wv).nu_y/H].        (4.4)

They extend holomorphically, as H^(1/2)(Gamma)-valued functions, to a
neighborhood of the closed disk |w|<=w0. Their norms there are bounded
uniformly in the real omega. In particular a fixed finite constant

    C_ker=sup_(|w|<=w0,omega in S2)
                   (||K_S||H^(1/2)+||K_D||H^(-1/2))  (4.5)

is paid by the displayed elementary kernels and fixed smooth Gamma chart
norms; it is not a continued-field norm.

Proof. On |w|<=w0, ||s||<=2 and s.s=1-w^2(alpha omega2^2+omega3^2).
Since |v|<=z0,

    |H^2-1|<=|w|^2(1+z0^2)+4|w|z0
                              <1/256+1/4<1/2.

The square-root series centered at 1 therefore defines H with Re H>0,
and supplies the two lower bounds. In fact the same inequality with
|w|<=5w0/4 has upper bound 25/4096+5/16<1/2. Thus there is a strict,
common margin past the closed disk. The numerator H-1 vanishes at zero;
division by w is removable. Rationalizing it gives

    |Psi|<=f[|w|+4z0+|w|z0^2]<=6fz0=6a1,

also on a slightly larger disk. Differentiation at zero gives its stated
value. For positive real w small, rho=fH/w is precisely the positive
Euclidean distance |X(1/w,omega)-y|. This fixes the outgoing complex
bilinear distance branch, with rho=fz+Psi. It is not a Hermitian norm at
complex z. Formula (4.3) follows exactly.

Differentiating the squared distance in the source variable gives
partial_nu_y rho=-(s-wv).nu_y/H. Since
partial_rho Phi=(ik-1/rho)Phi, (4.4) follows with its negative sign.
For the source bounds note also the nonsingular identities

    partial_y_l H=-w(s_l-wv_l)/(fH),
    partial_y_l Psi=-(s_l-wv_l)/H.

All further fixed source derivatives are rational expressions with powers
of H in their denominators and bounded s,v,w in their numerators, with
only fixed powers of f^(-1). Differentiating nu adds only the fixed smooth
normal derivatives of Gamma. For example |K_S|<=sqrt(2)e^(6ka1)/(4pi f).
These formulas give uniform bounds on K_S,K_D and every fixed source-chart
derivative, using only f,z0,k and the finitely many chart and normal bounds.
In particular uniform C1 bounds give uniform H1 and hence H^(1/2) bounds
on the fixed compact surface. Cauchy's formula in w on the larger disk,
valid also for these chart derivatives, proves Banach-valued holomorphy.
The continuous inclusion into H^(-1/2) gives the second norm in (4.5).
This proves all its finiteness and uniformity claims from explicit kernels.
QED.

### Lemma 4.3. Common-radius actual radial amplitude and outgoing monodromy

Set R_*=1/w0=16(1+z0). For every j the actual normalized radial solution
has a single-valued holomorphic continuation on Omega, and

    g_j(w):=z e^(-iqz)r_j(z)

is holomorphic on a common neighborhood of |w|<=w0, including w=0, with

    |g_j(w)|<=C_G sigma_j, |w|<=w0,
    C_G=sqrt(4pi) C_ker C_src.                         (4.6)

Proof. Choose a real point omega_j maximizing |Y_j|. Its L2 normalization
implies |Y_j(omega_j)|>=1/sqrt(4pi). On the positive real tail, (4.1),
after multiplication by z e^(-iqz), says exactly

    g_j(w)=[integral_Gamma Y_j K_D(w,omega_j,.)dS
                          -<t_j,K_S(w,omega_j,.)>]/Y_j(omega_j). (4.7)

Both physical source norms were bounded in (3.7) before any continuation.
The right side of (4.7) is holomorphic on the common disk by Lemma 4.2,
and its norm is bounded by (4.6). It agrees with the actual radial solution
on a real open interval, so is its holomorphic germ near infinity. The
choice omega_j is a test evaluation of a mathematical Dirichlet mode,
not an additional physical illumination or a change to the prescribed
incident plane. No small angular value is divided by.

Equation (3.1) has holomorphic nonsingular coefficients on Omega. Its
solution and derivative continue along every compact path by successive
linear ODE disks, with uniqueness giving homotopy invariance. A large
circle enclosing [-1,1] fixes the outgoing germ and derivative because
(4.7) is already single-valued on that entire outer annulus. The Joukowski
map identifies Omega with the exterior of the unit disk, so this circle
generates its fundamental group. Every loop fixes this particular germ.
The monodromy principle therefore gives the asserted single-valued r_j.
This does not assert trivial monodromy of arbitrary solutions, or any
removability at individual radial endpoints. QED.

### Lemma 4.4. Joint compact propagation and fixed derivative bounds

On any radial compact K contained in Omega there are finite D_K,H_K>=1
such that, for all 1<=rho<=2n+1,

    |r_(n,rho)(z)|<=D_K(n+1)H_K^n, z in K.             (4.8)

Every fixed radial derivative has the analogous bound on K, with its
explicit Cauchy factor on a chosen larger compact.

Proof. Use the scaled state (r_j,S r_j'/sigma_j), whose derivative matrix
is exactly

    [0, sigma_j/S;
       (lambda_j z^2-beta_j-q^2z^4)/(sigma_j S), 0].

On paths of length <=ell in |z|<=rho0, |S|>=delta0>0, its induced l1 norm
is <=b_path sigma_j, where
b_path=(1+rho0^2+q^2rho0^4)/delta0. This uses 0<=beta_j<=lambda_j,
and sigma_j>=1. Its initial norm is <=1+C_*sigma_j by (3.6). Gronwall
along the path gives (1+C_*sigma_j)exp(b_path ell sigma_j).
From (2.2), sigma_j<=n+gamma, gamma=2+sqrt(2)q, valid for 0<=alpha<=1.
Take D_K=(1+C_*gamma)exp(b_path ell gamma), H_K=exp(b_path ell).
A finite collection of paths and endpoint disks covers K; maximize the
resulting constants. All paths stay in Omega and so have positive delta0.
Cauchy estimates on the slightly enlarged endpoint disks prove the fixed
derivative bounds. No formal radial asymptotic controls this joint limit.
QED.

## 5. Complete actual field, every fixed derivative tail and both phases

Define on Omega x Q, before making any line restriction,

    S_out(z,omega)=sum_(n>=0) sum_(rho=1)^(2n+1)
                                a_(n,rho) r_(n,rho)(z)Y_(n,rho)(omega),
    Phi(z,omega)=q d.D_alpha(z)omega,
    W(z,omega)=exp(iPhi(z,omega))-S_out(z,omega),
    F^sharp(z,omega)=overline(F(bar z,bar omega)),
    A_out=e^(-iqz)S_out.                               (5.1)

### Lemma 5.1. Full normal convergence and physical identification

W and W^sharp are holomorphic and single-valued on Omega x Q. Their
series have all fixed mixed derivatives normally convergent. On a radial
compact with constants D_K,H_K from (4.8), and angular compact with
M>=sup 2(1+||omega||), put X_K=B0 H_K M. The entire tail starting at n=J
obeys

    Tail_J<=2 C_I D_K C_S exp(a_S M+8X_K)(8X_K)^J/J!.  (5.2)

For a fixed mixed multi-index m=(m_z,m_1,m_2) in product charts, the same
tail on smaller polydisks is bounded by the right side on the enlarged
compact multiplied by m! epsilon^(-m). A finite chart cover proves the
corresponding bound on any specified compact, including all real axes.

The function

    U_tilde_E(x)=exp(ikd.c)W(z(x),omega(x))             (5.3)

is real analytic and Helmholtz on R3\Sigma and equals the actual total
field of E for the original coefficient-one exp(ikd.x) in its exterior.

Proof. The complete degree-n sum has modulus at most
2 C_I D_K C_S e^(a_S M)(n+1)^3 X_K^n/n!, including every one of its
2n+1 indices. Since (n+1)^3<=8^n,
sum_(n>=J)(8X_K)^n/n!<=e^(8X_K)(8X_K)^J/J!, proving (5.2).
Cauchy's formula in enlarged product charts gives the derivative claim.
Each separated term satisfies the real Helmholtz equation (1.2); the
normally convergent second derivatives pass it to the full sum.
At z=z0 the L2 expansion of the actual boundary plane gives
sum a_jY_j=exp(iq v0.omega). Normal convergence upgrades equality to every
point of S2. Thus W has zero trace on the whole reference wall.

By (4.6), sigma_j<=gamma(n+1), the amplitude z e^(-iqz)S_out also
converges normally including w=0, on |w|<=w0 and every angular compact,
with the bound obtained from (5.2) by D_K=C_G gamma and H_K=1.
Cauchy estimates in w and angular charts imply, uniformly for real omega,
S_out=O(1/z), (partial_z-iq)S_out=O(1/z^2), and angular derivatives
of the amplitude are bounded. The coordinate asymptotics in Lemma 3.1
give the physical Sommerfeld condition. The real analytic inverse X
establishes regularity on all R3\Sigma. Fixed exterior uniqueness
identifies (5.3) with the actual field. The prefactor restores exactly
the original plane, its phase, direction, frequency and unit coefficient.
The reflected series has the same normal convergence by conjugation.
QED.

### Lemma 5.2. Linear angular growth and the two retained phase corrections

For |z|>=R_* and every omega in Q,

    max(|A_out|,|A_out^sharp|)
              <=C_A exp(B_A(1+||omega||))/|z|,         (5.4)
    C_A=max(1,2 C_I C_G gamma C_S),
    B_A=2(a_S+8B0).

At every common zero W=W^sharp=0, put mu=d.omega and

    g=Phi-qz=qz(mu-1)
       +q d2[sqrt(z^2-alpha)-z]omega2
       +q d3[sqrt(z^2-1)-z]omega3.                    (5.5)

Then exactly

    exp(ig)=A_out, exp(-ig)=A_out^sharp.               (5.6)

Consequently |z| is bounded over each bounded angular subset of the
common zero set, and a fixed L0>0 satisfies

    |Im(qz(mu-1))|<=L0(1+||omega||).                  (5.7)

Proof. Sum the three bounds (2.5),(2.7),(4.6) including the complete
multiplicities, as in (5.2). This gives (5.4). Conjugation preserves
Omega,Q and both norms, so the bound for A_out^sharp is identical.
Because D_alpha^sharp=D_alpha and q,d are real, Phi^sharp=Phi; (5.6)
follows from the two zero equations and the full-field definition (5.1).
Taking the larger of their moduli yields

    |z| exp(|Im g|)<=C_A exp(B_A(1+||omega||))         (5.8)

when |z|>=R_*. Dropping the exponential proves local radial boundedness;
smaller z are already bounded. The sum of the two corrections in (5.5)
is bounded in modulus by q||omega||, using the operator norm in (1.1)
and Cauchy-Schwarz, not by declaring either correction zero. Taking
logarithms in (5.8), and increasing a fixed constant, gives (5.7).
For |z|<R_* bound |qz(mu-1)| directly by qR_*(1+||omega||).
For example L0=qR_*+log C_A+B_A+q is a valid fixed choice.
At alpha=0 the middle correction is exactly zero by its definition;
the last correction is still retained. For 0<alpha<1 both are retained.
QED.

## 6. The compact-cut curve theorem and the two same-line restrictions

### Lemma 6.1. Exact compact-segment curve law

Let C be a closed connected pure one-dimensional analytic subset of
C_mu x (C_z\[-1,1]). Assume that |z| is bounded on C over every bounded
mu disk, and that q>0, r0>=4 and L>=qr0 satisfy

    |Im(q(mu-1)z)|<=L(1+|mu|) on C.                   (6.1)

If C contains a point with real z>1, then z is constant on C. No proper
projection, finite global sheet number, radial graph, endpoint removability
or field trace on the segment is assumed.

This is exactly C140_PROOF.md Lemma 5.2, with its Lemma 5.1. The complete
carrying proof was read, not just its verdict. Source identifier C140,
Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f;
full path and hash in DEPENDENCIES.md; paper_id/arXiv_id not applicable.
We reconstruct its proof to expose every cut-end hypothesis here.

Proof. Over a bounded closed base disk, the closure K of the relevant
curve portion in C2 is compact, by local radial boundedness. Every added
point has z in [-1,1], since C is closed in C x Omega. If F is holomorphic
near the actual curve and continuous on K, bounds |F|<=b on the base
circle and all added segment ends imply the same bound inside. Indeed an
alleged larger value would force an interior maximum of
log|F|+epsilon(|mu|^2+|z|^2), for sufficiently small positive epsilon.
On any nonconstant local analytic branch its Laplacian is
4epsilon(|mu'|^2+|z'|^2), not identically zero. The subharmonic maximum
principle forbids that maximum. This covers vertical and ramified branches.

The local branch fact used here is C139_PROOF.md section 2.2 in its exact
scope: a proper common holomorphic zero set in a complex surface has a
closed pure one-dimensional part, with finitely many parametrized analytic
branches at each point; its connected components are closed analytic.
The construction chooses a transverse variable, fixes the root count by
a contour, obtains its monic root polynomial from contour power sums,
removes repeated factors over meromorphic germs, and makes the finite
local monodromy single-valued by a power substitution. Bounded roots then
remove at the origin. Restricting other equations retains whole branches
or only isolated points. This is local finiteness, not a global covering
assumption. Its exact source identifier is C139, section 2.2, commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path and hash are in
DEPENDENCIES.md, paper_id/arXiv_id not applicable.

For R>1 put L_R=L(R+2) and consider over |mu-1|<=R

    F_R=tanh(pi q(mu-1)z/(8L_R))/(mu-1),
    F_R(1,z)=pi qz/(8L_R).

The argument has imaginary part at most pi/8 on the curve, so there is
no tanh pole and |tanh|<=1 there. This follows from
|tanh(x+iy)|^2=(sinh^2 x+sin^2 y)/(sinh^2 x+cos^2 y).
On the base circle |F_R|<=1/R. At every added segment end |z|<=1 and
the argument has modulus <=pi qR/(8L_R)<=pi/32<1/2. Using
|tanh w|<=2|w| for |w|<=1/2, obtained from the sinh and cosh series,
gives the retained nonzero-end cost

    |F_R|<=pi q/(4L_R)<=1/R.                           (6.2)

The quotient at mu=1 is removable. Poles avoid both the actual curve and
the added ends, so F_R is continuous on K. Compact comparison applies.
Letting R tend to infinity at any fixed curve point gives
|z|<=8L/(pi q) globally on C.

Now set u(mu)=log max(1,sup{|z|:(mu,z) in C}), with empty fibers
contributing 1. This is finite, nonnegative and bounded above. Whenever
its supremum is positive it is attained outside the segment; the same
compactness for a converging sequence of base points proves upper
semicontinuity, including at empty fibers. If a harmonic h majorizes u
on a disk circle, then h>=0 inside. With H holomorphic and Re H=h,
compare F=z exp(-H(mu)) on the compact curve over the disk. Its modulus
is at most 1 on the base circle and on every added end, because |z|<=1
and h>=0 there. Compact comparison gives u<=h throughout, including the
floor 1. For harmonic h continuous only up to the circle, inward dilation
plus its uniform boundary error supplies the same comparison in the limit.
Thus u is subharmonic on the whole plane. A bounded-above subharmonic
function there is constant: any positive Laplacian mass forces logarithmic
growth of circle means, and zero mass leaves a bounded-above harmonic
function. The constant is positive because a given fiber has real z>1.

An attained fiber maximum is therefore a global maximum of |z| on C at
an actual point of Omega. The maximum modulus principle makes z equal to
that value on every local branch through it. By finite local branches,
the locus of this value is open in C as well as closed. Connectedness
extends it to all C. This proves the lemma with every finite and infinite
radial end paid, and without assigning any field value on the cut. QED.

### Lemma 6.2. Same-line common germs through a real radius are constant-radius

Fix real omega0!=+d,-d. Let u,v be a real orthonormal tangent basis to S2
there, ell_+=u+iv, ell_-=u-iv. The two complex lines through omega0 are
contained in Q and have affine parameterizations

    omega_±(mu)=omega0+ell_±(mu-d.omega0)/(d.ell_±).     (6.3)

Every nonconstant holomorphic common-zero curve germ of
W(z,omega_±(mu)), W^sharp(z,omega_±(mu)) through real z>1 has constant z.

Proof. The identities omega0.ell=ell.ell=0 put each complete line in Q.
Because d is real, d.ell_±=0 would give both d.u=d.v=0, hence
d=±omega0, excluded. Thus (6.3) is legitimate. Its norm is bounded by
A_line+B_line|mu|. Equations (5.7)-(5.8) pay both local radial boundedness
and (6.1), with one finite line-specific L, enlarged to at least 4q.
Uniformity as omega0 tends to ±d is not claimed or needed.

The same-line common zero set is proper: at mu=d.omega0 and real
z tending to infinity, |exp(iPhi)|=1 while S_out=O(1/z). It has no
two-dimensional component. The pure curve part and a closed connected
analytic component carrying the given germ exist by the local branch
construction in Lemma 6.1. Apply its compact-cut theorem to that component.
Both functions were defined on the entire product in (5.1) before being
restricted to this same line. Reflecting a restricted function would in
general switch to the conjugate line, and is not what is done here. QED.

## 7. Only the infinity-accessible fluid and its actual wall

Write G_D=R3\closure(D) and

    O_infinity=the unbounded component of G_D\Sigma,
    M=partial D.

It is the unique unbounded component, since the complement of a sufficiently
large ball is contained in G_D\Sigma and is connected. Define A_acc to be
the points x in M\Sigma for which a sufficiently small one-sided wall
chart has its whole connected exterior half-neighborhood in O_infinity.
No assertion that removing Sigma leaves G_D connected is made.

### Lemma 7.1. Nonempty relatively clopen accessible wall

A_acc is nonempty, relatively open and relatively closed in M\Sigma.
It is also open in M. If A_acc is proved contained in partial E, then
A_acc=M.

Proof. For openness, a smaller chart around any neighboring wall point
has its connected exterior half contained in the same original exterior
half-neighborhood. For relative closedness, let x_l in A_acc tend to
x in M\Sigma. Choose one wall chart at x avoiding Sigma. Its exterior
half-neighborhood is connected and lies in G_D\Sigma. For sufficiently
large l it intersects the exterior collar of x_l, hence O_infinity.
It is therefore wholly in that component, showing x in A_acc.
Since M\Sigma is open in M, A_acc is open in M as well.

For nonemptiness, Sigma lies in the plane (x-c).e3=0. The nonempty open
material D has a point off this plane. Choose v=e3 or -e3 so that some
point has positive v.(x-c). The maximum h of that linear function on
the compact closure(D) is positive and attained at a wall point x_*.
For every t>0, x_*+tv has height greater than h, hence lies outside
closure(D), and its height stays positive so it avoids Sigma. This ray
connects to infinity. Its initial portion belongs to the local exterior
half-neighborhood at x_*; that connected neighborhood consequently lies
in O_infinity. Thus x_* is accessible.

The final assertion is deliberately conditional on actual containment:
partial E is compact and has positive distance from Sigma. If
A_acc subset partial E, its closure in M cannot meet Sigma. Relative
closedness then makes A_acc closed in all M. It is a nonempty open and
closed subset of the stipulated connected full boundary M, so A_acc=M.
The containment will be proved below, before this last inference is used.
QED.

### Lemma 7.2. Actual comparison and dense accessible regular points

Equality of the stipulated complete complex far fields gives

    U_D=U_tilde_E on O_infinity.                       (7.1)

At each x in A_acc the actual exterior traces give

    U_tilde_E(x)=0, grad U_tilde_E(x)=q_D(x)nu_D(x),
    q_D=partial_nu_D U_D.                             (7.2)

Points in A_acc with q_D!=0 and omega(x)!=±d are relatively open dense
in A_acc. These assertions make no comparison in any hidden component
of G_D\Sigma.

Proof. Outside a large ball, the outgoing difference of scattered fields
has zero full far field, hence is zero by the precise Rellich implication
of Appendix F. Both total fields solve Helmholtz on O_infinity, and
unique continuation from that far open region proves (7.1). A wall chart
in the definition of A_acc avoids Sigma; U_tilde_E is analytic through
it and equals the actual smooth exterior field on its exterior side.
Taking traces and first derivatives gives (7.2), with zero tangential
derivatives from the Dirichlet condition.

The actual q_D cannot vanish on any nonempty open wall patch. If it did,
extend U_D by zero through that patch. Both interface terms in the
distributional Helmholtz equation vanish because both Cauchy traces
vanish. Interior elliptic regularity and the harmonic lift e^(kt)U_D(x)
make the extension real analytic. Vanishing on the material side forces
vanishing in a ball, then in connected G_D, contradicting the original
plane plus O(1/r). Thus {q_D!=0} is open dense on M, also in its open
subset A_acc. This is the exact local physical argument reconstructed
in C139_PROOF.md sections 3-4; it uses the actual field, including at
potential focal wall points, not an assumed value of its continuation.

Off Sigma, the inverse coordinate diffeomorphism makes omega=±d two
embedded one-dimensional coordinate curves. Their union is closed
locally off Sigma and cannot contain a two-dimensional wall patch.
Its complement is therefore relatively open dense in A_acc. Intersect
the two open dense conditions. QED.

### Lemma 7.3. The whole local complex wall, and both ruling directions

At every regular point from Lemma 7.2, a sufficiently small actual wall
patch has constant z=b>1 and W(b,omega)=0 on the entire real S2.

Proof. In real product coordinates, the differential of W at the point
is a nonzero complex scalar times a nonzero real conormal by (7.2) and
the invertible real Jacobian of X. A constant phase rotation makes
F=Re(e^(-i theta)W) have nonzero real gradient. Its real analytic zero
surface contains the smooth actual wall. Both are two-dimensional;
their implicit graphs over the common tangent plane agree locally.
The wall is consequently real analytic in this neighborhood, without a
global analyticity assumption on D.

Complexify this real graph in both of its parameters. It gives a smooth
complex two-dimensional hypersurface H in Omega x Q. On its real part
W=W^sharp=0. Fixing one real parameter and then the other, the holomorphic
identity theorem proves both vanish on H. Since dW!=0, the complex
implicit function theorem makes H exactly the local hypersurface {W=0}.
The complex coordinate Jacobian is invertible on this sufficiently small
neighborhood of the real point; no assertion about it everywhere in Q
is used.

The vectors ell_+,ell_- in (6.3) span the complex angular tangent plane.
Suppose W_z=0. Then at least one of these vectors has nonzero angular
derivative of W, because dW!=0. On Omega x that line, W=0 is locally a
curve mu=psi(z) with z nonconstant. It lies in H and hence also satisfies
W^sharp=0. Lemma 6.2 makes its z constant, a contradiction. Thus W_z!=0.
Now each of the two line restrictions yields a regular curve z=psi_±(mu).
Each is a common-zero curve, and each has constant z by Lemma 6.2.
Differentiating gives d_omega W(ell_+)=d_omega W(ell_-)=0, hence
d_omega W=0. These arguments apply at every point of a small connected
regular accessible wall patch. On its real tangents dW=W_z dz=0, so
dz=0 there and z is a constant b>1 throughout the patch.

The angular projection of this patch is an open real sphere patch,
because X is a diffeomorphism and z is constant. The real analytic
function W(b,.) vanishes on that open set and hence on connected S2.
Equivalently its holomorphic extension vanishes on connected Q by
real-form uniqueness. Only at this point has a whole confocal zero wall
been obtained. No projection of the unknown nonconfocal wall condition
onto individual modes was made. QED.

## 8. Current-coordinate full confocal exclusion, then whole material

### Lemma 8.1. No second whole confocal zero wall for the actual plane

For the full W of (5.1), two identities W(a,.)=W(b,.)=0 on S2 with
1<a<b are impossible.

Proof. On the closed shell set rho_j(z)=integral_S2 W(z,omega)Y_j dOmega.
Smoothness, (1.2), selfadjointness of A,B and (2.1) give exactly

    (S rho_j')'+(q^2z^4-lambda_jz^2+beta_j)rho_j/S=0,
    rho_j(a)=rho_j(b)=0.

Integrate against conjugate(rho_j), retaining both zero endpoints:

    integral_a^b S|rho_j'|^2
      +integral_a^b (lambda_j z^2-beta_j)|rho_j|^2/S
                =q^2 integral_a^b z^4|rho_j|^2/S.      (8.1)

Since 0<=beta_j<=lambda_j,
lambda_j z^2-beta_j>=lambda_j(a^2-1). Every coefficient with
lambda_j>q^2b^4/(a^2-1) is identically zero. Compact resolvent leaves
only finitely many indices below this threshold, with all multiplicities.
The complete basis therefore gives an exact finite representation of W
on the open shell, first in L2 and then pointwise by smoothness. This is
exact elimination after two whole zero walls, not an approximation to
the original single-wall field.

Continue the finitely many remaining rho_j by their nonsingular real
ODE to every z>1. With v_j=P^(1/4)rho_j, equation (3.4) holds. Its
potential is real and integrable on each [z1,infinity), z1>1. The energy
E_j=|v_j'|^2+q^2|v_j|^2 satisfies
|E_j'|<=|V_j|E_j/q. Gronwall bounds v_j and hence rho_j=O(1/z).
The finite sum is a smooth Helmholtz field off Sigma and is O(1/rphys)
uniformly in physical direction. No radial phase assumption is needed
for these finitely many solutions.

On z>a the original W has whole zero inner trace, the same coefficient-one
plane at infinity and an outgoing scattered part. Thus (5.3) is the
actual total field of the smaller confocal obstacle E_a by fixed forward
uniqueness. Sigma is strictly inside E_a. Both this field and the finite
continued sum solve Helmholtz on its connected actual exterior; their
equality on the open shell continues to infinity. One is p+O(1/rphys),
with |p|=1, and the other is O(1/rphys), a contradiction. This proves
the current-coordinate exclusion without importing C136 or widening the
axial statement C048(A). QED.

### Proposition 8.2. Accessible wall containment precedes whole-boundary closure

Under the equal-far-field hypothesis, D=E for 0<=alpha<1.

Proof. Every regular accessible point of Lemma 7.2 gives a whole confocal
zero trace at its radius b by Lemma 7.3. The original whole trace z=z0
already vanishes. Lemma 8.1 forces b=z0. The regular points are dense
in A_acc, and X has continuous inverse there, so

    A_acc subset partial E.                           (8.2)

Now, and only now, the positive distance between partial E and Sigma,
the relative closedness in Lemma 7.1 and the original boundary
connectedness give A_acc=M. Thus the whole boundary M is contained in
partial E. There was no need to compare fields inside a hidden fluid
component, or to assume that deleting the disk preserves connectedness.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface has an invertible tangent derivative, since both
tangent spaces have dimension two. The inverse function theorem makes
its image open, and compactness makes it closed. It is nonempty, hence
M=partial E. An invertible affine map from a sphere shows that the
complement has exactly the bounded component E and the unbounded outside.
D is disjoint from its own boundary; its intersection with either
component is both open and closed. Boundedness excludes the outside and
nonemptiness forces the inside. Therefore D=E. This last material argument
is precisely the local full-boundary closure of C139 section 6, with
the new accessible-wall step paid before it. QED.

## 9. Endpoints and the exact historical scope

### 9.1 The oblate endpoint is already included directly

For a1=a2>a3, alpha=0. The actual formulas are

    D_0(z)=diag(z,z,sqrt(z^2-1)),
    A=-Delta+q^2(1-omega3^2), B=-L_12^2,
    P=z^2(z^2-1), Sigma={y3=0,y1^2+y2^2<=f^2}.

Every computation and estimate in sections 1-8 applies with these values.
The repeated radial zero at 0 lies in the deleted cut. B need not have
compact resolvent or simple spectrum; the finite A-eigenspace construction
retains its full multiplicities. The real metric on z>=z0>1 is uniformly
nondegenerate on the fixed collar, the Green kernels have the same disk,
and the accessible wall proof uses the circular focal disk exactly as it
uses an elliptical one. No passage to alpha=0 by continuity is invoked.

### 9.2 The prolate endpoint, and consistency with the precise C141 theorem

The already established historical theorem C141 T_pro_all states: for every
k>0, center c, real unit axis b and independently fixed real unit direction
d, with a_parallel>a_perp>0, the same coefficient-one plane exp(ikd.x)
and equality of complete complex far fields between its prolate reference
E and any TASK-defined smooth CB competitor imply D=E, without direction
exceptions, nesting, focal inclusion, symmetry or simple-spectrum conditions.
Its full PROOF, DEPENDENCIES, actual native return and acceptance have been
read. The source is C141_PROOF.md at commit
83e882173d92252065ae4c7838258b69c2acd679, with its exact binding in
DEPENDENCIES.md. The actual correct response is a distinct scoped evidence
record, not a premise for the triaxial estimates.

The current proof also has a direct endpoint check. For alpha=1 use
D_1=diag(z,sqrt(z^2-1),sqrt(z^2-1)) and
Sigma={c+t e1:|t|<=f}. Its real inverse is
z=(|x-c-fe1|+|x-c+fe1|)/(2f), with the displayed coordinate divisions
giving omega. Thus it is a real analytic diffeomorphism off the segment.
The metric calculation, full joint spectral construction and every bound
above hold directly for alpha=1; S=z^2-1 and P=(z^2-1)^2 on Omega.
The segment is contained in the plane y3=0, so the nonempty-accessible-wall
and closure proof in section 7 is still valid. One need not assume or use
connectedness after segment deletion. The confocal energy proof is unchanged.

For an exact convention check against C141, with its symmetry axis relabeled
e1 and angular eigenvalues Lambda and azimuthal order m, our joint values
are lambda=Lambda+q^2 and beta=Lambda-m^2. Substitution into (3.1) yields

    (z^2-1){[(z^2-1)r']'+(q^2z^2-Lambda)r}-m^2r=0,

which is precisely its full-order prolate radial equation after division
by z^2-1. This is a check of accurate reuse, not an assumption of m
conservation when 0<alpha<1, and prolate coverage is not counted as new.

### 9.3 Sphere: the exact C139 scope and a complete interface reconstruction

C139 B_all is the precise sphere theorem: for every k>0, d in S2, radius
a>0 and center c, equality of the same coefficient-one plane's complete
complex far field between B_a(c) and any TASK-defined smooth CB competitor
implies D=B_a(c), without a center-location or relative-position assumption.
Its local-wall and material proofs, its full displayed reconstruction,
DEPENDENCIES and actual response have been read. Its source identifier
is C139 B_all, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
exact path and hash in DEPENDENCIES.md. It is not a triaxial theorem.

For completeness the exact sphere interface needed here can be reconstructed
from the current lemmas and C048's explicit outgoing functions, so no
unprovided older C138/C059 text is needed for a step of this manuscript.
Set z=|x-c|/a>0, q=ka and X=c+az omega. The angular basis is the full real
degree-n harmonic basis, with lambda=n(n+1), multiplicity 2n+1. Its
evaluation bound is (2.6) and the actual incident coefficients satisfy
|a_nm|<=sqrt(4pi)e^q q^n/n! by the same whole-block Taylor argument.
The normalized radial solution is

    r_n(z)=h_n(qz)/h_n(q),
    h_n(t)=(-i)^(n+1)e^(it)t^(-1)
                 sum_(j=0)^n (n+j)!(i/t)^j/[2^j j!(n-j)!]. (9.1)

Substitution gives (z^2 r_n')'+(q^2z^2-n(n+1))r_n=0. The real/imaginary
Wronskian of h_n is t^(-2), as proved in C048 Appendix F from its l=0
initial value and recurrence; hence h_n(q)!=0 at every real q>0.
Each r_n is single-valued and holomorphic on C*, and z e^(-iqz)r_n is
a finite polynomial in 1/z times a fixed constant. This is an exact
convergent expression, not an asymptotic ansatz.

The fixed-sphere inverse and collar lift give the same source bounds
||t_nm||H^(-1/2)+||Y_nm||H^(1/2)<=C sqrt(1+n(n+1)) and
|r_n'(1)|<=C(1+n(n+1)). To check the metric explicitly, volume is
a^3 z^2 dz dOmega and gradient energy is
a integral[z^2|G_z|^2+|grad_S2G|^2]dz dOmega, while dS/h_z=a at z=1.
Thus the lift, inverse, Green pairing and weak trace proof of Lemma 3.2
apply with these coefficients. Its compact scaled system is

    (r_n,z^2r_n'/sigma_n)'=
    [0,sigma_n/z^2;(n(n+1)-q^2z^2)/sigma_n,0]
                              (r_n,z^2r_n'/sigma_n).

Gronwall on compact paths in C* supplies D_K(n+1)H_K^n and Cauchy
derivative bounds. In the two Green kernels use f=a, s(w,omega)=omega,
|v|=1 and w0=1/32; then H^2=1-2w omega.v+w^2 v.v. Every branch,
source derivative and Sobolev bound in Lemma 4.2 holds, with an even
simpler polynomial H^2. Maximum real evaluation and the actual two-layer
identity give |z e^(-iqz)r_n(z)|<=C(n+1) on |z|>=32. This supplies
the joint infinity bound independently of the individual denominator
in (9.1).

The same sum and explicit derivative-tail argument as in section 5 now
construct the entire actual sphere field W(z,omega) on C* x Q, including
all n,m. Its two-phase estimate has g=qz(d.omega-1), with no correction,
and |A_out|,|A_out^sharp|<=C exp(B(1+||omega||))/|z| at infinity.
At a real wall point of radius b>0, choose epsilon<min(b,1) and restrict
the same-line common-zero set to C_mu x (C_z\[-epsilon,epsilon]).
In t=z/epsilon it satisfies Lemma 6.1 with positive q'=q epsilon,
local radial boundedness and a suitable L. Its initial t is >1. That
lemma forces constant t and hence constant z. This restriction introduces
no assumed field behavior at the artificial cut; the proof pays its
coordinate ends exactly as before. Both rulings and the two-parameter
wall complexification consequently give a whole spherical zero trace
at each accessible regular radius.

Two such whole traces at 0<a0<b0 give, in the complete harmonic basis,

    integral_(a0)^(b0) z^2|rho_nm'|^2
      +n(n+1) integral_(a0)^(b0)|rho_nm|^2
                      =q^2 integral_(a0)^(b0)z^2|rho_nm|^2.

Thus all degrees with n(n+1)>q^2 b0^2 vanish exactly. Each remaining
solution has v=z rho satisfying v''+[q^2-n(n+1)/z^2]v=0, whose real
integrable potential bounds its energy and gives rho=O(1/z). Continuing
this finite field in the actual smaller-ball exterior contradicts the
coefficient-one plane, exactly as in Lemma 8.1. The radius must therefore
be 1. Finally apply Lemmas 7.1-7.2 with Sigma={c}, which lies in a plane:
the same support ray proves nonempty accessibility, the same connected
local half-neighborhood proves relative clopenness, and containment in
the sphere gives positive distance from c before boundary connectedness
closes all M. The full material argument then gives D=B_a(c).
This reconstructs precisely C139's scope; it claims no new sphere result.

## 10. Dependency, reproduction and candidate boundary

All axes, the original real d and every real k>0 are retained. The proof
uses the given CB hypotheses; it adds no nesting, focal-disk containment,
competitor symmetry, analyticity, convexity, star shape, smallness, handle
restriction or simple spectrum. The new reference scope is strict triaxial
and oblate; sphere and prolate remain the accurate C139/C141 old scope.
The assertion is not general uniqueness for two arbitrary nonellipsoids.

Analytic reproduction: verify the tangent metric cofactor and its drift;
the full commutator identity and form inequalities; finite A-eigenspace
joint diagonalization; the block compressed gaps and parity; whole-block
plane Taylor remainder; real Jost normalization and its flux; the fixed
metric lift and both weak source norms; signed two-layer Green formula;
the common distance branch and source derivatives; outgoing-only monodromy;
all-degree normal tails and fixed derivative factors; whole-field sharp
and both phase corrections; compact-cut comparison with nonzero end costs;
both actual wall parameters and both ruling directions; the complete
two-wall energy identity; then accessible containment before whole-boundary
clopenness and material closure. The oblate and sphere/prolate checks are
direct, not parameter-continuity assertions.

No large numerical search, optimization, finite scattering truncation,
formal proof, or external research-paper theorem supplies a missing step.
NIST DLMF 29.18(ii) and 29.11 were read only as terminology/separation
consistency sources (paper_id DLMF29.18/DLMF29.11, theorem_id not applicable,
arXiv_id not applicable). They are not quantitative premises. The exact
local carrying statements and immutable source bindings are in DEPENDENCIES.

The author self-audit identifies no remaining mathematical gap in the
assembled full T_ell candidate. This is not an independent verdict.
The single first open validation arrow is: the exact frozen full target,
proof and carrying sources -> coordinator-owned independent native review.
No review, Horizon or GitHub write is dispatched here, and no extension
has started. General CB remains unresolved beyond this reference class.


# theorem T_ell — original complete final target

## statement

The complete original input is reproduced below without shortening. Its
mathematical target is T_ell in section 1, with every original quantifier
and CB hypothesis. Historical scheduling text is retained for identity;
the ten-hour upgrade and current activation instructions control execution.

````text
# C142：任意椭球参考的单入射可识别性——双角算子与焦盘可达壁

状态 PREPARED；网页发布不启动本机。用户将固定启动语交给本地 Rethlas 后，授权一次新 C142。接续 C141，不恢复旧 Goal、Pharos 或定时任务。

## 1. 唯一目标与准确范围

终极目标仍是一般 CB 唯一性。本轮去掉参考椭球的旋转对称限制，不要求竞争者对称，不从局部扰动或更多模态反测试重新开始。

固定任意 k>0、实单位入射 d、中心 c、正交主轴 e1,e2,e3 与半轴 a1>=a2>=a3>0。令

    E={x: sum_i ((x-c)·ei)^2/ai^2 <1}。

唯一主目标：对任意题定合法光滑 CB 障碍 D，

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E。                 (T_ell)

原 p=exp(ik d·x) 的系数始终为一，只使用该固定 k,d 的完整复远场。D 非空有界、材料路径连通，完整边界紧致、嵌入、单侧 C∞ 且连通，自身外域连通；不加位置、嵌套、焦盘包含、解析、凸、星形、近参考、无柄或谱简单假设。

球和长旋转椭球分支分别由 C139/C141 准确继承。本轮真正新增范围是三轴不等和扁旋转椭球，不能将旧分支重复计数。若证明只覆盖严格三轴、某个方向或额外条件，必须缩小结论而非保留 T_ell 的标签。即使整个 T_ell 完成，也不是两件任意非椭球障碍的一般 CB。

## 2. 固定前件与新草图身份

仓库 ddd99-debug/single-far-field-root。
C141 正文 ref=83e882173d92252065ae4c7838258b69c2acd679；接受 ref=d2f0f7250193daf5cd2cf505333c12b1b336ed20；终场回执 ref=92baae644a7c72590ea19fb4c95fa12a9595a82b。准确路径见 SOURCES.md。

先读 C141 的完整 PROOF、DEPENDENCIES、实际响应及 ACCEPTANCE，复用其完整角谱泄漏方法、原实际出射逆、曲线刚性与两族复直线的准确范围。C140 的抽象切口曲线引理也须给新验证者全文。C136 的任意方向共焦排除可选使用，但不要只读标签。

MATH_NOTE.md 的双角算子、径向算子铅笔、Green 表示在无穷处的解析控制和可达壁闭合，是本次网页侧新增待核推导，不是 RETHLAS_VERIFIED。先核实，发现错误则保留最小失败式并修正；目标公式不是公理。旧稿末尾复制的任务文字只作历史绑定，不执行其调度。

## 3. 四个承重对象，按此顺序实际推进

### A. 真实三轴方程与联合角谱

使用 MATH_NOTE 的归一化：f=sqrt(a1²-a3²)、alpha=(a1²-a2²)/f²、q=kf、z0=a1/f。
对非球形可取0<=alpha<=1；alpha=1是C141已解决的长旋转分支，本轮重点0<=alpha<1。

核对两个角算子 A、B 的完整坐标恒等式、[A,B]=0及0<=B<=A，建立整个 L²(S²) 的实联合本征基。所有重数必须保留；不能把无轴对称问题重新拆成守恒 m 扇区。

利用 A 减去常数后是 -Delta_S² 加有界二次势，其球谐次数带宽仍为2，建立按总次数的完整谱簇估计、全复角Q上的增长和同一个原壁平面波系数的阶乘衰减。不能用固定少数联合本征函数代替整个空间。

### B. 完整实际场的焦盘外延拓与足够增长

联合径向方程见札记。先在实 z>1 建立出射 Jost 解、非零通量和原壁归一化，再用固定真实椭球外域逆控制归一化初值。

本次优先尝试一个不同于C141加权Hankel级数的方案：对每个已识别的实际单模外域场，用完整 Green 单层/双层表示，在一个合适的实角方向上证明 z exp(-iqz)r_j(z) 在共同复无穷邻域全纯。该共同邻域只依赖固定几何，不依赖模态；相关常数必须由真实边界范数支付，不把未知全场继续范数定义为常数。

随后由径向ODE沿切口补域继续、缩放状态和实际角系数证明全求和及全部固定阶导数尾。目标是同一完整场在 Omega×Q 的全纯延拓，Omega=C\[-1,1]，以及能支持两族直线的线性指数角增长。允许比全Q估计更弱但足够的线别估计，不把强充分版本变成必须解决的第二原题。

### C. 同一个实际场的两相位与共焦零壁

保留两个非零的有界相位修正 sqrt(z²-alpha)-z、sqrt(z²-1)-z。先定义整个 W^sharp，再和 W 限制到同一复直线；禁止先限制后错误共轭换线。

实际支付 C140/C141 切口曲线引理的所有假设。用真实二维原壁的复化及两族直线证明正规可达壁片上 z 恒定，恢复整张共焦零壁，然后用已经证明的任意方向共焦排除或札记的完整径向能量重建，将常数固定为z0。

整层实际场的对应关系不可用单模、形式级数或共识代替。不能在第二张整壁尚未证明前先截断高模。

### D. 焦盘不能直接删除：只比较无穷远可达分量

实焦集是平面内的闭椭圆盘，不是直线段。一般连通开集去一个盘可能断开；禁止沿用C141的去线段连通结论。

只在 O_infty=unbounded component of G_D\Sigma 上由同远场比较实际场。定义可达壁点集合A_acc为其自身外侧局部流体领圈属于O_infty的点，均在Sigma外。

札记给出一个完整候选拓扑闭合：A_acc非空；在partial D\Sigma相对开且相对闭；若已由新实际场刚性证明 A_acc⊂partial E，而partial E与Sigma保持正距离，则A_acc在整个partial D中闭。使用原CB的边界连通性，得到A_acc=partial D，再闭合整个材料。

必须独立检查非空性、外侧领圈、相对闭性与稠密正规点；不能把隐藏流体中的场相等作为前提。这里边界连通性有真实作用，不是任意添加的限制。

## 4. 成功标准与允许的中间结论

主成功是 T_ell 的完整非形式证明，经新原生独立正确返回绑定并归档。旧 C141 不自动给这个标签。

有价值的中间成果包括：真正新的联合谱及完整场继续域；保留焦盘端和全部源的增长控制；或可作用于实际原壁的独立刚性约束。精确注明尚欠哪个箭头，不称已扩大唯一性范围。

只定义A/B、写分离方程、证明去盘会断开、复述条件性闭合、证明参考邻域开放性，均不单独构成本轮主目标完成。也不要求一开始已有完整机制；本轮按札记深入推导、修补具体缺口，不因90分钟无定理默认结束。

若完整非球形公式迫使增加假设，要公开降范围；合法反向证据如实保留，不授权大规模原题反例搜索。不要因为全CB是终极目标而把任意椭球参考与任意两件CB混同。

## 5. 执行、独立审查与Horizon

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和原生独立验证为核心，最多3个实际同时活动模型角色，包含协调器、helper、verifier和Horizon；最多一个原生验证请求在途。没有授权复建Pharos大编排或切换收费后端。

新验证者必须实际收到完整陈述、证明、所有承重前件及来源绑定。重点独立重建：真实三轴坐标算子、A/B交换与联合基、全次数及重数估计、单模真实解到Green无穷解析的非循环性、全场继续和monodromy、实际两相位同线限制、可达壁拓扑与所有几何端点。

拒绝、修复、pending与correct按实际冻结版本分别记录。旧事实图不改写；作者原生correct、Lean、人工终审、root最终裁决分开。未回不判数学错误。

本机已有Archon Horizon：完整新承重非形式证明及语义冻结后，在本机现有权限及剩余时间内可以调用。不得升级重装、绕过拒绝，或用sorry/admit/目标等价公理补主分析。仅形式化交换子代数不意味着完整散射定理已形式化。

## 6. 时限、GitHub和停止

一次新C142，最多4小时。首次本机处理授权（准备、阅读和上传也计入）前记录唯一T0，T_stop=T0+14400秒。同轮active继承时钟，已结束不重启，有后继不回滚；先检查冲突，不恢复旧Goal或Pharos。

前20分钟核对前件与新公式；20—90分钟实际推进A/B；约90分钟给关键新公式和首缺口，90—180分钟集中全场/焦盘的困难；成熟稿随时送审，约180分钟优先冻结；240分钟停止全部本轮模型研究、修订和审查。完成可提前结束，不以用满时长、额度或fact_id数量为目标。真实更早硬限制优先，不购额、不自动溢出付费API。

维持一份连贯主稿，输出STATEMENT、PROOF、DEPENDENCIES、DOMAIN_AND_VISIBLE_WALL、RESULT、STATE_DELTA、DEPENDENCY_GRAPH、SCOPE_DELTA和真实审查记录。新增数学及终场增量上传私有GitHub的author/*新分支、continuation_142新activation；旧文件用固定链接复用。完整对象索引、SHA-256和逐路径远端回读必须齐全，回复给仓库固定链接，不只给本机路径。

保护main、C064、原分叉、canonical/control、PR91和旧冻结包。旧Goal仅只读确认paused，旧定时任务不恢复。启动时准备不依赖剩余额度的保存/停机/最小归档；停止、保存与上传各自独立处理，旧任务不存在不得破坏归档。截止后只有非模型工具处理已有字节，不再开模型补总结，不自动C143。

````

## proof

For a1>a3 and 0<=alpha<1, sections 1-5 construct the exact coordinate
operators, entire joint spectrum and full actual coefficient-one field,
including both physical Green layers, every degree/multiplicity, all fixed
derivative tails, single-valued outgoing continuation and both retained
phase corrections. Section 6 pays the exact compact-cut curve theorem
on each of the two same-line restrictions of the full W and Wsharp.
Section 7 compares the fields only in the infinity-accessible component
of the actual competitor exterior and obtains local wall rigidity from
both real wall parameters and both complex ruling directions. Section 8
derives the current-coordinate complete confocal energy exclusion, obtains
accessible-wall containment in partial E, and only then uses positive
distance from the focal disk and the original connected full boundary to
close the entire boundary and material. Section 9 directly includes the
oblate endpoint and supplies the accurate prolate and sphere cases without
a limiting-parameter or missing-source premise. Thus equality of the
stipulated complete complex far fields implies D=E throughout the exact
original T_ell scope.

This is the full author candidate for independent native review, not an
independent verification or final root acceptance. The sole first open
validation arrow is the exact frozen full packet and carrying sources to
the coordinator-owned independent native review. No verified blueprint,
formal proof, broader general-CB conclusion or extension is claimed.
