# Complete proof: nearby reflection-symmetric physical double-wall exclusion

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

 Fix arbitrary finite constants 0<v_min<=v_max. The parameters are
 u in [2/25,9/100], v in [v_min,v_max], chi in R/(2pi Z), z in R,
 zeta=u+i v,
 q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(y3/r)],
 q_z(y)=e^(-iz)q0(y+ze3), g=(1-t)q_z+t p, 0<t<=1.

Regular solid modes define q0 at r=0; it is entire, as is q_z. There are no
Q_j controls or other sources. Any prescribed compact positive-v interval is allowed, with the final graph
neighborhood depending on its bounds. Taking an interval containing 1/10
includes the original source family. This does not extend an old fixed-v
real-wall inverse or local solution section.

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
Define M_(A,B)f=Tr_B f+Tr_B P_A[-Tr_A f] and
M0=M_(Ball a,Ball b), the complete round outer mismatch operator.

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

where J_n=det D(Psi_n)>0 and
A_n=J_n D(Psi_n)^(-1)D(Psi_n)^(-T). These actual coefficients satisfy
uniform ellipticity, A_n->I and J_n->1 uniformly. Its energy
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
The potential is outgoing since its source surface is bounded. For uniqueness of an outgoing exterior zero-Dirichlet solution w, Green
identity on the region between the material and an enclosing sphere gives
zero imaginary outer flux. Outside that sphere expand in all outgoing
H_l(r)Y_lm. The radial Wronskian makes this flux a positive fixed factor
times the sum of the squared outgoing coefficients. Thus every coefficient
vanishes. Unique continuation on the connected exterior gives w=0. Therefore this is the
physical solution, not a freely chosen boundary load.

The inverse, pulled incident and density converge in L2. On any observation
set separated from the source surface, all kernels are uniformly smooth, so
their integrals converge uniformly, also for a moving separated outer graph.
In particular this argument applies to a sequence of incidents converging
in C1 on fixed neighborhoods of the source and observation surfaces, without
any bound on their norms at infinity or on the normalization factors used
to obtain that local convergence. The pulled right sides converge in L2,
the density inverses are uniformly bounded, and the direct incident values
and separated potentials converge on the observation sets. Only the inner
forward inverse was used; no shell spectral inverse was taken.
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
its corresponding real or imaginary part. For any real Helmholtz solution v, the function exp(s)v(y) is harmonic
in four variables and therefore real analytic. Vanishing on a nonempty
open subset then propagates on the connected exterior.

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

## Lemma 5: source-center escape is excluded along zero pairs approaching the seed

Let R=|z|, sigma=sign z, and work on any fixed real spatial compact K.
Taylor expansion of
r/R=sqrt(1+2 sigma y3/R+|y|^2/R^2) gives, in every fixed C^m(K),

 r=R+sigma y3+O(R^-1), r^-1=R^-1+O(R^-2),
 mu=(y3+z)/r=sigma+O(R^-2), P3(mu)=sigma+O(R^-2).

The derivative statements follow by differentiating the smooth Taylor
remainder for arguments in a fixed neighborhood of 1; K and m are fixed.
The exact finite-order formula is
j3(r)=cos r/r-6sin r/r^2-15cos r/r^3+15sin r/r^4.
Thus, with the actual full translated regular source and no multipole cut,

 q_z=sigma exp(i chi)/R [A_+ exp(i y3)
                      +A_- exp(-2iz)exp(-i y3)]+O_Cm(K)(R^-2),
 A_+=-(H0(a)+i zeta H3(a))/2,
 A_-=(H0(a)-i zeta H3(a))/2.

For sigma=-1, r=R-y3+O(R^-1) and P3=-1+O(R^-2); multiplying by exp(iR)
gives plus (H0+i zeta H3)/2 on exp(i y3) and minus (H0-i zeta H3)/2 on
exp(2iR-i y3), exactly the common formula. No sign(z) is suppressed.
The error constants are uniform on compact u,v and phase, and for either sign.

Put C=15-6a^2 and D=a^3-15a. Since a=T/(sqrt(pi^2+T)+pi)<5/6, C>0.
H0(a)=-i exp(ia)/a, H3(a)=(D-iC)exp(ia)/a^4, so the only zero of A_- is

 zeta_bad=-i H0(a)/H3(a)=-i a^3/(C+iD),
 Im zeta_bad=-a^3 C/(C^2+D^2)<0.

Consequently |A_-|>=|H3(a)|v_min/2>0. This is the forced actual backward
coefficient of q_z; it is not an independently adjustable load.

### Normalized full forward-response contradiction for unbounded centers

Suppose complete zero pairs approach the seed graphs and |z_n|=R_n tends
to infinity. Put epsilon_n=1-t_n and L_n=max(t_n,epsilon_n/R_n)>0.
The bounded ratios tau_n=t_n/L_n and eta_n=epsilon_n/(R_n L_n) lie in [0,1]
and have maximum one. Pass to subsequences of both ratios, all compact source
parameters, exp(-2iz_n), and the center sign. The exact sources obey

 g_n/L_n -> f=c_+ p_++c_- p_-

in every fixed C^m spatial compact norm. The error is bounded by
C epsilon_n/(L_n R_n^2)=C eta_n/R_n, hence tends to zero even when L_n does.
If eta_*>0, the uniform A_- bound forces c_-!=0. If eta_*=0, tau_*=1
and c_+=1. Thus the complete limiting incident is nonzero in either case.

The same actual forward CFIE used in the mirror proof is uniformly invertible
near the inner sphere. Apply its full linear response to g_n/L_n. Incident
traces converge on the inner graph and observations converge on the moving
outer graph; actual normals and areas remain in the pulled kernels. Exact
outer zeros imply M0 f=0. In the complete plane expansions, the l=1
coefficient is 3i Delta_1(c_+-c_-), and the l=2 coefficient is -5 Delta_2
(c_++c_-), where Delta_l=i phi_l(b)/H_l(a). Both Delta_1 and Delta_2 are
nonzero. Hence c_+=c_-=0, contradiction. These are necessary coefficients
of the complete trace, not a two-mode model or a finite matching argument.

## Lemma 6: bounded-center limits are exactly auxiliary zero-center seeds

After the preceding contradiction, any zero sequence approaching the seed
has bounded centers (otherwise take an unbounded subsequence). Extract a
limit (t_*,z_*,u_*,v_*,exp(i chi_*)). The exact limiting incident has complete
round outer mismatch zero. Its axisymmetric Herglotz measure, pushed to
mu in [-1,1], is

 dnu(mu)=(1-t_*) exp(i chi_*-iz_*) exp(iz_* mu)
           [-iH0(a)+zeta_* H3(a)P3(mu)] dmu/2 + t_* delta_1.

Here zeta_*=u_*+i v_* is the limiting source parameter. The exceptional
root in Lemma 5 was denoted zeta_bad and has negative imaginary part.
The entire incident expansion is

 g_*(r theta)=sum_(l>=0) (2l+1)i^l j_l(r)P_l(theta3) m_l,
 m_l=integral P_l(mu)dnu(mu).

It converges with all fixed derivatives on spatial compacts by factorial
radial bounds and the finite measure norm. This follows equivalently by
integrating the full plane expansion over azimuth and then mu. Its complete
outer coefficient is (2l+1)i^l Delta_l m_l. The all-degree seed enumeration
therefore implies m_l=0 for every l except 0 and3.

The finite measure with density (m0/2)P0+(7m3/2)P3 has exactly these moments
by Legendre orthogonality. Their difference annihilates every polynomial,
and hence every continuous function by uniform polynomial approximation.
Here is the needed approximation and atom extraction explicitly. On [0,1],
the Bernstein polynomial error for a continuous h is bounded by its modulus
of continuity at delta plus 2||h||infinity/(4N delta^2), by splitting the
binomial sum at |j/N-x|=delta and using variance x(1-x)/N<=1/(4N).
First choose delta small, then N large. Rescale [-1,1] to this interval.
Finite total variation permits passage of these uniform approximations
inside our integrals. Thus the two explicit finite measures integrate every
continuous function equally. Apply h_j(mu)=max(0,1-j(1-mu)): bounded density
integrals tend to zero as its support shrinks, whereas the atom contributes
t_*. Therefore t_*=0. The remaining difference of continuous densities
integrates every continuous function to zero; test against its own complex
conjugate to obtain zero squared L2 norm, and use continuity for pointwise
equality. This proves without giving a plane any L2 density that exp(i z_* mu)P(mu)=Q(mu), where
P=-iH0(a)+(u_*+i v_*)H3(a)P3 is a nonzero polynomial of degree at most3
and Q has degree at most3. Equality almost everywhere gives equality
everywhere by continuity. Differentiating four times yields
(d/dmu+i z_*)^4 P=0. If real z_*!=0, this operator is invertible on the
finite space of degree-at-most-three polynomials: in the monomial basis it
is triangular with diagonal (i z_*)^4. Contradiction. Therefore z_*=0.


## Theorem: complete nearby mirror-wall exclusion for all real source centers

For every prescribed finite interval 0<v_min<=v_max there exists delta>0,
depending on the seed and this interval, such that the following holds.
For all u in [2/25,9/100], v in [v_min,v_max], chi modulo 2pi, ALL real z,
and 0<t<=1, let g and its actual total field U be as defined above. If
rho_A,rho_B are real smooth axisymmetric even functions with

                 ||rho_A||C2+||rho_B||C2<delta,

then U is NOT identically zero on the complete boundary of B. Both additional
controls are identically zero; there is no other incident load. All angular
degrees in the wall class and in the translated incident/scattered fields
are retained. No upper bound on |z| and no uniform higher-derivative wall
bound is imposed. A numerical value of delta is not asserted.

The graphs define distinct strictly nested smooth ball-like materials, each
with connected and simply connected material and exterior, with spherical
connected boundary. Their true inner material barycenter is zero. Thus they
belong to the selected nested SC class and also to CB; those full original
quantified classes have not been reduced to the present symmetry subclass.

In the original fixed coordinates the materials are OA/k,OB/k and the source
is g(k O^T x), with plane component t exp(ik d.x). For t<1 the source is
auxiliary; at t=1 it is precisely the original coefficient-one plane. This
is an exclusion for a near-seed mirror-preserving route, not general CB/SC
uniqueness, a general axisymmetric exclusion, an off-chart state construction,
or an unrestricted continuation/geometry-cost estimate.

Proof. Choose a graph neighborhood satisfying Lemmas 2 and 3 and the stated
positive-radius and separation margins. If no delta existed, there would be
complete positive-t zero pairs with graph norms tending to zero. Lemma 5
rules out every unbounded subsequence of their real source centers. Extract
a subsequence of the bounded centers and all compact source parameters.
Lemma 6 forces its limiting t_*=z_*=0. On compact subsets of the round shell,
Lemma 3 and the exact seed identity

 phi_l=-i H_l(a)j_l+i j_l(a)H_l

give the actual limiting total field

 U0=exp(i chi_*)[phi0+(u_*+i v_*)phi3 P3].

The displayed identity follows directly by expanding H_l=j_l+i y_l. Its
second term is the complete outgoing remainder for each incident seed mode;
both seed walls are zero by Lemma 1. At every member of the sequence, Lemma 4
applies before any limit, because t_n>0 and z_n is a finite real number.
The even part is real and odd part purely imaginary on the actual shell.
On a fixed spherical subannulus inside the seed shell these properties pass
to the limiting field by forward convergence. The two real seed functions
are nonzero, so

 sin chi_*=0,  u_* cos chi_*-v_* sin chi_*=0.

This is impossible for u_*>=2/25. It proves the asserted uniform neighborhood
exclusion without a small-t premise, a small-z premise, or division by t_n.

For completeness choose delta also smaller than a/4 and (b-a)/4 and small
enough for two disjoint smooth radial collar cutoffs. The radii are positive
and the radial gap is at least b-a-2delta. The map
Psi(r theta)=[r+eta_a(r)rho_A(theta)+eta_b(r)rho_B(theta)]theta,
with eta_a,eta_b supported away from zero and infinity and equal to one near
the respective seed spheres, has positive radial derivative and is the
identity near zero and far away for small delta. It is a global smooth
diffeomorphism of R3 mapping the two concentric balls and their full exteriors
to A,B and their exteriors. Each material is diffeomorphic to a ball and its
exterior to the exterior of a ball. These are connected and simply connected
(the latter exterior retracts onto S2); each boundary is S2. This proves the
stated topology, not just homology. Axial rotations fix the first two
barycenter coordinates and reflection fixes the third, so the true barycenter
is zero. The similarity x=Oy/k preserves these facts and converts Helmholtz,
the complete zero walls and the outgoing Sommerfeld condition to the original
fixed k,d. QED.

## Reproduction appendix: entire exact finite algebra executable

The following executable uses BigInt rational coefficients only. Integer degree
indices are bounded by six. It verifies just the displayed radial polynomial
identities; all higher degrees are covered by Lemma 1 energy, and the physical
PDE argument is separate. The script writes an output beside its own source
using wx. Replay a byte-identical copy only in a NEW reproduction directory,
never in this frozen packet. No external packages are required.

```javascript
// Exact finite polynomial calculation, degrees 0..6. No floating arithmetic.
// A_l(r),B_l(r): r^(l+1)j_l=A_l sin r+B_l cos r.
// Reduce polynomials modulo r^2-s*r+p, s=a+b,p=a*b.
// Q_l=(A_l(b)B_l(a)-B_l(b)A_l(a))/(b-a).
// Substitute s^2=(2p^2+35p+75)/5, the exact l=3 resonance relation.
import fs from 'node:fs';
import crypto from 'node:crypto';
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a;};
const rat=(a,b=1n)=>{if(b===0n)throw Error('zero denominator');if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return [a/g,b/g];};
const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const P=(terms=[])=>new Map(terms.map(([i,j,c])=>[`${i},${j}`,rat(BigInt(c))]));
const add=(a,b)=>{const c=new Map(a);for(const[k,v]of b){const q=ra(c.get(k)||[0n,1n],v);if(q[0])c.set(k,q);else c.delete(k);}return c;};
const scale=(a,k)=>new Map([...a].map(([m,v])=>[m,rm(v,rat(BigInt(k)))]).filter(([,v])=>v[0]));
const mul=(a,b)=>{let c=P();for(const[ka,va]of a)for(const[kb,vb]of b){const [i,j]=ka.split(',').map(Number),[l,m]=kb.split(',').map(Number);c=add(c,new Map([[`${i+l},${j+m}`,rm(va,vb)]]));}return c;};
const one=P([[0,0,1]]), zero=P(), s=P([[1,0,1]]), p=P([[0,1,1]]);
// Pair [constant coefficient, coefficient of r].
const pairAdd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
const pairScale=(a,k)=>[scale(a[0],k),scale(a[1],k)];
const timesR=a=>[scale(mul(p,a[1]),-1),add(a[0],mul(s,a[1]))];
const timesR2=a=>timesR(timesR(a));
const A=[[one,zero],[one,zero]],B=[[zero,zero],[zero,scale(one,-1)]];
for(let l=1;l<6;l++){
 A.push(pairAdd(pairScale(A[l],2*l+1),pairScale(timesR2(A[l-1]),-1)));
 B.push(pairAdd(pairScale(B[l],2*l+1),pairScale(timesR2(B[l-1]),-1)));
}
const subS2=new Map([['0,2',rat(2n,5n)],['0,1',rat(7n)],['0,0',rat(15n)]]);
const pow=(a,n)=>{let v=one;for(let j=0;j<n;j++)v=mul(v,a);return v;};
const display=a=>[...a].sort((x,y)=>x[0].localeCompare(y[0])).map(([m,[n,d]])=>({powers_s_p:m,coefficient:n.toString()+'/'+d.toString()}));
const results=[];
for(let l=0;l<=6;l++){
 const q=add(mul(A[l][1],B[l][0]),scale(mul(B[l][1],A[l][0]),-1));
 let reduced=zero;
 for(const[k,v]of q){const [i,j]=k.split(',').map(Number);if(i%2)throw Error('unexpected odd s power');const term=mul(pow(subS2,i/2),new Map([[`0,${j}`,v]]));reduced=add(reduced,term);}
 results.push({ell:l,Q_l_before:display(q),Q_l_on_resonance:display(reduced)});
}
const source=fs.readFileSync(new URL(import.meta.url));
const output={scope:'Exact finite symbolic recurrence identity only; not a scattering solve, new state, determinant certificate or proof verdict',source_sha256:crypto.createHash('sha256').update(source).digest('hex'),relation:'s^2=(2p^2+35p+75)/5',identity:'phi_l(b)=(b-a)*Q_l/(a*b)^(l+1) when b-a is an even integer multiple of pi',results};
const dest=new URL('./radial_exact_polynomials.output.txt',import.meta.url);
fs.writeFileSync(dest,JSON.stringify(output,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(output,null,2));

```

## Literal exact algebra output

```json
{
  "scope": "Exact finite symbolic recurrence identity only; not a scattering solve, new state, determinant certificate or proof verdict",
  "source_sha256": "e88ebca8b4592e91908ca0ff2c0480c9ed7a95ade57dbb2dc1383be3d9fcd7ab",
  "relation": "s^2=(2p^2+35p+75)/5",
  "identity": "phi_l(b)=(b-a)*Q_l/(a*b)^(l+1) when b-a is an even integer multiple of pi",
  "results": [
    {
      "ell": 0,
      "Q_l_before": [],
      "Q_l_on_resonance": []
    },
    {
      "ell": 1,
      "Q_l_before": [
        {
          "powers_s_p": "0,0",
          "coefficient": "1/1"
        }
      ],
      "Q_l_on_resonance": [
        {
          "powers_s_p": "0,0",
          "coefficient": "1/1"
        }
      ]
    },
    {
      "ell": 2,
      "Q_l_before": [
        {
          "powers_s_p": "0,0",
          "coefficient": "9/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "3/1"
        }
      ],
      "Q_l_on_resonance": [
        {
          "powers_s_p": "0,0",
          "coefficient": "9/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "3/1"
        }
      ]
    },
    {
      "ell": 3,
      "Q_l_before": [
        {
          "powers_s_p": "0,0",
          "coefficient": "225/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "105/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "6/1"
        },
        {
          "powers_s_p": "2,0",
          "coefficient": "-15/1"
        }
      ],
      "Q_l_on_resonance": []
    },
    {
      "ell": 4,
      "Q_l_before": [
        {
          "powers_s_p": "0,0",
          "coefficient": "11025/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "5775/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "555/1"
        },
        {
          "powers_s_p": "0,3",
          "coefficient": "10/1"
        },
        {
          "powers_s_p": "2,0",
          "coefficient": "-1050/1"
        },
        {
          "powers_s_p": "2,1",
          "coefficient": "-105/1"
        }
      ],
      "Q_l_on_resonance": [
        {
          "powers_s_p": "0,0",
          "coefficient": "-4725/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "-3150/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "-600/1"
        },
        {
          "powers_s_p": "0,3",
          "coefficient": "-32/1"
        }
      ]
    },
    {
      "ell": 5,
      "Q_l_before": [
        {
          "powers_s_p": "0,0",
          "coefficient": "893025/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "496125/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "59220/1"
        },
        {
          "powers_s_p": "0,3",
          "coefficient": "1995/1"
        },
        {
          "powers_s_p": "0,4",
          "coefficient": "15/1"
        },
        {
          "powers_s_p": "2,0",
          "coefficient": "-99225/1"
        },
        {
          "powers_s_p": "2,1",
          "coefficient": "-17010/1"
        },
        {
          "powers_s_p": "2,2",
          "coefficient": "-420/1"
        },
        {
          "powers_s_p": "4,0",
          "coefficient": "945/1"
        }
      ],
      "Q_l_on_resonance": [
        {
          "powers_s_p": "0,0",
          "coefficient": "-382725/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "-255150/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "-48195/1"
        },
        {
          "powers_s_p": "0,3",
          "coefficient": "-2457/1"
        },
        {
          "powers_s_p": "0,4",
          "coefficient": "-9/5"
        }
      ]
    },
    {
      "ell": 6,
      "Q_l_before": [
        {
          "powers_s_p": "0,0",
          "coefficient": "108056025/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "62214075/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "8354745/1"
        },
        {
          "powers_s_p": "0,3",
          "coefficient": "374220/1"
        },
        {
          "powers_s_p": "0,4",
          "coefficient": "5670/1"
        },
        {
          "powers_s_p": "0,5",
          "coefficient": "21/1"
        },
        {
          "powers_s_p": "2,0",
          "coefficient": "-13097700/1"
        },
        {
          "powers_s_p": "2,1",
          "coefficient": "-2837835/1"
        },
        {
          "powers_s_p": "2,2",
          "coefficient": "-130410/1"
        },
        {
          "powers_s_p": "2,3",
          "coefficient": "-1260/1"
        },
        {
          "powers_s_p": "4,0",
          "coefficient": "218295/1"
        },
        {
          "powers_s_p": "4,1",
          "coefficient": "10395/1"
        }
      ],
      "Q_l_on_resonance": [
        {
          "powers_s_p": "0,0",
          "coefficient": "-39293100/1"
        },
        {
          "powers_s_p": "0,1",
          "coefficient": "-23856525/1"
        },
        {
          "powers_s_p": "0,2",
          "coefficient": "-3206385/1"
        },
        {
          "powers_s_p": "0,3",
          "coefficient": "163863/1"
        },
        {
          "powers_s_p": "0,4",
          "coefficient": "189126/5"
        },
        {
          "powers_s_p": "0,5",
          "coefficient": "5901/5"
        }
      ]
    }
  ]
}

```
