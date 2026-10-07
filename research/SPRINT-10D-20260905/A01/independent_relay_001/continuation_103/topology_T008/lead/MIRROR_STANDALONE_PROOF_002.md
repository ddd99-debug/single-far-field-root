# Nearby reflection-symmetric double-wall exclusion: standalone proof draft

This is a mathematical draft, not an independent verdict. Its final theorem
is restricted to the stated source family and nearby reflection-symmetric
axisymmetric walls. Original CB and SC remain separate unresolved targets.

## Definitions

Use normalized coordinates y, with Helmholtz equation (Delta+1)U=0 and plane
p(y)=exp(iy3). For the originally fixed k>0,d in S2 choose O in SO(3) with
Oe3=d and set y=k O^T x. The inverse map is x=Oy/k.

Let j_l,y_l be spherical Bessel functions, with j0(r)=sin(r)/r,
y0(r)=-cos(r)/r, H_l=j_l+i y_l, and P_l the Legendre polynomial P_l(1)=1.
Put

 T=(-15+sqrt(160pi^2-375))/4,
 a=-pi+sqrt(pi^2+T), b=a+2pi,
 phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).

The complete source family used in the theorem is

 u in [2/25,9/100], v in [1/20,3/20], chi in R/(2pi Z), z in R,
 zeta=u+i v,
 q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(y3/r)],
 q_z(y)=e^(-iz)q0(y+ze3), g=(1-t)q_z+t p, 0<t<=1.

Regular solid modes define q0 at r=0; it is entire, as is q_z. There are no
Q_j controls or other sources. The original fixed v=1/10 is included. Using
the displayed compact v interval in this proof does not assert an extension
of any old fixed-v real inverse or local solution section.

Let S(y1,y2,y3)=(y1,y2,-y3). A smooth function on S2 is axisymmetric when
invariant under all rotations about e3, and even when invariant under S.
For real smooth axisymmetric even rho_A,rho_B, define open materials

 A={r theta:theta in S2,0<=r<a+rho_A(theta)},
 B={r theta:theta in S2,0<=r<b+rho_B(theta)},

including the origin. All C2 norms below are fixed norms controlling the
function and its first two covariant derivatives on the unit sphere.
P_A f denotes the unique outgoing exterior Helmholtz solution with complete
Dirichlet boundary value f on A. U=g+P_A[-g|boundary A] is its actual total
field. Only P_A's output is outgoing. The shell is Omega=B\closure(A).

## Lemma 1: exact seed, elementary radial exclusions, all degrees

We have 0<T<5, 0<a<b<7, ab=T and
s^2=(2T^2+35T+75)/5 for s=a+b. The only radial indices with
phi_l(b)=0 are l=0,3. The axisymmetric shell Dirichlet eigenspace at
eigenvalue1 has real basis phi0 and phi3 P3. Its even and odd parts have
real dimension one each. No simplicity in the full nonaxisymmetric space
is claimed.

Proof. The elementary bounds 3<pi<22/7 suffice. For completeness,
pi=4 integral_0^1 (1+x^2)^(-1)dx exceeds four times
sum_(j=0)^7 (-1)^j/(2j+1), which is >3 by rational arithmetic; the omitted
integrand is x^16/(1+x^2)>0. Also polynomial division gives

 integral_0^1 x^4(1-x)^4/(1+x^2)dx=22/7-pi>0.

Indeed the quotient is x6-4x5+5x4-4x2+4 with remainder -4. The formula
for T then gives 0<T<5 because pi^2<10. Moreover
b=pi+sqrt(pi^2+T)<22/7+27/7=7. The definitions give ab=T and
2T^2+15T+75=20pi^2, from which the asserted formula for s^2 follows.

Use the exact recurrence z_(l+1)=(2l+1)z_l/r-z_(l-1). Define integer
polynomials A_l,B_l by

 r^(l+1)j_l(r)=A_l(r)sin r+B_l(r)cos r,
 r^(l+1)y_l(r)=-A_l(r)cos r+B_l(r)sin r,
 A0=1,B0=0,A1=1,B1=-r,
 A_(l+1)=(2l+1)A_l-r^2 A_(l-1),
 B_(l+1)=(2l+1)B_l-r^2 B_(l-1).

Because b-a=2pi,

 phi_l(b)=[A_l(b)B_l(a)-B_l(b)A_l(a)]/(ab)^(l+1)
          =(b-a)Q_l/(ab)^(l+1).

Here the following EXACT reduced polynomials result upon putting p=ab=T
and s^2=(2p^2+35p+75)/5:

 Q0=0,
 Q1=1,
 Q2=9+3p,
 Q3=0,
 Q4=-4725-3150p-600p^2-32p^3,
 Q5=-382725-255150p-48195p^2-2457p^3-(9/5)p^4,
 Q6=-39293100-23856525p-3206385p^2
                         +163863p^3+(189126/5)p^4+(5901/5)p^5.

These finite identities can be checked without any approximation: reduce
A_l and B_l modulo r^2-sr+p to A_l=A_l,0+A_l,1 r and
B_l=B_l,0+B_l,1 r. Then Q_l=A_l,1 B_l,0-B_l,1 A_l,0; apply the displayed
recurrences through l=6 and the stated s^2 relation. The accompanying exact
BigInt rational script implements precisely this finite algebra and prints
both unreduced and reduced polynomials; it is a reproducibility aid, not an
oracle or a finite-mode scattering calculation.

For 0<p<5, Q1,Q2 are positive and Q4,Q5 negative. The positive part of Q6
is at most
p^2[163863*5+(189126/5)*25+(5901/5)*125]=1912470p^2,
which is less than 3206385p^2. Thus Q6<0. For l>=7, a nonzero radial
Dirichlet solution f at both a,b would satisfy

 0=integral_a^b {r^2|f'|^2+[l(l+1)-r^2]|f|^2}dr>0,

since b^2<49<56<=l(l+1). This contradiction covers every remaining degree.
The radial Wronskian is j_l y_l'-j_l' y_l=r^(-2), so phi_l'(a)=-a^(-2)
and the exhibited l=0,3 functions are nonzero. For each l a radial solution
vanishing at a has dimension one by the second-order ODE. Expanding an
axisymmetric H0^1 shell eigenfunction in ALL Legendre degrees gives precisely
the two claimed basis functions; each coefficient satisfies that radial
equation with both zero traces. Parities are (-1)^l. QED.

## Lemma 2: parity multiplicity is stable as an upper bound

There is a C2 neighborhood of the two seed spheres such that every real
smooth axisymmetric even pair in it has eigenspace at eigenvalue1 of complex
dimension at most one in EACH axisymmetric parity subspace of H0^1(Omega).
It is not asserted that either eigenvalue remains present.

Proof. If not, choose pairs tending to the round pair with two orthonormal
eigenfunctions in one parity (pass to a subsequence with that same parity).
Pull the shell back by a radial diffeomorphism to the fixed annulus,
interpolating between the two graph displacements. This map commutes with
rotations and S, tends to the identity in C2, and is uniformly invertible.
The pulled weak form is

 integral A_n grad f . grad conjugate(h)=integral J_n f conjugate(h),

with uniformly elliptic A_n->I and positive J_n->1 uniformly. Its energy
equation bounds the pulled eigenfunctions in H0^1. They have a subsequence
converging weakly in H0^1 and strongly in L2 on the fixed annulus. To see the
compactness directly, extend by zero into a cube; bounded H1 energy makes
the high sine-frequency L2 tail uniformly small, and finitely many remaining
coefficients are compact. Their pulled orthonormality with measure J_n
therefore gives two orthonormal limits. Passing to the weak equation gives
two seed eigenfunctions with the same axial symmetry and parity, contradicting
Lemma1. The trace-zero space, parity and axial invariance are closed under
these limits. No finite angular truncation of the equation is involved. QED.

## Lemma 3: complete forward continuity near the inner sphere

For C2-small real radial graphs near r=a, the actual outgoing exterior
Dirichlet solution depends continuously on the graph and smooth incident
data, uniformly on compact separated observation sets, including a nearby
outer graph r=b+rho_B. This remains true at a shell Dirichlet resonance.

Proof. Write the outgoing fundamental solution G(x,y)=exp(i|x-y|)/(4pi|x-y|).
Pull the combined-field trace operator T_r=1/2 I+K_r-i V_r to S2 with
X(theta)=r(theta)theta. In reference measure its kernels are G(Xtheta,Xomega)J_r
and N_r(omega).grad_y G, where N_r=r^2 omega-r grad_S r and J_r=|N_r|.
C1 closeness controls squared distances relative to a^2|theta-omega|^2.
The normal is orthogonal to dX, so Taylor's C2 remainder gives an O(distance^2)
normal numerator. Both differences from spherical kernels are bounded by
C||r-a||C2 |theta-omega|^(-1). The two absolute integral bounds on S2 and
Cauchy-Schwarz/Fubini imply operator-norm convergence on L2(S2).

At the sphere, the complete spherical-harmonic addition formula for G gives
the eigenvalues

             tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].

They are nonzero by the real Wronskian and ODE uniqueness for j_l,j_l'.
The complete large-order series yield tau_l->1/2: uniformly on compact
positive r intervals,
j_l(r)=r^l/(2l+1)!![1+O(1/l)] and
y_l(r)=-(2l-1)!!r^(-l-1)[1+O(1/l)], with the differentiated versions.
For example the regular power-series successive ratios are O(1/l);
in the irregular series the ratio is at most R^2/(2l), since
m|2l-2m+1|>=l for m>=1. Geometric tail bounds give these expansions and
their derivatives. Thus the spherical inverse is bounded on full L2, and
operator-norm perturbation gives the nearby inverse by a Neumann series.

For the incident g, density -T_r^(-1)(g composed with X) and the complete
potential D-iS give outgoing w with full exterior boundary trace -g.
The exterior double-layer jump is +1/2: its local flat integral is
epsilon/(4pi(|v|^2+epsilon^2)^(3/2)), whose disk integral tends to1/2;
curved remainders are weakly singular and the single layer is continuous.
The potential is outgoing since its source surface is bounded. Uniqueness
of outgoing exterior zero-Dirichlet solutions follows from imaginary Green
flux, expansion into all outgoing harmonics outside an enclosing sphere,
and unique continuation on the connected exterior. Therefore this is the
physical solution, not a freely chosen boundary load.

The inverse, pulled incident and density converge in L2. On any observation
set separated from the source surface, all kernels are uniformly smooth, so
their integrals converge uniformly, also for a moving separated outer graph.
Only the inner forward inverse was used; no shell spectral inverse was taken.
QED.

## Lemma 4: true plane forcing fixes the two parity phases

Suppose a pair in Lemma2 is a complete zero state for g with 0<t<=1 and a
finite real source center z. Then throughout the connected exterior of A,
the even part U_e=(U+U composed with S)/2 is real and the odd part
U_o=(U-U composed with S)/2 is purely imaginary.

Proof. The incident and the inner geometry are axisymmetric, so exterior
uniqueness implies that U is axisymmetric. Both parity components solve
Helmholtz and vanish on BOTH complete walls because those walls are invariant
under S. In the shell they belong to the respective eigenspaces of Lemma2.
The weak operator is real. Any nonzero element of a complexified real space
of dimension at most one is a constant complex multiple of a real function.
Thus each nonzero component has constant phase on the shell, and the same
property holds on the connected exterior by unique continuation applied to
its corresponding real or imaginary part. The equation has analytic constant
coefficients; local power-series continuation supplies this uniqueness.

For fixed finite z, q_z=O(1/|y|) at infinity, directly from the finite j0,j3
formulas centered at -ze3. The actual scattered solution is also O(1/|y|),
uniformly in direction: its outgoing Green representation on a fixed enclosing
sphere has smooth finite Cauchy data and kernels with that bound. Reflection
preserves this estimate and outgoingness. Hence

 U_e=t cos(y3)+O(1/|y|), U_o=i t sin(y3)+O(1/|y|).

Along (R,0,0) the first tends to t; along (R,0,pi/2) the second tends to i t.
These limits first show that neither component is identically zero. They then
force their constant phases to be real and purely imaginary, respectively.
For a sequence t_n tending to zero, this argument is made for each individual
positive t_n before taking n to infinity; no estimate uniform after division
by t_n is assumed. No total-field outgoing condition is used. QED.

## Theorem: complete nearby mirror-wall exclusion for the stated source family

There is delta>0, smaller than min(a/4,(b-a)/4,1), such that for every real
smooth axisymmetric even pair of graph functions and all the source parameters
specified above, if

       ||rho_A||C2+||rho_B||C2+|z|<delta, 0<t<=1,

the actual total field U=g+P_A[-g|boundary A] is NOT identically zero on the
entire boundary of B. All incident and scattered angular modes are retained.
The materials are distinct strictly nested smooth embedded balls, each with
connected exterior, and the true barycenter of A is zero. In original fixed
coordinates the materials are OA/k,OB/k and the source is g(k O^T x), whose
plane component is exactly t exp(ik d.x). At t=1 it is the original plane.
This is a local geometry/source-center exclusion with an existential delta,
not general CB/SC uniqueness, a general axisymmetric exclusion, or a new
state reached outside the old local construction.

Proof. Shrink graph neighborhoods to those of Lemmas2 and3 and to positive
radial and separation margins. If no such delta existed, choose exact zero
pairs with their graph norms and |z_n| tending to zero. By compactness of
the source intervals and phase circle, pass to t_n->t_* in[0,1], u_n->u_*,
v_n->v_*, exp(i chi_n)->exp(i chi_*). The incidents converge smoothly on
bounded sets to (1-t_*)q0(lambda_*)+t_*p.

Lemma3 gives convergence of the full outer zero traces to the round mismatch.
The exact seed identity

 phi_l=-i H_l(a)j_l+i j_l(a)H_l

shows that q0 has the actual outgoing remainder
e^(i chi)[i j0(a)H0+i zeta j3(a)H3 P3], and zero trace at both seed spheres.
Thus the limiting outer trace is t_* M0p. Its degree1 coefficient is

       3i[j1(b)-H1(b)j1(a)/H1(a)]
         =3i [i phi1(b)/H1(a)] !=0

by Lemma1 and the positive-real Hankel Wronskian. This is one nonzero
coefficient of the complete field, not a replacement of that field by a
finite truncation. It follows that t_*=0.

On every compact subset of the open round shell the limit is consequently

       U0=e^(i chi_*)[phi0+(u_*+i v_*)phi3 P3].

Each exact positive-t_n state has the phase property in Lemma4. Its limit
therefore has a real even part and purely imaginary odd part. The two real
seed functions are nonzero, so

       sin chi_*=0, Re[e^(i chi_*)(u_*+i v_*)]=0.

The last expression equals plus or minus u_* once sin chi_*=0. This contradicts
u_*>=2/25, independently of the allowed compact v variation.

Finally, the stated geometry claims follow directly, not from homology:
radial graphs with these small norms have positive radii and gap at least
b-a-2delta. A radial map of R3, equal to the identity near0 and outside a
large ball, sends each seed sphere to its graph using two disjoint radial
cutoffs. Its radial derivative stays positive for delta small, so it is a
global smooth diffeomorphism. It maps each ball and its whole exterior to
the corresponding material and exterior. In particular boundaries are S2,
materials and exteriors are simply connected, and both are connected.
Axisymmetry fixes the first two barycenter coordinates; S symmetry fixes the
third. The inverse similarity preserves these properties, all zero walls
and the scattered outgoing condition, and restores the original k,d. QED.
