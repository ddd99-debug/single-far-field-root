# Full first-order freedom at the complex dipole base

Root author candidate, not yet independently or natively verified.
It is a complete linearized kernel statement using the explicitly identified
certified infinite operator in the first-order construction as a dependency.
That full proof and certificate must accompany any fresh submission; a
previous verdict alone is not its mathematical premise.

Fix k=1, a,b the two roots isolated in the first-order construction,
Psi(theta)=theta_x+i theta_y, h_l=j_l+i y_l, and tau_l=h_l(b)/h_l(a).
Write kappa_R=j1'(R), R=a,b. All radial and azimuthal fields below use
the entire spherical geometry, including the poles.

## The claim

Suppose W is an outgoing homogeneous Helmholtz solution for r>a, smooth
up to r=a, and there are real smooth functions rho_a,rho_b on S2 such that

    W(R theta)=Psi(theta)rho_R(theta),  R=a,b.                 (1)

Then for a single real constant c,

    W(r,theta)=c h1(r)/h1(a) Psi(theta),
    rho_a=c,  rho_b=c tau_1.                                 (2)

Conversely every real c gives such a solution. Thus the kernel of the full
real shape/common-outgoing-field linear problem is exactly one dimensional
over the reals. In particular it is not necessary to assume that a possible
competing linearized solution has only the azimuthal modes of the chosen
ansatz. The assertion classifies all smooth outgoing homogeneous additions.

## 1. Signs of the radial transfer coefficients

The root intervals place a in (pi,3*pi/2) and b in (2*pi,5*pi/2).
For g(r)=sin r-r cos r one has g'=r sin r. Thus g is strictly decreasing
from a to 2*pi and strictly increasing from 2*pi to b, with g<0 throughout
(a,b). Therefore w(r)=-r j1(r)=-g(r)/r is positive there, vanishes at the
endpoints, and solves

    -w''+2 w/r^2=w.

For compactly supported smooth z in (a,b), integration by parts gives

    integral [|z'|^2+(2/r^2-1)|z|^2] dr
           = integral w^2 |(z/w)'|^2 dr >=0.                 (3)

The inequality extends to H_0^1(a,b) by density and boundedness of the
potential. Consequently for l>=2 and nonzero z in that space,

    integral [|z'|^2+(l(l+1)/r^2-1)|z|^2] dr
       >= [l(l+1)-2]/b^2 integral |z|^2 dr >0.              (4)

Set D_l(a,r)=j_l(a)y_l(r)-y_l(a)j_l(r). It is zero at r=a and has
positive derivative 1/a^2 there by the spherical Wronskian. If it had
another zero s in (a,b], the nonzero radial function r D_l(a,r) on
(a,s), extended by zero to (s,b), would lie in H_0^1(a,b). Its differential
equation and zero endpoint values would make the left side of (4) zero,
a contradiction. Thus D_l(a,b)>0 for every l>=2. Since

    Im(tau_l)=D_l(a,b)/|h_l(a)|^2,

we have Im(tau_l)>0 for every l>=2. At l=1 both j values vanish,
so tau_1=y1(b)/y1(a) is real and nonzero. No assertion of a generic
simple annular spectrum is used. The one possibly negative l=0
transfer coefficient will be handled by the separate certified block.

## 2. Decompose real phase traces by paired azimuthal orders

The restriction W_a has a convergent smooth spherical harmonic expansion
in an orthonormal complex harmonic basis Y_lm. Its outer-sphere trace is
obtained by multiplying each degree-l coefficient by tau_l. This follows
from the unique outgoing spherical Dirichlet solution. The sequence tau_l
is bounded and decreases geometrically at large l, by the complete Hankel
bounds in the first-order proof.

Expand the real function rho_R in azimuthal Fourier modes. Its mode p is
the conjugate of its mode -p. Multiplication by Psi=sin(theta)exp(i phi)
pairs the azimuthal modes m=1+p and m=1-p. For p=0 retain m=1 alone;
for p>=1 take the entire pair. Projection onto each such pair commutes
with the radial outgoing solution operator, since that operator depends
only on l. Rotational Fourier projection preserves smoothness at poles.

Each projected pair W^(p) still has the form Psi times a real smooth
function on both spheres. Therefore pointwise
conjugate(W_a^(p)) W_b^(p) is real. Parseval on the sphere gives

    0 = Im integral conjugate(W_a^(p)) W_b^(p) dtheta
      = sum_{l,m in this pair} Im(tau_l) |c_lm|^2.           (5)

The series is absolutely convergent; W_a is smooth and tau is bounded.

For p>=2 neither member of the pair has m=0. Thus no l=0 term occurs.
Every l>=2 summand is strictly positive unless its coefficient is zero,
by Section 1. Formula (5) removes them all. For p>=3 this removes the
whole pair. For p=2 a possible l=1,m=-1 term remains, but its paired
m=3 amplitude has already vanished. The real phase relation then forces
the m=-1 amplitude to vanish also. Hence every p>=2 pair is zero.

For p=0 the only possible survivor is l=1,m=1. It has the form c Psi;
(1) forces c real. Its outer transfer is c tau_1 Psi and is compatible
because tau_1 is real.

## 3. The exceptional m=0,2 pair has zero kernel

The p=1 pair is exactly the homogeneous version of the complete m=0/2
system in COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md. In its unnormalized
notation write W_a=X_l P_l+exp(2i phi)Y_l Q_l, with
Q_l=(1-t^2)P_l'' and Y_0=Y_1=0. The smoothness of W_a implies rapid
coefficient decrease in these bases (their norms differ from orthonormal
ones only by powers of l). Thus the parity tail sums S_j=sum_{l>=j}Y_l
are bounded and all required sums converge absolutely.

The inner real phase relation gives X=conjugate(BY). The outer one gives

    [B diag(tau)-diag(conjugate(tau))B]Y=0.

The exact residual subtraction in Section 4 of the cited complete proof
then gives HS=0, where H is its full two-parity operator on ell-infinity.
Sections 5--7 and the actual Arb certificate prove that H has a bounded
inverse, not merely that finitely many modes have nonsingular matrices.
Hence S=0, Y=0, and X=0. This disposes of the exceptional pair.

Combining all Fourier projections yields (2). Conversely (2) is outgoing,
smooth at both spheres, and has the stated real phase traces because
tau_1 is real. This proves the claim.

## 4. Consequence for the actual plane-direction second-order forcing

Let W_* be the constructed first-order field for the interpolation
(1-epsilon)U0+epsilon plane, with real shape speeds f_*,R. Any other
first-order solution for this SAME incident derivative differs by a
homogeneous solution (2). Its corresponding speed differs by the real
constant -c tau_R/kappa_R, where tau_a=1 and tau_b=tau_1.

The additive version W_p=plane+V has only azimuthal modes 0,2 and
f_* has only modes -1,1. The interpolating W_*=W_p-U0 has one additional
m=1, l=1 component. The kernel field also has only m=1,l=1, and its
shape speed is constant on each sphere.

In the quadratic Taylor forcing Q_R=f_R partial_r W(R), cross products
of a kernel field with the additive W_p/f_* have only modes 0,2.
Kernel squared terms, and its cross term with -U0, have only degree
l=1,m=1. Therefore the central m=1 forcing coefficients in ALL degrees
l>=2 are unchanged by the one real kernel parameter.

The other Taylor term is a real multiple of kappa_R Psi and can be
absorbed by the real second-order normal speed; it contributes no
imaginary phase forcing after division by Psi. Thus if the actual
nonresonant central m=1 forcing from the constructed solution fails the
smooth outgoing range criterion, no other first-order solution for this
linear incident path can repair it by a homogeneous addition.

This statement does NOT prove that the actual forcing fails that range
criterion. The observed finite coefficient growth remains exploratory;
the exact infinite asymptotic/noncancellation question is open. It also
does not exclude different nonlinear paths of incident fields or prove
anything resembling original fixed-plane global uniqueness.
