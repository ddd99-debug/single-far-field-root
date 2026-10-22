# Post-freeze probe: natural parameter changes cannot remove the raw-row obstruction

Author max2, controlled round16. UNVERIFIED exploratory continuation.
Written after the whole candidate was frozen. This file is NOT included
in CANDIDATE_UNSUBMITTED.json and does not change its scope or hashes.
It proposes no new physical wall, seed, root or frequency family.

## 1. Exact same operator and the permitted parameter family

Fix the complete model and its actual parameters k,kappa>0,
alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
a,a2,epsilon real, r a positive integer, D=a2-eta a<0, and
g(theta)=epsilon cos(r theta). Write
omega=exp(-2i alpha), L=kappa^2(partial_theta^2+1/4).
The first-wall coordinate maps are
Phi_+(x)=x+i a x^4, Phi_-(y)=y-i a y^4, with inverses Psi_+,Psi_-.
Set

  cpot(x,y)=Phi_+'(x)Phi_-'(y)
    [k^2+(1-kappa(Phi_+(x)+Phi_-(y))/2)^(-2)L],
  R F=(1/4) integral_y^x ds integral_0^y dt F(s,t),
  S h=sum_(j>=0)(-R cpot)^j[h(x)-h(y)].

These equations define the formal operator directly; each coefficient is
a finite sum because R raises degree by2. It is the full first-wall
solution operator: differentiation of R F gives F/4, R F is zero on
x=y and y=0, and the fixed-point equation therefore gives the PDE,
first-wall zero value and prescribed plus-axis datum. Formal uniqueness
follows by lowest-degree comparison in W=h(x)-h(y)-R(cpot W).

For the existing second wall define exactly

  xi2(t)=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
  ups2(t)=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)),
  beta=ups2 o xi2^(-1),
  E h=(S h)(theta,z,beta(theta,z)).

An inverse exists because xi2'(0)=e^(i alpha). Expansion throughdegree4
gives beta=omega z-2i eta D omega z^4+O(z^5).

Now choose any analytic change of the OUTPUT parameter

  phi(theta,z)=z+c0 z^4+sum_(m>=5)phi_m(theta)z^m,          (P1)

where c0 is a fixed complex scalar and the higher coefficients are
periodic analytic functions of theta on a common strip. Analyticity
in(theta,z) is meant locally near the real theta circle and z=0.
In particular phi has the SAME first three jets as the identity.
This restriction matters; no assertion is made about parameters with
quadratic/cubic corrections.

Define U_phi f=f(theta,phi(theta,z)) and E_phi=U_phi E.
The physical wall and unknown h are unchanged. Its two arguments are

  x_phi=phi=z+c0 z^4+O(z^5),
  y_phi=beta(theta,phi)
       =omega z+omega(c0-2i eta D)z^4+O(z^5).             (P2)

For every complete forcing, E h=f iff E_phi h=U_phi f.
The inverse parameter follows by solving the tangent-to-identity
power series equation, or by the local analytic inverse theorem.

## 2. Full character elimination and forcing covariance

Let P keep degrees divisible by3 and Q=I-P. For i=0,phi write E_0=E,
and set, on positive formal series,

  K_i=Q E_i Q,
  H_i=P-Q K_i^(-1)Q E_i P,
  Gamma_i=P-P E_i Q K_i^(-1)Q,
  Sigma_i=Gamma_i E_i P.

On Q the diagonal of K_i is multiplication by1-omega^p, which is
nonzero and has absolute value sqrt(3). Its other terms raise degree
by at least2. Thus K_i^(-1) exists coefficient by coefficient by a
finite triangular Neumann series; no norm bound is inferred.

The exact forced Schur equivalence is

  h=H_i a+Q K_i^(-1)Q f_i,
  Sigma_i a=Gamma_i f_i,   a=P h.                       (P3)

Indeed the first equation solves the Q equation, while substitution
in the P equation gives the second. The converse recovers both.

For clarity, source-aware covariance can be proved internally. Put

  V_phi=Gamma_phi U_phi P.

Since Q E_i H_i=0, E_i H_i=P Sigma_i; and Gamma_i E_i Q=0.
Therefore

  Sigma_phi=V_phi Sigma_0,                              (P4)
  Gamma_phi U_phi f=V_phi Gamma_0 f,
  H_phi=H_0-Q K_phi^(-1)Q U_phi P Sigma_0.

For the first equality subtracting H_0-P, which is Q-valued, has
zero effect under Gamma_phi E_phi. Then use E_phi=U_phi E_0
and E_0 H_0=P Sigma_0. For the second, the exact decomposition is

  f=E_0 Q K_0^(-1)Q f+P Gamma_0 f.

The first term is killed by Gamma_phi U_phi, giving the formula.
For the third, H_0 has P part P and its E_phi residual has Q part
Q U_phi P Sigma_0; subtracting its K_phi inverse gives H_phi.

The diagonal of V_phi on P is the identity and the other terms
strictly raise degree. Thus it is formally invertible. These
identities reproduce the source-aware mechanism in the exposed root
heartbeat1252 section7; it is counted once, not promoted to a fact
because of that overlap. No analytic bound for V_phi or its inverse
follows from bounded analytic composition U_phi.

## 3. Direct all-order coefficient calculation, not transfer of growth

Let p be a positive multiple of3 and ell any fixed integer. Let
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and
T_p=L+kappa^2 b(p+1)(p+2), b=-8D/(kappa^3 zeta).
Direct integration of the linear potential kappa(x+y)L and the
quartic wall displacement yields
[z^(p+3)]E(v z^p)=-gind_p T_p v.

For completeness: the quartic displacement contributes2i eta D p v.
The linear potential trace contributes, with the minus sign in E,
-kappa(omega-omega^2)p Lv/[8(p+1)(p+2)].
Since omega-omega^2=2i eta zeta, their sum is exactly
-gind_p[L+kappa^2 b(p+1)(p+2)]v.
The degree2 integral trace is proportional to1-omega^p and vanishes.
Consequently the Q reconstruction of this resonant monomial starts
at gap4, and does not affect the displayed gap3 coefficient.
Composition with phi cannot change it because its first correction
has degree cost3 and E(vz^p) has no lower nonzero coefficient.
It follows that the normalized Schur operator

  -gind(D_z)^(-1) z^(-3) Sigma_phi=T(D_z,L)-B_phi        (P5)

has precisely the same diagonal, where D_z=z partial_z.

For every FIXED integer s>=2 and ell, as p tends to infinity
through3N, its same-frequency entry is

  [ell]B_phi_(p+3(s-1),p)e^(i ell theta)
   = 4{c0^s-(c0-2i eta D)^s}/
           [i eta kappa zeta s!] *p^(s+1)
                  +O_(s,ell,phi)(p^s).                 (P6)

Here [ell] means the scalar Fourier coefficient at frequency ell.
We prove this directly for the full operator, so no unbounded
Schur covariance map is used to transfer a row estimate.

At total gap3s all expansions of S, the two wall substitutions and
the character Neumann inverse contain finitely many words. Each
wall-unit selection contributes at most one power of p; its degree
cost is at least3. The degree3 selections have constant coefficients
c0 and c0-2i eta D in(P2). All higher selections cost at least4.
Transverse analytic multiplier coefficients carry no p.
Each R costs at least2 degrees and contributes O(1/p): integrating
x^u y^v gives two terms with denominator4(u+1)(v+1), and
u+v=p+O_s(1). Hence (u+1)(v+1)>=u+v+1>=p-O_s(1).
The number of monomials at fixed gap is bounded independently of p.

The fixed finite number of angular derivatives differentiates
only fixed analytic coefficient functions times e^(i ell theta).
Their norms on any smaller strip are constants independent of p.
Thus allowing the higher phi_m to depend on theta adds no p power.
This replaces a finite-Fourier-support assumption when needed.

Any word with R has at most s-1 wall selections and loses another
power through its denominator. Any geometric word with a degree>=4
selection has at most s-1 selections. Finally a pure degree3
geometric word preserves characters; any word passing from P through
Q and back must use one of these lower-order mechanisms. Hence all
Schur feedback terms and all PDE terms are O(p^(s-1)) or smaller
before normalization.

Only the direct geometric difference x_phi^p-y_phi^p contributes at
order p^s. Since omega^p=1, its coefficient is exactly

  binom(p,s){c0^s-(c0-2i eta D)^s}

at top p degree. Replacing binom(p,s) by p^s/s! gives the leading
term. The normalization in(P5) contributes -4p/(i eta kappa zeta)
to leading order, and the minus sign defining B_phi reverses it.
This proves(P6) with all terms retained.

## 4. Consequence and strict limitation

Put A=c0 and B=c0-2i eta D; they are distinct since D<0.
A^s-B^s is nonzero for infinitely many s>=2. If one is zero this is
immediate. If neither is zero, equality is equivalent to(A/B)^s=1.
When A/B is not a root of unity it never holds; when it is a root
of unity of order d>=2, it holds exactly at multiples of d.

There is already an obstruction in one of the first two off-diagonal
gaps. A^2-B^2=0 forces A=-B and c0=i eta D. Then
A^3-B^3=2(i eta D)^3!=0.
Thus a parameter in(P1) either has a nonzero p^3 term at gap3 or a
nonzero p^4 term at gap6. The symmetric choice hides the first term
but cannot hide the second. Infinitely many higher polynomial
degrees survive for every choice of c0.

Accordingly no parameter of the class(P1) can make all raw B_phi
rows bounded by C A0^h(p+1)^2 on the full input frequency cones.
A single fixed ell from any EXISTING origin is enough as a test.
Likewise none of these normalized raw Schur operators is itself a
fixed finite-order differential operator with analytic transverse
coefficients: such an operator has bounded polynomial degree in p
at every fixed output gap, contradicting(P6).

This is still an OPERATOR majorant obstruction. It is not a
canonical-column lower bound, not divergence, and not a failure of
fully source-reduced rows. It rules out fixing the raw norm problem
merely by changing the natural quartic output parameter. A signed
complete inverse, or an analytically bounded residual transformation
with its full forcing and reconstruction, remains necessary.

